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
          f'{T("Download: coming soon", "Muat turun: akan datang")}</a>')


YEARS = f'2026&ndash;<span data-year>{datetime.date.today().year}</span>'


# ---- the frame of every page -------------------------------------------------------------------
HEAD_JS = """<script>
(function () {
  var d = document.documentElement, l = null;
  function ck(n) { var m = document.cookie.match(new RegExp("(?:^|; )" + n + "=([^;]*)")); return m ? m[1] : null; }
  try { l = ck("choutes-lang") || localStorage.getItem("choutes-lang"); } catch (e) {}
  var q = location.search.match(/[?&]lang=(en|ms|zh)\\b/); if (q) l = q[1];
  if (l !== "en" && l !== "ms" && l !== "zh") {
    var cc = d.getAttribute("data-cc") || "";
    l = /^(MY|BN)$/.test(cc) ? "ms" : /^(CN|TW|HK|MO)$/.test(cc) ? "zh" : "en";
  }
  d.lang = l;
})();
</script>"""


def header(current, root):
    def nav(href, en, ms, zh, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{T(en, ms, zh)}</a>'
    links = "".join([
        nav(f"{root}index.html#what", "Features", "Ciri", None, "features"),
        nav(f"{root}index.html#start", "Download", "Muat turun", None, "download"),
        nav(BLOG, "News", "Berita", None, "news"),
        nav(f"{root}docs/index.html", "Docs", "Dokumentasi", "文档", "docs"),
        nav(f"{root}index.html#community", "Community", "Komuniti", None, "community"),
    ])
    over = " hd-over" if current == "home" else ""
    return f"""<a class="skip" href="#main">{T("Skip to content", "Langkau ke kandungan")}</a>
<header class="hd{over}">
  <div class="wrap hd-in">
    <a class="hd-logo" href="{root}index.html"><img class="logo-dark" src="{root}assets/img/choutesos-lockup-dark.svg" width="152" height="40" alt="ChoutesOS"><img class="logo-white" src="{root}assets/img/choutesos-lockup-white.svg" width="152" height="40" alt=""></a>
    <nav class="hd-nav" id="nav" aria-label="Main">{links}</nav>
    <div class="hd-end">
      {c.LANG_SWITCH}
      <a class="btn btn-main btn-small" aria-disabled="true" role="link" tabindex="-1">{T("Download", "Muat turun")}</a>
      <button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="Menu">{svg("M4 7h16M4 12h16M4 17h16")}</button>
    </div>
  </div>
</header>"""


def footer(root):
    def col(title, items):
        lis = "".join(f'<li><a href="{h}">{label}</a></li>' for h, label in items)
        return f"<div>{title}<ul>{lis}</ul></div>"
    cols = "".join([
        col(B("h2", "ChoutesOS", "ChoutesOS"), [
            (f"{root}index.html#what", T("Features", "Ciri")),
            (f"{root}index.html#start", T("Download", "Muat turun")),
            (BLOG, T("News", "Berita")),
            (PKGS, T("Package server", "Pelayan pakej", "软件包服务器")),
        ]),
        col(B("h2", "Docs", "Dokumentasi", "文档"), [
            (f"{root}docs/installation.html", T("Install ChoutesOS", "Pasang ChoutesOS", "安装 ChoutesOS")),
            (f"{root}docs/first-start.html", T("After the installation", "Selepas pemasangan", "安装之后")),
            (f"{root}docs/updates.html", T("Updates", "Kemas kini", "更新")),
            (f"{root}docs/faq.html", T("Questions and answers", "Soalan dan jawapan", "常见问题")),
            (ISSUES, T("Report a problem", "Laporkan masalah")),
        ]),
        col(B("h2", "Community", "Komuniti"), [
            (DISCORD, "Discord"), (YOUTUBE, "YouTube"), (FACEBOOK, "Facebook"), (REDDIT, "Reddit"), (TIKTOK, "TikTok"),
        ]),
        col(B("h2", "Project", "Projek", "项目"), [
            (SITE + "about.html", T("About", "Perihal")),
            (GITHUB, "GitHub"),
            (SITE + "donate.html", T("Donate", "Derma")),
            (SITE + "privacy.html", T("Privacy", "Privasi")),
            (SITE + "terms.html", T("Terms", "Terma")),
        ]),
    ])
    return f"""<footer class="ft">
  <div class="wrap">
    <div class="ft-top">
      <div class="ft-brand">
        <img src="{root}assets/img/choutesos-lockup-dark.svg" width="152" height="40" alt="ChoutesOS" loading="lazy">
        {B("p", "A free, stable Linux system for gaming and everyday computing. Developed in Malaysia.", "Sistem Linux percuma dan stabil untuk permainan dan kegunaan harian. Dibangunkan di Malaysia.")}
      </div>
      <div class="ft-cols">{cols}</div>
    </div>
    <div class="ft-legal">
      {B("p", f'&copy; {YEARS} Choutes Project. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>', f'&copy; {YEARS} Choutes Project. Hubungi: <a href="mailto:{EMAIL}">{EMAIL}</a>', f'&copy; {YEARS} Choutes Project。联系：<a href="mailto:{EMAIL}">{EMAIL}</a>')}
      {B("p", "Linux&reg; is the registered trademark of Linus Torvalds in the U.S. and other countries. Other names and logos belong to their owners.", "Linux&reg; ialah tanda dagangan berdaftar Linus Torvalds di A.S. dan negara lain. Nama dan logo lain adalah milik pemiliknya.")}
    </div>
  </div>
</footer>"""


def page(path, title_en, title_ms, title_zh, desc, body, current, root):
    html = f"""<!doctype html>
<html lang="en" data-title-en="{title_en}" data-title-ms="{title_ms}" data-title-zh="{title_zh}">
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
    cap_html = f'<p class="frame-cap">{cap}</p>' if cap else ""
    return f'<figure class="frame-wrap" style="margin:0"><div class="frame"><img src="assets/img/{name}.webp" width="{w}" height="{h}" alt="{alt}"{lz}{fp}></div>{cap_html}</figure>'


# ---- home page ---------------------------------------------------------------------------------
def part(icon, h_en, h_ms, h_zh, p_en, p_ms, p_zh):
    return f'<div class="part"><div class="part-ico">{ico(icon)}</div>{B("h3", h_en, h_ms, h_zh)}{B("p", p_en, p_ms, p_zh)}</div>'


def panel(title, rows, logo=None):
    """A glass panel that names what a part of the system holds, standing where a picture of it will go."""
    head_ico = f'<img src="assets/img/{logo}" width="28" height="28" alt="">' if logo else ico("window")
    out = []
    for icon, label, cap, chip in rows:
        lead = (f'<span class="pv-ico pv-ico-img"><img src="assets/img/{icon[4:]}" width="36" height="36" alt=""></span>'
                if icon.startswith("img:") else f'<span class="pv-ico">{ico(icon)}</span>')
        chip_html = f'<span class="pv-chip">{T(*chip)}</span>' if chip else ""
        out.append(f'<li>{lead}<span class="pv-txt"><strong>{T(*label)}</strong><span>{T(*cap)}</span></span>{chip_html}</li>')
    return (f'<div class="frame pv" role="img" aria-label="{title[0]}"><div class="pv-head">{head_ico}'
            f'<span>{T(*title)}</span></div><ul class="pv-rows">{"".join(out)}</ul></div>')


def feat(key, alt, h, p, pv, more, flip=False):
    # PICTURE SLOT: pictures/{key}.webp replaces the panel (see PICTURE SLOTS above)
    visual = picture(key, alt) or pv
    return f"""<div class="feat{' flip' if flip else ''}">
      <div>{B("h3", *h)}{B("p", *p)}{more}</div>
      <!-- picture slot: {key} -->{visual}
    </div>"""


def home():
    parts = "".join([
        part("window", "One Settings app", "Satu aplikasi Settings", "一个 Settings 应用",
             "Display, sound, network, accounts, updates, drivers and recovery live in one app, in eleven clear sections.",
             "Paparan, bunyi, rangkaian, akaun, kemas kini, pemacu dan pemulihan ada dalam satu aplikasi, dalam sebelas bahagian yang jelas.",
             "显示、声音、网络、账户、更新、驱动和恢复都在同一个应用里，分为十一个清晰的部分。"),
        part("gamepad", "Made for games", "Dibuat untuk permainan", "为游戏打造",
             "Game Mode, a frame rate overlay and controller settings are in Settings &gt; Gaming. Tritron Launcher runs your Windows games.",
             "Game Mode, paparan kadar bingkai dan tetapan pengawal ada di Settings &gt; Gaming. Tritron Launcher menjalankan permainan Windows anda.",
             "游戏模式、帧率显示和手柄设置都在 Settings &gt; Gaming 中。Tritron Launcher 可以运行你的 Windows 游戏。"),
        part("bag", "Apps in one place", "Aplikasi di satu tempat", "应用集中一处",
             "Software finds apps from Flathub, FlatPark and ChoutesOS, and keeps them up to date.",
             "Software mencari aplikasi daripada Flathub, FlatPark dan ChoutesOS, dan memastikannya sentiasa terkini.",
             "Software 可从 Flathub、FlatPark 和 ChoutesOS 查找应用，并保持它们为最新版本。"),
        part("refresh", "Updates at restart", "Kemas kini semasa mula semula", "重启时更新",
             "System updates download in the background and install when you restart. You choose the Stable or Beta channel.",
             "Kemas kini sistem dimuat turun di latar belakang dan dipasang apabila anda memulakan semula. Anda memilih saluran Stable atau Beta.",
             "系统更新在后台下载，在你重启时安装。你可以选择稳定版或测试版通道。"),
        part("undo", "Recovery built in", "Pemulihan terbina dalam", "内置恢复",
             "Go back to an earlier state, repair ChoutesOS or reset your settings from Settings &gt; System &gt; Recovery.",
             "Kembali ke keadaan terdahulu, baiki ChoutesOS atau set semula tetapan anda dari Settings &gt; System &gt; Recovery.",
             "在 Settings &gt; System &gt; Recovery 中可以回到之前的状态、修复 ChoutesOS 或重置设置。"),
        part("shield", "Safe by default", "Selamat secara lalai", "默认安全",
             "Secure Boot support, disk encryption when you install, and a firewall you manage in Settings.",
             "Sokongan Secure Boot, penyulitan cakera semasa memasang, dan tembok api yang anda urus dalam Settings.",
             "支持安全启动，安装时可加密磁盘，并可在 Settings 中管理防火墙。"),
    ])
    tour = "".join([
        feat("updates", "The Updates page of ChoutesOS Settings",
             ("Updates, when it suits you", "Kemas kini, bila sesuai untuk anda", "在方便时更新"),
             ("Settings checks for system updates in the background and tells you when there is one. It installs at the next restart, with a progress screen, so your work is never interrupted.",
              "Settings menyemak kemas kini sistem di latar belakang dan memberitahu anda apabila ada. Ia dipasang pada permulaan semula seterusnya, dengan skrin kemajuan, jadi kerja anda tidak terganggu.",
              "Settings 会在后台检查系统更新，有更新时会通知你。更新在下次重启时安装，并显示进度画面，不会打断你的工作。"),
             panel(("Settings &gt; Updates", "Settings &gt; Updates", "Settings &gt; Updates"), [
                 ("refresh", ("ChoutesOS updates", "ChoutesOS updates", "ChoutesOS updates"),
                  ("Installed at the next restart", "Dipasang pada permulaan semula seterusnya", "在下次重启时安装"),
                  ("Restart", "Mula semula", "重启")),
                 ("undo", ("Pause updates", "Pause updates", "Pause updates"),
                  ("Nothing is downloaded while paused", "Tiada apa dimuat turun semasa dijeda", "暂停期间不会下载任何内容"), None),
                 ("chip", ("Drivers", "Drivers", "Drivers"),
                  ("Graphics and hardware drivers, NVIDIA too", "Pemacu grafik dan perkakasan, termasuk NVIDIA", "显卡和硬件驱动，包括 NVIDIA"), None),
                 ("notes", ("Update history", "Update history", "Update history"),
                  ("Every change, with its date", "Setiap perubahan, dengan tarikhnya", "每次更改及其日期"), None)]),
             f'<a class="more" href="docs/updates.html">{T("How updates work", "Cara kemas kini berfungsi", "了解更新方式")}</a>'),
        feat("gaming", "The Gaming page of ChoutesOS Settings",
             ("Play your games", "Main permainan anda", "畅玩你的游戏"),
             ("Settings &gt; Gaming holds what your games need: Game Mode, the frame rate overlay, controllers and captures. Tritron Launcher keeps your games in one library and runs games made for Windows.",
              "Settings &gt; Gaming menyimpan apa yang permainan anda perlukan: Game Mode, paparan kadar bingkai, pengawal dan rakaman. Tritron Launcher menyimpan permainan anda dalam satu pustaka dan menjalankan permainan yang dibuat untuk Windows.",
              "Settings &gt; Gaming 包含游戏所需的一切：游戏模式、帧率显示、手柄和截图录像。Tritron Launcher 把你的游戏放在同一个游戏库中，并能运行为 Windows 制作的游戏。"),
             panel(("Settings &gt; Gaming", "Settings &gt; Gaming", "Settings &gt; Gaming"), [
                 ("bolt", ("Game Mode", "Game Mode", "Game Mode"),
                  ("Performance while you play", "Prestasi semasa anda bermain", "游戏时的性能"), ("One switch", "Satu suis", "一键开关")),
                 ("gamepad", ("Controllers", "Controllers", "Controllers"),
                  ("Game controllers connected to this PC", "Pengawal permainan yang disambung ke PC ini", "连接到此电脑的游戏手柄"), None),
                 ("monitor", ("Frame rate overlay", "Frame rate overlay", "Frame rate overlay"),
                  ("Frames per second and temperatures in every game", "Bingkai sesaat dan suhu dalam setiap permainan", "在每个游戏中显示帧率和温度"), None),
                 ("img:tritron.png", ("Tritron Launcher", "Tritron Launcher", "Tritron Launcher"),
                  ("Your games in one library", "Permainan anda dalam satu pustaka", "你的游戏集中在一个游戏库"), None)]),
             f'<a class="more" href="docs/gaming.html">{T("Gaming on ChoutesOS", "Bermain permainan di ChoutesOS", "在 ChoutesOS 上玩游戏")}</a>', flip=True),
        feat("software", "Software, the app store of ChoutesOS",
             ("Find apps in Software", "Cari aplikasi dalam Software", "在 Software 中查找应用"),
             ("Browse, install and update apps without a terminal. Software shows apps from Flathub, FlatPark and the ChoutesOS package server in one place.",
              "Layari, pasang dan kemas kini aplikasi tanpa terminal. Software menunjukkan aplikasi daripada Flathub, FlatPark dan pelayan pakej ChoutesOS di satu tempat.",
              "无需终端即可浏览、安装和更新应用。Software 在同一处显示来自 Flathub、FlatPark 和 ChoutesOS 软件包服务器的应用。"),
             panel(("Software", "Software", "Software"), [
                 ("bag", ("Apps", "Apps", "Apps"),
                  ("Browse by category, or search", "Layari mengikut kategori, atau cari", "按分类浏览或搜索"), ("Install", "Pasang", "安装")),
                 ("gamepad", ("Games", "Games", "Games"),
                  ("Steam and other game apps", "Steam dan aplikasi permainan lain", "Steam 和其他游戏应用"), None),
                 ("refresh", ("App updates", "App updates", "App updates"),
                  ("System updates stay in Settings", "Kemas kini sistem kekal dalam Settings", "系统更新仍在 Settings 中"), None),
                 ("box", ("Library", "Library", "Library"),
                  ("Everything you installed", "Semua yang anda pasang", "你安装的所有应用"), None)]),
             f'<a class="more" href="docs/software.html">{T("Using Software", "Menggunakan Software", "使用 Software")}</a>'),
    ])
    steps = "".join(
        f'<li>{B("h3", *h)}{B("p", *p)}<a href="{href}">{T(*a)}</a></li>' for h, p, href, a in [
            (("Check your PC", "Semak PC anda", "检查你的电脑"),
             ("A 64-bit PC with at least 2 GB of memory and 25 GB of disk space.", "PC 64-bit dengan sekurang-kurangnya 2 GB memori dan 25 GB ruang cakera.", "一台 64 位电脑，至少 2 GB 内存和 25 GB 磁盘空间。"),
             "docs/system-requirements.html", ("What you need", "Apa yang anda perlukan", "所需条件")),
            (("Make a USB drive", "Buat pemacu USB", "制作 U 盘"),
             ("Once the new installation image is out, write it to a USB drive.", "Sebaik imej pemasangan baharu keluar, tulis ke pemacu USB.", "新的安装镜像发布后，将其写入 U 盘。"),
             "docs/usb.html", ("Make the drive", "Buat pemacu", "制作安装盘")),
            (("Install", "Pasang", "安装"),
             ("Install ChoutesOS on its own or next to Windows.", "Pasang ChoutesOS sendirian atau di sebelah Windows.", "单独安装 ChoutesOS，或与 Windows 并存。"),
             "docs/installation.html", ("Installation guide", "Panduan pemasangan", "安装指南")),
            (("First start", "Permulaan pertama", "首次启动"),
             ("Connect to the internet, then open Settings for drivers and updates.", "Sambung ke internet, kemudian buka Settings untuk pemacu dan kemas kini.", "连接网络，然后打开 Settings 安装驱动和更新。"),
             "docs/first-start.html", ("After the installation", "Selepas pemasangan", "安装之后")),
        ])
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
    comm = "".join(
        f'<a href="{href}" target="_blank" rel="noopener">{mark(m)}<span><strong>{name}</strong><br><span>{T(*d)}</span></span></a>'
        for href, m, name, d in [
            (DISCORD, DISCORD_MARK, "Discord", ("Chat, help and news", "Sembang, bantuan dan berita", "聊天、帮助和新闻")),
            (YOUTUBE, YOUTUBE_MARK, "YouTube", ("Videos of ChoutesOS", "Video ChoutesOS", "ChoutesOS 视频")),
            (FACEBOOK, FACEBOOK_MARK, "Facebook", ("Updates and posts", "Kemas kini dan hantaran", "动态和帖子")),
            (REDDIT, REDDIT_MARK, "Reddit", ("Questions and ideas", "Soalan dan idea", "问题和想法")),
            (GITHUB, GITHUB_MARK, "GitHub", ("The source code", "Kod sumber", "源代码")),
        ])
    # PICTURE SLOT: pictures/desktop.webp, under the hero text; until then the hero is text only
    desk = picture("desktop", "The ChoutesOS desktop", eager=True)
    hero_visual = f'<div class="hero-shot">{desk}</div>' if desk else ""
    return f"""<section class="hero">
  <div class="wrap">
    <div class="hero-text">
      <img class="hero-icon" src="assets/img/icon.svg" width="88" height="88" alt="">
      <a class="status" href="{BLOG}">{T(f"Stable channel updated {STABLE_DATE_EN}", f"Saluran Stable dikemas kini {STABLE_DATE_MS}", f"稳定版通道已于 {STABLE_DATE_ZH} 更新")}</a>
      {B("h1", "A free Linux system for gaming and everyday computing.", "Sistem Linux percuma untuk permainan dan kegunaan harian.", "为游戏和日常使用打造的免费 Linux 系统。")}
      {B("p", "ChoutesOS gives you a clean desktop, one Settings app for the whole system, and your games in one place. No terminal needed.", "ChoutesOS memberi anda desktop yang kemas, satu aplikasi Settings untuk seluruh sistem, dan permainan anda di satu tempat. Tidak perlu terminal.", "ChoutesOS 提供整洁的桌面、一个管理整个系统的 Settings 应用，以及集中一处的游戏。无需终端。", 'class="hero-lead"')}
      <div class="hero-acts">
        {DL_OFF}
        <a class="btn btn-line" href="docs/installation.html">{T("Read the installation guide", "Baca panduan pemasangan", "阅读安装指南")}</a>
      </div>
      {B("p", "The 2026.11.28 image has reached the end of its support, so downloads are closed until the new version is out. Installed PCs keep getting updates in Settings.", "Imej 2026.11.28 sudah tamat sokongan, jadi muat turun ditutup sehingga versi baharu keluar. PC yang sudah dipasang terus menerima kemas kini dalam Settings.", "2026.11.28 镜像已结束支持，因此在新版本发布前暂停下载。已安装的电脑会继续在 Settings 中接收更新。", 'class="hero-note"')}
    </div>
    {hero_visual}
  </div>
</section>

<section class="sec" id="what">
  <div class="wrap">
    <div class="sec-head">
      {B("h2", "What is ChoutesOS?", "Apakah ChoutesOS?", "ChoutesOS 是什么？")}
      {B("p", "A Linux system that is ready to use from the first start: drivers for AMD and Intel graphics are there, and Settings installs the NVIDIA driver in one click.", "Sistem Linux yang sedia digunakan dari permulaan pertama: pemacu grafik AMD dan Intel sudah ada, dan Settings memasang pemacu NVIDIA dengan satu klik.", "一个首次启动即可使用的 Linux 系统：已内置 AMD 和 Intel 显卡驱动，Settings 一键即可安装 NVIDIA 驱动。")}
    </div>
    <div class="parts">{parts}</div>
  </div>
</section>

<section class="sec sec-tint" id="tour">
  <div class="wrap">{tour}</div>
</section>

<section class="sec" id="start">
  <div class="wrap">
    <div class="sec-head">
      {B("h2", "Where to start", "Di mana hendak bermula", "从哪里开始")}
      {B("p", "Four steps from your PC today to ChoutesOS. The guides in the docs go through each one.", "Empat langkah daripada PC anda hari ini kepada ChoutesOS. Panduan dalam dokumentasi menerangkan setiap satu.", "从现在的电脑到 ChoutesOS 只需四步。文档中的指南会逐一说明。")}
    </div>
    <ol class="start">{steps}</ol>
  </div>
</section>

<section class="sec sec-tint" id="faq">
  <div class="wrap">
    <div class="sec-head">{B("h2", "Questions people ask", "Soalan yang sering ditanya", "常见问题")}</div>
    <div class="faq">{faq}</div>
    <p class="faq-more"><a class="btn btn-quiet" href="docs/faq.html">{T("More questions and answers", "Lagi soalan dan jawapan", "更多问题与解答")}</a></p>
  </div>
</section>

<section class="sec" id="community">
  <div class="wrap">
    <div class="sec-head">
      {B("h2", "Join the community", "Sertai komuniti", "加入社区")}
      {B("p", "Ask for help, share your setup and hear first when the new version is out.", "Minta bantuan, kongsi susunan anda dan jadi yang pertama tahu apabila versi baharu keluar.", "寻求帮助、分享你的设置，并第一时间获知新版本发布。")}
    </div>
    <div class="comm">{comm}</div>
  </div>
</section>"""


# ---- one inner page: the installation guide of the Help Center ---------------------------------
def inner():
    src = (HERE.parent / "help.choutes.com" / "installation.html").read_text(encoding="utf-8")
    art = re.search(r'<article class="wiki-article">(.*?)</article>', src, re.S).group(1)
    art = re.sub(r'<nav class="wiki-pager".*?</nav>', "", art, flags=re.S)
    # links to other Help Center pages: their real address (this preview has only one of them)
    art = re.sub(r'href="(?!https?:|#|mailto:)([^"]+)"', lambda m: f'href="{HELP}{m.group(1)}"', art)
    toc = "".join(f'<li><a href="#{k}">{T(*v)}</a></li>' for k, v in [
        ("start", ("Start from the USB drive", "Mulakan daripada pemacu USB")),
        ("steps", ("The installer, step by step", "Pemasang, langkah demi langkah")),
        ("windows", ("Next to Windows", "Di sebelah Windows")),
    ])
    return f"""<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">{T("Docs", "Dokumentasi", "文档")}</a><span aria-hidden="true">/</span><a href="{HELP}">{T("Getting started", "Bermula")}</a><span aria-hidden="true">/</span>{T("Install ChoutesOS", "Pasang ChoutesOS")}</nav>
  <div class="doc">
    <div class="doc-main">
      <header class="doc-head">
        {B("p", "Getting started", "Bermula", None, 'class="kicker"')}
        {B("h1", "Install ChoutesOS", "Pasang ChoutesOS")}
        {B("p", "Start the PC from the USB drive and follow the installer, alone or next to Windows.", "Mulakan PC daripada pemacu USB dan ikut pemasang, bersendirian atau di sebelah Windows.", None, 'class="lead"')}
      </header>
      <article class="doc-body">{art}</article>
      <nav class="pager" aria-label="Pages">
        <a class="prev" href="{HELP}usb.html"><small>{T("Previous", "Sebelum")}</small>{T("Make a USB installation drive", "Buat pemacu USB pemasangan")}</a>
        <a class="next" href="{HELP}first-start.html"><small>{T("Next", "Seterusnya")}</small>{T("After the installation", "Selepas pemasangan")}</a>
      </nav>
    </div>
    <aside class="toc" aria-label="{'On this page'}">{B("p", "On this page", "Dalam halaman ini", "本页内容")}<ol>{toc}</ol></aside>
  </div>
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
