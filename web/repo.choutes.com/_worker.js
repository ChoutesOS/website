// Choutes Project mirror packages.choutes.com (Worker choutes-repo, R2 bucket choutes-repo, binding REPO).
//   Files: every file of the bucket, as pacman asks for it (Range, If-Modified-Since, HEAD). A file
//   that the mirror does not hold is redirected to its source (the Arch Linux Archive for
//   archive/repos/DATE/..., the GitHub release for x86_64/...), so pacman always gets it; pacman gets a
//   short 404 for anything else (it reads at most 16 KiB of a signature), a browser the 404 page.
//   Pages: the website of the mirror (made by reposite6.py, kept under _site/ in the bucket): / (the
//   repository and its packages), /package.html, and every folder (an address ending with /), which
//   lists its files, with search and download.
//   API: /api/packages.json and /api/files/NAME.json (from x86_64/choutes-index.json and
//   choutes-files.json), /api/list?path=FOLDER/, /api/search?q=TEXT.
//   Addresses: packages.choutes.com is the address of the mirror. repo.choutes.com, the earlier one,
//   still gives every file to pacman (the mirror lists of installed computers name it), and sends a
//   browser to packages.choutes.com. The pages of the website name packages.choutes.com only.
const HOST = "https://packages.choutes.com";
const NAME = "packages.choutes.com";
const OLD_NAME = "repo.choutes.com";
const ARCHIVE = "https://archive.archlinux.org/";
const GITHUB = "https://github.com/Choutes-Project/packages/releases/download/repo-x86_64/";
const SITE = "_site/";
const HIDDEN = /^(_site\/|\.choutes-test\/)/;
const V = "2";   // in the keys of the edge cache: an answer of an earlier worker is never used
const TYPES = { html: "text/html; charset=utf-8", css: "text/css; charset=utf-8", js: "text/javascript; charset=utf-8",
  json: "application/json; charset=utf-8", svg: "image/svg+xml", png: "image/png", webp: "image/webp", jpg: "image/jpeg",
  woff: "font/woff", woff2: "font/woff2", txt: "text/plain; charset=utf-8", ico: "image/x-icon" };
const SECURITY = { "x-content-type-options": "nosniff", "referrer-policy": "strict-origin-when-cross-origin",
  "permissions-policy": "camera=(), microphone=(), geolocation=(), interest-cohort=()" };

function text(body, status) {
  return new Response(body, { status, headers: { "content-type": "text/plain; charset=utf-8", "cache-control": "no-cache" } });
}

function json(body, status, maxAge) {
  return new Response(JSON.stringify(body), { status: status || 200, headers: {
    "content-type": "application/json; charset=utf-8", "cache-control": `public, max-age=${maxAge || 0}`,
    "access-control-allow-origin": "*", ...SECURITY } });
}

async function cached(ctx, name, seconds, make) {
  const key = new Request(`${HOST}/_cache/${V}/${encodeURIComponent(name)}`);
  const hit = await caches.default.match(key);
  if (hit) return hit;
  const res = await make();
  if (res.status === 200) {
    const keep = new Response(res.clone().body, res);
    keep.headers.set("cache-control", `public, max-age=${seconds}`);
    ctx.waitUntil(caches.default.put(key, keep));
  }
  return res;
}

// ---- files --------------------------------------------------------------------------------------
async function serve(request, env, key, site) {
  const ranged = !site && request.headers.has("range");
  const obj = request.method === "HEAD"
    ? await env.REPO.head(key)
    : await env.REPO.get(key, ranged ? { range: request.headers, onlyIf: request.headers } : { onlyIf: request.headers });
  if (obj === null) return null;
  const headers = new Headers();
  obj.writeHttpMetadata(headers);
  headers.set("etag", obj.httpEtag);
  headers.set("last-modified", obj.uploaded.toUTCString());
  if (site) {
    const ext = key.split(".").pop().toLowerCase();
    if (TYPES[ext]) headers.set("content-type", TYPES[ext]);
    headers.set("cache-control", ext === "html" ? "no-cache" : "public, max-age=604800");
    for (const [k, v] of Object.entries(SECURITY)) headers.set(k, v);
  } else {
    headers.set("accept-ranges", "bytes");
  }
  if (request.method === "HEAD") {
    headers.set("content-length", String(obj.size));
    return new Response(null, { status: 200, headers });
  }
  if (!("body" in obj)) return new Response(null, { status: 304, headers });
  if (ranged && obj.range) {
    let off, len;
    if ("suffix" in obj.range) { len = Math.min(obj.range.suffix, obj.size); off = obj.size - len; }
    else { off = obj.range.offset ?? 0; len = obj.range.length ?? (obj.size - off); }
    headers.set("content-range", "bytes " + off + "-" + (off + len - 1) + "/" + obj.size);
    return new Response(obj.body, { status: 206, headers });
  }
  return new Response(obj.body, { status: 200, headers });
}

// A page of the website names packages.choutes.com, even one made before the change of address.
async function relink(res) {
  if (!res || !res.body) return res;
  const type = res.headers.get("content-type") || "";
  if (!/^(text\/(html|css|javascript)|application\/json)/.test(type)) return res;
  const body = (await res.text()).split(OLD_NAME).join(NAME);
  const headers = new Headers(res.headers);
  headers.delete("content-length");
  return new Response(body, { status: res.status, headers });
}

async function sitePage(request, env, name, status) {
  const res = await serve(request.method === "HEAD" ? request : new Request(request.url, { method: "GET" }), env, SITE + name, true);
  if (!res) return text("Choutes Project mirror\n", status || 200);
  return relink(status && status !== 200 ? new Response(res.body, { status, headers: res.headers }) : res);
}

async function notFound(request, env, url, old) {
  if ((request.headers.get("accept") || "").includes("text/html")) {
    if (old) return Response.redirect(HOST + url.pathname + url.search, 301);
    return sitePage(request, env, "404.html", 404);
  }
  return text("404 Not Found\n", 404);
}

// ---- listing ------------------------------------------------------------------------------------
async function listFolder(env, prefix) {
  const folders = [], files = [];
  let cursor;
  do {
    const r = await env.REPO.list({ prefix, delimiter: "/", cursor, limit: 1000 });
    for (const p of r.delimitedPrefixes || []) if (!HIDDEN.test(p)) folders.push(p.slice(prefix.length));
    for (const o of r.objects || []) {
      // A name with + is also kept with a space, for the clients that ask for it so; it is listed once.
      if (HIDDEN.test(o.key) || o.key.slice(prefix.length).includes(" ")) continue;
      files.push({ name: o.key.slice(prefix.length), size: o.size, modified: o.uploaded.toISOString() });
    }
    cursor = r.truncated ? r.cursor : undefined;
  } while (cursor);
  folders.sort();
  files.sort((a, b) => a.name.localeCompare(b.name));
  return { folders, files };
}

async function isFolder(env, key) {
  if (HIDDEN.test(key + "/")) return false;
  const r = await env.REPO.list({ prefix: key + "/", limit: 1 });
  return (r.objects || []).length > 0 || (r.delimitedPrefixes || []).length > 0;
}

async function everything(env) {
  const all = [];
  let cursor;
  do {
    const r = await env.REPO.list({ cursor, limit: 1000 });
    for (const o of r.objects || []) {
      if (HIDDEN.test(o.key) || o.key.split("/").pop().includes(" ")) continue;
      all.push([o.key, o.size, o.uploaded.toISOString()]);
    }
    cursor = r.truncated ? r.cursor : undefined;
  } while (cursor);
  return all;
}

// ---- packages -----------------------------------------------------------------------------------
async function indexJSON(env, name) {
  const obj = await env.REPO.get("x86_64/" + name);
  if (obj) return obj.json();
  const r = await fetch(GITHUB + name, { headers: { "user-agent": NAME } });
  if (!r.ok) throw new Error(String(r.status));
  return r.json();
}

function iso(seconds) { return seconds ? new Date(seconds * 1000).toISOString() : ""; }

async function packages(env) {
  try {
    const index = await indexJSON(env, "choutes-index.json");
    const list = (index.packages || []).map((p) => ({
      ...p, updated: iso(p.builddate), size: p.csize,
      download: `${HOST}/x86_64/${encodeURIComponent(p.filename)}`, signature: `${HOST}/x86_64/${encodeURIComponent(p.filename)}.sig`,
    }));
    return json({ repository: index.repository, arch: index.arch, updated: iso(index.updated), detailed: true, packages: list }, 200, 60);
  } catch (e) {
    return json({ error: "the list of packages is not available" }, 503);
  }
}

async function packageFiles(env, name) {
  try {
    const all = await indexJSON(env, "choutes-files.json");
    if (!Object.prototype.hasOwnProperty.call(all, name)) return json({ error: "unknown package" }, 404);
    return json({ name, files: all[name] }, 200, 60);
  } catch (e) {
    return json({ error: "the list of files is not available" }, 503);
  }
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.hostname === "www." + NAME) return Response.redirect(HOST + url.pathname + url.search, 301);
    const old = url.hostname !== NAME;      // repo.choutes.com
    if (!old) {
      // The addresses of the first mirror lists: /choutes/x86_64/FILE and /choutesos/x86_64/FILE.
      const m = url.pathname.match(/^\/(choutes|choutesos)\/x86_64\/(.+)$/);
      if (m) return Response.redirect(`${HOST}/x86_64/${m[2]}`, 301);
      if (/^\/(choutes|choutesos)\/?$/.test(url.pathname)) return Response.redirect(`${HOST}/x86_64/`, 301);
    }
    if (request.method !== "GET" && request.method !== "HEAD") {
      return new Response("405 Method Not Allowed\n", { status: 405, headers: { allow: "GET, HEAD" } });
    }
    let key;
    try { key = decodeURIComponent(url.pathname.slice(1)); } catch { return text("400 Bad Request\n", 400); }

    // The website of the mirror (at repo.choutes.com: sent to packages.choutes.com).
    const page = key === "" || key === "index.html" || key === "package.html" || key.endsWith("/");
    if (old && page) return Response.redirect(HOST + url.pathname + url.search, 301);
    if (key === "" || key === "index.html") return sitePage(request, env, "index.html");
    if (key === "package.html" || key === "robots.txt") return sitePage(request, env, key);
    if (key.startsWith("assets/")) {
      const asset = await serve(request, env, SITE + key, true);
      return asset ? relink(asset) : notFound(request, env, url, old);
    }
    if (key.startsWith("api/")) {
      if (key === "api/packages.json") return cached(ctx, "packages", 60, () => packages(env));
      let m = key.match(/^api\/files\/([a-z0-9@._+-]+)\.json$/);
      if (m) return cached(ctx, "files/" + m[1], 60, () => packageFiles(env, m[1]));
      if (key === "api/list") {
        let path = (url.searchParams.get("path") || "").replace(/^\/+/, "");
        if (path && !path.endsWith("/")) path += "/";
        if (HIDDEN.test(path)) return json({ error: "no such folder" }, 404);
        return cached(ctx, "list/" + path, 60, async () => {
          const r = await listFolder(env, path);
          if (path && !r.folders.length && !r.files.length) return json({ error: "no such folder" }, 404);
          return json({ path, ...r }, 200, 60);
        });
      }
      if (key === "api/search") {
        const words = (url.searchParams.get("q") || "").toLowerCase().split(/\s+/).filter(Boolean).slice(0, 6);
        if (!words.length || words.join("").length < 2) return json({ error: "a search needs at least 2 letters" }, 400);
        const allRes = await cached(ctx, "all", 300, async () => json(await everything(env), 200, 300));
        if (allRes.status !== 200) return json({ error: "the search is not available" }, 503);
        const all = await allRes.json();
        const results = [];
        let more = false;
        for (const [k, size, modified] of all) {
          const lk = k.toLowerCase();
          if (!words.every((w) => lk.includes(w))) continue;
          if (results.length >= 500) { more = true; break; }
          results.push({ key: k, size, modified });
        }
        return json({ q: words.join(" "), results, more }, 200, 60);
      }
      return json({ error: "unknown address" }, 404);
    }
    // A folder: the file list.
    if (key.endsWith("/")) {
      if (await isFolder(env, key.slice(0, -1))) return sitePage(request, env, "browse.html");
      return notFound(request, env, url, old);
    }

    // A file.
    const res = await serve(request, env, key, false);
    if (res) return res;
    let m = key.match(/^archive\/(repos\/\d{4}\/\d{2}\/\d{2}\/(core|extra|multilib)\/os\/x86_64\/[^/]+)$/);
    if (m) return Response.redirect(ARCHIVE + m[1].split("/").map(encodeURIComponent).join("/"), 302);
    m = key.match(/^x86_64\/([^/]+)$/);
    if (m) return Response.redirect(GITHUB + encodeURIComponent(m[1]), 302);
    if (await isFolder(env, key)) return Response.redirect(`${url.origin}/${key.split("/").map(encodeURIComponent).join("/")}/`, 301);
    return notFound(request, env, url, old);
  },
};
