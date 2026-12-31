// choutes.com (Cloudflare Pages): the pages, and /api/link, which checks a download link before the
// download starts. The browser cannot read the answer of another website, so this worker asks the
// download host and tells the page whether the link works. Only the links of the download page
// are checked (LINKS); nothing about the visitor is sent to the host.
const LINKS = ["https://sourceforge.net/projects/choutes-project/files/2026.11.28/choutes-project-2026.11.28-stable-x86_64.iso/download", "https://sourceforge.net/projects/choutes-project/files/2026.11.28/", "https://www.mediafire.com/folder/1qqgrrjvliosa/2026.11.28", "https://drive.google.com/drive/folders/1BNFvrvDOujTtSnHewXNxzLM-Vs-Wb8xk?usp=sharing", "https://gofile.io/d/NGnK4SdR", "https://mega.nz/folder/F7YyBRLC#5RSZS8GakhKJhAvc_2W2CA"];
// Which of the LINKS may be used now: SourceForge only. A closed server is refused here, whatever the page asks.
const OPEN = [false, false, false, false, false, false];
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

function esc(s) {
  return String(s == null ? "" : s).split("&").join("&amp;").split("<").join("&lt;").split(">").join("&gt;").split('"').join("&quot;");
}
function both(en, ms) {
  return ms && ms !== en ? '<span lang="en">' + esc(en) + '</span><span lang="ms">' + esc(ms) + "</span>" : esc(en);
}
async function latestNews(ctx) {
  const key = new Request("https://choutes.com/_cache/home-news?v=1");
  const hit = await caches.default.match(key);
  if (hit) return hit.json();
  let posts = [];
  try {
    const r = await fetch("https://blog.choutes.com/api/posts?limit=3", { headers: { "user-agent": "choutes.com" } });
    if (r.ok) posts = (await r.json()).posts || [];
  } catch (e) { posts = []; }
  ctx.waitUntil(caches.default.put(key, new Response(JSON.stringify(posts), { headers: { "content-type": "application/json", "cache-control": "public, max-age=" + (posts.length ? 300 : 60) } })));
  return posts;
}
// "Just now", "5 minutes ago", "2 hours ago", "3 days ago", "2 weeks ago"; after 30 days the date.
function ago(sec) {
  const s = Math.max(0, Math.floor(Date.now() / 1000) - sec);
  const n = function (v, one, many, ms) { return '<span lang="en">' + v + " " + (v === 1 ? one : many) + ' ago</span><span lang="ms">' + v + " " + ms + " lalu</span>"; };
  let text;
  if (s < 60) text = '<span lang="en">Just now</span><span lang="ms">Baru sahaja</span>';
  else if (s < 3600) text = n(Math.floor(s / 60), "minute", "minutes", "minit");
  else if (s < 86400) text = n(Math.floor(s / 3600), "hour", "hours", "jam");
  else if (s < 7 * 86400) text = n(Math.floor(s / 86400), "day", "days", "hari");
  else if (s < 30 * 86400) text = n(Math.floor(s / (7 * 86400)), "week", "weeks", "minggu");
  else {
    const d = new Date(sec * 1000);
    text = both(d.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" }),
                d.toLocaleDateString("ms-MY", { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" }));
  }
  return '<time datetime="' + new Date(sec * 1000).toISOString().slice(0, 10) + '">' + text + "</time>";
}
async function withNews(page, ctx) {
  const a = page.indexOf("<!--HOME-NEWS-->"), z = page.indexOf("<!--/HOME-NEWS-->");
  if (a < 0 || z < a) return page;
  const posts = await latestNews(ctx);
  if (!posts.length) return page;
  const cards = posts.map(function (p) {
    const day = ago(p.created_at);
    const cover = p.cover ? '<span class="hn-cover"><img src="' + esc(p.cover.indexOf("/assets/") === 0 ? p.cover : p.cover.indexOf("/") === 0 ? "https://blog.choutes.com" + p.cover : p.cover) + '" alt="" loading="lazy"></span>' : "";
    return '<a class="hn-card reveal" href="https://blog.choutes.com/p/' + encodeURIComponent(p.slug) + '">' + cover + '<span class="hn-body"><span class="news-date">' + day + "</span>" +
      "<strong>" + both(p.title_en, p.title_ms) + "</strong>" + (p.summary_en ? '<span class="hn-sum">' + both(p.summary_en, p.summary_ms) + "</span>" : "") +
      '<span class="hn-more"><span lang="en">Read on the blog</span><span lang="ms">Baca di blog</span> &rarr;</span></span></a>';
  }).join("");
  return page.slice(0, a) + "<!--HOME-NEWS-->" + cards + page.slice(z);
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
    let out = new Response(res.body, res);
    // The home page shows the latest posts of blog.choutes.com (read on the server, kept for 5 minutes).
    if ((url.pathname === "/" || url.pathname === "/index.html") && (out.headers.get("content-type") || "").startsWith("text/html")) {
      const page = await out.text();
      out = new Response(await withNews(page, ctx), out);
    }
    for (const [k, v] of Object.entries(SECURITY)) out.headers.set(k, v);
    const type = out.headers.get("content-type") || "";
    if (type.startsWith("text/html")) out.headers.set("cache-control", "no-cache");
    // The frame of blog.choutes.com is a template, not a page of its own.
    if (url.pathname === "/blog-shell.html" || url.pathname === "/blog-shell") out.headers.set("x-robots-tag", "noindex");
    else if (url.pathname.startsWith("/assets/")) out.headers.set("cache-control", "public, max-age=604800");
    // The country of the visitor (the two letters Cloudflare gives every request; nothing is kept):
    // the page uses it to choose English, Malay, or Chinese until the visitor chooses a language.
    if (type.startsWith("text/html") && url.pathname !== "/blog-shell.html" && url.pathname !== "/blog-shell") {
      const cc = String((request.cf && request.cf.country) || "").replace(/[^A-Z]/g, "").slice(0, 2);
      out = new HTMLRewriter().on("html", { element(e) { e.setAttribute("data-cc", cc); } }).transform(out);
    }
    return out;
  },
};
