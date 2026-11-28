# Choutes Project wiki, part 2: Using Choutes Project. Executed by wiki.py.

page("desktop", "use", "The desktop", "Desktop",
     "The panel, the application menu, files, settings, and the most useful shortcuts.",
     "Panel, menu aplikasi, fail, tetapan dan pintasan yang paling berguna.",
     SHOT("desktop-light", "The Choutes Project desktop with the application menu open", "Desktop Choutes Project dengan menu aplikasi dibuka")
     + H2("panel", "The panel", "Panel")
     + UL(("<strong>Application menu</strong> (the Choutes Project logo, left): favourites, all applications by category, and search. Type right after opening it to search.", "<strong>Menu aplikasi</strong> (logo Choutes Project, kiri): kegemaran, semua aplikasi mengikut kategori, dan carian. Taip sejurus selepas membukanya untuk mencari."),
          ("<strong>Pinned applications</strong>: Dolphin, Helium, Steam, Software, and System Settings. Right-click an open application, then Pin to Task Manager, to add it.", "<strong>Aplikasi yang disematkan</strong>: Dolphin, Helium, Steam, Software dan System Settings. Klik kanan aplikasi yang dibuka, kemudian Pin to Task Manager, untuk menambahnya."),
          ("<strong>System tray</strong> (right): network, sound, Bluetooth, battery and power profile, clipboard, notifications, and the clock. Click the arrow for the hidden ones.", "<strong>Dulang sistem</strong> (kanan): rangkaian, bunyi, Bluetooth, bateri dan profil kuasa, papan keratan, pemberitahuan dan jam. Klik anak panah untuk yang tersembunyi."))
     + P("The panel follows the size of the screen: smaller on small screens. Right-click the panel, then Show Panel Configuration, to change it.",
         "Panel mengikut saiz skrin: lebih kecil pada skrin kecil. Klik kanan panel, kemudian Show Panel Configuration, untuk mengubahnya.")
     + H2("files", "Files", "Fail")
     + P("Dolphin is the file manager. Right-click a file or the empty space for actions such as Open With, Compress (Ark), and Open Terminal Here. Drives and USB drives appear under Devices. To change a system file, right-click it and choose Open as Administrator (kio-admin).",
         "Dolphin ialah pengurus fail. Klik kanan fail atau ruang kosong untuk tindakan seperti Open With, Compress (Ark) dan Open Terminal Here. Pemacu dan pemacu USB muncul di bawah Devices. Untuk mengubah fail sistem, klik kanan dan pilih Open as Administrator (kio-admin).")
     + H2("settings", "Settings", "Tetapan")
     + P("System Settings holds every setting of the desktop: display and scaling, sound, network, Bluetooth, users, region and language, power, and appearance.",
         "System Settings mengandungi setiap tetapan desktop: paparan dan penskalaan, bunyi, rangkaian, Bluetooth, pengguna, wilayah dan bahasa, kuasa, dan rupa.")
     + H2("shortcuts", "Keyboard shortcuts", "Pintasan papan kekunci")
     + TABLE([("Keys", "Kekunci"), ("Action", "Tindakan")], [
         [(KBD("Meta"), KBD("Meta")), ("Open the application menu (Meta is the Windows key)", "Buka menu aplikasi (Meta ialah kekunci Windows)")],
         [(KBD("Meta", "L"), KBD("Meta", "L")), ("Lock the screen", "Kunci skrin")],
         [(KBD("Meta", "E"), KBD("Meta", "E")), ("Open Dolphin", "Buka Dolphin")],
         [(KBD("Ctrl", "Alt", "T"), KBD("Ctrl", "Alt", "T")), ("Open Konsole (terminal)", "Buka Konsole (terminal)")],
         [(KBD("Alt", "Tab"), KBD("Alt", "Tab")), ("Switch between windows", "Bertukar antara tetingkap")],
         [(KBD("Meta", "W"), KBD("Meta", "W")), ("Overview of windows and desktops", "Gambaran keseluruhan tetingkap dan desktop")],
         [(KBD("Meta", "D"), KBD("Meta", "D")), ("Show the desktop", "Tunjukkan desktop")],
         [(KBD("Meta", "←") + " / " + KBD("Meta", "→"), KBD("Meta", "←") + " / " + KBD("Meta", "→")), ("Fill the left or right half of the screen", "Penuhi separuh kiri atau kanan skrin")],
         [(KBD("Print"), KBD("Print")), ("Take a screenshot (Spectacle)", "Ambil tangkapan skrin (Spectacle)")],
         [(KBD("Ctrl", "Shift", "Esc"), KBD("Ctrl", "Shift", "Esc")), ("Task Manager (Mission Center): see and end programs", "Task Manager (Mission Center): lihat dan tamatkan program")],
     ])
     + P("Change or add shortcuts in System Settings &gt; Keyboard &gt; Shortcuts.",
         "Ubah atau tambah pintasan dalam System Settings &gt; Keyboard &gt; Shortcuts.")
     + H2("lock", "Lock and log out", "Kunci dan log keluar")
     + P("The lock screen looks like the login screen. Type your password and press Enter to unlock. Sleep, Restart, Shut Down, and Log Out are at the bottom of the application menu.",
         "Skrin kunci kelihatan seperti skrin log masuk. Taip kata laluan dan tekan Enter untuk membuka kunci. Sleep, Restart, Shut Down dan Log Out berada di bahagian bawah menu aplikasi."),
     "desktop panel taskbar menu start favourites pin system tray dolphin files administrator kio-admin system settings shortcuts keyboard meta screenshot lock logout")

page("software", "use", "Software", "Software",
     "Find, install, and update applications and games.",
     "Cari, pasang dan kemas kini aplikasi dan permainan.",
     SHOT("software", "Software", "Software")
     + H2("sources", "Where the applications come from", "Dari mana aplikasi datang")
     + TABLE([("Source", "Sumber"), ("What it is", "Apakah ia")], [
         [("Flathub", "Flathub"), ("Applications in Flatpak format, with their own libraries, kept apart from the system and limited by permissions. Most applications come from here.", "Aplikasi dalam format Flatpak, dengan pustaka sendiri, diasingkan daripada sistem dan dihadkan oleh kebenaran. Kebanyakan aplikasi datang dari sini.")],
         [("AUR", "AUR"), ("The Arch User Repository: recipes made by the Arch Linux community. Software builds the package on your computer with paru, then installs it.", "Arch User Repository: resipi yang dibuat oleh komuniti Arch Linux. Software membina pakej pada komputer anda dengan paru, kemudian memasangnya.")],
     ])
     + NOTE("warn", "AUR packages are not checked by Choutes Project or Arch Linux. Install them only when you trust them: prefer applications with many votes and a recent update.",
            "Pakej AUR tidak disemak oleh Choutes Project atau Arch Linux. Pasang hanya jika anda mempercayainya: utamakan aplikasi dengan banyak undian dan kemas kini terkini.")
     + H2("find", "Find an application", "Cari aplikasi")
     + P("Discover shows chosen and popular applications. The categories Games, Create, Work, Internet, Develop, Learn, and Utilities list more. Search at the top looks through Flathub and the AUR together. An application page shows its developer, screenshots, size, and source.",
         "Discover menunjukkan aplikasi pilihan dan popular. Kategori Games, Create, Work, Internet, Develop, Learn dan Utilities menyenaraikan lebih banyak. Carian di bahagian atas mencari dalam Flathub dan AUR sekali gus. Halaman aplikasi menunjukkan pembangun, tangkapan skrin, saiz dan sumbernya.")
     + H2("install", "Install, open, and remove", "Pasang, buka dan buang")
     + STEPS(("Install", "Install", "Choose Install and give your password when it is asked.", "Pilih Install dan berikan kata laluan anda apabila diminta."),
             ("Open", "Open", "Open starts the application; it is also in the application menu.", "Open memulakan aplikasi; ia juga ada dalam menu aplikasi."),
             ("Remove", "Remove", "Installed lists the applications you installed; choose Remove. The parts of Choutes Project itself are not offered for removal.",
              "Installed menyenaraikan aplikasi yang anda pasang; pilih Remove. Bahagian Choutes Project sendiri tidak ditawarkan untuk dibuang."))
     + H2("password", "One password for 20 minutes", "Satu kata laluan selama 20 minit")
     + P("The administrator password is asked once. For the next 20 minutes, updates, applications, drivers, and AUR packages need no password again, in Software and in Drivers together, also after you close and open them again. After 20 minutes without a task, the password is asked again.",
         "Kata laluan pentadbir diminta sekali. Untuk 20 minit seterusnya, kemas kini, aplikasi, pemacu dan pakej AUR tidak memerlukan kata laluan lagi, dalam Software dan Drivers sekali gus, walaupun selepas anda menutup dan membukanya semula. Selepas 20 minit tanpa tugas, kata laluan diminta semula.")
     + H2("background", "In the background", "Di latar belakang")
     + P("Software starts in the background at every login (System Settings &gt; Autostart). It checks the Choutes Project packages and the Flatpak applications at every start and every 6 hours, and the system packages and the AUR once a week. A notification tells you about waiting updates and new versions, with Update Now. While a new KDE Plasma version is being tested, its system updates are not told until it is released (see " + A("updates.html#plasma", "Updates", "Kemas kini") + ").",
         "Software dimulakan di latar belakang pada setiap log masuk (System Settings &gt; Autostart). Ia menyemak pakej Choutes Project dan aplikasi Flatpak pada setiap permulaan dan setiap 6 jam, dan pakej sistem serta AUR seminggu sekali. Pemberitahuan memaklumkan anda tentang kemas kini yang menunggu dan versi baharu, dengan Update Now. Semasa versi KDE Plasma baharu diuji, kemas kini sistemnya tidak dimaklumkan sehingga ia dikeluarkan (lihat " + A("updates.html#plasma", "Updates", "Kemas kini") + ").")
     + H2("permissions", "Permissions of Flatpak applications", "Kebenaran aplikasi Flatpak")
     + P("Flatpak applications see only what they are allowed to: for example your Downloads folder, the network, or the camera. Flatseal (installed) shows and changes these permissions, for example to let an application read another folder.",
         "Aplikasi Flatpak hanya melihat apa yang dibenarkan: contohnya folder Downloads, rangkaian atau kamera. Flatseal (dipasang) menunjukkan dan mengubah kebenaran ini, contohnya untuk membenarkan aplikasi membaca folder lain."),
     "store app store flathub aur flatpak paru install remove application games password categories discover autostart notification permissions flatseal")

page("updates", "use", "Updates", "Kemas kini",
     "How the system stays up to date, safely, and why updates come only from Software.",
     "Bagaimana sistem sentiasa dikemas kini dengan selamat, dan mengapa kemas kini hanya datang dari Software.",
     SHOT("software-updates", "Updates in Software", "Kemas kini dalam Software")
     + H2("store", "Install updates", "Pasang kemas kini")
     + STEPS(("Open Updates", "Buka Updates", "Open Software and choose Updates, or choose Update Now in its notification. Check Now looks for updates at once.",
              "Buka Software dan pilih Updates, atau pilih Update Now dalam pemberitahuannya. Check Now mencari kemas kini serta-merta."),
             ("See what changes", "Lihat apa yang berubah", "Every update shows what it is (kernel, graphics driver, desktop, gaming, sound, network, system), its size, the old and new version, and a short note of its changes when one is available.",
              "Setiap kemas kini menunjukkan apa ia (kernel, pemacu grafik, desktop, permainan, bunyi, rangkaian, sistem), saiznya, versi lama dan baharu, serta nota ringkas tentang perubahannya jika ada."),
             ("Update All", "Update All", "Give your password once. Software installs the system update first, then the Flatpak applications, then builds and installs the AUR packages.",
              "Berikan kata laluan anda sekali. Software memasang kemas kini sistem dahulu, kemudian aplikasi Flatpak, kemudian membina dan memasang pakej AUR."),
             ("Restart when asked", "Mulakan semula apabila diminta", "A restart is asked for only after updates that change the running system: the kernel, systemd, glibc, Mesa, the processor microcode, firmware, Plasma Workspace, KWin, D-Bus, or Qt.",
              "Mulakan semula hanya diminta selepas kemas kini yang mengubah sistem yang sedang berjalan: kernel, systemd, glibc, Mesa, mikrokod pemproses, perisian tegar, Plasma Workspace, KWin, D-Bus atau Qt."))
     + H2("kernel", "Kernel updates at a restart", "Kemas kini kernel semasa dimulakan semula")
     + P("When an update brings a new kernel, it is installed while the computer restarts, before anyone logs in, so that nothing is in use while the kernel changes.",
         "Apabila kemas kini membawa kernel baharu, ia dipasang semasa komputer dimulakan semula, sebelum sesiapa log masuk, supaya tiada apa yang sedang digunakan semasa kernel bertukar.")
     + STEPS(("Download", "Muat turun", "Choose Update All. Software downloads everything first and builds the AUR packages, while you keep working. The internet is needed only for this step.",
              "Pilih Update All. Software memuat turun semuanya dahulu dan membina pakej AUR, sementara anda terus bekerja. Internet hanya diperlukan untuk langkah ini."),
             ("Restart", "Mulakan semula", "A notification gives you 60 seconds to save your work, with <strong>Restart Now</strong> and <strong>Cancel the Update</strong>. Then the computer restarts by itself.",
              "Pemberitahuan memberi anda 60 saat untuk menyimpan kerja, dengan <strong>Restart Now</strong> dan <strong>Cancel the Update</strong>. Kemudian komputer dimulakan semula dengan sendirinya."),
             ("Install", "Pasang", "The start screen shows <strong>Updating Choutes Project</strong>, the progress, and the last lines of the update. Do not turn the computer off. If a file is still missing, it connects to the internet with a network cable or a Wi-Fi network that is saved for all users.",
              "Skrin permulaan menunjukkan <strong>Updating Choutes Project</strong>, kemajuan, dan baris terakhir kemas kini. Jangan matikan komputer. Jika masih ada fail yang tiada, ia menyambung ke internet dengan kabel rangkaian atau rangkaian Wi-Fi yang disimpan untuk semua pengguna."),
             ("Done", "Selesai", "The computer restarts again into the new kernel. After you log in, a notification tells that the kernel was updated. If the update could not be installed, the computer starts as it was before, and the notification tells the reason.",
              "Komputer dimulakan semula sekali lagi ke kernel baharu. Selepas anda log masuk, pemberitahuan memaklumkan bahawa kernel telah dikemas kini. Jika kemas kini tidak dapat dipasang, komputer bermula seperti sebelumnya, dan pemberitahuan memaklumkan sebabnya."))
     + UL(("While an update is installed, Restart, Shut Down, and Sleep wait until it is done, also in the menu and with the power button.",
           "Semasa kemas kini dipasang, Restart, Shut Down dan Sleep menunggu sehingga ia selesai, termasuk dalam menu dan dengan butang kuasa."),
          ("After a start with the new kernel, the files that were left of the old one are removed by themselves. Nothing is removed while the computer still runs the old kernel.",
           "Selepas bermula dengan kernel baharu, fail yang tertinggal daripada kernel lama dibuang dengan sendirinya. Tiada apa yang dibuang semasa komputer masih menjalankan kernel lama."))
     + H2("whole", "One system update", "Satu kemas kini sistem")
     + P("Choutes Project is based on Arch Linux and uses a stable model: every Arch Linux package comes from one tested date, and a new version of Choutes Project moves that date for all packages together. Arch Linux supports only a complete update of all packages at once (partial updates can break programs), so Software always installs the Choutes Project and Arch Linux packages together, as one system update.",
         "Choutes Project berasaskan Arch Linux dan menggunakan model stabil: setiap pakej Arch Linux datang daripada satu tarikh yang diuji, dan versi baharu Choutes Project mengalihkan tarikh itu untuk semua pakej sekali gus. Arch Linux hanya menyokong kemas kini lengkap semua pakej sekali gus (kemas kini separa boleh merosakkan program), jadi Software sentiasa memasang pakej Choutes Project dan Arch Linux bersama, sebagai satu kemas kini sistem.")
     + H2("plasma", "New KDE Plasma versions are tested first", "Versi KDE Plasma baharu diuji dahulu")
     + P("The desktop of Choutes Project is built on KDE Plasma, with its own themes, lock screen, login screen, and first-start screen. Every new Plasma version, also a small bug-fix release, is tested with them before it is installed on your computer.",
         "Desktop Choutes Project dibina di atas KDE Plasma, dengan tema, skrin kunci, skrin log masuk dan skrin permulaan pertama tersendiri. Setiap versi Plasma baharu, termasuk keluaran pembaikan pepijat yang kecil, diuji bersamanya sebelum dipasang pada komputer anda.")
     + UL(("While a new Plasma version is being tested, the Updates page shows <strong>KDE Plasma … is being tested</strong>, how many system updates wait, and the date by which they are installed at the latest.",
           "Semasa versi Plasma baharu diuji, halaman Updates menunjukkan <strong>KDE Plasma … is being tested</strong>, berapa banyak kemas kini sistem yang menunggu, dan tarikh paling lewat ia dipasang."),
          ("The other system updates wait with it, because a newer Qt or KDE Frameworks without the matching Plasma could break the desktop.",
           "Kemas kini sistem yang lain menunggu bersamanya, kerana Qt atau KDE Frameworks yang lebih baharu tanpa Plasma yang sepadan boleh merosakkan desktop."),
          ("Choutes Project packages, Flatpak applications, and AUR packages keep updating as usual.",
           "Pakej Choutes Project, aplikasi Flatpak dan pakej AUR terus dikemas kini seperti biasa."),
          ("When the version is released for Choutes Project, Software finds it within a few hours and installs everything together. The wait never lasts longer than 14 days after KDE released the version, so security fixes are not held back.",
           "Apabila versi itu dikeluarkan untuk Choutes Project, Software menjumpainya dalam beberapa jam dan memasang semuanya bersama. Penantian tidak pernah lebih daripada 14 hari selepas KDE mengeluarkan versi itu, jadi pembaikan keselamatan tidak tertahan."))
     + NOTE("info", "Nothing needs to be done: Software handles this by itself.", "Tiada apa yang perlu dilakukan: Software menguruskannya sendiri.")
     + H2("safe", "Snapshots before and after", "Snapshot sebelum dan selepas")
     + P(f'On Btrfs, a snapshot is saved before and after every update. If something does not work after an update, go back with {A("snapshots.html", "a snapshot", "snapshot")}.',
         f'Pada Btrfs, snapshot disimpan sebelum dan selepas setiap kemas kini. Jika sesuatu tidak berfungsi selepas kemas kini, kembali dengan {A("snapshots.html", "a snapshot", "snapshot")}.')
     + H2("terminal", "Why pacman -Syu is stopped", "Mengapa pacman -Syu dihentikan")
     + P("Updating the system from a terminal (<code>pacman -Syu</code>, <code>pacman -Syyu</code>, <code>pacman -Sy</code>, <code>paru</code>, <code>yay</code>) is stopped before anything is downloaded, with this message:",
         "Mengemas kini sistem dari terminal (<code>pacman -Syu</code>, <code>pacman -Syyu</code>, <code>pacman -Sy</code>, <code>paru</code>, <code>yay</code>) dihentikan sebelum apa-apa dimuat turun, dengan mesej ini:")
     + CODE("System updates are installed in Software, not with pacman, paru, or yay.")
     + P("Software updates everything together, the tested way, with snapshots, and tells you when a restart is needed. An update of installed packages from anywhere else is also stopped by pacman itself before it changes anything, so Choutes Project cannot end up half updated. Installing and removing applications from a terminal stays possible; see " + A("terminal.html", "Software in the terminal", "Perisian dalam terminal") + ".",
         "Software mengemas kini semuanya bersama, dengan cara yang telah diuji, dengan snapshot, dan memberitahu apabila perlu dimulakan semula. Kemas kini pakej yang dipasang dari tempat lain juga dihentikan oleh pacman sendiri sebelum ia mengubah apa-apa, jadi Choutes Project tidak boleh terkemas kini separuh. Memasang dan membuang aplikasi dari terminal masih boleh; lihat " + A("terminal.html", "Software in the terminal", "Perisian dalam terminal") + ".")
     + H2("repository", "Where the updates come from", "Dari mana kemas kini datang")
     + UL(("<strong>Arch Linux</strong> (core, extra, multilib): the base system, the desktop, drivers, and most programs, from one tested date: first from the Choutes Project mirror " + A("https://repo.choutes.com/", "repo.choutes.com") + ", then from the Arch Linux Archive for any file the mirror does not hold.",
           "<strong>Arch Linux</strong> (core, extra, multilib): sistem asas, desktop, pemacu dan kebanyakan program, daripada satu tarikh yang diuji: dahulu dari cermin Choutes Project " + A("https://repo.choutes.com/", "repo.choutes.com") + ", kemudian dari Arch Linux Archive untuk fail yang tiada dalam cermin."),
          ("<strong>Choutes Project</strong> (choutes): the Choutes Project packages (themes, tools, settings, branding, kernels), signed with the project key, from " + A("https://repo.choutes.com/", "repo.choutes.com") + ", with " + A("https://github.com/Choutes-Project/packages", "GitHub") + " as the fallback.",
           "<strong>Choutes Project</strong> (choutes): pakej Choutes Project (tema, alatan, tetapan, penjenamaan, kernel), ditandatangani dengan kunci projek, dari " + A("https://repo.choutes.com/", "repo.choutes.com") + ", dengan " + A("https://github.com/Choutes-Project/packages", "GitHub") + " sebagai sandaran."),
          ("<strong>Flathub</strong>: the Flatpak applications.", "<strong>Flathub</strong>: aplikasi Flatpak."),
          ("<strong>AUR</strong>: the AUR packages you installed, built on your computer.", "<strong>AUR</strong>: pakej AUR yang anda pasang, dibina pada komputer anda."))
     + P("The Choutes Project repository comes first, so its packages always take the place of Arch Linux packages with the same name. pacman checks the signature of every package before installing it.",
         "Repositori Choutes Project diletakkan di tempat pertama, jadi pakejnya sentiasa menggantikan pakej Arch Linux yang sama nama. pacman menyemak tandatangan setiap pakej sebelum memasangnya.")
     + H2("versions", "New versions of Choutes Project", "Versi baharu Choutes Project")
     + P("Each version is named after its release date, for example 2026.11.28. A new version arrives as a normal update; you do not need to download or install Choutes Project again. About This System shows your version, and Software tells you when a newer one is available.",
         "Setiap versi dinamakan mengikut tarikh keluarannya, contohnya 2026.11.28. Versi baharu tiba sebagai kemas kini biasa; anda tidak perlu memuat turun atau memasang Choutes Project lagi. About This System menunjukkan versi anda, dan Software memberitahu apabila versi baharu tersedia.")
     + NOTE("info", "Computers with 2026.11.14 run this once in a terminal, then update in Software: <code>sudo /usr/lib/choutes/system-update choutes choutes-release</code>. It moves them to the tested date of the packages, so the update can be installed in one piece.",
            "Komputer dengan 2026.11.14 menjalankan ini sekali dalam terminal, kemudian mengemas kini dalam Software: <code>sudo /usr/lib/choutes/system-update choutes choutes-release</code>. Ia memindahkan komputer ke tarikh pakej yang diuji, supaya kemas kini boleh dipasang sekali gus.")
     + H2("history", "What was updated", "Apa yang telah dikemas kini")
     + P("Every installed, updated, and removed package is written to <code>/var/log/pacman.log</code>. To see the last ones:",
         "Setiap pakej yang dipasang, dikemas kini dan dibuang ditulis ke <code>/var/log/pacman.log</code>. Untuk melihat yang terakhir:")
     + CODE("grep -E 'installed|upgraded|removed' /var/log/pacman.log | tail -n 30")
     + H2("failed", "When an update fails", "Apabila kemas kini gagal")
     + P(f'Choose <strong>Copy Log</strong>, then <strong>Discord</strong>, and paste the log in the help channel of the {A(DISCORD, "Choutes Project Discord server", "pelayan Discord Choutes Project")}. An update that fails before it starts changes nothing; for other cases, see {A("troubleshooting.html#update-failed", "Troubleshooting", "Penyelesaian masalah")}.',
         f'Pilih <strong>Copy Log</strong>, kemudian <strong>Discord</strong>, dan tampal log di saluran bantuan {A(DISCORD, "Choutes Project Discord server", "pelayan Discord Choutes Project")}. Kemas kini yang gagal sebelum bermula tidak mengubah apa-apa; untuk kes lain, lihat {A("troubleshooting.html#update-failed", "Troubleshooting", "Penyelesaian masalah")}.'),
     "update upgrade pacman syu syyu sy paru yay restart reboot version stable release partial mirror repo.choutes.com snapshot repository mirror github signature keyring flathub aur log history copy log failed kde plasma tested being tested wait hold priority kernel choutes restart offline start screen shut down power button old kernel")

page("terminal", "use", "Software in the terminal", "Perisian dalam terminal",
     "What you can do with pacman, paru, and flatpak in Konsole, and what is reserved for Software.",
     "Apa yang boleh anda lakukan dengan pacman, paru dan flatpak dalam Konsole, dan apa yang dikhaskan untuk Software.",
     P("Most people never need the terminal: Software does everything. These commands are for those who like it. Open Konsole with " + KBD("Ctrl", "Alt", "T") + ".",
       "Kebanyakan orang tidak pernah memerlukan terminal: Software melakukan segala-galanya. Arahan ini untuk mereka yang menyukainya. Buka Konsole dengan " + KBD("Ctrl", "Alt", "T") + ".")
     + H2("pacman", "pacman: packages of Arch Linux and Choutes Project", "pacman: pakej Arch Linux dan Choutes Project")
     + TABLE([("Command", "Arahan"), ("What it does", "Fungsinya")], [
         [("<code>pacman -Ss word</code>", "<code>pacman -Ss perkataan</code>"), ("Search for a package", "Cari pakej")],
         [("<code>pacman -Si name</code>", "<code>pacman -Si nama</code>"), ("Show a package of the repositories", "Tunjukkan pakej dalam repositori")],
         [("<code>sudo pacman -S name</code>", "<code>sudo pacman -S nama</code>"), ("Install a new package", "Pasang pakej baharu")],
         [("<code>sudo pacman -Rns name</code>", "<code>sudo pacman -Rns nama</code>"), ("Remove a package and what only it needed", "Buang pakej dan apa yang hanya diperlukan olehnya")],
         [("<code>pacman -Q</code>, <code>pacman -Qi name</code>", "<code>pacman -Q</code>, <code>pacman -Qi nama</code>"), ("List installed packages, show one", "Senaraikan pakej yang dipasang, tunjukkan satu")],
         [("<code>pacman -Qdt</code>", "<code>pacman -Qdt</code>"), ("Packages that nothing needs any more", "Pakej yang tidak diperlukan lagi")],
     ])
     + NOTE("info", "Stopped in the terminal: pacman -Syu, -Syyu, -Sy, -Su, and the same through paru or yay. Use Software for updates.",
            "Dihentikan dalam terminal: pacman -Syu, -Syyu, -Sy, -Su, dan yang sama melalui paru atau yay. Gunakan Software untuk kemas kini.")
     + P("Installing with <code>pacman -S</code> uses the package lists of the last update. If a package cannot be downloaded (error 404), install the updates in Software first, then try again.",
         "Memasang dengan <code>pacman -S</code> menggunakan senarai pakej kemas kini terakhir. Jika pakej tidak dapat dimuat turun (ralat 404), pasang kemas kini dalam Software dahulu, kemudian cuba lagi.")
     + H2("paru", "paru: the AUR", "paru: AUR")
     + CODE("paru -Ss word        # search the AUR and the repositories\nparu -S name         # build and install a new AUR package")
     + P("paru shows the recipe (PKGBUILD) before building; read it for packages you do not know. AUR packages are updated in Software.",
         "paru menunjukkan resipi (PKGBUILD) sebelum membina; bacanya untuk pakej yang anda tidak kenali. Pakej AUR dikemas kini dalam Software.")
     + H2("flatpak", "flatpak: Flathub", "flatpak: Flathub")
     + CODE("flatpak search word\nflatpak install flathub org.example.App\nflatpak list --app\nflatpak uninstall org.example.App\nflatpak uninstall --unused     # remove runtimes that nothing needs")
     + H2("lock", "\"unable to lock database\"", "\"unable to lock database\"")
     + P("pacman allows only one task at a time. Wait until Software or Drivers has finished. If no task is running (for example after the computer turned off during an update), remove the lock:",
         "pacman hanya membenarkan satu tugas pada satu masa. Tunggu sehingga Software atau Drivers selesai. Jika tiada tugas berjalan (contohnya selepas komputer mati semasa kemas kini), buang kunci:")
     + CODE("pgrep -x pacman || sudo rm /var/lib/pacman/db.lck"),
     "terminal konsole pacman paru aur flatpak install remove search sudo command line pkgbuild db.lck lock database 404")

page("snapshots", "use", "Snapshots", "Snapshot",
     "Go back to the state of the system before an update or change.",
     "Kembali ke keadaan sistem sebelum kemas kini atau perubahan.",
     P("When Choutes Project is installed on Btrfs (the default), Snapper keeps snapshots of the system: the state of every system file at one moment. A snapshot takes almost no space at first, because Btrfs stores only what changes afterwards.",
       "Apabila Choutes Project dipasang pada Btrfs (lalai), Snapper menyimpan snapshot sistem: keadaan setiap fail sistem pada satu saat. Snapshot hampir tidak mengambil ruang pada mulanya, kerana Btrfs hanya menyimpan apa yang berubah selepas itu.")
     + H2("when", "When snapshots are made", "Bila snapshot dibuat")
     + UL(("Before and after every change of packages (snap-pac): every update, installation, and removal, also in Software and Drivers. The description names the command.", "Sebelum dan selepas setiap perubahan pakej (snap-pac): setiap kemas kini, pemasangan dan pembuangan, termasuk dalam Software dan Drivers. Keterangannya menamakan arahan itu."),
          ("Every hour (timeline). Older ones are thinned out and removed automatically, so they do not fill the disk.", "Setiap jam (garis masa). Yang lama dikurangkan dan dibuang secara automatik, supaya tidak memenuhkan cakera."))
     + NOTE("info", "Snapshots cover the system (/), not your home folder (@home), the package cache, or the logs. Restoring a snapshot never changes your personal files. Snapshots are not a backup: keep copies of important files on another drive.",
            "Snapshot meliputi sistem (/), bukan folder rumah anda (@home), cache pakej atau log. Memulihkan snapshot tidak pernah mengubah fail peribadi anda. Snapshot bukan sandaran: simpan salinan fail penting pada pemacu lain.")
     + H2("restore-points", "Restore Points", "Restore Points")
     + P("<strong>Restore Points</strong> is the easy way: it lists the restore points (the snapshots before an update or an installation), and <strong>Go back</strong> takes the system back to one of them at the next start. Your files in the home folder stay as they are. You can also make a restore point of your own before a change.",
         "<strong>Restore Points</strong> ialah cara mudah: ia menyenaraikan titik pemulihan (snapshot sebelum kemas kini atau pemasangan), dan <strong>Go back</strong> mengembalikan sistem kepada salah satunya pada permulaan seterusnya. Fail anda dalam folder rumah kekal seperti biasa. Anda juga boleh membuat titik pemulihan sendiri sebelum sesuatu perubahan.")
     + SHOT("restore", "Restore Points", "Restore Points")
     + H2("restore", "Restore a snapshot with Btrfs Assistant", "Pulihkan snapshot dengan Btrfs Assistant")
     + STEPS(("Open Btrfs Assistant", "Buka Btrfs Assistant", "Find it in the application menu and give your password.",
              "Cari dalam menu aplikasi dan berikan kata laluan anda."),
             ("Choose the snapshot", "Pilih snapshot", "In the Snapper part, choose Browse/Restore, then the snapshot from just before the update that caused the problem: a pre snapshot whose description names the update, or a timeline snapshot from before it.",
              "Dalam bahagian Snapper, pilih Browse/Restore, kemudian snapshot sejurus sebelum kemas kini yang menyebabkan masalah: snapshot pre yang keterangannya menamakan kemas kini itu, atau snapshot garis masa sebelumnya."),
             ("Restore and restart", "Pulihkan dan mulakan semula", "Choose Restore, confirm, then restart the computer. The system is as it was at that moment.",
              "Pilih Restore, sahkan, kemudian mulakan semula komputer. Sistem kembali seperti pada saat itu."))
     + NOTE("tip", "After restoring, tell us on the Discord server which update caused the problem, so that it can be fixed for everyone. The same update is offered again by Software until a fix arrives.",
            "Selepas memulihkan, beritahu kami di pelayan Discord kemas kini mana yang menyebabkan masalah, supaya ia dapat dibaiki untuk semua orang. Kemas kini yang sama akan ditawarkan semula oleh Software sehingga pembaikan tiba.")
     + H2("terminal", "Snapper in the terminal", "Snapper dalam terminal")
     + CODE("sudo snapper -c root list                      # all snapshots\nsudo snapper -c root create -d \"before my change\"   # a snapshot of your own")
     + H2("space", "Disk space", "Ruang cakera")
     + P("Old snapshots keep the files that were changed since, so they can grow after many updates. Btrfs Assistant shows the space of each, and you can delete snapshots there. Snapper removes old ones by itself.",
         "Snapshot lama menyimpan fail yang telah berubah sejak itu, jadi ia boleh membesar selepas banyak kemas kini. Btrfs Assistant menunjukkan ruang setiap satu, dan anda boleh memadam snapshot di situ. Snapper membuang yang lama dengan sendirinya.")
     + P("Every installation is on Btrfs. Computers installed with an earlier version on ext4 or XFS have no snapshots: there, keep backups of important files.",
         "Setiap pemasangan adalah pada Btrfs. Komputer yang dipasang dengan versi lebih awal pada ext4 atau XFS tiada snapshot: di situ, simpan sandaran fail penting."),
     "restore points go back snapshot btrfs snapper snap-pac restore rollback undo btrfs assistant timeline pre post backup space subvolume")

page("cleaner", "use", "Cleaner", "Cleaner",
     "Free up space, by hand or by itself once a week.",
     "Kosongkan ruang, secara manual atau sendiri seminggu sekali.",
     P("Cleaner removes what the system and your account no longer need, so that the storage stays clean and the computer light. Open it from the application menu. Nothing that you made yourself, such as documents, pictures, or games, is removed.",
       "Cleaner membuang apa yang tidak lagi diperlukan oleh sistem dan akaun anda, supaya storan kekal bersih dan komputer ringan. Bukanya dari menu aplikasi. Tiada apa yang anda buat sendiri, seperti dokumen, gambar atau permainan, yang dibuang.")
     + H2("what", "What it cleans", "Apa yang dibersihkan")
     + TABLE([("Item", "Perkara"), ("What is removed", "Apa yang dibuang"), ("Weekly", "Mingguan")], [
         [("Old versions of packages", "Versi lama pakej"), ("Downloaded packages, except the two newest versions of every installed package (so that an update can be undone)", "Pakej yang dimuat turun, kecuali dua versi terbaharu setiap pakej yang dipasang (supaya kemas kini boleh dibatalkan)"), ("Yes", "Ya")],
         [("Unused Flatpak runtimes", "Runtime Flatpak yang tidak digunakan"), ("Runtimes and extensions that no installed application uses", "Runtime dan sambungan yang tidak digunakan oleh mana-mana aplikasi yang dipasang"), ("Yes", "Ya")],
         [("Old system logs", "Log sistem lama"), ("Logs older than two weeks; at most 500 MB are kept", "Log lebih lama daripada dua minggu; paling banyak 500 MB disimpan"), ("Yes", "Ya")],
         [("Old thumbnails", "Lakaran kecil lama"), ("Picture previews not used for 30 days; they are made again when needed", "Pratonton gambar yang tidak digunakan selama 30 hari; ia dibuat semula apabila perlu"), ("Yes", "Ya")],
         [("Build files of AUR packages", "Fail binaan pakej AUR"), ("What remains after building; the recipes stay", "Apa yang tinggal selepas binaan; resipinya kekal"), ("Yes", "Ya")],
         [("Packages no longer needed", "Pakej yang tidak diperlukan lagi"), ("Packages that were installed for another package that is gone", "Pakej yang dipasang untuk pakej lain yang sudah tiada"), ("No, only when you choose it", "Tidak, hanya apabila anda memilihnya")],
         [("Trash", "Tong sampah"), ("Everything in the Trash", "Semua yang ada dalam Tong sampah"), ("No, only when you choose it", "Tidak, hanya apabila anda memilihnya")],
     ])
     + H2("weekly", "Once a week by itself", "Sendiri seminggu sekali")
     + P("Once a week, the items marked as weekly are cleaned in the background, and a notification tells how much space was freed; click it to open Cleaner. Nothing happens on the other days. Turn it off in Cleaner with <strong>Clean by itself once a week</strong>.",
         "Seminggu sekali, perkara yang ditanda mingguan dibersihkan di latar belakang, dan pemberitahuan memaklumkan berapa banyak ruang yang dikosongkan; klik pemberitahuan itu untuk membuka Cleaner. Tiada apa yang berlaku pada hari lain. Matikannya dalam Cleaner dengan <strong>Clean by itself once a week</strong>.")
     + H2("now", "Clean now", "Bersihkan sekarang")
     + STEPS(("Open", "Buka", "Open Cleaner. It shows how much space each item takes.", "Buka Cleaner. Ia menunjukkan berapa banyak ruang yang diambil oleh setiap perkara."),
             ("Choose", "Pilih", "Tick what to clean. Packages no longer needed and the Trash are not ticked at first.", "Tandakan apa yang hendak dibersihkan. Pakej yang tidak diperlukan lagi dan Tong sampah tidak ditanda pada mulanya."),
             ("Clean", "Bersihkan", "Choose Clean Now and enter your password for the parts of the system. The result shows how much space was freed.", "Pilih Clean Now dan masukkan kata laluan anda untuk bahagian sistem. Hasilnya menunjukkan berapa banyak ruang yang dikosongkan."))
     + NOTE("info", "Snapshots are not removed by Cleaner; old snapshots are removed by themselves (see " + A("snapshots.html", "Snapshots", "Snapshot") + ").",
            "Snapshot tidak dibuang oleh Cleaner; snapshot lama dibuang sendiri (lihat " + A("snapshots.html", "Snapshots", "Snapshot") + ")."),
     "cleaner clean cleaning storage disk space free full cache paccache orphans unused flatpak runtimes logs journal thumbnails trash weekly")

page("gaming", "use", "Gaming", "Permainan",
     "Play Steam, Windows, Minecraft, and Roblox games, and get the most out of your computer.",
     "Main permainan Steam, Windows, Minecraft dan Roblox, dan dapatkan prestasi terbaik daripada komputer anda.",
     SHOT("game-1", "Zenless Zone Zero running on Choutes Project", "Zenless Zone Zero berjalan pada Choutes Project",
          ("Zenless Zone Zero &copy; COGNOSPHERE (HoYoverse). Choutes Project is not affiliated with, endorsed by, or sponsored by the owners of these games.",
           "Zenless Zone Zero &copy; COGNOSPHERE (HoYoverse). Choutes Project tidak bergabung dengan, disokong oleh atau ditaja oleh pemilik permainan ini."))
     + H2("included", "Included", "Disertakan")
     + TABLE([("Program", "Program"), ("What it is for", "Kegunaannya")], [
         [("Steam", "Steam"), ("Steam games; Windows games run through Proton", "Permainan Steam; permainan Windows berjalan melalui Proton")],
         [("Faugus Launcher", "Faugus Launcher"), ("Windows games outside Steam (Epic, GOG, Battle.net, any .exe) with Proton through umu-launcher", "Permainan Windows di luar Steam (Epic, GOG, Battle.net, sebarang .exe) dengan Proton melalui umu-launcher")],
         [("ProtonPlus", "ProtonPlus"), ("Add other Proton and Wine versions (for example GE-Proton) to Steam and the launchers", "Tambah versi Proton dan Wine lain (contohnya GE-Proton) ke Steam dan pelancar")],
         [("Prism Launcher", "Prism Launcher"), ("Minecraft: Java Edition, with mods and several instances", "Minecraft: Java Edition, dengan mod dan beberapa instans")],
         [("Sober", "Sober"), ("Roblox", "Roblox")],
         [("GameMode, MangoHud, Gamescope", "GameMode, MangoHud, Gamescope"), ("More speed, a performance overlay, and a game compositor", "Lebih laju, paparan prestasi, dan pengkomposit permainan")],
         [("Wine, Winetricks", "Wine, Winetricks"), ("Windows programs, and the parts some of them need", "Program Windows, dan komponen yang diperlukan oleh sesetengahnya")],
     ])
     + P("More games and launchers are in the " + A("software.html", "Software", "Software") + ", for example <strong>PineconeMC</strong>, a Minecraft launcher with Ely.by accounts, under Games.",
         "Lebih banyak permainan dan pelancar ada dalam " + A("software.html", "Software", "Software") + ", contohnya <strong>PineconeMC</strong>, pelancar Minecraft dengan akaun Ely.by, di bawah Games.")
     + H2("roblox", "Roblox", "Roblox")
     + P("Sober runs Roblox on Choutes Project. Open it from the application menu or from Game Center, and sign in with your Roblox account.",
         "Sober menjalankan Roblox pada Choutes Project. Bukanya dari menu aplikasi atau dari Game Center, dan log masuk dengan akaun Roblox anda.")
     + SHOT("game-roblox", "Roblox in Sober on Choutes Project", "Roblox dalam Sober pada Choutes Project",
            ("Roblox &copy; Roblox Corporation. Choutes Project is not affiliated with, endorsed by, or sponsored by Roblox Corporation.",
             "Roblox &copy; Roblox Corporation. Choutes Project tidak bergabung dengan, disokong oleh atau ditaja oleh Roblox Corporation."))
     + H2("steam", "Steam", "Steam")
     + STEPS(("Sign in", "Log masuk", "Open Steam from the panel and sign in. The first start downloads the Steam runtime.",
              "Buka Steam dari panel dan log masuk. Permulaan pertama memuat turun runtime Steam."),
             ("Turn on Proton for all games", "Hidupkan Proton untuk semua permainan", "Steam &gt; Settings &gt; Compatibility: turn on Enable Steam Play for all other titles. Windows games then install and run like Linux games.",
              "Steam &gt; Settings &gt; Compatibility: hidupkan Enable Steam Play for all other titles. Permainan Windows kemudian dipasang dan berjalan seperti permainan Linux."),
             ("Choose a Proton version for one game", "Pilih versi Proton untuk satu permainan", "If a game does not start, right-click it &gt; Properties &gt; Compatibility, tick Force the use of a specific Steam Play compatibility tool, and try another version (for example Proton Experimental or GE-Proton from ProtonPlus).",
              "Jika permainan tidak bermula, klik kanan &gt; Properties &gt; Compatibility, tandakan Force the use of a specific Steam Play compatibility tool, dan cuba versi lain (contohnya Proton Experimental atau GE-Proton daripada ProtonPlus)."))
     + P("ProtonDB (protondb.com) lists how well each game runs and which settings other players use.",
         "ProtonDB (protondb.com) menyenaraikan sejauh mana setiap permainan berjalan dan tetapan yang digunakan pemain lain.")
     + H2("options", "Launch options", "Pilihan pelancaran")
     + P("In Steam: right-click a game &gt; Properties &gt; General &gt; Launch Options. In Faugus Launcher, GameMode and MangoHud are switches of each game.",
         "Dalam Steam: klik kanan permainan &gt; Properties &gt; General &gt; Launch Options. Dalam Faugus Launcher, GameMode dan MangoHud ialah suis bagi setiap permainan.")
     + TABLE([("Launch option", "Pilihan pelancaran"), ("What it does", "Fungsinya")], [
         [("<code>gamemoderun %command%</code>", "<code>gamemoderun %command%</code>"), ("GameMode: the processor runs at full speed while you play", "GameMode: pemproses berjalan pada kelajuan penuh semasa anda bermain")],
         [("<code>mangohud %command%</code>", "<code>mangohud %command%</code>"), ("MangoHud: frames per second, frame time, temperatures, and load on screen; " + KBD("Shift") + " (right) + " + KBD("F12") + " shows or hides it", "MangoHud: bingkai sesaat, masa bingkai, suhu dan beban pada skrin; " + KBD("Shift") + " (kanan) + " + KBD("F12") + " menunjukkan atau menyembunyikannya")],
         [("<code>gamemoderun mangohud %command%</code>", "<code>gamemoderun mangohud %command%</code>"), ("Both together", "Kedua-duanya sekali")],
         [("<code>gamescope -W 1920 -H 1080 -f -- %command%</code>", "<code>gamescope -W 1920 -H 1080 -f -- %command%</code>"), ("The game in its own compositor that fills the screen at 1920×1080; helps games with a wrong resolution or display mode", "Permainan dalam pengkompositnya sendiri yang memenuhi skrin pada 1920×1080; membantu permainan dengan resolusi atau mod paparan yang salah")],
     ])
     + H2("tuned", "Tuned for games", "Ditala untuk permainan")
     + UL(("<strong>Choutes Project kernel</strong> built for x86-64-v3, tuned for a responsive desktop and games; the Choutes Project LTS kernel on older processors.", "<strong>Kernel Choutes Project</strong> yang dibina untuk x86-64-v3, ditala untuk desktop yang responsif dan permainan; kernel Choutes Project LTS pada pemproses yang lebih lama."),
          ("<strong>ntsync</strong>: Windows synchronisation in the kernel, which Wine and Proton use to make many Windows games run faster and smoother.", "<strong>ntsync</strong>: penyegerakan Windows dalam kernel, yang digunakan oleh Wine dan Proton untuk menjadikan banyak permainan Windows berjalan lebih laju dan lancar."),
          ("<strong>vm.max_map_count</strong> raised, so games that need many memory areas (for example many Proton games) do not crash.", "<strong>vm.max_map_count</strong> dinaikkan, supaya permainan yang memerlukan banyak kawasan memori (contohnya banyak permainan Proton) tidak ranap."),
          ("<strong>Split lock mitigation off</strong>: some Windows games are no longer slowed down on processors that detect split locks.", "<strong>Mitigasi split lock dimatikan</strong>: sesetengah permainan Windows tidak lagi diperlahankan pada pemproses yang mengesan split lock."),
          ("<strong>Your account</strong> is in the gamemode group, and MangoHud works in Flatpak games too.", "<strong>Akaun anda</strong> berada dalam kumpulan gamemode, dan MangoHud juga berfungsi dalam permainan Flatpak."))
     + H2("tips", "Tips", "Petua")
     + UL(("Keep the graphics driver up to date: open " + A("drivers.html", "Drivers") + " before playing.", "Pastikan pemacu grafik terkini: buka " + A("drivers.html", "Drivers") + " sebelum bermain."),
          ("On laptops, choose the power profile Performance in the battery icon of the panel, and keep the charger connected.", "Pada komputer riba, pilih profil kuasa Performance dalam ikon bateri di panel, dan kekalkan pengecas disambungkan."),
          ("On laptops with two graphics processors, Steam uses the dedicated one by itself; for other programs, right-click them in the application menu &gt; Run using dedicated graphics card... when the option is shown.", "Pada komputer riba dengan dua pemproses grafik, Steam menggunakan pemproses grafik khusus dengan sendirinya; untuk program lain, klik kanan dalam menu aplikasi &gt; Run using dedicated graphics card... jika pilihan itu ditunjukkan."),
          ("Controllers (Xbox, PlayStation, Switch) work in Steam through Steam Input.", "Pengawal (Xbox, PlayStation, Switch) berfungsi dalam Steam melalui Steam Input."))
     + NOTE("warn", "Some online games with kernel anti-cheat (for example Valorant, Fortnite, and several Call of Duty games) do not run on Linux at all, because their makers do not allow it. Check a game on areweanticheatyet.com before buying it.",
            "Sesetengah permainan dalam talian dengan anti-tipu kernel (contohnya Valorant, Fortnite dan beberapa permainan Call of Duty) langsung tidak berjalan di Linux, kerana pembuatnya tidak membenarkannya. Semak permainan di areweanticheatyet.com sebelum membelinya."),
     "gaming games steam proton protondb wine winetricks faugus umu protonplus ge-proton prism minecraft sober roblox gamemode mangohud gamescope launch options fps ntsync kernel anti-cheat controller nvidia laptop performance")

page("appearance", "use", "Appearance", "Rupa",
     "Choutes Dark and Light, your accent colour, and how the login, lock, and boot screens follow them.",
     "Choutes Dark dan Light, warna aksen anda, dan bagaimana skrin log masuk, skrin kunci dan skrin but mengikutinya.",
     H2("theme", "Dark or light", "Gelap atau terang")
     + P("Open System Settings &gt; Colours &amp; Themes &gt; Global Theme and choose Choutes Dark or Choutes Light, then Apply. Colours, icons (WhiteSur with purple folders), cursor (Choutes or Choutes Light), wallpaper (Choutes Project, contour lines that follow light and dark), the login splash, and the included applications change with it.",
         "Buka System Settings &gt; Colours &amp; Themes &gt; Global Theme dan pilih Choutes Dark atau Choutes Light, kemudian Apply. Warna, ikon (WhiteSur dengan folder ungu), kursor (Choutes atau Choutes Light), kertas dinding (Choutes Project, garisan hitam atau putih), skrin splash log masuk dan aplikasi yang disertakan berubah bersamanya.")
     + H2("accent", "Accent colour", "Warna aksen")
     + P("System Settings &gt; Colours &amp; Themes &gt; Colours: choose an accent colour, or let it follow the wallpaper. The Choutes Project applications and the login and lock screens use it too.",
         "System Settings &gt; Colours &amp; Themes &gt; Colours: pilih warna aksen, atau biarkan ia mengikut kertas dinding. Aplikasi Choutes Project serta skrin log masuk dan skrin kunci juga menggunakannya.")
     + H2("wallpaper", "Wallpaper", "Kertas dinding")
     + P("Right-click the desktop &gt; Desktop and Wallpaper. The Choutes Project wallpapers are listed first; Add Image adds your own.",
         "Klik kanan desktop &gt; Desktop and Wallpaper. Kertas dinding Choutes Project disenaraikan dahulu; Add Image menambah gambar anda sendiri.")
     + H2("login", "Login and lock screen", "Skrin log masuk dan skrin kunci")
     + P("The login screen and the lock screen look the same: the Choutes Project contour lines, the clock, and a card with your picture and password field. They follow your settings right after you log in or change them:",
         "Skrin log masuk dan skrin kunci kelihatan sama: garisan kontur Choutes Project, jam, dan kad dengan gambar dan ruang kata laluan anda. Ia mengikut tetapan anda sejurus selepas anda log masuk atau mengubahnya:")
     + UL(("Light or dark, and the accent colour.", "Terang atau gelap, dan warna aksen."),
          ("The clock: 12 or 24 hours as set on the Digital Clock of the panel (right-click the clock &gt; Configure Digital Clock), otherwise the format of System Settings &gt; Region &amp; Language, with AM and PM in your language (for example PG and PTG in Bahasa Melayu) and the date in your language.", "Jam: 12 atau 24 jam seperti yang ditetapkan pada Digital Clock di panel (klik kanan jam &gt; Configure Digital Clock), jika tidak format System Settings &gt; Region &amp; Language, dengan AM dan PM dalam bahasa anda (contohnya PG dan PTG dalam Bahasa Melayu) dan tarikh dalam bahasa anda."),
          ("Your picture, when you chose one in System Settings &gt; Users; otherwise the first letter of your name.", "Gambar anda, jika anda memilihnya dalam System Settings &gt; Users; jika tidak, huruf pertama nama anda."))
     + P("The login screen also lists the accounts of the computer (bottom left), the session and keyboard layout, Larger text, Sleep, Restart, and Shut Down (bottom right).",
         "Skrin log masuk juga menyenaraikan akaun komputer (kiri bawah), sesi dan susun atur papan kekunci, Larger text, Sleep, Restart dan Shut Down (kanan bawah).")
     + H2("boot", "Boot splash", "Skrin but")
     + P("The boot splash shows the Choutes Project logo with a progress bar, in light or dark like the first account of the computer. When that account changes between the Light and Dark themes, the boot images are made again in the background for about a minute; turning the computer off waits until that is done.",
         "Skrin but menunjukkan logo Choutes Project dengan bar kemajuan, terang atau gelap seperti akaun pertama komputer. Apabila akaun itu bertukar antara tema Light dan Dark, imej but dibuat semula di latar belakang selama kira-kira seminit; mematikan komputer akan menunggu sehingga ia selesai.")
     + NOTE("info", "Other desktop environments and window managers cannot be installed: Choutes Project is made for KDE Plasma and its settings, and they would break it.",
            "Persekitaran desktop dan pengurus tetingkap lain tidak boleh dipasang: Choutes Project dibina untuk KDE Plasma dan tetapannya, dan ia akan merosakkannya."),
     "theme dark light global theme accent colour color wallpaper icons whitesur cursor choutes login screen lock screen sddm clock 12 24 hour region language picture avatar plymouth boot splash")

page("applications", "use", "Included applications", "Aplikasi yang disertakan",
     "What is ready to use after the installation.",
     "Apa yang sedia digunakan selepas pemasangan.",
     TABLE([("Use", "Kegunaan"), ("Applications", "Aplikasi")], [
         [("Internet", "Internet"), ("Helium browser (the default browser), Discord, ZapZap (WhatsApp)", "Pelayar Helium (pelayar lalai), Discord, ZapZap (WhatsApp)")],
         [("Games", "Permainan"), ("Steam, Faugus Launcher, ProtonPlus, Prism Launcher, Sober", "Steam, Faugus Launcher, ProtonPlus, Prism Launcher, Sober")],
         [("Media", "Media"), ("Spotify, Gwenview (pictures), Okular (PDF and documents), Spectacle (screenshots and screen recording)", "Spotify, Gwenview (gambar), Okular (PDF dan dokumen), Spectacle (tangkapan skrin dan rakaman skrin)")],
         [("Everyday", "Harian"), ("Dolphin (files), Kate (text), Konsole (terminal), Ark (archives), KCalc (calculator)", "Dolphin (fail), Kate (teks), Konsole (terminal), Ark (arkib), KCalc (kalkulator)")],
         [("Choutes Project", "Choutes Project"), ("Software, Drivers, Game Center, Kernel Manager, Restore Points, System Health, Windows App Support, Cleaner, Welcome to Choutes Project, About This System", "Software, Drivers, Game Center, Kernel Manager, Restore Points, System Health, Windows App Support, Cleaner, Welcome to Choutes Project, About This System")],
         [("System", "Sistem"), ("System Settings, Task Manager (Mission Center), GNOME Disks, Btrfs Assistant, Flatseal", "System Settings, Task Manager (Mission Center), GNOME Disks, Btrfs Assistant, Flatseal")],
         [("Virtual machines", "Mesin maya"), ("GNOME Boxes", "GNOME Boxes")],
     ])
     + H2("helium", "Helium browser", "Pelayar Helium")
     + P("Helium is a fast, private browser based on Chromium. It opens choutes.com the first time you start it. Import bookmarks and passwords from another browser in its settings.",
         "Helium ialah pelayar pantas dan peribadi berasaskan Chromium. Ia membuka choutes.com kali pertama anda memulakannya. Import penanda halaman dan kata laluan dari pelayar lain dalam tetapannya.")
     + H2("boxes", "Virtual machines with GNOME Boxes", "Mesin maya dengan GNOME Boxes")
     + STEPS(("Create", "Cipta", "Open GNOME Boxes and choose + &gt; Create a Virtual Machine.", "Buka GNOME Boxes dan pilih + &gt; Create a Virtual Machine."),
             ("Choose a system", "Pilih sistem", "Choose an installation image (.iso file) on your computer, or a system from the list to download.", "Pilih imej pemasangan (fail .iso) pada komputer anda, atau sistem daripada senarai untuk dimuat turun."),
             ("Size", "Saiz", "Boxes suggests memory and disk size; give a Windows guest at least 4 GB of memory and 64 GB of disk.", "Boxes mencadangkan saiz memori dan cakera; berikan tetamu Windows sekurang-kurangnya 4 GB memori dan cakera 64 GB."))
     + P("Boxes uses the virtualization of the processor (Intel VT-x or AMD-V); if it says that it is not available, turn it on in the firmware settings (often called SVM or Virtualization Technology).",
         "Boxes menggunakan virtualisasi pemproses (Intel VT-x atau AMD-V); jika ia mengatakan tidak tersedia, hidupkan dalam tetapan perisian tegar (selalunya dipanggil SVM atau Virtualization Technology).")
     + H2("more", "More applications", "Lebih banyak aplikasi")
     + P(f'Thousands more are in the {A("software.html", "Software")}. Applications you do not need can be removed there.',
         f'Ribuan lagi ada dalam {A("software.html", "Software")}. Aplikasi yang anda tidak perlukan boleh dibuang di situ.'),
     "applications apps helium browser chromium discord zapzap whatsapp spotify gwenview okular spectacle dolphin kate konsole ark kcalc gnome boxes virtual machine vt-x amd-v svm disks btrfs assistant flatseal")
