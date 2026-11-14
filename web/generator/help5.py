#!/usr/bin/env python3
"""Builds help.choutes.com, the Choutes Project Help Center (English first, Malay second), with the
header, footer, fonts, and language switch of choutes.com: help5.py [OUT]."""
import html
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent   # the folder web/ of choutes-web
HERE_DIR = ROOT / "generator"
SITE_SRC = ROOT / "choutes.com"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "help.choutes.com"
WIKI_V = "2026.11.14-4"
SITE = "https://choutes.com/"
WIKI_URL = "https://help.choutes.com/"
LASTMOD = "2026-11-14"

# The header, footer, icons, and helpers of choutes.com (_head.py).
ns = {"__file__": str(HERE_DIR / "_head.py")}
_argv = sys.argv
sys.argv = [_argv[0], str(OUT)]
exec(compile((HERE_DIR / "_head.py").read_text(encoding="utf-8"), "_head.py", "exec"), ns)
sys.argv = _argv
t, b, svg, I, CURVE = ns["t"], ns["b"], ns["svg"], ns["I"], ns["CURVE"]
DISCORD, GITHUB, SECURITY, HUB = ns["DISCORD"], ns["GITHUB"], ns["SECURITY"], ns["HUB"]
RELEASE_NOTES, VERSION = ns["RELEASE_NOTES"], ns["VERSION"]


def absolute(text):
    """Links to the pages of choutes.com, from the Help Center."""
    def fix(m):
        page = m.group(1)
        return f'href="{SITE}{"" if page == "index.html" else page}"'
    return re.sub(r'href="((?:index|download|features|about|community|donate)\.html(?:#[\w-]+)?)"', fix, text)


HERE = f' <span class="here">{t("Here", "Di sini")}</span>'
HEADER = absolute(ns["header"](ns["WIKI"]))
assert HEADER.count(HERE) == 1
HEADER = HEADER.replace(HERE, "", 1)
_help_item = f'<span>{t("Help Center", "Pusat Bantuan")}</span>'
assert HEADER.count(_help_item) == 1, HEADER.count(_help_item)
HEADER = HEADER.replace(_help_item, f'<span>{t("Help Center", "Pusat Bantuan")}{HERE}</span>')
FOOTER = absolute(ns["FOOTER"])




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


def SHOT(name, en, ms):
    img = lambda alt, lang: (f'<img lang="{lang}" src="assets/img/{name}.webp" '
                             f'srcset="assets/img/{name}-800.webp 800w, assets/img/{name}.webp 1600w" '
                             f'sizes="(max-width: 860px) 100vw, 760px" width="1600" height="818" alt="{alt}" loading="lazy">')
    return f'<figure class="wiki-shot">{img(en, "en")}{img(ms, "ms")}</figure>'


def A(href, en, ms=None):
    return f'<a href="{href}">{t(en, ms if ms is not None else en)}</a>'


# --- Pages (wiki_pages.py) ------------------------------------------------------------------
SECTIONS = [
    ("start", "Getting started", "Bermula"),
    ("use", "Using Choutes Project", "Menggunakan Choutes Project"),
    ("system", "System and hardware", "Sistem dan perkakasan"),
    ("help", "Help", "Bantuan"),
]
PAGES = []


def page(slug, section, title_en, title_ms, lead_en, lead_ms, body, keywords=""):
    PAGES.append(dict(slug=slug, section=section, en=title_en, ms=title_ms, lead_en=lead_en,
                      lead_ms=lead_ms, body=body, keywords=keywords))


def KBD(*keys):
    return "+".join(f"<kbd>{k}</kbd>" for k in keys)


for _part in sorted(HERE_DIR.glob("help_pages_*.py")):
    exec(_part.read_text(encoding="utf-8"))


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


def search_box():
    return f"""<div class="wiki-search" role="search">
      {SEARCH_ICON}
      <input type="search" id="wiki-search" autocomplete="off" spellcheck="false"
             placeholder="Search the Help Center" data-placeholder-ms="Cari dalam Pusat Bantuan" aria-label="Search the Help Center">
      <ul class="wiki-results" id="wiki-results" hidden></ul>
    </div>"""


def write(filename, title_en, title_ms, description, eyebrow, h1_en, h1_ms, lead_en, lead_ms, current, article):
    full_en = f"{title_en} - Choutes Project Help Center"
    full_ms = f"{title_ms} - Choutes Project Help Center"
    url = WIKI_URL + ("" if filename == "index.html" else filename)
    eb = b("p", eyebrow[0], eyebrow[1], 'class="hero-eyebrow"') if eyebrow else ""
    doc = f"""<!doctype html>
<html lang="en" data-title-ms="{full_ms}">
<head>
<meta charset="utf-8">
{'<base href="/">' + chr(10) if filename == "404.html" else ""}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_en}</title>
<meta name="description" content="{html.escape(description)}">
<meta name="theme-color" content="#120E22">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Choutes Project Help Center">
<meta property="og:title" content="{full_en}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://choutes.com/assets/img/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/icon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/Inter-Regular.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="assets/fonts/Poppins-Medium.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="assets/css/site.css?v={WIKI_V}">
<link rel="stylesheet" href="assets/css/wiki.css?v={WIKI_V}">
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
<section class="page-head wiki-head">
  <div class="wrap">
    {eb}
    {b("h1", h1_en, h1_ms)}
    {b("p", lead_en, lead_ms, 'class="lead"')}
  </div>
  {CURVE}
</section>
<div class="wrap wiki-layout">
  <aside class="wiki-side">
    {search_box()}
    <details class="wiki-nav" open>
      <summary>{t("Contents", "Kandungan")}</summary>
      <nav aria-label="Help Center">{nav(current)}</nav>
    </details>
  </aside>
  <article class="wiki-article">
{article}
  </article>
</div>
</main>
{FOOTER}
<script src="assets/js/wiki-index.js?v={WIKI_V}"></script>
<script src="assets/js/site.js?v={WIKI_V}"></script>
<script src="assets/js/wiki.js?v={WIKI_V}"></script>
</body>
</html>
"""
    (OUT / filename).write_text(doc, encoding="utf-8")


def plain(text):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text))).strip()


# --- Build -------------------------------------------------------------------------------------
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
shutil.copytree(SITE_SRC / "assets/fonts", OUT / "assets/fonts")
(OUT / "assets/css").mkdir(parents=True)
(OUT / "assets/js").mkdir(parents=True)
shutil.copy(SITE_SRC / "assets/css/site.css", OUT / "assets/css/site.css")
shutil.copy(SITE_SRC / "assets/js/site.js", OUT / "assets/js/site.js")
shutil.copy(HERE_DIR / "wiki.css", OUT / "assets/css/wiki.css")
shutil.copy(HERE_DIR / "wiki.js", OUT / "assets/js/wiki.js")
img = OUT / "assets/img"
img.mkdir(parents=True)
for name in ("logo-white.png", "logo-dark.png", "icon.svg", "favicon-32.png", "apple-touch-icon.png",
             "contour.webp", "mascot-wave.svg", "mascot-stand.svg", "mascot-celebrate.svg"):
    shutil.copy(SITE_SRC / "assets/img" / name, img / name)
for shot in ("welcome", "software", "drivers", "game-1", "desktop-light"):
    for suffix in ("", "-800"):
        shutil.copy(SITE_SRC / f"assets/img/{shot}{suffix}.webp", img / f"{shot}{suffix}.webp")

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
    index.append({"u": f'{p["slug"]}.html', "en": p["en"], "ms": p["ms"], "se": sec[1], "sm": sec[2],
                  "k": (p["keywords"] + " " + plain(body)).lower()[:4000]})

cards = ""
for key, en, ms in SECTIONS:
    links = "".join(f'<li><a href="{p["slug"]}.html">{t(p["en"], p["ms"])}</a>{b("p", p["lead_en"], p["lead_ms"])}</li>'
                    for p in PAGES if p["section"] == key)
    cards += f'<section class="wiki-card"><h2>{t(en, ms)}</h2><ul>{links}</ul></section>'
MASCOT = lambda pose, cls: f'<img class="mascot {cls}" src="assets/img/mascot-{pose}.svg" width="200" height="300" alt="">'
home = (f'<div class="help-hello">{MASCOT("wave", "help-mascot")}'
        + P(f'Everything about installing and using Choutes Project {A(RELEASE_NOTES, VERSION)}. Search above or choose a topic.',
            f'Segala-galanya tentang memasang dan menggunakan Choutes Project {A(RELEASE_NOTES, VERSION)}. Cari di atas atau pilih topik.')
        + '</div>'
        + f'<div class="wiki-cards">{cards}</div>'
        + NOTE("tip", f'New here? Start with {A("system-requirements.html", "System requirements", "Keperluan sistem")}, then {A("installation.html", "Install Choutes Project", "Pasang Choutes Project")}.',
               f'Baru di sini? Mulakan dengan {A("system-requirements.html", "System requirements", "Keperluan sistem")}, kemudian {A("installation.html", "Install Choutes Project", "Pasang Choutes Project")}.'))
write("index.html", "Home", "Utama", "The Choutes Project Help Center: install, use, and get help with Choutes Project.",
      None, "Choutes Project Help Center", "Pusat Bantuan Choutes Project",
      "Guides for installing and using Choutes Project, and help when something does not work.",
      "Panduan untuk memasang dan menggunakan Choutes Project, dan bantuan apabila sesuatu tidak berfungsi.",
      "index", home)
write("404.html", "Page not found", "Halaman tidak ditemui", "This page of the Choutes Project Help Center does not exist.",
      None, "Page not found", "Halaman tidak ditemui",
      "This page does not exist. Search the Help Center or choose a topic.",
      "Halaman ini tidak wujud. Cari dalam Pusat Bantuan atau pilih topik.", "",
      f'<div class="help-hello">{MASCOT("stand", "help-mascot")}'
      + P(f'{A("index.html", "Go to the Help Center home", "Pergi ke laman utama Pusat Bantuan")}.', f'{A("index.html", "Go to the Help Center home", "Pergi ke laman utama Pusat Bantuan")}.')
      + '</div>')

(OUT / "assets/js/wiki-index.js").write_text(
    "/* Search index of the Choutes Project Help Center (made by the generator). */\nwindow.CHOUTES_HELP = "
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
    "/driver-manager.html /drivers.html 301\n/driver-manager /drivers 301\n", encoding="utf-8")
(OUT / "CNAME").write_text("help.choutes.com\n", encoding="utf-8")
print(f"Help Center written to {OUT}: {len(PAGES) + 2} pages")
