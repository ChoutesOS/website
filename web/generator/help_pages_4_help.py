# ChoutesOS wiki, part 4: Help. Executed by wiki.py.

page("troubleshooting", "help", "Troubleshooting", "Penyelesaian masalah",
     "Solutions for common problems, from the installation to everyday use.",
     "Penyelesaian untuk masalah biasa, daripada pemasangan hingga penggunaan harian.",
     NOTE("warn", "Known issues in the 2026.12.23 update: Dolphin cannot open, and some computers can be very slow. A further update will fix them. <a href=\"https://blog.choutes.com/p/2026-12-23-known-issues\">Read the known issues</a>.", "Masalah yang diketahui dalam kemas kini 2026.12.23: Dolphin tidak dapat dibuka, dan sesetengah komputer boleh menjadi sangat perlahan. Kemas kini seterusnya akan membaikinya. <a href=\"https://blog.choutes.com/p/2026-12-23-known-issues\">Baca masalah yang diketahui</a>.")
     + H2("usb", "The computer does not start from the USB drive", "Komputer tidak dapat dimulakan daripada pemacu USB")
     + UL(("Turn off Secure Boot in the firmware settings: the installation medium does not start with it on.", "Matikan Secure Boot dalam tetapan perisian tegar: media pemasangan tidak boleh dimulakan jika ia dihidupkan."),
          ("Check the SHA-256 checksum of the image, then write it again; in Rufus, choose DD Image mode.", "Semak checksum SHA-256 imej, kemudian tulis semula; dalam Rufus, pilih DD Image mode."),
          ("Choose the UEFI entry of the USB drive in the boot menu of the firmware.", "Pilih entri UEFI pemacu USB dalam menu but perisian tegar."),
          ("Try another USB port, preferably directly on the computer, or another USB drive.", "Cuba port USB lain, sebaiknya terus pada komputer, atau pemacu USB lain."),
          ("Ventoy: if it stops at <code>[rootfs ~]#</code>, choose Boot in grub2 mode; see " + A("usb.html#ventoy", "Ventoy", "Ventoy") + ".",
           "Ventoy: jika ia berhenti di <code>[rootfs ~]#</code>, pilih Boot in grub2 mode; lihat " + A("usb.html#ventoy", "Ventoy", "Ventoy") + "."))
     + H2("logo-stays", "The boot logo stays on the screen (older UEFI computers)", "Logo but kekal di skrin (komputer UEFI lama)")
     + P("On some early UEFI motherboards, from around 2011 to 2013 (for example with an Intel H61 or H67 chipset), started in UEFI mode with CSM turned off, the boot logo stays on the screen although ChoutesOS has finished starting behind it. Safe graphics and the LTS kernel do not change this.",
         "Pada sesetengah papan induk UEFI awal, sekitar 2011 hingga 2013 (contohnya dengan cipset Intel H61 atau H67), yang dimulakan dalam mod UEFI dengan CSM dimatikan, logo but kekal di skrin walaupun ChoutesOS sudah selesai bermula di belakangnya. Safe graphics dan kernel LTS tidak mengubahnya.")
     + STEPS(("Switch the screen", "Tukar skrin", "Press " + KBD("Ctrl", "Alt", "F2") + " (or F3 to F7). The installer, or the login screen of an installed system, appears.",
              "Tekan " + KBD("Ctrl", "Alt", "F2") + " (atau F3 hingga F7). Pemasang, atau skrin log masuk sistem yang telah dipasang, akan muncul."),
             ("Start without the boot logo", "Mulakan tanpa logo but", "In the menu of the installation drive, select the entry and press " + KBD("e") + " (UEFI) or " + KBD("Tab") + " (BIOS), remove the word <code>splash</code> from the line, and press " + KBD("Enter") + ". On an installed system, do the same in the GRUB menu and start with " + KBD("Ctrl", "X") + "; see " + A("kernels-and-boot.html#params", "Kernels and the boot menu", "Kernel dan menu but") + ".",
              "Dalam menu pemacu pemasangan, pilih entri dan tekan " + KBD("e") + " (UEFI) atau " + KBD("Tab") + " (BIOS), buang perkataan <code>splash</code> daripada baris itu, dan tekan " + KBD("Enter") + ". Pada sistem yang telah dipasang, lakukan perkara yang sama dalam menu GRUB dan mulakan dengan " + KBD("Ctrl", "X") + "; lihat " + A("kernels-and-boot.html#params", "Kernels and the boot menu", "Kernel dan menu but") + "."),
             ("Keep it that way", "Kekalkan begitu", "After the installation, remove <code>splash</code> from <code>GRUB_CMDLINE_LINUX_DEFAULT</code> in <code>/etc/default/grub</code> and run <code>sudo grub-mkconfig -o /boot/grub/grub.cfg</code>. The computer then starts with text messages instead of the logo; everything else works as usual.",
              "Selepas pemasangan, buang <code>splash</code> daripada <code>GRUB_CMDLINE_LINUX_DEFAULT</code> dalam <code>/etc/default/grub</code> dan jalankan <code>sudo grub-mkconfig -o /boot/grub/grub.cfg</code>. Komputer kemudian bermula dengan mesej teks dan bukan logo; semua yang lain berfungsi seperti biasa."))
     + H2("no-disk", "The installer finds no disk", "Pemasang tidak menjumpai cakera")
     + P("Many laptops set their SSD to Intel RST, RAID, or Optane. Linux needs AHCI: change the SATA or storage mode in the firmware settings. If Windows is installed, it must be prepared for this change first (Safe Mode once), or Windows does not start any more; ask on Discord if you are unsure.",
         "Banyak komputer riba menetapkan SSD kepada Intel RST, RAID atau Optane. Linux memerlukan AHCI: tukar mod SATA atau storan dalam tetapan perisian tegar. Jika Windows dipasang, ia mesti disediakan untuk perubahan ini dahulu (Safe Mode sekali), jika tidak Windows tidak akan bermula lagi; tanya di Discord jika anda tidak pasti.")
     + H2("black-screen", "Black screen at the start", "Skrin hitam semasa permulaan")
     + STEPS(("Wait a minute", "Tunggu seminit", "The first start after an update of the graphics driver can take longer.",
              "Permulaan pertama selepas kemas kini pemacu grafik boleh mengambil masa lebih lama."),
             ("Start with nomodeset", "Mulakan dengan nomodeset", "Open the boot menu (hold Shift or press Esc right after the firmware logo), select the entry, press e, add nomodeset at the end of the line that starts with linux, and press Ctrl+X. Then install or change the graphics driver in Drivers.",
              "Buka menu but (tahan Shift atau tekan Esc sejurus selepas logo perisian tegar), pilih entri, tekan e, tambah nomodeset di hujung baris yang bermula dengan linux, dan tekan Ctrl+X. Kemudian pasang atau tukar pemacu grafik dalam Drivers."),
             ("Restore a snapshot", "Pulihkan snapshot", "If it started after an update, restore the snapshot from before it; see " + A("snapshots.html", "Snapshots", "Snapshot") + ".",
              "Jika ia bermula selepas kemas kini, pulihkan snapshot sebelumnya; lihat " + A("snapshots.html", "Snapshots", "Snapshot") + "."))
     + H2("tty", "A text console for repairs", "Konsol teks untuk pembaikan")
     + P("When the desktop does not appear, press " + KBD("Ctrl", "Alt", "F3") + " for a text console, log in with your user name and password, and run commands from there (for example <code>choutes-diag</code>). " + KBD("Ctrl", "Alt", "F1") + " or " + KBD("Ctrl", "Alt", "F2") + " goes back to the login screen.",
         "Apabila desktop tidak muncul, tekan " + KBD("Ctrl", "Alt", "F3") + " untuk konsol teks, log masuk dengan nama pengguna dan kata laluan anda, dan jalankan arahan dari situ (contohnya <code>choutes-diag</code>). " + KBD("Ctrl", "Alt", "F1") + " atau " + KBD("Ctrl", "Alt", "F2") + " kembali ke skrin log masuk.")
     + H2("windows-missing", "Windows is missing from the boot menu", "Windows tiada dalam menu but")
     + P("The boot menu looks for other systems when it is made. Run this once; Windows Boot Manager is then listed:",
         "Menu but mencari sistem lain apabila ia dibuat. Jalankan ini sekali; Windows Boot Manager kemudian disenaraikan:")
     + CODE("sudo grub-mkconfig -o /boot/grub/grub.cfg")
     + P("If Windows starts directly instead of ChoutesOS, see " + A("dual-boot.html#order", "Dual boot with Windows", "Dwi-but dengan Windows") + ".",
         "Jika Windows dimulakan terus dan bukan ChoutesOS, lihat " + A("dual-boot.html#order", "Dual boot with Windows", "Dwi-but dengan Windows") + ".")
     + H2("wifi", "No Wi-Fi", "Tiada Wi-Fi")
     + UL(("Check that Wi-Fi is on in the network icon, and that airplane mode is off.", "Pastikan Wi-Fi dihidupkan dalam ikon rangkaian, dan mod pesawat dimatikan."),
          ("Connect a network cable or use USB tethering of a phone, then open Drivers: it shows when a Wi-Fi driver (for example for Broadcom) is missing.", "Sambungkan kabel rangkaian atau gunakan USB tethering telefon, kemudian buka Drivers: ia menunjukkan jika pemacu Wi-Fi (contohnya untuk Broadcom) tiada."),
          ("Dual boot: Windows Fast Startup can leave the Wi-Fi card switched off. Turn Fast Startup off in Windows and turn the computer off completely once.", "Dwi-but: Windows Fast Startup boleh menyebabkan kad Wi-Fi dimatikan. Matikan Fast Startup dalam Windows dan matikan komputer sepenuhnya sekali."))
     + H2("sound", "No sound", "Tiada bunyi")
     + UL(("Click the sound icon and check the volume and the output device (speakers, headphones, HDMI).", "Klik ikon bunyi dan semak kelantangan dan peranti output (pembesar suara, fon kepala, HDMI)."),
          ("System Settings &gt; Sound: choose the right profile of the device (for example Analog Stereo Duplex).", "System Settings &gt; Sound: pilih profil peranti yang betul (contohnya Analog Stereo Duplex)."),
          ("Restart the sound system without logging out:", "Mulakan semula sistem bunyi tanpa log keluar:"))
     + CODE("systemctl --user restart pipewire pipewire-pulse wireplumber")
     + H2("terminal", "\"ChoutesOS updates are installed in Software\"", "\"ChoutesOS updates are installed in Software\"")
     + P(f'This appears when the system is updated from a terminal (pacman -Syu, paru, yay). Use Software or <code>choutes update</code>; see {A("updates.html#terminal", "Updates", "Kemas kini")}. Installing a new application with <code>choutes install name</code> or <code>sudo pacman -S name</code> still works.',
         f'Ini muncul apabila sistem dikemas kini dari terminal (pacman -Syu, paru, yay). Gunakan Software atau <code>choutes update</code>; lihat {A("updates.html#terminal", "Updates", "Kemas kini")}. Memasang aplikasi baharu dengan <code>choutes install nama</code> atau <code>sudo pacman -S nama</code> masih berfungsi.')
     + H2("desktop", "\"Another desktop environment would break it\"", "\"Another desktop environment would break it\"")
     + P("ChoutesOS is made for KDE Plasma and its settings, so other desktop environments and window managers (GNOME, Xfce, Hyprland, and others) cannot be installed.",
         "ChoutesOS dibina untuk KDE Plasma dan tetapannya, jadi persekitaran desktop dan pengurus tetingkap lain (GNOME, Xfce, Hyprland dan lain-lain) tidak boleh dipasang.")
     + H2("update-failed", "An update failed", "Kemas kini gagal")
     + STEPS(("Copy the log", "Salin log", "Choose Copy Log in Software.", "Pilih Copy Log dalam Software."),
             ("Check the internet", "Semak internet", "Many failures are a lost connection or a busy mirror: wait a few minutes and choose Update All again.",
              "Banyak kegagalan disebabkan sambungan terputus atau cermin yang sibuk: tunggu beberapa minit dan pilih Update All sekali lagi."),
             ("Ask for help", "Minta bantuan", "If it fails again, paste the log on the ChoutesOS Discord server. Do not force it from a terminal.",
              "Jika gagal lagi, tampal log di pelayan Discord ChoutesOS. Jangan paksa dari terminal."))
     + H2("after-update", "Something stopped working after an update", "Sesuatu berhenti berfungsi selepas kemas kini")
     + P(f'Restart first: many updates take effect only then. If it still does not work, restore {A("snapshots.html", "the snapshot", "snapshot")} from before the update and tell me on Discord which update it was.',
         f'Mulakan semula dahulu: banyak kemas kini hanya berkuat kuasa selepas itu. Jika masih tidak berfungsi, pulihkan {A("snapshots.html", "the snapshot", "snapshot")} sebelum kemas kini dan beritahu saya di Discord kemas kini mana.')
     + H2("lock", "\"unable to lock database\"", "\"unable to lock database\"")
     + P("Another task of pacman is running, or one was cut off. See " + A("terminal.html#lock", "Software in the terminal", "Perisian dalam terminal") + ".",
         "Tugas pacman lain sedang berjalan, atau satu telah terputus. Lihat " + A("terminal.html#lock", "Software in the terminal", "Perisian dalam terminal") + ".")
     + H2("game", "A game does not start", "Permainan tidak bermula")
     + UL(("Look the game up on protondb.com and try the Proton version and launch options other players use.", "Cari permainan di protondb.com dan cuba versi Proton dan pilihan pelancaran yang digunakan pemain lain."),
          ("Try another Proton version (Properties &gt; Compatibility), for example GE-Proton from ProtonPlus.", "Cuba versi Proton lain (Properties &gt; Compatibility), contohnya GE-Proton daripada ProtonPlus."),
          ("With NVIDIA graphics, check in " + A("drivers.html", "Drivers") + " that the NVIDIA driver for the Choutes Kernel is installed.", "Dengan grafik NVIDIA, semak dalam " + A("drivers.html", "Drivers") + " bahawa pemacu NVIDIA untuk Choutes Kernel sudah dipasang."),
          ("Online games with kernel anti-cheat may not run on Linux at all; check areweanticheatyet.com.", "Permainan dalam talian dengan anti-tipu kernel mungkin langsung tidak berjalan di Linux; semak areweanticheatyet.com."))
     + H2("password", "Forgot the password", "Lupa kata laluan")
     + P("Another administrator can set a new password in System Settings &gt; Users. Without another administrator, ask on Discord: it can be reset from the installation medium.",
         "Pentadbir lain boleh menetapkan kata laluan baharu dalam System Settings &gt; Users. Tanpa pentadbir lain, tanya di Discord: ia boleh ditetapkan semula daripada media pemasangan.")
     + H2("diag", "A report for help", "Laporan untuk bantuan")
     + P("Open Konsole and run this. It writes a report of the system, boot settings, memory, desktop, and graphics to <code>choutes-diag.txt</code> in your home folder, which you can attach on Discord. It holds no passwords or personal files.",
         "Buka Konsole dan jalankan ini. Ia menulis laporan sistem, tetapan but, memori, desktop dan grafik ke <code>choutes-diag.txt</code> dalam folder rumah anda, yang boleh anda lampirkan di Discord. Ia tidak mengandungi kata laluan atau fail peribadi.")
     + CODE("choutes-diag"),
     "problem error usb boot secure boot rufus ventoy grub2 rootfs old uefi h61 h67 csm boot logo stuck frozen plymouth splash ctrl alt f2 no disk ahci raid rst optane black screen nomodeset lts kernel tty console windows missing grub wifi wireless broadcom sound audio pipewire pacman message desktop update failed snapshot lock database game proton anti-cheat password forgot diag diagnostics log")

page("faq", "help", "Frequently asked questions", "Soalan lazim",
     "Short answers to common questions.",
     "Jawapan ringkas kepada soalan biasa.",
     "".join(f'<details class="faq"><summary>{t(qe, qm)}</summary>{b("p", ae, am)}</details>' for qe, qm, ae, am in [
         ("Is ChoutesOS free?", "Adakah ChoutesOS percuma?",
          f'Yes, to download and to use. {A(SITE + "donate.html", "A donation", "Derma")} helps to keep it going.',
          f'Ya, untuk dimuat turun dan digunakan. {A(SITE + "donate.html", "A donation", "Derma")} membantu ChoutesOS terus berjalan.'),
         ("Is ChoutesOS Arch Linux?", "Adakah ChoutesOS ialah Arch Linux?",
          "ChoutesOS is based on Arch Linux and uses its packages, with the KDE Plasma desktop in its own look, its own tools and settings, and a signed package repository. It is an independent project and is not affiliated with Arch Linux.",
          "ChoutesOS berasaskan Arch Linux dan menggunakan pakejnya, dengan desktop KDE Plasma dalam rupanya sendiri, alat dan tetapannya sendiri, serta repositori pakej bertandatangan. Ia projek bebas dan tidak bergabung dengan Arch Linux."),
         ("Who is ChoutesOS for?", "Untuk siapa ChoutesOS?",
          "For people who want a fast computer for games and everyday use, ready from the first start, without setting up Arch Linux by hand.",
          "Untuk mereka yang mahukan komputer pantas untuk permainan dan kegunaan harian, sedia sejak permulaan pertama, tanpa perlu menyediakan Arch Linux secara manual."),
         ("Do I need to install ChoutesOS again for a new version?", "Perlukah saya memasang semula ChoutesOS untuk versi baharu?",
          "No. New versions arrive as normal updates in Software.",
          "Tidak. Versi baharu tiba sebagai kemas kini biasa dalam Software."),
         ("Can I keep Windows?", "Bolehkah saya mengekalkan Windows?",
          "Yes. Choose Install alongside in the installer and choose the size of each. See " + A("dual-boot.html", "Dual boot with Windows", "Dwi-but dengan Windows") + ".",
          "Boleh. Pilih Install alongside dalam pemasang dan pilih saiz masing-masing. Lihat " + A("dual-boot.html", "Dual boot with Windows", "Dwi-but dengan Windows") + "."),
         ("Why can I not run pacman -Syu?", "Mengapa saya tidak boleh menjalankan pacman -Syu?",
          "System updates are installed in Software or with choutes update, all together and with snapshots, so that the system keeps working. Installing new applications with choutes install or sudo pacman -S stays possible.",
          "Kemas kini sistem dipasang dalam Software atau dengan choutes update, semuanya bersama dan dengan snapshot, supaya sistem terus berfungsi. Memasang aplikasi baharu dengan choutes install atau sudo pacman -S masih boleh."),
         ("Will KDE Plasma be updated to a newer version?", "Adakah KDE Plasma akan dikemas kini ke versi lebih baharu?",
          "No. ChoutesOS stays on KDE Plasma 6.8.2, the version its desktop is made and tested for. The rest of the system keeps updating. See " + A("updates.html#plasma", "Updates", "Kemas kini") + ".",
          "Tidak. ChoutesOS kekal pada KDE Plasma 6.8.2, versi yang desktopnya dibuat dan diuji. Bahagian lain sistem terus dikemas kini. Lihat " + A("updates.html#plasma", "Updates", "Kemas kini") + "."),
         ("Can I use the AUR?", "Bolehkah saya menggunakan AUR?",
          "Yes, in Software: it builds AUR packages on your computer and keeps them updated.",
          "Boleh, dalam Software: ia membina pakej AUR pada komputer anda dan mengemas kininya."),
         ("Does ChoutesOS work with Secure Boot?", "Adakah ChoutesOS berfungsi dengan Secure Boot?",
          "Yes, on computers with 64-bit UEFI. Turn it off to install ChoutesOS, then set it up in Software and turn it on again. See " + A("secure-boot.html", "Secure Boot") + ".",
          "Ya, pada komputer dengan UEFI 64-bit. Matikannya untuk memasang ChoutesOS, kemudian sediakan dalam Software dan hidupkan semula. Lihat " + A("secure-boot.html", "Secure Boot") + "."),
         ("Does it work with NVIDIA graphics?", "Adakah ia berfungsi dengan grafik NVIDIA?",
          "Yes. Drivers installs the NVIDIA driver built for the Choutes Kernel: 620 for GeForce GTX 16 and RTX cards, 580 for GeForce GTX 750 to GTX 10 cards. The installer of the 2026.11.28 image is older than this support, so on a computer with only NVIDIA graphics it stops and tells you why. See " + A("drivers.html", "Drivers") + ".",
          "Ya. Drivers memasang pemacu NVIDIA yang dibina untuk Choutes Kernel: 620 untuk kad GeForce GTX 16 dan RTX, 580 untuk kad GeForce GTX 750 hingga GTX 10. Pemasang imej 2026.11.28 lebih lama daripada sokongan ini, jadi pada komputer yang hanya mempunyai grafik NVIDIA ia berhenti dan memberitahu sebabnya. Lihat " + A("drivers.html", "Drivers") + "."),
         ("Can I play my Windows games?", "Bolehkah saya bermain permainan Windows saya?",
          "Most of them, through Proton in Steam and Choutes Proton in Choutes Play. Some online games with kernel anti-cheat do not run on Linux. See " + A("gaming.html", "Gaming", "Permainan") + ".",
          "Kebanyakannya, melalui Proton dalam Steam dan Choutes Proton dalam Choutes Play. Sesetengah permainan dalam talian dengan anti-tipu kernel tidak berjalan di Linux. Lihat " + A("gaming.html", "Gaming", "Permainan") + "."),
         ("Can I install another desktop?", "Bolehkah saya memasang desktop lain?",
          "No. ChoutesOS is made for KDE Plasma and its settings, and other desktop environments would break it.",
          "Tidak. ChoutesOS dibina untuk KDE Plasma dan tetapannya, dan persekitaran desktop lain akan merosakkannya."),
         ("Does ChoutesOS collect data about me?", "Adakah ChoutesOS mengumpul data tentang saya?",
          "No. ChoutesOS sends no data about you. Software connects to the package servers, Flathub, and the AUR to find updates and applications.",
          "Tidak. ChoutesOS tidak menghantar data tentang anda. Software bersambung ke pelayan pakej, Flathub dan AUR untuk mencari kemas kini dan aplikasi."),
         ("How do I remove ChoutesOS?", "Bagaimana saya membuang ChoutesOS?",
          "Install another system over it, or, with dual boot, delete the ChoutesOS partitions in Windows Disk Management and set Windows Boot Manager first in the firmware settings.",
          "Pasang sistem lain di atasnya, atau, dengan dwi-but, padam partisyen ChoutesOS dalam Windows Disk Management dan tetapkan Windows Boot Manager di tempat pertama dalam tetapan perisian tegar."),
     ]),
     "faq questions free arch who windows dual boot pacman aur secure boot nvidia windows games anti-cheat desktop privacy data remove uninstall")

page("get-help", "help", "Get help", "Dapatkan bantuan",
     "Where to ask, and what to send so that a problem is solved quickly.",
     "Di mana untuk bertanya, dan apa yang perlu dihantar supaya masalah diselesaikan dengan cepat.",
     P("Search the Help Center first: many answers are here.", "Cari dalam Pusat Bantuan dahulu: banyak jawapan ada di sini.")
     + UL((f'<strong>Fastest:</strong> the #bug-reports channel of the {A(DISCORD, "ChoutesOS Discord server", "pelayan Discord ChoutesOS")}, for problems, and for questions in the other channels.',
           f'<strong>Paling pantas:</strong> saluran #bug-reports di {A(DISCORD, "ChoutesOS Discord server", "pelayan Discord ChoutesOS")}, untuk masalah, dan saluran lain untuk soalan.'),
          (f'<strong>Also possible:</strong> {A("https://github.com/ChoutesOS/ChoutesOS/issues/new?template=bug_report.yml", "a bug report on GitHub", "laporan pepijat di GitHub")}, and {A("https://github.com/ChoutesOS/ChoutesOS/issues/new?template=suggestion.yml", "ideas", "idea")} there too.',
           f'<strong>Juga boleh:</strong> {A("https://github.com/ChoutesOS/ChoutesOS/issues/new?template=bug_report.yml", "a bug report on GitHub", "laporan pepijat di GitHub")}, dan {A("https://github.com/ChoutesOS/ChoutesOS/issues/new?template=suggestion.yml", "ideas", "idea")} di sana juga.'),
          (f'<strong>Community:</strong> {A(REDDIT, "r/ChoutesOS on Reddit", "r/ChoutesOS di Reddit")}, for questions and to share your desktop.',
           f'<strong>Komuniti:</strong> {A(REDDIT, "r/ChoutesOS on Reddit", "r/ChoutesOS di Reddit")}, untuk soalan dan berkongsi desktop anda.'),
          (f'<strong>Like ChoutesOS?</strong> Write a review on {A(DISTROSCOPE, "DistroScope", "DistroScope")} or {A(SF_REVIEWS, "SourceForge", "SourceForge")}.',
           f'<strong>Suka ChoutesOS?</strong> Tulis ulasan di {A(DISTROSCOPE, "DistroScope", "DistroScope")} atau {A(SF_REVIEWS, "SourceForge", "SourceForge")}.'))
     + H2("send", "What to send", "Apa yang perlu dihantar")
     + UL(("What you did, what you expected, and what happened instead.", "Apa yang anda lakukan, apa yang anda jangkakan dan apa yang berlaku."),
          ("Your version (shown in About This System) and your computer (model, processor, graphics).", "Versi anda (ditunjukkan dalam About This System) dan komputer anda (model, pemproses, grafik)."),
          ("A screenshot (" + KBD("Print") + ") or a photo of the screen with the exact message.", "Tangkapan skrin (" + KBD("Print") + ") atau gambar skrin dengan mesej yang tepat."),
          ("The report of <code>choutes-diag</code> (choutes-diag.txt in your home folder).", "Laporan <code>choutes-diag</code> (choutes-diag.txt dalam folder rumah anda)."),
          ("For a failed update: the log from Copy Log in Software.", "Untuk kemas kini yang gagal: log daripada Copy Log dalam Software."),
          ("For a failed installation: installation.log from the home folder of the live system.", "Untuk pemasangan yang gagal: installation.log daripada folder rumah sistem langsung."))
     + NOTE("warn", "Never send your password or the BitLocker recovery key to anyone, also not to helpers on Discord.",
            "Jangan sekali-kali menghantar kata laluan atau kunci pemulihan BitLocker anda kepada sesiapa, termasuk pembantu di Discord.")
     + H2("security", "Security problems", "Masalah keselamatan")
     + P(f'Report security problems privately, as described in the {A(SECURITY, "security policy", "polisi keselamatan")}, not in public channels.',
         f'Laporkan masalah keselamatan secara peribadi, seperti yang diterangkan dalam {A(SECURITY, "security policy", "polisi keselamatan")}, bukan di saluran awam.')
     + H2("support", "Support ChoutesOS", "Sokong ChoutesOS")
     + P(f'ChoutesOS is free. Help other users on Discord, share ChoutesOS, or {A(SITE + "donate.html", "make a donation", "berikan derma")}.',
         f'ChoutesOS adalah percuma. Bantu pengguna lain di Discord, kongsi ChoutesOS, atau {A(SITE + "donate.html", "make a donation", "berikan derma")}.'),
     "help support discord bug report issue github suggestion idea diag log screenshot security donate")
