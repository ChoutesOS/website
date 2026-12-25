"""Shared parts of choutes.com, help.choutes.com, and packages.choutes.com (design of 2026.11.14,
second edition; content of 2026.11.28): constants, the two languages, icons, the header, the footer, the loading screen,
and the page frame. Every page is written in English and Malay; the visitor switches between them
(site.js), and the choice is kept in the browser (localStorage "choutes-lang").

    exec(compile(open(".../common6.py").read(), "common6.py", "exec"))
    page(out_dir, "index.html", ...)
"""
import json as _json
import re as _re
import pathlib as _pl

HERE6 = _pl.Path(__file__).resolve().parent if "__file__" in globals() else _pl.Path(".")

# ---- addresses --------------------------------------------------------------------------------
SITE = "https://choutes.com/"
HELP = "https://help.choutes.com/"
PKGS = "https://packages.choutes.com/"   # packages.choutes.com is the address of the package mirror (pack 282)
BLOG = "https://blog.choutes.com/"
SF_REVIEWS = "https://sourceforge.net/projects/choutes-project/reviews/"
SF_PROJECT = "https://sourceforge.net/projects/choutes-project/"
SF_LATEST = "https://sourceforge.net/projects/choutes-project/files/latest/download"
DISTROSCOPE = "https://www.distroscope.com/en/distro/choutes-os/"
REDDIT = "https://www.reddit.com/r/ChoutesOS/"
KNOWN_ISSUES = "https://blog.choutes.com/p/2026-12-23-known-issues"
DISCORD = "https://discord.gg/nYdsKv7Fra"
TIKTOK = "https://www.tiktok.com/@choutesproject"
GITHUB = "https://github.com/ChoutesOS"
HUB = "https://github.com/ChoutesOS/ChoutesOS"
DONATE_EXT = "https://sociabuzz.com/choutesos/donate"
PATREON = "https://www.patreon.com/join/choutesos"
EMAIL = "admin@choutes.com"
SECURITY = "https://github.com/ChoutesOS/.github/blob/main/SECURITY.md"
CONDUCT = "https://github.com/ChoutesOS/.github/blob/main/CODE_OF_CONDUCT.md"

REL = _json.loads((HERE6 / "release.json").read_text(encoding="utf-8"))
VERSION = REL["version"]
ISO = REL["file"]
RELEASE_NOTES = f"{HUB}/releases/tag/{VERSION}"
# The newest version of ChoutesOS: the updates in Software (the installation image stays VERSION;
# an installation with the internet installs these updates, pack 282).
LATEST = "2026.12.23"
# No post for 2026.12.23 yet: the news list, until a post is written.
LATEST_POST = BLOG
ASSET_V = "2026.12.19-8"   # raise after every change of CSS, JavaScript, or pictures
LEGAL_DATE_EN = "11 December 2026"
LEGAL_DATE_MS = "11 Disember 2026"


# ---- three languages: English, Malay, and Chinese -----------------------------------------------
# Chinese (Simplified) comes from zh.json: {"English text": "中文"}. A text without a Chinese
# translation is shown in English on the Chinese pages (the English one has no data-hz).
_ZH_FILE = HERE6 / "zh.json"
ZH = _json.loads(_ZH_FILE.read_text(encoding="utf-8")) if _ZH_FILE.exists() else {}


import atexit as _atexit, os as _os
import re as _re
if _os.environ.get("CHOUTES_ZH_LIST"):
    _atexit.register(lambda: open(_os.environ["CHOUTES_ZH_LIST"], "a", encoding="utf-8").write("\n".join(_json.dumps(zh_key(x), ensure_ascii=False) for x in dict.fromkeys(ZH_SEEN)) + "\n"))
_ZH_INNER = _re.compile(r'<span lang="zh">(?:(?!</span>).)*</span>|<(\w+) lang="zh"[^>]*>.*?</\1>', _re.S)


def zh_key(en):
    """The key of a text in zh.json: without the Chinese of texts inside it, which change as zh.json grows."""
    return _ZH_INNER.sub("", en).replace(" data-hz", "") if "lang=\"zh\"" in en or " data-hz" in en else en


def zh(en):
    """The Chinese of an English text, or None."""
    return ZH.get(zh_key(en)) or None


ZH_SEEN = []   # every English text that asked for its Chinese (the list of texts to translate)


def t(en, ms):
    """Inline text in the three languages."""
    ZH_SEEN.append(en)
    z = zh(en)
    if z:
        return f'<span lang="en" data-hz>{en}</span><span lang="ms">{ms}</span><span lang="zh">{z}</span>'
    return f'<span lang="en">{en}</span><span lang="ms">{ms}</span>'


def b(tag, en, ms, attrs=""):
    """A block in the three languages."""
    a = f" {attrs}" if attrs else ""
    ZH_SEEN.append(en)
    z = zh(en)
    if z:
        return f'<{tag} lang="en" data-hz{a}>{en}</{tag}><{tag} lang="ms"{a}>{ms}</{tag}><{tag} lang="zh"{a}>{z}</{tag}>'
    return f'<{tag} lang="en"{a}>{en}</{tag}><{tag} lang="ms"{a}>{ms}</{tag}>'


def title_zh(en):
    """data-title-zh="..." for the <html> of a page whose English title has a Chinese one."""
    z = zh(en)
    return f' data-title-zh="{z}"' if z else ""


# ---- icons (24 x 24, line) --------------------------------------------------------------------
def svg(d, fill=False, cls=""):
    paint = 'fill="currentColor"' if fill else ('fill="none" stroke="currentColor" stroke-width="1.8" '
                                                'stroke-linecap="round" stroke-linejoin="round"')
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" {paint}/></svg>'


I = {
    "download": "M12 4v11m0 0l-4.5-4.5M12 15l4.5-4.5M5 19h14",
    "guide": "M4 5.5A1.5 1.5 0 015.5 4H11v16H5.5A1.5 1.5 0 014 18.5zM20 5.5A1.5 1.5 0 0018.5 4H13v16h5.5a1.5 1.5 0 001.5-1.5z",
    "chip": "M7 7h10v10H7zM10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4",
    "notes": "M7 3h7l5 5v13H7zM14 3v5h5M10 13h6M10 17h6",
    "bag": "M5 8h14l-1 12H6zM9 8V6.5a3 3 0 016 0V8",
    "box": "M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9",
    "heart": "M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0112 7.3 4.3 4.3 0 0119.5 10c0 5.4-7.5 10-7.5 10z",
    "info": "M12 21a9 9 0 100-18 9 9 0 000 18zM12 11v5M12 7.6v.1",
    "users": "M9 11a3.5 3.5 0 100-7 3.5 3.5 0 000 7zM2.5 20a6.5 6.5 0 0113 0M16 4.3a3.5 3.5 0 010 6.4M18.5 14a6.5 6.5 0 013 6",
    "chat": "M4 5h16v11H9l-5 4zM8 9.5h8M8 12.5h5",
    "help": "M12 21a9 9 0 100-18 9 9 0 000 18zM9.5 9.3a2.6 2.6 0 015 .9c0 1.8-2.5 2.2-2.5 3.8M12 17v.1",
    "bug": "M8 9a4 4 0 018 0v5a4 4 0 01-8 0zM12 9v9M8 12H4M20 12h-4M5 7l3 2M19 7l-3 2M5 18l3-2M19 18l-3-2",
    "shield": "M12 3l7 3v5.5c0 4.5-3 7.8-7 9.5-4-1.7-7-5-7-9.5V6zM9 12l2 2 4-4",
    "gamepad": "M7 9h4M9 7v4M15.5 9.5h.01M17.5 11.5h.01M6.5 5h11A4.5 4.5 0 0122 9.5l-.6 6.2A2.5 2.5 0 0117 17l-2-2H9l-2 2a2.5 2.5 0 01-4.4-1.3L2 9.5A4.5 4.5 0 016.5 5z",
    "bolt": "M13 3L5 13.5h6L10 21l8-10.5h-6z",
    "palette": "M12 3a9 9 0 100 18c1 0 1.6-.7 1.6-1.5 0-.5-.2-.9-.5-1.2-.3-.3-.5-.7-.5-1.2 0-.9.7-1.6 1.6-1.6H16a5 5 0 005-5C21 6.4 17 3 12 3zM7.5 12h.01M9.5 8h.01M14.5 8h.01M17 11.5h.01",
    "refresh": "M20 11a8 8 0 10-2.3 5.7M20 5v6h-6",
    "undo": "M9 14L4 9l5-5M4 9h10.5a5.5 5.5 0 010 11H11",
    "lock": "M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 017 0v3",
    "sparkle": "M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 16l.7 2 2 .7-2 .7-.7 2-.7-2-2-.7 2-.7z",
    "broom": "M14.5 4.5l5 5M17 7l-6.5 6.5M7 13.5l3.5 3.5-2.5 3H4v-4z",
    "window": "M3 5h18v14H3zM3 9h18M6 7h.01M8.5 7h.01",
    "check": "M5 12.5l4.5 4.5L19 7.5",
    "copy": "M8 8h11v13H8zM5 16V3h11",
    "arrow": "M5 12h14M13 6l6 6-6 6",
    "external": "M14 4h6v6M20 4l-9 9M18 14v6H4V6h6",
    "server": "M4 4h16v6H4zM4 14h16v6H4zM8 7h.01M8 17h.01",
    "terminal": "M4 5h16v14H4zM7.5 9.5l3 2.5-3 2.5M12.5 15H16",
    "disk": "M5 3h11l3 3v15H5zM8 3v6h7V3M8 21v-7h8v7",
    "globe": "M12 21a9 9 0 100-18 9 9 0 000 18zM3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z",
    "mail": "M3 6h18v12H3zM3 6l9 7 9-7",
    "cookie": "M20.5 12.5A8.5 8.5 0 1111.5 3.5a3 3 0 003.5 3.5 3 3 0 003.5 3.5 3 3 0 002 2zM8.5 9.5h.01M9 15h.01M14 15.5h.01",
    "scale": "M12 4v16M7 20h10M5 8h14M5 8l-2.5 6a3 3 0 005 0zM19 8l-2.5 6a3 3 0 005 0z",
    "sun": "M12 16a4 4 0 100-8 4 4 0 000 8zM12 2.5v2M12 19.5v2M4.6 4.6L6 6M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4L6 18M18 6l1.4-1.4",
    "moon": "M20 14.5A8 8 0 019.5 4a8 8 0 1010.5 10.5z",
    "monitor": "M3 4.5h18v12H3zM8.5 20h7M12 16.5V20",
    "chev": "M9 6l6 6-6 6",
    "usb": "M9 2h6v6H9zM7 8h10v9a5 5 0 01-10 0zM11 4h.01M13 4h.01",
    "eye": "M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12zM12 15a3 3 0 100-6 3 3 0 000 6z",
}
GITHUB_MARK = ("M12 2C6.48 2 2 6.58 2 12.25c0 4.53 2.87 8.37 6.84 9.73.5.09.68-.22.68-.49 0-.24-.01-.88-.01-1.73"
               "-2.78.62-3.37-1.37-3.37-1.37-.45-1.18-1.11-1.49-1.11-1.49-.91-.64.07-.62.07-.62 1 .07 1.53 1.06 1.53 1.06"
               ".89 1.57 2.34 1.12 2.91.85.09-.66.35-1.12.63-1.37-2.22-.26-4.56-1.14-4.56-5.07 0-1.12.39-2.03 1.03-2.75"
               "-.1-.26-.45-1.3.1-2.71 0 0 .84-.28 2.75 1.05A9.4 9.4 0 0112 6.84c.85 0 1.7.12 2.5.34 1.91-1.33 2.75-1.05"
               " 2.75-1.05.55 1.41.2 2.45.1 2.71.64.72 1.03 1.63 1.03 2.75 0 3.94-2.34 4.81-4.57 5.06.36.32.68.94.68 1.9"
               " 0 1.37-.01 2.47-.01 2.81 0 .27.18.59.69.49A10.25 10.25 0 0022 12.25C22 6.58 17.52 2 12 2z")
DISCORD_MARK = ("M20.317 4.3698a19.7913 19.7913 0 00-4.8851-1.5152.0741.0741 0 00-.0785.0371c-.211.3753-.4447.8648-.6083 1.2495-1.8447-.2762-3.68-.2762-5.4868 0-.1636-.3933-.4058-.8742-.6177-1.2495a.077.077 0 00-.0785-.037 19.7363 19.7363 0 00-4.8852 1.515.0699.0699 0 00-.0321.0277C.5334 9.0458-.319 13.5799.0992 18.0578a.0824.0824 0 00.0312.0561c2.0528 1.5076 4.0413 2.4228 5.9929 3.0294a.0777.0777 0 00.0842-.0276c.4616-.6304.8731-1.2952 1.226-1.9942a.076.076 0 00-.0416-.1057c-.6528-.2476-1.2743-.5495-1.8722-.8923a.077.077 0 01-.0076-.1277c.1258-.0943.2517-.1923.3718-.2914a.0743.0743 0 01.0776-.0105c3.9278 1.7933 8.18 1.7933 12.0614 0a.0739.0739 0 01.0785.0095c.1202.099.246.1981.3728.2924a.077.077 0 01-.0066.1276 12.2986 12.2986 0 01-1.873.8914.0766.0766 0 00-.0407.1067c.3604.698.7719 1.3628 1.225 1.9932a.076.076 0 00.0842.0286c1.961-.6067 3.9495-1.5219 6.0023-3.0294a.077.077 0 00.0313-.0552c.5004-5.177-.8382-9.6739-3.5485-13.6604a.061.061 0 00-.0312-.0286zM8.02 15.3312c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9555-2.4189 2.157-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.9555 2.4189-2.1569 2.4189zm7.9748 0c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9554-2.4189 2.1569-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.946 2.4189-2.1568 2.4189Z")
REDDIT_MARK = "M12 0C5.373 0 0 5.373 0 12c0 3.314 1.343 6.314 3.515 8.485l-2.286 2.286C.775 23.225 1.097 24 1.738 24H12c6.627 0 12-5.373 12-12S18.627 0 12 0Zm4.388 3.199c1.104 0 1.999.895 1.999 1.999 0 1.105-.895 2-1.999 2-.946 0-1.739-.657-1.947-1.539v.002c-1.147.162-2.032 1.15-2.032 2.341v.007c1.776.067 3.4.567 4.686 1.363.473-.363 1.064-.58 1.707-.58 1.547 0 2.802 1.254 2.802 2.802 0 1.117-.655 2.081-1.601 2.531-.088 3.256-3.637 5.876-7.997 5.876-4.361 0-7.905-2.617-7.998-5.87-.954-.447-1.614-1.415-1.614-2.538 0-1.548 1.255-2.802 2.803-2.802.645 0 1.239.218 1.712.585 1.275-.79 2.881-1.291 4.64-1.365v-.01c0-1.663 1.263-3.034 2.88-3.207.188-.911.993-1.595 1.959-1.595Zm-8.085 8.376c-.784 0-1.459.78-1.506 1.797-.047 1.016.64 1.429 1.426 1.429.786 0 1.371-.369 1.418-1.385.047-1.017-.553-1.841-1.338-1.841Zm7.406 0c-.786 0-1.385.824-1.338 1.841.047 1.017.634 1.385 1.418 1.385.785 0 1.473-.413 1.426-1.429-.046-1.017-.721-1.797-1.506-1.797Zm-3.703 4.013c-.974 0-1.907.048-2.77.135-.147.015-.241.168-.183.305.483 1.154 1.622 1.964 2.953 1.964 1.33 0 2.47-.81 2.953-1.964.057-.137-.037-.29-.184-.305-.863-.087-1.795-.135-2.769-.135Z"
TIKTOK_MARK = ("M12.53.02C13.84 0 15.14.01 16.44 0c.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03"
               "c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94"
               "-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49"
               ".18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37"
               "-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61"
               ".19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z")
ICON_MENU = svg("M4 7h16M4 12h16M4 17h16")
ICON_CLOSE = svg("M6 6l12 12M18 6L6 18")
CURVE = ""   # the earlier design drew a curve under the page head; kept for the Help Center generator


# ---- links between the three sites -------------------------------------------------------------
def link(site, path):
    """The address of `path` on `site` ("main", "help", or "pkgs"), seen from `here`."""
    base = {"main": SITE, "help": HELP, "pkgs": PKGS, "blog": BLOG}[site]
    if site == CURRENT_SITE:
        return path or "./"
    return base + ("" if path in ("", "index.html") else path)


CURRENT_SITE = "main"


def set_site(name):
    global CURRENT_SITE
    CURRENT_SITE = name


# ---- header ------------------------------------------------------------------------------------
def theme_picker():
    """The theme button: System (the theme of the device), Light, or Dark."""
    opts = "".join(
        f'<li><button type="button" role="menuitemradio" aria-checked="false" data-set-theme="{k}">{svg(I[ic])}{t(en, ms)}{svg(I["check"], cls="tick")}</button></li>'
        for k, ic, en, ms in [("system", "monitor", "System", "Sistem"), ("light", "sun", "Light", "Cerah"), ("dark", "moon", "Dark", "Gelap")])
    return f"""<div class="theme" data-theme-picker>
        <button class="icon-btn theme-btn" type="button" aria-haspopup="true" aria-expanded="false" title="Theme / Tema" aria-label="Theme / Tema">{svg(I["monitor"], cls="ti ti-system")}{svg(I["sun"], cls="ti ti-light")}{svg(I["moon"], cls="ti ti-dark")}</button>
        <ul class="theme-menu" role="menu">{opts}</ul>
      </div>"""


LANG_SWITCH = """<div class="lang" role="group" aria-label="Language / Bahasa / 语言">
        <button type="button" data-set-lang="en" aria-pressed="true" title="English">EN</button>
        <button type="button" data-set-lang="ms" aria-pressed="false" title="Bahasa Melayu">BM</button>
        <button type="button" data-set-lang="zh" aria-pressed="false" title="中文" lang="zh-Hans">中文</button>
      </div>"""


def logo_imgs(lazy=False):
    lz = ' loading="lazy"' if lazy else ""
    # The ChoutesOS logo v9 (pack 302): the icon and the word ChoutesOS, white on dark, dark on light.
    return (f'<img class="logo-dark" src="assets/img/choutesos-lockup-white.svg" width="152" height="40" alt="ChoutesOS"{lz}>'
            f'<img class="logo-light" src="assets/img/choutesos-lockup-dark.svg" width="152" height="40" alt="ChoutesOS"{lz}>')


def header(current):
    """The bar at the top of every page. `current` is the page name, or "help" / "pkgs"."""
    chev = svg(I["chev"])

    def nav(href, en, ms, key, cls="nav-link"):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a class="{cls}" href="{href}"{cur}>{t(en, ms)}{chev}</a>'

    links = "".join([
        nav(link("main", "features.html"), "Features", "Ciri", "features.html"),
        nav(link("main", "screenshots.html"), "Screenshots", "Tangkapan skrin", "screenshots.html"),
        nav(link("main", "download.html"), "Download", "Muat turun", "download.html"),
        nav(link("blog", ""), "News", "Berita", "news"),
        nav(link("main", "community.html"), "Community", "Komuniti", "community.html"),
        nav(link("help", ""), "Help Center", "Pusat Bantuan", "help"),
        nav(link("main", "about.html"), "About", "Perihal", "about.html"),
        nav(link("main", "donate.html"), "Donate", "Derma", "donate.html", "nav-link nav-only-mobile"),
    ])
    return f"""<a class="skip" href="#main">{t("Skip to content", "Langkau ke kandungan")}</a>
<div class="dw-bar" role="region" aria-label="DistroWatch"><div class="wrap dw-row"><span class="dw-badge" aria-hidden="true"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 11v9H4v-9zM7 11l4-8a2 2 0 012 2v4h5.5a2 2 0 012 2.3l-1.2 7A2 2 0 0117.3 20H7"/></svg></span><p class="dw-text"><span class="dw-long">{t("Help ChoutesOS get listed on DistroWatch: press <strong>Recommend</strong> next to it.<span class='dw-free'> Free, no account needed.</span>", "Bantu ChoutesOS disenaraikan di DistroWatch: tekan <strong>Recommend</strong> di sebelahnya.<span class='dw-free'> Percuma, tanpa akaun.</span>")}</span><span class="dw-short">{t("Help ChoutesOS get listed on DistroWatch.", "Bantu ChoutesOS disenaraikan di DistroWatch.")}</span></p><a class="dw-btn" href="https://distrowatch.com/dwres.php?resource=links#new" target="_blank" rel="noopener"><span class="dw-long">{t("Recommend on DistroWatch", "Cadangkan di DistroWatch")}</span><span class="dw-short">{t("Recommend", "Cadangkan")}</span>{svg(I["external"])}</a><button type="button" class="dw-close" data-dw-close aria-label="Close" title="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button></div></div>
<header class="site-header" data-header>
  <div class="wrap bar">
    <a class="brand" href="{link("main", "")}" aria-label="ChoutesOS">{logo_imgs()}</a>
    <nav class="nav" id="site-nav" aria-label="Main">
      {links}
      <div class="nav-foot">
        <div class="row">{t("Language", "Bahasa")}{LANG_SWITCH}</div>
        <a class="btn btn-light btn-big" href="{link("main", "download.html")}">{svg(I["download"])}{t("Download ChoutesOS", "Muat turun ChoutesOS")}</a>
      </div>
    </nav>
    <div class="bar-end">
      {LANG_SWITCH}
      {theme_picker()}
      <a class="btn btn-small btn-light bar-download" href="{link("main", "download.html")}">{svg(I["download"])}{t("Download", "Muat turun")}</a>
      <button class="icon-btn menu-toggle" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="Menu">{ICON_MENU}{ICON_CLOSE}</button>
    </div>
  </div>
</header>"""


# ---- the last-release note: a glass card beside the download, a quiet line in the footer -------
OS_NOTE_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg>'
def os_note():
    return f'<div class="os-card glass" role="note"><span class="os-badge" aria-hidden="true">{OS_NOTE_ICON}</span><p>{t("<strong>ChoutesOS 2026.12.05 is the latest and final release.</strong> You can keep using ChoutesOS as normal.", "<strong>ChoutesOS 2026.12.05 ialah keluaran terkini dan terakhir.</strong> Anda boleh terus menggunakan ChoutesOS seperti biasa.")}</p></div>'
def os_foot():
    return f'<p class="os-foot">{t("<strong>ChoutesOS 2026.12.05 is the latest and final release.</strong> You can keep using ChoutesOS as normal.", "<strong>ChoutesOS 2026.12.05 ialah keluaran terkini dan terakhir.</strong> Anda boleh terus menggunakan ChoutesOS seperti biasa.")}</p>'


# ---- footer ------------------------------------------------------------------------------------
def footer():
    def col(title_en, title_ms, items):
        lis = "".join(f'<li><a href="{h}">{t(en, ms)}</a></li>' for h, en, ms in items)
        return f'<div class="foot-col">{b("h2", title_en, title_ms)}<ul>{lis}</ul></div>'

    cols = "".join([
        col("ChoutesOS", "ChoutesOS", [
            (link("main", "features.html"), "Features", "Ciri"),
            (link("main", "screenshots.html"), "Screenshots", "Tangkapan skrin"),
            (link("main", "download.html"), "Download", "Muat turun"),
            (link("blog", ""), "News & Updates", "Berita & Kemas Kini"),
            (RELEASE_NOTES, "Release notes", "Nota keluaran"),
            (link("pkgs", ""), "Package mirror", "Cermin pakej"),
        ]),
        col("Help", "Bantuan", [
            (link("help", ""), "Help Center", "Pusat Bantuan"),
            (link("help", "installation.html"), "How to install", "Cara memasang"),
            (link("help", "system-requirements.html"), "System requirements", "Keperluan sistem"),
            (DISCORD, "Report a problem (Discord)", "Laporkan masalah (Discord)"),
            (f"{HUB}/issues/new?template=bug_report.yml", "Report on GitHub", "Lapor di GitHub"),
        ]),
        col("Community", "Komuniti", [
            (DISCORD, "Discord", "Discord"),
            (REDDIT, "Reddit", "Reddit"),
            (TIKTOK, "TikTok", "TikTok"),
            (GITHUB, "GitHub", "GitHub"),
            (link("main", "community.html"), "Get involved", "Sertai komuniti"),
            (DISTROSCOPE, "Review on DistroScope", "Ulas di DistroScope"),
            (SF_REVIEWS, "Review on SourceForge", "Ulas di SourceForge"),
            (link("main", "donate.html"), "Donate", "Derma"),
        ]),
        col("Project", "Projek", [
            (link("main", "about.html"), "About", "Perihal"),
            (link("main", "press.html"), "Press kit", "Kit media"),
            (link("main", "services.html"), "Services", "Perkhidmatan"),
            (link("main", "index.html#partners"), "Partners", "Rakan kongsi"),
            (link("main", "terms.html"), "Terms of Use", "Terma Penggunaan"),
            (link("main", "privacy.html"), "Privacy Policy", "Dasar Privasi"),
            (link("main", "cookies.html"), "Cookie Policy", "Dasar Kuki"),
        ]),
    ])
    social = "".join(f'<a href="{h}" title="{n}" aria-label="{n}">{ic}</a>' for h, n, ic in [
        (DISCORD, "Discord", svg(DISCORD_MARK, fill=True)),
        (REDDIT, "Reddit", svg(REDDIT_MARK, fill=True)),
        (TIKTOK, "TikTok", svg(TIKTOK_MARK, fill=True)),
        (GITHUB, "GitHub", svg(GITHUB_MARK, fill=True)),
        (f"mailto:{EMAIL}", "Email", svg(I["mail"])),
    ])
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="foot-top">
      <div class="foot-brand">
        <a href="{link("main", "")}" aria-label="ChoutesOS">{logo_imgs(True)}</a>
        {b("p", "A free, stable Linux system for gaming and everyday computing, built on Arch Linux. Developed in Malaysia.",
               "Sistem Linux percuma dan stabil untuk permainan dan kegunaan harian, dibina di atas Arch Linux. Dibangunkan di Malaysia.")}
        <div class="social">{social}</div>
      </div>
      <div class="foot-cta">
        {b("p", "Questions, ideas, or just want to say hello? The community is on Discord.",
               "Ada soalan, idea, atau sekadar mahu menegur? Komuniti ada di Discord.")}
        <a class="btn btn-violet" href="{DISCORD}">{svg(DISCORD_MARK, fill=True)}{t("Join the Discord server", "Sertai pelayan Discord")}</a>
      </div>
    </div>
    <div class="foot-cols">{cols}</div>
    <div class="legal">
      
      {b("p", "&copy; 2026 ChoutesOS. The ChoutesOS name, its logo, and its stick figure are trademarks of ChoutesOS.",
             "&copy; 2026 ChoutesOS. Nama ChoutesOS, logonya dan watak orang lidinya ialah tanda dagangan ChoutesOS.")}
      {b("p", "Linux&reg; is the registered trademark of Linus Torvalds in the U.S. and other countries. ChoutesOS is built on Arch Linux and is not affiliated with or endorsed by the Arch Linux project. KDE&reg; is a registered trademark of KDE e.V. Other names and logos belong to their owners.",
             "Linux&reg; ialah tanda dagangan berdaftar Linus Torvalds di Amerika Syarikat dan negara lain. ChoutesOS dibina di atas Arch Linux dan tidak bergabung dengan atau disokong oleh projek Arch Linux. KDE&reg; ialah tanda dagangan berdaftar KDE e.V. Nama dan logo lain milik pemiliknya masing-masing.")}
      {b("p", f'ChoutesOS costs nothing and shows no advertising; it is supported by its users\' <a href="{link("main", "donate.html")}">donations</a>. The software it ships is open source, and every component keeps its own licence: see the <a href="https://archlinux.org/packages/">Arch Linux packages</a>, the <a href="https://aur.archlinux.org/">AUR</a>, and the <a href="{PKGS}">ChoutesOS package mirror</a>. Missing a piece of source code? <a href="mailto:{EMAIL}">Write to me</a>.',
             f'ChoutesOS tidak dikenakan bayaran dan tidak memaparkan iklan; ia disokong oleh <a href="{link("main", "donate.html")}">derma</a> penggunanya. Perisian yang disertakan ialah sumber terbuka, dan setiap komponen kekal dengan lesennya sendiri: lihat <a href="https://archlinux.org/packages/">pakej Arch Linux</a>, <a href="https://aur.archlinux.org/">AUR</a> dan <a href="{PKGS}">cermin pakej ChoutesOS</a>. Kod sumber yang dicari tiada? <a href="mailto:{EMAIL}">Tulis kepada saya</a>.')}
    </div>
  </div>
</footer>"""


# ---- no loading screen (pack 269b: the websites open at once) ----------------------------------
SPLASH_HEAD = ""
SPLASH_BODY = ""


# ---- before the page is drawn: language and theme ----------------------------------------------
HEAD_SCRIPT = """<meta name="theme-color" content="#08080C" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<script>
  (function () {
    var d = document.documentElement, l = null, p = null;
    // The cookie of choutes.com is shared by the three websites; local storage is the fallback.
    function ck(n) { var m = document.cookie.match(new RegExp("(?:^|; )" + n + "=([^;]*)")); return m ? m[1] : null; }
    try { l = ck("choutes-lang") || localStorage.getItem("choutes-lang"); p = ck("choutes-theme") || localStorage.getItem("choutes-theme"); } catch (e) {}
    var q = location.search.match(/[?&]lang=(en|ms|zh)\\b/);
    if (q) l = q[1];
    // No language chosen yet: the country of the visitor decides (Malaysia and Brunei: Malay;
    // China, Taiwan, Hong Kong, and Macau: Chinese; everywhere else: English).
    if (l !== "en" && l !== "ms" && l !== "zh") {
      var cc = d.getAttribute("data-cc") || "";
      l = /^(MY|BN)$/.test(cc) ? "ms" : /^(CN|TW|HK|MO)$/.test(cc) ? "zh" : "en";
      d.setAttribute("data-lang-auto", "");
    }
    if (l === "ms" || l === "zh") d.lang = l;
    // A weak device (few processor cores, little memory, data saver, or reduced motion asked):
    // the pages leave out the heavy effects (blur, glass, moving light, the loading screen).
    try {
      var n = navigator, c = n.connection || {};
      if ((n.hardwareConcurrency && n.hardwareConcurrency <= 4) || (n.deviceMemory && n.deviceMemory <= 4) || c.saveData ||
          /(^|-)2g$/.test(c.effectiveType || "") || (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches)) d.classList.add("lite");
    } catch (e) {}
    if (p !== "light" && p !== "dark") p = "system";
    var light = p === "light" || (p === "system" && window.matchMedia && matchMedia("(prefers-color-scheme: light)").matches);
    d.setAttribute("data-theme", light ? "light" : "dark");
    d.setAttribute("data-theme-pref", p);
    try { if ((ck("choutes-dw-notice") || localStorage.getItem("choutes-dw-notice")) === "closed") d.classList.add("dw-off"); } catch (e) {}
  })();
</script>
"""


RELEASED_EN = "28 November 2026"
RELEASED_MS = "28 November 2026"
NOTICE_EN = ("The main applications are on the installation image, and the installer sets up the ChoutesOS kernel "
             "for your processor, with GRUB or systemd-boot. Updates now come from the ChoutesOS mirror, "
             "packages.choutes.com, and Software is redesigned. Computers that already run ChoutesOS receive "
             "the updates through Software; there is no need to install again.")
NOTICE_MS = ("Aplikasi utama kini ada dalam imej pemasangan, dan pemasang menyediakan kernel ChoutesOS "
             "untuk pemproses anda, dengan GRUB atau systemd-boot. Kemas kini kini datang dari cermin ChoutesOS, "
             "packages.choutes.com, dan Software direka semula. Komputer yang sudah menggunakan ChoutesOS menerima "
             "kemas kini melalui Software; tidak perlu memasang semula.")


def _notice(more):
    link = (f' <a href="{BLOG}">{t("Read the news", "Baca berita")}</a>' if more else "")
    return (f'<div class="notice" role="status">{svg(I["info"])}<div><strong>{t(f"ChoutesOS {VERSION} is here", f"ChoutesOS {VERSION} kini tersedia")}</strong>'
            f'<p>{t(NOTICE_EN, NOTICE_MS)}{link}</p></div></div>')


NOTICE_BOX = _notice(True)
NOTICE_BOX_PLAIN = _notice(False)

NEWHERE_BOX = (f'<div class="newhere"><div><strong>{t("New here?", "Baru di sini?")}</strong>'
               f'<p>{t("ChoutesOS is a free Linux system for gaming and everyday computing, built on Arch Linux. Download it from SourceForge, MediaFire, Google Drive, Gofile, or MEGA. Join the Discord to hear about new versions and what is happening.", "ChoutesOS ialah sistem Linux percuma untuk permainan dan penggunaan harian, dibina atas Arch Linux. Muat turunnya dari SourceForge, MediaFire, Google Drive, Gofile atau MEGA. Sertai Discord untuk tahu tentang versi baharu dan perkembangan terkini.")}</p></div>'
               f'<a class="btn btn-light" href="{DISCORD}" target="_blank" rel="noopener">{t("Join the Discord", "Sertai Discord")}</a></div>')

# ---- the page frame ----------------------------------------------------------------------------
def page(out, name, title_en, title_ms, desc, body, current=None, canonical=None, extra_head="",
         scripts=("site.js",), body_class="", noindex=False, bare=False):
    """bare: no header, footer, or loading screen (the page that starts the download)."""
    full_en = f"{title_en} — ChoutesOS" if title_en != "ChoutesOS" else "ChoutesOS — Linux for gaming and everyday computing"
    full_ms = f"{title_ms} — ChoutesOS" if title_ms != "ChoutesOS" else "ChoutesOS — Linux untuk permainan dan kegunaan harian"
    _z = zh(title_en)
    full_zh = (f"{_z} — ChoutesOS" if _z else "") if title_en != "ChoutesOS" else "ChoutesOS — 为游戏和日常使用打造的 Linux"
    base = {"main": SITE, "help": HELP, "pkgs": PKGS, "blog": BLOG}[CURRENT_SITE]
    canon = canonical if canonical is not None else base + ("" if name == "index.html" else name)
    base_tag = '<base href="/">\n' if name == "404.html" else ""
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    js = "".join(f'<script src="assets/js/{s}?v={ASSET_V}" defer></script>\n' for s in scripts)
    bc = f' class="{body_class}"' if body_class else ""
    html = f"""<!doctype html>
<html lang="en" data-theme="dark" data-theme-pref="system" data-title-en="{full_en}" data-title-ms="{full_ms}"{f' data-title-zh="{full_zh}"' if full_zh else ""}>
<head>
<meta charset="utf-8">
{base_tag}<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full_en}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ChoutesOS">
<meta property="og:title" content="{full_en}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="https://choutes.com/assets/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://choutes.com/assets/img/og-image.jpg">
<link rel="icon" href="assets/img/icon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/Inter-Regular.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="assets/fonts/Poppins-Bold.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="assets/css/site.css?v={ASSET_V}">
{extra_head}{HEAD_SCRIPT}{"" if bare else SPLASH_HEAD}</head>
<body{bc}>
{"" if bare else SPLASH_BODY + header(current or name)}
<main id="main">
{body}
</main>
{"" if bare else footer()}
{js}</body>
</html>
"""
    # Pictures get ?v= too, so a browser that kept an old logo for up to 7 days loads the new one.
    html = _re.sub(r'(assets/img/[A-Za-z0-9_./-]+\.(?:webp|png|svg|jpg))(?![A-Za-z0-9_?])', r'\1?v=' + ASSET_V, html)
    p = _pl.Path(out) / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html, encoding="utf-8")


def copy_assets(out, img_names=None):
    """Copies the shared assets (CSS, JavaScript, fonts, logo) into another site."""
    import shutil
    src = (HERE6.parent / "choutes.com" if (HERE6.parent / "choutes.com").is_dir() else HERE6.parent / "site6") / "assets"
    out = _pl.Path(out) / "assets"
    for d in ("fonts",):
        shutil.copytree(src / d, out / d, dirs_exist_ok=True)
    (out / "css").mkdir(parents=True, exist_ok=True)
    shutil.copy(HERE6 / "site7.css", out / "css" / "site.css")
    (out / "js").mkdir(parents=True, exist_ok=True)
    shutil.copy(HERE6 / "site7.js", out / "js" / "site.js")
    (out / "img").mkdir(parents=True, exist_ok=True)
    for n in ["logo-white.png", "logo-dark.png", "icon.svg", "favicon-32.png", "apple-touch-icon.png",
              "choutesos-lockup-white.svg", "choutesos-lockup-dark.svg", "choutesos-icon.svg",
              "mascot-stand.svg", "mascot-wave.svg", "mascot-celebrate.svg", "mascot-explorer.svg"] + list(img_names or []):
        shutil.copy(src / "img" / n, out / "img" / n)


# ---- DistroScope and SourceForge badges (Wafiq's codes, 25 Dec 2026; DistroScope's LTS badge left out: ChoutesOS has no LTS release and it shows "not found")
def badges():
    ds = "".join(f'<a href="{DISTROSCOPE}" target="_blank" rel="noopener"><img src="{src}" alt="{alt}" height="20" loading="lazy"></a>' for src, alt in [
        ("https://www.distroscope.com/badge/choutes-os.svg", "ChoutesOS &ndash; DistroScope"),
        ("https://www.distroscope.com/badge/choutes-os/rank.svg", "ChoutesOS &ndash; DistroScope"),
    ])
    sf = "".join(f'<a href="{SF_LATEST}" target="_blank" rel="noopener"><img alt="Download ChoutesOS" src="https://img.shields.io/sourceforge/{k}/choutes-project.svg" height="20" loading="lazy"></a>' for k in ("dm", "dw", "dd", "dt"))
    awards = "".join(f'<div class="sf-root" data-id="4169974" data-badge="{badge}"{meta} style="width:125px"><a href="{SF_PROJECT}" target="_blank" rel="noopener">ChoutesOS</a></div>' for badge, meta in [
        ("oss-users-love-us-white", ""),
        ("oss-rising-star-white", ' data-metadata="achievement=oss-rising-star"'),
    ])
    script = "<script>(function () {var sc=document.createElement('script');sc.async=true;sc.src='https://b.sf-syn.com/badge_js?sf_id=4169974';var p=document.getElementsByTagName('script')[0];p.parentNode.insertBefore(sc, p);})();</script>"
    return f'<div class="badge-row">{ds}{sf}</div><div class="badge-row sf-awards">{awards}</div>{script}'
