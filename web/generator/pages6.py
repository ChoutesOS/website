#!/usr/bin/env python3
"""Builds choutes.com (design of 2026.11.14, second edition): pages6.py [OUT].
The assets (CSS, JavaScript, fonts, pictures) are kept in OUT/assets; this writes the pages."""
import json
import shutil as _sh0
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
exec(compile((HERE / "common6.py").read_text(encoding="utf-8"), str(HERE / "common6.py"), "exec"))
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "site6"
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


DL_BTN = f'<a class="btn btn-light btn-big" href="download.html">{svg(I["download"])}{t("Download Choutes Project", "Muat turun Choutes Project")}</a>'

# ================================================================================================
# Home
# ================================================================================================

_STORY = [
    ("welcome", "Welcome", "Welcome", "First start", "Permulaan pertama",
     "A calm first five minutes", "Lima minit pertama yang tenang",
     "Welcome opens by itself after the first login and walks you through drivers, updates, apps, and the look.",
     "Welcome dibuka sendiri selepas log masuk pertama dan membawa anda melalui pemacu, kemas kini, aplikasi dan rupa."),
    ("drivers", "Drivers", "Drivers", "Hardware", "Perkakasan",
     "The right drivers, found for you", "Pemacu yang betul, dicarikan untuk anda",
     "Graphics card, Wi-Fi, printer, game controller: Drivers checks them and installs what is missing, NVIDIA included.",
     "Kad grafik, Wi-Fi, pencetak, pengawal permainan: Drivers memeriksanya dan memasang apa yang tiada, termasuk NVIDIA."),
    ("software", "Software", "Software", "Apps", "Aplikasi",
     "Every app in one window", "Semua aplikasi dalam satu tetingkap",
     "Flathub, the AUR, and system updates live together. See the size before you install, and cancel at any time.",
     "Flathub, AUR dan kemas kini sistem berada bersama. Lihat saiz sebelum memasang, dan batalkan bila-bila masa."),
    ("game-1", "A game running on Choutes Project", "Permainan berjalan di Choutes Project", "Play", "Main",
     "Then press play", "Kemudian tekan main",
     "Steam and Proton run thousands of Windows games out of the box, and GameMode gives them the speed of the whole computer.",
     "Steam dan Proton menjalankan ribuan permainan Windows terus, dan GameMode memberikan kelajuan penuh komputer kepadanya."),
]
def _story():
    steps = ""
    for i, (img, alt_en, alt_ms, ey_en, ey_ms, h_en, h_ms, p_en, p_ms) in enumerate(_STORY):
        steps += f"""<div class="story-step" data-step>
        <div class="story-copy"><span class="story-num" aria-hidden="true">0{i+1}<small> / 0{len(_STORY)}</small></span>
          {b("span", ey_en, ey_ms, 'class="eyebrow"')}
          {b("h2", h_en, h_ms, 'data-split')}
          {b("p", p_en, p_ms)}</div>
        <figure class="story-shot"><img src="assets/img/{img}.webp" srcset="assets/img/{img}-800.webp 800w, assets/img/{img}.webp 1600w" sizes="(max-width: 880px) 100vw, 720px" width="1600" height="818" alt="{alt_en}" loading="lazy"></figure>
      </div>"""
    return f"""<section class="story night" data-story aria-label="{t_plain}">
  {mesh()}
  <div class="story-intro" aria-hidden="true">{b("p", "From first start to your first game.", "Daripada permulaan pertama ke permainan pertama anda.")}</div>
  <div class="story-grain" aria-hidden="true"></div>
  <div class="story-bar story-bar-top" aria-hidden="true"></div><div class="story-bar story-bar-bottom" aria-hidden="true"></div>
  <div class="story-pin">
    <div class="wrap">
      <div class="story-steps">{steps}</div>
      <div class="story-progress" aria-hidden="true"><i></i></div>
    </div>
  </div>
</section>"""
t_plain = "From first start to your first game"
STORY = _story()

home = f"""<section class="hero">
  {mesh()}<div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    <a class="pill" href="whats-new.html">{t(f"Update {UPDATE_VERSION} is available", f"Kemas kini {UPDATE_VERSION} sudah tersedia")}<b>{t("What's new", "Apa yang baharu")}{svg(I["chev"])}</b></a>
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
    {b("p", "A free Linux system for your PC, built on Arch Linux, with a KDE Plasma desktop of its own, Steam ready to go, and the right drivers found for you.",
           "Sistem Linux percuma untuk PC anda, dibina di atas Arch Linux, dengan desktop KDE Plasma tersendiri, Steam yang sedia digunakan, dan pemacu yang betul dicarikan untuk anda.", 'class="lead"')}
    <div class="btn-row">
      {DL_BTN}
      <a class="btn btn-glass btn-big" href="features.html">{t("Explore the features", "Terokai ciri-cirinya")}{svg(I["arrow"])}</a>
    </div>
    {b("p", f"ISO {VERSION} &middot; Update to {UPDATE_VERSION} in Software &middot; 64-bit PCs", f"ISO {VERSION} &middot; Kemas kini ke {UPDATE_VERSION} dalam Software &middot; PC 64-bit", 'class="hero-note"')}
    <div class="hero-shot">
      <button class="win-dock" type="button" data-win-dock tabindex="-1"><img src="assets/img/icon.svg" width="28" height="28" alt=""><span><strong>Choutes Project</strong>{t("Click to restore", "Klik untuk pulihkan")}</span></button>
      <div class="window" data-win><div class="window-bar" ><span class="wt">Choutes Project</span><span class="wc"><button type="button" data-win-min aria-label="Minimise"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 6l4.5 4.5L12.5 6"/></svg></button><button type="button" data-win-max aria-label="Maximise"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 10.5L8 6l4.5 4.5"/></svg></button><button type="button" class="close" data-win-close aria-label="Close"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 3.5l9 9M12.5 3.5l-9 9"/></svg></button></span></div>
        <img src="assets/img/desktop.webp" srcset="assets/img/desktop-800.webp 800w, assets/img/desktop.webp 1600w" sizes="(max-width: 1140px) 100vw, 1100px" width="1600" height="818" alt="The Choutes Project desktop">
      </div>
    </div>
  </div>
</section>
<div class="trust"><div class="wrap trust-row">
  <span>{svg(I["box"])}{t("Built on Arch Linux", "Dibina di atas Arch Linux")}</span>
  <span>{svg(I["chip"])}{t("Own kernel", "Kernel sendiri")}</span>
  <span>{svg(I["window"])}KDE Plasma</span>
  <span>{svg(I["lock"])}{t("Signed packages", "Pakej bertandatangan")}</span>
  <span>{svg(I["heart"])}{t("No ads, no tracking", "Tiada iklan, tiada penjejakan")}</span>
</div></div>

<section class="section white" id="start">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "Day one", "Hari pertama", 'class="eyebrow"')}
      {b("h2", "Switch it on and get going", "Hidupkan dan terus guna")}
      {b("p", "Choutes Project comes with the everyday apps, the multimedia codecs, and the gaming tools already installed. After the first start, Welcome points you to drivers, updates, and apps in a few clicks.",
             "Choutes Project disertakan dengan aplikasi harian, codec multimedia dan alat permainan yang sudah dipasang. Selepas permulaan pertama, Welcome membawa anda kepada pemacu, kemas kini dan aplikasi dalam beberapa klik.")}
    </div>
    <div class="bento">
      <a class="bento-tile b-big reveal" href="features.html#drivers">
        <div class="bt-text">{svg(I["chip"], cls="bt-icon")}{b("h3", "Drivers, found for you", "Pemacu, dicarikan untuk anda")}
          {b("p", "Drivers looks at your graphics card, Wi-Fi, printers, and game controllers, and installs what is missing, including the NVIDIA driver.",
                 "Drivers memeriksa kad grafik, Wi-Fi, pencetak dan pengawal permainan anda, lalu memasang apa yang tiada, termasuk pemacu NVIDIA.")}</div>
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
        {b("p", "On Btrfs, a snapshot is saved before and after every system update.", "Pada Btrfs, snapshot disimpan sebelum dan selepas setiap kemas kini sistem.")}
        <div class="snap" aria-hidden="true"><span class="dot"></span><i></i><span class="dot up"></span><i></i><span class="dot"></span>
          <small>{t("Before", "Sebelum")}</small><small>{t("Update", "Kemas kini")}</small><small>{t("After", "Selepas")}</small></div>
      </div>
      <div class="bento-tile stat reveal">
        <strong>{t("Own kernel", "Kernel sendiri")}</strong>
        {b("p", "The Choutes Project kernels, built from linux-tkg, with the Arch Linux LTS kernel as a fallback.", "Kernel Choutes Project, dibina daripada linux-tkg, dengan kernel LTS Arch Linux sebagai sandaran.")}
      </div>
    </div>
  </div>
</section>

{STORY}

<section class="night section">
  {mesh()}
  <div class="wrap">
    <div class="split">
      <div class="split-text reveal">
        {b("span", "Gaming", "Permainan", 'class="eyebrow"')}
        {b("h2", "Your library, ready to launch", "Koleksi anda, sedia dimainkan")}
        {b("p", "Steam and Proton run thousands of Windows games out of the box. When a game starts, GameMode gives it the speed of the whole computer, and the Choutes Project kernel comes with NTsync and Fsync for Wine and Proton.",
               "Steam dan Proton menjalankan ribuan permainan Windows terus. Apabila permainan bermula, GameMode memberikan kelajuan penuh komputer kepadanya, dan kernel Choutes Project disertakan dengan NTsync dan Fsync untuk Wine dan Proton.")}
        {tick_list([
            ("Steam, Proton, and Wine, with ProtonPlus for newer Proton versions", "Steam, Proton dan Wine, dengan ProtonPlus untuk versi Proton yang lebih baharu"),
            ("GameMode, MangoHud, and Gamescope", "GameMode, MangoHud dan Gamescope"),
            ("Faugus Launcher, Prism Launcher for Minecraft, and Sober for Roblox", "Faugus Launcher, Prism Launcher untuk Minecraft dan Sober untuk Roblox"),
            ("Windows programs open with a double-click", "Program Windows dibuka dengan dua klik"),
        ])}
      </div>
      <div class="frame reveal">
        {shot("game-1", "Zenless Zone Zero running on Choutes Project")}
        {shot("game-3", "Roblox running on Choutes Project")}
      </div>
      {b("p", "Screenshots: Zenless Zone Zero &copy; COGNOSPHERE (HoYoverse); Roblox &copy; Roblox Corporation. Choutes Project is not affiliated with, endorsed by, or sponsored by the owners of these games.",
             "Tangkapan skrin: Zenless Zone Zero &copy; COGNOSPHERE (HoYoverse); Roblox &copy; Roblox Corporation. Choutes Project tidak bergabung dengan, disokong oleh atau ditaja oleh pemilik permainan ini.", 'class="shot-credit"')}
    </div>
    <div class="facts reveal">
      <div class="fact"><strong>{t("Own", "Sendiri")}</strong>{t("kernel by default", "kernel lalai")}</div>
      <div class="fact"><strong>LTS</strong>{t("kernel as a fallback", "kernel sandaran")}</div>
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
        {b("p", "Pick light or dark and an accent colour at the first start. The panel, the folders, the login screen, the boot screen, and the Choutes Project apps all follow, and you can change your mind any time in System Settings.",
               "Pilih cerah atau gelap dan warna aksen semasa permulaan pertama. Panel, folder, skrin log masuk, skrin but dan aplikasi Choutes Project semuanya mengikut, dan anda boleh menukarnya bila-bila masa dalam System Settings.")}
        <div class="look-switch" role="group" aria-label="Look">
          <button type="button" data-look="dark" aria-pressed="true">{svg(I["moon"])}Choutes Dark</button>
          <button type="button" data-look="light" aria-pressed="false">{svg(I["sun"])}Choutes Light</button>
        </div>
        <ul class="chips">
          <li>{t("8 accent colours", "8 warna aksen")}</li><li>Wayland</li><li>KDE Plasma</li>
        </ul>
      </div>
      <div class="reveal look-shots" data-look-shots>
        <figure class="shot"><img class="look-dark" src="assets/img/desktop.webp" srcset="assets/img/desktop-800.webp 800w, assets/img/desktop.webp 1600w" sizes="(max-width: 880px) 100vw, 640px" width="1600" height="818" alt="The Choutes Project desktop in dark mode" loading="lazy"><img class="look-light" src="assets/img/desktop-light.webp" srcset="assets/img/desktop-light-800.webp 800w, assets/img/desktop-light.webp 1600w" sizes="(max-width: 880px) 100vw, 640px" width="1600" height="818" alt="The Choutes Project desktop in light mode" loading="lazy"></figure>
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
        {b("p", "Browse editor's picks, games, and categories, see the download size before you install, and cancel at any time. Updates of the system and of your apps are checked in the background and installed together.",
               "Layari pilihan editor, permainan dan kategori, lihat saiz muat turun sebelum memasang, dan batalkan bila-bila masa. Kemas kini sistem dan aplikasi anda disemak di latar belakang dan dipasang bersama.")}
        <a class="btn btn-outline" href="features.html#software">{t("More about Software", "Lagi tentang Software")}{svg(I["arrow"])}</a>
      </div>
      <div class="reveal">{shot("software", "Software, the app store of Choutes Project")}</div>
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
            "Every Choutes Project package is signed, and the system checks the signature before it installs anything.",
            "Setiap pakej Choutes Project ditandatangani, dan sistem menyemak tandatangan sebelum memasang apa-apa.")}
      {card("shield", "Tested desktop updates", "Kemas kini desktop yang diuji",
            "A new KDE Plasma version reaches your computer only after it has been tested with the Choutes Project look.",
            "Versi KDE Plasma baharu hanya sampai ke komputer anda selepas diuji dengan rupa Choutes Project.")}
      {card("refresh", "Updates at restart", "Kemas kini semasa mula semula",
            "System updates are installed while the computer restarts, so nothing changes under the apps you have open.",
            "Kemas kini sistem dipasang semasa komputer dimulakan semula, jadi tiada apa berubah di bawah aplikasi yang sedang dibuka.")}
      {card("broom", "Cleaner", "Cleaner",
            "Old packages, unused runtimes, old logs, and caches are cleared once a week by themselves.",
            "Pakej lama, runtime yang tidak digunakan, log lama dan cache dibersihkan sendiri seminggu sekali.")}
      {card("sparkle", "Welcome", "Welcome",
            "After the first login, Welcome shows the first steps: drivers, updates, apps, and the look.",
            "Selepas log masuk pertama, Welcome menunjukkan langkah pertama: pemacu, kemas kini, aplikasi dan rupa.")}
      {card("undo", "Reset System", "Reset System",
            "Brings the computer back to a fresh, up-to-date Choutes Project, after clear warnings.",
            "Mengembalikan komputer kepada Choutes Project yang baharu dan terkini, selepas amaran yang jelas.")}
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
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/vesktop.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Vesktop</strong>{t("Discord", "Discord")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/zapzap.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>ZapZap</strong>{t("WhatsApp", "WhatsApp")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/steam.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Steam</strong>{t("Games", "Permainan")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/dolphin.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Dolphin</strong>{t("Files", "Fail")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/konsole.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Konsole</strong>{t("Terminal", "Terminal")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/boxes.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>GNOME Boxes</strong>{t("Virtual machines", "Mesin maya")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/faugus.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Faugus Launcher</strong>{t("Windows games", "Permainan Windows")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/prism.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Prism Launcher</strong>{t("Minecraft", "Minecraft")}</span></li>
      <li class="app reveal"><span class="ico"><img src="assets/img/apps/sober.png" width="48" height="48" alt="" loading="lazy"></span><span><strong>Sober</strong>{t("Roblox", "Roblox")}</span></li>
    </ul>
    {b("p", "The names and icons of these apps belong to their owners and are shown only to name the apps that come with Choutes Project. Choutes Project is not affiliated with or endorsed by them.",
           "Nama dan ikon aplikasi ini milik pemiliknya dan ditunjukkan hanya untuk menamakan aplikasi yang disertakan dengan Choutes Project. Choutes Project tidak bergabung dengan atau disokong oleh mereka.", 'class="shot-credit center"')}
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
      <li class="reveal">{svg(I["chip"])}{b("h3", "Install", "Pasang")}{b("p", "Alone or next to Windows, online or offline.", "Sendirian atau bersebelahan Windows, dalam talian atau luar talian.")}</li>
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
      <details class="faq-item reveal"><summary>{t("Is Choutes Project really free?", "Adakah Choutes Project benar-benar percuma?")}{svg(I["chev"])}</summary>
        {b("p", "Yes. It costs nothing to download and use, and shows no advertising. Donations keep it going, but they never change what you get.", "Ya. Ia percuma untuk dimuat turun dan digunakan, dan tiada iklan. Derma membantu projek ini, tetapi tidak sekali-kali mengubah apa yang anda dapat.")}</details>
      <details class="faq-item reveal"><summary>{t("Can I keep Windows?", "Bolehkah saya mengekalkan Windows?")}{svg(I["chev"])}</summary>
        {b("p", "Yes. The installer can put Choutes Project next to Windows, and you choose the system at every start." + " <a href=\"" + HELP + "dual-boot.html\">" + t("Read more", "Baca lagi") + "</a>", "Ya. Pemasang boleh meletakkan Choutes Project bersebelahan Windows, dan anda memilih sistem pada setiap permulaan." + " <a href=\"" + HELP + "dual-boot.html\">" + t("Read more", "Baca lagi") + "</a>")}</details>
      <details class="faq-item reveal"><summary>{t("Will my games run?", "Adakah permainan saya boleh dimainkan?")}{svg(I["chev"])}</summary>
        {b("p", "Most Steam games run through Proton, and Faugus Launcher opens other Windows games. Online games with kernel anti-cheat may not run on Linux at all." + " <a href=\"" + HELP + "gaming.html\">" + t("Read more", "Baca lagi") + "</a>", "Kebanyakan permainan Steam berjalan melalui Proton, dan Faugus Launcher membuka permainan Windows lain. Permainan dalam talian dengan anti-tipu kernel mungkin langsung tidak berjalan di Linux." + " <a href=\"" + HELP + "gaming.html\">" + t("Read more", "Baca lagi") + "</a>")}</details>
      <details class="faq-item reveal"><summary>{t("How do updates work?", "Bagaimana kemas kini berfungsi?")}{svg(I["chev"])}</summary>
        {b("p", "Software checks for updates in the background. System updates are installed while the computer restarts." + " <a href=\"" + HELP + "updates.html\">" + t("Read more", "Baca lagi") + "</a>", "Software menyemak kemas kini di latar belakang. Kemas kini sistem dipasang semasa komputer dimulakan semula," + " <a href=\"" + HELP + "updates.html\">" + t("Read more", "Baca lagi") + "</a>")}</details>
      <details class="faq-item reveal"><summary>{t("What does my computer need?", "Apa yang komputer saya perlukan?")}{svg(I["chev"])}</summary>
        {b("p", "At least a 64-bit PC with 2 cores, 4 GB of memory, and 40 GB of storage. For games, 8 GB of memory or more, a graphics card with Vulkan 1.3, and an SSD of 250 GB or more are recommended." + " <a href=\"" + HELP + "system-requirements.html\">" + t("Read more", "Baca lagi") + "</a>", "Sekurang-kurangnya PC 64-bit dengan 2 teras, memori 4 GB dan storan 40 GB. Untuk permainan, memori 8 GB atau lebih, kad grafik dengan Vulkan 1.3 dan SSD 250 GB atau lebih disyorkan." + " <a href=\"" + HELP + "system-requirements.html\">" + t("Read more", "Baca lagi") + "</a>")}</details>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="night cta reveal">
      {mesh()}
      <div class="mascot-pair"><img class="wave-in" src="assets/img/mascot-wave.svg" alt="" width="62" height="92"><img src="assets/img/mascot-celebrate.svg" alt="" width="62" height="92"></div>
      {b("h2", "Ready when you are", "Sedia bila-bila masa")}
      {b("p", f"Download Choutes Project {VERSION}, write it to a USB drive, and install it in a few steps. It is free, today and later.",
             f"Muat turun Choutes Project {VERSION}, tulis ke pemacu USB dan pasang dalam beberapa langkah. Ia percuma, hari ini dan kemudian.", 'class="lead"')}
      <div class="btn-row" style="justify-content: center">
        {DL_BTN}
        <a class="btn btn-glass btn-big" href="{HELP}installation.html">{t("How to install", "Cara memasang")}</a>
      </div>
    </div>
  </div>
</section>"""
page(OUT, "index.html", "Choutes Project", "Choutes Project",
     "Choutes Project is a free Linux system for gaming and everyday computing, built on Arch Linux with a KDE Plasma desktop of its own.",
     home, current="index.html", scripts=("site.js", "fx.js"),
     extra_head=f'<link rel="stylesheet" href="assets/css/fx.css?v={FX_V}">\n')

# ================================================================================================
# Features
# ================================================================================================
feat_sections = [
    ("installer", "Installation", "Pemasangan", "An installer that works with or without internet", "Pemasang yang berfungsi dengan atau tanpa internet",
     "Connect to Wi-Fi in the installer to get the newest fixes, or install without a connection: every application and the multimedia codecs are on the installation medium. When the installation is done, the computer restarts by itself.",
     "Sambung ke Wi-Fi dalam pemasang untuk mendapat pembaikan terbaharu, atau pasang tanpa sambungan: setiap aplikasi dan codec multimedia ada pada media pemasangan. Apabila pemasangan selesai, komputer dimulakan semula dengan sendirinya.",
     "welcome", [("Erase a disk, install next to Windows, or choose partitions yourself", "Padam cakera, pasang bersebelahan Windows, atau pilih partisyen sendiri"),
                 ("Btrfs with snapshots by default; ext4 and XFS are possible", "Btrfs dengan snapshot sebagai lalai; ext4 dan XFS juga boleh"),
                 ("Optional encryption of the whole system", "Penyulitan seluruh sistem sebagai pilihan")]),
    ("software", "Software", "Software", "Apps and updates in one window", "Aplikasi dan kemas kini dalam satu tetingkap",
     "Software finds applications and games on Flathub and in the AUR, with screenshots, download sizes, and the names of the people who make them. It also checks for system updates in the background and installs them with your apps.",
     "Software mencari aplikasi dan permainan di Flathub dan AUR, dengan tangkapan skrin, saiz muat turun dan nama pembuatnya. Ia juga menyemak kemas kini sistem di latar belakang dan memasangnya bersama aplikasi anda.",
     "software", [("Editor's picks, games, and categories", "Pilihan editor, permainan dan kategori"),
                  ("Cancel an installation at any time", "Batalkan pemasangan bila-bila masa"),
                  ("System updates are installed at the next restart", "Kemas kini sistem dipasang pada mula semula seterusnya")]),
    ("drivers", "Drivers", "Drivers", "The right drivers without searching", "Pemacu yang betul tanpa perlu mencari",
     "Drivers groups your hardware, shows what is missing or out of date, and installs it in one click. Search for any driver you need, such as printers or game controllers.",
     "Drivers mengumpulkan perkakasan anda, menunjukkan apa yang tiada atau lapuk, dan memasangnya dengan satu klik. Cari mana-mana pemacu yang anda perlukan, seperti pencetak atau pengawal permainan.",
     "drivers", [("The NVIDIA driver, installed after the installation", "Pemacu NVIDIA, dipasang selepas pemasangan"),
                 ("Wi-Fi, printers, processors, and game controllers", "Wi-Fi, pencetak, pemproses dan pengawal permainan")]),
    ("desktop", "Desktop", "Desktop", "KDE Plasma with a look of its own", "KDE Plasma dengan rupa tersendiri",
     "Choutes Dark and Choutes Light, eight accent colours, and wallpapers in a light and a dark version. The login screen, the boot screen, and the Choutes Project apps follow your choice.",
     "Choutes Dark dan Choutes Light, lapan warna aksen, dan kertas dinding dalam versi cerah dan gelap. Skrin log masuk, skrin but dan aplikasi Choutes Project mengikut pilihan anda.",
     "desktop-light", [("Wayland with smooth animations", "Wayland dengan animasi yang lancar"),
                       ("Helium, ONLYOFFICE, Spotify, Vesktop, ZapZap, Files, Konsole, GNOME Boxes", "Helium, ONLYOFFICE, Spotify, Vesktop, ZapZap, Files, Konsole, GNOME Boxes")]),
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
features = page_head(("Features", "Ciri"), ("Everything in Choutes Project", "Segala-galanya dalam Choutes Project"),
                     ("A closer look at the installer, the apps, the desktop, and the tools that keep it all running.",
                      "Tinjauan lebih dekat pada pemasang, aplikasi, desktop dan alat yang memastikan semuanya berjalan lancar."),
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
      {card("window", "Windows programs", "Program Windows", "Open .exe files with a double-click through Wine.", "Buka fail .exe dengan dua klik melalui Wine.")}
      {card("box", "Launchers", "Pelancar", "Faugus Launcher, Prism Launcher for Minecraft, and Sober for Roblox.", "Faugus Launcher, Prism Launcher untuk Minecraft dan Sober untuk Roblox.")}
      {card("chip", "Own kernel", "Kernel sendiri", "The Choutes Project kernels, built from linux-tkg for gaming, with the Arch Linux LTS kernel as a fallback.", "Kernel Choutes Project, dibina daripada linux-tkg untuk permainan, dengan kernel LTS Arch Linux sebagai sandaran.")}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "Under the hood", "Di sebalik tabir", 'class="eyebrow"')}
      {b("h2", "Built on Arch Linux", "Dibina di atas Arch Linux")}
      {b("p", "Choutes Project uses the packages of Arch Linux and adds its own from a signed repository. It is a rolling system: new versions arrive as normal updates.",
             "Choutes Project menggunakan pakej Arch Linux dan menambah pakejnya sendiri dari repositori bertandatangan. Ia sistem bergulir: versi baharu tiba sebagai kemas kini biasa.")}
    </div>
    <div class="cards">
      {card("undo", "Snapshots", "Snapshot", "Before and after every system update on Btrfs, ready in the boot menu.", "Sebelum dan selepas setiap kemas kini sistem pada Btrfs, sedia dalam menu but.")}
      {card("lock", "Signed repository", "Repositori bertandatangan", "Choutes Project packages are signed and checked by pacman.", "Pakej Choutes Project ditandatangani dan disemak oleh pacman.", PKGS, ("Package server", "Pelayan pakej"))}
      {card("shield", "Tested Plasma", "Plasma yang diuji", "A new KDE Plasma version is released to Choutes Project after testing.", "Versi KDE Plasma baharu dilepaskan kepada Choutes Project selepas diuji.")}
      {card("bolt", "zram", "zram", "Compressed memory instead of a swap partition by default.", "Memori termampat sebagai ganti partisyen swap secara lalai.")}
      {card("broom", "Cleaner", "Cleaner", "Clears old packages, unused runtimes, logs, and caches once a week.", "Membersihkan pakej lama, runtime yang tidak digunakan, log dan cache seminggu sekali.")}
      {card("refresh", "Reset System", "Reset System", "A fresh, up-to-date system from the factory copy kept at installation.", "Sistem baharu dan terkini daripada salinan kilang yang disimpan semasa pemasangan.")}
    </div>
  </div>
</section>

<section class="section white">
  <div class="wrap">
    <div class="section-head reveal">{b("h2", "A closer look", "Tinjauan lebih dekat")}</div>
    <div class="gallery">
      {"".join(f'<figure class="reveal">{shot(n, en)}<figcaption>{t(en, ms)}</figcaption></figure>' for n, en, ms in [
          ("desktop", "Desktop, dark", "Desktop, gelap"), ("welcome", "Welcome", "Welcome"), ("software", "Software", "Software"),
          ("drivers", "Drivers", "Drivers"), ("files", "Files", "Files"), ("office", "ONLYOFFICE", "ONLYOFFICE"),
          ("browser", "Helium browser", "Pelayar Helium"), ("settings", "System Settings", "System Settings"), ("fastfetch", "Konsole with Fastfetch", "Konsole dengan Fastfetch")])}
    </div>
  </div>
</section>"""
page(OUT, "features.html", "Features", "Ciri",
     "The installer, Software, Drivers, the desktop, gaming, and the tools of Choutes Project.", features)


# ================================================================================================
# Download
# ================================================================================================
USB = """<svg class="usb" viewBox="0 0 120 120" aria-hidden="true"><defs><linearGradient id="ug" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8F5BFF"/><stop offset="1" stop-color="#4A1DD0"/></linearGradient></defs>
<rect x="38" y="8" width="44" height="30" rx="5" fill="#D8D2EE"/><rect x="48" y="16" width="8" height="8" rx="1.5" fill="#9A92BE"/><rect x="64" y="16" width="8" height="8" rx="1.5" fill="#9A92BE"/>
<rect x="28" y="34" width="64" height="80" rx="14" fill="url(#ug)"/><path d="M60 58v26m0 0l-10-10m10 10l10-10" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>"""

def _server(i, s):
    if s.get("open", True):
        return f"""<li><a href="{s['url']}" target="_blank" rel="noopener" data-start-download data-server="{i}"><span class="srv-icon">{svg(I["server"])}</span>
  <span><strong>{s['name']}</strong><small>{t(s['note_en'], s['note_ms'])}</small></span>{svg(I["external"])}</a></li>"""
    return f"""<li><div class="is-disabled-row" aria-disabled="true"><span class="srv-icon">{svg(I["server"])}</span>
  <span><strong>{s['name']}</strong><small>{t("Closed for now. It will open again later.", "Ditutup buat sementara waktu. Ia akan dibuka semula kemudian.")}</small></span></div></li>"""


servers = "".join(_server(i, s) for i, s in enumerate(REL["servers"]))
release_js = json.dumps({"version": VERSION, "download": REL["download"], "servers": [s["url"] for s in REL["servers"]],
                         "names": [s["name"] for s in REL["servers"]]})

FAIL_VIEW = f"""<div class="fail-view" role="alert">
      <div class="check-badge bad">{svg(I["info"])}</div>
      {b("h2", "This download link is temporarily unavailable", "Pautan muat turun ini tidak tersedia buat sementara waktu")}
      {b("p", 'Please report it so we can fix it, and try again in a little while. The other servers are closed for now. <span class="fail-code"></span>', 'Sila laporkan supaya kami dapat membaikinya, dan cuba lagi sebentar nanti. Pelayan lain ditutup buat sementara waktu. <span class="fail-code"></span>')}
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
          <h1><small>{t("Stable version", "Versi stabil")} &middot; {VERSION}</small>Choutes Project</h1>
          {NOTICE_BOX}
    {NEWHERE_BOX}
          {b("p", "One installation image for desktop and laptop computers. Free to download and use.",
                 "Satu imej pemasangan untuk komputer meja dan riba. Percuma untuk dimuat turun dan digunakan.", 'class="lead"')}
          <div class="dl-meta">
            <span>{svg(I["disk"])}{SIZE}</span>
            <span>{svg(I["chip"])}{t("64-bit PCs, 4 GB of memory", "PC 64-bit, memori 4 GB")}</span>
            <span>{svg(I["notes"])}{t("Released 14 November 2026", "Dikeluarkan 14 November 2026")}</span>
          </div>
          <div class="btn-row">
            <a class="btn btn-light btn-big" href="{REL['download']}" target="_blank" rel="noopener" data-dl-warn>{svg(I["download"])}{t("Download", "Muat turun")}</a>
            <a class="btn btn-glass btn-big" href="{REL['servers'][1]['url']}" target="_blank" rel="noopener">{svg(I["download"])}Google Drive</a>
            <a class="btn btn-glass btn-big" href="whats-new.html">{t("What's new", "Apa yang baharu")}</a>
          </div>
          {b("p", 'Two download servers: SourceForge and Google Drive.', 'Dua pelayan muat turun: SourceForge dan Google Drive.', 'class="hero-note"')}
          {b("p", f'This is the {VERSION} ISO. After installing, update to {UPDATE_VERSION} in Software. We recommend the online installer.', f'Ini ISO {VERSION}. Selepas memasang, kemas kini ke {UPDATE_VERSION} dalam Software. Kami mengesyorkan pemasang dalam talian (online installer).', 'class="hero-note dl-warn-note"')}
          <p class="other-line"><a class="linklike" href="{REL['servers'][0]['url']}" target="_blank" rel="noopener">{t("All files on SourceForge", "Semua fail di SourceForge")}</a> &middot; <a class="linklike" href="{REL['servers'][1]['url']}" target="_blank" rel="noopener">{t("Folder on Google Drive", "Folder di Google Drive")}</a></p>
        </div>
      </div>
      <aside class="glass dl-side">
        {b("h2", "Your next step…", "Langkah seterusnya…")}
        {USB}
        <a class="next" href="{HELP}installation.html">{t("How to install Choutes Project", "Cara memasang Choutes Project")}{svg(I["arrow"])}</a>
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
          <tr><th scope="row">{t("Processor", "Pemproses")}</th><td>{t("64-bit (x86-64) with 2 cores", "64-bit (x86-64) dengan 2 teras")}</td><td>{t("4 cores or more with x86-64-v2: Intel Core i5 8th generation, AMD Ryzen 5 2000 series, or newer", "4 teras atau lebih dengan x86-64-v2: Intel Core i5 generasi ke-8, AMD Ryzen 5 siri 2000 atau lebih baharu")}</td></tr>
          <tr><th scope="row">{t("Memory", "Memori")}</th><td>4 GB</td><td>{t("8 GB; 16 GB for recent games", "8 GB; 16 GB untuk permainan terkini")}</td></tr>
          <tr><th scope="row">{t("Storage", "Storan")}</th><td>40 GB</td><td>{t("250 GB or more on an SSD", "250 GB atau lebih pada SSD")}</td></tr>
          <tr><th scope="row">{t("Graphics", "Grafik")}</th><td>{t("OpenGL 3.3: Intel HD Graphics 2000, AMD Radeon HD 5000, NVIDIA GeForce 400, or newer", "OpenGL 3.3: Intel HD Graphics 2000, AMD Radeon HD 5000, NVIDIA GeForce 400 atau lebih baharu")}</td><td>{t("Vulkan 1.3: AMD Radeon RX 400 series, Intel Iris Xe or Arc, NVIDIA GeForce GTX 16 or RTX 20 series, or newer", "Vulkan 1.3: AMD Radeon siri RX 400, Intel Iris Xe atau Arc, NVIDIA GeForce siri GTX 16 atau RTX 20 atau lebih baharu")}</td></tr>
          <tr><th scope="row">{t("Display", "Paparan")}</th><td>1366 &times; 768</td><td>{t("1920 &times; 1080 or more", "1920 &times; 1080 atau lebih")}</td></tr>
          <tr><th scope="row">{t("Internet", "Internet")}</th><td>{t("Not needed for the installation", "Tidak diperlukan untuk pemasangan")}</td><td>{t("Broadband, for updates, Software, and the NVIDIA driver", "Jalur lebar, untuk kemas kini, Software dan pemacu NVIDIA")}</td></tr>
          <tr><th scope="row">{t("Firmware", "Perisian tegar")}</th><td>{t("UEFI or BIOS, Secure Boot turned off", "UEFI atau BIOS, Secure Boot dimatikan")}</td><td>UEFI</td></tr>
          <tr><th scope="row">{t("USB drive", "Pemacu USB")}</th><td>{t("8 GB (everything on it is erased)", "8 GB (semua kandungannya dipadam)")}</td><td>{t("USB 3, 16 GB", "USB 3, 16 GB")}</td></tr>
        </tbody>
      </table>
    </div>
    {b("p", "Processors with AVX2 (Intel Haswell and newer, AMD Ryzen and newer) use the newest Choutes Project kernel; older 64-bit processors use its long-term kernel. NVIDIA graphics start with the open-source Nouveau driver; after the installation, Drivers installs the NVIDIA driver for GeForce 900 series and newer, with an internet connection.",
           "Pemproses dengan AVX2 (Intel Haswell dan lebih baharu, AMD Ryzen dan lebih baharu) menggunakan kernel Choutes Project terkini; pemproses 64-bit yang lebih lama menggunakan kernel jangka panjangnya. Grafik NVIDIA bermula dengan pemacu sumber terbuka Nouveau; selepas pemasangan, Drivers memasang pemacu NVIDIA untuk GeForce siri 900 dan lebih baharu, dengan sambungan internet.", 'class="muted" style="margin-top:16px"')}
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
          ("Start from the USB drive", "Mulakan dari pemacu USB", "Turn off Secure Boot, open the boot menu (often F12, F11, F8, or Esc), and choose the USB drive.", "Matikan Secure Boot, buka menu but (selalunya F12, F11, F8 atau Esc) dan pilih pemacu USB."),
          ("Go through the installer", "Lalui pemasang", "Choose the internet connection, language, time zone, keyboard, and disk. The computer restarts by itself at the end.", "Pilih sambungan internet, bahasa, zon waktu, papan kekunci dan cakera. Komputer dimulakan semula sendiri pada akhirnya."),
          ("Create your account", "Cipta akaun anda", "At the first start, create your account and choose light or dark and your accent colour.", "Pada permulaan pertama, cipta akaun anda dan pilih cerah atau gelap serta warna aksen."),
          ("Let Welcome help", "Biar Welcome membantu", "Welcome takes you through drivers, updates, and apps. Enjoy!", "Welcome membawa anda melalui pemacu, kemas kini dan aplikasi. Selamat menikmati!")])}
    </ol>
    <div class="center" style="margin-top: 36px">
      <a class="btn btn-outline" href="{HELP}installation.html">{t("The full installation guide", "Panduan pemasangan penuh")}{svg(I["arrow"])}</a>
    </div>
  </div>
</section>

<div class="check" id="dl-warn" role="dialog" aria-modal="true" aria-hidden="true" aria-labelledby="dl-warn-title">
  <div class="check-box">
    <button class="icon-btn check-x" type="button" data-warn-close aria-label="Close">{ICON_CLOSE}</button>
    <div class="check-badge warn">{svg(I["info"])}</div>
    {b("h2", "Before you download", "Sebelum anda memuat turun", 'id="dl-warn-title"')}
    {b("p", "<strong>This ISO is version " + VERSION + ".</strong> Version " + UPDATE_VERSION + " is already available as an update, and 60 of the 61 identified bugs are fixed in it; the Wi-Fi problem in the installer (a wrong password is reported on some PCs although it is correct) is not fixed yet. The ISO of the new version is not available yet, so you can still use this one. We recommend the online installer. If you use the offline installer, update afterwards in Software.", "<strong>ISO ini ialah versi " + VERSION + ".</strong> Versi " + UPDATE_VERSION + " sudah tersedia sebagai kemas kini, dan 60 daripada 61 pepijat yang dikenal pasti telah dibaiki di dalamnya; masalah Wi-Fi dalam pemasang (kata laluan dilaporkan salah pada sesetengah PC walaupun betul) belum dibaiki. ISO versi baharu belum tersedia, jadi anda masih boleh menggunakan yang ini. Kami mengesyorkan pemasang dalam talian (online installer). Jika anda menggunakan pemasang luar talian (offline installer), kemas kini selepas itu dalam Software.")}
    <p class="warn-more"><a href="whats-new.html">{t("See what is new", "Lihat apa yang baharu")}</a></p>
    <div class="btn-row" style="justify-content:center">
      <a class="btn btn-light" href="{REL['download']}" target="_blank" rel="noopener" data-warn-go>{svg(I["download"])}{t("Continue to download", "Teruskan muat turun")}</a>
      <button class="btn btn-glass" type="button" data-warn-close>{t("Cancel", "Batal")}</button>
    </div>
  </div>
</div>
"""
page(OUT, "download.html", "Download", "Muat turun",
     "Download Choutes Project from SourceForge.", download)


# ================================================================================================
# What's new: the notice, the 61 known bugs, and the next update
# ================================================================================================
# Each group: (heading EN, heading MS, intro EN, intro MS, how the fix arrives EN, MS, [items])
# Each item: (title EN, text EN, title MS, text MS). Numbers run 1 to 61 across the whole page.
BUG_GROUPS = [
 ("Installation and start-up", "Pemasangan dan permulaan sistem",
  "These affect the first minutes with the system. The installer items change only with a new ISO; the start-up items on an installed system arrive through Software.",
  "Isu ini menjejaskan beberapa minit pertama menggunakan sistem. Item pemasang hanya berubah dengan ISO baharu; item permulaan pada sistem yang sudah dipasang sampai melalui Software.",
  [
   ("Wi-Fi during installation (not fixed yet)", "It still happens. On some PCs the installer reports a wrong password although the password is correct (a phone hotspot is affected too). The same network connects normally once the system is installed. We are investigating the password, the security mode and the way the installer connects, and we will test it on a router and on a hotspot.",
    "Wi-Fi semasa pemasangan (belum dibaiki)", "Ia masih berlaku. Pada sesetengah PC, pemasang melaporkan kata laluan salah walaupun kata laluan itu betul (hotspot telefon turut terkesan). Rangkaian yang sama boleh disambungkan seperti biasa selepas sistem dipasang. Kami sedang menyiasat kata laluan, mod keselamatan dan cara pemasang menyambung, dan akan mengujinya pada router dan hotspot."),
   ("USB Wi-Fi adapters", "Some adapters (for example AC600-class models) have no internet without manual setup. The goal is that supported adapters work automatically, with the needed drivers included and no setup in the terminal.",
    "Penyesuai Wi-Fi USB", "Sesetengah penyesuai (contohnya model kelas AC600) tiada internet tanpa tetapan manual. Matlamatnya ialah penyesuai yang disokong berfungsi secara automatik, dengan driver yang diperlukan disertakan dan tanpa tetapan dalam terminal."),
   ("White lines on the login screen", "Thin white lines appear at the top and bottom edge of the login screen, with a black strip outside them. They disappear after login and after the lock screen. One possibility is that the background does not fill the screen, but we are confirming the real cause. The fix will be tested on 16:9, 16:10 and 4:3 screens and on 100% to 200% scaling.",
    "Garisan putih pada skrin log masuk", "Garisan putih nipis muncul di tepi atas dan bawah skrin log masuk, dengan jalur hitam di luarnya. Ia hilang selepas log masuk dan selepas skrin kunci. Satu kemungkinan ialah latar belakang tidak memenuhi skrin, tetapi kami sedang mengesahkan punca sebenar. Pembaikan akan diuji pada skrin 16:9, 16:10 dan 4:3 serta skala 100% hingga 200%."),
   ("Old version on the login screen", "The login screen can still show an old version. Every place that shows the version (login screen, boot menu, About, system information and the website) will read it from one source, so they always agree.",
    "Versi lama pada skrin log masuk", "Skrin log masuk masih boleh menunjukkan versi lama. Setiap tempat yang memaparkan versi (skrin log masuk, menu boot, About, maklumat sistem dan laman web) akan membacanya daripada satu sumber, supaya semuanya sentiasa sama."),
   ("Firmware logo on the boot screen", "After the last update, the logo of the PC firmware (BIOS) appears in the lower right corner of the boot screen, and on some screens it looks like an odd white box. This is a feature that was requested, so it is not being removed. We are checking that it looks right on real PCs and on virtual machines, and we will suggest an improvement if it looks wrong.",
    "Logo firmware pada skrin boot", "Selepas kemas kini lepas, logo firmware PC (BIOS) muncul di penjuru kanan bawah skrin boot, dan pada sesetengah skrin ia kelihatan seperti kotak putih yang janggal. Ini ciri yang pernah diminta, jadi ia tidak dibuang. Kami menyemak supaya ia kelihatan betul pada PC sebenar dan mesin maya, dan akan mencadangkan penambahbaikan jika rupanya tidak betul."),
   ("Stuck on the start-up splash", "A few users were stuck on the start-up splash screen and could not continue. We are tracing the cause (logs, services that hold the start-up, graphics drivers and the boot theme). We are also making sure the boot menu can always be reached by holding a key, so a stuck start-up can be worked around. The key will be written in the Help Center and on the website.",
    "Tersangkut pada skrin permulaan (splash)", "Beberapa pengguna tersangkut pada skrin permulaan dan tidak dapat meneruskan. Kami sedang menjejak puncanya (log, perkhidmatan yang menahan permulaan, driver grafik dan tema boot). Kami juga memastikan menu boot sentiasa boleh dibuka dengan menahan kekunci, supaya permulaan yang tersangkut boleh dielakkan. Kekunci itu akan ditulis di Pusat Bantuan dan di laman web."),
   ("Num Lock after a restart", "Num Lock can be off after a restart even when it was on before. It will be kept on, or remembered, on the login screen and on the desktop after every restart.",
    "Num Lock selepas restart", "Num Lock boleh mati selepas restart walaupun sebelum itu hidup. Ia akan sentiasa hidup, atau diingat, pada skrin log masuk dan di desktop selepas setiap restart."),
   ("Boot menu", "The boot menu is plain, has an unneeded &ldquo;with speech&rdquo; entry and has no power options. It will get the Choutes Project look, lose the &ldquo;with speech&rdquo; entry and gain Shutdown, Restart and Memory test. It stays hidden on a normal system and is shown when another operating system is installed next to Choutes Project (dual boot).",
    "Menu boot", "Menu boot kelihatan kosong, mempunyai entri &ldquo;with speech&rdquo; yang tidak perlu dan tiada pilihan kuasa. Ia akan mendapat rupa Choutes Project, entri &ldquo;with speech&rdquo; dibuang, dan Shutdown, Restart serta Memory test ditambah. Ia kekal tersembunyi pada sistem biasa dan dipaparkan apabila sistem pengendalian lain dipasang bersama Choutes Project (dual boot)."),
   ("Boot recovery", "If the boot loader or a new kernel fails, it must be possible to recover. We are testing boot loader recovery, keeping the long-term support kernel available as a fallback at start-up, and adding a rescue entry and a tested guide.",
    "Pemulihan boot", "Jika pemuat boot atau kernel baharu gagal, pemulihan mesti boleh dilakukan. Kami menguji pemulihan pemuat boot, mengekalkan kernel sokongan jangka panjang sebagai sandaran semasa permulaan, dan menambah entri rescue serta panduan yang telah diuji."),
   ("Installer boot menu", "The boot menu of the installer ISO is being cleaned up so it is clear and offers only the right options.",
    "Menu boot pemasang", "Menu boot pada ISO pemasang sedang dikemas supaya jelas dan hanya menawarkan pilihan yang betul."),
   ("Installer kernel", "The installer with the XanMod kernel has several problems. XanMod is removed completely, and the installer will use the long-term support (LTS) kernel by default.",
    "Kernel pemasang", "Pemasang dengan kernel XanMod mempunyai beberapa masalah. XanMod dibuang sepenuhnya, dan pemasang akan menggunakan kernel sokongan jangka panjang (LTS) secara lalai."),
   ("Terminal inside the installer", "The terminal in the installer is not limited. It will only be for network commands such as ping. Commands that could break the installer and any installation of software will be blocked, and other apps cannot be opened from it.",
    "Terminal dalam pemasang", "Terminal dalam pemasang tidak dihadkan. Ia hanya akan untuk perintah rangkaian seperti ping. Perintah yang boleh merosakkan pemasang dan sebarang pemasangan perisian akan disekat, dan app lain tidak boleh dibuka daripadanya."),
   ("Filesystem and manual installation", "The installer uses Btrfs only (the technical exceptions are the small boot partitions). Manual installation, for example with a second partition for your data, is supported and will be explained in the Help Center.",
    "Sistem fail dan pemasangan manual", "Pemasang hanya menggunakan Btrfs (pengecualian teknikal ialah partition boot yang kecil). Pemasangan manual, contohnya dengan partition kedua untuk data anda, disokong dan akan diterangkan di Pusat Bantuan."),
   ("Pictures in the installer", "The preview pictures shown while installing look like advertisements. They are removed and replaced by simple, light activities while you wait.",
    "Gambar dalam pemasang", "Gambar pratonton yang dipaparkan semasa memasang kelihatan seperti iklan. Ia dibuang dan diganti dengan aktiviti ringan yang mudah sementara anda menunggu."),
   ("Graphics detection", "The installer will detect the graphics card (AMD and Intel) and install the right settings without you choosing. NVIDIA graphics are detected, but they are not supported, and a clear notice tells you so. Driver Manager shows the status. The limits for older cards are stated honestly.",
    "Pengesanan grafik", "Pemasang akan mengesan kad grafik (AMD dan Intel) dan memasang tetapan yang betul tanpa anda memilih. Grafik NVIDIA dikesan, tetapi tidak disokong, dan notis yang jelas memberitahu anda. Driver Manager menunjukkan statusnya. Had untuk kad yang lebih lama dinyatakan dengan jujur."),
  ]),
 ("Software and applications", "Software dan aplikasi",
  "These are the apps used to install, remove and update things. They are fixed through an update in Software.",
  "Ini ialah app yang digunakan untuk memasang, membuang dan mengemas kini. Ia dibaiki melalui kemas kini dalam Software.",
  [
   ("Steam and Discord cannot be uninstalled", "They are normal packages and should be removable, but Software blocks them. We are correcting the protection rule that is too strict, so you can remove Steam and Discord. Only the essential apps (such as Haruna and Gwenview) stay protected.",
    "Steam dan Discord tidak boleh dinyahpasang", "Ia pakej biasa dan sepatutnya boleh dibuang, tetapi Software menyekatnya. Kami membetulkan peraturan perlindungan yang terlalu ketat, supaya anda boleh membuang Steam dan Discord. Hanya app yang penting (seperti Haruna dan Gwenview) kekal dilindungi."),
   ("Search on an app page", "On an app&rsquo;s details page, searching for another app and pressing Enter does nothing, and the page stays on the first app. Search will work from every page.",
    "Carian pada halaman app", "Pada halaman butiran app, mencari app lain dan menekan Enter tidak berbuat apa-apa dan halaman kekal pada app pertama. Carian akan berfungsi daripada setiap halaman."),
   ("The Installed tab", "The Installed tab has no search of its own, cannot remove several apps at once, and removing one app takes too many steps. It will get a search for installed apps only, selection of several apps to remove together, and removal straight from the list.",
    "Tab Installed", "Tab Installed tiada carian sendiri, tidak boleh membuang beberapa app serentak, dan membuang satu app memerlukan terlalu banyak langkah. Ia akan mendapat carian untuk app terpasang sahaja, pemilihan beberapa app untuk dibuang bersama, dan pembuangan terus dari senarai."),
   ("Hiding the left menu", "The menu on the left cannot be hidden. You will be able to hide it and show it again, and the choice is remembered.",
    "Menyembunyikan menu kiri", "Menu di sebelah kiri tidak boleh disembunyikan. Anda akan boleh menyembunyikan dan memaparkannya semula, dan pilihan itu diingat."),
   ("Outdated Updates page", "The Updates page still shows wording from an older update mechanism (a banner about an update being tested and a count of updates that are waiting). That text is removed and the page is rewritten to describe the updates as they work now.",
    "Halaman Updates lapuk", "Halaman Updates masih menunjukkan teks daripada mekanisme kemas kini yang lama (sepanduk tentang kemas kini yang sedang diuji dan kiraan kemas kini yang menunggu). Teks itu dibuang dan halaman ditulis semula untuk menerangkan kemas kini seperti cara ia berfungsi sekarang."),
   ("Inexact update descriptions", "The description of an update in Software will state only what was updated. The longer, more detailed description is in What&rsquo;s New.",
    "Keterangan kemas kini tidak tepat", "Keterangan sesuatu kemas kini dalam Software akan menyatakan hanya apa yang dikemas kini. Keterangan yang lebih panjang dan terperinci ada di What&rsquo;s New."),
   ("Password prompts", "App Cleaner, Software and Driver Manager ask for your password. This will be removed in a safe way, limited to the fixed actions of our own helper. Anything outside those actions still needs your permission, and the change gets a security check.",
    "Permintaan kata laluan", "App Cleaner, Software dan Driver Manager meminta kata laluan anda. Ini akan dibuang dengan cara yang selamat, terhad kepada tindakan tetap helper kami sendiri. Apa-apa di luar tindakan itu masih memerlukan kebenaran anda, dan perubahan ini melalui semakan keselamatan."),
   ("Missing app icons", "Many apps have no icon. Every app that is shown will get a correct icon, with an official icon where it exists and a fallback that does not look odd.",
    "Ikon app yang hilang", "Banyak app tiada ikon. Setiap app yang dipaparkan akan mendapat ikon yang betul, dengan ikon rasmi jika ada dan ikon ganti yang tidak kelihatan janggal."),
   ("Apps from the AUR that fail to install", "Some apps fail to install because the packages they need are not installed first, and users had to open the terminal. Before installing, Software will read what the app needs, handle those requirements one by one, install the build tools and all requirements, and then build. It shows the list in plain language. If it still fails, you get a simple message and the system is not left half installed.",
    "App dari AUR yang gagal dipasang", "Sesetengah app gagal dipasang kerana pakej yang diperlukan tidak dipasang dahulu, dan pengguna terpaksa membuka terminal. Sebelum memasang, Software akan membaca apa yang diperlukan oleh app, menyelesaikan keperluan itu satu demi satu, memasang alat binaan dan semua keperluan, kemudian membina. Ia menunjukkan senarai dalam bahasa yang mudah. Jika masih gagal, anda mendapat mesej yang ringkas dan sistem tidak ditinggalkan separuh terpasang."),
   ("Warning for untrusted apps", "The warning for apps that are not trusted will be shown at most three times, and it asks you to read the information about the app and its publisher on the official website.",
    "Amaran app tidak dipercayai", "Amaran untuk app yang tidak dipercayai akan ditunjukkan paling banyak tiga kali, dan ia meminta anda membaca maklumat tentang app dan penerbitnya di laman web rasmi."),
   ("Restart now or later", "After an update that needs a restart, you will be able to choose Restart now or Restart later.",
    "Restart sekarang atau kemudian", "Selepas kemas kini yang memerlukan restart, anda akan boleh memilih Restart now atau Restart later."),
   ("Helium: start page", "The start page of Helium (a big clock, a search box that says Search with Google, a grid of shortcuts and a purple background) does not look good, and it follows Google even when you chose another search engine. It will be removed. The page you get from a new tab or the Home button will be the home page of the search engine you chose: with Google it is simply google.com. If you change the search engine, the page follows by itself. You can still change the page in the Helium settings, and Choutes Project adds no tracking for this.",
    "Helium: halaman permulaan", "Halaman permulaan Helium (jam besar, kotak carian yang tertulis Search with Google, grid pintasan dan latar ungu) tidak kelihatan cantik, dan ia mengikut Google walaupun anda memilih enjin carian lain. Ia akan dibuang. Halaman yang anda dapat daripada tab baharu atau butang Home ialah laman utama enjin carian yang anda pilih: dengan Google ia hanyalah google.com. Jika anda menukar enjin carian, halaman itu mengikutnya dengan sendirinya. Anda masih boleh menukar halaman itu dalam tetapan Helium, dan Choutes Project tidak menambah sebarang penjejakan untuk ini."),
  ]),
 ("Desktop and keyboard shortcuts", "Desktop dan shortcut papan kekunci",
  "These are the keyboard shortcuts of the desktop. They are fixed through an update in Software.",
  "Ini ialah shortcut papan kekunci desktop. Ia dibaiki melalui kemas kini dalam Software.",
  [
   ("Keyboard shortcuts people from Windows expect", "Ctrl+Shift+Esc does not open a task manager, and many other well-known shortcuts (Ctrl+Esc for the Start menu, Win+E, Win+R, Win+Tab, Win+Shift+S and more) do not do what people used to Windows expect. Ctrl+Shift+Esc will open the Task Manager, and the familiar shortcuts will work the same way wherever the desktop has a matching action. If a shortcut did something else before, that action moves to another shortcut and is not lost. Shortcuts you changed yourself are kept, and a page of shortcuts will let you go back to the original ones with one click.",
    "Shortcut papan kekunci yang dijangka pengguna Windows", "Ctrl+Shift+Esc tidak membuka pengurus tugas, dan banyak shortcut terkenal yang lain (Ctrl+Esc untuk menu Start, Win+E, Win+R, Win+Tab, Win+Shift+S dan lain-lain) tidak melakukan apa yang dijangka oleh pengguna yang biasa dengan Windows. Ctrl+Shift+Esc akan membuka Task Manager, dan shortcut yang biasa akan berfungsi dengan cara yang sama di mana-mana desktop mempunyai tindakan yang sepadan. Jika sesuatu shortcut melakukan perkara lain sebelum ini, tindakan itu dipindahkan ke shortcut lain dan tidak hilang. Shortcut yang anda ubah sendiri dikekalkan, dan satu halaman shortcut akan membolehkan anda kembali kepada yang asal dengan satu klik."),
  ]),
 ("Driver Manager", "Driver Manager",
  "This app finds your hardware and its drivers. It is fixed through an update in Software.",
  "App ini mengesan perkakasan anda dan driver-nya. Ia dibaiki melalui kemas kini dalam Software.",
  [
   ("Scan that never finishes", "On some PCs it shows &ldquo;Getting to know your hardware...&rdquo; right after opening and never finishes (reported on a Dell i5-6200U). We are finding which scan step does not return, fixing it, adding a time limit to every step and showing a clear status or error instead of an endless loading screen. The app stays usable even if one step fails.",
    "Imbasan yang tidak pernah selesai", "Pada sesetengah PC ia memaparkan &ldquo;Getting to know your hardware...&rdquo; sebaik sahaja dibuka dan tidak pernah selesai (dilaporkan pada Dell i5-6200U). Kami mencari langkah imbasan yang tidak kembali, membaikinya, menambah had masa pada setiap langkah dan memaparkan status atau ralat yang jelas ganti skrin pemuatan yang tidak berkesudahan. App kekal boleh digunakan walaupun satu langkah gagal."),
   ("Categories that do not make sense", "Clicking a category such as Wi-Fi only shows drivers whose name contains that word, the chips mix devices with functions, and some types are missing. Categories will follow the type of device (for example Graphics, Wi-Fi, Bluetooth, Audio, Ethernet, Printers and Scanners, Input and Controllers, Webcams and Firmware), and a click shows every device of that type.",
    "Kategori yang tidak logik", "Mengklik kategori seperti Wi-Fi hanya menunjukkan driver yang namanya mengandungi perkataan itu, cip mencampurkan peranti dengan fungsi, dan sesetengah jenis tiada. Kategori akan mengikut jenis peranti (contohnya Graphics, Wi-Fi, Bluetooth, Audio, Ethernet, Printers and Scanners, Input and Controllers, Webcams dan Firmware), dan satu klik menunjukkan semua peranti jenis itu."),
   ("Hardware status and driver updates", "There is no hardware status and no place that is dedicated to driver updates (firmware, USB Wi-Fi drivers and graphics status). The app is redesigned to show them, without asking for a password.",
    "Status perkakasan dan kemas kini driver", "Tiada status perkakasan dan tiada tempat khusus untuk kemas kini driver (firmware, driver Wi-Fi USB dan status grafik). App direka semula untuk menunjukkannya, tanpa meminta kata laluan."),
 ("Printer: missing components", "Printer is incomplete, so users cannot print their work. Only part of the printing software is in place. The print server, filters, printer drivers, automatic discovery of network printers, the services that must be running, user permissions, and printing from Flatpak and Windows apps (Wine) are being checked and completed. The goal is that a USB or network printer is found and set up from Driver Manager, a test page prints, and &ldquo;Print to PDF&rdquo; is always available, without the terminal or a root password. Printers that are already set up are kept. We will say exactly which printers were tested and which were not.",
    "Pencetak: komponen tidak lengkap", "Pencetak tidak lengkap, jadi pengguna tidak boleh mencetak kerja mereka. Hanya sebahagian perisian pencetakan yang ada. Pelayan cetak, penapis, driver pencetak, penemuan automatik pencetak rangkaian, perkhidmatan yang mesti berjalan, kebenaran pengguna, dan pencetakan daripada app Flatpak dan Windows (Wine) sedang disemak dan dilengkapkan. Matlamatnya ialah pencetak USB atau rangkaian ditemui dan disediakan daripada Driver Manager, halaman ujian dicetak, dan &ldquo;Print to PDF&rdquo; sentiasa ada, tanpa terminal dan tanpa kata laluan root. Pencetak yang sudah disediakan dikekalkan. Kami akan menyatakan dengan tepat pencetak mana yang diuji dan mana yang tidak."),
  ]),
 ("Gaming and performance", "Permainan dan prestasi",
  "These affect games, Windows apps and how fast the system feels.",
  "Isu ini menjejaskan permainan, app Windows dan betapa lancarnya sistem.",
  [
   ("Gaming Mode notification", "The &ldquo;Gaming Mode on&rdquo; notification appeared so often that it filled the notification list. Both the on and the off notification are removed completely. Gaming Mode itself keeps working in the background.",
    "Notifikasi Gaming Mode", "Notifikasi &ldquo;Gaming Mode on&rdquo; muncul terlalu kerap sehingga memenuhi senarai notifikasi. Kedua-dua notifikasi hidup dan mati dibuang sepenuhnya. Gaming Mode terus berfungsi di latar belakang."),
   ("Windows App Support", "Double-clicking an .exe file shows a Launch / Cancel dialog. The file will run directly, as users expect. We are also testing several installers and Windows apps, and we will state the real limits of Windows app support honestly.",
    "Windows App Support", "Mengklik dua kali fail .exe memaparkan dialog Launch / Cancel. Fail itu akan berjalan terus, seperti yang dijangka pengguna. Kami juga menguji beberapa pemasang dan app Windows, dan akan menyatakan had sebenar sokongan app Windows dengan jujur."),
   ("Faugus Launcher shortcuts", "On some PCs (seen on an ASUS H61-E desktop, but not on a laptop) a game added to Faugus starts from the launcher but not from its shortcut in the application menu. We compare how the two start the game (environment, paths, working folder, Wayland or X11, graphics on older hardware), reproduce it on a virtual machine and fix the difference.",
    "Pintasan Faugus Launcher", "Pada sesetengah PC (dilihat pada desktop ASUS H61-E, tetapi tidak pada komputer riba) permainan yang ditambah ke Faugus bermula daripada launcher tetapi tidak daripada pintasannya dalam menu aplikasi. Kami membandingkan cara kedua-duanya memulakan permainan (persekitaran, laluan, folder kerja, Wayland atau X11, grafik pada perkakasan lama), menghasilkannya semula pada mesin maya dan membetulkan perbezaannya."),
   ("Lag on low-end PCs", "Some users with Intel laptops and 8 GB of RAM report slow app opening and lag. We are finding the real cause, including what runs in the background after login. We plan about five useful changes (memory handling, disk scheduling, background work that waits, power and graphics effects, and gaming settings), and we measure before and after, so we only claim an improvement that was actually measured.",
    "Lag pada PC berspesifikasi rendah", "Sesetengah pengguna dengan komputer riba Intel dan RAM 8 GB melaporkan app lambat dibuka dan lag. Kami mencari punca sebenar, termasuk apa yang berjalan di latar belakang selepas log masuk. Kami merancang kira-kira lima perubahan yang berguna (pengurusan memori, penjadualan cakera, kerja latar belakang yang ditangguhkan, kesan kuasa dan grafik, serta tetapan permainan), dan kami mengukur sebelum dan selepas, supaya kami hanya mendakwa peningkatan yang benar-benar diukur."),
  ]),
 ("Reset System and updates", "Reset System dan kemas kini",
  "These are about returning the system to a fresh state, and about how updates and error messages are handled.",
  "Ini tentang mengembalikan sistem kepada keadaan segar, dan tentang cara kemas kini dan mesej ralat dikendalikan.",
  [
   ("Reset System: invalid database", "On some PCs Reset System stops with the error &ldquo;invalid database &lsquo;choutes&rsquo;&rdquo;. One possibility is that the Choutes package repository is missing, damaged or not synchronised in that environment, but we are confirming the real cause. The error will not be hidden.",
    "Reset System: pangkalan data tidak sah", "Pada sesetengah PC, Reset System berhenti dengan ralat &ldquo;invalid database &lsquo;choutes&rsquo;&rdquo;. Satu kemungkinan ialah repositori pakej Choutes tiada, rosak atau belum disegerakkan dalam persekitaran itu, tetapi kami sedang mengesahkan punca sebenar. Ralat itu tidak akan disembunyikan."),
   ("Reset System: not enough free disk space", "On the same PCs it then stops with &ldquo;not enough free disk space&rdquo; even when the disk has plenty of room. We are checking temporary mount points, caches and how free space is reported, and we do not assume a hardware fault without proof. Free space will be checked before the reset starts, and if there really is not enough room, the message says so clearly.",
    "Reset System: ruang cakera tidak mencukupi", "Pada PC yang sama ia kemudian berhenti dengan &ldquo;not enough free disk space&rdquo; walaupun cakera mempunyai banyak ruang. Kami menyemak titik lekap sementara, cache dan cara ruang kosong dilaporkan, dan kami tidak menganggap kerosakan perkakasan tanpa bukti. Ruang kosong akan disemak sebelum reset bermula, dan jika ruang benar-benar tidak cukup, mesej akan menyatakannya dengan jelas."),
   ("Reset System: screens and steps", "The page stays the same with small technical text while it works, and the warning asks you to type &ldquo;reset&rdquo;. The warning will be shown three times at most and no typing is needed. After you press Reset This Computer, a full page with the mascot says to please wait, and the computer restarts by itself when it is done.",
    "Reset System: skrin dan langkah", "Halaman kekal sama dengan teks teknikal yang kecil semasa ia bekerja, dan amaran meminta anda menaip &ldquo;reset&rdquo;. Amaran akan ditunjukkan paling banyak tiga kali dan tiada penaipan diperlukan. Selepas anda menekan Reset This Computer, halaman penuh dengan maskot meminta anda menunggu, dan komputer dimulakan semula sendiri apabila siap."),
   ("Report-a-bug message in What&rsquo;s New", "What&rsquo;s New has no permanent message about reporting bugs. It will always include a message that bug reports are welcome, with links to GitHub and Discord (with the real Discord icon).",
    "Mesej lapor bug dalam What&rsquo;s New", "What&rsquo;s New tiada mesej tetap tentang melaporkan bug. Ia akan sentiasa mengandungi mesej bahawa laporan bug dialu-alukan, dengan pautan ke GitHub dan Discord (dengan ikon Discord yang sebenar)."),
   ("Raw technical errors", "Plain package manager text such as &ldquo;failed to commit transaction&rdquo; is shown to normal users. Every What&rsquo;s New window and error window will use plain language, with a button to open or copy the technical details and a Try again option.",
    "Ralat teknikal mentah", "Teks pengurus pakej yang mentah seperti &ldquo;failed to commit transaction&rdquo; ditunjukkan kepada pengguna biasa. Setiap tetingkap What&rsquo;s New dan tetingkap ralat akan menggunakan bahasa yang mudah, dengan butang untuk membuka atau menyalin butiran teknikal dan pilihan Try again."),
   ("When What&rsquo;s New opens", "What&rsquo;s New can be found and opened at any time. It will not be searchable anywhere (app menu, search, Software, shortcuts or desktop icons). The updater opens it once per update for each user account, only after the update has finished.",
    "Bila What&rsquo;s New dibuka", "What&rsquo;s New boleh dicari dan dibuka pada bila-bila masa. Ia tidak akan boleh dicari di mana-mana (menu app, carian, Software, pintasan atau ikon desktop). Pengemas kini membukanya sekali bagi setiap kemas kini untuk setiap akaun pengguna, hanya selepas kemas kini selesai."),
   ("Updates that do not always finish", "An update is not guaranteed to finish on every PC. The updater will confirm that the update succeeded (the new version is recorded), try again if it is interrupted, show What&rsquo;s New only when it succeeded, and never leave the system half updated. We will test it from the real state of 2026.11.14, with an interrupted update, with users who skipped several updates and with a second user account.",
    "Kemas kini yang tidak sentiasa selesai", "Kemas kini tidak dijamin selesai pada setiap PC. Pengemas kini akan mengesahkan bahawa kemas kini berjaya (versi baharu direkodkan), mencuba semula jika terputus, memaparkan What&rsquo;s New hanya jika berjaya, dan tidak meninggalkan sistem separuh dikemas kini. Kami akan mengujinya daripada keadaan sebenar 2026.11.14, dengan kemas kini yang terganggu, dengan pengguna yang melangkau beberapa kemas kini dan dengan akaun pengguna kedua."),
  ]),
 ("Website and Help Center", "Laman web dan Pusat Bantuan",
  "These are corrected on the websites after they are checked. No update is needed on your computer.",
  "Ini dibetulkan di laman web selepas disemak. Tiada kemas kini diperlukan pada komputer anda.",
  [
   ("Step numbers overlap icons on mobile", "On narrow screens the number badges in &ldquo;From download to desktop&rdquo; overlap the corner of the icon circles. They will be fixed on every mobile width.",
    "Nombor langkah bertindih dengan ikon pada mobile", "Pada skrin sempit, lencana nombor dalam &ldquo;From download to desktop&rdquo; bertindih dengan sudut bulatan ikon. Ia akan dibaiki pada setiap lebar mobile."),
   ("Large empty gap on mobile", "There is a large empty strip above the INSTALL section on mobile. The spacing will be fixed and tested on several mobile widths.",
    "Jalur kosong yang besar pada mobile", "Terdapat jalur kosong yang besar di atas bahagian INSTALL pada mobile. Jarak akan dibaiki dan diuji pada beberapa lebar mobile."),
   ("Inexact statements on the website", "Some statements, for example &ldquo;one image for every PC&rdquo; and &ldquo;online or offline&rdquo;, are not exactly true for every PC. The real ISO size is used, and each claim is rewritten so that it is true, including exceptions such as unsupported NVIDIA graphics.",
    "Pernyataan tidak tepat di laman web", "Sesetengah pernyataan, contohnya &ldquo;one image for every PC&rdquo; dan &ldquo;online or offline&rdquo;, tidak benar sepenuhnya untuk setiap PC. Saiz ISO sebenar digunakan, dan setiap dakwaan ditulis semula supaya benar, termasuk pengecualian seperti grafik NVIDIA yang tidak disokong."),
   ("Discord icon", "The Discord link uses a message icon. It will use the real Discord icon on the website, in the Help Center and in the apps.",
    "Ikon Discord", "Pautan Discord menggunakan ikon mesej. Ia akan menggunakan ikon Discord yang sebenar di laman web, Pusat Bantuan dan app."),
   ("Outdated links", "Some links are wrong or outdated, for example the home page link on package pages that points to /os. Every link on all pages is checked and corrected.",
    "Pautan lapuk", "Sesetengah pautan salah atau lapuk, contohnya pautan laman utama pada halaman pakej yang menuju ke /os. Setiap pautan pada semua halaman disemak dan dibetulkan."),
   ("Cookie and preferences notice", "The notice in the lower left corner is cut off at the left edge of the screen and covers content. It will be fully visible and will not cover content, on desktop and on mobile.",
    "Notis kuki dan keutamaan", "Notis di penjuru kiri bawah terpotong di tepi kiri skrin dan menutup kandungan. Ia akan kelihatan sepenuhnya dan tidak menutup kandungan, pada desktop dan mobile."),
   ("Text on package pages", "The text &ldquo;On Choutes Project&rdquo; and the instruction using pacman -Qi on package pages were written for the cancelled atomic plan. They are checked against the real system and rewritten where needed.",
    "Teks pada halaman pakej", "Teks &ldquo;On Choutes Project&rdquo; dan arahan yang menggunakan pacman -Qi pada halaman pakej ditulis untuk rancangan atomic yang dibatalkan. Ia disemak dengan sistem sebenar dan ditulis semula jika perlu."),
   ("Inaccurate information across the website", "The whole website is checked, and every inaccurate statement is corrected (supported hardware, the notice about UEFI and BIOS, that NVIDIA is not supported, the sponsors and the download links, with SourceForge as the main place).",
    "Maklumat tidak tepat di seluruh laman web", "Seluruh laman web disemak, dan setiap pernyataan yang tidak tepat dibetulkan (perkakasan yang disokong, notis tentang UEFI dan BIOS, bahawa NVIDIA tidak disokong, penaja dan pautan muat turun, dengan SourceForge sebagai tempat utama)."),
   ("Privacy wording", "The statement that there is no tracking and no ads must match what really happens. Anything that is counted or stored, such as view counts that do not track individuals and a username stored in your browser, will be described honestly on the privacy page.",
    "Perkataan privasi", "Pernyataan bahawa tiada penjejakan dan tiada iklan mesti sepadan dengan apa yang benar-benar berlaku. Apa-apa yang dikira atau disimpan, seperti kiraan paparan yang tidak menjejak individu dan nama pengguna yang disimpan dalam pelayar anda, akan diterangkan dengan jujur pada halaman privasi."),
   ("Help Center: stretched pictures", "On some pages the pictures are stretched or squeezed. Every page is audited and fixed, on desktop and on mobile.",
    "Pusat Bantuan: gambar diregangkan", "Pada sesetengah halaman, gambar diregangkan atau dimampatkan. Setiap halaman diaudit dan dibaiki, pada desktop dan mobile."),
   ("Help Center: wrong minimum RAM", "The Help Center says the minimum RAM is 3 GB. The correct minimum is 4 GB. The other requirements (processor and disk space) are checked with real tests, not guessed.",
    "Pusat Bantuan: RAM minimum salah", "Pusat Bantuan menyatakan RAM minimum ialah 3 GB. Yang betul ialah 4 GB. Keperluan lain (pemproses dan ruang cakera) disemak dengan ujian sebenar, bukan diagak."),
   ("Help Center: the 60-second restart", "The text &ldquo;the system will restart automatically in 60 seconds&rdquo; is unclear. It will be rewritten correctly: you choose Restart now or Restart later.",
    "Pusat Bantuan: restart 60 saat", "Teks &ldquo;sistem akan restart secara automatik dalam 60 saat&rdquo; tidak jelas. Ia akan ditulis semula dengan betul: anda memilih Restart now atau Restart later."),
   ("Help Center: every page is reread", "Every Help Center page is read again, old information is removed, and what is missing is added: gaming guides, automatic mounting of a second disk, manual installation, backing up files before a new installation, Ventoy, Windows apps and their honest limits, Reset System, the boot menu key, boot recovery, Secure Boot, unsupported NVIDIA graphics and the exact system requirements.",
    "Pusat Bantuan: setiap halaman dibaca semula", "Setiap halaman Pusat Bantuan dibaca semula, maklumat lama dibuang, dan yang tiada ditambah: panduan permainan, pelekapan automatik cakera kedua, pemasangan manual, sandaran fail sebelum pemasangan baharu, Ventoy, app Windows dan had jujurnya, Reset System, kekunci menu boot, pemulihan boot, Secure Boot, grafik NVIDIA yang tidak disokong dan keperluan sistem yang tepat."),
  ]),
 ("Security and system reliability", "Keselamatan dan kebolehpercayaan sistem",
  "Additional fixes and improvements that keep the system consistent and honest.",
  "Pembaikan dan penambahbaikan tambahan yang memastikan sistem konsisten dan jujur.",
  [
   ("Wallpaper file names in Malay", "103 wallpaper files use Malay words in their names (for example cerah, gelap, cahaya, gelombang, kontur and bintang). All system file names will be in English, and every reference (theme, default settings, packages and websites) is updated so that the default wallpaper that follows light and dark still works and nothing breaks.",
    "Nama fail wallpaper dalam Bahasa Melayu", "103 fail wallpaper menggunakan perkataan Melayu pada namanya (contohnya cerah, gelap, cahaya, gelombang, kontur dan bintang). Semua nama fail sistem akan dalam Bahasa Inggeris, dan setiap rujukan (tema, tetapan lalai, pakej dan laman web) dikemas kini supaya wallpaper lalai yang mengikut cerah dan gelap masih berfungsi dan tiada yang rosak."),
   ("Old name in package details", "The old name ChoutesOS still appears in the package details of the wallpapers (&ldquo;Conflicts with&rdquo; and &ldquo;Replaces&rdquo;). It is removed from the new packages and from the website. The old name is explained only once, as &ldquo;Formerly ChoutesOS&rdquo;.",
    "Nama lama dalam butiran pakej", "Nama lama ChoutesOS masih muncul dalam butiran pakej wallpaper (&ldquo;Conflicts with&rdquo; dan &ldquo;Replaces&rdquo;). Ia dibuang daripada pakej baharu dan daripada laman web. Nama lama diterangkan sekali sahaja, sebagai &ldquo;Formerly ChoutesOS&rdquo;."),
   ("Final security check", "Before release we scan the repository, the packages, the scripts and the ISO to confirm that no secret keys or private links are included. The aim is that this release has no telemetry.",
    "Semakan keselamatan akhir", "Sebelum pelepasan, kami mengimbas repositori, pakej, skrip dan ISO untuk memastikan tiada kunci rahsia atau pautan peribadi disertakan. Matlamatnya ialah pelepasan ini tiada telemetri."),
   ("Appearance quality", "Some icons and screens look unfinished. Every screen and icon is checked against a quality checklist, in light and dark mode.",
    "Kualiti rupa", "Sesetengah ikon dan skrin kelihatan belum siap. Setiap skrin dan ikon disemak dengan senarai semak kualiti, dalam mod cerah dan gelap."),
   ("Claims without proof", "We will not say that something works, is faster or is more stable without a real test. We will say what was tested, where, and what was not.",
    "Dakwaan tanpa bukti", "Kami tidak akan menyatakan sesuatu berfungsi, lebih laju atau lebih stabil tanpa ujian sebenar. Kami akan menyatakan apa yang diuji, di mana, dan apa yang belum."),
  ]),
]
BUG_TOTAL = sum(len(g[4]) for g in BUG_GROUPS)
assert BUG_TOTAL == 61, BUG_TOTAL
_flat = [it for g in BUG_GROUPS for it in g[4]]
WIFI_NO = 1 + next(i for i, it in enumerate(_flat) if it[0].startswith("Wi-Fi during installation"))

bug_html = []
_n = 1
for h_en, h_ms, i_en, i_ms, items in BUG_GROUPS:
    bug_html.append(b("h3", f"{h_en} ({len(items)})", f"{h_ms} ({len(items)})"))
    bug_html.append(b("p", i_en, i_ms))
    bug_html.append(f'<ol start="{_n}" style="padding-left:1.8em">')
    for te, de, tm, dm in items:
        bug_html.append(b("li", f"<strong>{te}.</strong> {de}", f"<strong>{tm}.</strong> {dm}"))
    bug_html.append("</ol>")
    _n += len(items)
BUGS_HTML = "\n    ".join(bug_html)
AREA_EN = "; ".join(f"{g[0].lower()} ({len(g[4])})" for g in BUG_GROUPS)
AREA_MS = "; ".join(f"{g[1].lower()} ({len(g[4])})" for g in BUG_GROUPS)

whats_new = f"""<section class="page-head">
  {mesh()}<div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    {b("span", "What's new", "Apa yang baharu", 'class="eyebrow"')}
    {b("h1", f"Version {UPDATE_VERSION} is available", f"Versi {UPDATE_VERSION} sudah tersedia")}
    {b("p", f"Update in Software. {BUG_TOTAL - 1} of the {BUG_TOTAL} identified bugs are fixed; one still affects some PCs.", f"Kemas kini dalam Software. {BUG_TOTAL - 1} daripada {BUG_TOTAL} pepijat yang dikenal pasti telah dibaiki; satu masih menjejaskan sesetengah PC.", 'class="lead"')}
  </div>
</section>
<section class="section white">
  <div class="wrap news-list">
    {NOTICE_BOX_PLAIN}
    {NEWHERE_BOX}
    {b("h2", "See how it looks", "Lihat rupanya")}
    {b("p", f"Pictures of the installer, the first start, and the applications of version {UPDATE_VERSION}.", f"Gambar pemasang, permulaan pertama dan aplikasi versi {UPDATE_VERSION}.")}
    <p><a class="btn btn-outline" href="preview-2026.11.21.html">{t(f"Preview of {UPDATE_VERSION}", f"Pratonton {UPDATE_VERSION}")}{svg(I["arrow"])}</a></p>
    {b("h2", "About the update", "Tentang kemas kini")}
    {b("p", f"Version {UPDATE_VERSION} is available now. {BUG_TOTAL - 1} of the {BUG_TOTAL} bugs that were identified in Choutes Project {VERSION} are fixed, to improve the stability, reliability, compatibility and overall experience of the system. They covered these areas: {AREA_EN}. The one that is not fixed yet is the Wi-Fi password in the installer (number {WIFI_NO} in the list). The full list is below.", f"Versi {UPDATE_VERSION} sudah tersedia sekarang. {BUG_TOTAL - 1} daripada {BUG_TOTAL} pepijat yang dikenal pasti dalam Choutes Project {VERSION} telah dibaiki, untuk meningkatkan kestabilan, kebolehpercayaan, keserasian dan pengalaman keseluruhan sistem. Ia meliputi beberapa bahagian: {AREA_MS}. Yang belum dibaiki ialah kata laluan Wi-Fi dalam pemasang (nombor {WIFI_NO} dalam senarai). Senarai penuh ada di bawah.")}
    {b("h3", "How to update", "Cara mengemas kini")}
    {b("p", f"If you use Choutes Project {VERSION}, open <strong>Software</strong> and update. A fresh installation is not required, and there is no need to download a new ISO.", f"Jika anda menggunakan Choutes Project {VERSION}, buka <strong>Software</strong> dan kemas kini. Pemasangan baharu tidak diperlukan, dan anda tidak perlu memuat turun ISO baharu.")}
    {b("h3", "Installing for the first time", "Memasang buat kali pertama")}
    {b("p", f"The ISO of the new version is not available yet. For now you can still use the {VERSION} ISO. We recommend the <strong>online installer</strong>. If you use the offline installer, update afterwards in <strong>Software</strong>. The fixes for the installer itself (such as Wi-Fi during installation) arrive only with the new ISO, which will be announced when it is ready.", f"ISO versi baharu belum tersedia buat masa ini. Buat masa ini anda masih boleh menggunakan ISO {VERSION}. Kami mengesyorkan <strong>pemasang dalam talian (online installer)</strong>. Jika anda menggunakan pemasang luar talian (offline installer), kemas kini selepas itu dalam <strong>Software</strong>. Pembaikan untuk pemasang itu sendiri (seperti Wi-Fi semasa pemasangan) hanya sampai bersama ISO baharu, yang akan diumumkan apabila ia sedia.")}
    {b("h2", "Our own kernel", "Kernel kami sendiri")}
    <p>{t('Choutes Project no longer uses XanMod. It has its own kernels, built from <a href="https://github.com/Frogging-Family/linux-tkg" target="_blank" rel="noopener">linux-tkg</a> by Frogging-Family: <code>linux-choutesproject</code> (the newest stable series, currently 7.3, built for x86-64-v3: Intel Haswell and newer, AMD Ryzen and newer) and <code>linux-choutesproject-lts</code> (the long-term series, currently 6.18, built for every 64-bit x86 processor, including older ones without AVX2). Choutes Project picks the kernel that matches the processor, and the Arch Linux <code>linux-lts</code> kernel stays installed as a fallback in the boot menu.', 'Choutes Project tidak lagi menggunakan XanMod. Ia mempunyai kernel sendiri, dibina daripada <a href="https://github.com/Frogging-Family/linux-tkg" target="_blank" rel="noopener">linux-tkg</a> oleh Frogging-Family: <code>linux-choutesproject</code> (siri stabil terbaharu, kini 7.3, dibina untuk x86-64-v3: Intel Haswell dan lebih baharu, AMD Ryzen dan lebih baharu) dan <code>linux-choutesproject-lts</code> (siri jangka panjang, kini 6.18, dibina untuk setiap pemproses x86 64-bit, termasuk yang lebih lama tanpa AVX2). Choutes Project memilih kernel yang sepadan dengan pemproses, dan kernel Arch Linux <code>linux-lts</code> kekal dipasang sebagai sandaran dalam menu boot.')}</p>
    <p>{t('Every setting and the build files are public in the <a href="https://github.com/Choutes-Project/linux-choutesproject" target="_blank" rel="noopener">linux-choutesproject</a> repository on GitHub. These kernels are new, and we do not claim speed until it has been measured with benchmarks that can be repeated.', 'Setiap tetapan dan fail binaan terbuka di repositori <a href="https://github.com/Choutes-Project/linux-choutesproject" target="_blank" rel="noopener">linux-choutesproject</a> di GitHub. Kernel ini baharu, dan kami tidak mendakwa kelajuan sehingga ia diukur dengan penanda aras yang boleh diulang.')}</p>
    {b("h2", "This website shows an older version", "Laman web ini menunjukkan versi lama")}
    {b("p", "All screenshots and pictures of the desktop on this website, and the descriptions next to them, show an older version. The newest version is completely different. We will update this website, the Help Center and everything else on Saturday, 28 November 2026, or later.", "Semua tangkapan skrin dan gambar desktop di laman web ini, serta penerangan di sebelahnya, menunjukkan versi lama. Versi terbaharu berbeza sepenuhnya. Kami akan mengemas kini laman web ini, Pusat Bantuan dan segala-galanya pada hari Sabtu, 28 November 2026, atau lebih lewat.")}
    {b("h2", f"The {BUG_TOTAL} bugs that were reported", f"{BUG_TOTAL} pepijat yang dilaporkan")}
    {b("p", "All are fixed except one: the Wi-Fi problem in the installer, marked below, still happens on some PCs. The numbers run from 1 to " + str(BUG_TOTAL) + " across the groups. The descriptions below were written when the bugs were reported, so some of them describe the plan for the fix.", "Semuanya telah dibaiki kecuali satu: masalah Wi-Fi dalam pemasang, yang ditanda di bawah, masih berlaku pada sesetengah PC. Nombor berjalan dari 1 hingga " + str(BUG_TOTAL) + " merentasi kumpulan. Penerangan di bawah ditulis semasa pepijat dilaporkan, jadi sebahagiannya menerangkan rancangan pembaikan.")}
    {BUGS_HTML}
    {b("p", "If your problem is not on this list, please report it. Every report helps us fix the right thing first.", "Jika masalah anda tiada dalam senarai ini, sila laporkannya. Setiap laporan membantu kami membaiki perkara yang betul dahulu.")}
    {b("h2", "If you use version " + VERSION, "Jika anda menggunakan versi " + VERSION)}
    {b("p", f"Open Software and update to {UPDATE_VERSION}. There is no need to reinstall the operating system or to download a new ISO.", f"Buka Software dan kemas kini ke {UPDATE_VERSION}. Anda tidak perlu memasang semula sistem pengendalian atau memuat turun ISO baharu.")}
    {b("h2", "What is happening with the rolling release", "Apa yang berlaku dengan rolling release")}
    {b("p", "After further consideration, the planned transition from a rolling release to an atomic system is cancelled. Choutes Project stays on the rolling release model for the time being.", "Selepas pertimbangan lanjut, peralihan daripada rolling release kepada sistem atomic yang dirancang telah dibatalkan. Choutes Project kekal pada model rolling release buat masa ini.")}
    {b("h3", "Why", "Mengapa")}
    {b("p", 'We looked at <a href="https://github.com/arkanelinux/arkdep" target="_blank" rel="noopener">Arkdep</a> as a possible foundation for the atomic model. Arkdep is still under active development and its code has not been thoroughly tested, so breaking changes and unresolved issues may still occur. For now, we prefer to focus on stability and on improving the existing system.', 'Kami meneliti <a href="https://github.com/arkanelinux/arkdep" target="_blank" rel="noopener">Arkdep</a> sebagai asas yang mungkin untuk model atomic. Arkdep masih dalam pembangunan aktif dan kodnya belum diuji dengan teliti, jadi perubahan yang memecahkan dan masalah yang belum selesai mungkin masih berlaku. Buat masa ini, kami memilih untuk fokus pada kestabilan dan memperbaiki sistem sedia ada.')}
    {b("h2", "Follow the news and report a problem", "Ikuti berita dan laporkan masalah")}
    <p>{t(f'We will announce the new ISO on this website and on <a href="{DISCORD}" target="_blank" rel="noopener">Discord</a>. If you find a bug that is not listed, tell us in the #bug-reports channel on Discord or at <a href="mailto:{EMAIL}">{EMAIL}</a>, so we can fix it. Thank you for your patience and for helping to improve Choutes Project.', f'Kami akan mengumumkan ISO baharu di laman web ini dan di <a href="{DISCORD}" target="_blank" rel="noopener">Discord</a>. Jika anda jumpa pepijat yang tidak disenaraikan, beritahu kami di saluran #bug-reports di Discord atau di <a href="mailto:{EMAIL}">{EMAIL}</a>, supaya kami boleh membaikinya. Terima kasih atas kesabaran anda dan kerana membantu memperbaiki Choutes Project.')}</p>
    {b("h2", "Downloads", "Muat turun")}
    {b("p", f"For now, all downloads are on SourceForge, and the ISO is version {VERSION}. The Download button of our websites opens the SourceForge download. When the ISO of the new version is released, other download options will be shown again.", f"Buat masa ini, semua muat turun berada di SourceForge, dan ISO ialah versi {VERSION}. Butang Muat turun di laman web kami membuka muat turun dari SourceForge. Apabila ISO versi baharu dikeluarkan, pilihan muat turun lain akan dipaparkan semula.")}
    {b("p", f"Check the file after the download: the SHA-256 checksum on the Download page must match the checksum of the file you got ({SHA[:12]}&hellip;).", f"Semak fail selepas muat turun: checksum SHA-256 di halaman Muat turun mesti sama dengan checksum fail yang anda dapat ({SHA[:12]}&hellip;).")}
    {b("h2", "Questions?", "Soalan?")}
    <p>{t(f'Ask us on <a href="{DISCORD}" target="_blank" rel="noopener">Discord</a> or write to <a href="mailto:{EMAIL}">{EMAIL}</a>.', f'Tanya kami di <a href="{DISCORD}" target="_blank" rel="noopener">Discord</a> atau tulis kepada <a href="mailto:{EMAIL}">{EMAIL}</a>.')}</p>
  </div>
</section>"""
page(OUT, "whats-new.html", "What's new", "Apa yang baharu",
     f"Choutes Project {UPDATE_VERSION} is available through Software, and {BUG_TOTAL - 1} of the {BUG_TOTAL} identified bugs are fixed; the Wi-Fi problem in the installer is not fixed yet. The ISO of the new version is not available yet.", whats_new)

PREVIEW_ROWS = [
    ('installer', 813, ('Installer', 'Pemasang'), ('Install in eight steps', 'Pasang dalam lapan langkah'), ('The installer shows all steps on the left: Welcome, Network, Location, Keyboard, Partitions, Summary, Install, and Finish. On step 7 the system is copied to the disk, then the newest updates, the kernel for your processor, and your applications from Flathub are installed. You can open a web browser while you wait. Known issue: on some PCs the installer reports a wrong Wi-Fi password although it is correct. The same network connects normally after the installation.', 'Pemasang menunjukkan semua langkah di sebelah kiri: Welcome, Network, Location, Keyboard, Partitions, Summary, Install dan Finish. Pada langkah 7, sistem disalin ke cakera, kemudian kemas kini terbaharu, kernel untuk pemproses anda dan aplikasi anda dari Flathub dipasang. Anda boleh membuka pelayar web sementara menunggu. Masalah diketahui: pada sesetengah PC, pemasang melaporkan kata laluan Wi-Fi salah walaupun betul. Rangkaian yang sama boleh disambungkan seperti biasa selepas pemasangan.'), 'The installer at step 7 of 8, copying Choutes Project'),
    ('setup-welcome', 815, ('First start', 'Mula kali pertama'), ('A few steps and your computer is ready', 'Beberapa langkah dan komputer anda sedia'), ('After the installation, a short setup starts the first time you turn the computer on. Press Begin Setup.', 'Selepas pemasangan, setup ringkas bermula apabila anda menghidupkan komputer buat kali pertama. Tekan Begin Setup.'), 'Welcome to Choutes Project, with the Begin Setup button'),
    ('setup-use', 821, ('First start', 'Mula kali pertama'), ('Gaming, Daily Use, or Both', 'Gaming, Daily Use atau Both'), ('Tell Choutes Project what the computer is for. Both (recommended) keeps everything installed. Gaming leaves out the office suite. Daily Use removes the gaming tools, and Windows App Support stays for your Windows programs. You can add or remove applications any time in Software.', 'Beritahu Choutes Project komputer ini untuk apa. Both (disyorkan) mengekalkan semuanya. Gaming membuang suite pejabat. Daily Use membuang alat permainan, dan Windows App Support kekal untuk program Windows anda. Anda boleh tambah atau buang aplikasi pada bila-bila masa dalam Software.'), 'Setup page: Gaming, Daily Use, or Both'),
    ('setup-sign-in', 813, ('First start', 'Mula kali pertama'), ('Picture, clock, and sign-in', 'Gambar, jam dan log masuk'), ('Choose a picture for your account, the clock (like your region, 12-hour, or 24-hour), and whether the computer signs in by itself. Automatic sign-in is off until you turn it on, and you can change it any time in Welcome.', 'Pilih gambar untuk akaun anda, jam (ikut rantau anda, 12 jam atau 24 jam), dan sama ada komputer log masuk sendiri. Log masuk automatik tidak aktif sehingga anda menghidupkannya, dan boleh diubah bila-bila masa dalam Welcome.'), 'Setup page: picture, clock, and automatic sign-in'),
    ('welcome', 817, ('Welcome', 'Welcome'), ('Everything for your computer, in one place', 'Segalanya untuk komputer anda, di satu tempat'), ('Welcome is the first window on the desktop. It shows the version (2026.11.21), the kernel, and KDE Plasma 6.8.2, with buttons to check for updates and to get apps and games. Below are cards for updates, graphics, storage, and memory, and the Performance switch: Automatic, Everyday, or Gaming.', 'Welcome ialah tetingkap pertama di desktop. Ia menunjukkan versi (2026.11.21), kernel dan KDE Plasma 6.8.2, dengan butang untuk menyemak kemas kini serta mendapatkan aplikasi dan permainan. Di bawahnya ada kad untuk kemas kini, grafik, storan dan memori, serta pilihan Performance: Automatic, Everyday atau Gaming.'), 'The Welcome window of Choutes Project 2026.11.21'),
    ('menu-dark', 813, ('Desktop', 'Desktop'), ('The application menu', 'Menu aplikasi'), ('Favourites has Helium Browser, Dolphin, Software, Steam, Spotify, Kate, and System Settings. The categories are on the left, and Sleep, Restart, and Shut Down are at the bottom.', 'Favourites mempunyai Helium Browser, Dolphin, Software, Steam, Spotify, Kate dan System Settings. Kategori ada di sebelah kiri, dan Sleep, Restart serta Shut Down di bawah.'), 'The application menu on the dark desktop'),
    ('files', 814, ('Desktop', 'Desktop'), ('Files', 'Fail'), ('Dolphin is the file manager. It opens in your home folder, and the USB drive of the installer shows under Removable Devices.', 'Dolphin ialah pengurus fail. Ia dibuka dalam folder home anda, dan pemacu USB pemasang kelihatan di bawah Removable Devices.'), 'Dolphin showing the home folder'),
    ('software', 816, ('Software', 'Software'), ('Find it, install it', 'Cari, pasang'), ('Software finds applications and games on Flathub and the AUR. It has a search bar, the categories Discover, Games, Create, Work, Internet, Develop, Learn, and Utilities, and the buttons Installed and Updates.', 'Software mencari aplikasi dan permainan di Flathub dan AUR. Ia ada bar carian, kategori Discover, Games, Create, Work, Internet, Develop, Learn dan Utilities, serta butang Installed dan Updates.'), "Software, with the editor's pick and the popular applications"),
    ('software-app', 816, ('Software', 'Software'), ('See the size before you install', 'Lihat saiz sebelum memasang'), ('The page of an application shows who made it, the size of the download and of the installation, its screenshots, and the Install button.', 'Halaman satu aplikasi menunjukkan siapa yang membuatnya, saiz muat turun dan pemasangan, tangkap layarnya, dan butang Install.'), 'The page of the application Bottles in Software'),
    ('game-center', 817, ('Game Center', 'Game Center'), ('Your games in one place', 'Permainan anda di satu tempat'), ('Game Center shows your Steam games and the game launchers: Steam, Faugus Launcher, Heroic, Lutris, Prism Launcher, Sober, ProtonPlus, and Bottles, each with an Open or Get button. The MangoHud overlay shows the frame rate in the corner of a game, and Shift+F12 hides it while you play.', 'Game Center menunjukkan permainan Steam anda dan pelancar permainan: Steam, Faugus Launcher, Heroic, Lutris, Prism Launcher, Sober, ProtonPlus dan Bottles, masing-masing dengan butang Open atau Get. Overlay MangoHud menunjukkan kadar bingkai di sudut permainan, dan Shift+F12 menyembunyikannya semasa anda bermain.'), 'Game Center with the game launchers'),
    ('drivers', 816, ('Drivers', 'Drivers'), ('Drivers that stay current', 'Pemacu yang sentiasa terkini'), ('Drivers checks the processor, the graphics, and the network against the latest drivers. Search for a printer, a controller, Wi-Fi, Bluetooth, a camera, and more.', 'Drivers menyemak pemproses, grafik dan rangkaian terhadap pemacu terkini. Cari pencetak, alat kawalan, Wi-Fi, Bluetooth, kamera dan banyak lagi.'), 'The Drivers window, with every device up to date'),
    ('kernel-manager', 818, ('Kernel', 'Kernel'), ('Choose your kernel', 'Pilih kernel anda'), ('Kernel Manager shows the kernel that runs now and lets you switch. The Choutes Project kernel is built for newer processors (Intel 4th generation, AMD Ryzen, and newer). The Choutes Project LTS kernel changes less often and works on every 64-bit processor, so it is the safe choice for older computers.', 'Kernel Manager menunjukkan kernel yang sedang berjalan dan membolehkan anda bertukar. Kernel Choutes Project dibina untuk pemproses yang lebih baharu (Intel generasi ke-4, AMD Ryzen dan lebih baharu). Kernel Choutes Project LTS jarang berubah dan berfungsi pada setiap pemproses 64-bit, jadi ia pilihan selamat untuk komputer lama.'), 'Kernel Manager, with the LTS kernel in use'),
    ('cleaner', 812, ('Cleaner', 'Cleaner'), ('Free up space safely', 'Kosongkan ruang dengan selamat'), ('Cleaner shows how full the disk is and clears old versions of packages, unused Flatpak runtimes, old system logs, and old thumbnails. Your own files are never touched.', 'Cleaner menunjukkan penggunaan cakera dan membersihkan versi lama pakej, runtime Flatpak yang tidak digunakan, log sistem lama dan thumbnail lama. Fail anda sendiri tidak pernah disentuh.'), 'Cleaner, with nothing to clear'),
    ('system-health', 814, ('Health', 'Kesihatan'), ('System Health', 'System Health'), ('System Health runs 11 checks (the system disk, updates, background services, kernel, restore points, memory, clock, internet, and more) and gives a score out of 100. What needs attention is shown first, with what helps.', 'System Health menjalankan 11 semakan (cakera sistem, kemas kini, perkhidmatan latar belakang, kernel, titik pulih, memori, jam, internet dan lain-lain) dan memberi markah daripada 100. Apa yang perlu perhatian dipaparkan dahulu, bersama cara membantu.'), 'System Health with a score of 100'),
    ('restore-points', 813, ('Safety', 'Keselamatan'), ('Go back to how it was', 'Kembali seperti dahulu'), ('Restore Points let you go back to how the system was before a change. One is made before an update or an installation, and you can make your own. Your files in your home folder never change.', 'Restore Points membolehkan anda kembali kepada keadaan sistem sebelum satu perubahan. Satu dibuat sebelum kemas kini atau pemasangan, dan anda boleh membuat sendiri. Fail anda dalam folder home tidak pernah berubah.'), 'Restore Points with a list of restore points'),
    ('reset-system', 813, ('Safety', 'Keselamatan'), ('Start over when you want to', 'Mula semula bila anda mahu'), ('Reset System starts over with a fresh Choutes Project, as if it was just installed. Everything on the computer is erased, so copy what you want to keep first. Nothing is erased until you confirm twice.', 'Reset System bermula semula dengan Choutes Project yang baharu, seolah-olah baru dipasang. Segala-galanya pada komputer dipadam, jadi salin apa yang anda mahu simpan dahulu. Tiada apa dipadam sehingga anda mengesahkan dua kali.'), 'Reset System, with the warning that everything will be erased'),
    ('windows-apps', 812, ('Windows programs', 'Program Windows'), ('Windows App Support', 'Windows App Support'), ('Programs from a .exe or .msi file run with Wine, and games run best through Faugus Launcher with Proton, DXVK, and VKD3D. The parts many programs need (Visual C++ runtimes, Microsoft fonts, .NET Framework 4.8) are one click away. Games with anti-cheat that blocks Linux do not run.', 'Program daripada fail .exe atau .msi berjalan dengan Wine, dan permainan berjalan terbaik melalui Faugus Launcher dengan Proton, DXVK dan VKD3D. Bahagian yang diperlukan banyak program (Visual C++ runtimes, fon Microsoft, .NET Framework 4.8) hanya satu klik. Permainan dengan anti-cheat yang menyekat Linux tidak berjalan.'), 'The Windows App Support window'),
    ('onlyoffice', 813, ('Office', 'Pejabat'), ('ONLYOFFICE', 'ONLYOFFICE'), ('ONLYOFFICE creates and opens documents, spreadsheets, presentations, and PDFs.', 'ONLYOFFICE mencipta dan membuka dokumen, hamparan, pembentangan dan PDF.'), 'The start page of ONLYOFFICE'),
    ('quick-settings', 818, ('Appearance', 'Rupa'), ('Light, dark, or automatic', 'Cerah, gelap atau automatik'), ('In Quick Settings you choose Choutes Project Light, Choutes Project Dark, or Automatic, set the speed of the animations, and decide whether a click selects or opens a file.', 'Dalam Quick Settings anda memilih Choutes Project Light, Choutes Project Dark atau Automatic, menetapkan kelajuan animasi, dan memutuskan sama ada satu klik memilih atau membuka fail.'), 'Quick Settings with the theme choices'),
    ('wallpaper', 812, ('Appearance', 'Rupa'), ('Wallpapers', 'Kertas dinding'), ('Choutes Project (light and dark), Aurora, Contour, and Glow are some of the wallpapers.', 'Choutes Project (light and dark), Aurora, Contour dan Glow ialah sebahagian daripada kertas dinding.'), 'The wallpaper settings'),
    ('menu-light', 811, ('Appearance', 'Rupa'), ('The light desktop', 'Desktop cerah'), ('The same menu and desktop in the light theme.', 'Menu dan desktop yang sama dalam tema cerah.'), 'The light desktop with the application menu open'),
    ('update-command', 813, ('Terminal', 'Terminal'), ('Update from the terminal', 'Kemas kini dari terminal'), ('The command choutes-update updates the system and the kernel in two steps.', 'Arahan choutes-update mengemas kini sistem dan kernel dalam dua langkah.'), 'The terminal running choutes-update'),
    ('fastfetch', 814, ('Terminal', 'Terminal'), ('Version 2026.11.21', 'Versi 2026.11.21'), ('fastfetch shows Choutes Project 2026.11.21 with kernel 6.18.64-1-tkg-linux-choutesproject-lts. These pictures were taken in a virtual machine (QEMU), so the hardware lines are those of the virtual computer.', 'fastfetch menunjukkan Choutes Project 2026.11.21 dengan kernel 6.18.64-1-tkg-linux-choutesproject-lts. Gambar-gambar ini diambil dalam mesin maya (QEMU), jadi maklumat perkakasan ialah milik komputer maya itu.'), 'fastfetch in the terminal, showing Choutes Project 2026.11.21'),
    ('about-system', 818, ('Terminal', 'Terminal'), ('About this System', 'About this System'), ('System Settings shows the same version: Choutes Project 2026.11.21, KDE Plasma 6.8.2, KDE Frameworks 6.31.0, Qt 6.12.0, and Wayland.', 'System Settings menunjukkan versi yang sama: Choutes Project 2026.11.21, KDE Plasma 6.8.2, KDE Frameworks 6.31.0, Qt 6.12.0 dan Wayland.'), 'About this System in System Settings'),
]


def _preview_rows():
    out = []
    for i, (name, h, eb, ti, tx, alt) in enumerate(PREVIEW_ROWS):
        rev = " reverse" if i % 2 else ""
        bg = "section white" if i % 2 == 0 else "section"
        img = (f'<figure class="shot"><img src="assets/img/preview/{name}.webp" srcset="assets/img/preview/{name}-800.webp 800w, assets/img/preview/{name}.webp 1600w" '
               f'sizes="(max-width: 880px) 100vw, 640px" width="1600" height="{h}" alt="{alt}" loading="lazy"></figure>')
        out.append(f"""<section class="{bg}">
  <div class="wrap">
    <div class="split{rev}">
      <div class="split-text reveal">
        {b("span", eb[0], eb[1], 'class="eyebrow"')}
        {b("h2", ti[0], ti[1])}
        {b("p", tx[0], tx[1])}
      </div>
      <div class="reveal">{img}</div>
    </div>
  </div>
</section>""")
    return "\n".join(out)


preview = f"""{page_head(("Preview", "Pratonton"), (f"Choutes Project {UPDATE_VERSION}", f"Choutes Project {UPDATE_VERSION}"),
    ("A look at the new version, from the installer to the apps. The ISO of this version is not available yet.", "Pandangan pertama versi baharu, dari pemasang hingga aplikasi. ISO versi ini belum tersedia."))}
<section class="section white" style="padding-bottom:0">
  <div class="wrap news-list">
    {NOTICE_BOX_PLAIN}
    <p><a class="btn btn-outline" href="whats-new.html">{t("What's new in this version", "Apa yang baharu dalam versi ini")}{svg(I["arrow"])}</a></p>
  </div>
</section>
{_preview_rows()}
<section class="section white">
  <div class="wrap news-list">
    {b("p", "All pictures were taken on 21 November 2026 in a virtual machine. Names and logos in the pictures belong to their owners; Choutes Project is not affiliated with, endorsed by, or sponsored by them.",
          "Semua gambar diambil pada 21 November 2026 dalam mesin maya. Nama dan logo dalam gambar milik pemiliknya masing-masing; Choutes Project tidak bergabung dengan, disokong oleh atau ditaja oleh mereka.", 'class="shot-credit"')}
  </div>
</section>"""
page(OUT, "preview-2026.11.21.html", f"Choutes Project {UPDATE_VERSION} preview", f"Pratonton Choutes Project {UPDATE_VERSION}",
     f"A look at Choutes Project {UPDATE_VERSION}: the installer, the first start, and the applications. The ISO of this version is not available yet.", preview, current="whats-new.html")
(OUT / "assets/img/preview").mkdir(parents=True, exist_ok=True)
for _p in (HERE / "preview").glob("*.webp"):
    _sh0.copy(_p, OUT / "assets/img/preview" / _p.name)

# ================================================================================================
# The page that starts the download (opened in a new tab after the check)
# ================================================================================================
start = f"""<section class="start-page">
  {mesh()}<div class="grid-bg" aria-hidden="true"></div>
  <div class="start-card" data-start data-url="{REL['download']}" data-servers='{json.dumps([x['url'] for x in REL['servers']])}'>
    <div class="ok-view">
      <div class="start-head">
        <img src="assets/img/icon.svg" width="44" height="44" alt="">
        <div class="start-id"><strong>Choutes Project {VERSION}</strong><span>{t("Download from SourceForge", "Muat turun dari SourceForge")}</span></div>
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
        <a href="{HELP}installation.html"><span class="ico">{svg(I["guide"])}</span><span><strong>{t("Install Choutes Project", "Pasang Choutes Project")}</strong><small>{t("The full installation guide", "Panduan pemasangan penuh")}</small></span>{svg(I["arrow"])}</a>
      </div></div>
    </div>
    {FAIL_VIEW}
  </div>
  <p class="start-foot"><a href="download.html">{t("Back to the Download page", "Kembali ke halaman Muat turun")}</a></p>
</section>"""
page(OUT, "download-start.html", "Starting your download", "Memulakan muat turun",
     "Your download of Choutes Project from SourceForge starts here.", start, noindex=True, bare=True)

# ================================================================================================
# Community
# ================================================================================================
community = page_head(("Community", "Komuniti"), ("Made better together", "Lebih baik bersama"),
                      ("Ask for help, share what you made with Choutes Project, and tell us what to improve.",
                       "Minta bantuan, kongsikan hasil anda dengan Choutes Project, dan beritahu kami apa yang perlu diperbaiki.")) + f"""
<section class="section">
  <div class="wrap">
    <div class="cards two">
      {card(svg(DISCORD_MARK, fill=True), "Discord", "Discord", "Chat with other users, get help, and hear about new updates first.", "Berbual dengan pengguna lain, dapatkan bantuan dan dengar tentang kemas kini baharu terlebih dahulu.", DISCORD, ("Join the server", "Sertai pelayan"))}
      {card(svg(TIKTOK_MARK, fill=True), "TikTok", "TikTok", "Choutes Project on TikTok.", "Choutes Project di TikTok.", TIKTOK, ("Follow on TikTok", "Ikuti di TikTok"))}
    </div>
    <div class="cards" style="margin-top:16px">
      {card(svg(GITHUB_MARK, fill=True), "Source code", "Kod sumber", "The packages, settings, and applications of Choutes Project, open on GitHub.", "Pakej, tetapan dan aplikasi Choutes Project, terbuka di GitHub.", GITHUB, ("Open GitHub", "Buka GitHub"))}
      {card("guide", "Help Center", "Pusat Bantuan", "Guides for installing, gaming, updating, and fixing common problems.", "Panduan untuk memasang, bermain, mengemas kini dan membaiki masalah biasa.", HELP, ("Open the Help Center", "Buka Pusat Bantuan"))}
      {card("bug", "Report a problem", "Laporkan masalah", "Found a bug? Tell us on GitHub, with the report of choutes-diag.", "Jumpa pepijat? Beritahu kami di GitHub, bersama laporan choutes-diag.", f"{HUB}/issues/new?template=bug_report.yml", ("Open an issue", "Buka isu"))}
      {card("sparkle", "Suggest an idea", "Cadangkan idea", "A feature you miss, or something that could work better.", "Ciri yang anda perlukan, atau sesuatu yang boleh berfungsi lebih baik.", f"{HUB}/issues/new?template=suggestion.yml", ("Share your idea", "Kongsi idea anda"))}
      {card("shield", "Security", "Keselamatan", "Report security problems privately, never in a public issue.", "Laporkan masalah keselamatan secara peribadi, bukan dalam isu awam.", SECURITY, ("Security policy", "Dasar keselamatan"))}
      {card("heart", "Support the project", "Sokong projek", "Donations keep Choutes Project free and help test more hardware.", "Derma memastikan Choutes Project kekal percuma dan membantu menguji lebih banyak perkakasan.", "donate.html", ("Donate", "Derma"))}
    </div>
  </div>
</section>
<section class="section" id="partners" style="padding-top:0">
  <div class="wrap">
    <div class="section-head reveal">
      {b("span", "Partners", "Rakan kongsi", 'class="eyebrow"')}
      {b("h2", "Our partners", "Rakan kongsi kami")}
    </div>
    <div class="partners">
      <a class="partner reveal" href="https://tokyomc.xyz/" target="_blank" rel="noopener">
        <span class="logo"><img src="assets/img/partners/tokyomc.webp" width="80" height="78" alt="TokyoMC" loading="lazy"></span>
        <span class="info">{b("h3", "TokyoMC", "TokyoMC")}{b("p", "A Minecraft server with its own hub of plugins and mods for Paper, Spigot, Fabric, Forge, and more.", "Pelayan Minecraft dengan hab plugin dan mod sendiri untuk Paper, Spigot, Fabric, Forge dan banyak lagi.")}<span class="more">tokyomc.xyz{svg(I["arrow"])}</span></span>
      </a>
    </div>
    {b("p", "Partners are independent projects; their own terms and privacy policies apply on their websites.", "Rakan kongsi ialah projek bebas; terma dan dasar privasi mereka sendiri terpakai di laman web mereka.", 'class="muted" style="margin-top:16px;font-size:.9rem;text-align:center"')}
  </div>
</section>
<section class="section white">
  <div class="wrap narrow center">
    {b("h2", "Help without writing code", "Bantu tanpa menulis kod")}
    {b("p", "Try Choutes Project on your computer and tell us on Discord what works and what does not, answer questions from new users, and share it with friends who play on PC. Please follow the Code of Conduct in every community space.",
           "Cuba Choutes Project pada komputer anda dan beritahu kami di Discord apa yang berfungsi dan apa yang tidak, jawab soalan pengguna baharu, dan kongsikan dengan rakan yang bermain di PC. Sila patuhi Kod Etika di setiap ruang komuniti.", 'class="lead"')}
    <div class="btn-row" style="justify-content:center"><a class="btn btn-outline" href="{CONDUCT}">{t("Code of Conduct", "Kod Etika")}{svg(I["arrow"])}</a></div>
  </div>
</section>"""
page(OUT, "community.html", "Community", "Komuniti", "Discord, the Help Center, problem reports, partners, and ways to help Choutes Project.", community)
(OUT / "assets/img/partners").mkdir(parents=True, exist_ok=True)
for _p in (HERE / "partners").glob("*.webp"):
    _sh0.copy(_p, OUT / "assets/img/partners" / _p.name)

# ================================================================================================
# About
# ================================================================================================
about = page_head(("About", "Perihal"), ("Why Choutes Project exists", "Mengapa Choutes Project wujud"),
                  ("So that anyone can play their games and do their daily work on Linux, without spending an evening setting the system up.",
                   "Supaya sesiapa sahaja boleh bermain permainan dan membuat kerja harian di Linux, tanpa menghabiskan masa semalaman menyediakan sistem.")) + f"""
<section class="section white">
  <div class="wrap">
    <div class="split">
      <div class="split-text reveal">
        {b("h2", "Arch Linux, made ready", "Arch Linux, dijadikan sedia")}
        {b("p", "Arch Linux is fast, current, and flexible, but it starts as a blank page. Choutes Project keeps those strengths and adds what most people want from day one: an installer, the drivers, the gaming tools, the everyday apps, and a desktop with its own identity.",
               "Arch Linux pantas, terkini dan fleksibel, tetapi bermula sebagai halaman kosong. Choutes Project mengekalkan kekuatan itu dan menambah apa yang kebanyakan orang mahukan dari hari pertama: pemasang, pemacu, alat permainan, aplikasi harian dan desktop dengan identiti tersendiri.")}
        {b("p", "It stays free to download and use, with no advertising.",
               "Ia kekal percuma untuk dimuat turun dan digunakan, tanpa iklan.")}
      </div>
      <div class="reveal">{shot("fastfetch", "Fastfetch on Choutes Project")}</div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head reveal">{b("h2", "Standing on the shoulders of giants", "Berdiri di atas bahu gergasi")}
      {b("p", "Choutes Project would not exist without the work of thousands of people. Thank you.", "Choutes Project tidak akan wujud tanpa kerja ribuan orang. Terima kasih.")}</div>
    <div class="cards">
      {card("terminal", "The Linux kernel", "Kernel Linux", "Created by Linus Torvalds in 1991 and developed by thousands of contributors.", "Dicipta oleh Linus Torvalds pada 1991 dan dibangunkan oleh ribuan penyumbang.")}
      {card("box", "Arch Linux", "Arch Linux", "The base of Choutes Project: its packages, pacman, and the AUR community.", "Asas Choutes Project: pakejnya, pacman dan komuniti AUR.")}
      {card("window", "KDE", "KDE", "The KDE Plasma desktop and the KDE applications.", "Desktop KDE Plasma dan aplikasi KDE.")}
      {card("chip", "linux-tkg", "linux-tkg", "The patch sets and build files that the Choutes Project kernels are built from.", "Set patch dan fail binaan yang menjadi asas kernel Choutes Project.")}
      {card("gamepad", "Valve, Wine, and Proton", "Valve, Wine dan Proton", "The work that lets Windows games run on Linux.", "Kerja yang membolehkan permainan Windows berjalan di Linux.")}
      {card("bag", "Flathub and Calamares", "Flathub dan Calamares", "The app store behind Software, and the installer framework.", "Kedai aplikasi di sebalik Software, dan rangka kerja pemasang.")}
    </div>
    {b("p", "Games in the screenshots of these websites: Zenless Zone Zero &copy; COGNOSPHERE (HoYoverse); Grand Theft Auto V &copy; Rockstar Games and Take-Two Interactive; Roblox &copy; Roblox Corporation; BeamNG.drive &copy; BeamNG GmbH. The screenshots were taken on Choutes Project only to show these games running on it. Choutes Project is not affiliated with, endorsed by, or sponsored by the owners of these games.",
           "Permainan dalam tangkapan skrin laman web ini: Zenless Zone Zero &copy; COGNOSPHERE (HoYoverse); Grand Theft Auto V &copy; Rockstar Games dan Take-Two Interactive; Roblox &copy; Roblox Corporation; BeamNG.drive &copy; BeamNG GmbH. Tangkapan skrin diambil pada Choutes Project hanya untuk menunjukkan permainan ini berjalan padanya. Choutes Project tidak bergabung dengan, disokong oleh atau ditaja oleh pemilik permainan ini.", 'class="muted center shot-credit" style="margin-top:28px"')}
  </div>
</section>
<section class="section white">
  <div class="wrap">
    <div class="cards two">
      <div class="card reveal">
        <div class="tile">{svg(I["globe"])}</div>
        {b("h3", "Made in Malaysia", "Dibuat di Malaysia")}
        {b("p", "Choutes Project is created and maintained in Malaysia, with ideas from its community around the world.", "Choutes Project dicipta dan diselenggara di Malaysia, dengan idea daripada komunitinya di seluruh dunia.")}
      </div>
      <div class="card reveal">
        <div class="tile">{svg(I["mail"])}</div>
        {b("h3", "Contact", "Hubungi")}
        {b("p", f'Write to <a href="mailto:{EMAIL}">{EMAIL}</a>. For help, the <a href="{DISCORD}">Discord server</a> is the fastest way.', f'Tulis kepada <a href="mailto:{EMAIL}">{EMAIL}</a>. Untuk bantuan, <a href="{DISCORD}">pelayan Discord</a> ialah cara paling pantas.')}
      </div>
      <div class="card reveal">
        <div class="tile">{svg(I["scale"])}</div>
        {b("h3", "Licences", "Lesen")}
        {b("p", "The Choutes Project packages are licensed under the GNU General Public License, version 3 or later; the artwork has its own licence. Every other component keeps the licence of its authors.",
               "Pakej Choutes Project dilesenkan di bawah GNU General Public License, versi 3 atau lebih baharu; karya seninya mempunyai lesen sendiri. Setiap komponen lain kekal dengan lesen pengarangnya.")}
      </div>
      <div class="card reveal">
        <div class="tile">{svg(I["lock"])}</div>
        {b("h3", "Package signing key", "Kunci tandatangan pakej")}
        {b("p", "<code>45EE 66CD 70D6 F24F 3188 C04B 9E96 425D 7F3A 3F8A</code>", "<code>45EE 66CD 70D6 F24F 3188 C04B 9E96 425D 7F3A 3F8A</code>")}
      </div>
    </div>
  </div>
</section>"""
page(OUT, "about.html", "About", "Perihal", "Why Choutes Project exists, how it is built, and who it thanks.", about)

# ================================================================================================
# Donate
# ================================================================================================
donate = page_head(("Donate", "Derma"), ("Keep Choutes Project free", "Pastikan Choutes Project kekal percuma"),
                   ("Choutes Project has no advertising, sells no data, and asks no fee. Donations from people who use it are what keep it going.",
                    "Choutes Project tiada iklan, tidak menjual data dan tidak mengenakan bayaran. Derma daripada penggunanya yang memastikan ia terus bergerak."),
                   f'<div class="btn-row"><a class="btn btn-light btn-big" href="{DONATE_EXT}">{svg(I["heart"])}{t("Donate through Sociabuzz", "Derma melalui Sociabuzz")}</a></div>') + f"""
<section class="section">
  <div class="wrap">
    <div class="cards">
      {card("bolt", "More time for development", "Lebih masa untuk pembangunan", "New features, fixes, and faster answers to problem reports.", "Ciri baharu, pembaikan dan jawapan lebih pantas kepada laporan masalah.")}
      {card("chip", "Testing on more hardware", "Ujian pada lebih banyak perkakasan", "Graphics cards, laptops, and controllers that we cannot test today.", "Kad grafik, komputer riba dan pengawal yang belum dapat kami uji hari ini.")}
      {card("globe", "Websites and downloads", "Laman web dan muat turun", "The domain, the websites, and the download servers.", "Domain, laman web dan pelayan muat turun.")}
    </div>
    <div class="note-box reveal" style="margin-top: 32px">
      {b("p", "Donations are voluntary gifts. They do not buy a product, a service, or priority support, and Choutes Project stays the same for everyone whether they donate or not. The payment is handled by Sociabuzz under its own terms.",
             "Derma ialah pemberian sukarela. Ia tidak membeli produk, perkhidmatan atau sokongan keutamaan, dan Choutes Project kekal sama untuk semua sama ada mereka menderma atau tidak. Bayaran dikendalikan oleh Sociabuzz di bawah termanya sendiri.")}
    </div>
  </div>
</section>
<section class="section white">
  <div class="wrap narrow center">
    {b("h2", "Other ways to help", "Cara lain untuk membantu")}
    {b("p", f'Tell your friends about Choutes Project, help other users on the <a href="{DISCORD}">Discord server</a>, and report problems so they can be fixed.',
           f'Beritahu rakan anda tentang Choutes Project, bantu pengguna lain di <a href="{DISCORD}">pelayan Discord</a>, dan laporkan masalah supaya ia boleh dibaiki.', 'class="lead"')}
  </div>
</section>"""
page(OUT, "donate.html", "Donate", "Derma", "Donations keep Choutes Project free, without advertising.", donate)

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
    ("choutes-logomark", "Logomark", "Logomark", "On light or dark backgrounds", "Untuk latar cerah atau gelap", "light"),
    ("choutes-logomark-white", "Logomark White", "Logomark Putih", "On dark or coloured backgrounds", "Untuk latar gelap atau berwarna", "dark"),
    ("choutes-logomark-black", "Logomark Black", "Logomark Hitam", "On light backgrounds, one colour", "Untuk latar cerah, satu warna", "light"),
    ("choutes-logotype-dark", "Logotype Dark", "Logotype Gelap", "On light backgrounds", "Untuk latar cerah", "light"),
    ("choutes-logotype-white", "Logotype White", "Logotype Putih", "On dark backgrounds", "Untuk latar gelap", "dark"),
]
SHOTS = [("desktop", "Desktop, dark", "Desktop, gelap"), ("desktop-light", "Desktop, light", "Desktop, cerah"),
         ("software", "Software", "Software"), ("drivers", "Drivers", "Drivers"), ("welcome", "Welcome", "Welcome"),
         ]
with _zf.ZipFile(_pdir / "choutes-project-press-kit.zip", "w", _zf.ZIP_DEFLATED) as _z:
    for _n, *_ in MARKS:
        _z.write(_pdir / f"{_n}.svg", f"logos/{_n}.svg")
        _z.write(_pdir / f"{_n}.png", f"logos/{_n}.png")
    for _n, *_ in SHOTS:
        _z.write(OUT / "assets" / "img" / f"{_n}.webp", f"screenshots/{_n}.webp")
    _z.writestr("README.txt", """Choutes Project press kit

logos/        the logomark (the C with its dots) and the logotype, in SVG (vector) and PNG
screenshots/  screenshots of Choutes Project

Colours: Violet #6A2DEB, Indigo #4A2AD8, Orchid #B05AEA, Lilac #CDB0FF, Night #120B45
Typefaces: Poppins Bold (headings), Inter (text)

Please keep the logo as it is: do not change its colours or proportions, do not remove the dots
of the C, and leave space around it. The name is written Choutes Project.
Use the logo to refer to Choutes Project; do not use it in a way that suggests that Choutes
Project made, endorses, or sponsors your product. Questions: admin@choutes.com
Terms of Use: https://choutes.com/terms.html
""")

def _mark(n, en, ms, uen, ums, bg):
    return f"""<article class="mark reveal{' wide' if 'logotype' in n else ''}">
  <div class="mark-art {bg}"><img src="assets/press/{n}.svg" alt="{en}" loading="lazy"></div>
  <div class="mark-body">{b("h3", en, ms)}{b("p", uen, ums)}
    <div class="mark-dl"><a class="btn btn-small btn-glass" href="assets/press/{n}.svg" download>{svg(I["download"])}SVG</a><a class="btn btn-small btn-glass" href="assets/press/{n}.png" download>{svg(I["download"])}PNG</a></div>
  </div>
</article>"""


def use_tile(kind, how, n, en, ms, bg):
    extra = '<span class="mini-mark"><img src="assets/press/choutes-logomark.svg" alt=""><b>MyApp</b></span>' if bg == "mix" else ""
    art = "" if bg == "mix" else f'<img class="u-{how or "plain"}" src="assets/press/{n}.svg" alt="" loading="lazy">'
    badge = svg(I["check"]) if kind == "ok" else svg("M6 6l12 12M18 6L6 18")
    return f"""<figure class="use {kind} reveal"><div class="use-art {bg}">{'<span class="clear-box">' + art + '</span>' if how == "clear" else art}{extra}</div>
  <figcaption><span class="use-badge">{badge}</span>{t(en, ms)}</figcaption></figure>"""

COLOURS = [("Violet", "#6A2DEB"), ("Indigo", "#4A2AD8"), ("Orchid", "#B05AEA"), ("Lilac", "#CDB0FF"), ("Night", "#120B45")]
press = page_head(("Press kit", "Kit media"), ("Brand assets", "Aset jenama"),
                  ("Logos, colours, and screenshots of Choutes Project for articles, videos, and community posts.",
                   "Logo, warna dan tangkapan skrin Choutes Project untuk artikel, video dan hantaran komuniti."),
                  f'<div class="btn-row"><a class="btn btn-light btn-big" href="assets/press/choutes-project-press-kit.zip" download>{svg(I["download"])}{t("Download everything (ZIP)", "Muat turun semua (ZIP)")}</a>'
                  f'<a class="btn btn-glass btn-big" href="#guidelines">{t("Brand guidelines", "Garis panduan jenama")}</a></div>') + f"""
<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      {b("h2", "Brand marks", "Tanda jenama")}
      {b("p", "Available in vector (SVG) and raster (PNG) formats.", "Tersedia dalam format vektor (SVG) dan raster (PNG).")}
    </div>
    <div class="marks">{"".join(_mark(*m) for m in MARKS)}</div>
  </div>
</section>
<section class="section white">
  <div class="wrap">
    <div class="section-head reveal">
      {b("h2", "Colours", "Warna")}
      {b("p", "The violet of the logo, with the colours around it.", "Ungu logo, bersama warna-warna di sekelilingnya.")}
    </div>
    <div class="swatches">{"".join(f'<button type="button" class="swatch reveal" data-copy="{hx}" title="Copy {hx}"><span class="chip" style="background:{hx}"></span><strong>{nm}</strong><code>{hx}</code></button>' for nm, hx in COLOURS)}</div>
    <div class="cards two" style="margin-top:28px">
      <div class="card reveal"><div class="type-sample" style="font-family:var(--font-display);font-weight:700">Aa</div>{b("h3", "Poppins Bold", "Poppins Bold")}{b("p", 'Headings and the logotype. <a href="https://fonts.google.com/specimen/Poppins">Google Fonts</a>, SIL Open Font License.', 'Tajuk dan logotype. <a href="https://fonts.google.com/specimen/Poppins">Google Fonts</a>, SIL Open Font License.')}</div>
      <div class="card reveal"><div class="type-sample" style="font-family:var(--font-text);font-weight:500">Aa</div>{b("h3", "Inter", "Inter")}{b("p", 'Text and the apps of Choutes Project. <a href="https://fonts.google.com/specimen/Inter">Google Fonts</a>, SIL Open Font License.', 'Teks dan aplikasi Choutes Project. <a href="https://fonts.google.com/specimen/Inter">Google Fonts</a>, SIL Open Font License.')}</div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head reveal">{b("h2", "Screenshots", "Tangkapan skrin")}</div>
    <div class="gallery">
      {"".join(f'<figure class="reveal">{shot(n, en)}<figcaption>{t(en, ms)} &middot; <a href="assets/img/{n}.webp" download>{t("Download", "Muat turun")}</a></figcaption></figure>' for n, en, ms in SHOTS)}
    </div>
  </div>
</section>
<section class="section white" id="guidelines">
  <div class="wrap">
    <div class="section-head reveal">
      {b("h2", "Using the logo", "Menggunakan logo")}
      {b("p", "A few simple rules keep the logo recognisable wherever it appears.", "Beberapa peraturan mudah memastikan logo mudah dikenali di mana sahaja ia muncul.")}
    </div>
    <h3 class="use-title ok reveal">{svg(I["check"])}{t("Do", "Lakukan")}</h3>
    <div class="use-grid do">
      {use_tile("ok", "clear", "choutes-logomark", "Leave space around it", "Biarkan ruang di sekelilingnya", "light")}
      {use_tile("ok", "", "choutes-logotype-dark", "Dark logo on light backgrounds", "Logo gelap pada latar cerah", "light")}
      {use_tile("ok", "", "choutes-logotype-white", "White logo on dark backgrounds", "Logo putih pada latar gelap", "dark")}
      {use_tile("ok", "", "choutes-logomark-white", "White logomark on colour", "Logomark putih pada warna", "violet")}
    </div>
    <h3 class="use-title bad reveal">{svg("M6 6l12 12M18 6L6 18")}{t("Don't", "Jangan")}</h3>
    <div class="use-grid dont">
      {use_tile("bad", "stretch", "choutes-logomark", "Stretch or squeeze it", "Meregang atau memampatkannya", "light")}
      {use_tile("bad", "recolour", "choutes-logomark", "Change its colours", "Menukar warnanya", "light")}
      {use_tile("bad", "rotate", "choutes-logotype-dark", "Rotate or tilt it", "Memutar atau mencondongkannya", "light")}
      {use_tile("bad", "effects", "choutes-logomark", "Add shadows or effects", "Menambah bayang atau kesan", "light")}
      {use_tile("bad", "contrast", "choutes-logotype-dark", "Put it on a background it disappears in", "Meletakkannya pada latar yang menenggelamkannya", "dark")}
      {use_tile("bad", "", "choutes-logomark", "Use it in the name or logo of your product", "Menggunakannya dalam nama atau logo produk anda", "mix")}
    </div>
    <div class="name-rule reveal">
      <div>{b("h3", "The name", "Nama")}{b("p", "Write <strong>Choutes Project</strong>: two words, with a capital C and P. Do not suggest that Choutes Project made, endorses, or sponsors your product.", "Tulis <strong>Choutes Project</strong>: dua perkataan, dengan huruf besar C dan P. Jangan membayangkan bahawa Choutes Project membuat, menyokong atau menaja produk anda.")}</div>
      <div class="name-sample">Choutes Project</div>
    </div>
    {b("p", f'The Choutes Project name, its logo, and its stick figure are trademarks of Choutes Project; see the <a href="terms.html#trademarks">Terms of Use</a>. For any other use, write to <a href="mailto:{EMAIL}">{EMAIL}</a>.',
           f'Nama Choutes Project, logonya dan watak orang lidinya ialah tanda dagangan Choutes Project; lihat <a href="terms.html#trademarks">Terma Penggunaan</a>. Untuk kegunaan lain, tulis kepada <a href="mailto:{EMAIL}">{EMAIL}</a>.', 'class="muted center" style="margin-top:28px;font-size:.92rem"')}
  </div>
</section>"""
page(OUT, "press.html", "Press Kit", "Kit Media",
     "Logos, colours, typefaces, and screenshots of Choutes Project for articles, videos, and community posts.", press)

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

# ---- files for search engines and Cloudflare ----
pages = ["", "features.html", "download.html", "whats-new.html", "preview-2026.11.21.html", "community.html", "about.html", "donate.html", "press.html", "terms.html", "privacy.html", "cookies.html"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                 + "".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{'2026-11-20' if p in ('', 'download.html', 'whats-new.html', 'preview-2026.11.21.html') else '2026-11-14'}</lastmod></url>\n" for p in pages) + "</urlset>\n", encoding="utf-8")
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

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === "/api/link") {
      const index = parseInt(url.searchParams.get("s") || "-1", 10) + 1;
      if (!(index >= 0 && index < LINKS.length)) return json({ ok: false, status: 400 }, 0);
      // A server that is closed for now: its link is not approved (the page says it is unavailable).
      if (!OPEN[index]) return json({ ok: false, status: 503 }, 0);
      return check(index, ctx);
    }
    const res = await env.ASSETS.fetch(request);
    const out = new Response(res.body, res);
    for (const [k, v] of Object.entries(SECURITY)) out.headers.set(k, v);
    const type = out.headers.get("content-type") || "";
    if (type.startsWith("text/html")) out.headers.set("cache-control", "no-cache");
    else if (url.pathname.startsWith("/assets/")) out.headers.set("cache-control", "public, max-age=604800");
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
/favicon.ico
  Cache-Control: no-cache
""", encoding="utf-8")
print(f"choutes.com written to {OUT}")
