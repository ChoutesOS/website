#!/usr/bin/env python3
"""Builds help.choutes.com, the ChoutesOS Help Center (English first, Malay second), with the
header, footer, fonts, and language switch of choutes.com: help5.py [OUT]."""
import html
import json
import pathlib
import re
import shutil
import sys

HERE_DIR = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE_DIR.parent / "help6"
SITE_SRC = HERE_DIR.parent / "choutes.com" if (HERE_DIR.parent / "choutes.com").is_dir() else HERE_DIR.parent / "site6"
WIKI_URL = "https://help.choutes.com/"
LASTMOD = "2026-11-29"
exec(compile((HERE_DIR / "common6.py").read_text(encoding="utf-8"), str(HERE_DIR / "common6.py"), "exec"))
set_site("help")
WIKI_V = ASSET_V
GITHUB, DISCORD = GITHUB, DISCORD
HEADER = header("help")
FOOTER = footer()
MESH = '<div class="mesh" aria-hidden="true"><i></i><i></i><i></i><i></i></div>'





# --- Writing helpers ---------------------------------------------------------------------------
def P(en, ms):
    return b("p", en, ms)


def H2(ident, en, ms):
    return f'<h2 id="{ident}">{t(en, ms)}</h2>'


def H3(en, ms):
    return f"<h3>{t(en, ms)}</h3>"


def UL(*items):
    return "<ul>" + "".join(f"<li>{t(en, ms)}</li>" for en, ms in items) + "</ul>"


def STEPS(*items):
    """Numbered steps: (title en, title ms, text en, text ms)."""
    out = []
    for te, tm, en, ms in items:
        out.append(f'<li><strong>{t(te, tm)}</strong>{b("p", en, ms)}</li>')
    return '<ol class="wiki-steps">' + "".join(out) + "</ol>"


def NOTE(kind, en, ms):
    label = {"tip": ("Tip", "Petua"), "warn": ("Important", "Penting"), "info": ("Good to know", "Perlu tahu")}[kind]
    return f'<div class="callout {kind}"><p class="callout-title">{t(*label)}</p>{b("p", en, ms)}</div>'


def CODE(text):
    return f"<pre><code>{html.escape(text)}</code></pre>"


def TABLE(head, rows):
    th = "".join(f'<th scope="col">{t(en, ms)}</th>' for en, ms in head)
    body = ""
    for row in rows:
        cells = []
        for i, (en, ms) in enumerate(row):
            tag = "th" if i == 0 else "td"
            scope = ' scope="row"' if i == 0 else ""
            cells.append(f"<{tag}{scope}>{t(en, ms)}</{tag}>")
        body += "<tr>" + "".join(cells) + "</tr>"
    return f'<div class="table-scroll"><table class="req"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def SHOT(name, en, ms, credit=None):
    img = lambda alt, lang: (f'<img lang="{lang}" src="assets/img/{name}.webp" '
                             f'srcset="assets/img/{name}-800.webp 800w, assets/img/{name}.webp 1600w" '
                             f'sizes="(max-width: 860px) 100vw, 760px" width="1600" height="818" alt="{alt}" loading="lazy">')
    cap = f'<figcaption class="shot-credit">{t(*credit)}</figcaption>' if credit else ""
    return f'<figure class="wiki-shot">{img(en, "en")}{img(ms, "ms")}{cap}</figure>'


def A(href, en, ms=None):
    return f'<a href="{href}">{t(en, ms if ms is not None else en)}</a>'


# --- Pages (wiki_pages.py) ------------------------------------------------------------------
SECTIONS = [
    ("start", "Getting started", "Bermula"),
    ("use", "Using ChoutesOS", "Menggunakan ChoutesOS"),
    ("tools", "ChoutesOS tools", "Alat ChoutesOS"),
    ("system", "System and hardware", "Sistem dan perkakasan"),
    ("help", "Help", "Bantuan"),
    ("more", "Privacy and the project", "Privasi dan projek"),
]
PAGES = []


def page(slug, section, title_en, title_ms, lead_en, lead_ms, body, keywords=""):
    PAGES.append(dict(slug=slug, section=section, en=title_en, ms=title_ms, lead_en=lead_en,
                      lead_ms=lead_ms, body=body, keywords=keywords))


def KBD(*keys):
    return "+".join(f"<kbd>{k}</kbd>" for k in keys)


EXTRA = {}


def extra(slug, body):
    """More text at the end of a page of another part (added after every part is read)."""
    EXTRA[slug] = EXTRA.get(slug, "") + body


for _part in sorted(HERE_DIR.glob("help_pages_*.py")):
    exec(_part.read_text(encoding="utf-8"))
for _p in PAGES:
    _p["body"] += EXTRA.pop(_p["slug"], "")
assert not EXTRA, f"extra() for pages that do not exist: {sorted(EXTRA)}"
# The order of the pages (the contents and Previous/Next); pages not listed follow at the end.
ORDER = ["system-requirements", "download", "usb", "before-installing", "installation", "dual-boot", "first-start",
         "desktop", "keyboard-shortcuts", "everyday-tasks", "software", "updates", "older-versions", "terminal",
         "snapshots", "cleaner", "gaming", "appearance", "applications",
         "welcome", "task-manager", "restore-points", "windows-apps", "choutes-command",
         "drivers", "hardware", "laptops", "accessibility", "performance", "kernels-and-boot", "secure-boot", "reset-system",
         "troubleshooting", "logs-and-reports", "faq", "get-help",
         "privacy-and-security", "repo-mirror", "news-site", "glossary"]
_keys = [s[0] for s in SECTIONS]
PAGES.sort(key=lambda p: (_keys.index(p["section"]), ORDER.index(p["slug"]) if p["slug"] in ORDER else len(ORDER)))
assert len({p["slug"] for p in PAGES}) == len(PAGES), "two pages with one address"


# --- Page template -----------------------------------------------------------------------------
SEARCH_ICON = svg("M11 18a7 7 0 100-14 7 7 0 000 14zM20 20l-4.2-4.2")


def nav(current):
    out = [f'<a class="wiki-home" href="index.html"{" aria-current=\"page\"" if current == "index" else ""}>{t("Help Center home", "Laman utama Pusat Bantuan")}</a>']
    for key, en, ms in SECTIONS:
        links = "".join(
            f'<li><a href="{p["slug"]}.html"{" aria-current=\"page\"" if p["slug"] == current else ""}>{t(p["en"], p["ms"])}</a></li>'
            for p in PAGES if p["section"] == key)
        out.append(f'<p class="wiki-nav-title">{t(en, ms)}</p><ul>{links}</ul>')
    return "".join(out)


def search_box(big=False):
    cls = "wiki-search wiki-search-big" if big else "wiki-search"
    return f"""<div class="{cls}" role="search">
      {SEARCH_ICON}
      <input type="search" id="wiki-search" autocomplete="off" spellcheck="false"
             placeholder="Search the Help Center" data-placeholder-ms="Cari dalam Pusat Bantuan" data-placeholder-en="Search the Help Center" data-placeholder-zh="搜索帮助中心" aria-label="Search the Help Center" aria-keyshortcuts="Control+K">
      <span class="wiki-kbd" aria-hidden="true"><kbd>Ctrl</kbd><kbd>K</kbd></span>
      <ul class="wiki-results" id="wiki-results" hidden></ul>
    </div>"""


PAGE_HEAD = """<section class="page-head wiki-head">
  {mesh}<div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    {eb}
    {h1}
    {lead}
  </div>
  {curve}
</section>"""
LAYOUT = """<div class="wrap wiki-layout">
  <aside class="wiki-side">
    {search}
    <details class="wiki-nav" open>
      <summary>{contents}</summary>
      <nav aria-label="Help Center">{nav}</nav>
    </details>
  </aside>
  <article class="wiki-article">
{article}
  </article>
</div>"""


def write(filename, title_en, title_ms, description, eyebrow, h1_en, h1_ms, lead_en, lead_ms, current, article, hero=None):
    full_en = f"{title_en} — ChoutesOS Help Center"
    full_ms = f"{title_ms} — Pusat Bantuan ChoutesOS"
    full_zh = f"{zh(title_en)} — ChoutesOS 帮助中心" if zh(title_en) else ""
    if filename == "index.html":
        full_en, full_ms, full_zh = "ChoutesOS Help Center", "Pusat Bantuan ChoutesOS", "ChoutesOS 帮助中心"
    url = WIKI_URL + ("" if filename == "index.html" else filename)
    eb = b("p", eyebrow[0], eyebrow[1], 'class="hero-eyebrow"') if eyebrow else ""
    doc = f"""<!doctype html>
<html lang="en" data-theme="dark" data-theme-pref="system" data-title-en="{full_en}" data-title-ms="{full_ms}"{f' data-title-zh="{full_zh}"' if full_zh else ""}>
<head>
<meta charset="utf-8">
{'<base href="/">' + chr(10) if filename == "404.html" else ""}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_en}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ChoutesOS Help Center">
<meta property="og:title" content="{full_en}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://choutes.com/assets/img/og-image.jpg?v={ASSET_V}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/icon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/Inter-Regular.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="assets/fonts/Poppins-Bold.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="assets/css/site.css?v={WIKI_V}">
<link rel="stylesheet" href="assets/css/wiki.css?v={WIKI_V}">
{HEAD_SCRIPT}{SPLASH_HEAD}</head>
<body>
{SPLASH_BODY}{HEADER}
<main id="main">
{hero if hero else PAGE_HEAD.format(eb=eb, h1=b("h1", h1_en, h1_ms), lead=b("p", lead_en, lead_ms, 'class="lead"'), mesh=MESH, curve=CURVE)}
{article if hero else LAYOUT.format(search=search_box(), contents=t("Contents", "Kandungan"), nav=nav(current), article=article)}
</main>
{FOOTER}
<script src="assets/js/wiki-index.js?v={WIKI_V}"></script>
<script src="assets/js/site.js?v={WIKI_V}" defer></script>
<script src="assets/js/wiki.js?v={WIKI_V}" defer></script>
</body>
</html>
"""
    # Pictures get ?v= too, so that a browser loads the new ones.
    doc = re.sub(r'(assets/img/[A-Za-z0-9_./-]+\.(?:webp|png|svg|jpg))(?![A-Za-z0-9_?])', r'\1?v=' + WIKI_V, doc)
    (OUT / filename).write_text(doc, encoding="utf-8")


def plain(text):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text))).strip()


# --- Build -------------------------------------------------------------------------------------
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
copy_assets(OUT, [f"{n}{x}.webp" for n in ("welcome", "software", "software-updates", "drivers", "game-1", "desktop", "desktop-light", "setup-usage", "restore", "windows", "installer", "installer-kernel", "boot-menu", "game-roblox") for x in ("", "-800")] + ["contour.webp"])
shutil.copy(HERE_DIR / "wiki.css", OUT / "assets/css/wiki.css")
shutil.copy(HERE_DIR / "wiki.js", OUT / "assets/js/wiki.js")
index = []
for i, p in enumerate(PAGES):
    sec = next(s for s in SECTIONS if s[0] == p["section"])
    prev_p = PAGES[i - 1] if i > 0 else None
    next_p = PAGES[i + 1] if i + 1 < len(PAGES) else None
    pager = '<nav class="wiki-pager" aria-label="Pages">'
    pager += (f'<a class="prev" href="{prev_p["slug"]}.html"><span>{t("Previous", "Sebelum")}</span>{t(prev_p["en"], prev_p["ms"])}</a>'
              if prev_p else "<span></span>")
    pager += (f'<a class="next" href="{next_p["slug"]}.html"><span>{t("Next", "Seterusnya")}</span>{t(next_p["en"], next_p["ms"])}</a>'
              if next_p else "<span></span>")
    pager += "</nav>"
    write(f'{p["slug"]}.html', p["en"], p["ms"], p["lead_en"], (sec[1], sec[2]), p["en"], p["ms"],
          p["lead_en"], p["lead_ms"], p["slug"], p["body"] + pager)
    body = p["body"]
    index.append({"u": f'{p["slug"]}.html', "en": p["en"], "ms": p["ms"], "zh": zh(p["en"]) or p["en"], "se": sec[1], "sm": sec[2], "sz": zh(sec[1]) or sec[1],
                  "k": (p["keywords"] + " " + plain(body)).lower()[:4000]})

# --- The home page: a hero with the search, and one card for every part -----------------------------
ABOUT = {
    "start": ("guide", "What your computer needs, the download, the USB drive, and the installation step by step.",
              "Apa yang komputer anda perlukan, muat turun, pemacu USB dan pemasangan langkah demi langkah."),
    "use": ("monitor", "The desktop, shortcuts, apps, updates, games, and the look of ChoutesOS.",
            "Desktop, pintasan, aplikasi, kemas kini, permainan dan rupa ChoutesOS."),
    "tools": ("sparkle", "Welcome, Task Manager, restore points, Windows apps, and the choutes command.",
              "Welcome, Task Manager, titik pemulihan, aplikasi Windows dan arahan choutes."),
    "system": ("chip", "Drivers, hardware, laptops, accessibility, performance, and starting the computer.",
               "Pemacu, perkakasan, komputer riba, kebolehcapaian, prestasi dan memulakan komputer."),
    "help": ("help", "When something does not work: fixes, logs and reports, questions, and where to ask.",
             "Apabila sesuatu tidak berfungsi: pembaikan, log dan laporan, soalan, dan tempat untuk bertanya."),
    "more": ("shield", "Privacy and security, the mirror, the news site, and the words used in this Help Center.",
             "Privasi dan keselamatan, cermin, laman berita dan istilah yang digunakan dalam Pusat Bantuan ini."),
}
cards = ""
for key, en, ms in SECTIONS:
    sec_pages = [p for p in PAGES if p["section"] == key]
    icon, about_en, about_ms = ABOUT[key]
    links = "".join(f'<li><a href="{p["slug"]}.html">{t(p["en"], p["ms"])}</a></li>' for p in sec_pages[:4])
    more = len(sec_pages) - 4
    more_li = (f'<li class="wiki-card-more">{t(f"and {more} more", f"dan {more} lagi")}</li>' if more > 0 else "")
    cards += (f'<section class="wiki-card reveal"><span class="wiki-card-icon">{svg(I[icon])}</span>'
              f'<h2>{t(en, ms)}</h2>' + b("p", about_en, about_ms, 'class="wiki-card-about"') +
              f'<ul>{links}{more_li}</ul>'
              f'<a class="wiki-card-go" href="{sec_pages[0]["slug"]}.html">{t("Read the guide", "Baca panduan")} <span aria-hidden="true">&rarr;</span></a></section>')
HERO = f"""<section class="wiki-hero">
  {MESH}<div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap wiki-hero-in">
    <img class="wiki-hero-logo" src="assets/img/icon.svg" width="88" height="88" alt="">
    {b("p", "Documentation", "Dokumentasi", 'class="hero-eyebrow"')}
    <h1>ChoutesOS <span class="grad">Help Center</span></h1>
    {b("p", "Everything about installing and using ChoutesOS " + VERSION + ": guides, tools, and fixes, in one place.", "Segala-galanya tentang memasang dan menggunakan ChoutesOS " + VERSION + ": panduan, alat dan pembaikan, di satu tempat.", 'class="lead"')}
    {search_box(big=True)}
    <div class="wiki-hero-btns">
      <a class="btn btn-light btn-big" href="installation.html">{svg(I["guide"])}{t("Install guide", "Panduan pemasangan")}</a>
      <a class="btn btn-outline btn-big" href="{link("main", "download.html")}">{svg(I["download"])}{t("Download", "Muat turun")}</a>
      <a class="btn btn-outline btn-big" href="get-help.html">{svg(I["chat"])}{t("Get help", "Dapatkan bantuan")}</a>
    </div>
  </div>
  {CURVE}
</section>"""
home = (f'<div class="wrap wiki-home-body"><div class="wiki-cards">{cards}</div>'
        + '<div class="wiki-home-note">' + NOTE("tip", f'New here? Start with {A("system-requirements.html", "System requirements", "Keperluan sistem")}, then {A("installation.html", "Install ChoutesOS", "Pasang ChoutesOS")}.',
               f'Baru di sini? Mulakan dengan {A("system-requirements.html", "System requirements", "Keperluan sistem")}, kemudian {A("installation.html", "Install ChoutesOS", "Pasang ChoutesOS")}.')
        + '</div></div>')
MASCOT = lambda pose, cls: f'<img class="mascot {cls}" src="assets/img/mascot-{pose}.svg" width="200" height="300" alt="">'
write("index.html", "Home", "Utama", "The ChoutesOS Help Center: install, use, and get help with ChoutesOS.",
      None, "ChoutesOS Help Center", "Pusat Bantuan ChoutesOS", "", "", "index", home, hero=HERO)
write("404.html", "Page not found", "Halaman tidak ditemui", "This page of the ChoutesOS Help Center does not exist.",
      None, "Page not found", "Halaman tidak ditemui",
      "This page does not exist. Search the Help Center or choose a topic.",
      "Halaman ini tidak wujud. Cari dalam Pusat Bantuan atau pilih topik.", "",
      f'<div class="help-hello">{MASCOT("explorer", "help-mascot")}'
      + P(f'{A("index.html", "Go to the Help Center home", "Pergi ke laman utama Pusat Bantuan")}.', f'{A("index.html", "Go to the Help Center home", "Pergi ke laman utama Pusat Bantuan")}.')
      + '</div>')

(OUT / "assets/js/wiki-index.js").write_text(
    "/* Search index of the ChoutesOS Help Center (made by the generator). */\nwindow.CHOUTES_HELP = "
    + json.dumps(index, ensure_ascii=False) + ";\n", encoding="utf-8")
(OUT / "_headers").write_text(
    "# Cloudflare Pages: browsers always ask for the newest pages.\n/*.html\n  Cache-Control: no-cache\n/\n  Cache-Control: no-cache\n",
    encoding="utf-8")
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://help.choutes.com/sitemap.xml\n", encoding="utf-8")
urls = [""] + [f'{p["slug"]}.html' for p in PAGES]
(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{WIKI_URL}{u}</loc><lastmod>{LASTMOD}</lastmod></url>\n" for u in urls)
    + "</urlset>\n", encoding="utf-8")
(OUT / "_redirects").write_text(
    "# Addresses of pages that were renamed in 2026.11.14 (links in older versions keep working).\n"
    "/choutesos-store.html /software.html 301\n/choutesos-store /software 301\n"
    "/driver-manager.html /drivers.html 301\n/driver-manager /drivers 301\n"
    "# Tools that were removed in 2026.12 (links in older versions keep working).\n"
    "/system-health.html /task-manager.html 301\n/system-health /task-manager 301\n"
    "/game-center.html /gaming.html 301\n/game-center /gaming 301\n"
    "/kernel-manager.html /kernels-and-boot.html 301\n/kernel-manager /kernels-and-boot 301\n", encoding="utf-8")
# The Help Center is at help.choutes.com (pack 264g, the maintainer's choice): every address of
# wiki.choutes.com, used for a few days in December 2026, goes to the same page of help.choutes.com. The worker also tells the page the country of the visitor (only the two letters
# that Cloudflare gives every request; nothing is kept), so the page can choose the language.
(OUT / "_worker.js").write_text("""// help.choutes.com (Cloudflare Pages): the pages of the Help Center.
const OLD = { "/choutesos-store.html": "/software.html", "/choutesos-store": "/software",
  "/driver-manager.html": "/drivers.html", "/driver-manager": "/drivers",
  "/system-health.html": "/task-manager.html", "/system-health": "/task-manager",
  "/game-center.html": "/gaming.html", "/game-center": "/gaming",
  "/kernel-manager.html": "/kernels-and-boot.html", "/kernel-manager": "/kernels-and-boot" };
const SECURITY = {
  "x-content-type-options": "nosniff",
  "referrer-policy": "strict-origin-when-cross-origin",
  "permissions-policy": "camera=(), microphone=(), geolocation=(), interest-cohort=()",
};
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === "wiki.choutes.com") {
      url.hostname = "help.choutes.com";
      return Response.redirect(url.toString(), 301);
    }
    if (OLD[url.pathname]) return Response.redirect(new URL(OLD[url.pathname] + url.search, url).toString(), 301);
    const res = await env.ASSETS.fetch(request);
    let out = new Response(res.body, res);
    for (const [k, v] of Object.entries(SECURITY)) out.headers.set(k, v);
    const type = out.headers.get("content-type") || "";
    if (type.startsWith("text/html")) {
      out.headers.set("cache-control", "no-cache");
      const cc = String((request.cf && request.cf.country) || "").replace(/[^A-Z]/g, "").slice(0, 2);
      out = new HTMLRewriter().on("html", { element(e) { e.setAttribute("data-cc", cc); } }).transform(out);
    } else if (url.pathname.startsWith("/assets/")) out.headers.set("cache-control", "public, max-age=604800");
    return out;
  },
};
""", encoding="utf-8")
(OUT / "CNAME").write_text("help.choutes.com\n", encoding="utf-8")
print(f"Help Center written to {OUT}: {len(PAGES) + 2} pages")
