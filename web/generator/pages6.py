#!/usr/bin/env python3
"""Builds choutes.com (design of 2026.11.14, second edition; content of 2026.11.28): pages6.py [OUT].
The assets (CSS, JavaScript, fonts, pictures) are kept in OUT/assets; this writes the pages."""
import re
import json
import shutil as _sh0
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
exec(compile((HERE / "common6.py").read_text(encoding="utf-8"), str(HERE / "common6.py"), "exec"))
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "site6"
ASSETS_IMG = pathlib.Path(OUT) / "assets" / "img"   # pack 302: the screenshots that exist
set_site("main")

SHA = REL["sha256"]
SIZE = REL["size"]


def mesh():
    return '<div class="mesh" aria-hidden="true"><i></i><i></i><i></i><i></i></div>'


def tick_list(items):
    return '<ul class="ticks">' + "".join(f'<li>{svg(I["check"])}<span>{t(en, ms)}</span></li>' for en, ms in items) + "</ul>"


def card(icon, en_h, ms_h, en_p, ms_p, href=None, more=None):
    inner = (f'<div class="tile">{icon if icon.startswith("<svg") else svg(I[icon])}</div>{b("h3", en_h, ms_h)}{b("p", en_p, ms_p)}'
             + (f'<span class="more">{t(*more)}{svg(I["arrow"])}</span>' if more else ""))
    if href:
        return f'<a class="card reveal" href="{href}">{inner}</a>'
    return f'<div class="card reveal">{inner}</div>'


def shot(name, alt_en, extra=""):
    return (f'<figure class="shot {extra}"><img src="assets/img/{name}.webp" srcset="assets/img/{name}-800.webp 800w, assets/img/{name}.webp 1600w" '
            f'sizes="(max-width: 880px) 100vw, 640px" width="1600" height="818" alt="{alt_en}" loading="lazy"></figure>')


def page_head(eyebrow, h1, lead, extra="", center=False):
    c = " center" if center else ""
    return f"""<section class="page-head{c}">
  {mesh()}<div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    {b("span", eyebrow[0], eyebrow[1], 'class="eyebrow"') if eyebrow else ""}
    {b("h1", h1[0], h1[1])}
    {b("p", lead[0], lead[1], 'class="lead"')}
    {extra}
  </div>
</section>"""


DL_BTN = f'<a class="btn btn-light btn-big" href="download.html">{svg(I["download"])}{t("Download ChoutesOS", "Muat turun ChoutesOS")}</a>'

# ================================================================================================
# Home
# ================================================================================================
home = f"""<section class="hero">
  {mesh()}<div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    <a class="pill" href="{LATEST_POST}">{t(f"New: ChoutesOS {LATEST}", f"Baharu: ChoutesOS {LATEST}")}<b>{t("News", "Berita")}{svg(I["chev"])}</b></a>
    <div class="logo3d" aria-hidden="true">
      <div class="glow"></div>
      <div class="l3">
        <img class="depth" src="assets/img/logo-depth.webp" alt="" style="transform: translateZ(-12px)">
        <img class="depth" src="assets/img/logo-depth.webp" alt="" style="transform: translateZ(-8px)">
        <img class="depth" src="assets/img/logo-depth.webp" alt="" style="transform: translateZ(-4px)">
        <img class="face" src="assets/img/logo-icon.webp" alt="">
        <div class="shine"></div>
      </div>
    </div>
    {b("h1", 'Built for play. <span class="grad">Ready for everything else.</span>', 'Dibina untuk bermain. <span class="grad">Sedia untuk segalanya.</span>')}
    {b("p", "ChoutesOS is a free, stable Linux system for your PC: the KDE Plasma desktop set up and themed for you, Steam ready to go, its own kernel, and the right drivers found for you.",
           "ChoutesOS ialah sistem Linux percuma dan stabil untuk PC anda: desktop KDE Plasma yang sudah disediakan dan ditema untuk anda, Steam sedia digunakan, kernel sendiri, dan pemacu yang betul dicarikan untuk anda.", 'class="lead"')}
    <div class="btn-row">
      {DL_BTN}
      <a class="btn btn-glass btn-big" href="features.html">{t("Explore the features", "Terokai ciri-cirinya")}{svg(I["arrow"])}</a>
    </div>
    {b("p", f"Version {LATEST} (installation image {VERSION}) &middot; {SIZE} &middot; 64-bit PCs with AMD or Intel graphics, NVIDIA with the Choutes Kernel", f"Versi {LATEST} (imej pemasangan {VERSION}) &middot; {SIZE} &middot; PC 64-bit dengan grafik AMD atau Intel, NVIDIA dengan Choutes Kernel", 'class="hero-note"')}
    
    <div class="hero-shot">
      <div class="window">
        <img src="assets/img/desktop.webp" srcset="assets/img/desktop-800.webp 800w, assets/img/desktop.webp 1600w" sizes="(max-width: 1140px) 100vw, 1100px" width="1600" height="818" alt="The ChoutesOS desktop">
      </div>
    </div>
  </div>
</section>
<div class="trust"><div class="wrap trust-row">
  <span>{svg(I["box"])}{t("Built on Arch Linux", "Dibina di atas Arch Linux")}</span>
  <span>{svg(I["chip"])}{t("Choutes Kernel", "Choutes Kernel")}</span>
  <span>{svg(I["window"])}KDE Plasma</span>
  <span>{svg(I["lock"])}{t("Signed packages", "Pakej bertandatangan")}</span>
  <span>{svg(I["heart"])}{t("No ads, no tracking", "Tiada iklan, tiada penjejakan")}</span>
</div></div>

<section class="section duo-section" id="choutesos">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "ChoutesOS and its developer", "ChoutesOS dan pembangunnya", 'class="eyebrow"')}
      {b("h2", "One system, made by one developer", "Satu sistem, dibuat oleh satu pembangun")}
    </div>
    <div class="duo">
      <div class="card duo-card reveal"><img src="assets/img/choutesos-icon.svg" width="56" height="56" alt="" loading="lazy">
        {b("h3", "ChoutesOS is the system", "ChoutesOS ialah sistemnya")}{b("p", "What you download, install, and use every day: the desktop, the applications, the kernel, and the updates in Software.", "Apa yang anda muat turun, pasang dan gunakan setiap hari: desktop, aplikasi, kernel dan kemas kini dalam Software.")}</div>
      <div class="card duo-card reveal"><div class="tile">{svg(I["users"])}</div>
        {b("h3", "One developer in Malaysia", "Seorang pembangun di Malaysia")}{b("p", "Wafiq makes, maintains, and supports ChoutesOS: the system, the websites, the package mirror, GitHub, and the community on Discord and Reddit.", "Wafiq membuat, menyelenggara dan menyokong ChoutesOS: sistemnya, laman web, cermin pakej, GitHub dan komuniti di Discord dan Reddit.")}</div>
    </div>
    <div class="btn-row" style="justify-content:center;margin-top:28px"><a class="btn btn-outline" href="about.html">{t("About ChoutesOS", "Perihal ChoutesOS")}{svg(I["arrow"])}</a></div>
  </div>
</section>

<section class="section home-news-section" id="news">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "News &amp; Updates", "Berita &amp; Kemas Kini", 'class="eyebrow"')}
      {b("h2", "What is new", "Apa yang baharu")}
      {b("p", "The latest posts. Read them in full, comment, and like or dislike them on blog.choutes.com.", "Hantaran terbaharu. Baca sepenuhnya, ulas, dan suka atau tidak suka di blog.choutes.com.")}
    </div>
    <div class="home-news"><!--HOME-NEWS-->{b("p", f'The news is on <a href="{BLOG}">blog.choutes.com</a>.', f'Berita ada di <a href="{BLOG}">blog.choutes.com</a>.', 'class="muted home-news-empty"')}<!--/HOME-NEWS--></div>
    <div class="btn-row" style="justify-content:center;margin-top:24px"><a class="btn btn-outline" href="{BLOG}">{t("All news", "Semua berita")}{svg(I["arrow"])}</a></div>
  </div>
</section>

<section class="section home-review-section" id="review">
  <div class="wrap">
    <div class="home-review reveal">
      <div class="hr-text">
        <div class="hr-stars" aria-hidden="true"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.3l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9z"/></svg><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.3l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9z"/></svg><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.3l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9z"/></svg><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.3l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9z"/></svg><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.3l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9z"/></svg></div>
        {b("h2", "Tried ChoutesOS? Rate it", "Sudah mencuba ChoutesOS? Beri penilaian")}
        {b("p", "A review on DistroScope or SourceForge takes a minute and helps other people find ChoutesOS. Good or bad, every honest review helps me make it better.", "Ulasan di DistroScope atau SourceForge hanya mengambil seminit dan membantu orang lain menemui ChoutesOS. Baik atau buruk, setiap ulasan jujur membantu saya memperbaikinya.")}
      </div>
      <div class="hr-actions">
        <a class="btn btn-light btn-big" href="{DISTROSCOPE}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true" class="hr-btn-star"><path d="M12 2.8l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.3l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9z"/></svg>{t("Review on DistroScope", "Ulas di DistroScope")}{svg(I["external"])}</a>
        <a class="btn btn-light btn-big" href="{SF_REVIEWS}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true" class="hr-btn-star"><path d="M12 2.8l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.3l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9z"/></svg>{t("Review on SourceForge", "Ulas di SourceForge")}{svg(I["external"])}</a>
        <a class="btn btn-glass btn-big" href="{DISCORD}" target="_blank" rel="noopener">{svg(I["bug"])}{t("Report a problem", "Laporkan masalah")}</a>
        {b("p", "Something not working? Tell me on Discord first, so I can fix it.", "Ada yang tidak berfungsi? Beritahu saya di Discord dahulu, supaya saya boleh membaikinya.", 'class="hr-note"')}
      </div>
    </div>
  </div>
</section>

<section class="section white" id="start">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "Day one", "Hari pertama", 'class="eyebrow"')}
      {b("h2", "Switch it on and get going", "Hidupkan dan terus guna")}
      {b("p", "The main applications come with the installation image, and the installer brings the newest updates from the internet, so the computer is up to date on its first start. Then Welcome points you to drivers, updates, and apps in a few clicks.",
             "Aplikasi utama disertakan dalam imej pemasangan, dan pemasang membawa kemas kini terbaharu dari internet, jadi komputer sudah terkini pada permulaan pertama. Kemudian Welcome membawa anda kepada pemacu, kemas kini dan aplikasi dalam beberapa klik.")}
    </div>
    <div class="bento">
      <a class="bento-tile b-big reveal" href="features.html#drivers">
        <div class="bt-text">{svg(I["chip"], cls="bt-icon")}{b("h3", "Drivers, found for you", "Pemacu, dicarikan untuk anda")}
          {b("p", "Drivers looks at your graphics, Wi-Fi, printers, and game controllers, and installs what is missing, also the NVIDIA driver for the Choutes Kernel.",
                 "Drivers memeriksa grafik, Wi-Fi, pencetak dan pengawal permainan anda, lalu memasang apa yang tiada, termasuk pemacu NVIDIA untuk Choutes Kernel.")}</div>
        <div class="bt-shot"><img src="assets/img/drivers-800.webp" width="800" height="409" alt="Drivers" loading="lazy"></div>
      </a>
      <a class="bento-tile b-wide reveal" href="features.html#software">
        <div class="bt-text">{svg(I["bag"], cls="bt-icon")}{b("h3", "Every app in one place", "Semua aplikasi di satu tempat")}
          {b("p", "Software brings apps and games from Flathub and the AUR, and the updates of the whole system, into one window.",
                 "Software menghimpunkan aplikasi dan permainan dari Flathub dan AUR, serta kemas kini seluruh sistem, dalam satu tetingkap.")}</div>
        <div class="bt-shot side"><img src="assets/img/software-800.webp" width="800" height="409" alt="Software" loading="lazy"></div>
      </a>
      <div class="bento-tile reveal">
        {svg(I["undo"], cls="bt-icon")}{b("h3", "Updates you can take back", "Kemas kini yang boleh dibatalkan")}
        {b("p", "A restore point is saved before every system update. Restore Points takes the system back in a few clicks.", "Titik pemulihan disimpan sebelum setiap kemas kini sistem. Restore Points mengembalikan sistem dalam beberapa klik.")}
        <div class="snap" aria-hidden="true"><span class="dot"></span><i></i><span class="dot up"></span><i></i><span class="dot"></span>
          <small>{t("Before", "Sebelum")}</small><small>{t("Update", "Kemas kini")}</small><small>{t("After", "Selepas")}</small></div>
      </div>
      <div class="bento-tile stat reveal">
        <strong>Own</strong>
        {b("p", "Its own kernel, the Choutes Kernel, tuned for desktops and games, on every 64-bit processor.", "Kernelnya sendiri, Choutes Kernel, ditala untuk desktop dan permainan, pada setiap pemproses 64-bit.")}
      </div>
    </div>
  </div>
</section>

<section class="night section">
  {mesh()}
  <div class="wrap">
    <div class="split">
      <div class="split-text reveal">
        {b("span", "Gaming", "Permainan", 'class="eyebrow"')}
        {b("h2", "Your library, ready to launch", "Koleksi anda, sedia dimainkan")}
        {b("p", "Steam and Proton run thousands of Windows games out of the box. When a game starts, GameMode gives it the speed of the whole computer, and the Choutes Kernel keeps the system quick to respond.",
               "Steam dan Proton menjalankan ribuan permainan Windows terus. Apabila permainan bermula, GameMode memberikan kelajuan penuh komputer kepadanya, dan Choutes Kernel memastikan sistem cepat bertindak balas.")}
        {tick_list([
            ("Steam, Proton, and Wine, with ProtonPlus for newer Proton versions", "Steam, Proton dan Wine, dengan ProtonPlus untuk versi Proton yang lebih baharu"),
            ("The NVIDIA driver for the Choutes Kernel, ready in Drivers", "Pemacu NVIDIA untuk Choutes Kernel, sedia dalam Drivers"),
            ("GameMode, MangoHud, and Gamescope", "GameMode, MangoHud dan Gamescope"),
            ("Choutes Play for Windows and Linux games, with Choutes Proton", "Choutes Play untuk permainan Windows dan Linux, dengan Choutes Proton"),
            ("Prism Launcher for Minecraft, and Sober for Roblox", "Prism Launcher untuk Minecraft dan Sober untuk Roblox"),
            ("Windows programs open with a double-click", "Program Windows dibuka dengan dua klik"),
        ])}
      </div>
      <div class="frame reveal">
        {shot("game-1", "Zenless Zone Zero running on ChoutesOS")}
        {shot("game-roblox", "Roblox in Sober on ChoutesOS")}
      </div>
      {b("p", "Screenshots: Zenless Zone Zero &copy; COGNOSPHERE (HoYoverse); Roblox &copy; Roblox Corporation. ChoutesOS is not affiliated with, endorsed by, or sponsored by the owners of these games.",
             "Tangkapan skrin: Zenless Zone Zero &copy; COGNOSPHERE (HoYoverse); Roblox &copy; Roblox Corporation. ChoutesOS tidak bergabung dengan, disokong oleh atau ditaja oleh pemilik permainan ini.", 'class="shot-credit"')}
    </div>
    <div class="facts reveal">
      <div class="fact"><strong>Own</strong>{t("kernel, built for it", "kernel, dibina khas")}</div>
      <div class="fact"><strong>NVIDIA</strong>{t("driver for its kernel", "pemacu untuk kernelnya")}</div>
      <div class="fact"><strong>Btrfs</strong>{t("with snapshots", "dengan snapshot")}</div>
      <div class="fact"><strong>{t("Free", "Percuma")}</strong>{t("to download and use", "untuk dimuat turun dan digunakan")}</div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split reverse">
      <div class="split-text reveal">
        {b("span", "Make it yours", "Jadikan milik anda", 'class="eyebrow"')}
        {b("h2", "Light or dark, in your colour", "Cerah atau gelap, dalam warna anda")}
        {b("p", "Pick light or dark, an accent colour, your picture, and the clock at the first start. The panel, the folders, the cursor, the login screen, the boot screen, and the ChoutesOS apps all follow, and you can change your mind any time in System Settings.",
               "Pilih cerah atau gelap, warna aksen, gambar anda dan jam semasa permulaan pertama. Panel, folder, kursor, skrin log masuk, skrin but dan aplikasi ChoutesOS semuanya mengikut, dan anda boleh menukarnya bila-bila masa dalam System Settings.")}
        <div class="look-switch" role="group" aria-label="Look">
          <button type="button" data-look="dark" aria-pressed="true">{svg(I["moon"])}Choutes Dark</button>
          <button type="button" data-look="light" aria-pressed="false">{svg(I["sun"])}Choutes Light</button>
        </div>
        <ul class="chips">
          <li>{t("8 accent colours", "8 warna aksen")}</li><li>Wayland</li><li>KDE Plasma</li>
        </ul>
      </div>
      <div class="reveal look-shots" data-look-shots>
        <figure class="shot"><img class="look-dark" src="assets/img/desktop.webp" srcset="assets/img/desktop-800.webp 800w, assets/img/desktop.webp 1600w" sizes="(max-width: 880px) 100vw, 640px" width="1600" height="818" alt="The ChoutesOS desktop in dark mode" loading="lazy"><img class="look-light" src="assets/img/desktop-light.webp" srcset="assets/img/desktop-light-800.webp 800w, assets/img/desktop-light.webp 1600w" sizes="(max-width: 880px) 100vw, 640px" width="1600" height="818" alt="The ChoutesOS desktop in light mode" loading="lazy"></figure>
      </div>
    </div>
  </div>
</section>

<section class="section white">
  <div class="wrap">
    <div class="split">
      <div class="split-text reveal">
        {b("span", "Software", "Software", 'class="eyebrow"')}
        {b("h2", "Find it, install it, keep it current", "Cari, pasang, sentiasa terkini")}
        {b("p", "Browse editor's picks, games, and categories, see screenshots and the download size before you install, and cancel at any time. Updates of the system and of your apps are checked in the background and installed together, and they can be paused for up to a month.",
               "Layari pilihan editor, permainan dan kategori, lihat tangkapan skrin dan saiz muat turun sebelum memasang, dan batalkan bila-bila masa. Kemas kini sistem dan aplikasi anda disemak di latar belakang dan dipasang bersama, dan boleh dijeda sehingga sebulan.")}
        <a class="btn btn-outline" href="features.html#software">{t("More about Software", "Lagi tentang Software")}{svg(I["arrow"])}</a>
      </div>
      <div class="reveal">{shot("software", "Software, the app store of ChoutesOS")}</div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "Peace of mind", "Ketenangan fikiran", 'class="eyebrow"')}
      {b("h2", "Looked after, so you do not have to", "Dijaga, jadi anda tidak perlu risau")}
    </div>
    <div class="cards">
      {card("lock", "Signed packages", "Pakej bertandatangan",
            "Every ChoutesOS package is signed, and the system checks the signature before it installs anything.",
            "Setiap pakej ChoutesOS ditandatangani, dan sistem menyemak tandatangan sebelum memasang apa-apa.")}
      {card("shield", "A desktop that stays", "Desktop yang kekal",
            "The desktop stays on KDE Plasma 6.8.2, the version every part of ChoutesOS is made for: updates never break it.",
            "Desktop kekal pada KDE Plasma 6.8.2, versi yang setiap bahagian ChoutesOS dibuat untuknya: kemas kini tidak pernah merosakkannya.")}
      {card("refresh", "Updates at restart", "Kemas kini semasa mula semula",
            "System updates are installed while the computer restarts, so nothing changes under the apps you have open.",
            "Kemas kini sistem dipasang semasa komputer dimulakan semula, jadi tiada apa berubah di bawah aplikasi yang sedang dibuka.")}
      {card("broom", "Cleaner", "Cleaner",
            "Old packages, unused runtimes, old logs, and caches are cleared once a week by themselves.",
            "Pakej lama, runtime yang tidak digunakan, log lama dan cache dibersihkan sendiri seminggu sekali.")}
      {card("monitor", "Task Manager", "Task Manager",
            "Shows what runs and how busy the computer is, and ends a program that does not respond. Open it with Ctrl+Shift+Esc.",
            "Menunjukkan apa yang sedang berjalan dan sesibuk mana komputer, dan menamatkan program yang tidak bertindak balas. Bukanya dengan Ctrl+Shift+Esc.")}
      {card("server", "Its own mirror", "Cermin sendiri",
            "Updates come from packages.choutes.com: the ChoutesOS packages and the Arch Linux packages of the tested date, with the official servers as the fallback.",
            "Kemas kini datang dari packages.choutes.com: pakej ChoutesOS dan pakej Arch Linux pada tarikh yang diuji, dengan pelayan rasmi sebagai sandaran.")}
    </div>
  </div>
</section>

<section class="section white">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "Included", "Disertakan", 'class="eyebrow"')}
      {b("h2", "The apps people use every day", "Aplikasi yang digunakan setiap hari")}
      {b("p", "Installed and ready on the first start, with thousands more in Software.",
             "Dipasang dan sedia pada permulaan pertama, dengan ribuan lagi dalam Software.")}
    </div>
    <ul class="apps">
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/helium.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Helium</strong>{t("Web browser", "Pelayar web")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/onlyoffice.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>ONLYOFFICE</strong>{t("Documents, sheets, slides", "Dokumen, hamparan, slaid")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/spotify.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Spotify</strong>{t("Music", "Muzik")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/discord.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Discord</strong>{t("Chat and voice", "Sembang dan suara")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/zapzap.svg" width="48" height="48" alt="" loading="lazy"></span><span><strong>ZapZap</strong>{t("WhatsApp", "WhatsApp")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/steam.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Steam</strong>{t("Games", "Permainan")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/dolphin.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Dolphin</strong>{t("Files", "Fail")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/konsole.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Konsole</strong>{t("Terminal", "Terminal")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/boxes.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>GNOME Boxes</strong>{t("Virtual machines", "Mesin maya")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/choutes-play.svg" width="48" height="48" alt="" loading="lazy"></span><span><strong>Choutes Play</strong>{t("Windows and Linux games", "Permainan Windows dan Linux")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/prism.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Prism Launcher</strong>{t("Minecraft", "Minecraft")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/sober.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Sober</strong>{t("Roblox", "Roblox")}</span></li>
    </ul>
    {b("p", "The names and icons of these apps belong to their owners and are shown only to name the apps that come with ChoutesOS. ChoutesOS is not affiliated with or endorsed by them.",
           "Nama dan ikon aplikasi ini milik pemiliknya dan ditunjukkan hanya untuk menamakan aplikasi yang disertakan dengan ChoutesOS. ChoutesOS tidak bergabung dengan atau disokong oleh mereka.", 'class="shot-credit center"')}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "Install", "Pasang", 'class="eyebrow"')}
      {b("h2", "From download to desktop", "Daripada muat turun ke desktop")}
    </div>
    <ol class="journey">
      <li class="reveal">{svg(I["download"])}{b("h3", "Download", "Muat turun")}{b("p", f"One image of {SIZE} for every PC.", f"Satu imej {SIZE} untuk setiap PC.")}</li>
      <li class="reveal">{svg(I["usb"])}{b("h3", "Write it to USB", "Tulis ke USB")}{b("p", "With balenaEtcher or Rufus, in a few minutes.", "Dengan balenaEtcher atau Rufus, dalam beberapa minit.")}</li>
      <li class="reveal">{svg(I["chip"])}{b("h3", "Install", "Pasang")}{b("p", "Alone or next to Windows, connected to the internet.", "Sendirian atau bersebelahan Windows, bersambung ke internet.")}</li>
      <li class="reveal">{svg(I["sparkle"])}{b("h3", "Play and work", "Main dan bekerja")}{b("p", "Welcome takes you through the first steps.", "Welcome membawa anda melalui langkah pertama.")}</li>
    </ol>
  </div>
</section>

<section class="section white">
  <div class="wrap faq-wrap">
    <div class="section-head left reveal">
      {b("span", "Questions", "Soalan", 'class="eyebrow"')}
      {b("h2", "Good to know", "Perlu tahu")}
      {b("p", f'More answers are in the <a href="{HELP}faq.html">Help Center</a>.', f'Lebih banyak jawapan dalam <a href="{HELP}faq.html">Pusat Bantuan</a>.')}
    </div>
    <div class="faq">
      <details class="faq-item reveal"><summary>{t("Is ChoutesOS really free?", "Adakah ChoutesOS benar-benar percuma?")}{svg(I["chev"])}</summary>
        {b("p", "Yes. It costs nothing to download and use, and shows no advertising. Donations keep it going, but they never change what you get.", "Ya. Ia percuma untuk dimuat turun dan digunakan, dan tiada iklan. Derma membantu projek ini, tetapi tidak sekali-kali mengubah apa yang anda dapat.")}</details>
      <details class="faq-item reveal"><summary>{t("Can I keep Windows?", "Bolehkah saya mengekalkan Windows?")}{svg(I["chev"])}</summary>
        {b("p", "Yes. The installer can put ChoutesOS next to Windows, and you choose the system at every start." + " <a href=\"" + HELP + "dual-boot.html\">" + t("Read more", "Baca lagi") + "</a>", "Ya. Pemasang boleh meletakkan ChoutesOS bersebelahan Windows, dan anda memilih sistem pada setiap permulaan." + " <a href=\"" + HELP + "dual-boot.html\">" + t("Read more", "Baca lagi") + "</a>")}</details>
      <details class="faq-item reveal"><summary>{t("Will my games run?", "Adakah permainan saya boleh dimainkan?")}{svg(I["chev"])}</summary>
        {b("p", "Most Steam games run through Proton, and Choutes Play opens other Windows games with Choutes Proton. Online games with kernel anti-cheat may not run on Linux at all." + " <a href=\"" + HELP + "gaming.html\">" + t("Read more", "Baca lagi") + "</a>", "Kebanyakan permainan Steam berjalan melalui Proton, dan Choutes Play membuka permainan Windows lain dengan Choutes Proton. Permainan dalam talian dengan anti-tipu kernel mungkin langsung tidak berjalan di Linux." + " <a href=\"" + HELP + "gaming.html\">" + t("Read more", "Baca lagi") + "</a>")}</details>
      <details class="faq-item reveal"><summary>{t("How do updates work?", "Bagaimana kemas kini berfungsi?")}{svg(I["chev"])}</summary>
        {b("p", "Software checks for updates in the background. System updates are installed while the computer restarts." + " <a href=\"" + HELP + "updates.html\">" + t("Read more", "Baca lagi") + "</a>", "Software menyemak kemas kini di latar belakang. Kemas kini sistem dipasang semasa komputer dimulakan semula," + " <a href=\"" + HELP + "updates.html\">" + t("Read more", "Baca lagi") + "</a>")}</details>
      <details class="faq-item reveal"><summary>{t("What does my computer need?", "Apa yang komputer saya perlukan?")}{svg(I["chev"])}</summary>
        {b("p", "At least a 64-bit PC with 2 cores, 4 GB of memory, 40 GB of storage, AMD or Intel graphics (NVIDIA works with the Choutes Kernel after the installation), and an internet connection for the installation. For games, 8 GB of memory or more, graphics with Vulkan 1.3, and an SSD of 250 GB or more are recommended." + " <a href=\"" + HELP + "system-requirements.html\">" + t("Read more", "Baca lagi") + "</a>", "Sekurang-kurangnya PC 64-bit dengan 2 teras, memori 4 GB, storan 40 GB, grafik AMD atau Intel (NVIDIA berfungsi dengan Choutes Kernel selepas pemasangan), dan sambungan internet untuk pemasangan. Untuk permainan, memori 8 GB atau lebih, grafik dengan Vulkan 1.3 dan SSD 250 GB atau lebih disyorkan." + " <a href=\"" + HELP + "system-requirements.html\">" + t("Read more", "Baca lagi") + "</a>")}</details>
    </div>
  </div>
</section>

<section class="section home-partners" id="partners">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "Partnership", "Perkongsian", 'class="eyebrow"')}
      {b("h2", "Friends of ChoutesOS", "Rakan ChoutesOS")}
      {b("p", "Projects that help each other to be found. A partnership is a friendship between independent projects: no payment, and no data about you is shared.", "Projek yang saling membantu untuk dikenali. Perkongsian ialah persahabatan antara projek bebas: tiada bayaran, dan tiada data tentang anda dikongsi.")}
    </div>
    <div class="partners">
      <a class="partner reveal" href="https://tokyomc.xyz/" target="_blank" rel="noopener">
        <span class="logo"><img src="assets/img/partners/tokyomc.png?v={ASSET_V}" alt="TOKYOMC" height="78" loading="lazy"></span>
        <span class="info"><h3>TOKYOMC</h3>{b("p", "Minecraft plugins and mods for PaperMC, Purpur, Velocity, Fabric, and more, with tools for servers such as a status checker and an MOTD editor.", "Plugin dan mod Minecraft untuk PaperMC, Purpur, Velocity, Fabric dan lain-lain, dengan alat untuk pelayan seperti penyemak status dan editor MOTD.")}<span class="more">{t("Visit TOKYOMC", "Lawati TOKYOMC")}{svg(I["arrow"])}</span></span>
      </a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="night cta reveal">
      {mesh()}
      <div class="mascot-pair"><img class="wave-in" src="assets/img/mascot-wave.svg" alt="" width="62" height="92"><img src="assets/img/mascot-celebrate.svg" alt="" width="62" height="92"></div>
      {b("h2", "Ready when you are", "Sedia bila-bila masa")}
      {b("p", f"Download ChoutesOS {VERSION}, write it to a USB drive, and install it in a few steps. It is free, today and later.",
             f"Muat turun ChoutesOS {VERSION}, tulis ke pemacu USB dan pasang dalam beberapa langkah. Ia percuma, hari ini dan kemudian.", 'class="lead"')}
      <div class="btn-row" style="justify-content: center">
        {DL_BTN}
        <a class="btn btn-glass btn-big" href="{HELP}installation.html">{t("How to install", "Cara memasang")}</a>
      </div>
    </div>
  </div>
</section>"""
page(OUT, "index.html", "ChoutesOS", "ChoutesOS",
     "ChoutesOS is a free Linux system for gaming and everyday computing, built on Arch Linux, with the KDE Plasma desktop.",
     home, current="index.html")

# ================================================================================================
# Features
# ================================================================================================
feat_sections = [
    ("installer", "Installation", "Pemasangan", "An installer that brings everything up to date", "Pemasang yang membawa segalanya terkini",
     "Connect with Wi-Fi or a network cable. The main applications come with the installation image; the installer brings the newest updates from the internet, and installs the other applications now or after the installation, as you choose. While it works, it shows each step and what it is doing.",
     "Sambung dengan Wi-Fi atau kabel rangkaian. Aplikasi utama disertakan dalam imej pemasangan; pemasang membawa kemas kini terbaharu dari internet, dan memasang aplikasi lain sekarang atau selepas pemasangan, mengikut pilihan anda. Semasa bekerja, ia menunjukkan setiap langkah dan apa yang sedang dilakukan.",
     "installer", [("Erase a disk, install next to Windows, or choose partitions yourself", "Padam cakera, pasang bersebelahan Windows, atau pilih partisyen sendiri"),
                   ("Btrfs with snapshots, for Restore Points", "Btrfs dengan snapshot, untuk Restore Points"),
                   ("GRUB or systemd-boot, and the Choutes Kernel with the updates", "GRUB atau systemd-boot, dan Choutes Kernel bersama kemas kini")]),
    ("first-start", "First start", "Permulaan pertama", "Make it yours in a few steps", "Jadikan milik anda dalam beberapa langkah",
     "At the first start, ChoutesOS asks only what matters: your account, what the computer is for (gaming, daily use, or both), dark or light with an accent colour, your picture, and the clock. Then it goes straight to your desktop.",
     "Pada permulaan pertama, ChoutesOS hanya bertanya perkara penting: akaun anda, untuk apa komputer ini (permainan, kegunaan harian atau kedua-duanya), gelap atau cerah dengan warna aksen, gambar anda dan jam. Kemudian ia terus ke desktop anda.",
     "setup-usage", [("Daily Use leaves out the gaming tools and keeps Windows App Support", "Kegunaan Harian tidak menyertakan alat permainan dan mengekalkan Windows App Support"),
                     ("12-hour or 24-hour clock, or the one of your region", "Jam 12 jam atau 24 jam, atau mengikut kawasan anda"),
                     ("Sign in automatically if you want to", "Log masuk secara automatik jika anda mahu")]),
    ("software", "Software", "Software", "Apps and updates in one window", "Aplikasi dan kemas kini dalam satu tetingkap",
     "Software finds applications and games on Flathub and in the AUR, with screenshots, download sizes, and the names of the people who make them. It also checks for system updates in the background and installs them with your apps.",
     "Software mencari aplikasi dan permainan di Flathub dan AUR, dengan tangkapan skrin, saiz muat turun dan nama pembuatnya. Ia juga menyemak kemas kini sistem di latar belakang dan memasangnya bersama aplikasi anda.",
     "software", [("Editor's picks, games, and categories", "Pilihan editor, permainan dan kategori"),
                  ("An install queue: cancel an installation at any time", "Barisan pemasangan: batalkan pemasangan bila-bila masa"),
                  ("Updates can be paused for up to a month", "Kemas kini boleh dijeda sehingga sebulan")]),
    ("drivers", "Drivers", "Drivers", "The right drivers without searching", "Pemacu yang betul tanpa perlu mencari",
     "Drivers groups your hardware, shows what is missing or out of date, and installs it in one click. Search for any driver you need, such as printers or game controllers. The NVIDIA driver comes ready for the Choutes Kernel.",
     "Drivers mengumpulkan perkakasan anda, menunjukkan apa yang tiada atau lapuk, dan memasangnya dengan satu klik. Cari mana-mana pemacu yang anda perlukan, seperti pencetak atau pengawal permainan. Pemacu NVIDIA tersedia untuk Choutes Kernel.",
     "drivers", [("AMD and Intel graphics drivers, ready from the first start", "Pemacu grafik AMD dan Intel, sedia sejak permulaan pertama"),
                 ("NVIDIA driver 620 or 580 for the Choutes Kernel, also with Secure Boot", "Pemacu NVIDIA 620 atau 580 untuk Choutes Kernel, juga dengan Secure Boot"),
                 ("Wi-Fi, printers, processors, and game controllers", "Wi-Fi, pencetak, pemproses dan pengawal permainan")]),
    ("desktop", "Desktop", "Desktop", "KDE Plasma in the ChoutesOS look", "KDE Plasma dalam rupa ChoutesOS",
     "Choutes Dark and Choutes Light, eight accent colours, the Choutes cursors, and the ChoutesOS wallpapers with Choutes Night as the default. The taskbar is three round glass bars, a clock and weather widget sits on the desktop, and every window has the same ChoutesOS title bar. The login screen, the lock screen, and the ChoutesOS apps follow your choice.",
     "Choutes Dark dan Choutes Light, lapan warna aksen, kursor Choutes, dan kertas dinding ChoutesOS dengan Choutes Night sebagai lalai. Bar tugas terdiri daripada tiga bar kaca bulat, widget jam dan cuaca ada di desktop, dan setiap tetingkap mempunyai bar tajuk ChoutesOS yang sama. Skrin log masuk, skrin kunci dan aplikasi ChoutesOS mengikut pilihan anda.",
     "desktop", [("Wayland with smooth animations, KDE Plasma 6.8", "Wayland dengan animasi yang lancar, KDE Plasma 6.8"),
                       ("Helium, ONLYOFFICE, Spotify, Discord, ZapZap, Files, Konsole, GNOME Boxes", "Helium, ONLYOFFICE, Spotify, Discord, ZapZap, Files, Konsole, GNOME Boxes")]),
    ("tools", "Tools", "Alatan", "Looked after, without you thinking about it", "Dijaga, tanpa anda perlu memikirkannya",
     "Task Manager shows what runs and ends a program that does not respond. Restore Points takes the system back to how it was before a change. Cleaner clears old packages, caches, and logs once a week, and the choutes command does updates and installations from the terminal.",
     "Task Manager menunjukkan apa yang sedang berjalan dan menamatkan program yang tidak bertindak balas. Restore Points mengembalikan sistem seperti sebelum sesuatu perubahan. Cleaner membersihkan pakej lama, cache dan log seminggu sekali, dan arahan choutes melakukan kemas kini dan pemasangan dari terminal.",
     "restore", [("Restore points before every system update", "Titik pemulihan sebelum setiap kemas kini sistem"),
                ("Task Manager with Ctrl+Shift+Esc", "Task Manager dengan Ctrl+Shift+Esc")]),
]
feat_html = ""
for i, (anchor, eb_en, eb_ms, h_en, h_ms, p_en, p_ms, img, ticks) in enumerate(feat_sections):
    rev = " reverse" if i % 2 else ""
    bg = " white" if i % 2 == 0 else ""
    feat_html += f"""<section class="section{bg}" id="{anchor}">
  <div class="wrap">
    <div class="split{rev}">
      <div class="split-text reveal">
        {b("span", eb_en, eb_ms, 'class="eyebrow"')}
        {b("h2", h_en, h_ms)}
        {b("p", p_en, p_ms)}
        {tick_list(ticks)}
      </div>
      <div class="reveal">{shot(img, h_en)}</div>
    </div>
  </div>
</section>
"""
features = page_head(("Features", "Ciri"), ("Everything in ChoutesOS", "Segala-galanya dalam ChoutesOS"),
                     (f"A closer look at ChoutesOS {LATEST}: the installer, the first start, the apps, the desktop, and the tools that keep it all running.",
                      f"Tinjauan lebih dekat pada ChoutesOS {LATEST}: pemasang, permulaan pertama, aplikasi, desktop dan alat yang memastikan semuanya berjalan lancar."),
                     f'<div class="btn-row">{DL_BTN}</div>') + feat_html + f"""
<section class="night section" id="gaming">
  {mesh()}
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "Gaming", "Permainan", 'class="eyebrow"')}
      {b("h2", "Ready for your games", "Sedia untuk permainan anda")}
      {b("p", "Everything needed to play is installed before the first start.", "Semua yang diperlukan untuk bermain sudah dipasang sebelum permulaan pertama.")}
    </div>
    <div class="cards">
      {card("gamepad", "Steam and Proton", "Steam dan Proton", "Windows games from your Steam library, with ProtonPlus for newer Proton versions.", "Permainan Windows dari koleksi Steam anda, dengan ProtonPlus untuk versi Proton yang lebih baharu.")}
      {card("bolt", "GameMode", "GameMode", "Switches on by itself when a game starts and gives it the full speed of the computer.", "Dihidupkan sendiri apabila permainan bermula dan memberikan kelajuan penuh komputer.")}
      {card("eye", "MangoHud and Gamescope", "MangoHud dan Gamescope", "Frame rate and temperatures on screen, and a compositor made for games.", "Kadar bingkai dan suhu di skrin, serta compositor khas untuk permainan.")}
      {card("window", "Windows App Support", "Windows App Support", "Opens .exe and .msi files with Wine, and games with Proton, with a double-click.", "Membuka fail .exe dan .msi dengan Wine, dan permainan dengan Proton, dengan dua klik.")}
      {card("box", "Choutes Play", "Choutes Play", "The ChoutesOS game launcher: Windows games with Choutes Proton and Linux games in one library. Prism Launcher (Minecraft) and Sober (Roblox) are in the Games folder too.", "Pelancar permainan ChoutesOS: permainan Windows dengan Choutes Proton dan permainan Linux dalam satu koleksi. Prism Launcher (Minecraft) dan Sober (Roblox) juga ada dalam folder Games.")}
      {card("chip", "Choutes Kernel", "Choutes Kernel", "One kernel for every 64-bit processor, tuned for games, with the NVIDIA driver in Drivers and Secure Boot support.", "Satu kernel untuk setiap pemproses 64-bit, ditala untuk permainan, dengan pemacu NVIDIA dalam Drivers dan sokongan Secure Boot.")}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "Under the hood", "Di sebalik tabir", 'class="eyebrow"')}
      {b("h2", "Built on Arch Linux", "Dibina di atas Arch Linux")}
      {b("p", "ChoutesOS uses the packages of Arch Linux from one tested date and adds its own from a signed repository, both from its own mirror, packages.choutes.com. New versions arrive as normal updates in Software.",
             "ChoutesOS menggunakan pakej Arch Linux daripada satu tarikh yang telah diuji dan menambah pakejnya sendiri dari repositori bertandatangan, kedua-duanya dari cermin sendiri, packages.choutes.com. Versi baharu tiba sebagai kemas kini biasa dalam Software.")}
    </div>
    <div class="cards">
      {card("undo", "Restore Points", "Restore Points", "A Btrfs snapshot before every system update, to go back in a few clicks.", "Snapshot Btrfs sebelum setiap kemas kini sistem, untuk kembali dalam beberapa klik.")}
      {card("lock", "Signed repository", "Repositori bertandatangan", "ChoutesOS packages are signed and checked by pacman.", "Pakej ChoutesOS ditandatangani dan disemak oleh pacman.", PKGS, ("Package server", "Pelayan pakej"))}
      {card("shield", "Plasma that stays", "Plasma yang kekal", "KDE Plasma stays on 6.8.2, the version the desktop is made for.", "KDE Plasma kekal pada 6.8.2, versi yang desktop dibuat untuknya.")}
      {card("bolt", "zram", "zram", "Compressed memory instead of a swap partition by default.", "Memori termampat sebagai ganti partisyen swap secara lalai.")}
      {card("broom", "Cleaner", "Cleaner", "Clears old packages, unused runtimes, logs, and caches once a week.", "Membersihkan pakej lama, runtime yang tidak digunakan, log dan cache seminggu sekali.")}
      {card("monitor", "Task Manager", "Pengurus Tugas", "Shows the programs, the processor, memory, disks, network, and graphics, and the apps that start with the desktop. Open it with Ctrl+Shift+Esc.", "Menunjukkan program, pemproses, memori, cakera, rangkaian dan grafik, serta aplikasi yang bermula bersama desktop. Buka dengan Ctrl+Shift+Esc.")}
    </div>
  </div>
</section>

<section class="section white">
  <div class="wrap">
    <div class="section-head reveal">{b("h2", "A closer look", "Tinjauan lebih dekat")}</div>
    <div class="gallery">
      {"".join(f'<figure class="reveal">{shot(n, en)}<figcaption>{t(en, ms)}</figcaption></figure>' for n, en, ms in [
          ("desktop", "Desktop, dark", "Desktop, gelap"), ("welcome", "Welcome", "Welcome"), ("software", "Software", "Software"),
          ("drivers", "Drivers", "Drivers"), ("restore", "Restore Points", "Restore Points"), ("windows", "Windows App Support", "Windows App Support"),
          ("cleaner", "Cleaner", "Cleaner"), ("files", "Files", "Files"),
          ("office", "ONLYOFFICE", "ONLYOFFICE"), ("settings", "System Settings", "System Settings"), ("fastfetch", "Konsole with Fastfetch", "Konsole dengan Fastfetch"),
          ("software-category", "Software: a category", "Software: satu kategori"), ("software-updates", "Software: updates", "Software: kemas kini"),
          ("installer-kernel", "The installer: the kernel", "Pemasang: kernel"), ("installer", "The installer: boot loader and applications", "Pemasang: pemuat but dan aplikasi"),
          ("installer-progress", "The installer at work", "Pemasang sedang bekerja"), ("boot-menu", "The boot menu of the installation image", "Menu but imej pemasangan"),
          ("login", "The login screen", "Skrin log masuk"), ("login-light", "The login screen, light", "Skrin log masuk, cerah")])}
    </div>
  </div>
</section>"""
page(OUT, "features.html", "Features", "Ciri",
     "The installer, the first start, Software, Drivers, the desktop, gaming, and the tools of ChoutesOS.", features)


# ================================================================================================
# Download
# ================================================================================================
USB = """<svg class="usb" viewBox="0 0 120 120" aria-hidden="true"><defs><linearGradient id="ug" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8F5BFF"/><stop offset="1" stop-color="#4A1DD0"/></linearGradient></defs>
<rect x="38" y="8" width="44" height="30" rx="5" fill="#D8D2EE"/><rect x="48" y="16" width="8" height="8" rx="1.5" fill="#9A92BE"/><rect x="64" y="16" width="8" height="8" rx="1.5" fill="#9A92BE"/>
<rect x="28" y="34" width="64" height="80" rx="14" fill="url(#ug)"/><path d="M60 58v26m0 0l-10-10m10 10l10-10" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>"""


def srv_icon(s):
    """The icon of a download server: assets/img/servers/<name>.* when the pack could fetch it."""
    key = re.sub(r"[^a-z0-9]+", "-", s["name"].lower()).strip("-")
    d = OUT / "assets" / "img" / "servers"
    for ext in ("png", "svg", "ico", "webp"):
        if (d / f"{key}.{ext}").is_file() and (d / f"{key}.{ext}").stat().st_size > 64:
            return f'<img src="assets/img/servers/{key}.{ext}" width="22" height="22" alt="">'
    return svg(I["server"])

def _server(i, s):
    if s.get("open", True):
        return f"""<li><a href="{s['url']}" target="_blank" rel="noopener" data-start-download data-server="{i}"><span class="srv-icon">{srv_icon(s)}</span>
  <span><strong>{s['name']}</strong><small>{t(s['note_en'], s['note_ms'])}</small></span>{svg(I["external"])}</a></li>"""
    return f"""<li><div class="is-disabled-row" aria-disabled="true"><span class="srv-icon">{srv_icon(s)}</span>
  <span><strong>{s['name']}</strong><small>{t("Closed for now. It will open again later.", "Ditutup buat sementara waktu. Ia akan dibuka semula kemudian.")}</small></span></div></li>"""


servers = "".join(_server(i, s) for i, s in enumerate(REL["servers"]))
release_js = json.dumps({"version": VERSION, "download": REL["download"], "servers": [s["url"] for s in REL["servers"]],
                         "names": [s["name"] for s in REL["servers"]]})

FAIL_VIEW = f"""<div class="fail-view" role="alert">
      <div class="check-badge bad">{svg(I["info"])}</div>
      {b("h2", "This download link is temporarily unavailable", "Pautan muat turun ini tidak tersedia buat sementara waktu")}
      {b("p", 'Please report it so I can fix it, and try again in a little while. The other servers are closed for now. <span class="fail-code"></span>', 'Sila laporkan supaya saya dapat membaikinya, dan cuba lagi sebentar nanti. Pelayan lain ditutup buat sementara waktu. <span class="fail-code"></span>')}
      <div class="btn-row" style="justify-content:center">
        <a class="btn btn-light" data-report href="mailto:{EMAIL}">{svg(I["mail"])}{t("Report the problem", "Laporkan masalah")}</a>
        <a class="btn btn-glass" href="{DISCORD}" target="_blank" rel="noopener">{svg(DISCORD_MARK, fill=True)}Discord</a>
      </div>
      <p class="fail-more"><a href="download.html#servers" data-other>{t("See all download servers", "Lihat semua pelayan muat turun")}</a></p>
    </div>"""

CHECK = f"""<div class="check" id="check" role="dialog" aria-modal="true" aria-hidden="true" aria-labelledby="check-title">
  <div class="check-box">
    <button class="icon-btn check-x" type="button" data-close aria-label="Close">{ICON_CLOSE}</button>
    <div class="ask-view">
      <div class="check-badge">{svg(I["download"])}</div>
      {b("h2", "One quick question", "Satu soalan pantas", 'id="check-title"')}
      {b("p", "Answer this to start the download from SourceForge. It keeps automated downloads away.", "Jawab soalan ini untuk memulakan muat turun dari SourceForge. Ia menghalang muat turun automatik.")}
      <div class="check-q" id="check-q" aria-live="polite"></div>
      <div class="check-opts" id="check-opts"></div>
      <p class="check-msg" id="check-msg" role="status"></p>
      <div class="check-foot"><button class="btn btn-small btn-glass" type="button" id="check-new">{t("Another question", "Soalan lain")}</button></div>
    </div>
    <div class="moved-view">
      <div class="moved-icon">{svg(I["check"])}</div>
      {b("h2", "Your download is starting", "Muat turun anda bermula")}
      {b("p", "It opened in a new tab and starts after a short countdown. You can close this window.", "Ia dibuka dalam tab baharu dan bermula selepas kiraan detik yang singkat. Anda boleh menutup tetingkap ini.")}
      <button class="btn btn-light" type="button" data-close>{t("Close", "Tutup")}</button>
    </div>
    {FAIL_VIEW}
  </div>
</div>"""

download = f"""<section class="page-head">
  {mesh()}<div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    <div class="dl">
      <div class="dl-main">
        <div class="dl-start">
          {b("span", "Download", "Muat turun", 'class="eyebrow"')}
          <h1><small>{t("Stable version", "Versi stabil")} &middot; {VERSION}</small>ChoutesOS</h1>
          {b("p", "One installation image for desktop and laptop computers with AMD or Intel graphics; NVIDIA graphics get their driver with the Choutes Kernel after the installation. Free to download and use. The installation needs an internet connection.",
                 "Satu imej pemasangan untuk komputer meja dan riba dengan grafik AMD atau Intel; grafik NVIDIA mendapat pemacunya bersama Choutes Kernel selepas pemasangan. Percuma untuk dimuat turun dan digunakan. Pemasangan memerlukan sambungan internet.", 'class="lead"')}
          {b("p", f"The installation image is {VERSION}. During an installation with the internet, the installer also installs the newest updates, so the new computer runs ChoutesOS {LATEST}. If they cannot be installed then (for example without the internet), Software offers them after the installation.", f"Imej pemasangan ialah {VERSION}. Semasa pemasangan dengan internet, pemasang turut memasang kemas kini terbaharu, jadi komputer baharu menjalankan ChoutesOS {LATEST}. Jika kemas kini itu tidak dapat dipasang ketika itu (contohnya tanpa internet), Software menawarkannya selepas pemasangan.", 'class="hero-note dl-latest"')}
          <div class="dl-meta">
            <span>{svg(I["disk"])}{SIZE}</span>
            <span>{svg(I["chip"])}{t("64-bit PCs, 4 GB of memory", "PC 64-bit, memori 4 GB")}</span>
            <span>{svg(I["notes"])}{t(f"Released {RELEASED_EN}", f"Dikeluarkan {RELEASED_MS}")}</span>
          </div>
          <div class="btn-row">
            <a class="btn btn-light btn-big" href="{REL['download']}" target="_blank" rel="noopener">{svg(I["download"])}{t("Download", "Muat turun")}</a>
            <a class="btn btn-glass btn-big" href="{LATEST_POST}">{t("What's new", "Apa yang baharu")}</a>
          </div>
          {b("p", 'The Download button starts the download from SourceForge. The same files are on the other servers below.', 'Butang Muat turun memulakan muat turun dari SourceForge. Fail yang sama ada di pelayan lain di bawah.', 'class="hero-note"')}
          
          <div class="servers show glass" id="servers">
            {b("h2", "Download servers", "Pelayan muat turun")}
            <ul>{"".join(f"""<li><a href="{s['url']}" target="_blank" rel="noopener"><span class="srv-icon">{srv_icon(s)}</span><span><strong>{s['name']}</strong><small>{t(s['note_en'], s['note_ms'])}</small></span>{svg(I["external"])}</a></li>""" for s in REL["servers"])}</ul>
          </div>
          {b("p", f'Like ChoutesOS? Write a review on <a href="{DISTROSCOPE}" target="_blank" rel="noopener">DistroScope</a> or <a href="{SF_REVIEWS}" target="_blank" rel="noopener">SourceForge</a>; it helps other people find it.', f'Suka ChoutesOS? Tulis ulasan di <a href="{DISTROSCOPE}" target="_blank" rel="noopener">DistroScope</a> atau <a href="{SF_REVIEWS}" target="_blank" rel="noopener">SourceForge</a>; ia membantu orang lain menemuinya.', 'class="review-note"')}
          {b("p", f'Known issues in the 2026.12.23 update: Dolphin cannot open, and some computers can be very slow. <a href="{KNOWN_ISSUES}">Read the known issues</a>.', f'Masalah yang diketahui dalam kemas kini 2026.12.23: Dolphin tidak dapat dibuka, dan sesetengah komputer boleh menjadi sangat perlahan. <a href="{KNOWN_ISSUES}">Baca masalah yang diketahui</a>.', 'class="review-note"')}
          {badges()}
        </div>
      </div>
      <aside class="glass dl-side">
        {b("h2", "Your next step…", "Langkah seterusnya…")}
        {USB}
        <a class="next" href="{HELP}installation.html">{t("How to install ChoutesOS", "Cara memasang ChoutesOS")}{svg(I["arrow"])}</a>
        <div class="dl-sum">
          <span>SHA-256</span>
          <code>{SHA}</code>
          <button class="copy" type="button" data-copy="{SHA}">{svg(I["copy"])}{t("Copy", "Salin")}</button>
        </div>
      </aside>
    </div>
  </div>
</section>

<section class="section white">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "Before you start", "Sebelum bermula", 'class="eyebrow"')}
      {b("h2", "System requirements", "Keperluan sistem")}
    </div>
    <div class="table-scroll reveal">
      <table class="req">
        <thead><tr><th scope="col"></th><th scope="col">{t("Minimum", "Minimum")}</th><th scope="col">{t("Recommended", "Disyorkan")}</th></tr></thead>
        <tbody>
          <tr><th scope="row">{t("Processor", "Pemproses")}</th><td>{t("64-bit (x86-64) with 2 cores", "64-bit (x86-64) dengan 2 teras")}</td><td>{t("4 cores or more: Intel Core i5 8th generation, AMD Ryzen 5 2000 series, or newer", "4 teras atau lebih: Intel Core i5 generasi ke-8, AMD Ryzen 5 siri 2000 atau lebih baharu")}</td></tr>
          <tr><th scope="row">{t("Memory", "Memori")}</th><td>4 GB</td><td>{t("8 GB; 16 GB for recent games", "8 GB; 16 GB untuk permainan terkini")}</td></tr>
          <tr><th scope="row">{t("Storage", "Storan")}</th><td>40 GB</td><td>{t("250 GB or more on an SSD", "250 GB atau lebih pada SSD")}</td></tr>
          <tr><th scope="row">{t("Graphics", "Grafik")}</th><td>{t("OpenGL 3.3: Intel HD Graphics 2000, AMD Radeon HD 5000, NVIDIA GeForce GTX 750, or newer", "OpenGL 3.3: Intel HD Graphics 2000, AMD Radeon HD 5000, NVIDIA GeForce GTX 750 atau lebih baharu")}</td><td>{t("Vulkan 1.3: AMD Radeon RX 400 series, Intel Iris Xe or Arc, NVIDIA GeForce GTX 16 or RTX, or newer", "Vulkan 1.3: AMD Radeon siri RX 400, Intel Iris Xe atau Arc, NVIDIA GeForce GTX 16 atau RTX, atau lebih baharu")}</td></tr>
          <tr><th scope="row">{t("Display", "Paparan")}</th><td>1366 &times; 768</td><td>{t("1920 &times; 1080 or more", "1920 &times; 1080 atau lebih")}</td></tr>
          <tr><th scope="row">{t("Internet", "Internet")}</th><td>{t("Needed for the installation (Wi-Fi or a network cable)", "Diperlukan untuk pemasangan (Wi-Fi atau kabel rangkaian)")}</td><td>{t("Broadband, for the installation, updates, and Software", "Jalur lebar, untuk pemasangan, kemas kini dan Software")}</td></tr>
          <tr><th scope="row">{t("Firmware", "Perisian tegar")}</th><td>{t("UEFI or BIOS; Secure Boot off while you install", "UEFI atau BIOS; Secure Boot dimatikan semasa memasang")}</td><td>{t("UEFI, with Secure Boot after the installation", "UEFI, dengan Secure Boot selepas pemasangan")}</td></tr>
          <tr><th scope="row">{t("USB drive", "Pemacu USB")}</th><td>{t("8 GB (everything on it is erased)", "8 GB (semua kandungannya dipadam)")}</td><td>{t("USB 3, 16 GB", "USB 3, 16 GB")}</td></tr>
        </tbody>
      </table>
    </div>
    {b("p", "ChoutesOS uses the Choutes Kernel on every 64-bit processor. NVIDIA graphics are supported with it: Drivers installs the NVIDIA driver 620 for GeForce GTX 16 and RTX cards, or 580 for GeForce GTX 750 to GTX 10 cards. The installer of the " + VERSION + " image is older than this support: on a computer with only NVIDIA graphics it stops and tells you why. Secure Boot works after the installation and is set up in Software.",
           "ChoutesOS menggunakan Choutes Kernel pada setiap pemproses 64-bit. Grafik NVIDIA disokong dengannya: Drivers memasang pemacu NVIDIA 620 untuk kad GeForce GTX 16 dan RTX, atau 580 untuk kad GeForce GTX 750 hingga GTX 10. Pemasang imej " + VERSION + " lebih lama daripada sokongan ini: pada komputer yang hanya mempunyai grafik NVIDIA ia berhenti dan memberitahu sebabnya. Secure Boot berfungsi selepas pemasangan dan disediakan dalam Software.", 'class="muted" style="margin-top:16px"')}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "Install", "Pasang", 'class="eyebrow"')}
      {b("h2", "From download to desktop", "Dari muat turun ke desktop")}
    </div>
    <ol class="steps">
      {"".join(f'<li class="reveal">{b("h3", h_en, h_ms)}{b("p", p_en, p_ms)}</li>' for h_en, h_ms, p_en, p_ms in [
          ("Check the download", "Semak muat turun", "Compare the SHA-256 checksum of the file with the one on this page. If they differ, download it again.", "Bandingkan checksum SHA-256 fail dengan yang ada di halaman ini. Jika berbeza, muat turun semula."),
          ("Write it to a USB drive", "Tulis ke pemacu USB", f'Use <a href="https://etcher.balena.io/">balenaEtcher</a>, <a href="https://rufus.ie/">Rufus</a> (DD mode), or <a href="https://www.ventoy.net/">Ventoy</a>.', f'Gunakan <a href="https://etcher.balena.io/">balenaEtcher</a>, <a href="https://rufus.ie/">Rufus</a> (mod DD) atau <a href="https://www.ventoy.net/">Ventoy</a>.'),
          ("Start from the USB drive", "Mulakan dari pemacu USB", "Turn off Secure Boot for the installation (it can be on again afterwards), open the boot menu (often F12, F11, F8, or Esc), and choose the USB drive.", "Matikan Secure Boot untuk pemasangan (ia boleh dihidupkan semula selepas itu), buka menu but (selalunya F12, F11, F8 atau Esc) dan pilih pemacu USB."),
          ("Go through the installer", "Lalui pemasang", "Choose the language, connect to the internet, choose the kernel, the boot loader, and when the other applications are installed, then the time zone, the keyboard, and the disk. The installer brings the newest updates, then the computer restarts.", "Pilih bahasa, sambung ke internet, pilih kernel, pemuat but dan bila aplikasi lain dipasang, kemudian zon waktu, papan kekunci dan cakera. Pemasang membawa kemas kini terbaharu, kemudian komputer dimulakan semula."),
          ("Make it yours", "Jadikan milik anda", "At the first start, create your account, choose what the computer is for, dark or light with an accent colour, your picture, and the clock.", "Pada permulaan pertama, cipta akaun anda, pilih untuk apa komputer ini, gelap atau cerah dengan warna aksen, gambar anda dan jam."),
          ("Let Welcome help", "Biar Welcome membantu", "Welcome takes you through drivers, updates, and apps. Enjoy!", "Welcome membawa anda melalui pemacu, kemas kini dan aplikasi. Selamat menikmati!")])}
    </ol>
    <div class="center" style="margin-top: 36px">
      <a class="btn btn-outline" href="{HELP}installation.html">{t("The full installation guide", "Panduan pemasangan penuh")}{svg(I["arrow"])}</a>
    </div>
  </div>
</section>

"""
page(OUT, "download.html", "Download", "Muat turun",
     f"Download ChoutesOS {VERSION}: one installation image of {SIZE} for 64-bit PCs, from SourceForge, MediaFire, Google Drive, Gofile, or MEGA.", download)


# ================================================================================================
# News & Updates (whats-new.html): new versions and updates, the newest first
# ================================================================================================
def bullets(items):
    return "<ul>" + "".join(b("li", en, ms) for en, ms in items) + "</ul>"


def news_shot(name, alt):
    return (f'<figure class="shot"><img src="assets/img/{name}.webp" srcset="assets/img/{name}-800.webp 800w, assets/img/{name}.webp 1600w" '
            f'sizes="(max-width: 800px) 100vw, 760px" width="1600" height="818" alt="{alt}" loading="lazy"></figure>')


def news_pair(a, alt_a, c, alt_c):
    return f'<div class="news-pair">{news_shot(a, alt_a)}{news_shot(c, alt_c)}</div>'


news = f"""<section class="page-head">
  {mesh()}<div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    {b("span", "News & Updates", "Berita & Kemas Kini", 'class="eyebrow"')}
    {b("h1", "News and updates", "Berita dan kemas kini")}
    {b("p", "New versions of ChoutesOS, the updates for installed computers, and what is coming. The newest is at the top.", "Versi baharu ChoutesOS, kemas kini untuk komputer yang sudah dipasang dan apa yang akan datang. Yang terbaharu di atas.", 'class="lead"')}
  </div>
</section>
<section class="section white">
  <div class="wrap news-list">

  <article class="news-post" id="{VERSION}">
    <span class="news-date">{t(RELEASED_EN, RELEASED_MS)}</span>
    {b("h2", f"ChoutesOS {VERSION} is here", f"ChoutesOS {VERSION} kini tersedia")}
    {b("p", f"ChoutesOS {VERSION} is the new version for every new installation: the main applications on the installation image, the ChoutesOS kernel set up by the installer, updates from the own mirror packages.choutes.com, a redesigned Software, and the official logo everywhere. Computers that already run ChoutesOS receive the updates of this version through Software; there is no need to install again.",
           f"ChoutesOS {VERSION} ialah versi baharu untuk setiap pemasangan baharu: aplikasi utama dalam imej pemasangan, kernel ChoutesOS disediakan oleh pemasang, kemas kini dari cermin sendiri packages.choutes.com, Software yang direka semula, dan logo rasmi di mana-mana. Komputer yang sudah menggunakan ChoutesOS menerima kemas kini versi ini melalui Software; tidak perlu memasang semula.")}
    {news_shot("desktop", "The ChoutesOS desktop")}
    {b("p", f'<a href="download.html">Download ChoutesOS {VERSION}</a> ({SIZE}).', f'<a href="download.html">Muat turun ChoutesOS {VERSION}</a> ({SIZE}).')}

    {b("h3", "The installer", "Pemasang")}
    {bullets([
        ("<strong>The main applications on the image:</strong> ProtonPlus, Faugus Launcher, Flatseal, Haruna, Gwenview, Okular, KCalc, and Mission Center come with the installation image and are never downloaded. System updates replace Faugus Launcher with Choutes Play and move its games.", "<strong>Aplikasi utama dalam imej:</strong> ProtonPlus, Faugus Launcher, Flatseal, Haruna, Gwenview, Okular, KCalc dan Mission Center disertakan dalam imej pemasangan dan tidak perlu dimuat turun. Kemas kini sistem menggantikan Faugus Launcher dengan Choutes Play dan memindahkan permainannya."),
        ("<strong>The other applications now or later:</strong> install them during the installation, or after it, in the background at the first start with the internet.", "<strong>Aplikasi lain sekarang atau kemudian:</strong> pasang semasa pemasangan, atau selepasnya, di latar belakang pada permulaan pertama dengan internet."),
        ("<strong>A page for the kernel:</strong> Modern on processors with x86-64-v3, LTS on every processor. The installer installs the ChoutesOS kernel and removes the kernel of the installation image.", "<strong>Halaman untuk kernel:</strong> Modern untuk pemproses dengan x86-64-v3, LTS untuk setiap pemproses. Pemasang memasang kernel ChoutesOS dan membuang kernel imej pemasangan."),
        ("<strong>GRUB or systemd-boot:</strong> GRUB is recommended; systemd-boot can be chosen on UEFI computers.", "<strong>GRUB atau systemd-boot:</strong> GRUB disyorkan; systemd-boot boleh dipilih pada komputer UEFI."),
        ("<strong>No server to choose:</strong> every installation uses the ChoutesOS mirror, with the Arch Linux Archive as the fallback.", "<strong>Tiada pelayan untuk dipilih:</strong> setiap pemasangan menggunakan cermin ChoutesOS, dengan Arch Linux Archive sebagai sandaran."),
        ("<strong>Wi-Fi that connects:</strong> USB Wi-Fi adapters and networks with WPA2 and WPA3 connect reliably, and a Terminal button helps with network checks.", "<strong>Wi-Fi yang bersambung:</strong> penyesuai Wi-Fi USB dan rangkaian WPA2 dan WPA3 bersambung dengan baik, dan butang Terminal membantu semakan rangkaian."),
        ("<strong>A clear picture on older AMD graphics</strong> such as the Radeon R5 340X and the HD 7000 series.", "<strong>Paparan jelas pada grafik AMD lama</strong> seperti Radeon R5 340X dan siri HD 7000."),
    ])}
    {news_pair("installer-kernel", "The kernel page of the installer", "installer", "Boot loader and applications")}

    {b("h3", "Starting the computer", "Memulakan komputer")}
    {bullets([
        ("<strong>A new boot menu:</strong> the ChoutesOS theme with Restart, Shut Down, and the memory test.", "<strong>Menu but baharu:</strong> tema ChoutesOS dengan Restart, Shut Down dan ujian memori."),
        ("<strong>The ChoutesOS kernel starts first.</strong> With one kernel the menu stays hidden; with several kernels it is shown for 5 seconds so that you can choose.", "<strong>Kernel ChoutesOS dimulakan dahulu.</strong> Dengan satu kernel menu kekal tersembunyi; dengan beberapa kernel ia ditunjukkan selama 5 saat supaya anda boleh memilih."),
        ("<strong>The official logo</strong> in the boot splash, with the dots of the C, and in the login splash.", "<strong>Logo rasmi</strong> pada skrin but, dengan titik pada huruf C, dan pada splash log masuk."),
    ])}
    {news_pair("boot-menu", "The boot menu of the installation image", "login", "The login screen")}

    {b("h3", "Software", "Software")}
    {bullets([
        ("<strong>A new design:</strong> the places on the left (they can be hidden), the search in the middle, large pictures of the picks, and wide tiles with Get or Open.", "<strong>Reka bentuk baharu:</strong> tempat di sebelah kiri (boleh disembunyikan), carian di tengah, gambar besar pilihan editor dan jubin lebar dengan Get atau Open."),
        ("<strong>A page for every application</strong> as a large card, with ratings and reviews of Flatpak applications.", "<strong>Halaman untuk setiap aplikasi</strong> sebagai kad besar, dengan penilaian dan ulasan aplikasi Flatpak."),
        ("<strong>Categories that are never empty:</strong> the list of Flathub applications is downloaded by itself.", "<strong>Kategori yang tidak pernah kosong:</strong> senarai aplikasi Flathub dimuat turun dengan sendirinya."),
        ("<strong>A warning before an AUR package</strong> that is new, used by few people, or has no maintainer.", "<strong>Amaran sebelum pakej AUR</strong> yang baharu, digunakan oleh sedikit orang, atau tiada penyelenggara."),
    ])}
    {news_pair("software", "Software", "software-category", "A category in Software")}

    {b("h3", "Kernels, drivers, and tools", "Kernel, pemacu dan alatan")}
    {bullets([
        ("<strong>Kernel Manager:</strong> add the kernels of Arch Linux (linux, linux-lts, linux-zen, and more) next to the ChoutesOS kernel, or build one from the AUR.", "<strong>Kernel Manager:</strong> tambah kernel Arch Linux (linux, linux-lts, linux-zen dan lain-lain) di sebelah kernel ChoutesOS, atau bina satu dari AUR."),
        ("<strong>Drivers:</strong> an Updates filter and a clearer page.", "<strong>Drivers:</strong> penapis Updates dan halaman yang lebih jelas."),
        ("<strong>Task Manager:</strong> Mission Center, with Ctrl+Shift+Esc.", "<strong>Task Manager:</strong> Mission Center, dengan Ctrl+Shift+Esc."),
        ("<strong>The choutes command</strong> in the terminal: <code>choutes update</code>, <code>choutes install</code>, <code>choutes search</code>, and more.", "<strong>Arahan choutes</strong> dalam terminal: <code>choutes update</code>, <code>choutes install</code>, <code>choutes search</code> dan lain-lain."),
        ("<strong>The parts of ChoutesOS cannot be removed by mistake</strong>, also not with pacman, paru, or yay.", "<strong>Bahagian ChoutesOS tidak boleh dibuang secara tidak sengaja</strong>, termasuk dengan pacman, paru atau yay."),
        ("<strong>Reset System is no longer an application.</strong> Restore Points takes the system back; for a fresh start, install again.", "<strong>Reset System bukan lagi aplikasi.</strong> Restore Points mengembalikan sistem; untuk bermula semula, pasang semula."),
    ])}
    {news_pair("kernel", "Kernel Manager", "task-manager", "Task Manager")}

    {b("h3", "The look", "Rupa")}
    {bullets([
        ("The official ChoutesOS logo everywhere, and the stick figure in a new style.", "Logo rasmi ChoutesOS di mana-mana, dan orang lidi dalam gaya baharu."),
        ("The Choutes cursors, in a dark and a light version.", "Kursor Choutes, dalam versi gelap dan cerah."),
        ("The KDE window decoration Breeze in the ChoutesOS colours, with round corners.", "Hiasan tetingkap KDE Breeze dalam warna ChoutesOS, dengan sudut bulat."),
        ("Wallpapers that change by themselves, with the KDE wallpapers.", "Kertas dinding yang bertukar sendiri, bersama kertas dinding KDE."),
    ])}
    {news_pair("desktop-light", "The light look", "wallpapers", "Wallpapers that change by themselves")}

    {b("h3", "Updates for older versions", "Kemas kini untuk versi lama")}
    {b("p", "Computers with 2026.11.21 receive this version in Software. Computers with 2026.11.14 run this command once, then update in Software:", "Komputer dengan 2026.11.21 menerima versi ini dalam Software. Komputer dengan 2026.11.14 menjalankan arahan ini sekali, kemudian mengemas kini dalam Software:")}
    <pre><code>sudo /usr/lib/choutes/system-update choutes choutes-release</code></pre>

    {b("h3", "Good to know", "Perlu tahu")}
    {bullets([
        ("The installation needs an internet connection.", "Pemasangan memerlukan sambungan internet."),
        ("Turn off Secure Boot before you start from the USB drive.", "Matikan Secure Boot sebelum memulakan dari pemacu USB."),
        ("NVIDIA graphics are not supported.", "Grafik NVIDIA tidak disokong."),
        ("Online games with kernel anti-cheat may not run on Linux at all.", "Permainan dalam talian dengan anti-tipu kernel mungkin langsung tidak berjalan di Linux."),
    ])}
    <div class="news-sum">{b("p", f"SHA-256 of <code>{ISO}</code>:<br><code>{SHA}</code>", f"SHA-256 bagi <code>{ISO}</code>:<br><code>{SHA}</code>")}</div>
    {b("p", f'The full list of changes is in the <a href="{RELEASE_NOTES}">release notes on GitHub</a>.', f'Senarai penuh perubahan ada dalam <a href="{RELEASE_NOTES}">nota keluaran di GitHub</a>.')}
  </article>

  <article class="news-post" id="2026.11.21">
    <span class="news-date">{t("21 November 2026", "21 November 2026")}</span>
    {b("h2", "ChoutesOS 2026.11.21: an update in Software", "ChoutesOS 2026.11.21: kemas kini dalam Software")}
    {b("p", "ChoutesOS 2026.11.21 came as an update in Software for computers with 2026.11.14: new applications, the ChoutesOS kernels, one tested date for the Arch Linux packages, and fixes. Its new installer and first start came with the installation image of 2026.11.28.", "ChoutesOS 2026.11.21 tiba sebagai kemas kini dalam Software untuk komputer dengan 2026.11.14: aplikasi baharu, kernel ChoutesOS, satu tarikh yang diuji untuk pakej Arch Linux, dan pembaikan. Pemasang dan permulaan pertama yang baharu tiba bersama imej pemasangan 2026.11.28.")}

    {b("h3", "Applications", "Aplikasi")}
    {bullets([
        ("<strong>Game Center:</strong> your Steam games, the game launchers, Proton versions, and the performance overlay in one place.", "<strong>Game Center:</strong> permainan Steam anda, pelancar permainan, versi Proton dan paparan prestasi di satu tempat."),
        ("<strong>System Health:</strong> checks the disks, updates, services, memory, and more, and says in plain words what helps.", "<strong>System Health:</strong> menyemak cakera, kemas kini, perkhidmatan, memori dan lain-lain, dan menerangkan dengan mudah apa yang membantu."),
        ("<strong>Restore Points:</strong> go back to the system as it was before an update or an installation. Your files stay as they are.", "<strong>Restore Points:</strong> kembali kepada sistem seperti sebelum sesuatu kemas kini atau pemasangan. Fail anda kekal seperti biasa."),
        ("<strong>Windows App Support:</strong> opens .exe and .msi files with Wine, and games with Proton.", "<strong>Windows App Support:</strong> membuka fail .exe dan .msi dengan Wine, dan permainan dengan Proton."),
        ("<strong>Kernel Manager:</strong> shows the kernel in use and switches between the ChoutesOS kernels.", "<strong>Kernel Manager:</strong> menunjukkan kernel yang digunakan dan menukar antara kernel ChoutesOS."),
        ("<strong>Software:</strong> an install queue, screenshots, and updates that can be paused for up to a month.", "<strong>Software:</strong> barisan pemasangan, tangkapan skrin dan kemas kini yang boleh dijeda sehingga sebulan."),
        ("<strong>Discord</strong>, the official application, instead of Vesktop.", "<strong>Discord</strong>, aplikasi rasmi, menggantikan Vesktop."),
    ])}

    {b("h3", "Kernels and a stable base", "Kernel dan asas yang stabil")}
    {bullets([
        ("<strong>The ChoutesOS kernels:</strong> linux-choutesproject (7.3 series) for processors with x86-64-v3, and linux-choutesproject-lts (6.18 series) for every processor.", "<strong>Kernel ChoutesOS:</strong> linux-choutesproject (siri 7.3) untuk pemproses dengan x86-64-v3, dan linux-choutesproject-lts (siri 6.18) untuk setiap pemproses."),
        ("<strong>One tested date:</strong> the Arch Linux packages come from 15 November 2026, with KDE Plasma 6.8.2, so an update never mixes untested versions.", "<strong>Satu tarikh yang diuji:</strong> pakej Arch Linux datang daripada 15 November 2026, dengan KDE Plasma 6.8.2, jadi kemas kini tidak pernah mencampurkan versi yang belum diuji."),
        ("<strong>Signed packages:</strong> every ChoutesOS package is signed and checked before it is installed.", "<strong>Pakej bertandatangan:</strong> setiap pakej ChoutesOS ditandatangani dan disemak sebelum dipasang."),
    ])}

    {b("h3", "A fresh look", "Rupa yang segar")}
    {bullets([
        ("The logo with the corrected name, new login and lock screens, and the stick figure in a new design.", "Logo dengan nama yang dibetulkan, skrin log masuk dan kunci yang baharu, dan orang lidi dalam reka bentuk baharu."),
        ("The Projects folder with its own icon, in Places right below Documents.", "Folder Projects dengan ikonnya sendiri, dalam Places betul-betul di bawah Documents."),
    ])}

    {b("h3", "Fixed since 2026.11.14", "Dibaiki sejak 2026.11.14")}
    {bullets([
        ("The white lines at the edges of the login screen.", "Garisan putih di tepi skrin log masuk."),
        ("The version is read from one place, so the login screen, About, and the system information always show the same version.", "Versi dibaca dari satu tempat, jadi skrin log masuk, About dan maklumat sistem sentiasa menunjukkan versi yang sama."),
        ("Drivers always finishes its checks, also when a check takes too long.", "Drivers sentiasa menyelesaikan semakannya, walaupun sesuatu semakan mengambil masa terlalu lama."),
    ])}
  </article>

  <article class="news-post" id="2026.11.20">
    <span class="news-date">{t("20 November 2026", "20 November 2026")}</span>
    {b("h2", "The first updates for 2026.11.14", "Kemas kini pertama untuk 2026.11.14")}
    {b("p", "Computers with ChoutesOS 2026.11.14 received their first updates through Software: the ChoutesOS kernels with Kernel Manager, Game Center, Restore Points, System Health, Windows App Support, the fixed tested date of the Arch Linux packages, and many fixes. No new installation was needed.", "Komputer dengan ChoutesOS 2026.11.14 menerima kemas kini pertama melalui Software: kernel ChoutesOS dengan Kernel Manager, Game Center, Restore Points, System Health, Windows App Support, tarikh tetap pakej Arch Linux yang diuji, dan banyak pembaikan. Pemasangan baharu tidak diperlukan.")}
  </article>

  <article class="news-post" id="2026.11.14">
    <span class="news-date">{t("14 November 2026", "14 November 2026")}</span>
    {b("h2", "ChoutesOS 2026.11.14", "ChoutesOS 2026.11.14")}
    {b("p", f'The first version with the new logo and the stick figure, with KDE Plasma 6.8, Software, Drivers, Welcome, Cleaner, and Reset System. The planned move to an atomic system was cancelled; ChoutesOS stays a classic Arch Linux based system, with its packages from one tested date. <a href="{HUB}/releases/tag/2026.11.14">Release notes</a>.', f'Versi pertama dengan logo baharu dan orang lidi, dengan KDE Plasma 6.8, Software, Drivers, Welcome, Cleaner dan Reset System. Perpindahan ke sistem atomic yang dirancang telah dibatalkan; ChoutesOS kekal sebagai sistem berasaskan Arch Linux yang klasik, dengan pakejnya daripada satu tarikh yang diuji. <a href="{HUB}/releases/tag/2026.11.14">Nota keluaran</a>.')}
  </article>

  <article class="news-post">
    {b("h2", "Follow the news and report a problem", "Ikuti berita dan laporkan masalah")}
    <p>{t(f'New versions and updates are announced here and on <a href="{DISCORD}" target="_blank" rel="noopener">Discord</a>. If something does not work, tell me in the #bug-reports channel on Discord, <a href="{HUB}/issues/new?template=bug_report.yml">report it on GitHub</a>, or write to <a href="mailto:{EMAIL}">{EMAIL}</a>. Thank you for helping to improve ChoutesOS.', f'Versi baharu dan kemas kini diumumkan di sini dan di <a href="{DISCORD}" target="_blank" rel="noopener">Discord</a>. Jika sesuatu tidak berfungsi, beritahu saya di saluran #bug-reports di Discord, <a href="{HUB}/issues/new?template=bug_report.yml">laporkan di GitHub</a>, atau tulis kepada <a href="mailto:{EMAIL}">{EMAIL}</a>. Terima kasih kerana membantu memperbaiki ChoutesOS.')}</p>
  </article>
  </div>
</section>"""
# News & Updates moved to blog.choutes.com; whats-new.html is sent there by _worker.js.

# ================================================================================================
# The page that starts the download (opened in a new tab after the check)
# ================================================================================================
start = f"""<section class="start-page">
  {mesh()}<div class="grid-bg" aria-hidden="true"></div>
  <div class="start-card" data-start data-url="{REL['download']}" data-servers='{json.dumps([x['url'] for x in REL['servers']])}'>
    <div class="ok-view">
      <div class="start-head">
        <img src="assets/img/icon.svg" width="44" height="44" alt="">
        <div class="start-id"><strong>ChoutesOS {VERSION}</strong><span>{t("Download from SourceForge", "Muat turun dari SourceForge")}</span></div>
      </div>
      <div class="start-main">
        <div class="ring" aria-hidden="true"><svg viewBox="0 0 100 100"><circle class="track" cx="50" cy="50" r="46"/><circle class="arc" cx="50" cy="50" r="46"/></svg><div class="num"><div class="digits" data-digits></div></div></div>
        <div class="start-party" aria-hidden="true">{svg(I["sparkle"])}</div>
        <div class="start-done" aria-hidden="true">{svg(I["check"])}</div>
        {b("h1", "Getting your download ready", "Menyediakan muat turun anda", 'class="wait-only"')}
        {b("p", 'Your download starts in <strong class="sec">10</strong> seconds.', 'Muat turun anda bermula dalam <strong class="sec">10</strong> saat.', 'class="wait-only"')}
        {b("h1", "Here it comes!", "Ia datang!", 'class="ready-only"')}
        {b("p", "The download from SourceForge is about to start.", "Muat turun dari SourceForge akan bermula sebentar lagi.", 'class="ready-only"')}
        {b("h1", "Your download has started", "Muat turun anda telah bermula", 'class="done-only"')}
        <p class="done-only">{t('If nothing happens, <a data-start-again href="' + REL['download'] + '">start it again</a>.', 'Jika tiada apa berlaku, <a data-start-again href="' + REL['download'] + '">mulakan semula</a>.')}</p>
      </div>
      <ul class="start-steps">
        <li data-step="link">{svg(I["check"])}<span>{t("Checking the link", "Menyemak pautan")}</span></li>
        <li data-step="go">{svg(I["check"])}<span>{t("Starting the download", "Memulakan muat turun")}</span></li>
      </ul>
      <div class="done-only"><div class="start-next">
        {b("h2", "While it downloads", "Semasa ia dimuat turun")}
        <a href="{HELP}system-requirements.html"><span class="ico">{svg(I["chip"])}</span><span><strong>{t("System requirements", "Keperluan sistem")}</strong><small>{t("Check that your computer is ready", "Semak komputer anda sudah sedia")}</small></span>{svg(I["arrow"])}</a>
        <a href="{HELP}usb.html"><span class="ico">{svg(I["usb"])}</span><span><strong>{t("Write it to a USB drive", "Tulis ke pemacu USB")}</strong><small>{t("The next step after the download", "Langkah seterusnya selepas muat turun")}</small></span>{svg(I["arrow"])}</a>
        <a href="{HELP}installation.html"><span class="ico">{svg(I["guide"])}</span><span><strong>{t("Install ChoutesOS", "Pasang ChoutesOS")}</strong><small>{t("The full installation guide", "Panduan pemasangan penuh")}</small></span>{svg(I["arrow"])}</a>
      </div></div>
    </div>
    {FAIL_VIEW}
  </div>
  <p class="start-foot"><a href="download.html">{t("Back to the Download page", "Kembali ke halaman Muat turun")}</a></p>
</section>"""
page(OUT, "download-start.html", "Starting your download", "Memulakan muat turun",
     "Your download of ChoutesOS from SourceForge starts here.", start, noindex=True, bare=True)

# ================================================================================================
# Community
# ================================================================================================
community = page_head(("Community", "Komuniti"), ("Made better together", "Lebih baik bersama"),
                      ("Ask for help, share what you made with ChoutesOS, and tell me what to improve.",
                       "Minta bantuan, kongsikan hasil anda dengan ChoutesOS, dan beritahu saya apa yang perlu diperbaiki.")) + f"""
<section class="section">
  <div class="wrap">
    <div class="cards">
      {card(svg(DISCORD_MARK, fill=True), "Discord", "Discord", "Chat with other users, get help, and hear about new updates first.", "Berbual dengan pengguna lain, dapatkan bantuan dan dengar tentang kemas kini baharu terlebih dahulu.", DISCORD, ("Join the server", "Sertai pelayan"))}
      {card(svg(REDDIT_MARK, fill=True), "Reddit", "Reddit", "r/ChoutesOS: questions, screenshots of your desktop, and news.", "r/ChoutesOS: soalan, tangkapan skrin desktop anda dan berita.", REDDIT, ("Join r/ChoutesOS", "Sertai r/ChoutesOS"))}
      {card(svg(TIKTOK_MARK, fill=True), "TikTok", "TikTok", "ChoutesOS on TikTok.", "ChoutesOS di TikTok.", TIKTOK, ("Follow on TikTok", "Ikuti di TikTok"))}
    </div>
    <div class="cards" style="margin-top:16px">
      {card(svg(GITHUB_MARK, fill=True), "Source code", "Kod sumber", "The packages, settings, and applications of ChoutesOS, open on GitHub.", "Pakej, tetapan dan aplikasi ChoutesOS, terbuka di GitHub.", GITHUB, ("Open GitHub", "Buka GitHub"))}
      {card("guide", "Help Center", "Pusat Bantuan", "Guides for installing, gaming, updating, and fixing common problems.", "Panduan untuk memasang, bermain, mengemas kini dan membaiki masalah biasa.", HELP, ("Open the Help Center", "Buka Pusat Bantuan"))}
      {card("bug", "Report a problem", "Laporkan masalah", "On Discord (#bug-reports, the fastest way) or as a GitHub issue, with the report of choutes-diag.", "Di Discord (#bug-reports, cara paling pantas) atau sebagai isu GitHub, bersama laporan choutes-diag.", DISCORD, ("Report on Discord", "Lapor di Discord"))}
      {card("sparkle", "Review on DistroScope", "Ulas di DistroScope", "Tried ChoutesOS? Rate it and write a review on DistroScope, where it is listed with all its releases.", "Sudah mencuba ChoutesOS? Beri penilaian dan tulis ulasan di DistroScope, tempat ia disenaraikan dengan semua keluarannya.", DISTROSCOPE, ("Review on DistroScope", "Ulas di DistroScope"))}
      {card("sparkle", "Review on SourceForge", "Ulas di SourceForge", "SourceForge serves the download of ChoutesOS, and a review there helps other people find it.", "SourceForge menyediakan muat turun ChoutesOS, dan ulasan di sana membantu orang lain menemuinya.", SF_REVIEWS, ("Review on SourceForge", "Ulas di SourceForge"))}
      {card("chat", "Suggest an idea", "Cadangkan idea", "A feature you miss, or something that could work better: on GitHub, or in the suggestions channel on Discord.", "Ciri yang anda perlukan, atau sesuatu yang boleh berfungsi lebih baik: di GitHub, atau dalam saluran cadangan di Discord.", f"{HUB}/issues/new?template=suggestion.yml", ("Share your idea", "Kongsi idea anda"))}
      {card("shield", "Security", "Keselamatan", "Report security problems privately, never in a public issue.", "Laporkan masalah keselamatan secara peribadi, bukan dalam isu awam.", SECURITY, ("Security policy", "Dasar keselamatan"))}
      {card("heart", "Support the project", "Sokong projek", "A donation gives me more time for ChoutesOS and helps test more hardware.", "Derma memberi saya lebih masa untuk ChoutesOS dan membantu menguji lebih banyak perkakasan.", "donate.html", ("Donate", "Derma"))}
    </div>
    <div class="badges-block reveal">{badges()}</div>
  </div>
</section>
<section class="section white">
  <div class="wrap narrow center">
    {b("h2", "Help without writing code", "Bantu tanpa menulis kod")}
    {b("p", "Try ChoutesOS on your computer and tell me on Discord what works and what does not, answer questions from new users, and share it with friends who play on PC. Please follow the Code of Conduct in every community space.",
           "Cuba ChoutesOS pada komputer anda dan beritahu saya di Discord apa yang berfungsi dan apa yang tidak, jawab soalan pengguna baharu, dan kongsikan dengan rakan yang bermain di PC. Sila patuhi Kod Etika di setiap ruang komuniti.", 'class="lead"')}
    <div class="btn-row" style="justify-content:center"><a class="btn btn-outline" href="{CONDUCT}">{t("Code of Conduct", "Kod Etika")}{svg(I["arrow"])}</a></div>
  </div>
</section>"""
page(OUT, "community.html", "Community", "Komuniti", "Discord, the Help Center, problem reports, and ways to help ChoutesOS.", community)

# ================================================================================================
# About
# ================================================================================================
about = page_head(("About", "Perihal"), ("About ChoutesOS", "Perihal ChoutesOS"),
                  ("ChoutesOS is a free, stable Linux system for gaming and everyday computing, developed and maintained by Wafiq in Malaysia.",
                   "ChoutesOS ialah sistem Linux percuma dan stabil untuk permainan dan kegunaan harian, dibangunkan dan diselenggara oleh Wafiq di Malaysia.")) + f"""
<section class="section" id="wafiq">
  <div class="wrap">
    <div class="maker reveal">
      <div class="maker-mark" aria-hidden="true"><img src="assets/img/mascot-wave.svg" alt="" width="160" height="160" loading="lazy"></div>
      <div class="maker-text">
        {b("span", "The person behind it", "Orang di sebaliknya", 'class="eyebrow"')}
        {b("h2", "Hi, I am Wafiq", "Hai, saya Wafiq")}
        {b("p", "I am Wafiq: the one person who designs, builds, tests, and supports ChoutesOS, from Malaysia. There is no company and no team of employees behind it. The community on Discord helps with ideas, tests, and problem reports.", "Saya Wafiq: seorang yang mereka bentuk, membina, menguji dan menyokong ChoutesOS, dari Malaysia. Tiada syarikat dan tiada pasukan pekerja di belakangnya. Komuniti di Discord membantu dengan idea, ujian dan laporan masalah.")}
        {b("p", "I keep my personal life private. You will not find my photo or my age on these websites, and that is on purpose: what matters is the work, and you can judge it for yourself.", "Saya menyimpan kehidupan peribadi saya secara peribadi. Anda tidak akan menemui gambar atau umur saya di laman web ini, dan itu disengajakan: yang penting ialah kerjanya, dan anda boleh menilainya sendiri.", 'class="muted"')}
      </div>
    </div>
    <div class="cards two maker-cards">
      <div class="card reveal"><div class="tile">{svg(I["heart"])}</div>{b("h3", "Why I made ChoutesOS", "Mengapa saya membuat ChoutesOS")}{b("p", "I wanted a Linux system that is ready for games and for everyday work from the first start: the drivers, Steam, the codecs, and the everyday applications already there, a desktop that looks good, and updates that are tested before they reach you.", "Saya mahukan sistem Linux yang sedia untuk permainan dan kerja harian sejak permulaan pertama: pemacu, Steam, codec dan aplikasi harian sudah ada, desktop yang cantik, dan kemas kini yang diuji sebelum sampai kepada anda.")}{b("p", "So in October 2026 I started building it myself, under the name ChoutesOS. It is free, it shows no advertising, and it stays that way.", "Jadi pada Oktober 2026 saya mula membinanya sendiri, dengan nama ChoutesOS. Ia percuma, tidak memaparkan iklan, dan akan kekal begitu.")}</div>
      <div class="card reveal"><div class="tile">{svg(I["info"])}</div>{b("h3", "One name: ChoutesOS", "Satu nama: ChoutesOS")}{b("p", "ChoutesOS is the name of the operating system and of everything around it: the websites, the package mirror, GitHub, and the community on Discord and Reddit.", "ChoutesOS ialah nama sistem pengendalian dan segala yang berkaitan dengannya: laman web, cermin pakej, GitHub dan komuniti di Discord dan Reddit.")}</div>
    </div>
  </div>
</section>
<section class="section white" id="team">
  <div class="wrap">
    <div class="section-head reveal">{b("h2", "Team", "Pasukan")}{b("p", "ChoutesOS is small and honest about it. This is who does what.", "ChoutesOS kecil dan jujur tentangnya. Inilah siapa yang membuat apa.")}</div>
    <div class="team-table reveal" role="table" aria-label="Team">
      <div class="tt-row tt-head" role="row"><span role="columnheader">{t("Role", "Peranan")}</span><span role="columnheader">{t("Who", "Siapa")}</span><span role="columnheader">{t("Where", "Di mana")}</span></div>
      <div class="tt-row" role="row"><span role="cell">{t("Development, design, testing, the websites, and support", "Pembangunan, reka bentuk, ujian, laman web dan sokongan")}</span><span role="cell"><strong>{t("Wafiq", "Wafiq")}</strong></span><span role="cell"><a href="{DISCORD}">Discord</a> &middot; <a href="{GITHUB}">GitHub</a></span></div>
      <div class="tt-row" role="row"><span role="cell">{t("Ideas, testing, and problem reports", "Idea, ujian dan laporan masalah")}</span><span role="cell"><strong>{t("The ChoutesOS community", "Komuniti ChoutesOS")}</strong></span><span role="cell"><a href="{DISCORD}">Discord</a></span></div>
    </div>
    {b("p", '<a href="community.html">Want to help? See how on the Community page.</a>', '<a href="community.html">Mahu membantu? Lihat caranya di halaman Komuniti.</a>', 'class="muted team-more"')}
  </div>
</section>
<section class="section white" id="purpose">
  <div class="wrap">
    <div class="split">
      <div class="split-text reveal">
        {b("h2", "Purpose", "Tujuan")}
        {b("p", "The purpose of ChoutesOS is to give everyone a modern, fast, and good-looking system that is easy to use, so that you can play your games and do your daily work on Linux without spending an evening setting it up.", "Tujuan ChoutesOS ialah memberi semua orang sistem yang moden, pantas dan cantik serta mudah digunakan, supaya anda boleh bermain permainan dan membuat kerja harian di Linux tanpa menghabiskan masa semalaman menyediakannya.")}
        {b("p", "What it gives you:", "Apa yang ia berikan kepada anda:")}
        {tick_list([("It works from the first start: the drivers for AMD and Intel graphics (NVIDIA in one click in Drivers), the multimedia codecs, Steam and the gaming tools, and the everyday applications are already there.", "Ia berfungsi dari permulaan pertama: pemacu grafik AMD dan Intel (NVIDIA dengan satu klik dalam Drivers), codec multimedia, Steam dan alat permainan, serta aplikasi harian sudah tersedia."), ("It is free: free to download and to use, with no advertising and no telemetry.", "Ia percuma: percuma untuk dimuat turun dan digunakan, tanpa iklan dan tanpa telemetri."), ("It listens: the ideas and reports of its users on Discord and GitHub shape every new version.", "Ia mendengar: idea dan laporan penggunanya di Discord dan GitHub membentuk setiap versi baharu."), ("It is built on Arch Linux: thousands of packages, the AUR, and the applications of Flathub, all in one place in Software.", "Ia dibina di atas Arch Linux: ribuan pakej, AUR dan aplikasi Flathub, semuanya di satu tempat dalam Software."), ("It is stable: the Arch Linux packages come from a fixed date that is tested first, updates come through Software, and Restore Points can take the system back.", "Ia stabil: pakej Arch Linux datang daripada tarikh tetap yang diuji dahulu, kemas kini datang melalui Software, dan Restore Points boleh mengembalikan sistem."), ("It needs little care: Cleaner frees space once a week, and Drivers finds what your computer needs.", "Ia memerlukan sedikit penjagaan: Cleaner mengosongkan ruang seminggu sekali, dan Drivers mencari apa yang diperlukan oleh komputer anda.")])}
      </div>
      <div class="reveal">{shot("fastfetch", "Fastfetch on ChoutesOS")}</div>
    </div>
  </div>
</section>
<section class="section" id="history">
  <div class="wrap">
    <div class="section-head reveal">{b("h2", "History", "Sejarah")}
      {b("p", "ChoutesOS is young. This is how it came to be, version by version.", "ChoutesOS masih baharu. Beginilah ia terjadi, versi demi versi.")}</div>
    <ol class="timeline">
        <li class="reveal">{b("span", "October 2026", "Oktober 2026", 'class="when"')}{b("h3", "The beginning", "Permulaan")}{b("p", "I started the project under the name ChoutesOS: Arch Linux with a KDE Plasma desktop of its own, made for games and for every day.", "Saya memulakan projek ini dengan nama ChoutesOS: Arch Linux dengan desktop KDE Plasma tersendiri, dibuat untuk permainan dan kegunaan harian.")}</li>
        <li class="reveal">{b("span", "7 November 2026", "7 November 2026", 'class="when"')}{b("h3", "The first stable version", "Versi stabil pertama")}{b("p", "ChoutesOS 2026.11.07: the installer, its own store for applications and updates, Driver Manager, and Welcome.", "ChoutesOS 2026.11.07: pemasang, kedai sendiri untuk aplikasi dan kemas kini, Driver Manager dan Welcome.")}</li>
        <li class="reveal">{b("span", "14 November 2026", "14 November 2026", 'class="when"')}{b("h3", "A new logo and the stick figure", "Logo baharu dan orang lidi")}{b("p", "ChoutesOS 2026.11.14, with the new logo and the stick figure, and the applications Software, Drivers, Welcome, and Cleaner.", "ChoutesOS 2026.11.14, dengan logo baharu dan orang lidi, serta aplikasi Software, Drivers, Welcome dan Cleaner.")}</li>
        <li class="reveal">{b("span", "21 November 2026", "21 November 2026", 'class="when"')}{b("h3", "Its own kernels and one tested date", "Kernel sendiri dan satu tarikh yang diuji")}{b("p", "2026.11.21: the ChoutesOS kernels with Kernel Manager, Game Center, Restore Points, System Health, Windows App Support, and the Arch Linux packages of one tested date.", "2026.11.21: kernel ChoutesOS dengan Kernel Manager, Game Center, Restore Points, System Health, Windows App Support, dan pakej Arch Linux daripada satu tarikh yang diuji.")}</li>
        <li class="reveal">{b("span", "28 November 2026", "28 November 2026", 'class="when"')}{b("h3", "Its own mirror", "Mirror sendiri")}{b("p", "2026.11.28: the main applications on the installation image, a Kernel page in the installer, the mirror packages.choutes.com, and a redesigned Software.", "2026.11.28: aplikasi utama pada imej pemasangan, halaman Kernel dalam pemasang, mirror packages.choutes.com, dan Software yang direka semula.")}</li>
        <li class="reveal">{b("span", "December 2026", "Disember 2026", 'class="when"')}{b("h3", "The Help Center and three languages", "Pusat Bantuan dan tiga bahasa")}{b("p", "The Help Center at help.choutes.com gets a new home page, and the websites speak English, Malay, and Chinese.", "Pusat Bantuan di help.choutes.com mendapat halaman utama baharu, dan laman web kini dalam bahasa Inggeris, Melayu dan Cina.")}</li>
        <li class="reveal">{b("span", "11 December 2026", "11 Disember 2026", 'class="when"')}{b("h3", "The new ChoutesOS logo", "Logo ChoutesOS yang baharu")}{b("p", "The new ChoutesOS logo, and the package mirror moves to packages.choutes.com.", "Logo ChoutesOS yang baharu, dan cermin pakej berpindah ke packages.choutes.com.")}</li>
        <li class="reveal">{b("span", "23 December 2026", "23 Disember 2026", 'class="when"')}{b("h3", "One kernel and a new look", "Satu kernel dan rupa baharu")}{b("p", "2026.12.23: the Choutes Kernel for every 64-bit processor, with the NVIDIA driver and Secure Boot support, a new look of the desktop with a taskbar of three glass bars, and the new Task Manager.", "2026.12.23: Choutes Kernel untuk setiap pemproses 64-bit, dengan pemacu NVIDIA dan sokongan Secure Boot, rupa baharu desktop dengan bar tugas tiga bar kaca, dan Task Manager baharu.")}</li>
        <li class="reveal">{b("span", "25 December 2026", "25 Disember 2026", 'class="when"')}{b("h3", "Choutes Play", "Choutes Play")}{b("p", "2026.12.25: Choutes Play, the game launcher of ChoutesOS, with Choutes Proton as its default Proton. It takes over the games of Faugus Launcher by itself.", "2026.12.25: Choutes Play, pelancar permainan ChoutesOS, dengan Choutes Proton sebagai Proton lalainya. Ia mengambil alih permainan Faugus Launcher dengan sendirinya.")}</li>
    </ol>
  </div>
</section>
<section class="section white" id="honest">
  <div class="wrap">
    <div class="section-head reveal">{b("h2", "Before you install: honest answers", "Sebelum anda memasang: jawapan jujur")}
      {b("p", "A new Linux system should earn your trust. These are the questions people rightly ask about a new one, answered plainly.", "Sistem Linux baharu perlu meraih kepercayaan anda. Inilah soalan yang wajar ditanya tentang sistem baharu, dijawab dengan terus terang.")}</div>
    <div class="cards">
      {card("users", "Who makes it", "Siapa yang membuatnya", "One person: me, Wafiq, in Malaysia. I design, build, and test ChoutesOS myself. There is no company and no team behind it. People in the community help with ideas, tests, and reports.", "Seorang sahaja: saya, Wafiq, di Malaysia. Saya mereka bentuk, membina dan menguji ChoutesOS sendiri. Tiada syarikat dan tiada pasukan di belakangnya. Komuniti membantu dengan idea, ujian dan laporan.")}
      {card("shield", "Where the updates come from", "Dari mana kemas kini datang", "Almost every package is the one of Arch Linux, signed by the Arch Linux developers. I take them from a fixed date that I have tested first, so they arrive a little later than on Arch Linux itself. Only the ChoutesOS packages (the look, the applications, the settings, and the kernel) are built by me, and each one is signed with the key on this page; pacman checks every signature before it installs anything.", "Hampir setiap pakej ialah pakej Arch Linux, ditandatangani oleh pembangun Arch Linux. Saya mengambilnya daripada tarikh tetap yang sudah saya uji dahulu, jadi ia tiba sedikit lewat berbanding Arch Linux sendiri. Hanya pakej ChoutesOS (rupa, aplikasi, tetapan dan kernel) dibina oleh saya, dan setiap satu ditandatangani dengan kunci di halaman ini; pacman menyemak setiap tandatangan sebelum memasang apa-apa.")}
      {card("refresh", "Will it still be here later?", "Adakah ia masih ada nanti?", "I plan to keep working on it, but nobody can promise the future, and a project of one person carries that risk. What protects you: under ChoutesOS is Arch Linux. If ChoutesOS ever stops, your computer keeps working and can be switched to the package servers of Arch Linux itself, and your files stay yours.", "Saya bercadang untuk terus mengusahakannya, tetapi tiada sesiapa boleh menjanjikan masa depan, dan projek seorang diri membawa risiko itu. Apa yang melindungi anda: di bawah ChoutesOS ialah Arch Linux. Jika ChoutesOS berhenti suatu hari nanti, komputer anda terus berfungsi dan boleh ditukar kepada pelayan pakej Arch Linux sendiri, dan fail anda kekal milik anda.")}
      {card("help", "Where to get help", "Di mana mendapatkan bantuan", "The <a href=\"https://help.choutes.com/\">Help Center</a> explains the installation, everyday use, and the fixes of common problems. On <a href=\"https://discord.gg/nYdsKv7Fra\">Discord</a> you reach me and other users, and problems can also be reported on <a href=\"https://github.com/ChoutesOS/ChoutesOS/issues\">GitHub</a>. Because Arch Linux is underneath, most answers of the Arch Wiki apply too.", "<a href=\"https://help.choutes.com/\">Pusat Bantuan</a> menerangkan pemasangan, penggunaan harian dan cara membaiki masalah biasa. Di <a href=\"https://discord.gg/nYdsKv7Fra\">Discord</a> anda boleh menghubungi saya dan pengguna lain, dan masalah juga boleh dilaporkan di <a href=\"https://github.com/ChoutesOS/ChoutesOS/issues\">GitHub</a>. Oleh kerana Arch Linux berada di bawahnya, kebanyakan jawapan Arch Wiki juga terpakai.")}
      {card("usb", "Try it before you trust it", "Cuba dahulu sebelum mempercayainya", "ChoutesOS is young. Try it first in a virtual machine or on a computer that you can spare, and keep a backup of everything important before you install it, or any other system, on your main computer.", "ChoutesOS masih baharu. Cuba dahulu dalam mesin maya atau pada komputer yang boleh anda gunakan untuk mencuba, dan simpan sandaran semua yang penting sebelum memasangnya, atau sistem lain, pada komputer utama anda.")}
      {card("info", "What it is not", "Apa yang bukan", "It is not a company product with years of history, and it does not pretend to be. If you want a system that has been around for a long time, Linux Mint, Fedora, or Arch Linux itself are good choices, and I would rather you pick one of those than be disappointed.", "Ia bukan produk syarikat dengan sejarah bertahun-tahun, dan ia tidak berpura-pura begitu. Jika anda mahukan sistem yang sudah lama wujud, Linux Mint, Fedora atau Arch Linux sendiri ialah pilihan yang baik, dan saya lebih suka anda memilih salah satu daripadanya daripada kecewa.")}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head reveal">{b("h2", "Standing on the shoulders of giants", "Berdiri di atas bahu gergasi")}
      {b("p", "ChoutesOS would not exist without the work of thousands of people. Thank you.", "ChoutesOS tidak akan wujud tanpa kerja ribuan orang. Terima kasih.")}</div>
    <div class="cards">
      {card("terminal", "The Linux kernel", "Kernel Linux", "Created by Linus Torvalds in 1991 and developed by thousands of contributors.", "Dicipta oleh Linus Torvalds pada 1991 dan dibangunkan oleh ribuan penyumbang.")}
      {card("box", "Arch Linux", "Arch Linux", "The base of ChoutesOS: its packages, pacman, and the AUR community.", "Asas ChoutesOS: pakejnya, pacman dan komuniti AUR.")}
      {card("window", "KDE", "KDE", "The KDE Plasma desktop and the KDE applications.", "Desktop KDE Plasma dan aplikasi KDE.")}
      {card("chip", "Own kernel", "Kernel sendiri", "The Choutes Kernel (linux-choutes), built on the Linux kernel for every 64-bit processor.", "Choutes Kernel (linux-choutes), dibina di atas kernel Linux untuk setiap pemproses 64-bit.")}
      {card("gamepad", "Valve, Wine, and Proton", "Valve, Wine dan Proton", "The work that lets Windows games run on Linux.", "Kerja yang membolehkan permainan Windows berjalan di Linux.")}
      {card("bag", "Flathub and Calamares", "Flathub dan Calamares", "The app store behind Software, and the installer framework.", "Kedai aplikasi di sebalik Software, dan rangka kerja pemasang.")}
    </div>
    {b("p", "Games in the screenshots of these websites: Zenless Zone Zero &copy; COGNOSPHERE (HoYoverse); Grand Theft Auto V &copy; Rockstar Games and Take-Two Interactive; Roblox &copy; Roblox Corporation; BeamNG.drive &copy; BeamNG GmbH. The screenshots were taken on ChoutesOS only to show these games running on it. ChoutesOS is not affiliated with, endorsed by, or sponsored by the owners of these games.",
           "Permainan dalam tangkapan skrin laman web ini: Zenless Zone Zero &copy; COGNOSPHERE (HoYoverse); Grand Theft Auto V &copy; Rockstar Games dan Take-Two Interactive; Roblox &copy; Roblox Corporation; BeamNG.drive &copy; BeamNG GmbH. Tangkapan skrin diambil pada ChoutesOS hanya untuk menunjukkan permainan ini berjalan padanya. ChoutesOS tidak bergabung dengan, disokong oleh atau ditaja oleh pemilik permainan ini.", 'class="muted center shot-credit" style="margin-top:28px"')}
  </div>
</section>
<section class="section white">
  <div class="wrap">
    <div class="cards two">
      <div class="card reveal">
        <div class="tile">{svg(I["globe"])}</div>
        {b("h3", "Made in Malaysia", "Dibuat di Malaysia")}
        {b("p", "ChoutesOS is developed in Malaysia by one person, Wafiq, with ideas from its community around the world.", "ChoutesOS dibangunkan di Malaysia oleh seorang, Wafiq, dengan idea daripada komunitinya di seluruh dunia.")}
      </div>
      <div class="card reveal">
        <div class="tile">{svg(I["mail"])}</div>
        {b("h3", "Contact", "Hubungi")}
        {b("p", f'Write to <a href="mailto:{EMAIL}">{EMAIL}</a>. For help, the <a href="{DISCORD}">Discord server</a> is the fastest way.', f'Tulis kepada <a href="mailto:{EMAIL}">{EMAIL}</a>. Untuk bantuan, <a href="{DISCORD}">pelayan Discord</a> ialah cara paling pantas.')}
      </div>
      <div class="card reveal">
        <div class="tile">{svg(I["scale"])}</div>
        {b("h3", "Licences", "Lesen")}
        {b("p", "The ChoutesOS packages are licensed under the GNU General Public License, version 3 or later; the artwork has its own licence. Every other component keeps the licence of its authors.",
               "Pakej ChoutesOS dilesenkan di bawah GNU General Public License, versi 3 atau lebih baharu; karya seninya mempunyai lesen sendiri. Setiap komponen lain kekal dengan lesen pengarangnya.")}
      </div>
      <div class="card reveal">
        <div class="tile">{svg(I["lock"])}</div>
        {b("h3", "Package signing key", "Kunci tandatangan pakej")}
        {b("p", "<code>45EE 66CD 70D6 F24F 3188 C04B 9E96 425D 7F3A 3F8A</code>", "<code>45EE 66CD 70D6 F24F 3188 C04B 9E96 425D 7F3A 3F8A</code>")}
      </div>
    </div>
  </div>
</section>"""
page(OUT, "about.html", "About", "Perihal", "What ChoutesOS is, who makes it and why, the team, its history, and who it thanks.", about)

# ================================================================================================
# Donate
# ================================================================================================
import json as _json, html as _html
esc = lambda v: _html.escape(str(v), quote=True)
_sup_file = HERE / "supporters.json"
SUPPORTERS = _json.loads(_sup_file.read_text(encoding="utf-8")) if _sup_file.exists() else []
def _supporter(x):
    plat = {"patreon": "Patreon", "sociabuzz": "Sociabuzz", "github": "GitHub Sponsors"}.get(x.get("via", ""), "")
    ini = "".join(w[0] for w in str(x.get("name", "?")).split()[:2]).upper() or "?"
    hue = sum(map(ord, x.get("name", ""))) * 47 % 360
    return (f'<div class="sup reveal"><span class="sup-av" style="--h:{hue}">{esc(ini)}</span><div><strong>{esc(x.get("name", ""))}</strong>'
            f'<span class="muted">{esc(plat)}{" · " + esc(x["since"]) if x.get("since") else ""}</span></div></div>')
_sups = "".join(_supporter(x) for x in SUPPORTERS)
PATREON_MARK = "M15.4 3.5a5.6 5.6 0 100 11.2 5.6 5.6 0 000-11.2zM3.5 3.5h3.3v17H3.5z"
donate = f"""<section class="page-head donate-hero">
  {mesh()}<div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap donate-hero-in">
    <div>
      {b("span", "Donate", "Derma", 'class="eyebrow"')}
      {b("h1", "Keep ChoutesOS going", "Teruskan ChoutesOS")}
      {b("p", "ChoutesOS is free and stays free: no advertising, no data sold, no fee. It is made by one person, in the time that donations make possible. Every gift, large or small, goes into new versions, fixes, and testing on more computers.",
             "ChoutesOS percuma dan kekal percuma: tiada iklan, tiada data dijual, tiada bayaran. Ia dibuat oleh seorang, dalam masa yang dimungkinkan oleh derma. Setiap pemberian, besar atau kecil, digunakan untuk versi baharu, pembaikan dan ujian pada lebih banyak komputer.", 'class="lead"')}
      <div class="btn-row"><a class="btn btn-light btn-big" href="{PATREON}" target="_blank" rel="noopener">{svg(I["heart"])}{t("Monthly on Patreon", "Bulanan di Patreon")}</a>
        <a class="btn btn-glass btn-big" href="{DONATE_EXT}" target="_blank" rel="noopener">{svg(I["sparkle"])}{t("Once on Sociabuzz", "Sekali di Sociabuzz")}</a></div>
    </div>
    <div class="donate-art" aria-hidden="true"><img src="assets/img/mascot-celebrate.svg" alt="" width="240" height="240"><span class="d-heart h1">{svg(I["heart"])}</span><span class="d-heart h2">{svg(I["heart"])}</span><span class="d-heart h3">{svg(I["heart"])}</span></div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head reveal">{b("h2", "Two ways to give", "Dua cara untuk memberi")}{b("p", "Choose what suits you. Both are safe payment websites; ChoutesOS never sees your card.", "Pilih yang sesuai untuk anda. Kedua-duanya laman pembayaran yang selamat; ChoutesOS tidak pernah melihat kad anda.")}</div>
    <div class="give">
      <a class="give-card patreon reveal" href="{PATREON}" target="_blank" rel="noopener">
        <span class="give-top"><span class="give-ico">{svg(I["heart"])}</span><span class="give-tag">{t("Every month", "Setiap bulan")}</span></span>
        {b("h3", "Patreon", "Patreon")}
        {b("p", "Become a member and give the same amount every month. The steadiest help: it lets me plan the next versions. You can stop at any time on Patreon.", "Jadi ahli dan beri jumlah yang sama setiap bulan. Bantuan paling stabil: ia membolehkan saya merancang versi seterusnya. Anda boleh berhenti bila-bila masa di Patreon.")}
        <span class="give-go">{t("Join on Patreon", "Sertai di Patreon")}{svg(I["arrow"])}</span>
      </a>
      <a class="give-card sociabuzz reveal" href="{DONATE_EXT}" target="_blank" rel="noopener">
        <span class="give-top"><span class="give-ico">{svg(I["sparkle"])}</span><span class="give-tag">{t("Once", "Sekali")}</span></span>
        {b("h3", "Sociabuzz", "Sociabuzz")}
        {b("p", "Give once, any amount, with a message if you like. The payment methods depend on your country and are shown by Sociabuzz.", "Beri sekali, berapa sahaja, dengan mesej jika mahu. Kaedah pembayaran bergantung pada negara anda dan ditunjukkan oleh Sociabuzz.")}
        <span class="give-go">{t("Donate on Sociabuzz", "Derma di Sociabuzz")}{svg(I["arrow"])}</span>
      </a>
    </div>
  </div>
</section>
<section class="section white">
  <div class="wrap">
    <div class="section-head reveal">{b("h2", "What your gift does", "Apa yang dilakukan oleh pemberian anda")}</div>
    <div class="cards four">
      {card("bolt", "More time for development", "Lebih masa untuk pembangunan", "New features, fixes, and faster answers to problem reports.", "Ciri baharu, pembaikan dan jawapan lebih pantas kepada laporan masalah.")}
      {card("chip", "Testing on more hardware", "Ujian pada lebih banyak perkakasan", "Graphics cards, laptops, and controllers that I cannot test today.", "Kad grafik, komputer riba dan pengawal yang belum dapat saya uji hari ini.")}
      {card("globe", "The domain and the websites", "Domain dan laman web", "choutes.com, the Help Center, the news, and the mirror of the packages.", "choutes.com, Pusat Bantuan, berita dan cermin pakej.")}
      {card("users", "Help for everyone", "Bantuan untuk semua", "Answers on Discord, guides, and translations, free for every user.", "Jawapan di Discord, panduan dan terjemahan, percuma untuk setiap pengguna.")}
    </div>
  </div>
</section>
<section class="section" id="supporters">
  <div class="wrap">
    <div class="section-head reveal">{b("span", "Thank you", "Terima kasih", 'class="eyebrow"')}{b("h2", "Supporters", "Penyokong")}
      {b("p", "People who support ChoutesOS and agreed to be named here. Want your name here, or want it removed? Say so in the message of your donation or on Discord.", "Orang yang menyokong ChoutesOS dan bersetuju untuk dinamakan di sini. Mahu nama anda di sini, atau mahu ia dibuang? Beritahu dalam mesej derma anda atau di Discord.")}</div>
    {f'<div class="sups">{_sups}</div>' if _sups else '<div class="sups-empty reveal"><img src="assets/img/mascot-wave.svg" alt="" width="96" height="96">' + b("h3", "Your name could be the first one here", "Nama anda boleh menjadi yang pertama di sini") + b("p", "Every supporter who agrees is thanked by name on this page.", "Setiap penyokong yang bersetuju akan diucapkan terima kasih dengan namanya di halaman ini.") + '</div>'}
  </div>
</section>
<section class="section white">
  <div class="wrap narrow">
    <div class="section-head reveal">{b("h2", "Questions", "Soalan")}</div>
    <div class="faq">
      <details class="faq-item reveal"><summary>{t("Do donors get anything extra?", "Adakah penderma mendapat sesuatu yang lebih?")}{svg(I["chev"])}</summary>{b("p", "No. Donations are voluntary gifts: they do not buy a product, a service, or priority support, and ChoutesOS stays the same for everyone.", "Tidak. Derma ialah pemberian sukarela: ia tidak membeli produk, perkhidmatan atau sokongan keutamaan, dan ChoutesOS kekal sama untuk semua.")}</details>
      <details class="faq-item reveal"><summary>{t("Who handles the payment?", "Siapa yang mengendalikan pembayaran?")}{svg(I["chev"])}</summary>{b("p", "Patreon and Sociabuzz, under their own terms and privacy policies. ChoutesOS only receives the gift and, if you write one, your message.", "Patreon dan Sociabuzz, di bawah terma dan dasar privasi mereka sendiri. ChoutesOS hanya menerima pemberian dan, jika anda menulisnya, mesej anda.")}</details>
      <details class="faq-item reveal"><summary>{t("Can I stop a monthly donation?", "Bolehkah saya menghentikan derma bulanan?")}{svg(I["chev"])}</summary>{b("p", "Yes, at any time in your Patreon account.", "Ya, bila-bila masa dalam akaun Patreon anda.")}</details>
      <details class="faq-item reveal"><summary>{t("I cannot donate. How else can I help?", "Saya tidak boleh menderma. Bagaimana lagi saya boleh membantu?")}{svg(I["chev"])}</summary>{b("p", f'Tell your friends about ChoutesOS, help other users on the <a href="{DISCORD}">Discord server</a>, report problems so they can be fixed, and <a href="{SF_REVIEWS}">write a review on SourceForge</a>.', f'Beritahu rakan anda tentang ChoutesOS, bantu pengguna lain di <a href="{DISCORD}">pelayan Discord</a>, laporkan masalah supaya ia boleh dibaiki, dan <a href="{SF_REVIEWS}">tulis ulasan di SourceForge</a>.')}</details>
    </div>
  </div>
</section>"""
page(OUT, "donate.html", "Donate", "Derma", "Support ChoutesOS on Patreon or Sociabuzz. It is free and stays free for everyone.", donate)

# ================================================================================================
# Services: what ChoutesOS and its websites run on (with the real logos of the services)
# ================================================================================================
_LOGO = _json.loads((HERE / "services" / "logos.json").read_text(encoding="utf-8"))


# The logos that one colour cannot show (pack 264h): the logo files of the services themselves,
# copied to assets/img/services/. Google Drive: the logo of Google Workspace since 2026 (four colours);
# Sociabuzz: its own logo; ODRS: the GNOME logo, as on odrs.gnome.org (the service of the GNOME project).
# Gofile and MEGA (pack 264k): the same icons as on the download page, the ones of gofile.io and mega.nz.
_LOGO["gnome"] = "M19.703 0c-4.99 0-5.927 7.111-3.12 7.111 2.81 0 8.113-7.111 3.12-7.111M11.99.872q-.119-.001-.25.016c-2.811.364-1.82 5.25-.324 5.34 1.449.09 3.032-5.347.574-5.356M7.123 2.803a1.4 1.4 0 0 0-.488.114c-2.259.933-.344 4.776.921 4.519 1.168-.24 1.319-4.671-.433-4.632Zm-3.6 3.016a1.05 1.05 0 0 0-.634.215c-1.807 1.248.607 4.269 1.671 3.799.93-.41.338-3.967-1.037-4.014m10.032 2.309c-3.835.033-8.716 1.978-9.567 5.784C3.044 18.14 7.875 24 12.915 24c2.48 0 5.34-2.24 5.875-5.077.409-2.163-4.81-1.295-4.623.137.225 1.715-1.258 2.561-2.711 1.454-4.623-3.52 7.658-5.276 6.847-10.086-.263-1.56-2.29-2.322-4.748-2.301Z"


_LOGO["mega"] = "M12 0C5.372 0 0 5.372 0 12s5.372 12 12 12 12-5.372 12-12S18.628 0 12 0zm6.23 16.244a.371.371 0 0 1-.373.372H16.29a.371.371 0 0 1-.372-.372v-4.828c0-.04-.046-.06-.08-.033l-3.32 3.32a.742.742 0 0 1-1.043 0l-3.32-3.32c-.027-.027-.08-.007-.08.033v4.828a.371.371 0 0 1-.372.372H6.136a.371.371 0 0 1-.372-.372V7.757c0-.206.166-.372.372-.372h1.076a.75.75 0 0 1 .525.22l4.13 4.13a.18.18 0 0 0 .26 0l4.13-4.13c.14-.14.325-.22.525-.22h1.075c.206 0 .372.166.372.372z"


def _svc_file(key):
    for ext in ("svg", "png", "webp", "ico"):
        f = HERE / "services" / f"{key}.{ext}"
        if f.is_file():
            d = OUT / "assets" / "img" / "services"
            d.mkdir(parents=True, exist_ok=True)
            _sh0.copyfile(f, d / f.name)
            return f.name
    return None


def _svc(key, name, color, url, en, ms):
    f = _svc_file(key)
    if f:
        mark = f'<img src="assets/img/services/{f}?v={ASSET_V}" width="30" height="30" alt="{name}">'
    elif key in _LOGO:
        mark = f'<svg viewBox="0 0 24 24" role="img" aria-label="{name}"><path d="{_LOGO[key]}" fill="{color}"/></svg>'
    else:
        mark = f'<span class="svc-letter" style="background:{color}" aria-hidden="true">{name[0]}</span>'
    return (f'<a class="svc reveal" href="{url}" target="_blank" rel="noopener"><span class="svc-logo">{mark}</span>'
            f'<span class="svc-body"><strong>{name}</strong>' + b("span", en, ms, 'class="svc-what"') + '</span></a>')


SERVICES = [
    ("Websites and downloads", "Laman web dan muat turun", [
        ("cloudflare", "Cloudflare", "#F38020", "https://www.cloudflare.com/", "Pages for choutes.com and help.choutes.com; Workers and R2 for packages.choutes.com, the package mirror, and for the pictures of the news; DNS and protection.", "Pages untuk choutes.com dan help.choutes.com; Workers dan R2 untuk packages.choutes.com, cermin pakej, dan untuk gambar berita; DNS dan perlindungan."),
        ("cloudflareworkers", "Cloudflare Workers", "#F38020", "https://workers.cloudflare.com/", "blog.choutes.com with D1, Turnstile against robots, and Workers AI for the translation of comments.", "blog.choutes.com dengan D1, Turnstile terhadap robot, dan Workers AI untuk terjemahan komen."),
        ("github", "GitHub", "currentColor", "https://github.com/ChoutesOS", "The source code, the releases, bug reports, and the fallback of the package repository.", "Kod sumber, keluaran, laporan pepijat, dan sandaran repositori pakej."),
        ("sourceforge", "SourceForge", "#FF6600", "https://sourceforge.net/projects/choutes-project/", "The main download server of the installation image.", "Pelayan muat turun utama imej pemasangan."),
        ("mediafire", "MediaFire", "#1299F3", "https://www.mediafire.com/", "A download server of the installation image.", "Pelayan muat turun imej pemasangan."),
        ("googledrive", "Google Drive", "#4285F4", "https://drive.google.com/", "A download server of the installation image.", "Pelayan muat turun imej pemasangan."),
        ("gofile", "Gofile", "#2563EB", "https://gofile.io/", "A download server of the installation image.", "Pelayan muat turun imej pemasangan."),
        ("mega", "MEGA", "#D9272E", "https://mega.io/", "A download server of the installation image.", "Pelayan muat turun imej pemasangan."),
        ("haveibeenpwned", "Have I Been Pwned", "currentColor", "https://haveibeenpwned.com/Passwords", "Pwned Passwords: new passwords of the news are checked against leaked ones (only 5 characters of a hash leave the website).", "Pwned Passwords: kata laluan baharu berita disemak dengan kata laluan yang bocor (hanya 5 aksara hash meninggalkan laman web)."),
    ]),
    ("The system", "Sistem", [
        ("archlinux", "Arch Linux", "#1793D1", "https://archlinux.org/", "The base of ChoutesOS and most of its packages, from one tested date (with the Arch Linux Archive).", "Asas ChoutesOS dan kebanyakan pakejnya, dari satu tarikh yang diuji (dengan Arch Linux Archive)."),
        ("kde", "KDE Plasma", "#1D99F3", "https://kde.org/plasma-desktop/", "The desktop, version 6.8.2, with the look and tools of ChoutesOS.", "Desktop, versi 6.8.2, dengan rupa dan alat ChoutesOS."),
        ("flathub", "Flathub", "currentColor", "https://flathub.org/", "Most applications in Software.", "Kebanyakan aplikasi dalam Software."),
        ("flatpark", "FlatPark", "#3584E4", "https://flatpark.org/", "More applications in Software, next to Flathub; it can be turned off in the settings of Software.", "Lebih banyak aplikasi dalam Software, di sebelah Flathub; ia boleh dimatikan dalam tetapan Software."),
        ("archlinux", "AUR", "#1793D1", "https://aur.archlinux.org/", "Packages of the community, built on your computer by Software.", "Pakej komuniti, dibina pada komputer anda oleh Software."),
        ("gnome", "Open Desktop Ratings Service", "currentColor", "https://odrs.gnome.org/", "Ratings and reviews of applications in Software (no data about your computer).", "Penilaian dan ulasan aplikasi dalam Software (tiada data tentang komputer anda)."),
    ]),
    ("Community and donations", "Komuniti dan derma", [
        ("discord", "Discord", "#5865F2", DISCORD, "The ChoutesOS server: help, bug reports, and news.", "Pelayan ChoutesOS: bantuan, laporan pepijat dan berita."),
        ("patreon", "Patreon", "currentColor", PATREON, "Monthly donations.", "Derma bulanan."),
        ("sociabuzz", "Sociabuzz", "#16A34A", DONATE_EXT, "One-time donations.", "Derma sekali."),
    ]),
]
_svc_html = "".join(f'<section class="svc-group">{b("h2", en, ms)}<div class="svc-grid">{"".join(_svc(*x) for x in items)}</div></section>'
                    for en, ms, items in SERVICES)
services = page_head(("Services", "Perkhidmatan"), ("What ChoutesOS runs on", "Apa yang digunakan oleh ChoutesOS"),
                     ("The services behind the system, the websites, the downloads, and the community. ChoutesOS is not affiliated with them; the names and logos are trademarks of their owners.",
                      "Perkhidmatan di sebalik sistem, laman web, muat turun dan komuniti. ChoutesOS tidak bergabung dengan mereka; nama dan logo ialah tanda dagangan pemiliknya.")) + f"""
<section class="section"><div class="wrap svc-wrap">{_svc_html}
{b("p", 'No telemetry and no advertising: none of these services gets data about your computer from ChoutesOS. Details are in the <a href="privacy.html">Privacy Policy</a>.', 'Tiada telemetri dan tiada iklan: tiada perkhidmatan ini mendapat data tentang komputer anda daripada ChoutesOS. Butiran ada dalam <a href="privacy.html">Dasar Privasi</a>.', 'class="svc-note"')}
</div></section>"""
page(OUT, "services.html", "Services", "Perkhidmatan", "The services that ChoutesOS and its websites run on: Cloudflare, GitHub, SourceForge, Arch Linux, KDE, Flathub, Discord, and more.", services)

# ================================================================================================
# Press kit
# ================================================================================================
import shutil as _sh, zipfile as _zf
_adir = OUT / "assets" / "img" / "apps"
_adir.mkdir(parents=True, exist_ok=True)
for _f in sorted((HERE / "apps").iterdir()):
    _sh.copy(_f, _adir / _f.name)
_pdir = OUT / "assets" / "press"
_pdir.mkdir(parents=True, exist_ok=True)
for _f in sorted((HERE / "press").iterdir()):
    _sh.copy(_f, _pdir / _f.name)
MARKS = [
    ("choutesos-icon", "Icon", "Ikon", "The full-colour icon, on light or dark backgrounds", "Ikon berwarna penuh, untuk latar cerah atau gelap", "light"),
    ("choutesos-avatar", "Round logo", "Logo bulat", "For profile pictures on social media", "Untuk gambar profil di media sosial", "light"),
    ("choutesos-avatar-square", "Profile picture", "Gambar profil", "Square, for profiles that crop to a circle", "Segi empat, untuk profil yang dipotong bulat", "light"),
    ("choutesos-icon-white", "Icon White", "Ikon Putih", "One colour, on dark or coloured backgrounds", "Satu warna, untuk latar gelap atau berwarna", "dark"),
    ("choutesos-icon-black", "Icon Black", "Ikon Hitam", "One colour, on light backgrounds and in print", "Satu warna, untuk latar cerah dan cetakan", "light"),
    ("choutesos-mark-white", "Mark White", "Tanda Putih", "The mark alone, one colour, on dark backgrounds", "Tanda sahaja, satu warna, untuk latar gelap", "dark"),
    ("choutesos-mark-black", "Mark Black", "Tanda Hitam", "The mark alone, one colour, on light backgrounds", "Tanda sahaja, satu warna, untuk latar cerah", "light"),
    ("choutesos-lockup-dark", "Logo Dark", "Logo Gelap", "The icon and the name, on light backgrounds", "Ikon dan nama, untuk latar cerah", "light"),
    ("choutesos-lockup-white", "Logo White", "Logo Putih", "The icon and the name, on dark backgrounds", "Ikon dan nama, untuk latar gelap", "dark"),
    ("choutesos-lockup-black", "Logo Black", "Logo Hitam", "One colour, on light backgrounds and in print", "Satu warna, untuk latar cerah dan cetakan", "light"),
    ("choutesos-lockup-mono-white", "Logo one colour, white", "Logo satu warna, putih", "One colour, on dark backgrounds", "Satu warna, untuk latar gelap", "dark"),
    ("choutesos-banner", "Banner", "Sepanduk", "1260 × 500, for the header of a profile", "1260 × 500, untuk pengepala profil", "light"),
]
MASCOTS = [
    ("mascot-stand", "svg", "Standing", "Berdiri"), ("mascot-wave", "svg", "Hello", "Helo"), ("mascot-celebrate", "svg", "Celebrating", "Meraikan"),
    ("mascot-explorer", "svg", "Exploring", "Meneroka"), ("mascot-hello", "png", "Waving", "Melambai"), ("mascot-coder", "png", "Coding", "Mengekod"),
    ("mascot-gamer", "png", "Gaming", "Bermain"), ("mascot-reader", "png", "Reading", "Membaca"), ("mascot-party", "png", "Party", "Parti"),
    ("mascot-presents", "png", "Presenting", "Membentang"), ("mascot-guide", "png", "Showing the way", "Menunjuk jalan"), ("mascot-guard", "png", "Keeping safe", "Menjaga keselamatan"),
    ("mascot-repair", "png", "Repairing", "Membaiki"), ("mascot-delivery", "png", "Delivering", "Menghantar"), ("mascot-explorer", "png", "Searching", "Mencari"),
    ("mascot-oops", "png", "Oops", "Alamak"), ("mascot-sleepy", "png", "Resting", "Berehat"),
]
PATTERNS = [("choutes-pattern-dots", "Dots", "Titik", "Violet dots on Night"), ("choutes-pattern-rings", "Rings", "Cincin", "The dots of the C, in rings"),
            ("choutes-pattern-mesh", "Glow", "Cahaya", "The colours of the logo, blended")]
_mdir = OUT / "assets" / "press" / "mascots"
_mdir.mkdir(parents=True, exist_ok=True)
for _f in sorted((HERE / "mascots").iterdir()):
    _sh.copy(_f, _mdir / _f.name)
for _n in ("mascot-stand", "mascot-wave", "mascot-celebrate", "mascot-explorer"):
    _sh.copy(OUT / "assets" / "img" / f"{_n}.svg", _mdir / f"{_n}.svg")
with _zf.ZipFile(_pdir / "choutesos-press-kit.zip", "w", _zf.ZIP_DEFLATED) as _z:
    for _n, *_ in MARKS:
        _z.write(_pdir / f"{_n}.svg", f"logos/{_n}.svg")
        _z.write(_pdir / f"{_n}.png", f"logos/{_n}.png")
    for _n, *_ in PATTERNS:
        _z.write(_pdir / f"{_n}.svg", f"patterns/{_n}.svg")
        _z.write(_pdir / f"{_n}.png", f"patterns/{_n}.png")
    for _n, _k, *_ in MASCOTS:
        _z.write(_mdir / f"{_n}.{_k}", f"mascots/{_n}{'-scene' if _k == 'png' and _n == 'mascot-explorer' else ''}.{_k}")
    _z.writestr("README.txt", """ChoutesOS press kit

logos/      the ChoutesOS logo (logo v9 and the round logo), in SVG (vector) and PNG
mascots/    the stick figure of ChoutesOS (SVG and PNG)
patterns/   backgrounds in the colours of ChoutesOS (SVG and PNG)

Colours: Indigo #4A2AD8, Violet #6A2DEB, Orchid #B05AEA, Lilac #CDB0FF, Night #120B45

ChoutesOS is developed and maintained by Wafiq in Malaysia. The rules for using the name, the logo,
and the stick figure are in the Terms of Use: https://choutes.com/terms.html#trademarks
""")
# Fixed times in the ZIP: the same files make the same ZIP (no new commit when nothing changed).
import os as _os
_zp = _pdir / "choutesos-press-kit.zip"
_tmp = _pdir / "choutesos-press-kit.tmp"
with _zf.ZipFile(_zp) as _src, _zf.ZipFile(_tmp, "w", _zf.ZIP_DEFLATED) as _dst:
    for _i in _src.infolist():
        _j = _zf.ZipInfo(_i.filename, (2026, 1, 1, 0, 0, 0)); _j.compress_type = _zf.ZIP_DEFLATED; _j.external_attr = 0o644 << 16
        _dst.writestr(_j, _src.read(_i.filename))
_os.replace(_tmp, _zp)

def _mark(n, en, ms, uen, ums, bg):
    return f"""<article class="mark reveal{' wide' if ('lockup' in n or 'banner' in n) else ''}">
  <div class="mark-art {bg}"><img src="assets/press/{n}.svg" alt="{en}" loading="lazy"></div>
  <div class="mark-body">{b("h3", en, ms)}{b("p", uen, ums)}
    <div class="mark-dl"><a class="btn btn-small btn-glass" href="assets/press/{n}.svg" download>{svg(I["download"])}SVG</a><a class="btn btn-small btn-glass" href="assets/press/{n}.png" download>{svg(I["download"])}PNG</a></div>
  </div>
</article>"""


def _mascot(n, kind, en, ms):
    src = f"assets/press/mascots/{n}.svg" if kind == "svg" else f"assets/press/mascots/{n}-480.webp"
    dl = f"assets/press/mascots/{n}.{kind}"
    return f"""<figure class="mascot-card reveal"><div class="mascot-art"><img src="{src}" alt="{en}" loading="lazy" width="240" height="240"></div>
  <figcaption>{t(en, ms)}<a class="btn btn-small btn-glass" href="{dl}" download>{svg(I["download"])}{kind.upper()}</a></figcaption></figure>"""

COLOURS = [("Violet", "#6A2DEB"), ("Indigo", "#4A2AD8"), ("Orchid", "#B05AEA"), ("Lilac", "#CDB0FF"), ("Night", "#120B45")]
SUPPORT = [("Lavender", "#C4B5FD"), ("Gold", "#FBBF24"), ("Mint", "#10B981"), ("Sky", "#3B82F6"), ("Ink", "#0C0C14"), ("Paper", "#F7F7FA")]
_sw = lambda nm, hx: f'<button type="button" class="swatch reveal" data-copy="{hx}" title="Copy {hx}"><span class="chip" style="background:{hx}"></span><strong>{nm}</strong><code>{hx}</code></button>'
press = page_head(("Press kit", "Kit media"), ("Brand assets", "Aset jenama"),
                  ("The logos, colours, mascots, and patterns of ChoutesOS, for articles, videos, and community posts.",
                   "Logo, warna, maskot dan corak ChoutesOS, untuk artikel, video dan hantaran komuniti."),
                  f'<div class="btn-row"><a class="btn btn-light btn-big" href="assets/press/choutesos-press-kit.zip" download>{svg(I["download"])}{t("Download everything (ZIP)", "Muat turun semua (ZIP)")}</a>'
                  f'<a class="btn btn-glass btn-big" href="#mascots">{t("The mascots", "Maskot")}</a></div>') + f"""
<section class="section" id="marks">
  <div class="wrap">
    <div class="section-head reveal">
      {b("h2", "Brand marks", "Tanda jenama")}
      {b("p", "Every mark in vector (SVG) and raster (PNG) formats.", "Setiap tanda dalam format vektor (SVG) dan raster (PNG).")}
    </div>
    <div class="marks">{"".join(_mark(*m) for m in MARKS)}</div>
  </div>
</section>
<section class="section white" id="colours">
  <div class="wrap">
    <div class="section-head reveal">
      {b("h2", "Colours", "Warna")}
      {b("p", "The violet of the logo, with the colours around it. Click a colour to copy it.", "Ungu logo, bersama warna-warna di sekelilingnya. Klik warna untuk menyalinnya.")}
    </div>
    <div class="brand-gradient reveal"><span>{t("The gradient of the logo", "Gradien logo")}</span><code>#4A2AD8 → #6A2DEB → #B05AEA</code></div>
    {b("h3", "Core colours", "Warna teras", 'class="swatch-title reveal"')}
    <div class="swatches">{"".join(_sw(nm, hx) for nm, hx in COLOURS)}</div>
    {b("h3", "Supporting colours", "Warna sokongan", 'class="swatch-title reveal"')}
    <div class="swatches six">{"".join(_sw(nm, hx) for nm, hx in SUPPORT)}</div>
  </div>
</section>
<section class="section" id="mascots">
  <div class="wrap">
    <div class="section-head reveal">
      {b("h2", "Mascots", "Maskot")}
      {b("p", "The stick figure of ChoutesOS, for every moment.", "Watak orang lidi ChoutesOS, untuk setiap saat.")}
    </div>
    <div class="mascots">{"".join(_mascot(*m) for m in MASCOTS)}</div>
  </div>
</section>
<section class="section white" id="patterns">
  <div class="wrap">
    <div class="section-head reveal">
      {b("h2", "Patterns", "Corak")}
      {b("p", "Backgrounds in the colours of ChoutesOS, for thumbnails, slides, and banners.", "Latar dalam warna ChoutesOS, untuk gambar kecil, slaid dan sepanduk.")}
    </div>
    <div class="patterns">{"".join(f'<figure class="pattern reveal"><img src="assets/press/{n}.svg" alt="{en}" loading="lazy"><figcaption><strong>{t(en, ms)}</strong><span class="muted">{d}</span><span class="mark-dl"><a class="btn btn-small btn-glass" href="assets/press/{n}.svg" download>{svg(I["download"])}SVG</a><a class="btn btn-small btn-glass" href="assets/press/{n}.png" download>{svg(I["download"])}PNG</a></span></figcaption></figure>' for n, en, ms, d in PATTERNS)}</div>
    {b("p", 'The name, the logo, and the stick figure are trademarks of ChoutesOS: the rules for using them are in the <a href="terms.html#trademarks">Terms of Use</a>.',
           'Nama, logo dan watak orang lidi ialah tanda dagangan ChoutesOS: peraturan penggunaannya ada dalam <a href="terms.html#trademarks">Terma Penggunaan</a>.', 'class="muted center" style="margin-top:28px"')}
  </div>
</section>"""
page(OUT, "press.html", "Press Kit", "Kit Media",
     "The logos, colours, mascots, and patterns of ChoutesOS.", press)

# ================================================================================================
# Legal pages (texts in legal6.py)
# ================================================================================================
exec(compile((HERE / "legal6.py").read_text(encoding="utf-8"), str(HERE / "legal6.py"), "exec"))
for name, title_en, title_ms, desc, lead_en, lead_ms, sections in LEGAL:
    toc = "".join(f'<li><a href="#{a}">{t(en, ms)}</a></li>' for a, en, ms, _, _ in sections)
    body = "".join(f'<h2 id="{a}">{t(en, ms)}</h2><div lang="en">{ben}</div><div lang="ms">{bms}</div>' for a, en, ms, ben, bms in sections)
    meta = f'<div class="doc-meta">{svg(I["notes"])}{t("Effective " + LEGAL_DATE_EN, "Berkuat kuasa " + LEGAL_DATE_MS)}</div>'
    html = page_head(None, (title_en, title_ms), (lead_en, lead_ms), meta) + f"""
<section class="section">
  <div class="wrap">
    <article class="doc">
      <p class="notice-zh" lang="zh">本页面的法律文本提供英文和马来文版本，以英文版本为准。下方显示的是英文版本。</p>
      <nav class="toc" aria-label="Contents">{b("h2", "Contents", "Kandungan")}<ol>{toc}</ol></nav>
      {body}
    </article>
  </div>
</section>"""
    page(OUT, name, title_en, title_ms, desc, html)

# ================================================================================================
# 404
# ================================================================================================
nf = f"""<section class="page-head center" style="min-height: 80svh; display:flex; align-items:center">
  {mesh()}<div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    <img class="wave-in" src="assets/img/mascot-stand.svg" alt="" width="80" height="120" style="margin: 0 auto 18px">
    {b("h1", "This page does not exist", "Halaman ini tidak wujud")}
    {b("p", "It may have moved, or the address has a typo.", "Ia mungkin telah dipindahkan, atau alamatnya salah ejaan.", 'class="lead"')}
    <div class="btn-row" style="justify-content:center"><a class="btn btn-light" href="/">{t("Go to the home page", "Pergi ke laman utama")}</a><a class="btn btn-glass" href="{HELP}">{t("Help Center", "Pusat Bantuan")}</a></div>
  </div>
</section>"""
page(OUT, "404.html", "Page not found", "Halaman tidak ditemui", "This page does not exist.", nf, noindex=True)


# ================================================================================================
# Screenshots (pack 302)
# ================================================================================================
SHOTS = [('desktop', [('desktop', 'The desktop, dark', 'Desktop, gelap', '桌面（深色）'), ('desktop-light', 'The desktop, light', 'Desktop, cerah', '桌面（浅色）'), ('welcome', 'Welcome', 'Welcome', 'Welcome'), ('setup-usage', 'The first start: gaming, daily use, or both', 'Permulaan pertama: permainan, harian atau kedua-duanya', '首次启动：游戏、日常或两者')]), ('apps', [('software', 'Software: applications and updates', 'Software: aplikasi dan kemas kini', 'Software：应用和更新'), ('software-updates', 'Updates in Software', 'Kemas kini dalam Software', 'Software 中的更新'), ('drivers', 'Drivers', 'Drivers', 'Drivers'), ('restore', 'Restore Points', 'Restore Points', 'Restore Points'), ('windows', 'Windows App Support', 'Windows App Support', 'Windows App Support')]), ('games', [('game-1', 'A game running on ChoutesOS', 'Permainan berjalan pada ChoutesOS', '在 ChoutesOS 上运行的游戏'), ('game-roblox', 'Roblox with Sober', 'Roblox dengan Sober', '使用 Sober 运行 Roblox')]), ('install', [('installer', 'The installer', 'Pemasang', '安装程序'), ('installer-kernel', 'The kernel page of the installer', 'Halaman kernel pemasang', '安装程序的内核页面'), ('boot-menu', 'The boot menu', 'Menu but', '启动菜单')])]
TABS = {'desktop': ('Desktop', 'Desktop'), 'apps': ('Applications', 'Aplikasi'), 'games': ('Games', 'Permainan'), 'install': ('Installation', 'Pemasangan')}

def _shots():
    radios, labels, panels = [], [], []
    for i, (key, items) in enumerate(SHOTS):
        if not any((ASSETS_IMG / f"{name}.webp").exists() for name, *_ in items):
            continue
        checked = " checked" if not radios else ""
        radios.append(f'<input type="radio" name="shot-tab" id="tab-{key}" class="tab-radio"{checked}>')
        labels.append(f'<label for="tab-{key}" class="tab-label">{t(*TABS[key])}</label>')
        cells = "".join(
            f'<figure class="sg-item"><a href="assets/img/{name}.webp" target="_blank" rel="noopener">'
            f'<img src="assets/img/{name}-800.webp" width="800" height="409" alt="{en}" loading="lazy"></a>'
            f'<figcaption>{t(en, ms)}</figcaption></figure>'
            for name, en, ms, _ in items if (ASSETS_IMG / f"{name}.webp").exists())
        panels.append(f'<div class="sg-panel" data-tab="{key}">{cells}</div>')
    return f'<div class="shot-gallery">{"".join(radios)}<div class="tab-bar" role="tablist">{"".join(labels)}</div>{"".join(panels)}</div>'


screens = page_head(None, ("Screenshots", "Tangkapan skrin"),
                    ("ChoutesOS as it is today, taken on real computers. Click a picture to see it in full size.",
                     "ChoutesOS seperti hari ini, diambil pada komputer sebenar. Klik gambar untuk melihat saiz penuh."), center=True) + f"""
<section class="section">
  <div class="wrap">{_shots()}</div>
</section>"""
page(OUT, "screenshots.html", "Screenshots", "Tangkapan skrin", "Screenshots of ChoutesOS: the desktop, the applications, games, and the installation.", screens)

# ---- files for search engines and Cloudflare ----
pages = ["", "features.html", "screenshots.html", "download.html", "community.html", "about.html", "donate.html", "press.html", "services.html", "terms.html", "privacy.html", "cookies.html"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                 + "".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{'2026-11-28' if p in ('', 'features.html', 'download.html', 'whats-new.html', 'press.html') else '2026-11-14'}</lastmod></url>\n" for p in pages) + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
# ---- _worker.js: the link check (/api/link) and the pages ----
LINKS = [REL["download"]] + [x["url"] for x in REL["servers"]]
OPEN = [True] + [bool(x.get("open", True)) for x in REL["servers"]]
(OUT / "_worker.js").write_text("""// choutes.com (Cloudflare Pages): the pages, and /api/link, which checks a download link before the
// download starts. The browser cannot read the answer of another website, so this worker asks the
// download host and tells the page whether the link works. Only the links of the download page
// are checked (LINKS); nothing about the visitor is sent to the host.
const LINKS = """ + json.dumps(LINKS) + """;
// Which of the LINKS may be used now: SourceForge only. A closed server is refused here, whatever the page asks.
const OPEN = """ + json.dumps(OPEN) + """;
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
""", encoding="utf-8")
(OUT / "_headers").write_text("""/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()
/*.html
  Cache-Control: no-cache
/
  Cache-Control: no-cache
/assets/*
  Cache-Control: public, max-age=604800
""", encoding="utf-8")
print(f"choutes.com written to {OUT}")


# ---- the frame of blog.choutes.com (the Worker choutes-blog puts each page into it) ----
set_site("blog")
page(OUT, "blog-shell.html", "@@TITLE@@", "@@TITLE_MS@@", "@@DESC@@", "@@BODY@@", current="news", canonical=BLOG + "@@PATH@@")
set_site("main")
_shell = OUT / "blog-shell.html"
_s = _shell.read_text(encoding="utf-8")
_s = re.sub(r'(href|src)="(assets/)', r'\1="/\2', _s)
_s = _s.replace('href="./"', 'href="/"')
for _bad in re.findall(r'(?:href|src)="(?!/|https?:|mailto:|#)[^"]*"', _s):
    sys.exit(f"pages6: blog-shell.html has a relative address: {_bad}")
_shell.write_text(_s, encoding="utf-8")
