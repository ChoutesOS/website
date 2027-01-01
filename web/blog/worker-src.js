// blog.choutes.com: News & Updates of ChoutesOS (Worker choutes-blog).
//   Posts: written by the maintainer on /admin (Cloudflare Access: only the maintainer can open it),
//   with pictures (R2 bucket choutes-blog), in English and Malay.
//   Readers: like, dislike, and share a post. There are no reader accounts and no comments. One like or
//   dislike per post for each browser (a random number in a cookie) or connection (a keyed hash of the IP
//   address; the address itself is not kept).
//   The design (header, footer, styles) is the one of choutes.com: /blog-shell.html of choutes.com,
//   and /assets/* from choutes.com through this Worker.
// Bindings: DB (D1 choutes-blog), IMG (R2 choutes-blog), PEPPER (secret), RL (rate limit), ACCESS_AUD.
import CLIENT_JS from "./client.js.txt";
import ADMIN_JS from "./admin.js.txt";
import BLOG_CSS from "./blog.css.txt";

const SITE = "https://choutes.com";
const HOST = "https://blog.choutes.com";
const TEAM = "red-feather-63c2.cloudflareaccess.com";
const DISCORD = "https://discord.gg/nYdsKv7Fra";
const V = "18";                      // version of the client files and of the edge cache keys
const DAY = 86400;
const SECURITY = {
  "strict-transport-security": "max-age=31536000",
  "x-content-type-options": "nosniff",
  "referrer-policy": "strict-origin-when-cross-origin",
  "permissions-policy": "camera=(), microphone=(), geolocation=(), payment=(), usb=(), serial=(), bluetooth=(), hid=(), display-capture=(), interest-cohort=()",
  "x-frame-options": "SAMEORIGIN",
  "cross-origin-opener-policy": "same-origin-allow-popups",
  "x-permitted-cross-domain-policies": "none",
};
// The cookie: "__Host-" keeps it on blog.choutes.com only, over HTTPS; Strict: never sent by other websites.
const ANON = "__Host-cb_anon";

// ---- small helpers -------------------------------------------------------------------------------
const now = () => Math.floor(Date.now() / 1000);
function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}
// Chinese (Simplified) of the texts of the pages; a text without one is shown in English.
const ZH = /*ZH*/{};
const ZH_UNESC = (x) => String(x).replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
function t3(en, ms, zh) { return `<span lang="en" data-hz>${en}</span><span lang="ms">${ms}</span><span lang="zh">${zh}</span>`; }
function t(en, ms) {
  const z = ZH[en] || ZH[ZH_UNESC(en)];
  if (z) return `<span lang="en" data-hz>${en}</span><span lang="ms">${ms}</span><span lang="zh">${z}</span>`;
  return `<span lang="en">${en}</span><span lang="ms">${ms}</span>`;
}
function json(body, status, extra) {
  return new Response(JSON.stringify(body), { status: status || 200, headers: {
    "content-type": "application/json; charset=utf-8", "cache-control": "no-store", ...SECURITY, ...(extra || {}) } });
}
function fail(status, en, ms, more) { return json({ error: en, error_ms: ms || en, ...(more || {}) }, status); }
async function sha256(text) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
function randomBytes(n) { const a = new Uint8Array(n); crypto.getRandomValues(a); return a; }
function b64url(bytes) { return btoa(String.fromCharCode(...bytes)).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); }
function dateText(sec) {
  const d = new Date(sec * 1000);
  const en = d.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" });
  const ms = d.toLocaleDateString("ms-MY", { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" });
  const zh = d.toLocaleDateString("zh-CN", { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" });
  return t3(esc(en), esc(ms), esc(zh));
}
// When a post was written, the way search engines show it: "2 hours ago", "3 days ago", "2 weeks ago";
// after 30 days the date. The page updates it every minute (data-ts).
function ago(sec) {
  const s = Math.max(0, now() - sec);
  const ZHU = { minit: "分钟", jam: "小时", hari: "天", minggu: "周" };
  const n = (v, one, many, ms) => t3(`${v} ${v === 1 ? one : many} ago`, `${v} ${ms} lalu`, `${v} ${ZHU[ms]}前`);
  let text;
  if (s < 60) text = t("Just now", "Baru sahaja");
  else if (s < 3600) text = n(Math.floor(s / 60), "minute", "minutes", "minit");
  else if (s < DAY) text = n(Math.floor(s / 3600), "hour", "hours", "jam");
  else if (s < 7 * DAY) text = n(Math.floor(s / DAY), "day", "days", "hari");
  else if (s < 30 * DAY) text = n(Math.floor(s / (7 * DAY)), "week", "weeks", "minggu");
  else text = dateText(sec);
  return `<time datetime="${new Date(sec * 1000).toISOString().slice(0, 10)}" data-ts="${sec}">${text}</time>`;
}
// A change (POST) must come from a page of blog.choutes.com itself: never from another website.
function sameOrigin(request) {
  const o = request.headers.get("origin"), site = request.headers.get("sec-fetch-site");
  if (site && site !== "same-origin") return false;
  return o ? o === HOST : !site;
}
// ---- Markdown (posts written on /admin) ------------------------------------------------------------
function inline(s) {
  // s is already escaped
  s = s.replace(/`([^`]+)`/g, "<code>$1</code>");
  s = s.replace(/!\[([^\]]*)\]\(((?:https:\/\/|\/)[^\s)]+)\)/g, (m, alt, url) => `<img src="${url}" alt="${alt}" loading="lazy">`);
  s = s.replace(/\[([^\]]+)\]\(((?:https?:\/\/|\/|mailto:|#)[^\s)]+)\)/g, (m, txt, url) => {
    const ext = /^https?:\/\//.test(url) && !url.startsWith(HOST) ? ' target="_blank" rel="noopener"' : "";
    return `<a href="${url}"${ext}>${txt}</a>`;
  });
  s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/(^|[^*])\*([^*\s][^*]*)\*/g, "$1<em>$2</em>");
  return s;
}
function markdown(src) {
  const lines = esc(String(src || "").replace(/\r\n?/g, "\n")).split("\n");
  const out = [];
  let i = 0;
  while (i < lines.length) {
    const l = lines[i];
    if (/^```/.test(l)) {
      const code = [];
      i++;
      while (i < lines.length && !/^```/.test(lines[i])) code.push(lines[i++]);
      i++;
      out.push(`<pre><code>${code.join("\n")}</code></pre>`);
      continue;
    }
    let m = l.match(/^(#{1,3})\s+(.*)$/);
    if (m) { const n = m[1].length + 1; out.push(`<h${n}>${inline(m[2])}</h${n}>`); i++; continue; }
    if (/^\s*[-*]\s+/.test(l)) {
      const items = [];
      while (i < lines.length && /^\s*[-*]\s+/.test(lines[i])) items.push(`<li>${inline(lines[i++].replace(/^\s*[-*]\s+/, ""))}</li>`);
      out.push(`<ul>${items.join("")}</ul>`);
      continue;
    }
    if (/^\s*\d+[.)]\s+/.test(l)) {
      const items = [];
      while (i < lines.length && /^\s*\d+[.)]\s+/.test(lines[i])) items.push(`<li>${inline(lines[i++].replace(/^\s*\d+[.)]\s+/, ""))}</li>`);
      out.push(`<ol>${items.join("")}</ol>`);
      continue;
    }
    if (/^&gt;\s?/.test(l)) {
      const q = [];
      while (i < lines.length && /^&gt;\s?/.test(lines[i])) q.push(inline(lines[i++].replace(/^&gt;\s?/, "")));
      out.push(`<blockquote><p>${q.join("<br>")}</p></blockquote>`);
      continue;
    }
    if (/^---+\s*$/.test(l)) { out.push("<hr>"); i++; continue; }
    if (!l.trim()) { i++; continue; }
    const para = [];
    while (i < lines.length && lines[i].trim() && !/^(#{1,3}\s|```|\s*[-*]\s+|\s*\d+[.)]\s+|&gt;|---+\s*$)/.test(lines[i])) para.push(inline(lines[i++]));
    const only = para.length === 1 && /^<img [^>]+>$/.test(para[0]);
    out.push(only ? `<figure>${para[0]}</figure>` : `<p>${para.join("<br>")}</p>`);
  }
  return out.join("\n");
}
function bodyHTML(post) {
  const one = (text) => (post.format === "html" ? String(text || "") : markdown(text));
  if (post.body_ms && post.body_ms.trim()) return `<div lang="en">${one(post.body_en)}</div><div lang="ms">${one(post.body_ms)}</div>`;
  return one(post.body_en);
}
function both(en, ms) { return ms && ms.trim() && ms.trim() !== en.trim() ? t(esc(en), esc(ms)) : esc(en); }

// ---- the page frame --------------------------------------------------------------------------------
const FALLBACK_SHELL = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@TITLE@@ — ChoutesOS</title><meta name="description" content="@@DESC@@"><link rel="canonical" href="https://blog.choutes.com/@@PATH@@">
<link rel="stylesheet" href="/assets/css/site.css"><link rel="icon" href="/assets/img/icon.svg" type="image/svg+xml"></head>
<body><header class="site-header"><div class="wrap bar"><a class="brand" href="https://choutes.com/"><img class="logo-dark" src="/assets/img/logo-white.png" width="129" height="44" alt="ChoutesOS"><img class="logo-light" src="/assets/img/logo-dark.png" width="129" height="44" alt="ChoutesOS"></a></div></header>
<main id="main">@@BODY@@</main><script src="/assets/js/site.js" defer></script></body></html>`;

async function shell(ctx) {
  const key = new Request(`${HOST}/_cache/${V}/shell`);
  const hit = await caches.default.match(key);
  if (hit) return hit.text();
  let text = FALLBACK_SHELL;
  try {
    const r = await fetch(`${SITE}/blog-shell.html`, { cf: { cacheTtl: 300 } });
    if (r.ok) {
      const s = await r.text();
      if (s.includes("@@BODY@@")) text = s;
    }
  } catch (e) { /* the fallback frame */ }
  ctx.waitUntil(caches.default.put(key, new Response(text, { headers: { "cache-control": "public, max-age=300" } })));
  return text;
}

// Content Security Policy: only this site and the pictures of choutes.com; inline scripts of the frame are
// allowed by their hash.
async function csp(html) {
  const hashes = [];
  const re = /<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g;
  let m;
  while ((m = re.exec(html))) {
    const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(m[1]));
    hashes.push(`'sha256-${btoa(String.fromCharCode(...new Uint8Array(d)))}'`);
  }
  return [`default-src 'self'`, `script-src 'self' https://choutes.com ${hashes.join(" ")}`, `style-src 'self' 'unsafe-inline'`,
    `img-src 'self' data: https://choutes.com`, `font-src 'self'`, `connect-src 'self'`, `frame-src 'none'`,
    `form-action 'self'`, `base-uri 'self'`, `object-src 'none'`, `frame-ancestors 'self'`, `worker-src 'none'`, `manifest-src 'self'`, `upgrade-insecure-requests`].join("; ");
}

async function page(ctx, { title, titleMs, desc, path, body, status, noindex, image }) {
  let s = await shell(ctx);
  const ttl = esc(title), ttlMs = esc(titleMs || title);
  s = s.split("@@TITLE_MS@@").join(ttlMs).split("@@TITLE@@").join(ttl).split("@@DESC@@").join(esc(desc || ""))
       .split("@@PATH@@").join(esc(path || ""));
  if (image) s = s.replace(/https:\/\/choutes\.com\/assets\/img\/og-image\.jpg/g, image.startsWith("/") ? HOST + image : image);
  if (noindex && !s.includes('name="robots"')) s = s.replace("</head>", '<meta name="robots" content="noindex">\n</head>');
  s = s.replace("</head>", `<link rel="stylesheet" href="/static/blog.css?v=${V}">\n<link rel="alternate" type="application/rss+xml" title="ChoutesOS News &amp; Updates" href="/feed.xml">\n</head>`);
  // The loading screen comes from choutes.com itself, so its pictures are the ones the browser has already.
  s = s.replace('src="/assets/js/splash.js', 'src="https://choutes.com/assets/js/splash.js');
  s = s.replace("@@BODY@@", body);
  return new Response(s, { status: status || 200, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-cache",
    "content-security-policy": await csp(s), ...SECURITY } });
}

function head(eyebrowEn, eyebrowMs, h1, lead) {
  return `<section class="page-head bl-head"><div class="wrap"><span class="eyebrow">${t(eyebrowEn, eyebrowMs)}</span><h1>${h1}</h1>${lead ? `<p class="lead">${lead}</p>` : ""}</div></section>`;
}

function today() {
  const d = new Date();
  const o = { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" };
  return t3(esc(d.toLocaleDateString("en-GB", o)), esc(d.toLocaleDateString("ms-MY", o)), esc(d.toLocaleDateString("zh-CN", o)));
}
function masthead(q, small) {
  return `<section class="bl-mast${small ? " small" : ""}"><div class="wrap">
    <div class="bl-mast-top"><span>${today()}</span><span class="bl-mast-links"><a href="/feed.xml">RSS</a></span></div>
    <a class="bl-mast-title" href="/"><span>ChoutesOS</span> <b>${t("News", "Berita")}</b></a>
    <div class="bl-mast-bar"><span class="bl-mast-sub">${t("New versions, updates, and what is coming", "Versi baharu, kemas kini, dan apa yang akan datang")}</span>
    <form class="bl-search" action="/" role="search"><input type="search" name="q" value="${esc(q || "")}" placeholder="Search the news" data-placeholder-en="Search the news" data-placeholder-ms="Cari berita" aria-label="Search the news"><button class="btn btn-light btn-small" type="submit">${t("Search", "Cari")}</button></form></div>
  </div></section>`;
}

const SIDE = `<aside class="bl-side">
  <div class="bl-box"><h2>${t("Report a problem", "Laporkan masalah")}</h2>
    <p>${t("The fastest way is the #bug-reports channel on Discord. GitHub issues work too.", "Cara paling pantas ialah saluran #bug-reports di Discord. Isu GitHub juga boleh digunakan.")}</p>
    <div class="bl-links"><a class="btn btn-light btn-small" href="${DISCORD}" target="_blank" rel="noopener">Discord</a>
    <a class="btn btn-glass btn-small" href="https://github.com/ChoutesOS/ChoutesOS/issues/new?template=bug_report.yml" target="_blank" rel="noopener">GitHub</a></div></div>
  <div class="bl-box bl-box-review"><h2>${t("Rate ChoutesOS", "Nilai ChoutesOS")}</h2>
    <div class="bl-stars" aria-hidden="true">${'<svg viewBox="0 0 24 24"><path d="M12 2.8l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.3l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9z"/></svg>'.repeat(5)}</div>
    <p>${t("Tried it? A review on DistroScope or SourceForge takes a minute and helps other people find ChoutesOS.", "Sudah mencuba? Ulasan di DistroScope atau SourceForge hanya seminit dan membantu orang lain menemui ChoutesOS.")}</p>
    <div class="bl-links"><a class="btn btn-light btn-small" href="https://www.distroscope.com/en/distro/choutes-os/" target="_blank" rel="noopener">DistroScope</a>
    <a class="btn btn-glass btn-small" href="https://sourceforge.net/projects/choutes-project/reviews/" target="_blank" rel="noopener">SourceForge</a></div></div>
  <div class="bl-box"><h2>${t("Download", "Muat turun")}</h2>
    <p>${t("The newest version of ChoutesOS.", "Versi terbaharu ChoutesOS.")}</p>
    <a class="btn btn-glass btn-small" href="${SITE}/download.html">${t("Download ChoutesOS", "Muat turun ChoutesOS")}</a></div>
</aside>`;

// Likes and dislikes of a post.
const RX = (id, v) => `(SELECT COUNT(*) FROM anon_reactions WHERE kind='post' AND target_id=${id} AND value=${v})`;
const COUNTS = `${RX("p.id", 1)} AS likes, ${RX("p.id", -1)} AS dislikes`;
// A post without a picture gets a cover of its own: the ChoutesOS mark, and the version in its title.
function cover(p, cls) {
  if (p.cover) return `<a class="${cls}" href="/p/${esc(p.slug)}" tabindex="-1" aria-hidden="true"><img src="${esc(p.cover)}" alt="" loading="lazy"></a>`;
  const ver = (String(p.title_en || "").match(/\d{4}\.\d{2}\.\d{2}/) || String(p.slug || "").match(/\d{4}\.\d{2}\.\d{2}/) || [""])[0];
  return `<a class="${cls} bl-ph bl-ph-${(p.id || 0) % 4}" href="/p/${esc(p.slug)}" tabindex="-1" aria-hidden="true"><span class="bl-ph-in"><img src="/assets/img/icon.svg" alt="" width="44" height="44">
    <span><b>ChoutesOS</b>${ver ? `<em>${esc(ver)}</em>` : `<em>${t("News", "Berita")}</em>`}</span></span></a>`;
}
const I_UP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 11v9H4v-9zM7 11l4-8a2 2 0 012 2v4h5.5a2 2 0 012 2.3l-1.2 7A2 2 0 0117.3 20H7"/></svg>';
const I_DOWN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17 13V4h3v9zM17 13l-4 8a2 2 0 01-2-2v-4H5.5a2 2 0 01-2-2.3l1.2-7A2 2 0 016.7 4H17"/></svg>';
const I_SHARE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 15V4M8 7.5L12 3.5l4 4M6 11H5v9h14v-9h-1"/></svg>';
function stats(p) {
  return `<span class="bl-stats"><span title="Likes">${I_UP}${p.likes || 0}</span><span title="Dislikes">${I_DOWN}${p.dislikes || 0}</span></span>`;
}
function lead(p) {
  return `<article class="bl-lead">${cover(p, "bl-lead-img")}<div class="bl-lead-text"><span class="bl-kicker">${t("Latest", "Terkini")} · ${ago(p.created_at)}</span>
    <h2><a href="/p/${esc(p.slug)}">${both(p.title_en, p.title_ms)}</a></h2>${p.summary_en ? `<p>${both(p.summary_en, p.summary_ms)}</p>` : ""}
    <div class="bl-meta"><a class="bl-more" href="/p/${esc(p.slug)}">${t("Read the story", "Baca berita")} →</a>${stats(p)}</div></div></article>`;
}
function tile(p) {
  return `<article class="bl-tile">${cover(p, "bl-tile-img")}<span class="bl-kicker">${ago(p.created_at)}</span>
    <h3><a href="/p/${esc(p.slug)}">${both(p.title_en, p.title_ms)}</a></h3>${p.summary_en ? `<p>${both(p.summary_en, p.summary_ms)}</p>` : ""}${stats(p)}</article>`;
}
function row(p) {
  return `<article class="bl-row"><span class="bl-kicker">${ago(p.created_at)}</span><div><h3><a href="/p/${esc(p.slug)}">${both(p.title_en, p.title_ms)}</a></h3>
    ${p.summary_en ? `<p>${both(p.summary_en, p.summary_ms)}</p>` : ""}</div>${cover(p, "bl-row-img")}</article>`;
}

async function listPage(request, env, ctx) {
  const url = new URL(request.url);
  const n = Math.max(1, parseInt(url.searchParams.get("page") || "1", 10) || 1);
  const q = (url.searchParams.get("q") || "").trim().slice(0, 60);
  const front = n === 1 && !q;
  const per = front ? 24 : 20;
  const offset = front ? 0 : 24 + (n - 2) * 20;
  const where = q ? "AND (title_en LIKE ?1 OR title_ms LIKE ?1 OR summary_en LIKE ?1 OR summary_ms LIKE ?1 OR body_en LIKE ?1 OR body_ms LIKE ?1)" : "";
  const rows = (await env.DB.prepare(`SELECT p.*, ${COUNTS} FROM posts p WHERE published=1 ${where} ORDER BY created_at DESC LIMIT ${per + 1} OFFSET ${q ? (n - 1) * 20 : Math.max(0, offset)}`)
    .bind(...(q ? [`%${q}%`] : [])).all()).results;
  const more = rows.length > per;
  const list = rows.slice(0, per);
  let main;
  if (!list.length) {
    main = `<p class="bl-empty">${q ? t("No post matches your search.", "Tiada hantaran sepadan dengan carian anda.") : t("No posts yet.", "Belum ada hantaran.")}</p>`;
  } else if (front) {
    const top = list.slice(1, 4), rest = list.slice(4);
    main = lead(list[0]) +
      (top.length ? `<h2 class="bl-section-title">${t("Top stories", "Berita utama")}</h2><div class="bl-tiles">${top.map(tile).join("")}</div>` : "") +
      (rest.length ? `<div class="bl-columns"><div><h2 class="bl-section-title">${t("More news", "Berita lain")}</h2><div class="bl-rows">${rest.map(row).join("")}</div></div>${SIDE}</div>` : `<div class="bl-columns"><div></div>${SIDE}</div>`);
  } else {
    main = `<div class="bl-columns"><div>${q ? `<h2 class="bl-section-title">${t("Search", "Carian")}: “${esc(q)}”</h2>` : `<h2 class="bl-section-title">${t("Older news", "Berita lama")}</h2>`}<div class="bl-rows">${list.map(row).join("")}</div></div>${SIDE}</div>`;
  }
  const qs = (k) => `?${q ? "q=" + encodeURIComponent(q) + "&" : ""}page=${k}`;
  const pager = (n > 1 || more) ? `<nav class="bl-pager">${n > 1 ? `<a class="btn btn-glass btn-small" href="${n === 2 && !q ? "/" : qs(n - 1)}">← ${t("Newer", "Lebih baharu")}</a>` : "<span></span>"}${more ? `<a class="btn btn-glass btn-small" href="${qs(n + 1)}">${t("Older", "Lebih lama")} →</a>` : ""}</nav>` : "";
  const body = masthead(q, false) + `<section class="section bl-section"><div class="wrap">${main}${pager}</div></section>
    <script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: "News & Updates", titleMs: "Berita & Kemas Kini", desc: "News and updates of ChoutesOS: new versions, the updates for installed computers, and what is coming.", path: n > 1 || q ? qs(n) : "", body });
}

function readingTime(html) {
  const words = String(html || "").replace(/<span lang="ms">[\s\S]*?<\/span>|<div lang="ms">[\s\S]*?<\/div>/g, "").replace(/<[^>]+>/g, " ").split(/\s+/).filter(Boolean).length;
  const m = Math.max(1, Math.round(words / 200));
  return t3(`${m} min read`, `${m} min bacaan`, `阅读约 ${m} 分钟`);
}

// The like and dislike buttons; blog.js marks the choice of this reader.
function reactBar(p) {
  const b = (v, icon, n, label) => `<button type="button" class="bl-rx-btn" data-v="${v}" aria-pressed="false" aria-label="${label}" title="${label}">${icon}<b>${n || 0}</b></button>`;
  return `<span class="bl-rx" data-id="${p.id}">${b(1, I_UP, p.likes, "Like")}${b(-1, I_DOWN, p.dislikes, "Dislike")}</span>`;
}

async function postPage(env, ctx, slug) {
  const p = await env.DB.prepare(`SELECT p.*, ${COUNTS} FROM posts p WHERE slug=?1 AND published=1`).bind(slug).first();
  if (!p) return notFound(ctx);
  const html = bodyHTML(p);
  const hero = p.cover && !html.includes(p.cover.replace(/\.webp$/, "")) ? `<figure class="bl-hero"><img src="${esc(p.cover)}" alt=""></figure>` : "";
  const others = (await env.DB.prepare(`SELECT p.*, ${COUNTS} FROM posts p WHERE published=1 AND id<>?1 ORDER BY created_at DESC LIMIT 3`).bind(p.id).all()).results;
  const newer = await env.DB.prepare("SELECT slug, title_en, title_ms FROM posts WHERE published=1 AND created_at>?1 ORDER BY created_at ASC LIMIT 1").bind(p.created_at).first();
  const older = await env.DB.prepare("SELECT slug, title_en, title_ms FROM posts WHERE published=1 AND created_at<?1 ORDER BY created_at DESC LIMIT 1").bind(p.created_at).first();
  const nav = (newer || older) ? `<nav class="bl-prevnext">${older ? `<a href="/p/${esc(older.slug)}"><small>← ${t("Older", "Lebih lama")}</small>${both(older.title_en, older.title_ms)}</a>` : "<span></span>"}${newer ? `<a class="next" href="/p/${esc(newer.slug)}"><small>${t("Newer", "Lebih baharu")} →</small>${both(newer.title_en, newer.title_ms)}</a>` : ""}</nav>` : "";
  const body = masthead("", true) + `<section class="section bl-section bl-post-section"><div class="wrap"><div class="bl-columns"><div class="bl-main">
    <article class="bl-post" data-post="${p.id}">
      <div class="bl-post-head"><span class="bl-kicker">${ago(p.created_at)} · ${readingTime(html)}${p.updated_at > p.created_at + DAY ? ` · ${t("updated", "dikemas kini")} ${ago(p.updated_at)}` : ""}</span>
      <h1>${both(p.title_en, p.title_ms)}</h1>${p.summary_en ? `<p class="bl-standfirst">${both(p.summary_en, p.summary_ms)}</p>` : ""}
      <div class="bl-byline"><img src="/assets/img/icon.svg" alt="" width="28" height="28"><span>ChoutesOS</span></div></div>
      ${hero}
      <div class="bl-body">${html}</div>
      <div class="bl-react" data-id="${p.id}"><span class="bl-rx-label">${t("Was this helpful?", "Adakah ini membantu?")}</span><span class="bl-rx-slot">${reactBar(p)}</span>
        <button type="button" class="bl-share" data-url="${HOST}/p/${esc(p.slug)}" data-title="${esc(p.title_en)}" data-title-ms="${esc(p.title_ms || p.title_en)}">${I_SHARE}<span>${t3("Share", "Kongsi", "分享")}</span></button></div>
    </article>
    ${nav}
    </div>${SIDE}</div>
    ${others.length ? `<h2 class="bl-section-title">${t("More news", "Berita lain")}</h2><div class="bl-tiles">${others.map(tile).join("")}</div>` : ""}
    </div></section>
    <script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: p.title_en, titleMs: p.title_ms || p.title_en, desc: p.summary_en || p.title_en, path: `p/${p.slug}`, body, image: p.cover });
}

const ICON_RSS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19h.01M5 11a8 8 0 018 8M5 4a15 15 0 0115 15"/></svg>';

async function adminPage(ctx) {
  const body = head("Admin", "Admin", "News &amp; Updates: admin", "") +
    `<section class="section bl-section"><div class="wrap"><div id="bl-admin"><p class="bl-muted">Loading…</p></div></div></section>
    <script src="/static/admin.js?v=${V}" defer></script>`;
  return page(ctx, { title: "Admin", desc: "", path: "admin", body, noindex: true });
}

async function notFound(ctx) {
  return page(ctx, { title: "Page not found", titleMs: "Halaman tidak ditemui", desc: "This page does not exist.", path: "", status: 404, noindex: true,
    body: masthead("", true) + head("News &amp; Updates", "Berita &amp; Kemas Kini", t("Page not found", "Halaman tidak ditemui"),
      t('This page does not exist. <a href="/">See all news</a>.', 'Halaman ini tidak wujud. <a href="/">Lihat semua berita</a>.')) });
}

// The feed: XML for feed readers; a browser that opens the address gets a page that explains it.
async function feed(request, env, ctx) {
  const rows = (await env.DB.prepare("SELECT * FROM posts WHERE published=1 ORDER BY created_at DESC LIMIT 20").all()).results;
  const browser = request.headers.get("sec-fetch-dest") === "document" && !new URL(request.url).searchParams.has("xml");
  if (browser) {
    const list = rows.map(row).join("");
    const body = masthead("", true) + `<section class="section bl-section"><div class="wrap"><div class="bl-columns"><div>
      <div class="bl-feed-head"><span class="bl-ico big">${ICON_RSS}</span><div><h1>${t("Follow the news", "Ikuti berita")}</h1>
      <p class="bl-muted">${t("This is the RSS feed of the news of ChoutesOS. Add its address to a feed reader app, and every new post appears there by itself. No e-mail is needed.",
        "Ini suapan RSS berita ChoutesOS. Tambah alamatnya ke aplikasi pembaca suapan, dan setiap hantaran baharu muncul di sana dengan sendirinya. Tiada e-mel diperlukan.")}</p></div></div>
      <div class="bl-feed-url"><code>${HOST}/feed.xml</code><button type="button" class="btn btn-light btn-small" data-copy="${HOST}/feed.xml">${t("Copy the address", "Salin alamat")}</button>
      <a class="btn btn-glass btn-small" href="/feed.xml?xml">${t("View the XML", "Lihat XML")}</a></div>
      <h2 class="bl-section-title">${t("In the feed now", "Dalam suapan sekarang")}</h2><div class="bl-rows">${list}</div></div>${SIDE}</div></div></section>
      <script src="/static/blog.js?v=${V}" defer></script>`;
    return page(ctx, { title: "RSS feed", titleMs: "Suapan RSS", desc: "The RSS feed of the news of ChoutesOS.", path: "feed.xml", body, noindex: true });
  }
  const items = rows.map((p) => `
  <item>
    <title>${esc(p.title_en)}</title>
    <link>${HOST}/p/${esc(p.slug)}</link>
    <guid isPermaLink="true">${HOST}/p/${esc(p.slug)}</guid>
    <pubDate>${new Date(p.created_at * 1000).toUTCString()}</pubDate>
    <description>${esc(p.summary_en || "")}</description>${p.cover ? `
    <enclosure url="${esc(p.cover.startsWith("/assets/") ? SITE + p.cover : p.cover.startsWith("/") ? HOST + p.cover : p.cover)}" type="image/${p.cover.endsWith(".png") ? "png" : p.cover.endsWith(".jpg") ? "jpeg" : "webp"}" length="0"/>` : ""}
  </item>`).join("");
  const last = rows.length ? new Date(Math.max(...rows.map((p) => p.updated_at || p.created_at)) * 1000).toUTCString() : new Date().toUTCString();
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>ChoutesOS News &amp; Updates</title>
  <link>${HOST}/</link>
  <atom:link href="${HOST}/feed.xml" rel="self" type="application/rss+xml"/>
  <description>New versions, updates, and what is coming for ChoutesOS.</description>
  <language>en</language>
  <lastBuildDate>${last}</lastBuildDate>
  <image><url>${SITE}/assets/img/apple-touch-icon.png</url><title>ChoutesOS News &amp; Updates</title><link>${HOST}/</link></image>${items}
</channel>
</rss>
`, { headers: { "content-type": "application/rss+xml; charset=utf-8", "cache-control": "public, max-age=300", "vary": "sec-fetch-dest", "x-content-type-options": "nosniff" } });
}

// ---- readers: likes and dislikes, without an account ---------------------------------------------------
function cookieValue(request, name) {
  const m = (request.headers.get("cookie") || "").match(new RegExp("(?:^|; )" + name + "=([^;]*)"));
  return m ? m[1] : null;
}
// The limit per connection (the binding RL keeps nothing).
async function limited(env, request) {
  if (!env.RL) return false;
  const { success } = await env.RL.limit({ key: "react:" + (request.headers.get("cf-connecting-ip") || "-") });
  return !success;
}
async function anonId(request, env) {
  const raw = cookieValue(request, ANON);
  return raw && /^[A-Za-z0-9_-]{32}$/.test(raw) ? sha256(`${env.PEPPER}:anon:${raw}`) : null;
}
function ipOf(request) { return (request.headers.get("cf-connecting-ip") || "").slice(0, 45) || null; }
function countryOf(request) { const c = request.cf && request.cf.country; return /^[A-Z]{2}$/.test(c || "") && c !== "XX" && c !== "T1" ? c : null; }
// A keyed hash of the IP address (the address itself is not kept).
async function ipKey(env, request) { const ip = ipOf(request); return ip ? sha256(`${env.PEPPER}:ip:${ip}`) : null; }
async function api(request, env, ctx, path) {
  const method = request.method;
  if (method !== "GET" && !sameOrigin(request)) return fail(403, "Not allowed.", "Tidak dibenarkan.");
  if (method === "POST" && parseInt(request.headers.get("content-length") || "0", 10) > 32 * 1024) return fail(413, "The request is too large.", "Permintaan terlalu besar.");
  if (method === "POST" && !path.startsWith("admin/") && !/^application\/json\b/.test(request.headers.get("content-type") || "")) return fail(415, "Not allowed.", "Tidak dibenarkan.");
  if (method === "POST" && path === "react" && await limited(env, request)) return fail(429, "Too many tries from this connection. Wait a minute.", "Terlalu banyak cubaan dari sambungan ini. Tunggu seminit.");
  const body = method === "POST" ? await request.json().catch(() => ({})) : {};
  if (!body || typeof body !== "object" || Array.isArray(body)) return fail(400, "Not allowed.", "Tidak dibenarkan.");
  let m;

  // The latest posts, for the home page of choutes.com.
  if (path === "posts" && method === "GET") {
    const n = Math.max(1, Math.min(6, parseInt(new URL(request.url).searchParams.get("limit") || "3", 10) || 3));
    const rows = (await env.DB.prepare(`SELECT slug, title_en, title_ms, summary_en, summary_ms, cover, created_at FROM posts WHERE published=1 ORDER BY created_at DESC LIMIT ${n}`).all()).results;
    return json({ posts: rows }, 200, { "cache-control": "public, max-age=60", "access-control-allow-origin": "*" });
  }

  // The likes and dislikes of a post, and the choice of this reader.
  if ((m = path.match(/^posts\/(\d+)\/reactions$/)) && method === "GET") {
    const id = parseInt(m[1], 10);
    if (!(await env.DB.prepare("SELECT id FROM posts WHERE id=?1 AND published=1").bind(id).first())) return fail(404, "No such post.", "Tiada hantaran ini.");
    const r = await env.DB.prepare(`SELECT ${RX("?1", 1)} AS likes, ${RX("?1", -1)} AS dislikes,
        (SELECT value FROM anon_reactions WHERE kind='post' AND target_id=?1 AND (anon=?2 OR ip_hash=?3) ORDER BY anon=?2 DESC, at DESC LIMIT 1) AS mine`)
      .bind(id, await anonId(request, env) || "-", await ipKey(env, request) || "-").first();
    return json({ likes: r.likes || 0, dislikes: r.dislikes || 0, mine: r.mine || null });
  }

  // Like, dislike, or undo it: a random number in the cookie, kept only as a hash.
  if (path === "react" && method === "POST") {
    const id = parseInt(body.id, 10), value = parseInt(body.value, 10);
    if (!(id > 0) || ![1, -1, 0].includes(value)) return fail(400, "Not a reaction.", "Bukan reaksi.");
    if (!(await env.DB.prepare("SELECT id FROM posts WHERE id=?1 AND published=1").bind(id).first())) return fail(404, "Not found.", "Tidak ditemui.");
    const headers = {};
    let raw = cookieValue(request, ANON);
    if (!raw || !/^[A-Za-z0-9_-]{32}$/.test(raw)) {
      raw = b64url(randomBytes(24));
      headers["set-cookie"] = `${ANON}=${raw}; Path=/; Max-Age=${365 * DAY}; HttpOnly; Secure; SameSite=Strict`;
    }
    const anon = await sha256(`${env.PEPPER}:anon:${raw}`), ik = await ipKey(env, request);
    // The like of this browser, or else of this connection (a new browser, or cleared cookies, changes the
    // same like instead of adding one).
    const had = await env.DB.prepare("SELECT anon FROM anon_reactions WHERE kind='post' AND target_id=?1 AND (anon=?2 OR ip_hash=?3) ORDER BY anon=?2 DESC, at DESC LIMIT 1").bind(id, anon, ik || "-").first();
    const key = had ? had.anon : anon;
    if (value === 0) await env.DB.prepare("DELETE FROM anon_reactions WHERE kind='post' AND target_id=?1 AND (anon=?2 OR (ip_hash=?3 AND ?3<>'-'))").bind(id, key, ik || "-").run();
    else await env.DB.prepare("INSERT INTO anon_reactions (kind, target_id, anon, value, at, ip_hash) VALUES ('post', ?1, ?2, ?3, ?4, ?5) ON CONFLICT(kind, target_id, anon) DO UPDATE SET value=excluded.value, at=excluded.at, ip_hash=COALESCE(excluded.ip_hash, ip_hash)").bind(id, key, value, now(), ik).run();
    const c = await env.DB.prepare(`SELECT ${RX("?1", 1)} AS likes, ${RX("?1", -1)} AS dislikes`).bind(id).first();
    return json({ likes: c.likes || 0, dislikes: c.dislikes || 0, mine: value || null, already: !!had && value !== 0 && had.anon !== anon }, 200, headers);
  }

  if (path.startsWith("admin/")) return adminApi(request, env, path.slice(6), body);
  return fail(404, "Unknown address.", "Alamat tidak diketahui.");
}

// ---- the maintainer (Cloudflare Access) ----------------------------------------------------------------
function b64urlDecode(s) {
  s = s.replace(/-/g, "+").replace(/_/g, "/");
  const bin = atob(s + "===".slice((s.length + 3) % 4));
  return Uint8Array.from(bin, (c) => c.charCodeAt(0));
}
async function accessEmail(request, env) {
  const jwt = request.headers.get("cf-access-jwt-assertion");
  if (!jwt || !env.ACCESS_AUD) return null;
  const [h, p, s] = jwt.split(".");
  if (!h || !p || !s) return null;
  let header, payload;
  try { header = JSON.parse(new TextDecoder().decode(b64urlDecode(h))); payload = JSON.parse(new TextDecoder().decode(b64urlDecode(p))); } catch (e) { return null; }
  const aud = Array.isArray(payload.aud) ? payload.aud : [payload.aud];
  if (!aud.includes(env.ACCESS_AUD) || payload.iss !== `https://${TEAM}` || !(payload.exp > now())) return null;
  const certs = await fetch(`https://${TEAM}/cdn-cgi/access/certs`, { cf: { cacheTtl: 3600 } }).then((r) => r.json());
  const jwk = (certs.keys || []).find((k) => k.kid === header.kid);
  if (!jwk) return null;
  const key = await crypto.subtle.importKey("jwk", jwk, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
  const ok = await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, b64urlDecode(s), new TextEncoder().encode(`${h}.${p}`));
  return ok ? (payload.email || "maintainer") : null;
}
function slugify(s) {
  return String(s || "").toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9.]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 80);
}
async function adminApi(request, env, path, body) {
  const who = await accessEmail(request, env);
  if (!who) return fail(403, "Only the maintainer can do this.", "Hanya penyelenggara boleh melakukan ini.");
  const method = request.method;
  let m;
  if (path === "overview" && method === "GET") {
    return json({ counts: await env.DB.prepare(`SELECT (SELECT COUNT(*) FROM posts WHERE published=1) AS posts, (SELECT COUNT(*) FROM posts WHERE published=0) AS drafts,
      (SELECT COUNT(*) FROM anon_reactions WHERE kind='post' AND value=1) AS likes, (SELECT COUNT(*) FROM anon_reactions WHERE kind='post' AND value=-1) AS dislikes`).first() });
  }
  if (path === "posts" && method === "GET") return json({ posts: (await env.DB.prepare("SELECT * FROM posts ORDER BY created_at DESC").all()).results });
  if (path === "posts" && method === "POST") {
    const p = body || {};
    const title = String(p.title_en || "").trim();
    if (!title) return fail(400, "The post needs a title.", "Hantaran perlukan tajuk.");
    if (!String(p.body_en || "").trim()) return fail(400, "The post needs a text.", "Hantaran perlukan teks.");
    const slug = slugify(p.slug || title) || `post-${now()}`;
    // The date and time of the post: a number (seconds), as sent by the editor; empty: now.
    const created = typeof p.created_at === "number" && p.created_at > 1e9 ? Math.floor(p.created_at)
      : p.created_at && /T\d\d:\d\d/.test(String(p.created_at)) ? Math.floor(new Date(p.created_at).getTime() / 1000) || now() : now();
    const f = ["title_en", "title_ms", "summary_en", "summary_ms", "body_en", "body_ms", "cover"].map((k) => (p[k] == null || p[k] === "" ? null : String(p[k])));
    const format = p.format === "html" ? "html" : "md";
    if (p.id) {
      await env.DB.prepare(`UPDATE posts SET slug=?1, title_en=?2, title_ms=?3, summary_en=?4, summary_ms=?5, body_en=?6, body_ms=?7, cover=?8,
          published=?9, created_at=?10, updated_at=?11, format=?12 WHERE id=?13`).bind(slug, ...f, p.published ? 1 : 0, created, now(), format, p.id).run();
      return json({ id: p.id, slug });
    }
    const dup = await env.DB.prepare("SELECT id FROM posts WHERE slug=?1").bind(slug).first();
    if (dup) return fail(409, "A post with this address exists already.", "Hantaran dengan alamat ini sudah wujud.");
    const r = await env.DB.prepare(`INSERT INTO posts (slug, title_en, title_ms, summary_en, summary_ms, body_en, body_ms, cover, published, created_at, updated_at, format)
        VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12)`).bind(slug, ...f, p.published ? 1 : 0, created, now(), format).run();
    return json({ id: r.meta.last_row_id, slug });
  }
  if ((m = path.match(/^posts\/(\d+)\/delete$/)) && method === "POST") {
    const id = parseInt(m[1], 10);
    await env.DB.batch([
      env.DB.prepare("DELETE FROM anon_reactions WHERE kind='post' AND target_id=?1").bind(id),
      env.DB.prepare("DELETE FROM posts WHERE id=?1").bind(id),
    ]);
    return json({ ok: true });
  }
  if (path === "preview" && method === "POST") return json({ html: bodyHTML({ format: body.format === "html" ? "html" : "md", body_en: body.text || "" }) });
  return fail(404, "Unknown address.", "Alamat tidak diketahui.");
}
async function upload(request, env) {
  if (!(await accessEmail(request, env))) return fail(403, "Only the maintainer can do this.", "Hanya penyelenggara boleh melakukan ini.");
  const form = await request.formData().catch(() => null);
  const file = form && form.get("file");
  if (!file || typeof file === "string") return fail(400, "No picture.", "Tiada gambar.");
  const types = { "image/png": "png", "image/jpeg": "jpg", "image/webp": "webp", "image/gif": "gif" };
  const ext = types[file.type];
  if (!ext) return fail(400, "PNG, JPEG, WebP, or GIF only.", "PNG, JPEG, WebP atau GIF sahaja.");
  if (file.size > 10 * 1024 * 1024) return fail(400, "A picture has at most 10 MB.", "Gambar paling besar 10 MB.");
  const key = `img/${new Date().toISOString().slice(0, 10)}-${b64url(randomBytes(6))}.${ext}`;
  await env.IMG.put(key, file.stream(), { httpMetadata: { contentType: file.type, cacheControl: "public, max-age=31536000, immutable" } });
  return json({ url: `/${key}` });
}

// ---- requests ------------------------------------------------------------------------------------
async function assetProxy(request, url, ctx) {
  const r = await fetch(SITE + url.pathname + url.search, { cf: { cacheTtl: 86400, cacheEverything: true } });
  const h = new Headers(r.headers);
  h.delete("set-cookie");
  return new Response(r.body, { status: r.status, headers: h });
}
function staticFile(text, type) {
  return new Response(text, { headers: { "content-type": type, "cache-control": "public, max-age=604800", ...SECURITY } });
}
async function r2File(env, key, ctx) {
  const obj = await env.IMG.get(key);
  if (!obj) return null;
  const h = new Headers();
  obj.writeHttpMetadata(h);
  h.set("etag", obj.httpEtag);
  h.set("x-content-type-options", "nosniff");
  h.set("content-security-policy", "default-src 'none'; img-src 'self'; style-src 'unsafe-inline'");
  return new Response(obj.body, { headers: h });
}

export default {
  async fetch(request, env, ctx) {
    const res = await handle(request, env, ctx);
    // The country of the visitor (two letters from Cloudflare; nothing is kept): the page chooses
    // English, Malay, or Chinese with it until the visitor chooses a language.
    if (!(res.headers.get("content-type") || "").startsWith("text/html")) return res;
    const cc = countryOf(request);
    return new HTMLRewriter().on("html", { element(e) { e.setAttribute("data-cc", cc || ""); } }).transform(res);
  },
};

async function handle(request, env, ctx) {
  {
    const url = new URL(request.url);
    const path = url.pathname;
    if (url.hostname !== "blog.choutes.com" && !url.hostname.endsWith(".workers.dev")) return Response.redirect(HOST + path + url.search, 301);
    try {
      if (path.startsWith("/api/")) {
        if (path === "/api/admin/upload" && request.method === "POST") return sameOrigin(request) ? upload(request, env) : fail(403, "Not allowed.", "Tidak dibenarkan.");
        return await api(request, env, ctx, path.slice(5));
      }
      if (request.method !== "GET" && request.method !== "HEAD") return new Response("405 Method Not Allowed\n", { status: 405 });
      if (path === "/" || path === "/index.html") return listPage(request, env, ctx);
      let m = path.match(/^\/p\/([a-z0-9.-]{1,100})\/?$/);
      if (m) return postPage(env, ctx, m[1]);
      if (path === "/admin" || path === "/admin/") return adminPage(ctx);
      if (path === "/feed.xml") return feed(request, env, ctx);
      if (path === `/static/blog.js`) return staticFile(CLIENT_JS, "text/javascript; charset=utf-8");
      if (path === `/static/admin.js`) return staticFile(ADMIN_JS, "text/javascript; charset=utf-8");
      if (path === `/static/blog.css`) return staticFile(BLOG_CSS, "text/css; charset=utf-8");
      if (path.startsWith("/assets/") || path === "/favicon.ico") return assetProxy(request, url, ctx);
      if ((m = path.match(/^\/(img\/[A-Za-z0-9._-]+)$/))) return (await r2File(env, m[1], ctx)) || notFound(ctx);
      if (path === "/robots.txt") return new Response("User-agent: *\nDisallow: /admin\nDisallow: /api/\n", { headers: { "content-type": "text/plain" } });
      return notFound(ctx);
    } catch (e) {
      return new Response("The news cannot be shown right now. Try again in a moment.\n", { status: 503, headers: { "content-type": "text/plain; charset=utf-8" } });
    }
  }
}
