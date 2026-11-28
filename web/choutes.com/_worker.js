// choutes.com (Cloudflare Pages): the pages, and /api/link, which checks a download link before the
// download starts. The browser cannot read the answer of another website, so this worker asks the
// download host and tells the page whether the link works. Only the links of the download page
// are checked (LINKS); nothing about the visitor is sent to the host.
const LINKS = ["https://sourceforge.net/projects/choutes-project/files/2026.11.28/choutes-project-2026.11.28-stable-x86_64.iso/download", "https://sourceforge.net/projects/choutes-project/files/2026.11.28/", "https://www.mediafire.com/folder/1qqgrrjvliosa/2026.11.28", "https://drive.google.com/drive/folders/1BNFvrvDOujTtSnHewXNxzLM-Vs-Wb8xk?usp=sharing", "https://gofile.io/d/NGnK4SdR", "https://mega.nz/folder/F7YyBRLC#5RSZS8GakhKJhAvc_2W2CA"];
// Which of the LINKS may be used now: SourceForge only. A closed server is refused here, whatever the page asks.
const OPEN = [true, true, true, true, true, true];
const SECURITY = {
  "x-content-type-options": "nosniff",
  "referrer-policy": "strict-origin-when-cross-origin",
  "permissions-policy": "camera=(), microphone=(), geolocation=(), interest-cohort=()",
};

function json(body, maxAge) {
  return new Response(JSON.stringify(body), { headers: {
    "content-type": "application/json; charset=utf-8", "cache-control": `public, max-age=${maxAge}`, ...SECURITY } });
}

async function check(index, ctx) {
  const url = LINKS[index];
  const cache = caches.default;
  const key = new Request(`https://choutes.com/api/link?s=${index}&v=${encodeURIComponent(url)}`);
  const hit = await cache.match(key);
  if (hit) return hit;
  let status = 0;
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), 8000);
  try {
    const r = await fetch(url, { method: "GET", redirect: "manual", signal: ctl.signal, headers: {
      "user-agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36",
      "accept": "text/html,application/xhtml+xml,*/*;q=0.8" } });
    status = r.status;
    if (r.body) r.body.cancel();
  } catch (e) {
    status = 0;
  }
  clearTimeout(timer);
  // 404, 410, other client errors, and server errors (500, 502, 503, ...): the link does not work.
  // 401, 403, 405, and 429 come from the protection of some hosts against automated requests: a
  // person in a browser still gets the file, so they count as working. No answer at all: unknown.
  const bad = status >= 400 && ![401, 403, 405, 429].includes(status);
  const res = json({ ok: !bad, status }, bad ? 60 : 300);
  ctx.waitUntil(cache.put(key, res.clone()));
  return res;
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    // News & Updates is blog.choutes.com.
    if (url.pathname === "/whats-new.html" || url.pathname === "/whats-new") return Response.redirect("https://blog.choutes.com/", 301);
    if (url.pathname === "/api/link") {
      const index = parseInt(url.searchParams.get("s") || "-1", 10) + 1;
      if (!(index >= 0 && index < LINKS.length)) return json({ ok: false, status: 400 }, 0);
      // A server that is closed for now: its link is not approved (the page says it is unavailable).
      if (!OPEN[index]) return json({ ok: false, status: 503 }, 0);
      return check(index, ctx);
    }
    const res = await env.ASSETS.fetch(request);
    const out = new Response(res.body, res);
    for (const [k, v] of Object.entries(SECURITY)) out.headers.set(k, v);
    const type = out.headers.get("content-type") || "";
    if (type.startsWith("text/html")) out.headers.set("cache-control", "no-cache");
    // The frame of blog.choutes.com is a template, not a page of its own.
    if (url.pathname === "/blog-shell.html" || url.pathname === "/blog-shell") out.headers.set("x-robots-tag", "noindex");
    else if (url.pathname.startsWith("/assets/")) out.headers.set("cache-control", "public, max-age=604800");
    return out;
  },
};
