"""Builds a preview of the 2027 look of the ChoutesOS websites: look8.py [OUT].

OUT gets index.html (the home page of choutes.com) and docs/installation.html (one page of the Help
Center), with their own assets. The text comes from the corrected content of 1 January 2027."""
import datetime
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common6 as c  # noqa: E402
from common6 import (DISCORD, DISCORD_MARK, EMAIL, FACEBOOK, FACEBOOK_MARK, GITHUB, GITHUB_MARK, I, ISSUES,  # noqa: E402
                     REDDIT, REDDIT_MARK, STABLE_DATE_EN, STABLE_DATE_MS, TIKTOK, TIKTOK_MARK, YOUTUBE,
                     YOUTUBE_MARK, ZH, svg, zh_key)

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent / "look8-preview")
V = "2027.01.01-look8"
SITE, HELP, PKGS, BLOG = c.SITE, c.HELP, c.PKGS, c.BLOG
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
             "November", "December"]
MONTHS_MS = ["Januari", "Februari", "Mac", "April", "Mei", "Jun", "Julai", "Ogos", "September", "Oktober", "November",
             "Disember"]


def stable_day():
    """The day (Asia/Kuala_Lumpur) the Stable package list was last published.

    Read from the Last-Modified of packages.choutes.com/x86_64/choutes.db at build time, so the date on the page
    follows the real publish. CHOUTES_STABLE_DAY=YYYY-MM-DD overrides it; without network the date in common6
    stays."""
    import datetime as dt
    import email.utils
    import os
    import urllib.request
    day = os.environ.get("CHOUTES_STABLE_DAY")
    if day:
        return dt.date.fromisoformat(day)
    try:
        req = urllib.request.Request(PKGS.rstrip("/") + "/x86_64/choutes.db", method="HEAD",
                                     headers={"User-Agent": "choutes-site-build"})
        with urllib.request.urlopen(req, timeout=15) as r:
            when = email.utils.parsedate_to_datetime(r.headers["Last-Modified"])
        return (when + dt.timedelta(hours=8)).date()
    except Exception:
        return None


_day = stable_day()
if _day:
    STABLE_DATE_EN = f"{_day.day} {MONTHS_EN[_day.month - 1]} {_day.year}"
    STABLE_DATE_MS = f"{_day.day} {MONTHS_MS[_day.month - 1]} {_day.year}"
    STABLE_DATE_ZH = f"{_day.year} 年 {_day.month} 月 {_day.day} 日"
else:
    STABLE_DATE_ZH = "2026 年 12 月 27 日"


# ---- pictures ---------------------------------------------------------------------------------
# PICTURE SLOTS. The site shows no pictures of the system until Wafiq supplies them (after his Beta testing,
# before the new ISO). To add one, put it in web/generator/pictures/ under the name below; the page then shows it
# in a glass frame in place of the panel that stands there now. Nothing else needs to change.
#   desktop.webp   home page, under the hero: the whole desktop, 16:9, at least 2400 px wide
#   updates.webp   home page, "Updates, when it suits you": Settings, Updates, about 16:10
#   gaming.webp    home page, "Play your games": Settings, Gaming or Tritron Launcher, about 16:10
#   software.webp  home page, "Find apps in Software": Software, Home, about 16:10
PIC_DIR = HERE / "pictures"
TRITRON_ICON = HERE / "static" / "tritron-launcher.png"


def picture(name, alt, eager=False):
    """The framed picture `name` if Wafiq has supplied it, otherwise None."""
    f = PIC_DIR / f"{name}.webp"
    if not f.exists():
        return None
    from PIL import Image
    w, h = Image.open(f).size
    PICS.add(name)
    return shot(name, alt, w, h, eager=eager)


PICS = set()


def T(en, ms, zh=None):
    """Inline text in English, Malay and Chinese."""
    if zh:
        ZH[zh_key(en)] = zh
    return c.t(en, ms)


def B(tag, en, ms, zh=None, attrs=""):
    """A block in English, Malay and Chinese."""
    if zh:
        ZH[zh_key(en)] = zh
    return c.b(tag, en, ms, attrs)


def ico(name):
    return svg(I[name])


def mark(d):
    return svg(d, fill=True)


DL_OFF = (f'<a class="btn btn-main" aria-disabled="true" role="link" tabindex="-1">{ico("download")}'
          f'{T("Download: coming soon", "Muat turun: akan datang", "下载：即将推出")}</a>')
CROSS = "M6 6l12 12M18 6L6 18"
YEARS = f'2026&ndash;<span data-year>{datetime.date.today().year}</span>'

# The guides of the docs (choutes.com/docs), read from the Help Center pages so the titles stay the same.
DOC_SECTIONS = [("start", "Getting started", "Bermula", "入门"), ("use", "Using ChoutesOS", "Menggunakan ChoutesOS", "使用 ChoutesOS"),
                ("system", "System and hardware", "Sistem dan perkakasan", "系统和硬件"), ("help", "Help", "Bantuan", "帮助"),
                ("more", "Privacy and the project", "Privasi dan projek", "隐私和项目")]
DOC_PAGES = re.findall(r'PAGE3\(\s*"([\w-]+)",\s*"(\w+)",\s*\(\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)"',
                       (HERE / "help_pages_1.py").read_text(encoding="utf-8"))


# ---- the frame of every page -------------------------------------------------------------------
# Language and theme are set before the page paints. The theme is dark unless the visitor picked light.
HEAD_JS = """<script>
(function () {
  var d = document.documentElement, l = null, t = null;
  function ck(n) { var m = document.cookie.match(new RegExp("(?:^|; )" + n + "=([^;]*)")); return m ? m[1] : null; }
  try { l = ck("choutes-lang") || localStorage.getItem("choutes-lang"); t = ck("choutes-theme") || localStorage.getItem("choutes-theme"); } catch (e) {}
  var q = location.search.match(/[?&]lang=(en|ms|zh)\\b/); if (q) l = q[1];
  var qt = location.search.match(/[?&]theme=(light|dark)\\b/); if (qt) t = qt[1];
  if (l !== "en" && l !== "ms" && l !== "zh") {
    var cc = d.getAttribute("data-cc") || "";
    l = /^(MY|BN)$/.test(cc) ? "ms" : /^(CN|TW|HK|MO)$/.test(cc) ? "zh" : "en";
  }
  d.lang = l;
  d.setAttribute("data-theme", t === "light" ? "light" : "dark");
})();
</script>"""


def logos(root, lazy=False):
    lz = ' loading="lazy"' if lazy else ""
    return (f'<img class="on-dark" src="{root}assets/img/choutesos-lockup-white.svg" width="152" height="40" alt="ChoutesOS"{lz}>'
            f'<img class="on-light" src="{root}assets/img/choutesos-lockup-dark.svg" width="152" height="40" alt="ChoutesOS"{lz}>')


def header(current, root):
    def nav(href, en, ms, zh, key, cls=""):
        cur = ' aria-current="page"' if key == current else ""
        c_ = f' class="{cls}"' if cls else ""
        return f'<a href="{href}"{c_}{cur}>{T(en, ms, zh)}</a>'
    links = "".join([
        nav(f"{root}docs/index.html", "Docs", "Dokumentasi", "文档", "docs"),
        nav(BLOG, "News", "Berita", "新闻", "news"),
        nav(f"{root}community.html", "Community", "Komuniti", "社区", "community"),
        nav(f"{root}download.html", "Download", "Muat turun", "下载", "download"),
        nav(f"{root}about.html", "About", "Perihal", "关于", "about"),
        nav(f"{root}donate.html", "Donate", "Derma", "捐赠", "donate", "nav-donate"),
    ])
    theme = (f'<button class="icon-btn theme-toggle" type="button" data-theme-toggle>'
             f'<span class="to-light">{ico("sun")}</span><span class="to-dark">{ico("moon")}</span>'
             f'<span class="sr-only">{T("Switch between dark and light", "Tukar antara gelap dan cerah", "切换深色和浅色")}</span></button>')
    return f"""<a class="skip" href="#main">{T("Skip to content", "Langkau ke kandungan", "跳到内容")}</a>
<header class="hd">
  <div class="wrap hd-in">
    <a class="hd-logo" href="{root}index.html">{logos(root)}</a>
    <nav class="hd-nav" id="nav" aria-label="Main">{links}</nav>
    <div class="hd-end">
      <a class="icon-btn hd-social" href="{DISCORD}" target="_blank" rel="noopener" title="Discord">{mark(DISCORD_MARK)}<span class="sr-only">Discord</span></a>
      <a class="icon-btn hd-social" href="{GITHUB}" target="_blank" rel="noopener" title="GitHub">{mark(GITHUB_MARK)}<span class="sr-only">GitHub</span></a>
      {theme}
      {c.LANG_SWITCH}
      <a class="btn btn-main btn-small hd-dl" aria-disabled="true" role="link" tabindex="-1">{T("Download", "Muat turun", "下载")}</a>
      <button class="icon-btn menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="Menu">{svg("M4 7h16M4 12h16M4 17h16")}</button>
    </div>
  </div>
</header>"""


def footer(root):
    def col(title, items):
        lis = "".join(f'<li><a href="{h}">{label}</a></li>' for h, label in items)
        return f'<nav aria-label="{re.sub("<[^>]+>", "", title)[:40]}">{title}<ul>{lis}</ul></nav>'
    d = f"{root}docs/"
    cols = "".join([
        col(B("h2", "Docs", "Dokumentasi", "文档"), [
            (f"{d}index.html", T("Overview", "Gambaran keseluruhan", "概览")),
            (f"{d}installation.html", T("Install ChoutesOS", "Pasang ChoutesOS", "安装 ChoutesOS")),
            (f"{d}updates.html", T("Updates", "Kemas kini", "更新")),
            (f"{d}gaming.html", T("Gaming", "Permainan", "游戏")),
            (f"{d}faq.html", T("Questions", "Soalan", "常见问题")),
        ]),
        col(B("h2", "ChoutesOS", "ChoutesOS"), [
            (f"{root}download.html", T("Download", "Muat turun", "下载")),
            (BLOG, T("News", "Berita", "新闻")),
            (PKGS, T("Package server", "Pelayan pakej", "软件包服务器")),
            (ISSUES, T("Report a problem", "Laporkan masalah", "报告问题")),
        ]),
        col(B("h2", "The project", "Projek", "项目"), [
            (f"{root}about.html", T("About", "Perihal", "关于")),
            (f"{root}community.html", T("Community", "Komuniti", "社区")),
            (f"{root}donate.html", T("Donate", "Derma", "捐赠")),
            (GITHUB, "GitHub"),
        ]),
    ])
    social = "".join(f'<a class="icon-btn" href="{h}" target="_blank" rel="noopener" title="{n}">{mark(m)}<span class="sr-only">{n}</span></a>'
                     for h, m, n in [(DISCORD, DISCORD_MARK, "Discord"), (YOUTUBE, YOUTUBE_MARK, "YouTube"),
                                     (FACEBOOK, FACEBOOK_MARK, "Facebook"), (REDDIT, REDDIT_MARK, "Reddit"),
                                     (TIKTOK, TIKTOK_MARK, "TikTok"), (GITHUB, GITHUB_MARK, "GitHub")])
    return f"""<footer class="ft">
  <div class="wrap">
    <div class="ft-top">
      <div class="ft-brand">
        <a href="{root}index.html">{logos(root, lazy=True)}</a>
        {B("p", "A free Linux system for gaming and everyday computing, made in Malaysia.", "Sistem Linux percuma untuk permainan dan kegunaan harian, dibuat di Malaysia.", "为游戏和日常使用打造的免费 Linux 系统，来自马来西亚。")}
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <div class="ft-social">{social}</div>
      </div>
      <div class="ft-cols">{cols}</div>
    </div>
    <div class="ft-legal">
      <p>&copy; {YEARS} Choutes Project</p>
      <nav aria-label="Legal"><a href="{root}terms.html">{T("Terms of use", "Terma penggunaan", "使用条款")}</a><a href="{root}privacy.html">{T("Privacy", "Privasi", "隐私")}</a><a href="{root}cookies.html">{T("Cookies", "Kuki", "Cookie")}</a></nav>
      {B("p", "Linux&reg; is the registered trademark of Linus Torvalds in the U.S. and other countries. Other names and logos belong to their owners.", "Linux&reg; ialah tanda dagangan berdaftar Linus Torvalds di A.S. dan negara lain. Nama dan logo lain adalah milik pemiliknya.", "Linux&reg; 是 Linus Torvalds 在美国和其他国家的注册商标。其他名称和标志归其各自所有者所有。", 'class="tm"')}
    </div>
  </div>
</footer>"""


def page(path, title_en, title_ms, title_zh, desc, body, current, root):
    html = f"""<!doctype html>
<html lang="en" data-theme="dark" data-title-en="{title_en}" data-title-ms="{title_ms}" data-title-zh="{title_zh}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title_en}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#000000">
<link rel="icon" href="{root}assets/img/icon.svg" type="image/svg+xml">
<link rel="preload" href="{root}assets/fonts/Inter-Regular.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="{root}assets/fonts/Inter-SemiBold.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{root}assets/css/look.css?v={V}">
{HEAD_JS}
</head>
<body>
{header(current, root)}
<main id="main">
{body}
</main>
{footer(root)}
<script src="{root}assets/js/look.js?v={V}" defer></script>
</body>
</html>
"""
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html, encoding="utf-8")


def shot(name, alt, w, h, cap=None, eager=False):
    lz = "" if eager else ' loading="lazy"'
    fp = ' fetchpriority="high"' if eager else ""
    return f'<img src="assets/img/{name}.webp" width="{w}" height="{h}" alt="{alt}"{lz}{fp}>'


# ---- home page ---------------------------------------------------------------------------------
def art(icon, h, p, href, more):
    lead = f'<img src="assets/img/{icon[4:]}" width="26" height="26" alt="">' if icon.startswith("img:") else ico(icon)
    return f'<article class="art"><div class="art-ico">{lead}</div>{B("h3", *h)}{B("p", *p)}<a href="{href}">{T(*more)}</a></article>'


def home():
    arts = "".join([
        art("window", ("One Settings app", "Satu aplikasi Settings", "一个 Settings 应用"),
            ("Display, sound, network, accounts, updates, drivers and recovery, in eleven clear sections.",
             "Paparan, bunyi, rangkaian, akaun, kemas kini, pemacu dan pemulihan, dalam sebelas bahagian yang jelas.",
             "显示、声音、网络、账户、更新、驱动和恢复，分为十一个清晰的部分。"),
            "docs/desktop.html", ("The desktop and Settings", "Desktop dan Settings", "桌面和 Settings")),
        art("refresh", ("Updates at restart", "Kemas kini semasa mula semula", "重启时更新"),
            ("System updates download in the background and install the next time you restart, with a progress screen. You pick the Stable or Beta channel.",
             "Kemas kini sistem dimuat turun di latar belakang dan dipasang apabila anda memulakan semula, dengan skrin kemajuan. Anda memilih saluran Stable atau Beta.",
             "系统更新在后台下载，在下次重启时安装，并显示进度画面。你可以选择稳定版或测试版通道。"),
            "docs/updates.html", ("How updates work", "Cara kemas kini berfungsi", "了解更新方式")),
        art("img:tritron.png", ("Your games", "Permainan anda", "你的游戏"),
            ("Game Mode, a frame rate overlay and controllers are in Settings &gt; Gaming. Tritron Launcher keeps your games in one library and runs games made for Windows.",
             "Game Mode, paparan kadar bingkai dan pengawal ada di Settings &gt; Gaming. Tritron Launcher menyimpan permainan anda dalam satu pustaka dan menjalankan permainan untuk Windows.",
             "游戏模式、帧率显示和手柄都在 Settings &gt; Gaming 中。Tritron Launcher 把游戏放在同一个游戏库中，并能运行为 Windows 制作的游戏。"),
            "docs/gaming.html", ("Gaming on ChoutesOS", "Bermain di ChoutesOS", "在 ChoutesOS 上玩游戏")),
        art("bag", ("Apps in Software", "Aplikasi dalam Software", "在 Software 中获取应用"),
            ("Software finds apps from Flathub, FlatPark and ChoutesOS, installs them and keeps them up to date, with no terminal.",
             "Software mencari aplikasi daripada Flathub, FlatPark dan ChoutesOS, memasangnya dan memastikannya terkini, tanpa terminal.",
             "Software 可从 Flathub、FlatPark 和 ChoutesOS 查找应用，负责安装并保持更新，无需终端。"),
            "docs/software.html", ("Using Software", "Menggunakan Software", "使用 Software")),
    ])
    more = "".join(f'<li>{ico(i)}<span>{B("strong", *h)}{T(*p)}</span></li>' for i, h, p in [
        ("undo", ("Recovery built in", "Pemulihan terbina dalam", "内置恢复"),
         ("Go back to an earlier state, repair ChoutesOS or reset your settings.", "Kembali ke keadaan terdahulu, baiki ChoutesOS atau set semula tetapan anda.", "回到之前的状态、修复 ChoutesOS 或重置设置。")),
        ("shield", ("Safe by default", "Selamat secara lalai", "默认安全"),
         ("Secure Boot support, disk encryption when you install, and a firewall you manage in Settings.", "Sokongan Secure Boot, penyulitan cakera semasa memasang, dan tembok api yang anda urus dalam Settings.", "支持安全启动，安装时可加密磁盘，并可在 Settings 中管理防火墙。")),
        ("heart", ("Free, with no ads", "Percuma, tanpa iklan", "免费，无广告"),
         ("Free to download and to use, with no advertising and no telemetry.", "Percuma untuk dimuat turun dan digunakan, tanpa iklan dan tanpa telemetri.", "免费下载和使用，没有广告，也不收集遥测数据。")),
    ])
    yes = [
        ("You want a desktop that works from the first start: AMD and Intel graphics drivers are there, and Settings installs the NVIDIA driver in one click.",
         "Anda mahu desktop yang berfungsi dari permulaan pertama: pemacu grafik AMD dan Intel sudah ada, dan Settings memasang pemacu NVIDIA dengan satu klik.",
         "你想要首次启动就能用的桌面：已内置 AMD 和 Intel 显卡驱动，Settings 一键即可安装 NVIDIA 驱动。"),
        ("You play on Steam or run Windows games through Tritron Launcher, and want Game Mode ready.",
         "Anda bermain di Steam atau menjalankan permainan Windows melalui Tritron Launcher, dan mahu Game Mode sedia.",
         "你在 Steam 上玩游戏，或通过 Tritron Launcher 运行 Windows 游戏，并希望游戏模式随时可用。"),
        ("You have a 64-bit PC with at least 2 GB of memory and 25 GB of free disk space.",
         "Anda ada PC 64-bit dengan sekurang-kurangnya 2 GB memori dan 25 GB ruang cakera kosong.",
         "你有一台 64 位电脑，至少 2 GB 内存和 25 GB 可用磁盘空间。"),
        ("You would rather change settings in one app than type commands.",
         "Anda lebih suka menukar tetapan dalam satu aplikasi daripada menaip arahan.",
         "比起输入命令，你更愿意在一个应用里更改设置。"),
    ]
    no = [
        ("You play online games whose anti-cheat does not allow Linux.",
         "Anda bermain permainan dalam talian yang sistem anti-tipunya tidak membenarkan Linux.",
         "你玩的在线游戏的反作弊系统不支持 Linux。"),
        ("Your work depends on software that only runs on Windows or macOS and has no alternative on Linux.",
         "Kerja anda bergantung pada perisian yang hanya berjalan di Windows atau macOS dan tiada pengganti di Linux.",
         "你的工作依赖只能在 Windows 或 macOS 上运行、且在 Linux 上没有替代品的软件。"),
        ("You want to build a minimal system yourself from the command line. ChoutesOS is made to be used without a terminal.",
         "Anda mahu membina sistem minimum sendiri dari baris arahan. ChoutesOS dibuat untuk digunakan tanpa terminal.",
         "你想从命令行自己搭建一个精简系统。ChoutesOS 的设计是无需终端即可使用。"),
        ("You need to install today: downloads are closed until the new version is out.",
         "Anda perlu memasang hari ini: muat turun ditutup sehingga versi baharu keluar.",
         "你需要今天就安装：在新版本发布前暂停下载。"),
    ]
    fit_li = lambda rows, icon: "".join(f'<li>{svg(icon)}<span>{T(*r)}</span></li>' for r in rows)  # noqa: E731
    faq = "".join(f'<div>{B("h3", *q)}{B("p", *a)}</div>' for q, a in [
        (("Is ChoutesOS free?", "Adakah ChoutesOS percuma?", "ChoutesOS 免费吗？"),
         ("Yes. It is free to download and to use, with no advertising and no telemetry.", "Ya. Ia percuma untuk dimuat turun dan digunakan, tanpa iklan dan tanpa telemetri.", "是的。它可以免费下载和使用，没有广告，也不收集遥测数据。")),
        (("Can I keep Windows?", "Bolehkah saya kekalkan Windows?", "我可以保留 Windows 吗？"),
         ("Yes. Install ChoutesOS next to Windows and choose one of them each time the PC starts.", "Ya. Pasang ChoutesOS di sebelah Windows dan pilih salah satu setiap kali PC bermula.", "可以。把 ChoutesOS 安装在 Windows 旁边，每次开机时选择其中一个。")),
        (("Do I need to use a terminal?", "Perlukah saya menggunakan terminal?", "我需要使用终端吗？"),
         ("No. Settings looks after the system and its updates, and Software installs your apps.", "Tidak. Settings menjaga sistem dan kemas kininya, dan Software memasang aplikasi anda.", "不需要。Settings 负责系统及其更新，Software 负责安装应用。")),
        (("When can I download it?", "Bila boleh saya memuat turunnya?", "什么时候可以下载？"),
         ("The new installation image is not out yet. Join the Discord to hear when it is. If ChoutesOS is already on your PC, it keeps getting updates in Settings.",
          "Imej pemasangan baharu belum keluar. Sertai Discord untuk tahu bila ia keluar. Jika ChoutesOS sudah ada pada PC anda, ia terus menerima kemas kini dalam Settings.",
          "新的安装镜像尚未发布。加入 Discord 即可在发布时获知。如果你的电脑已经装有 ChoutesOS，它会继续在 Settings 中接收更新。")),
    ])
    side = "".join(
        f'<a href="{href}" target="_blank" rel="noopener">{mark(m)}<span><strong>{name}</strong><span>{T(*d)}</span></span></a>'
        for href, m, name, d in [
            (YOUTUBE, YOUTUBE_MARK, "YouTube", ("Videos of ChoutesOS", "Video ChoutesOS", "ChoutesOS 视频")),
            (FACEBOOK, FACEBOOK_MARK, "Facebook", ("Updates and posts", "Kemas kini dan hantaran", "动态和帖子")),
            (REDDIT, REDDIT_MARK, "Reddit", ("Questions and ideas", "Soalan dan idea", "问题和想法")),
            (GITHUB, GITHUB_MARK, "GitHub", ("The source code, and problem reports", "Kod sumber, dan laporan masalah", "源代码和问题报告")),
        ])
    # PICTURE SLOT: pictures/desktop.webp fills the frame under the hero; until then it shows the ChoutesOS mark
    desk = picture("desktop", "The ChoutesOS desktop", eager=True)
    stage_in = desk or (f'<div class="stage-mark"><img src="assets/img/icon.svg" width="112" height="112" alt="">'
                        f'{B("p", "Pictures of the new version will be shown here when it is released.", "Gambar versi baharu akan ditunjukkan di sini apabila ia dikeluarkan.", "新版本发布后，这里会展示它的截图。")}</div>')
    return f"""<section class="hero">
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <a class="status" href="{BLOG}">{T(f"Stable channel updated {STABLE_DATE_EN}", f"Saluran Stable dikemas kini {STABLE_DATE_MS}", f"稳定版通道已于 {STABLE_DATE_ZH} 更新")}</a>
        {B("h1", "A free Linux system for gaming and everyday computing", "Sistem Linux percuma untuk permainan dan kegunaan harian", "为游戏和日常使用打造的免费 Linux 系统")}
      </div>
      <div class="hero-side">
        {B("p", "A clean desktop, one Settings app for the whole system, and your games in one place. No terminal needed.", "Desktop yang kemas, satu aplikasi Settings untuk seluruh sistem, dan permainan anda di satu tempat. Tidak perlu terminal.", "整洁的桌面、一个管理整个系统的 Settings 应用，以及集中一处的游戏。无需终端。", 'class="hero-lead"')}
        <div class="hero-acts">
          {DL_OFF}
          <a class="btn btn-line" href="docs/installation.html">{T("Installation guide", "Panduan pemasangan", "安装指南")}</a>
        </div>
        <div class="links"><a href="docs/index.html">{T("Documentation", "Dokumentasi", "文档")}</a><a href="{BLOG}">{T("News", "Berita", "新闻")}</a><a href="{PKGS}">{T("Package server", "Pelayan pakej", "软件包服务器")}</a></div>
        {B("p", "The 2026.11.28 image has reached the end of its support, so downloads are closed until the new version is out. Installed PCs keep getting updates in Settings.", "Imej 2026.11.28 sudah tamat sokongan, jadi muat turun ditutup sehingga versi baharu keluar. PC yang sudah dipasang terus menerima kemas kini dalam Settings.", "2026.11.28 镜像已结束支持，因此在新版本发布前暂停下载。已安装的电脑会继续在 Settings 中接收更新。", 'class="hero-note"')}
      </div>
    </div>
    <figure class="stage">
      <!-- picture slot: desktop -->
      <div class="stage-frame">{stage_in}</div>
    </figure>
    <ul class="facts">
      <li>{T("<strong>2 GB</strong> of memory at least", "Sekurang-kurangnya <strong>2 GB</strong> memori", "至少 <strong>2 GB</strong> 内存")}</li>
      <li>{T("<strong>25 GB</strong> of disk space", "<strong>25 GB</strong> ruang cakera", "<strong>25 GB</strong> 磁盘空间")}</li>
      <li>{T("<strong>Stable</strong> and <strong>Beta</strong> update channels", "Saluran kemas kini <strong>Stable</strong> dan <strong>Beta</strong>", "<strong>稳定版</strong>和<strong>测试版</strong>更新通道")}</li>
    </ul>
  </div>
</section>

<section class="sec" id="what">
  <div class="wrap">
    <div class="split-head">
      {B("h2", "What is in ChoutesOS", "Apa yang ada dalam ChoutesOS", "ChoutesOS 包含什么")}
      {B("p", "Everything is set up when you start it for the first time. These are the parts you will use every day.", "Semuanya sudah disediakan apabila anda memulakannya buat kali pertama. Inilah bahagian yang anda gunakan setiap hari.", "首次启动时一切都已准备就绪。以下是你每天都会用到的部分。", 'class="sec-intro"')}
    </div>
    <div class="arts">{arts}</div>
    <ul class="more-list">{more}</ul>
  </div>
</section>

<section class="sec" id="fit">
  <div class="wrap">
    {B("h2", "Is ChoutesOS for you?", "Adakah ChoutesOS sesuai untuk anda?", "ChoutesOS 适合你吗？")}
    {B("p", "Before you replace your current system, check that ChoutesOS suits the programs and games you rely on.", "Sebelum anda menggantikan sistem semasa, pastikan ChoutesOS sesuai dengan program dan permainan yang anda gunakan.", "在替换当前系统之前，先确认 ChoutesOS 适合你依赖的程序和游戏。", 'class="sec-intro"')}
    <div class="fit">
      <div class="yes">{B("h3", "A good fit if", "Sesuai jika", "适合你，如果")}<ul>{fit_li(yes, I["check"])}</ul></div>
      <div class="no">{B("h3", "Look elsewhere if", "Cari pilihan lain jika", "建议另选，如果")}<ul>{fit_li(no, CROSS)}</ul></div>
    </div>
    <p class="fit-more"><a href="docs/system-requirements.html">{T("Check the system requirements", "Semak keperluan sistem", "查看系统要求")}</a></p>
  </div>
</section>

<section class="sec" id="faq">
  <div class="wrap">
    {B("h2", "Questions people ask", "Soalan yang sering ditanya", "常见问题")}
    <div class="faq">{faq}</div>
    <p class="faq-more"><a class="btn btn-line" href="docs/faq.html">{T("More questions and answers", "Lagi soalan dan jawapan", "更多问题与解答")}</a></p>
  </div>
</section>

<section class="sec" id="community">
  <div class="wrap">
    {B("h2", "Help build ChoutesOS", "Bantu bina ChoutesOS", "一起打造 ChoutesOS")}
    <div class="comm">
      <div class="comm-main">
        <div class="mk">{mark(DISCORD_MARK)}</div>
        {B("h3", "Join the Discord", "Sertai Discord", "加入 Discord")}
        {B("p", "Ask for help, tell me what to fix, test the Beta channel and hear first when the new version is out.", "Minta bantuan, beritahu saya apa yang perlu dibaiki, uji saluran Beta dan jadi yang pertama tahu apabila versi baharu keluar.", "寻求帮助、告诉我需要修复什么、测试测试版通道，并第一时间获知新版本发布。")}
        <a class="btn btn-main" href="{DISCORD}" target="_blank" rel="noopener">{T("Join the Discord server", "Sertai pelayan Discord", "加入 Discord 服务器")}</a>
      </div>
      <div class="comm-side">{side}</div>
    </div>
  </div>
</section>

<section class="get" id="get">
  <div class="wrap get-in">
    <div>
      {B("h2", "Get ChoutesOS", "Dapatkan ChoutesOS", "获取 ChoutesOS")}
      {B("p", "The new installation image is being prepared, and downloads open when it is ready. Already using ChoutesOS? Your updates keep coming in Settings.", "Imej pemasangan baharu sedang disediakan, dan muat turun dibuka apabila ia siap. Sudah menggunakan ChoutesOS? Kemas kini anda terus datang dalam Settings.", "新的安装镜像正在准备中，准备好后即开放下载。已经在用 ChoutesOS？更新会继续在 Settings 中推送。")}
    </div>
    <div class="get-acts">
      {DL_OFF}
      <a class="btn btn-line" href="docs/installation.html">{T("Read the installation guide", "Baca panduan pemasangan", "阅读安装指南")}</a>
    </div>
  </div>
</section>"""


# ---- one inner page: a guide of the docs --------------------------------------------------------
def doc_side(current):
    out = []
    for key, en, ms, zh in DOC_SECTIONS:
        items = "".join(
            f'<li><a href="{slug}.html"{" aria-current=\"page\"" if slug == current else ""}>{T(te, tm, tz)}</a></li>'
            for slug, sec, te, tm, tz in DOC_PAGES if sec == key)
        out.append(f'{B("h2", en, ms, zh)}<ul>{items}</ul>')
    return f'<aside class="side" aria-label="Docs">{"".join(out)}</aside>'


def inner():
    src = (HERE.parent / "help.choutes.com" / "installation.html").read_text(encoding="utf-8")
    art_ = re.search(r'<article class="wiki-article">(.*?)</article>', src, re.S).group(1)
    art_ = re.sub(r'<nav class="wiki-pager".*?</nav>', "", art_, flags=re.S)
    # links to other guides: their page in docs/
    art_ = re.sub(r'href="(?!https?:|#|mailto:)([^"]+)"', r'href="\1"', art_)
    toc = "".join(f'<li><a href="#{k}">{T(*v)}</a></li>' for k, v in [
        ("start", ("Start from the USB drive", "Mulakan daripada pemacu USB", "从 U 盘启动")),
        ("steps", ("The installer, step by step", "Pemasang, langkah demi langkah", "安装程序逐步说明")),
        ("windows", ("Next to Windows", "Di sebelah Windows", "与 Windows 并存")),
    ])
    return f"""<div class="wrap docs">
  {doc_side("installation")}
  <div class="doc-main">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">{T("Docs", "Dokumentasi", "文档")}</a><span aria-hidden="true">/</span>{T("Getting started", "Bermula", "入门")}</nav>
    <header class="doc-head">
      {B("h1", "Install ChoutesOS", "Pasang ChoutesOS", "安装 ChoutesOS")}
      {B("p", "Start the PC from the USB drive and follow the installer, alone or next to Windows.", "Mulakan PC daripada pemacu USB dan ikut pemasang, bersendirian atau di sebelah Windows.", "从 U 盘启动电脑并按照安装程序操作，可单独安装或与 Windows 并存。", 'class="lead"')}
    </header>
    <article class="doc-body">{art_}</article>
    <nav class="pager" aria-label="Pages">
      <a class="prev" href="usb.html"><small>{T("Previous", "Sebelum", "上一页")}</small>{T("Make a USB installation drive", "Buat pemacu USB pemasangan", "制作 U 盘安装盘")}</a>
      <a class="next" href="first-start.html"><small>{T("Next", "Seterusnya", "下一页")}</small>{T("After the installation", "Selepas pemasangan", "安装之后")}</a>
    </nav>
  </div>
  <aside class="toc" aria-label="On this page">{B("p", "On this page", "Dalam halaman ini", "本页内容")}<ol>{toc}</ol></aside>
</div>"""


# ---- assets ------------------------------------------------------------------------------------
def assets():
    from PIL import Image
    src = HERE.parent / "choutes.com" / "assets"
    dst = OUT / "assets"
    if OUT.exists():
        shutil.rmtree(OUT)
    (dst / "css").mkdir(parents=True)
    (dst / "js").mkdir()
    (dst / "img").mkdir()
    shutil.copytree(src / "fonts", dst / "fonts")
    shutil.copy(HERE / "look8.css", dst / "css" / "look.css")
    shutil.copy(HERE / "look8.js", dst / "js" / "look.js")
    for n in ("choutesos-lockup-white.svg", "choutesos-lockup-dark.svg", "icon.svg"):
        shutil.copy(src / "img" / n, dst / "img" / n)
    for n in PICS:
        shutil.copy(PIC_DIR / f"{n}.webp", dst / "img" / f"{n}.webp")
    Image.open(TRITRON_ICON).convert("RGBA").resize((96, 96), Image.LANCZOS).save(dst / "img" / "tritron.png", optimize=True)

if __name__ == "__main__":
    assets()
    page("index.html", "ChoutesOS: Linux for gaming and everyday computing", "ChoutesOS: Linux untuk permainan dan kegunaan harian",
         "ChoutesOS：为游戏和日常使用打造的 Linux", "ChoutesOS is a free Linux system for gaming and everyday computing.",
         home(), "home", "")
    # the inner page sits in docs/, one level down
    body = inner()
    page("docs/installation.html", "Install ChoutesOS: Docs", "Pasang ChoutesOS: Dokumentasi", "安装 ChoutesOS：文档",
         "How to install ChoutesOS from a USB drive, alone or next to Windows.", body, "docs", "../")
    print("built", OUT)
