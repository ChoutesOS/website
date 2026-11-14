# ---------------------------------------------------------------------------------------------
# Pages of choutes.com for Choutes Project 2026.11.14 (run through build5.py).

def mascot(pose, cls, alt_en="", alt_ms=""):
    """The stick figure of Choutes Project (decorative unless it has a text)."""
    alt = f' alt="{alt_en}"' if alt_en else ' alt="" aria-hidden="true"'
    return f'<img class="{cls}" src="assets/img/mascot-{pose}.svg" width="200" height="300"{alt}>'


# ---------------------------------------------------------------------------------------------
# Home
PROMO = f"""<section class="section promo" id="video">
  <div class="wrap">
    <div class="section-head promo-head">
      {eyebrow("Video", "Video")}
      {b("h2", "Choutes Project 2026.11.14", "Choutes Project 2026.11.14")}
      {b("p", "The desktop, the games, and the apps of Choutes Project in 30 seconds.",
             "Desktop, permainan dan aplikasi Choutes Project dalam masa 30 saat.")}
    </div>
    <div class="player">
      <video id="promo-video" src="assets/video/choutes-project.mp4" poster="assets/video/choutes-project.jpg" width="1280" height="720" autoplay playsinline preload="auto" disablepictureinpicture disableremoteplayback controlslist="nodownload nofullscreen noremoteplayback" tabindex="-1" aria-label="Choutes Project video" style="max-width:100%;height:auto"></video>
    </div>
  </div>
</section>

"""

home = f"""<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      {b("p", "Released on 14 November 2026", "Dikeluarkan pada 14 November 2026", 'class="hero-eyebrow"')}
      <h1>Choutes Project {VERSION}</h1>
      {b("p", "A Linux desktop for gaming and everyday computing: fast, good-looking, and ready from the first start. Free to download and use.",
             "Desktop Linux untuk permainan dan kegunaan harian: pantas, cantik dan sedia sejak kali pertama dihidupkan. Percuma untuk dimuat turun dan digunakan.",
             'class="lead"')}
      <div class="hero-actions">
        <a class="button light" href="download.html">{ICON_DOWNLOAD}{t("Download", "Muat turun")}</a>
        <a class="button ghost" href="download.html#install">{t("Installation Instructions", "Arahan Pemasangan")}</a>
      </div>
      {b("p", "One image for desktops and laptops, with or without an internet connection.",
             "Satu imej untuk komputer desktop dan komputer riba, dengan atau tanpa sambungan internet.", 'class="hero-note"')}
    </div>
    <div class="hero-shot">
      {shot("desktop", "The Choutes Project desktop with the application menu open", "Desktop Choutes Project dengan menu aplikasi dibuka", eager=True, cls="frame")}
      {mascot("wave", "mascot mascot-hero")}
    </div>
  </div>
  {CURVE}
</section>

{PROMO}<section class="section">
  <div class="wrap intro">
    <div>
      {eyebrow("Choutes Project", "Choutes Project")}
      {b("h2", "What is Choutes Project?", "Apakah Choutes Project?")}
    </div>
    <div>
      {b("p", "Choutes Project is an operating system for desktop and laptop computers, made for gaming and everyday computing. It is built on Arch Linux, with a desktop of its own, and comes with the drivers, Steam, and the applications most people need.",
             "Choutes Project ialah sistem pengendalian untuk komputer desktop dan komputer riba, dibina untuk permainan dan kegunaan harian. Ia dibina di atas Arch Linux, dengan desktop tersendiri, dan hadir dengan pemacu, Steam serta aplikasi yang diperlukan oleh kebanyakan orang.")}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      {eyebrow("First start", "Kali pertama")}
      {b("h2", "Ready from the first start", "Sedia sejak kali pertama dihidupkan")}
      {b("p", "No terminal and no hunting for drivers. Choutes Project sets up what a new computer needs and keeps it current.",
             "Tiada terminal dan tiada lagi mencari pemacu. Choutes Project menyediakan apa yang diperlukan oleh komputer baharu dan memastikannya sentiasa terkini.")}
    </div>
    <div class="trio">
      <div>
        {b("h3", "An installer that works offline", "Pemasang yang berfungsi tanpa internet")}
        {b("p", "Every application and the multimedia codecs are on the installation medium. Install without a connection, or go online first to get the newest packages.",
             "Semua aplikasi dan codec multimedia ada di dalam media pemasangan. Pasang tanpa sambungan, atau sambung ke internet dahulu untuk mendapatkan pakej terbaharu.")}
      </div>
      <div>
        {b("h3", "Drivers", "Drivers")}
        {b("p", "Looks at your graphics, network, sound, and every other device, and installs missing and newer drivers in one click, including the NVIDIA driver.",
             "Menyemak grafik, rangkaian, bunyi dan setiap peranti lain, lalu memasang pemacu yang tiada dan yang lebih baharu dengan satu klik, termasuk pemacu NVIDIA.")}
      </div>
      <div>
        {b("h3", "Software", "Software")}
        {b("p", "Thousands of applications and games from Flathub and the AUR, with their download size before you install. Updates are checked in the background.",
             "Beribu-ribu aplikasi dan permainan daripada Flathub dan AUR, dengan saiz muat turun sebelum anda memasangnya. Kemas kini disemak di latar belakang.")}
      </div>
    </div>
    <div class="trio" style="margin-top:28px">
      <div>
        {b("h3", "Welcome", "Welcome")}
        {b("p", "After the first login, Welcome walks you through the look, updates, drivers, and apps in a few steps.",
             "Selepas log masuk pertama, Welcome membimbing anda melalui rupa, kemas kini, pemacu dan aplikasi dalam beberapa langkah.")}
      </div>
      <div>
        {b("h3", "Cleaner", "Cleaner")}
        {b("p", "Old package versions, unused runtimes, old logs, and caches are removed once a week by themselves.",
             "Versi lama pakej, runtime yang tidak digunakan, log lama dan cache dibuang sendiri seminggu sekali.")}
      </div>
      <div>
        {b("h3", "Reset System", "Reset System")}
        {b("p", "Brings the computer back to the state it had right after the installation, updated to the newest version, with many warnings first.",
             "Mengembalikan komputer kepada keadaan sejurus selepas pemasangan, dikemas kini kepada versi terbaharu, dengan banyak amaran terlebih dahulu.")}
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap feature">
    <div class="feature-text">
      {eyebrow("Gaming", "Permainan")}
      {b("h2", "Made for games", "Dibina untuk permainan")}
      {b("p", "Steam and Proton run Windows games out of the box. Gaming mode switches on by itself when a game starts, and the XanMod kernel keeps the system responsive, with the LTS kernel as a fallback.",
             "Steam dan Proton menjalankan permainan Windows terus tanpa tetapan tambahan. Mod permainan dihidupkan sendiri apabila permainan bermula, dan kernel XanMod memastikan sistem responsif, dengan kernel LTS sebagai sandaran.")}
      <ul class="ticks">
        <li>{t("Steam, Wine, and Proton, with ProtonPlus for newer versions", "Steam, Wine dan Proton, dengan ProtonPlus untuk versi lebih baharu")}</li>
        <li>{t("GameMode, MangoHud, and Gamescope", "GameMode, MangoHud dan Gamescope")}</li>
        <li>{t("Windows programs open with a double-click", "Program Windows dibuka dengan dwiklik")}</li>
        <li>{t("Faugus Launcher, Prism Launcher for Minecraft, Sober for Roblox", "Faugus Launcher, Prism Launcher untuk Minecraft, Sober untuk Roblox")}</li>
      </ul>
    </div>
    {shot("game-1", "A game running on Choutes Project", "Permainan berjalan di Choutes Project")}
  </div>
</section>

<section class="section">
  <div class="wrap feature flip">
    <div class="feature-text">
      {eyebrow("Applications", "Aplikasi")}
      {b("h2", "Software", "Software")}
      {b("p", "Find applications and games from Flathub and the AUR, with their screenshots, their size, and the names of the people who make them. Install, open, update, and remove them in one place.",
             "Cari aplikasi dan permainan daripada Flathub dan AUR, bersama tangkapan skrin, saiz dan nama pembuatnya. Pasang, buka, kemas kini dan buang semuanya di satu tempat.")}
      <ul class="ticks">
        <li>{t("Editor's picks, games, and categories", "Pilihan editor, permainan dan kategori")}</li>
        <li>{t("Updates of the system and your apps in one place", "Kemas kini sistem dan aplikasi anda di satu tempat")}</li>
        <li>{t("Cancel an installation at any time", "Batalkan pemasangan pada bila-bila masa")}</li>
      </ul>
    </div>
    {shot("software", "Software on Choutes Project", "Software di Choutes Project")}
  </div>
</section>

<section class="section">
  <div class="wrap feature">
    <div class="feature-text">
      {eyebrow("Desktop", "Desktop")}
      {b("h2", "A desktop of its own", "Desktop dengan identiti tersendiri")}
      {b("p", "Light or dark, with the accent colour you like: the panel, the folders, the login screen, the boot screen, and the Choutes Project apps all follow along.",
             "Terang atau gelap, dengan warna aksen pilihan anda: panel, folder, skrin log masuk, skrin but dan aplikasi Choutes Project semuanya ikut sama.")}
      <ul class="ticks">
        <li>{t("Wayland, with smooth window animations", "Wayland, dengan animasi tetingkap yang lancar")}</li>
        <li>{t("The Helium browser, ONLYOFFICE, Spotify, Vesktop, and ZapZap", "Pelayar Helium, ONLYOFFICE, Spotify, Vesktop dan ZapZap")}</li>
        <li>{t("Files, Konsole, GNOME Boxes, and the everyday tools", "Files, Konsole, GNOME Boxes dan alat harian")}</li>
      </ul>
    </div>
    {shot("desktop-light", "Choutes Project in light with the application menu open", "Choutes Project dalam mod terang dengan menu aplikasi dibuka")}
  </div>
</section>

<section class="section">
  <div class="wrap feature flip">
    <div class="feature-text">
      {eyebrow("Drivers", "Pemacu")}
      {b("h2", "The right drivers, found for you", "Pemacu yang betul, dicarikan untuk anda")}
      {b("p", "Drivers groups your hardware, shows what is missing or out of date, and lets you search for any driver you want, such as printers or game controllers.",
             "Drivers mengumpulkan perkakasan anda, menunjukkan apa yang tiada atau lapuk, dan membolehkan anda mencari mana-mana pemacu yang anda mahu, seperti pencetak atau alat kawalan permainan.")}
    </div>
    {shot("drivers", "Drivers on Choutes Project", "Drivers di Choutes Project")}
  </div>
</section>

<section class="section">
  <div class="wrap feature">
    <div class="feature-text">
      {eyebrow("Updates", "Kemas kini")}
      {b("h2", "Updates you can trust", "Kemas kini yang boleh dipercayai")}
      {b("p", "On Btrfs, a snapshot is saved before and after every system update, so a bad update can be undone. Every Choutes Project package is signed and checked before it is installed.",
             "Pada Btrfs, satu snapshot disimpan sebelum dan selepas setiap kemas kini sistem, supaya kemas kini yang bermasalah boleh dibatalkan. Setiap pakej Choutes Project ditandatangani dan disemak sebelum dipasang.")}
      {b("p", "Every new version of the desktop is tested with the Choutes Project look before it reaches your computer. New versions of Choutes Project arrive as normal updates: you never need to download it again to stay current.",
             "Setiap versi baharu desktop diuji dengan rupa Choutes Project sebelum sampai ke komputer anda. Versi baharu Choutes Project tiba sebagai kemas kini biasa: anda tidak perlu memuat turunnya semula untuk kekal terkini.")}
    </div>
    {shot("fastfetch", "Konsole with system information on Choutes Project", "Konsole dengan maklumat sistem di Choutes Project")}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="band band-mascot">
      {mascot("celebrate", "mascot mascot-band")}
      <div>
        {b("h2", "Free, and made with care", "Percuma, dan dibina dengan teliti")}
        {b("p", "Choutes Project is free to download and use. Donations keep it going, and the community on Discord helps it grow.",
               "Choutes Project percuma untuk dimuat turun dan digunakan. Derma membantu ia terus berjalan, dan komuniti di Discord membantunya berkembang.")}
      </div>
      <div class="actions">
        <a class="button primary" href="donate.html">{t("Support Choutes Project", "Sokong Choutes Project")}</a>
        <a class="button ghost" href="{DISCORD}">{t("Join the Discord", "Sertai Discord")}</a>
      </div>
    </div>
  </div>
</section>"""
page("index.html", "Home", "Utama",
     "Choutes Project is an Arch-based Linux distribution for gaming and everyday computing, with a desktop of its own, the XanMod kernel, and an installer that works offline.",
     home, scripts=f'<script src="assets/js/promo.js?v={ASSET_V}" defer></script>\n')

# ---------------------------------------------------------------------------------------------
# Features
groups = [
    ("Desktop", "Desktop",
     "The Choutes Project Dark and Light looks, with an accent colour of your choice for the whole desktop. Both come with their own icons, folders in your accent colour, the Bibata cursor, Contour wallpapers, sounds, a boot screen without messages, and a login screen.",
     "Rupa Choutes Project Dark dan Light, dengan warna aksen pilihan anda untuk seluruh desktop. Kedua-duanya hadir dengan ikon tersendiri, folder dalam warna aksen anda, kursor Bibata, kertas dinding Contour, bunyi, skrin but tanpa mesej dan skrin log masuk.",
     [("Wayland session", "Sesi Wayland"), ("Light, dark, and accent colours", "Terang, gelap dan warna aksen"),
      ("A new tab page in the browser with your shortcuts", "Halaman tab baharu dalam pelayar dengan pintasan anda")]),
    ("Gaming", "Permainan",
     "Everything for Windows and Linux games is installed: Steam with Proton, Wine, and the tools that make games run smoother. Choose Gaming, Everyday, or Automatic; gaming mode switches on by itself when a game starts.",
     "Semua yang diperlukan untuk permainan Windows dan Linux sudah dipasang: Steam dengan Proton, Wine, dan alat yang menjadikan permainan lebih lancar. Pilih Gaming, Everyday atau Automatic; mod permainan dihidupkan sendiri apabila permainan bermula.",
     [("GameMode, MangoHud, Gamescope", "GameMode, MangoHud, Gamescope"),
      ("Windows programs (.exe and .msi) open with a double-click", "Program Windows (.exe dan .msi) dibuka dengan dwiklik"),
      ("XanMod kernel, LTS kernel as a fallback", "Kernel XanMod, kernel LTS sebagai sandaran")]),
    ("Applications", "Aplikasi",
     "Software offers the applications and games of Flathub and the AUR. The most used ones are already installed.",
     "Software menawarkan aplikasi dan permainan daripada Flathub dan AUR. Aplikasi yang paling kerap digunakan sudah dipasang.",
     [("Helium, ONLYOFFICE, Spotify, Vesktop, ZapZap", "Helium, ONLYOFFICE, Spotify, Vesktop, ZapZap"),
      ("Faugus Launcher, Prism Launcher, Sober, ProtonPlus", "Faugus Launcher, Prism Launcher, Sober, ProtonPlus"),
      ("Files, Gwenview, Haruna, Okular, qBittorrent, GNOME Boxes", "Files, Gwenview, Haruna, Okular, qBittorrent, GNOME Boxes")]),
    ("Drivers", "Pemacu",
     "Open-source drivers for AMD, Intel, and NVIDIA graphics are included. Drivers finds what is still missing or out of date and installs it, including the NVIDIA driver, and you can search for any other driver yourself.",
     "Pemacu sumber terbuka untuk grafik AMD, Intel dan NVIDIA sudah disertakan. Drivers mencari apa yang masih tiada atau lapuk dan memasangnya, termasuk pemacu NVIDIA, dan anda boleh mencari pemacu lain sendiri.",
     [("NVIDIA driver for GeForce 16, RTX 20, and newer", "Pemacu NVIDIA untuk GeForce 16, RTX 20 dan lebih baharu"),
      ("Wi-Fi, Bluetooth, sound, printers, and scanners", "Wi-Fi, Bluetooth, bunyi, pencetak dan pengimbas"),
      ("Shows the driver every device uses", "Menunjukkan pemacu yang digunakan oleh setiap peranti")]),
    ("Updates", "Kemas kini",
     "Software checks for updates in the background and tells you when they are ready. The system and your applications are updated together; a restart is asked for only when the system changes, and a new kernel is installed during the restart with its progress on the boot screen.",
     "Software menyemak kemas kini di latar belakang dan memberitahu anda apabila ia sedia. Sistem dan aplikasi anda dikemas kini bersama; mula semula hanya diminta apabila sistem berubah, dan kernel baharu dipasang semasa mula semula dengan kemajuannya pada skrin but.",
     [("Snapshots before and after every update on Btrfs", "Snapshot sebelum dan selepas setiap kemas kini pada Btrfs"),
      ("New desktop versions tested before they are installed", "Versi desktop baharu diuji sebelum dipasang"),
      ("Reset System, with many warnings, when nothing else helps", "Reset System, dengan banyak amaran, apabila tiada cara lain")]),
    ("Installation", "Pemasangan",
     "An installer that works without an internet connection, with a browser and GParted on the installation medium. Your account and the look are set at the first start.",
     "Pemasang yang berfungsi tanpa sambungan internet, dengan pelayar dan GParted dalam media pemasangan. Akaun anda dan rupa desktop ditetapkan semasa kali pertama dihidupkan.",
     [("UEFI and BIOS", "UEFI dan BIOS"), ("Btrfs with snapshots, or ext4", "Btrfs dengan snapshot, atau ext4"),
      ("Multimedia codecs included", "Codec multimedia disertakan")]),
]
group_html = ""
for h_en, h_ms, p_en, p_ms, items in groups:
    lis = "".join(f"<li>{t(a, c)}</li>" for a, c in items)
    group_html += f"""
      <div class="group" id="{h_en.lower()}">
        {b("h2", h_en, h_ms)}
        {b("p", p_en, p_ms)}
        <ul class="ticks">{lis}</ul>
      </div>"""
gallery = "".join(f'<figure>{shot(n, a, c)}<figcaption>{t(a, c)}</figcaption></figure>' for n, a, c in [
    ("welcome", "Welcome", "Welcome"),
    ("files", "Files", "Files"),
    ("office", "ONLYOFFICE", "ONLYOFFICE"),
    ("browser", "The new tab page of Helium", "Halaman tab baharu Helium"),
    ("settings", "System Settings", "System Settings"),
    ("game-2", "Windows games with Proton", "Permainan Windows dengan Proton"),
])
features = page_head("Everything you need, already installed", "Semua yang anda perlukan, sudah dipasang",
                     f"What comes with Choutes Project {VERSION}, from the desktop to the tools for games.",
                     f"Apa yang disertakan dengan Choutes Project {VERSION}, daripada desktop hingga alat untuk permainan.") + f"""
<section class="section">
  <div class="wrap">
    {shot("drivers", "Drivers on Choutes Project", "Drivers di Choutes Project")}
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="groups">{group_html}
    </div>
  </div>
</section>
<section class="section" id="applications">
  <div class="wrap">
    <div class="section-head">
      {b("h2", "A closer look", "Lihat dengan lebih dekat")}
    </div>
    <div class="gallery">{gallery}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap center">
    <a class="button primary" href="download.html">{ICON_DOWNLOAD}{t("Download Choutes Project", "Muat turun Choutes Project")}</a>
  </div>
</section>"""
page("features.html", "Features", "Ciri-ciri",
     "The desktop, games, applications, drivers, updates, and installer of Choutes Project.", features)

# ---------------------------------------------------------------------------------------------
# Download
download = page_head("Download Choutes Project", "Muat turun Choutes Project",
                     "One image for every computer: install it from a USB drive, with or without an internet connection.",
                     "Satu imej untuk setiap komputer: pasang daripada pemacu USB, dengan atau tanpa sambungan internet.",
                     eyebrow=(f"Version {VERSION}", f"Versi {VERSION}")) + f"""
<section class="section">
  <div class="wrap release">
    <div class="release-card">
      <h2>Choutes Project <span data-release="version">{VERSION}</span></h2>
      {b("p", "Released on 14 November 2026. Read the <a href=\"" + RELEASE_NOTES + "\">release notes</a>.",
             "Dikeluarkan pada 14 November 2026. Baca <a href=\"" + RELEASE_NOTES + "\">nota keluaran</a>.", 'class="sub"')}
      <dl class="facts">
        <dt>{t("File", "Fail")}</dt><dd><code data-release="file">{ISO}</code></dd>
        <dt>{t("Size", "Saiz")}</dt><dd data-release="size"></dd>
        <dt>{t("Architecture", "Seni bina")}</dt><dd>{t("64-bit (x86-64-v2)", "64-bit (x86-64-v2)")}</dd>
        <dt>{t("Kernel", "Kernel")}</dt><dd>{t("XanMod, with LTS as a fallback", "XanMod, dengan LTS sebagai sandaran")}</dd>
        <dt>SHA-256</dt>
        <dd>
          <div class="hash" data-when="hash" hidden><code id="sha256"></code><button class="copy" type="button" data-copy="sha256">{t("Copy", "Salin")}</button></div>
          <span data-when="nohash">{t("Published together with the download", "Diterbitkan bersama muat turun")}</span>
        </dd>
      </dl>
    </div>
    <aside class="get" aria-label="Download">
      {mascot("wave", "mascot mascot-get")}
      <div class="status" data-when="waiting">{t("Coming soon", "Akan datang")}</div>
      <div class="status ready" data-when="ready" hidden>{t("Available", "Tersedia")}</div>
      <a class="button primary" id="download-button" aria-disabled="true" tabindex="-1" role="link">
        {ICON_DOWNLOAD}<span data-when="ready" hidden>{t("Download from MediaFire", "Muat turun dari MediaFire")}</span><span data-when="waiting">{t("Download not available yet", "Muat turun belum tersedia")}</span>
      </a>
      <a class="button outline mirror" id="mirror-button" href="{GDRIVE or '#'}" hidden>{ICON_DOWNLOAD}{t("Download from Google Drive", "Muat turun dari Google Drive")}</a>
      <a class="button outline mirror" id="mirror2-button" href="{_REL.get("mirror2") or '#'}" hidden>{ICON_DOWNLOAD}{t("Download from Gofile", "Muat turun dari Gofile")}</a>
      <p data-when="waiting">{t("The download opens here soon. Join the <a href=\"" + DISCORD + "\">Choutes Project Discord server</a> to hear when it is ready.",
                                 "Muat turun akan dibuka di sini tidak lama lagi. Sertai <a href=\"" + DISCORD + "\">pelayan Discord Choutes Project</a> untuk mengetahui bila ia sedia.")}</p>
      <p data-when="ready" hidden>{t("After the download, check the SHA-256 checksum before you write the image to a USB drive.",
                                     "Selepas muat turun, semak checksum SHA-256 sebelum anda menulis imej ke pemacu USB.")}</p>
    </aside>
  </div>
</section>

<section class="section" id="requirements">
  <div class="wrap">
    <div class="section-head">
      {b("h2", "System requirements", "Keperluan sistem")}
    </div>
    <div class="table-scroll">
      <table class="req">
        <thead><tr><th scope="col"></th><th scope="col">{t("Minimum", "Minimum")}</th><th scope="col">{t("Recommended", "Disyorkan")}</th></tr></thead>
        <tbody>
          <tr><th scope="row">{t("Processor", "Pemproses")}</th><td>{t("64-bit with x86-64-v2: Intel Core i3 2nd generation, AMD FX, or newer", "64-bit dengan x86-64-v2: Intel Core i3 generasi ke-2, AMD FX, atau lebih baharu")}</td><td>{t("Intel Core i5 8th generation, AMD Ryzen 5 2000 series, or newer", "Intel Core i5 generasi ke-8, AMD Ryzen 5 siri 2000, atau lebih baharu")}</td></tr>
          <tr><th scope="row">{t("Memory", "Memori")}</th><td>4 GB</td><td>{t("8 GB or more", "8 GB atau lebih")}</td></tr>
          <tr><th scope="row">{t("Storage", "Storan")}</th><td>40 GB</td><td>{t("120 GB on an SSD", "120 GB pada SSD")}</td></tr>
          <tr><th scope="row">{t("Graphics", "Grafik")}</th><td>OpenGL 3.3</td><td>{t("Vulkan 1.3: AMD Radeon RX 400 series, Intel Iris Xe or Arc, NVIDIA GeForce 16 series, or newer", "Vulkan 1.3: AMD Radeon siri RX 400, Intel Iris Xe atau Arc, NVIDIA GeForce siri 16, atau lebih baharu")}</td></tr>
          <tr><th scope="row">{t("Firmware", "Perisian tegar")}</th><td colspan="2">{t("UEFI or BIOS. Secure Boot must be turned off.", "UEFI atau BIOS. Secure Boot mesti dimatikan.")}</td></tr>
        </tbody>
      </table>
    </div>
    {b("p", "The NVIDIA driver is not on the installation medium: NVIDIA graphics start with the open-source Nouveau driver, and Drivers installs the NVIDIA driver after the installation (an internet connection is needed).",
           "Pemacu NVIDIA tiada dalam media pemasangan: grafik NVIDIA bermula dengan pemacu sumber terbuka Nouveau, dan Drivers memasang pemacu NVIDIA selepas pemasangan (sambungan internet diperlukan).", 'class="measure" style="margin-top:16px;color:var(--muted)"')}
  </div>
</section>

<section class="section" id="install">
  <div class="wrap">
    <div class="section-head">
      {b("h2", "How to install Choutes Project", "Cara memasang Choutes Project")}
      {b("p", "You need a USB drive of 8 GB or more. Everything on it is erased. The <a href=\"" + WIKI + "/installation.html\">Help Center</a> explains every step with pictures.",
             "Anda memerlukan pemacu USB 8 GB atau lebih. Semua kandungannya akan dipadam. <a href=\"" + WIKI + "/installation.html\">Pusat Bantuan</a> menerangkan setiap langkah dengan gambar.")}
    </div>
    <ol class="steps">
      <li><div>
        {b("h3", "Download the image", "Muat turun imej")}
        {b("p", f"Download <code>{ISO}</code> from MediaFire or Google Drive with the buttons on this page.",
               f"Muat turun <code>{ISO}</code> dari MediaFire atau Google Drive menggunakan butang di halaman ini.")}
      </div></li>
      <li><div>
        {b("h3", "Check the download", "Semak muat turun")}
        {b("p", "Compare the SHA-256 checksum of the file with the one above. If they differ, download the image again.",
               "Bandingkan checksum SHA-256 fail itu dengan yang di atas. Jika berbeza, muat turun imej sekali lagi.")}
        <p class="os">Windows (PowerShell)</p>
        <pre><code>Get-FileHash .\\{ISO} -Algorithm SHA256</code></pre>
        <p class="os">Linux</p>
        <pre><code>sha256sum {ISO}</code></pre>
        <p class="os">macOS</p>
        <pre><code>shasum -a 256 {ISO}</code></pre>
      </div></li>
      <li><div>
        {b("h3", "Write the image to a USB drive", "Tulis imej ke pemacu USB")}
        {b("p", "Use <a href=\"https://etcher.balena.io\">balenaEtcher</a> on Windows, macOS, or Linux, or <a href=\"https://rufus.ie\">Rufus</a> on Windows. In Rufus, choose <strong>DD Image mode</strong> when it asks.",
               "Gunakan <a href=\"https://etcher.balena.io\">balenaEtcher</a> di Windows, macOS atau Linux, atau <a href=\"https://rufus.ie\">Rufus</a> di Windows. Dalam Rufus, pilih <strong>DD Image mode</strong> apabila ditanya.")}
      </div></li>
      <li><div>
        {b("h3", "Start the computer from the USB drive", "Hidupkan komputer daripada pemacu USB")}
        {b("p", "Turn off Secure Boot in the firmware settings, then open the boot menu (often F12, F11, F8, or Esc while the computer starts) and choose the USB drive.",
               "Matikan Secure Boot dalam tetapan perisian tegar, kemudian buka menu but (biasanya F12, F11, F8 atau Esc semasa komputer dihidupkan) dan pilih pemacu USB.")}
      </div></li>
      <li><div>
        {b("h3", "Install", "Pasang")}
        {b("p", "The installer opens by itself. Choose whether to go online, your language, time zone, keyboard, and disk. When it is done, the computer restarts by itself; take out the USB drive.",
               "Pemasang dibuka dengan sendirinya. Pilih sama ada mahu dalam talian, bahasa, zon waktu, papan kekunci dan cakera anda. Apabila selesai, komputer dimulakan semula sendiri; keluarkan pemacu USB.")}
      </div></li>
      <li><div>
        {b("h3", "Create your account", "Cipta akaun anda")}
        {b("p", "At the first start, create your account and choose light or dark and your accent colour. Welcome then helps you with the rest.",
               "Semasa kali pertama dihidupkan, cipta akaun anda dan pilih terang atau gelap serta warna aksen anda. Welcome kemudian membantu anda dengan yang lain.")}
      </div></li>
    </ol>
  </div>
</section>"""
page("download.html", "Download", "Muat turun",
     f"Download Choutes Project {VERSION}: system requirements, checksum, and how to install it from a USB drive.",
     download, scripts=f'<script src="assets/js/release.js?v={ASSET_V}"></script>\n')

# ---------------------------------------------------------------------------------------------
# Community
community = page_head("Community", "Komuniti",
                      "Ask questions, report problems, share ideas, and help Choutes Project grow.",
                      "Tanya soalan, laporkan masalah, kongsi idea, dan bantu Choutes Project berkembang.") + f"""
<section class="section">
  <div class="wrap">
    <div class="links">
      <a class="link-card" href="{DISCORD}" id="help">
        {b("h3", "Discord", "Discord")}
        {b("p", "The home of the community: help, announcements, and chat with other users.",
               "Rumah komuniti: bantuan, pengumuman dan berbual dengan pengguna lain.")}
        <span class="go">{t("Join the server", "Sertai pelayan")}</span>
      </a>
      <a class="link-card" href="{WIKI}">
        {b("h3", "Help Center", "Pusat Bantuan")}
        {b("p", "Guides for installing Choutes Project, gaming, updates, and fixing common problems.",
               "Panduan untuk memasang Choutes Project, bermain permainan, kemas kini dan membaiki masalah biasa.")}
        <span class="go">{t("Open the Help Center", "Buka Pusat Bantuan")}</span>
      </a>
      <a class="link-card" href="{GITHUB}">
        {b("h3", "GitHub", "GitHub")}
        {b("p", "Release notes, problem reports, and suggestions.",
               "Nota keluaran, laporan masalah dan cadangan.")}
        <span class="go">{t("Open GitHub", "Buka GitHub")}</span>
      </a>
    </div>
  </div>
</section>
<section class="section" id="bugs">
  <div class="wrap prose">
    {b("h2", "Report a problem", "Laporkan masalah")}
    {b("p", "Found a bug? <a href=\"" + HUB + "/issues/new?template=bug_report.yml\">Report it on GitHub</a>. Open Konsole, run <code>choutes-diag</code>, and attach the file <code>choutes-diag.txt</code> from your home folder, together with what you did and what happened. Have an idea? <a href=\"" + HUB + "/issues/new?template=suggestion.yml\">Suggest it on GitHub</a>. For questions and help, ask in the help channel of the Discord server.",
           "Jumpa pepijat? <a href=\"" + HUB + "/issues/new?template=bug_report.yml\">Laporkan di GitHub</a>. Buka Konsole, jalankan <code>choutes-diag</code>, dan lampirkan fail <code>choutes-diag.txt</code> dari folder rumah anda, bersama apa yang anda lakukan dan apa yang berlaku. Ada idea? <a href=\"" + HUB + "/issues/new?template=suggestion.yml\">Cadangkan di GitHub</a>. Untuk soalan dan bantuan, tanya di saluran bantuan pelayan Discord.")}
    {b("h2", "Help Choutes Project", "Bantu Choutes Project")}
    {b("p", "Test Choutes Project on your computer and tell us on the Discord server what works and what does not, help other users, and share it with your friends.",
           "Uji Choutes Project pada komputer anda dan beritahu kami di pelayan Discord apa yang berfungsi dan apa yang tidak, bantu pengguna lain, dan kongsikannya dengan rakan anda.")}
    {b("p", "Security problems are reported privately, as the <a href=\"" + SECURITY + "\">security policy</a> describes.",
           "Masalah keselamatan dilaporkan secara peribadi, seperti yang diterangkan dalam <a href=\"" + SECURITY + "\">polisi keselamatan</a>.")}
  </div>
</section>"""
page("community.html", "Community", "Komuniti",
     "Get help with Choutes Project on Discord, read the Help Center, and report problems.", community)

# ---------------------------------------------------------------------------------------------
# About (the only page that names the country)
about = page_head("About Choutes Project", "Tentang Choutes Project",
                  "Why Choutes Project exists and how it is made.",
                  "Mengapa Choutes Project wujud dan bagaimana ia dibina.") + f"""
<section class="section">
  <div class="wrap prose about">
    {mascot("stand", "mascot mascot-about", "The Choutes Project stick figure", "Watak orang lidi Choutes Project")}
    {b("h2", "Why Choutes Project", "Mengapa Choutes Project")}
    {b("p", "Choutes Project was created so that anyone can play their games and do their everyday work on Linux without spending hours setting the system up. It brings the speed and the rolling updates of Arch Linux together with a polished desktop of its own, an installer that works without the internet, and the tools for gaming, ready from the first start.",
           "Choutes Project dicipta supaya sesiapa sahaja boleh bermain permainan dan melakukan kerja harian di Linux tanpa menghabiskan berjam-jam menyediakan sistem. Ia menggabungkan kepantasan dan kemas kini berterusan Arch Linux dengan desktop tersendiri yang kemas, pemasang yang berfungsi tanpa internet, serta alat untuk permainan yang sedia sejak kali pertama dihidupkan.")}
    <div id="goals"></div>
    {b("h2", "Our goals", "Matlamat kami")}
    {b("p", "A fast and stable system on new and older computers, drivers and applications that just work, updates that can be undone, and a desktop with its own identity. Choutes Project stays free to download and use.",
           "Sistem yang pantas dan stabil pada komputer baharu dan lama, pemacu dan aplikasi yang terus berfungsi, kemas kini yang boleh dibatalkan, dan desktop dengan identiti tersendiri. Choutes Project kekal percuma untuk dimuat turun dan digunakan.")}
    {b("h2", "Made in Malaysia", "Buatan Malaysia")}
    {b("p", "Choutes Project is created and maintained in Malaysia, with ideas from its community.",
           "Choutes Project dicipta dan diselenggara di Malaysia, dengan idea daripada komunitinya.")}
    {b("h2", "How it is built", "Bagaimana ia dibina")}
    {b("p", "Choutes Project uses the packages of Arch Linux and adds its own from a signed package repository (<a href=\"" + PKGSITE + "\">packages.choutes.com</a>): the desktop looks, Software, Drivers, Cleaner, Welcome, Reset System, and the settings that make it work from the first start. New versions of the desktop are tested before they reach users.",
           "Choutes Project menggunakan pakej Arch Linux dan menambah pakejnya sendiri daripada repositori pakej yang ditandatangani (<a href=\"" + PKGSITE + "\">packages.choutes.com</a>): rupa desktop, Software, Drivers, Cleaner, Welcome, Reset System, dan tetapan yang menjadikannya berfungsi sejak kali pertama dihidupkan. Versi baharu desktop diuji sebelum sampai kepada pengguna.")}
    {b("h2", "Contact", "Hubungi")}
    {b("p", "Write to <a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a>. For help with the system, the <a href=\"" + DISCORD + "\">Discord server</a> answers faster.",
           "Tulis kepada <a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a>. Untuk bantuan dengan sistem, <a href=\"" + DISCORD + "\">pelayan Discord</a> menjawab lebih cepat.")}
    <div id="licence"></div>
    {b("h2", "Licence", "Lesen")}
    {b("p", "The source code is licensed under the GNU General Public License, version 3 or later. The name, logo, and artwork are not covered by that licence. Choutes Project is an independent project and is not affiliated with Arch Linux.",
           "Kod sumber dilesenkan di bawah GNU General Public License, versi 3 atau lebih baharu. Nama, logo dan karya seni tidak termasuk dalam lesen tersebut. Choutes Project ialah projek bebas dan tidak bergabung dengan Arch Linux.")}
  </div>
</section>"""
page("about.html", "About", "Tentang", "Why Choutes Project exists, where it is made, and how it is built.", about)

# ---------------------------------------------------------------------------------------------
# Donate
donate = page_head("Support Choutes Project", "Sokong Choutes Project",
                   "Choutes Project is free. Donations help it grow.",
                   "Choutes Project percuma. Derma membantunya berkembang.") + f"""
<section class="section">
  <div class="wrap">
    <div class="band band-mascot">
      {mascot("celebrate", "mascot mascot-band")}
      <div>
        {b("h2", "Donate through Sociabuzz", "Derma melalui Sociabuzz")}
        {b("p", "Every donation goes to the development of Choutes Project: more time for new features and fixes, and testing on more hardware.",
               "Setiap derma digunakan untuk pembangunan Choutes Project: lebih banyak masa untuk ciri baharu dan pembaikan, serta ujian pada lebih banyak perkakasan.")}
      </div>
      <div class="actions">
        <a class="button primary" href="{DONATE}">{t("Donate", "Derma")}</a>
      </div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap prose">
    {b("h2", "Other ways to help", "Cara lain untuk membantu")}
    {b("p", "Tell your friends about Choutes Project, help other users on the <a href=\"" + DISCORD + "\">Discord server</a>, and report problems you find. See the <a href=\"community.html\">Community</a> page.",
           "Ceritakan tentang Choutes Project kepada rakan anda, bantu pengguna lain di <a href=\"" + DISCORD + "\">pelayan Discord</a>, dan laporkan masalah yang anda temui. Lihat halaman <a href=\"community.html\">Komuniti</a>.")}
  </div>
</section>"""
page("donate.html", "Donate", "Derma", "Support the development of Choutes Project with a donation.", donate)

# ---------------------------------------------------------------------------------------------
# 404
notfound = page_head("This page does not exist", "Halaman ini tidak wujud",
                     "The link may be old or mistyped. Start again from the home page.",
                     "Pautan itu mungkin lama atau salah taip. Mulakan semula dari halaman utama.") + f"""
<section class="section">
  <div class="wrap lost">
    {mascot("stand", "mascot mascot-lost")}
    <a class="button primary" href="index.html">{t("Go to the home page", "Pergi ke halaman utama")}</a>
  </div>
</section>"""
page("404.html", "Page not found", "Halaman tidak dijumpai", "This page does not exist.", notfound, base=True)

# ---------------------------------------------------------------------------------------------
# Download details, sitemap
rel = dict(_REL)
(OUT / "assets/js/release.js").write_text(
    "/*\n  The Choutes Project image offered on the Download page.\n\n"
    "  \"url\" is the download link of the image, \"mirror\" a second link to the same image, \"sha256\" its\n"
    "  SHA-256 checksum, and \"size\" its size. While \"url\" is empty, the download buttons show\n"
    "  \"Download not available yet\"; with a link they open by themselves.\n*/\n"
    "window.CHOUTES_RELEASE = " + _json.dumps(rel, indent=2) + ";\n", encoding="utf-8")
urls = ["", "features.html", "download.html", "community.html", "about.html", "donate.html"]
(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>https://choutes.com/{u}</loc><lastmod>{rel['released']}</lastmod></url>\n" for u in urls)
    + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://choutes.com/sitemap.xml\n", encoding="utf-8")
print("pages written to", OUT)

