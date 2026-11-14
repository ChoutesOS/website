// packages.choutes.com (Cloudflare Pages): the package files of the choutes repository are kept
// in the GitHub release repo-x86_64 of Choutes-Project/packages. This worker sends every request for
// a file of the repository there, gives the list of packages as JSON, and serves the pages.
const OWNER_REPO = "Choutes-Project/packages";
const TAG = "repo-x86_64";
const FILES = `https://github.com/${OWNER_REPO}/releases/download/${TAG}/`;
const API = `https://api.github.com/repos/${OWNER_REPO}/releases/tags/${TAG}`;

function json(body, status, maxAge) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      "content-type": "application/json; charset=utf-8",
      "cache-control": `public, max-age=${maxAge || 0}`,
      "access-control-allow-origin": "*",
    },
  });
}

async function packages(ctx) {
  const cache = caches.default;
  const key = new Request("https://packages.choutes.com/api/packages.json");
  const hit = await cache.match(key);
  if (hit) return hit;
  let release;
  try {
    const r = await fetch(API, {
      headers: { "user-agent": "packages.choutes.com", accept: "application/vnd.github+json" },
    });
    if (!r.ok) return json({ error: "GitHub answered " + r.status }, 503);
    release = await r.json();
  } catch (e) {
    return json({ error: "GitHub could not be reached" }, 503);
  }
  // The newest file of every package of the repository (the release can also hold older files).
  const newest = new Map();
  for (const a of release.assets || []) {
    const m = a.name.match(/^(.+)-([^-]+)-([^-]+)-(any|x86_64)\.pkg\.tar\.zst$/);
    if (!m || !/^(choutes-.+|plasma-setup)$/.test(m[1])) continue;
    const p = { name: m[1], version: `${m[2]}-${m[3]}`, arch: m[4], size: a.size, updated: a.updated_at };
    const seen = newest.get(p.name);
    if (!seen || p.updated > seen.updated) newest.set(p.name, p);
  }
  const list = [...newest.values()].sort((x, y) => x.name.localeCompare(y.name));
  const updated = list.reduce((d, p) => (p.updated > d ? p.updated : d), "");
  const res = json({ repository: "choutes", arch: "x86_64", updated, packages: list }, 200, 900);
  ctx.waitUntil(cache.put(key, res.clone()));
  return res;
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    // pacman: https://packages.choutes.com/choutes/x86_64/<file>
    const file = url.pathname.match(/^\/choutes\/x86_64\/([A-Za-z0-9@._+:-]+)$/);
    if (file) return Response.redirect(FILES + file[1], 302);
    // The address of the repository itself (also with pacman's $arch): the page that explains it.
    if (/^\/choutes(\/|$)/.test(url.pathname)) return Response.redirect(url.origin + "/#use", 302);
    if (url.pathname === "/api/packages.json") return packages(ctx);
    return env.ASSETS.fetch(request);
  },
};
