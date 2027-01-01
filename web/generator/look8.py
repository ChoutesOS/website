"""Builds a preview of the 2027 look of the ChoutesOS websites: look8.py [OUT].

OUT gets index.html (the home page of choutes.com) and help/installation.html (one page of the Help
Center), with their own assets. The text comes from the corrected content of 1 January 2027."""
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
STABLE_DATE_ZH = "2026 年 12 月 27 日"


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
        nav(f"{root}index.html#tour", "Screenshots", "Tangkapan skrin", None, "shots"),
        nav(f"{root}index.html#start", "Download", "Muat turun", None, "download"),
        nav(BLOG, "News", "Berita", None, "news"),
        nav(f"{root}help/installation.html", "Help", "Bantuan", "帮助", "help"),
        nav(f"{root}index.html#community", "Community", "Komuniti", None, "community"),
    ])
    return f"""<a class="skip" href="#main">{T("Skip to content", "Langkau ke kandungan")}</a>
<header class="hd">
  <div class="wrap hd-in">
    <a class="hd-logo" href="{root}index.html"><img src="{root}assets/img/choutesos-lockup-white.svg" width="152" height="40" alt="ChoutesOS"></a>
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
            (f"{root}index.html#tour", T("Screenshots", "Tangkapan skrin")),
            (f"{root}index.html#start", T("Download", "Muat turun")),
            (BLOG, T("News", "Berita")),
            (PKGS, T("Package server", "Pelayan pakej", "软件包服务器")),
        ]),
        col(B("h2", "Help", "Bantuan", "帮助"), [
            (f"{root}help/installation.html", T("Install ChoutesOS", "Pasang ChoutesOS")),
            (HELP + "first-start.html", T("After the installation", "Selepas pemasangan")),
            (HELP + "updates.html", T("Updates", "Kemas kini")),
            (HELP + "faq.html", T("Questions and answers", "Soalan dan jawapan", "常见问题")),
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
        <img src="{root}assets/img/choutesos-lockup-white.svg" width="152" height="40" alt="ChoutesOS" loading="lazy">
        {B("p", "A free, stable Linux system for gaming and everyday computing. Developed in Malaysia.", "Sistem Linux percuma dan stabil untuk permainan dan kegunaan harian. Dibangunkan di Malaysia.")}
      </div>
      <div class="ft-cols">{cols}</div>
    </div>
    <div class="ft-legal">
      {B("p", f'&copy; 2027 Choutes Project. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>', f'&copy; 2027 Choutes Project. Hubungi: <a href="mailto:{EMAIL}">{EMAIL}</a>', f'&copy; 2027 Choutes Project。联系：<a href="mailto:{EMAIL}">{EMAIL}</a>')}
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


def feat(img, size, alt, h, p, items, more, flip=False):
    lis = "".join(f"<li>{T(*x)}</li>" for x in items)
    return f"""<div class="feat{' flip' if flip else ''}">
      <div>{B("h3", *h)}{B("p", *p)}<ul>{lis}</ul>{more}</div>
      {shot(img, alt, *size)}
    </div>"""


def home():
    parts = "".join([
        part("window", "One Settings app", "Satu aplikasi Settings", "一个设置应用",
             "Display, sound, network, accounts, updates, drivers and recovery live in one app, in eleven clear sections.",
             "Paparan, bunyi, rangkaian, akaun, kemas kini, pemacu dan pemulihan ada dalam satu aplikasi, dalam sebelas bahagian yang jelas.",
             "显示、声音、网络、账户、更新、驱动和恢复都在同一个应用里，分为十一个清晰的部分。"),
        part("gamepad", "Made for games", "Dibuat untuk permainan", "为游戏打造",
             "Game Mode, a frame rate overlay and controller settings are in Settings, Gaming. Choutes Play runs your Windows games.",
             "Game Mode, paparan kadar bingkai dan tetapan pengawal ada di Settings, Gaming. Choutes Play menjalankan permainan Windows anda.",
             "游戏模式、帧率显示和手柄设置都在“设置 &gt; 游戏”中。Choutes Play 可以运行你的 Windows 游戏。"),
        part("bag", "Apps in one place", "Aplikasi di satu tempat", "应用集中一处",
             "Software finds apps from Flathub, FlatPark and ChoutesOS, and keeps them up to date.",
             "Software mencari aplikasi daripada Flathub, FlatPark dan ChoutesOS, dan memastikannya sentiasa terkini.",
             "“软件”可从 Flathub、FlatPark 和 ChoutesOS 查找应用，并保持它们为最新版本。"),
        part("refresh", "Updates at restart", "Kemas kini semasa mula semula", "重启时更新",
             "System updates download in the background and install when you restart. You choose the Stable or Beta channel.",
             "Kemas kini sistem dimuat turun di latar belakang dan dipasang apabila anda memulakan semula. Anda memilih saluran Stable atau Beta.",
             "系统更新在后台下载，在你重启时安装。你可以选择稳定版或测试版通道。"),
        part("undo", "Recovery built in", "Pemulihan terbina dalam", "内置恢复",
             "Go back to an earlier state, repair ChoutesOS or reset your settings from Settings, System, Recovery.",
             "Kembali ke keadaan terdahulu, baiki ChoutesOS atau set semula tetapan anda dari Settings, System, Recovery.",
             "在“设置 &gt; 系统 &gt; 恢复”中可以回到之前的状态、修复 ChoutesOS 或重置设置。"),
        part("shield", "Safe by default", "Selamat secara lalai", "默认安全",
             "Secure Boot support, disk encryption when you install, and a firewall you manage in Settings.",
             "Sokongan Secure Boot, penyulitan cakera semasa memasang, dan tembok api yang anda urus dalam Settings.",
             "支持安全启动，安装时可加密磁盘，并可在“设置”中管理防火墙。"),
    ])
    tour = "".join([
        feat("updates", (818, 640), "The Updates page of ChoutesOS Settings",
             ("Updates, when it suits you", "Kemas kini, bila sesuai untuk anda", "在方便时更新"),
             ("Settings checks for system updates in the background and tells you when there is one. It installs at the next restart, with a progress screen, so your work is never interrupted.",
              "Settings menyemak kemas kini sistem di latar belakang dan memberitahu anda apabila ada. Ia dipasang pada permulaan semula seterusnya, dengan skrin kemajuan, jadi kerja anda tidak terganggu.",
              "“设置”会在后台检查系统更新，有更新时会通知你。更新在下次重启时安装，并显示进度画面，不会打断你的工作。"),
             [("Pause updates when you need to", "Jeda kemas kini bila perlu", "需要时可暂停更新"),
              ("Drivers, including NVIDIA, in one place", "Pemacu, termasuk NVIDIA, di satu tempat", "驱动（包括 NVIDIA）集中一处"),
              ("Update history for every change", "Sejarah kemas kini untuk setiap perubahan", "每次更改都有更新记录")],
             f'<a class="more" href="{HELP}updates.html">{T("How updates work", "Cara kemas kini berfungsi", "了解更新方式")}</a>'),
        feat("play", (1364, 767), "Choutes Play with a game library",
             ("Play your games", "Main permainan anda", "畅玩你的游戏"),
             ("Choutes Play keeps your games in one library and runs games made for Windows. Settings, Gaming holds the rest: Game Mode, the frame rate overlay, controllers and captures.",
              "Choutes Play menyimpan permainan anda dalam satu pustaka dan menjalankan permainan yang dibuat untuk Windows. Settings, Gaming menyimpan yang lain: Game Mode, paparan kadar bingkai, pengawal dan rakaman.",
              "Choutes Play 把你的游戏放在同一个游戏库中，并能运行为 Windows 制作的游戏。其余功能都在“设置 &gt; 游戏”中：游戏模式、帧率显示、手柄和截图录像。"),
             [("Game Mode with one switch", "Game Mode dengan satu suis", "一键开启游戏模式"),
              ("Frame rate overlay while you play", "Paparan kadar bingkai semasa bermain", "游戏时显示帧率"),
              ("Controllers set up in Settings", "Pengawal ditetapkan dalam Settings", "在“设置”中配置手柄")],
             f'<a class="more" href="{HELP}gaming.html">{T("Gaming on ChoutesOS", "Bermain permainan di ChoutesOS", "在 ChoutesOS 上玩游戏")}</a>', flip=True),
        feat("software", (1451, 818), "Software, the app store of ChoutesOS",
             ("Find apps in Software", "Cari aplikasi dalam Software", "在“软件”中查找应用"),
             ("Browse, install and update apps without a terminal. Software shows apps from Flathub, FlatPark and the ChoutesOS package server in one place.",
              "Layari, pasang dan kemas kini aplikasi tanpa terminal. Software menunjukkan aplikasi daripada Flathub, FlatPark dan pelayan pakej ChoutesOS di satu tempat.",
              "无需终端即可浏览、安装和更新应用。“软件”在同一处显示来自 Flathub、FlatPark 和 ChoutesOS 软件包服务器的应用。"),
             [("App updates in Software, system updates in Settings", "Kemas kini aplikasi dalam Software, kemas kini sistem dalam Settings", "应用更新在“软件”，系统更新在“设置”"),
              ("Categories and search", "Kategori dan carian", "分类和搜索")],
             f'<a class="more" href="{HELP}software.html">{T("Using Software", "Menggunakan Software", "使用“软件”")}</a>'),
    ])
    steps = "".join(
        f'<li>{B("h3", *h)}{B("p", *p)}<a href="{href}">{T(*a)}</a></li>' for h, p, href, a in [
            (("Check your PC", "Semak PC anda", "检查你的电脑"),
             ("A 64-bit PC with at least 2 GB of memory and 25 GB of disk space.", "PC 64-bit dengan sekurang-kurangnya 2 GB memori dan 25 GB ruang cakera.", "一台 64 位电脑，至少 2 GB 内存和 25 GB 磁盘空间。"),
             HELP + "system-requirements.html", ("What you need", "Apa yang anda perlukan", "所需条件")),
            (("Make a USB drive", "Buat pemacu USB", "制作 U 盘"),
             ("Once the new installation image is out, write it to a USB drive.", "Sebaik imej pemasangan baharu keluar, tulis ke pemacu USB.", "新的安装镜像发布后，将其写入 U 盘。"),
             HELP + "usb.html", ("Make the drive", "Buat pemacu", "制作安装盘")),
            (("Install", "Pasang", "安装"),
             ("Install ChoutesOS on its own or next to Windows.", "Pasang ChoutesOS sendirian atau di sebelah Windows.", "单独安装 ChoutesOS，或与 Windows 并存。"),
             "help/installation.html", ("Installation guide", "Panduan pemasangan", "安装指南")),
            (("First start", "Permulaan pertama", "首次启动"),
             ("Welcome helps you set up your PC the first time it starts.", "Welcome membantu anda menyediakan PC kali pertama ia bermula.", "首次启动时，“欢迎”会帮你设置电脑。"),
             HELP + "first-start.html", ("After the installation", "Selepas pemasangan", "安装之后")),
        ])
    faq = "".join(f'<div>{B("h3", *q)}{B("p", *a)}</div>' for q, a in [
        (("Is ChoutesOS free?", "Adakah ChoutesOS percuma?", "ChoutesOS 免费吗？"),
         ("Yes. It is free to download and to use, with no advertising and no telemetry.", "Ya. Ia percuma untuk dimuat turun dan digunakan, tanpa iklan dan tanpa telemetri.", "是的。它可以免费下载和使用，没有广告，也不收集遥测数据。")),
        (("Can I keep Windows?", "Bolehkah saya kekalkan Windows?", "我可以保留 Windows 吗？"),
         ("Yes. Install ChoutesOS next to Windows and choose one of them each time the PC starts.", "Ya. Pasang ChoutesOS di sebelah Windows dan pilih salah satu setiap kali PC bermula.", "可以。把 ChoutesOS 安装在 Windows 旁边，每次开机时选择其中一个。")),
        (("Do I need to use a terminal?", "Perlukah saya menggunakan terminal?", "我需要使用终端吗？"),
         ("No. Settings looks after the system and its updates, and Software installs your apps.", "Tidak. Settings menjaga sistem dan kemas kininya, dan Software memasang aplikasi anda.", "不需要。“设置”负责系统及其更新，“软件”负责安装应用。")),
        (("When can I download it?", "Bila boleh saya memuat turunnya?", "什么时候可以下载？"),
         ("The new installation image is not out yet. Join the Discord to hear when it is. If ChoutesOS is already on your PC, it keeps getting updates in Settings.",
          "Imej pemasangan baharu belum keluar. Sertai Discord untuk tahu bila ia keluar. Jika ChoutesOS sudah ada pada PC anda, ia terus menerima kemas kini dalam Settings.",
          "新的安装镜像尚未发布。加入 Discord 即可在发布时获知。如果你的电脑已经装有 ChoutesOS，它会继续在“设置”中接收更新。")),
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
    return f"""<section class="hero">
  <div class="wrap">
    <div class="hero-text">
      <a class="status" href="{BLOG}">{T(f"Stable channel updated {STABLE_DATE_EN}", f"Saluran Stable dikemas kini {STABLE_DATE_MS}", f"稳定版通道已于 {STABLE_DATE_ZH} 更新")}</a>
      {B("h1", "A free Linux system for gaming and everyday computing.", "Sistem Linux percuma untuk permainan dan kegunaan harian.", "为游戏和日常使用打造的免费 Linux 系统。")}
      {B("p", "ChoutesOS gives you a clean desktop, one Settings app for the whole system, and your games in one place. No terminal needed.", "ChoutesOS memberi anda desktop yang kemas, satu aplikasi Settings untuk seluruh sistem, dan permainan anda di satu tempat. Tidak perlu terminal.", "ChoutesOS 提供整洁的桌面、一个管理整个系统的“设置”应用，以及集中一处的游戏。无需终端。", 'class="hero-lead"')}
      <div class="hero-acts">
        {DL_OFF}
        <a class="btn btn-quiet" href="help/installation.html">{T("Read the installation guide", "Baca panduan pemasangan", "阅读安装指南")}</a>
      </div>
      {B("p", "The 2026.11.28 image has reached the end of its support, so downloads are closed until the new version is out. Installed PCs keep getting updates in Settings.", "Imej 2026.11.28 sudah tamat sokongan, jadi muat turun ditutup sehingga versi baharu keluar. PC yang sudah dipasang terus menerima kemas kini dalam Settings.", "2026.11.28 镜像已结束支持，因此在新版本发布前暂停下载。已安装的电脑会继续在“设置”中接收更新。", 'class="hero-note"')}
    </div>
    <div class="hero-shot">{shot("desktop", "The ChoutesOS desktop", 1454, 813, eager=True)}</div>
  </div>
</section>

<section class="sec" id="what">
  <div class="wrap">
    <div class="sec-head">
      {B("h2", "What is ChoutesOS?", "Apakah ChoutesOS?", "ChoutesOS 是什么？")}
      {B("p", "A Linux system that is ready to use from the first start: drivers for AMD and Intel graphics are there, and Settings installs the NVIDIA driver in one click.", "Sistem Linux yang sedia digunakan dari permulaan pertama: pemacu grafik AMD dan Intel sudah ada, dan Settings memasang pemacu NVIDIA dengan satu klik.", "一个首次启动即可使用的 Linux 系统：已内置 AMD 和 Intel 显卡驱动，“设置”一键即可安装 NVIDIA 驱动。")}
    </div>
    <div class="parts">{parts}</div>
  </div>
</section>

<section class="sec" id="tour">
  <div class="wrap">{tour}</div>
</section>

<section class="sec" id="start">
  <div class="wrap">
    <div class="sec-head">
      {B("h2", "Where to start", "Di mana hendak bermula", "从哪里开始")}
      {B("p", "Four steps from your PC today to ChoutesOS. The guides in the Help Center go through each one.", "Empat langkah daripada PC anda hari ini kepada ChoutesOS. Panduan dalam Pusat Bantuan menerangkan setiap satu.", "从现在的电脑到 ChoutesOS 只需四步。帮助中心的指南会逐一说明。")}
    </div>
    <ol class="start">{steps}</ol>
  </div>
</section>

<section class="sec" id="faq">
  <div class="wrap">
    <div class="sec-head">{B("h2", "Questions people ask", "Soalan yang sering ditanya", "常见问题")}</div>
    <div class="faq">{faq}</div>
    <p class="faq-more"><a class="btn btn-quiet" href="{HELP}faq.html">{T("More questions and answers", "Lagi soalan dan jawapan", "更多问题与解答")}</a></p>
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
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{HELP}">{T("Help Center", "Pusat Bantuan")}</a><span aria-hidden="true">/</span><a href="{HELP}">{T("Getting started", "Bermula")}</a><span aria-hidden="true">/</span>{T("Install ChoutesOS", "Pasang ChoutesOS")}</nav>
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
    for n in ("choutesos-lockup-white.svg", "icon.svg"):
        shutil.copy(src / "img" / n, dst / "img" / n)
    # the screenshots without the black bands around them
    for n, box in {"desktop": (73, 0, 1527, 813), "updates": (391, 0, 1209, 640), "play": (72, 0, 1436, 767),
                   "software": (76, 0, 1527, 818)}.items():
        Image.open(src / "img" / f"{n}.webp").crop(box).save(dst / "img" / f"{n}.webp", "WEBP", quality=88, method=6)


if __name__ == "__main__":
    assets()
    page("index.html", "ChoutesOS: Linux for gaming and everyday computing", "ChoutesOS: Linux untuk permainan dan kegunaan harian",
         "ChoutesOS：为游戏和日常使用打造的 Linux", "ChoutesOS is a free Linux system for gaming and everyday computing.",
         home(), "home", "")
    # the inner page sits in help/, one level down
    body = inner()
    page("help/installation.html", "Install ChoutesOS: Help Center", "Pasang ChoutesOS: Pusat Bantuan", "安装 ChoutesOS：帮助中心",
         "How to install ChoutesOS from a USB drive, alone or next to Windows.", body, "help", "../")
    print("built", OUT)
