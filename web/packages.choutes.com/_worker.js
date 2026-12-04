// packages.choutes.com (Cloudflare Pages): the package files of the choutes repository are kept in
// the GitHub release repo-x86_64 of Choutes-Project/packages. This worker sends every request for a
// file of the repository there, gives the packages and their details as JSON, and serves the pages.
//   /api/packages.json        every package with its details (from choutes-index.json of the release,
//                             made by scripts/repo-index.py when the repository is published)
//   /api/files/<name>.json    the files of one package (from choutes-files.json)
const OWNER_REPO = "Choutes-Project/packages";
const TAG = "repo-x86_64";
const FILES = `https://github.com/${OWNER_REPO}/releases/download/${TAG}/`;
const API = `https://api.github.com/repos/${OWNER_REPO}/releases/tags/${TAG}`;
const UA = { "user-agent": "packages.choutes.com" };

function json(body, status, maxAge) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      "content-type": "application/json; charset=utf-8",
      "cache-control": `public, max-age=${maxAge || 0}`,
      "access-control-allow-origin": "*",
      "x-content-type-options": "nosniff",
    },
  });
}

// One answer kept for one minute at the edge: the site shows a new publish within about a minute,
// and GitHub is still asked only once a minute.
async function cached(path, ctx, make) {
  // The version in the key: an answer of an earlier worker is never used.
  const key = new Request("https://packages.choutes.com" + path + "?v=3");
  const hit = await caches.default.match(key);
  if (hit) return hit;
  const res = await make();
  if (res.status === 200) ctx.waitUntil(caches.default.put(key, res.clone()));
  return res;
}

async function getJSON(url, headers) {
  const r = await fetch(url, { headers: { ...UA, ...(headers || {}) }, redirect: "follow" });
  if (!r.ok) throw new Error(String(r.status));
  return r.json();
}

function iso(seconds) { return seconds ? new Date(seconds * 1000).toISOString() : ""; }

async function packages() {
  try {
    const index = await getJSON(FILES + "choutes-index.json");
    const list = (index.packages || []).map((p) => ({
      ...p, updated: iso(p.builddate), size: p.csize,
      download: FILES + p.filename, signature: FILES + p.filename + ".sig",
    }));
    return json({ repository: index.repository, arch: index.arch, updated: iso(index.updated), detailed: true, packages: list }, 200, 60);
  } catch (e) {
    // Without the index (older release): the names and versions, from the files of the release.
    try {
      const release = await getJSON(API, { accept: "application/vnd.github+json" });
      const newest = new Map();
      for (const a of release.assets || []) {
        const m = a.name.match(/^(.+)-([^-]+)-([^-]+)-(any|x86_64)\.pkg\.tar\.zst$/);
        if (!m || !/^(choutes-.+|plasma-setup)$/.test(m[1])) continue;
        const p = { name: m[1], version: `${m[2]}-${m[3]}`, arch: m[4], size: a.size, csize: a.size, updated: a.updated_at,
                    filename: a.name, download: FILES + a.name, signature: FILES + a.name + ".sig" };
        const seen = newest.get(p.name);
        if (!seen || p.updated > seen.updated) newest.set(p.name, p);
      }
      const list = [...newest.values()].sort((x, y) => x.name.localeCompare(y.name));
      const updated = list.reduce((d, p) => (p.updated > d ? p.updated : d), "");
      return json({ repository: "choutes", arch: "x86_64", updated, detailed: false, packages: list }, 200, 60);
    } catch (e2) {
      return json({ error: "GitHub could not be reached" }, 503);
    }
  }
}

async function files(name) {
  try {
    const all = await getJSON(FILES + "choutes-files.json");
    if (!Object.prototype.hasOwnProperty.call(all, name)) return json({ error: "unknown package" }, 404);
    return json({ name, files: all[name] }, 200, 60);
  } catch (e) {
    return json({ error: "the list of files is not available" }, 503);
  }
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    // pacman: https://packages.choutes.com/choutes/x86_64/<file>
    const file = url.pathname.match(/^\/choutes\/x86_64\/([A-Za-z0-9@._+:-]+)$/);
    if (file) return Response.redirect(FILES + file[1], 302);
    // The address of the repository itself (also with pacman's $arch): the page that explains it.
    if (/^\/choutes(\/|$)/.test(url.pathname)) return Response.redirect(url.origin + "/#use", 302);
    if (url.pathname === "/api/packages.json") return cached(url.pathname, ctx, packages);
    const f = url.pathname.match(/^\/api\/files\/([a-z0-9@._+-]+)\.json$/);
    if (f) return cached(url.pathname, ctx, () => files(f[1]));
    const res = await env.ASSETS.fetch(request);
    // The country of the visitor (two letters from Cloudflare; nothing is kept) chooses the language
    // of the page until the visitor chooses one.
    if (!(res.headers.get("content-type") || "").startsWith("text/html")) return res;
    const cc = String((request.cf && request.cf.country) || "").replace(/[^A-Z]/g, "").slice(0, 2);
    return new HTMLRewriter().on("html", { element(e) { e.setAttribute("data-cc", cc); } }).transform(res);
  },
};
