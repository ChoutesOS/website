#!/usr/bin/env python3
"""Builds packages.choutes.com, the Choutes Project package server (English first, Malay second),
for Cloudflare Pages: static pages plus _worker.js, which sends the package files of the
repository to the GitHub release that holds them. pkgsite.py [OUT]"""
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent   # the folder web/ of choutes-web
HERE_DIR = ROOT / "generator"
SITE_SRC = ROOT / "choutes.com"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "packages.choutes.com"
SITE = "https://choutes.com/"
URL = "https://packages.choutes.com/"
V = "2026.11.14-4"
RELEASE = "https://github.com/Choutes-Project/packages/releases/tag/repo-x86_64"
FPR = "45EE 66CD 70D6 F24F 3188  C04B 9E96 425D 7F3A 3F8A"

ns = {"__file__": str(HERE_DIR / "_head.py")}
_argv = sys.argv
sys.argv = [_argv[0], str(OUT)]
exec(compile((HERE_DIR / "_head.py").read_text(encoding="utf-8"), "_head.py", "exec"), ns)
sys.argv = _argv
t, b, CURVE, DISCORD, HUB = ns["t"], ns["b"], ns["CURVE"], ns["DISCORD"], ns["HUB"]

import re
def absolute(text):
    return re.sub(r'href="((?:index|download|features|about|community|donate)\.html(?:#[\w-]+)?)"',
                  lambda m: f'href="{SITE}{"" if m.group(1) == "index.html" else m.group(1)}"', text)

HERE = f' <span class="here">{t("Here", "Di sini")}</span>'
HEADER = absolute(ns["header"](ns["PKGSITE"])).replace(HERE, "", 1)
_item = f'<span>{t("Package server", "Pelayan pakej")}</span>'
_i = HEADER.rindex(_item)
HEADER = HEADER[:_i] + f'<span>{t("Package server", "Pelayan pakej")}{HERE}</span>' + HEADER[_i + len(_item):]
FOOTER = absolute(ns["FOOTER"])
MASCOT = lambda pose, cls: f'<img class="mascot {cls}" src="assets/img/mascot-{pose}.svg" width="200" height="300" alt="">'


def write(name, title_en, title_ms, desc, h1_en, h1_ms, lead_en, lead_ms, body):
    base = '<base href="/">\n' if name == "404.html" else ""
    full_en, full_ms = f"{title_en} - Choutes Project", f"{title_ms} - Choutes Project"
    (OUT / name).write_text(f"""<!doctype html>
<html lang="en" data-title-ms="{full_ms}">
<head>
<meta charset="utf-8">
{base}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_en}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#120E22">
<link rel="canonical" href="{URL}{'' if name == 'index.html' else name}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Choutes Project">
<meta property="og:title" content="{full_en}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://choutes.com/assets/img/og-image.jpg">
<link rel="icon" href="assets/img/icon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/Inter-Regular.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="assets/fonts/Poppins-Medium.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="assets/css/site.css?v={V}">
<link rel="stylesheet" href="assets/css/packages.css?v={V}">
<script>
  try {{
    var l = localStorage.getItem("choutes-lang");
    var q = location.search.match(/[?&]lang=(en|ms)\\b/);
    if (q) l = q[1];
    if (l === "ms") document.documentElement.lang = "ms";
  }} catch (e) {{}}
</script>
</head>
<body>
{HEADER}
<main id="main">
<section class="page-head">
  <div class="wrap">
    {b("p", "Choutes Project", "Choutes Project", 'class="hero-eyebrow"')}
    {b("h1", h1_en, h1_ms)}
    {b("p", lead_en, lead_ms, 'class="lead"')}
  </div>
  {CURVE}
</section>
{body}
</main>
{FOOTER}
<script src="assets/js/site.js?v={V}"></script>
<script src="assets/js/packages.js?v={V}"></script>
</body>
</html>
""", encoding="utf-8")


if OUT.exists():
    shutil.rmtree(OUT)
(OUT / "assets/css").mkdir(parents=True)
(OUT / "assets/js").mkdir(parents=True)
shutil.copytree(SITE_SRC / "assets/fonts", OUT / "assets/fonts")
shutil.copy(SITE_SRC / "assets/css/site.css", OUT / "assets/css/site.css")
shutil.copy(SITE_SRC / "assets/js/site.js", OUT / "assets/js/site.js")
(OUT / "assets/img").mkdir()
for n in ("logo-white.png", "icon.svg", "favicon-32.png", "apple-touch-icon.png", "contour.webp",
          "mascot-stand.svg", "mascot-wave.svg"):
    shutil.copy(SITE_SRC / "assets/img" / n, OUT / "assets/img" / n)
if (SITE_SRC / "favicon.ico").exists():
    shutil.copy(SITE_SRC / "favicon.ico", OUT / "favicon.ico")

body = f"""<section class="section">
  <div class="wrap">
    <div class="pk-status">
      {MASCOT("stand", "pk-mascot")}
      <div>
        {b("h2", "The choutes repository", "Repositori choutes")}
        {b("p", "The Choutes Project packages: the desktop theme, the applications (Welcome, Software, Drivers, Cleaner, Reset System), settings, artwork, and the keyring. Every package is signed with the Choutes Project key, and pacman checks the signature before it installs anything.",
               "Pakej Choutes Project: tema desktop, aplikasi (Welcome, Software, Drivers, Cleaner, Reset System), tetapan, karya seni dan keyring. Setiap pakej ditandatangani dengan kunci Choutes Project, dan pacman menyemak tandatangan sebelum memasang apa-apa.")}
        <ul class="pk-facts">
          <li><span>{t("Repository", "Repositori")}</span><code>choutes</code></li>
          <li><span>{t("Architecture", "Seni bina")}</span><code>x86_64</code></li>
          <li><span>{t("Packages", "Pakej")}</span><code id="pk-count">&ndash;</code></li>
          <li><span>{t("Last update", "Kemas kini terakhir")}</span><code id="pk-updated">&ndash;</code></li>
        </ul>
      </div>
    </div>
  </div>
</section>
<section class="section" id="packages">
  <div class="wrap">
    <div class="section-head">
      {b("h2", "Packages", "Pakej")}
      {b("p", "The packages that are published now. Computers with Choutes Project get them as updates in Software; nothing needs to be downloaded by hand.",
             "Pakej yang diterbitkan sekarang. Komputer dengan Choutes Project mendapatnya sebagai kemas kini dalam Software; tiada apa yang perlu dimuat turun secara manual.")}
    </div>
    <div class="table-scroll">
      <table class="req pk-table">
        <thead><tr>
          <th scope="col">{t("Package", "Pakej")}</th>
          <th scope="col">{t("Version", "Versi")}</th>
          <th scope="col">{t("Size", "Saiz")}</th>
          <th scope="col">{t("Updated", "Dikemas kini")}</th>
        </tr></thead>
        <tbody id="pk-list">
          <tr><td colspan="4">{t("Loading the list of packages…", "Memuatkan senarai pakej…")}</td></tr>
        </tbody>
      </table>
    </div>
    {b("p", f'The files are also listed on <a href="{RELEASE}">GitHub</a>.',
           f'Fail-fail ini juga disenaraikan di <a href="{RELEASE}">GitHub</a>.', 'class="pk-note"')}
  </div>
</section>
<section class="section" id="use">
  <div class="wrap pk-grid">
    <div>
      {b("h2", "How computers use it", "Cara komputer menggunakannya")}
      {b("p", "Choutes Project reads the repository through <code>/etc/pacman.d/choutes-mirrorlist</code>. The repository comes before the Arch Linux repositories, so its packages take the place of packages with the same name.",
             "Choutes Project membaca repositori melalui <code>/etc/pacman.d/choutes-mirrorlist</code>. Repositori ini diletakkan sebelum repositori Arch Linux, jadi pakejnya menggantikan pakej yang sama nama.")}
      <pre><code>[choutes]
Include = /etc/pacman.d/choutes-mirrorlist</code></pre>
      {b("p", "This server answers at <code>https://packages.choutes.com/choutes/$arch</code> (pacman puts <code>x86_64</code> in the place of <code>$arch</code>) and sends each file to the GitHub release that holds it. The address is for pacman: in a browser it leads back to this page.",
             "Pelayan ini menjawab di <code>https://packages.choutes.com/choutes/$arch</code> (pacman meletakkan <code>x86_64</code> di tempat <code>$arch</code>) dan menghantar setiap fail ke keluaran GitHub yang menyimpannya. Alamat ini untuk pacman: dalam pelayar ia kembali ke halaman ini.")}
    </div>
    <div>
      {b("h2", "Signing key", "Kunci tandatangan")}
      {b("p", "The packages and the repository database are signed with this key. It comes with the package <code>choutes-keyring</code>, which is installed on every Choutes Project computer.",
             "Pakej dan pangkalan data repositori ditandatangani dengan kunci ini. Ia disertakan dalam pakej <code>choutes-keyring</code>, yang dipasang pada setiap komputer Choutes Project.")}
      <pre><code>{FPR}</code></pre>
      {b("p", f'Found something wrong with a package? Tell us on <a href="{DISCORD}">Discord</a> or in the <a href="{HUB}/issues">issues on GitHub</a>.',
             f'Menjumpai masalah pada pakej? Beritahu kami di <a href="{DISCORD}">Discord</a> atau dalam <a href="{HUB}/issues">isu di GitHub</a>.')}
    </div>
  </div>
</section>
"""
write("index.html", "Package server", "Pelayan pakej",
      "The Choutes Project package server: the signed choutes repository for x86_64.",
      "Package server", "Pelayan pakej",
      "The signed packages that keep every Choutes Project computer up to date.",
      "Pakej bertandatangan yang memastikan setiap komputer Choutes Project sentiasa terkini.", body)
write("404.html", "Page not found", "Halaman tidak ditemui", "This page does not exist.",
      "Page not found", "Halaman tidak ditemui",
      "This page does not exist.", "Halaman ini tidak wujud.",
      f'<section class="section"><div class="wrap pk-status">{MASCOT("wave", "pk-mascot")}'
      + b("p", '<a href="/">Go to the package server</a>.', '<a href="/">Pergi ke pelayan pakej</a>.') + "</div></section>")

(OUT / "assets/css/packages.css").write_text("""/* packages.choutes.com: on top of the styles of choutes.com */
.pk-status { display: flex; gap: clamp(20px, 4vw, 40px); align-items: center; }
.pk-status .pk-mascot { width: clamp(64px, 10vw, 110px); flex: none; animation: mascot-bob 3.2s ease-in-out infinite; transform-origin: 50% 100%; }
.pk-status p { color: var(--muted); max-width: 42em; }
.pk-facts { list-style: none; padding: 0; margin: 18px 0 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; }
.pk-facts li { background: var(--tint); border-radius: var(--radius-s); padding: 12px 14px; display: grid; gap: 4px; }
.pk-facts span { font-size: .82rem; color: var(--muted); }
.pk-facts code { font-size: 1rem; }
.pk-table td:first-child { font-family: var(--font-mono); font-size: .9rem; }
.pk-table td { white-space: nowrap; }
.pk-note { color: var(--muted); margin-top: 14px; }
.pk-grid { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(28px, 5vw, 56px); }
.pk-grid > * { min-width: 0; }
.pk-grid pre { overflow-wrap: anywhere; white-space: pre-wrap; }
.pk-grid p code { overflow-wrap: anywhere; }
@media (max-width: 760px) {
  .pk-grid { grid-template-columns: 1fr; }
  .pk-status { flex-direction: column; align-items: flex-start; }
}
@media (prefers-reduced-motion: reduce) { .pk-status .pk-mascot { animation: none; } }
""", encoding="utf-8")

(OUT / "assets/js/packages.js").write_text("""/* packages.choutes.com: the list of packages, from /api/packages.json (made by _worker.js). */
(function () {
  var list = document.getElementById("pk-list");
  if (!list) return;
  function both(en, ms) { return '<span lang="en">' + en + '</span><span lang="ms">' + ms + '</span>'; }
  function size(n) { return n >= 1048576 ? (n / 1048576).toFixed(1) + " MB" : Math.max(1, Math.round(n / 1024)) + " KB"; }
  function day(s) { return s ? s.slice(0, 10) : ""; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]; }); }
  fetch("/api/packages.json", {cache: "no-store"}).then(function (r) {
    if (!r.ok) throw new Error(r.status);
    return r.json();
  }).then(function (data) {
    var p = data.packages || [];
    document.getElementById("pk-count").textContent = p.length;
    document.getElementById("pk-updated").textContent = day(data.updated) || "-";
    list.innerHTML = p.map(function (x) {
      return "<tr><td>" + esc(x.name) + "</td><td>" + esc(x.version) + "</td><td>" + size(x.size) + "</td><td>" + day(x.updated) + "</td></tr>";
    }).join("") || "<tr><td colspan=\\"4\\">" + both("No packages are published.", "Tiada pakej diterbitkan.") + "</td></tr>";
  }).catch(function () {
    list.innerHTML = "<tr><td colspan=\\"4\\">" + both("The list cannot be loaded right now. The packages are listed on GitHub (link below).",
      "Senarai tidak dapat dimuatkan sekarang. Pakej disenaraikan di GitHub (pautan di bawah).") + "</td></tr>";
  });
})();
""", encoding="utf-8")

(OUT / "_worker.js").write_text("""// packages.choutes.com (Cloudflare Pages): the package files of the choutes repository are kept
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
    const m = a.name.match(/^(.+)-([^-]+)-([^-]+)-(any|x86_64)\\.pkg\\.tar\\.zst$/);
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
    const file = url.pathname.match(/^\\/choutes\\/x86_64\\/([A-Za-z0-9@._+:-]+)$/);
    if (file) return Response.redirect(FILES + file[1], 302);
    // The address of the repository itself (also with pacman's $arch): the page that explains it.
    if (/^\\/choutes(\\/|$)/.test(url.pathname)) return Response.redirect(url.origin + "/#use", 302);
    if (url.pathname === "/api/packages.json") return packages(ctx);
    return env.ASSETS.fetch(request);
  },
};
""", encoding="utf-8")
(OUT / "_headers").write_text("/*.html\n  Cache-Control: no-cache\n/\n  Cache-Control: no-cache\n", encoding="utf-8")
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
print(f"package server written to {OUT}")
