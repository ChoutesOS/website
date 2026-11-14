#!/usr/bin/env python3
"""Builds the static pages of choutes.com (English first, Malay second)."""
import pathlib
import sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "choutes.com"
DISCORD = "https://discord.gg/nYdsKv7Fra"
GITHUB = "https://github.com/Choutes-Project"
DONATE = "https://sociabuzz.com/choutesproject/tribe"
WIKI = "https://help.choutes.com"
PKGSITE = "https://packages.choutes.com"
EMAIL = "admin@choutes.com"
SITE_ROOT = ""  # choutes.com pages link to each other; the other sites make these links absolute
VERSION = "2026.11.14"
ISO = f"choutes-project-{VERSION}-stable-x86_64.iso"
HUB = "https://github.com/Choutes-Project/Choutes-Project"
RELEASE_NOTES = f"{HUB}/releases/tag/{VERSION}"


def t(en, ms):
    """Inline text in both languages."""
    return f'<span lang="en">{en}</span><span lang="ms">{ms}</span>'


def b(tag, en, ms, attrs=""):
    """A block in both languages."""
    a = f" {attrs}" if attrs else ""
    return f'<{tag} lang="en"{a}>{en}</{tag}><{tag} lang="ms"{a}>{ms}</{tag}>'


SECURITY = "https://github.com/Choutes-Project/.github/blob/main/SECURITY.md"
PACKAGES = PKGSITE
ASSET_V = "2026.11.14-6"  # new number: browsers load the new files
import json as _json
_REL = _json.loads((pathlib.Path(__file__).parent / "release.json").read_text())
MEDIAFIRE = _REL["url"]
GDRIVE = _REL["mirror"]


def svg(d, fill=False):
    """A small line icon (24 x 24)."""
    paint = 'fill="currentColor"' if fill else ('fill="none" stroke="currentColor" stroke-width="1.8" '
                                                'stroke-linecap="round" stroke-linejoin="round"')
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" {paint}/></svg>'


I = {
    "download": "M12 4v11m0 0l-4.5-4.5M12 15l4.5-4.5M5 19h14",
    "guide": "M4 5.5A1.5 1.5 0 015.5 4H11v16H5.5A1.5 1.5 0 014 18.5zM20 5.5A1.5 1.5 0 0018.5 4H13v16h5.5a1.5 1.5 0 001.5-1.5z",
    "chip": "M7 7h10v10H7zM10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4",
    "notes": "M7 3h7l5 5v13H7zM14 3v5h5M10 13h6M10 17h6",
    "star": "M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z",
    "bag": "M5 8h14l-1 12H6zM9 8V6.5a3 3 0 016 0V8",
    "box": "M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9",
    "code": "M9 8l-4 4 4 4M15 8l4 4-4 4M13.5 5l-3 14",
    "heart": "M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0112 7.3 4.3 4.3 0 0119.5 10c0 5.4-7.5 10-7.5 10z",
    "info": "M12 21a9 9 0 100-18 9 9 0 000 18zM12 11v5M12 7.6v.1",
    "flag": "M5 21V4M5 4h11l-2 4 2 4H5",
    "scale": "M12 4v16M7 20h10M5 8h14M5 8l-2.5 6a3 3 0 005 0zM19 8l-2.5 6a3 3 0 005 0z",
    "users": "M9 11a3.5 3.5 0 100-7 3.5 3.5 0 000 7zM2.5 20a6.5 6.5 0 0113 0M16 4.3a3.5 3.5 0 010 6.4M18.5 14a6.5 6.5 0 013 6",
    "globe": "M12 21a9 9 0 100-18 9 9 0 000 18zM3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z",
    "chat": "M4 5h16v11H9l-5 4zM8 9.5h8M8 12.5h5",
    "help": "M12 21a9 9 0 100-18 9 9 0 000 18zM9.5 9.3a2.6 2.6 0 015 .9c0 1.8-2.5 2.2-2.5 3.8M12 17v.1",
    "bug": "M8 9a4 4 0 018 0v5a4 4 0 01-8 0zM12 9v9M8 12H4M20 12h-4M5 7l3 2M19 7l-3 2M5 18l3-2M19 18l-3-2",
    "shield": "M12 3l7 3v5.5c0 4.5-3 7.8-7 9.5-4-1.7-7-5-7-9.5V6z",
    "mirror": "M4 7h12M12 3l4 4-4 4M20 17H8M12 13l-4 4 4 4",
}
GITHUB_MARK = ("M12 2C6.48 2 2 6.58 2 12.25c0 4.53 2.87 8.37 6.84 9.73.5.09.68-.22.68-.49 0-.24-.01-.88-.01-1.73"
               "-2.78.62-3.37-1.37-3.37-1.37-.45-1.18-1.11-1.49-1.11-1.49-.91-.64.07-.62.07-.62 1 .07 1.53 1.06 1.53 1.06"
               ".89 1.57 2.34 1.12 2.91.85.09-.66.35-1.12.63-1.37-2.22-.26-4.56-1.14-4.56-5.07 0-1.12.39-2.03 1.03-2.75"
               "-.1-.26-.45-1.3.1-2.71 0 0 .84-.28 2.75 1.05A9.4 9.4 0 0112 6.84c.85 0 1.7.12 2.5.34 1.91-1.33 2.75-1.05"
               " 2.75-1.05.55 1.41.2 2.45.1 2.71.64.72 1.03 1.63 1.03 2.75 0 3.94-2.34 4.81-4.57 5.06.36.32.68.94.68 1.9"
               " 0 1.37-.01 2.47-.01 2.81 0 .27.18.59.69.49A10.25 10.25 0 0022 12.25C22 6.58 17.52 2 12 2z")
ICON_DOWNLOAD = svg(I["download"])
ICON_MENU = svg("M4 7h16M4 12h16M4 17h16")
ICON_CHEVRON = '<svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def item(href, icon, en, ms, current, extra=""):
    cur = ' aria-current="page"' if href == current else ""
    ic = svg(GITHUB_MARK, fill=True) if icon == "github" else svg(I[icon])
    return f'<a href="{href}"{cur}>{ic}<span>{t(en, ms)}{extra}</span></a>'


MENUS = [
    ("download", "Download", "Muat turun", ["download.html"], [
        ("download.html", "download", "Download Choutes Project", "Muat turun Choutes Project"),
        ("download.html#install", "guide", "Installation guide", "Panduan pemasangan"),
        ("download.html#requirements", "chip", "System requirements", "Keperluan sistem"),
        (RELEASE_NOTES, "notes", "Release notes", "Nota keluaran"),
    ]),
    ("project", "Project", "Projek", ["features.html"], [
        ("features.html", "star", "Features", "Ciri-ciri"),
        ("features.html#applications", "bag", "Software", "Software"),
        (PACKAGES, "box", "Package server", "Pelayan pakej"),
        (GITHUB, "code", "Source code", "Kod sumber"),
    ]),
    ("about", "About", "Tentang", ["about.html", "community.html"], [
        ("about.html", "info", "About Choutes Project", "Tentang Choutes Project"),
        ("about.html#goals", "flag", "Our goals", "Matlamat kami"),
        ("community.html", "users", "Community", "Komuniti"),
        ("about.html#licence", "scale", "Licence", "Lesen"),
    ]),
]


def header(current):
    menus = []
    for key, en, ms, pages, items in MENUS:
        active = ' data-active="true"' if current in pages else ""
        links = "".join(item(h, ic, a, c, current) for h, ic, a, c in items)
        menus.append(f"""<div class="dd"{active}>
        <button class="dd-toggle" type="button" aria-expanded="false" aria-controls="dd-{key}">{t(en, ms)}{ICON_CHEVRON}</button>
        <div class="dd-panel" id="dd-{key}">{links}</div>
      </div>""")
    here = f' <span class="here">{t("Here", "Di sini")}</span>'
    mega = f"""<div class="dd dd-mega">
        <button class="dd-toggle" type="button" aria-expanded="false" aria-controls="dd-links">{t("Links", "Pautan")}{ICON_CHEVRON}</button>
        <div class="dd-panel mega" id="dd-links">
          <div class="mega-cols">
            <div>
              <p class="mega-title">{t("Official", "Rasmi")}</p>
              {item("index.html", "globe", "Website", "Laman web", "", here)}
              {item(WIKI, "guide", "Help Center", "Pusat Bantuan", current)}
              {item(PKGSITE, "box", "Package server", "Pelayan pakej", current)}
              {item(RELEASE_NOTES, "notes", "Release notes", "Nota keluaran", current)}
            </div>
            <div>
              <p class="mega-title">{t("Social", "Sosial")}</p>
              {item(DISCORD, "chat", "Discord", "Discord", current)}
              {item(GITHUB, "github", "GitHub", "GitHub", current)}
            </div>
            <div>
              <p class="mega-title">{t("Help", "Bantuan")}</p>
              {item("community.html#help", "help", "Get help", "Dapatkan bantuan", current)}
              {item("community.html#bugs", "bug", "Report a problem", "Laporkan masalah", current)}
              {item(SECURITY, "shield", "Security policy", "Polisi keselamatan", current)}
            </div>
          </div>
          {b("p", "Download Choutes Project only from choutes.com.",
                 "Muat turun Choutes Project hanya dari choutes.com.", 'class="mega-note"')}
        </div>
      </div>"""
    home_cur = ' aria-current="page"' if current == "index.html" else ""
    donate_cur = ' aria-current="page"' if current == "donate.html" else ""
    social = [
        (DISCORD, "Discord", svg(I["chat"])),
        (GITHUB, "GitHub", svg(GITHUB_MARK, fill=True)),
        (WIKI, "Help Center", svg(I["guide"])),
        ("donate.html", "Donate", svg(I["heart"])),
    ]
    icons = "".join(f'<a href="{h}" title="{n}" aria-label="{n}">{ic}</a>' for h, n, ic in social)
    return f"""<a class="skip" href="#main">{t("Skip to content", "Langkau ke kandungan")}</a>
<header class="site-header">
  <div class="topbar">
    <div class="wrap">
      <div class="social">{icons}</div>
      <div class="lang" role="group" aria-label="Language / Bahasa">
        <button type="button" data-set-lang="en" aria-pressed="true" title="English">EN</button>
        <button type="button" data-set-lang="ms" aria-pressed="false" title="Bahasa Melayu">BM</button>
      </div>
    </div>
  </div>
  <div class="mainbar">
    <div class="wrap">
      <a class="brand" href="index.html" aria-label="Choutes Project">
        <img src="assets/img/logo-white.png" width="148" height="44" alt="Choutes Project">
      </a>
      <button class="menu-toggle" type="button" aria-controls="nav" aria-expanded="false">
        {ICON_MENU}<span class="skip">{t("Menu", "Menu")}</span>
      </button>
      <nav class="nav" id="nav" aria-label="Main">
        <a class="nav-link" href="index.html"{home_cur}>{t("Home", "Utama")}</a>
        {''.join(menus)}
        {mega}
        <a class="nav-donate" href="donate.html"{donate_cur}>{t("Donate", "Derma")}</a>
      </nav>
    </div>
  </div>
</header>"""


CURVE = ('<svg class="curve" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true">'
         '<path d="M0 0Q720 120 1440 0V90H0z"/></svg>')


FOOTER = f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="assets/img/logo-white.png" width="135" height="40" alt="Choutes Project">
        {b("p", "A Linux distribution for gaming and everyday computing.",
             "Distribusi Linux untuk permainan dan kegunaan harian.")}
      </div>
      <div>
        <h2>Choutes Project</h2>
        <ul>
          <li><a href="features.html">{t("Features", "Ciri-ciri")}</a></li>
          <li><a href="download.html">{t("Download", "Muat turun")}</a></li>
          <li><a href="{WIKI}">{t("Help Center", "Pusat Bantuan")}</a></li>
          <li><a href="about.html">{t("About", "Tentang")}</a></li>
        </ul>
      </div>
      <div>
        <h2>{t("Community", "Komuniti")}</h2>
        <ul>
          <li><a href="{DISCORD}">Discord</a></li>
          <li><a href="{GITHUB}">GitHub</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        </ul>
      </div>
      <div>
        <h2>{t("Support", "Sokongan")}</h2>
        <ul>
          <li><a href="donate.html">{t("Donate", "Derma")}</a></li>
          <li><a href="community.html#help">{t("Get help", "Dapatkan bantuan")}</a></li>
          <li><a href="community.html#bugs">{t("Report a problem", "Laporkan masalah")}</a></li>
        </ul>
      </div>
    </div>
    <div class="legal">
      {b("p", "Choutes Project is copyrighted since 2026. The Choutes Project name and logo are trademarks of Choutes Project. All rights reserved.",
             "Choutes Project dilindungi hak cipta sejak 2026. Nama dan logo Choutes Project ialah tanda dagangan Choutes Project. Hak cipta terpelihara.")}
      {b("p", "Linux&reg; is the registered trademark of Linus Torvalds in the U.S. and other countries. Choutes Project is an independent project, not affiliated with Arch Linux.",
             "Linux&reg; ialah tanda dagangan berdaftar Linus Torvalds di Amerika Syarikat dan negara lain. Choutes Project ialah projek bebas, tidak bergabung dengan Arch Linux.")}
      {b("p", f'Thanks to your <a href="{SITE_ROOT}donate.html">donations</a>, Choutes Project is completely free of charge. We hope you\'ll enjoy using it as much as we enjoy working on it.',
             f'Terima kasih atas <a href="{SITE_ROOT}donate.html">derma</a> anda, Choutes Project percuma sepenuhnya. Kami harap anda seronok menggunakannya sebagaimana kami seronok membinanya.')}
      {b("p", f'Almost all the packages we distribute are open source. You can find their source code on <a href="https://archlinux.org/packages/">archlinux.org/packages</a>, <a href="https://aur.archlinux.org">aur.archlinux.org</a>, or <a href="{PKGSITE}">packages.choutes.com</a>. If you can\'t find what you\'re looking for, <a href="mailto:{EMAIL}">contact us</a>.',
             f'Hampir semua pakej yang kami edarkan adalah sumber terbuka. Kod sumbernya boleh didapati di <a href="https://archlinux.org/packages/">archlinux.org/packages</a>, <a href="https://aur.archlinux.org">aur.archlinux.org</a> atau <a href="{PKGSITE}">packages.choutes.com</a>. Jika anda tidak menjumpai apa yang dicari, <a href="mailto:{EMAIL}">hubungi kami</a>.')}
    </div>
  </div>
</footer>"""


def page(filename, title_en, title_ms, description, body, scripts="", base=False):
    # Like "Home - Linux Mint": the page first, then the name.
    full_en = f"{title_en} - Choutes Project"
    full_ms = f"{title_ms} - Choutes Project"
    url = "https://choutes.com/" + ("" if filename == "index.html" else filename)
    html = f"""<!doctype html>
<html lang="en" data-title-ms="{full_ms}">
<head>
<meta charset="utf-8">
{'<base href="/">' + chr(10) if base else ""}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_en}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#120E22">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Choutes Project">
<meta property="og:title" content="{"Choutes Project: Linux for gaming and everyday computing" if filename == "index.html" else full_en}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://choutes.com/assets/img/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/icon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/Inter-Regular.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="assets/fonts/Poppins-Medium.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="assets/css/site.css?v={ASSET_V}">
<script>
  // Malay before the page is drawn, when it was chosen before (no English flash).
  try {{
    var l = localStorage.getItem("choutes-lang");
    var q = location.search.match(/[?&]lang=(en|ms)\\b/);
    if (q) l = q[1];
    if (l === "ms") document.documentElement.lang = "ms";
  }} catch (e) {{}}
</script>
</head>
<body>
{header(filename)}
<main id="main">
{body}
</main>
{FOOTER}
{scripts}<script src="assets/js/site.js?v={ASSET_V}"></script>
</body>
</html>
"""
    (OUT / filename).write_text(html, encoding="utf-8")


def shot(name, alt_en, alt_ms, eager=False, cls="shot"):
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    img = lambda alt, lang: (f'<img lang="{lang}" src="assets/img/{name}.webp" '
                             f'srcset="assets/img/{name}-800.webp 800w, assets/img/{name}.webp 1600w" '
                             f'sizes="(max-width: 860px) 100vw, 60vw" width="1600" height="818" alt="{alt}" {loading}>')
    return f'<div class="{cls}">{img(alt_en, "en")}{img(alt_ms, "ms")}</div>'


def page_head(h1_en, h1_ms, lead_en, lead_ms, eyebrow=None):
    eb = b("p", eyebrow[0], eyebrow[1], 'class="hero-eyebrow"') if eyebrow else ""
    return f"""<section class="page-head">
  <div class="wrap">
    {eb}
    {b("h1", h1_en, h1_ms)}
    {b("p", lead_en, lead_ms, 'class="lead"')}
  </div>
  {CURVE}
</section>"""


def eyebrow(en, ms):
    return b("p", en, ms, 'class="eyebrow"')


