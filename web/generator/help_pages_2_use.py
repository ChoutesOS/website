# ChoutesOS wiki, part 2: Using ChoutesOS. Executed by wiki.py.

page("desktop", "use", "The desktop", "Desktop",
     "The taskbar, the application menu, search, files, settings, and the most useful shortcuts.",
     "Bar tugas, menu aplikasi, carian, fail, tetapan dan pintasan yang paling berguna.",
     SHOT("desktop-light", "The ChoutesOS desktop with the application menu open", "Desktop ChoutesOS dengan menu aplikasi dibuka")
     + H2("panel", "The taskbar", "Bar tugas")
     + P("The taskbar is three round glass bars at the bottom of the screen:",
         "Bar tugas ialah tiga bar kaca bulat di bahagian bawah skrin:")
     + UL(("<strong>Left</strong>: the application menu (the ChoutesOS logo) with favourites, all applications, and search, and the search bar next to it. Type in the search bar to find applications, files, and settings.", "<strong>Kiri</strong>: menu aplikasi (logo ChoutesOS) dengan kegemaran, semua aplikasi dan carian, serta bar carian di sebelahnya. Taip dalam bar carian untuk mencari aplikasi, fail dan tetapan."),
          ("<strong>Middle</strong>: your pinned and open applications. Right-click an open application, then Pin to Task Manager, to keep it there.", "<strong>Tengah</strong>: aplikasi yang anda sematkan dan yang sedang dibuka. Klik kanan aplikasi yang dibuka, kemudian Pin to Task Manager, untuk mengekalkannya di situ."),
          ("<strong>Right</strong>: the system tray (network, sound, Bluetooth, battery and power profile, clipboard, notifications) and the clock. Click the arrow for the hidden ones.", "<strong>Kanan</strong>: dulang sistem (rangkaian, bunyi, Bluetooth, bateri dan profil kuasa, papan keratan, pemberitahuan) dan jam. Klik anak panah untuk yang tersembunyi."))
     + P("The desktop also has a clock and weather widget. Its settings button lets you search for your city, or let the weather follow your time zone. Menus, pop-ups, and notifications are glass too, and every window has the same ChoutesOS title bar.",
         "Desktop juga mempunyai widget jam dan cuaca. Butang tetapannya membolehkan anda mencari bandar anda, atau membiarkan cuaca mengikut zon waktu anda. Menu, pop-up dan pemberitahuan juga berkaca, dan setiap tetingkap mempunyai bar tajuk ChoutesOS yang sama.")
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
         [(KBD("Ctrl", "Shift", "Esc"), KBD("Ctrl", "Shift", "Esc")), ("Task Manager: see and end programs, performance, startup apps, and services", "Task Manager: lihat dan tamatkan program, prestasi, aplikasi permulaan dan perkhidmatan")],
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
     + NOTE("warn", "AUR packages are not checked by ChoutesOS or Arch Linux. Install them only when you trust them: prefer applications with many votes and a recent update.",
            "Pakej AUR tidak disemak oleh ChoutesOS atau Arch Linux. Pasang hanya jika anda mempercayainya: utamakan aplikasi dengan banyak undian dan kemas kini terkini.")
     + H2("find", "Find an application", "Cari aplikasi")
     + P("The side bar of Software has <strong>Home</strong> (chosen and popular applications), <strong>Apps</strong> and <strong>Games</strong> (by category), <strong>Library</strong> (Installed, Updates, and AppImages), and <strong>Settings</strong>. Search at the top looks through Flathub and the AUR together. An application page shows its developer, screenshots, size, and source.",
         "Bar sisi Software mempunyai <strong>Home</strong> (aplikasi pilihan dan popular), <strong>Apps</strong> dan <strong>Games</strong> (mengikut kategori), <strong>Library</strong> (Installed, Updates dan AppImages), dan <strong>Settings</strong>. Carian di bahagian atas mencari dalam Flathub dan AUR sekali gus. Halaman aplikasi menunjukkan pembangun, tangkapan skrin, saiz dan sumbernya.")
     + H2("install", "Install, open, and remove", "Pasang, buka dan buang")
     + STEPS(("Install", "Install", "Choose Install. An administrator of the computer needs no password for this; another account is asked for the password of an administrator.", "Pilih Install. Pentadbir komputer tidak memerlukan kata laluan untuk ini; akaun lain diminta kata laluan pentadbir."),
             ("Open", "Open", "Open starts the application; it is also in the application menu.", "Open memulakan aplikasi; ia juga ada dalam menu aplikasi."),
             ("Remove", "Remove", "Library &gt; Installed lists the applications you installed; choose Remove. The parts of ChoutesOS itself are not offered for removal.",
              "Library &gt; Installed menyenaraikan aplikasi yang anda pasang; pilih Remove. Bahagian ChoutesOS sendiri tidak ditawarkan untuk dibuang."))
     + H2("appimages", "AppImages", "AppImage")
     + P("Open an AppImage file with Software, or add it in Library &gt; AppImages. Software copies it to your Applications folder and puts it in your menu. ChoutesOS does not check AppImages, and their developers update them, not Software: add only the ones you trust.",
         "Buka fail AppImage dengan Software, atau tambahkannya dalam Library &gt; AppImages. Software menyalinnya ke folder Applications anda dan meletakkannya dalam menu. ChoutesOS tidak menyemak AppImage, dan pembangunnya yang mengemas kininya, bukan Software: tambah hanya yang anda percayai.")
     + H2("password", "When the password is asked", "Bila kata laluan diminta")
     + TABLE([("Task", "Tugas"), ("Administrator of the computer", "Pentadbir komputer")], [
         [("Installing and removing applications", "Memasang dan membuang aplikasi"), ("No password", "Tiada kata laluan")],
         [("Drivers, and Cleaner", "Drivers, dan Cleaner"), ("No password", "Tiada kata laluan")],
         [("A system update, and AUR packages", "Kemas kini sistem, dan pakej AUR"), ("The password once; then no password again for 20 minutes, in Software and in Drivers together, also after you close and open them", "Kata laluan sekali; kemudian tiada kata laluan lagi selama 20 minit, dalam Software dan Drivers sekali gus, walaupun selepas anda menutup dan membukanya")],
       ])
     + P("This is for the administrators of the computer who sit at it (the account made at the first start is one). Other accounts, and connections from another computer, are always asked for the password of an administrator.",
         "Ini untuk pentadbir komputer yang duduk di hadapannya (akaun yang dibuat pada permulaan pertama ialah pentadbir). Akaun lain, dan sambungan dari komputer lain, sentiasa diminta kata laluan pentadbir.")
     + H2("background", "In the background", "Di latar belakang")
     + P("Software starts in the background at every login (System Settings &gt; Autostart). It checks the ChoutesOS packages and the Flatpak applications at every start and every 6 hours, and the system packages and the AUR once a week. A notification tells you about new updates and new versions of ChoutesOS; turn it off in Software &gt; Settings.",
         "Software dimulakan di latar belakang pada setiap log masuk (System Settings &gt; Autostart). Ia menyemak pakej ChoutesOS dan aplikasi Flatpak pada setiap permulaan dan setiap 6 jam, dan pakej sistem serta AUR seminggu sekali. Pemberitahuan memaklumkan anda tentang kemas kini baharu dan versi baharu ChoutesOS; matikannya dalam Software &gt; Settings.")
     + H2("permissions", "Permissions of Flatpak applications", "Kebenaran aplikasi Flatpak")
     + P("Flatpak applications see only what they are allowed to: for example your Downloads folder, the network, or the camera. Flatseal (installed) shows and changes these permissions, for example to let an application read another folder.",
         "Aplikasi Flatpak hanya melihat apa yang dibenarkan: contohnya folder Downloads, rangkaian atau kamera. Flatseal (dipasang) menunjukkan dan mengubah kebenaran ini, contohnya untuk membenarkan aplikasi membaca folder lain."),
     "store app store flathub aur flatpak paru install remove application games password categories home library appimage autostart notification permissions flatseal")

page("updates", "use", "Updates", "Kemas kini",
     "How the system stays up to date, safely, and why updates come only from Software.",
     "Bagaimana sistem sentiasa dikemas kini dengan selamat, dan mengapa kemas kini hanya datang dari Software.",
     NOTE("warn", "Known issues in the 2026.12.23 update: Dolphin cannot open, and some computers can be very slow. A further update will fix them. <a href=\"https://blog.choutes.com/p/2026-12-23-known-issues\">Read the known issues</a>.", "Masalah yang diketahui dalam kemas kini 2026.12.23: Dolphin tidak dapat dibuka, dan sesetengah komputer boleh menjadi sangat perlahan. Kemas kini seterusnya akan membaikinya. <a href=\"https://blog.choutes.com/p/2026-12-23-known-issues\">Baca masalah yang diketahui</a>.")
     + SHOT("software-updates", "Updates in Software", "Kemas kini dalam Software")
     + H2("store", "Install updates", "Pasang kemas kini")
     + STEPS(("Open Updates", "Buka Updates", "Open Software and choose Library, then Updates. Check Now looks for updates at once.",
              "Buka Software dan pilih Library, kemudian Updates. Check Now mencari kemas kini serta-merta."),
             ("See what changes", "Lihat apa yang berubah", "Every update shows what it is (kernel, graphics driver, desktop, gaming, sound, network, system), its size, the old and new version, and a short note of its changes when one is available.",
              "Setiap kemas kini menunjukkan apa ia (kernel, pemacu grafik, desktop, permainan, bunyi, rangkaian, sistem), saiznya, versi lama dan baharu, serta nota ringkas tentang perubahannya jika ada."),
             ("Update All", "Update All", "Choose Update All and give your password once. Flatpak applications are updated at once. The ChoutesOS system update is downloaded first, and the AUR packages are built on this computer, while you keep working.",
              "Pilih Update All dan berikan kata laluan anda sekali. Aplikasi Flatpak dikemas kini serta-merta. Kemas kini sistem ChoutesOS dimuat turun dahulu, dan pakej AUR dibina pada komputer ini, sementara anda terus bekerja."),
             ("Restart when it suits you", "Mulakan semula bila sesuai", "A notification and Software say <strong>An update is ready</strong>. Restart the computer whenever it suits you: nothing restarts by itself. If you shut it down instead, the update is installed the next time it starts. <strong>Cancel the Update</strong> in Software takes it back until then.",
              "Pemberitahuan dan Software memaklumkan <strong>An update is ready</strong>. Mulakan semula komputer bila-bila masa yang sesuai: tiada apa yang dimulakan semula dengan sendiri. Jika anda mematikannya, kemas kini dipasang pada permulaan seterusnya. <strong>Cancel the Update</strong> dalam Software membatalkannya sebelum itu."))
     + H2("kernel", "The system update at the restart", "Kemas kini sistem semasa dimulakan semula")
     + P("The system update is installed while the computer starts, before anyone logs in, so that nothing is in use while the system changes. The internet is needed only for the download.",
         "Kemas kini sistem dipasang semasa komputer dimulakan, sebelum sesiapa log masuk, supaya tiada apa yang sedang digunakan semasa sistem berubah. Internet hanya diperlukan untuk muat turun.")
     + STEPS(
             ("Install", "Pasang", "The start screen shows <strong>Updating ChoutesOS</strong>, the progress, and the last lines of the update. Do not turn the computer off. If a file is still missing, it connects to the internet with a network cable or a Wi-Fi network that is saved for all users.",
              "Skrin permulaan menunjukkan <strong>Updating ChoutesOS</strong>, kemajuan, dan baris terakhir kemas kini. Jangan matikan komputer. Jika masih ada fail yang tiada, ia menyambung ke internet dengan kabel rangkaian atau rangkaian Wi-Fi yang disimpan untuk semua pengguna."),
             ("Done", "Selesai", "The computer starts again with the updated system. After you log in, What's New shows what was updated. If the update could not be installed, the computer starts as it was before, and a notification tells the reason.",
              "Komputer bermula semula dengan sistem yang dikemas kini. Selepas anda log masuk, What's New menunjukkan apa yang telah dikemas kini. Jika kemas kini tidak dapat dipasang, komputer bermula seperti sebelumnya, dan pemberitahuan memaklumkan sebabnya."))
     + UL(("While an update is installed, Restart, Shut Down, and Sleep wait until it is done, also in the menu and with the power button.",
           "Semasa kemas kini dipasang, Restart, Shut Down dan Sleep menunggu sehingga ia selesai, termasuk dalam menu dan dengan butang kuasa."),
          ("After a start with a new kernel, the files that were left of the old one are removed by themselves. Nothing is removed while the computer still runs the old kernel.",
           "Selepas bermula dengan kernel baharu, fail yang tertinggal daripada kernel lama dibuang dengan sendirinya. Tiada apa yang dibuang semasa komputer masih menjalankan kernel lama."),
          ("Software can pause updates for up to one month, for example during a trip: no checks, no notifications, and no updates until then.",
           "Software boleh menjeda kemas kini sehingga sebulan, contohnya semasa dalam perjalanan: tiada semakan, tiada pemberitahuan dan tiada kemas kini sehingga itu."))
     + H2("whole", "One system update", "Satu kemas kini sistem")
     + P("ChoutesOS is based on Arch Linux and uses a stable model: every Arch Linux package comes from one tested date, and a new version of ChoutesOS moves that date for all packages together. Arch Linux supports only a complete update of all packages at once (partial updates can break programs), so Software always installs the ChoutesOS and Arch Linux packages together, as one system update.",
         "ChoutesOS berasaskan Arch Linux dan menggunakan model stabil: setiap pakej Arch Linux datang daripada satu tarikh yang diuji, dan versi baharu ChoutesOS mengalihkan tarikh itu untuk semua pakej sekali gus. Arch Linux hanya menyokong kemas kini lengkap semua pakej sekali gus (kemas kini separa boleh merosakkan program), jadi Software sentiasa memasang pakej ChoutesOS dan Arch Linux bersama, sebagai satu kemas kini sistem.")
     + H2("plasma", "KDE Plasma stays on 6.8.2", "KDE Plasma kekal pada 6.8.2")
     + P("The desktop of ChoutesOS is built on KDE Plasma 6.8.2, with its own themes, lock screen, login screen, and tools that are made and tested for exactly this version. It stays on 6.8.2: new KDE Plasma versions are not installed, so an update never changes or breaks the desktop you know.",
         "Desktop ChoutesOS dibina di atas KDE Plasma 6.8.2, dengan tema, skrin kunci, skrin log masuk dan alat tersendiri yang dibuat dan diuji untuk versi ini. Ia kekal pada 6.8.2: versi KDE Plasma baharu tidak dipasang, jadi kemas kini tidak pernah mengubah atau merosakkan desktop yang anda kenali.")
     + UL(("The rest of the system keeps updating with every version of ChoutesOS: the kernel, the graphics drivers, the ChoutesOS tools, and the system packages of the tested date.",
           "Bahagian lain sistem terus dikemas kini dengan setiap versi ChoutesOS: kernel, pemacu grafik, alat ChoutesOS dan pakej sistem bagi tarikh yang diuji."),
          ("Flatpak applications and AUR packages keep updating as usual.", "Aplikasi Flatpak dan pakej AUR terus dikemas kini seperti biasa."))
     + H2("safe", "Snapshots before and after", "Snapshot sebelum dan selepas")
     + P(f'On Btrfs, a snapshot is saved before and after every update. If something does not work after an update, go back with {A("snapshots.html", "a snapshot", "snapshot")}.',
         f'Pada Btrfs, snapshot disimpan sebelum dan selepas setiap kemas kini. Jika sesuatu tidak berfungsi selepas kemas kini, kembali dengan {A("snapshots.html", "a snapshot", "snapshot")}.')
     + H2("terminal", "Why pacman -Syu is stopped", "Mengapa pacman -Syu dihentikan")
     + P("Updating the system from a terminal (<code>pacman -Syu</code>, <code>pacman -Syyu</code>, <code>pacman -Sy</code>, <code>paru</code>, <code>yay</code>) is stopped before anything is downloaded, with this message:",
         "Mengemas kini sistem dari terminal (<code>pacman -Syu</code>, <code>pacman -Syyu</code>, <code>pacman -Sy</code>, <code>paru</code>, <code>yay</code>) dihentikan sebelum apa-apa dimuat turun, dengan mesej ini:")
     + CODE("System updates are installed in Software, not with pacman, paru, or yay.")
     + P("In a terminal, use <code>choutes update</code> instead: it installs the same system update as Software. See " + A("choutes-command.html", "The choutes command", "Arahan choutes") + ".",
         "Dalam terminal, gunakan <code>choutes update</code>: ia memasang kemas kini sistem yang sama seperti Software. Lihat " + A("choutes-command.html", "The choutes command", "Arahan choutes") + ".")
     + P("Software updates everything together, the tested way, with snapshots, and tells you when a restart is needed. An update of installed packages from anywhere else is also stopped by pacman itself before it changes anything, so ChoutesOS cannot end up half updated. Installing and removing applications from a terminal stays possible; see " + A("terminal.html", "Software in the terminal", "Perisian dalam terminal") + ".",
         "Software mengemas kini semuanya bersama, dengan cara yang telah diuji, dengan snapshot, dan memberitahu apabila perlu dimulakan semula. Kemas kini pakej yang dipasang dari tempat lain juga dihentikan oleh pacman sendiri sebelum ia mengubah apa-apa, jadi ChoutesOS tidak boleh terkemas kini separuh. Memasang dan membuang aplikasi dari terminal masih boleh; lihat " + A("terminal.html", "Software in the terminal", "Perisian dalam terminal") + ".")
     + H2("repository", "Where the updates come from", "Dari mana kemas kini datang")
     + UL(("<strong>Arch Linux</strong> (core, extra, multilib): the base system, the desktop, drivers, and most programs, from one tested date: first from the ChoutesOS mirror " + A("https://packages.choutes.com/", "packages.choutes.com") + ", then from the Arch Linux Archive for any file the mirror does not hold.",
           "<strong>Arch Linux</strong> (core, extra, multilib): sistem asas, desktop, pemacu dan kebanyakan program, daripada satu tarikh yang diuji: dahulu dari cermin ChoutesOS " + A("https://packages.choutes.com/", "packages.choutes.com") + ", kemudian dari Arch Linux Archive untuk fail yang tiada dalam cermin."),
          ("<strong>ChoutesOS</strong> (choutes): the ChoutesOS packages (themes, tools, settings, branding, kernels), signed with the project key, from " + A("https://packages.choutes.com/", "packages.choutes.com") + ", with " + A("https://github.com/ChoutesOS/packages", "GitHub") + " as the fallback.",
           "<strong>ChoutesOS</strong> (choutes): pakej ChoutesOS (tema, alatan, tetapan, penjenamaan, kernel), ditandatangani dengan kunci projek, dari " + A("https://packages.choutes.com/", "packages.choutes.com") + ", dengan " + A("https://github.com/ChoutesOS/packages", "GitHub") + " sebagai sandaran."),
          ("<strong>Flathub</strong>: the Flatpak applications.", "<strong>Flathub</strong>: aplikasi Flatpak."),
          ("<strong>AUR</strong>: the AUR packages you installed, built on your computer.", "<strong>AUR</strong>: pakej AUR yang anda pasang, dibina pada komputer anda."))
     + P("The ChoutesOS repository comes first, so its packages always take the place of Arch Linux packages with the same name. pacman checks the signature of every package before installing it.",
         "Repositori ChoutesOS diletakkan di tempat pertama, jadi pakejnya sentiasa menggantikan pakej Arch Linux yang sama nama. pacman menyemak tandatangan setiap pakej sebelum memasangnya.")
     + H2("versions", "New versions of ChoutesOS", "Versi baharu ChoutesOS")
     + P("Each version is named after its release date, for example " + LATEST + ", the newest one. A new version arrives as a normal update; you do not need to download or install ChoutesOS again. About This System shows your version, and Software tells you when a newer one is available. Computers with an older version: see " + A("older-versions.html", "Older versions", "Versi lama") + ".",
         "Setiap versi dinamakan mengikut tarikh keluarannya, contohnya " + LATEST + ", versi terbaharu. Versi baharu tiba sebagai kemas kini biasa; anda tidak perlu memuat turun atau memasang ChoutesOS lagi. About This System menunjukkan versi anda, dan Software memberitahu apabila versi baharu tersedia. Komputer dengan versi lama: lihat " + A("older-versions.html", "Older versions", "Versi lama") + ".")
     + H2("history", "What was updated", "Apa yang telah dikemas kini")
     + P("Library &gt; Updates in Software shows the update history: what was installed, updated, and removed on this computer, newest first. Every change is also written to <code>/var/log/pacman.log</code>. To see the last ones in a terminal:",
         "Library &gt; Updates dalam Software menunjukkan sejarah kemas kini: apa yang dipasang, dikemas kini dan dibuang pada komputer ini, yang terbaharu dahulu. Setiap perubahan juga ditulis ke <code>/var/log/pacman.log</code>. Untuk melihat yang terakhir dalam terminal:")
     + CODE("grep -E 'installed|upgraded|removed' /var/log/pacman.log | tail -n 30")
     + H2("failed", "When an update fails", "Apabila kemas kini gagal")
     + P(f'Choose <strong>Copy Log</strong>, then <strong>Discord</strong>, and paste the log in the help channel of the {A(DISCORD, "ChoutesOS Discord server", "pelayan Discord ChoutesOS")}. An update that fails before it starts changes nothing; for other cases, see {A("troubleshooting.html#update-failed", "Troubleshooting", "Penyelesaian masalah")}.',
         f'Pilih <strong>Copy Log</strong>, kemudian <strong>Discord</strong>, dan tampal log di saluran bantuan {A(DISCORD, "ChoutesOS Discord server", "pelayan Discord ChoutesOS")}. Kemas kini yang gagal sebelum bermula tidak mengubah apa-apa; untuk kes lain, lihat {A("troubleshooting.html#update-failed", "Troubleshooting", "Penyelesaian masalah")}.'),
     "update upgrade pacman syu syyu sy paru yay restart reboot version stable release partial mirror packages.choutes.com snapshot repository mirror github signature keyring flathub aur log history copy log failed kde plasma tested being tested wait hold priority kernel choutes restart offline start screen shut down power button old kernel")

page("terminal", "use", "Software in the terminal", "Perisian dalam terminal",
     "What you can do with choutes, pacman, and flatpak in Konsole, and what is reserved for Software.",
     "Apa yang boleh anda lakukan dengan choutes, pacman dan flatpak dalam Konsole, dan apa yang dikhaskan untuk Software.",
     P("Most people never need the terminal: Software does everything. These commands are for those who like it. Open Konsole with " + KBD("Ctrl", "Alt", "T") + ".",
       "Kebanyakan orang tidak pernah memerlukan terminal: Software melakukan segala-galanya. Arahan ini untuk mereka yang menyukainya. Buka Konsole dengan " + KBD("Ctrl", "Alt", "T") + ".")
     + H2("choutes", "choutes: the ChoutesOS command", "choutes: arahan ChoutesOS")
     + P("The quickest way: <code>choutes install</code>, <code>choutes remove</code>, <code>choutes search</code>, and <code>choutes update</code> do the everyday tasks, safely. See " + A("choutes-command.html", "The choutes command", "Arahan choutes") + ".",
         "Cara paling pantas: <code>choutes install</code>, <code>choutes remove</code>, <code>choutes search</code> dan <code>choutes update</code> melakukan tugas harian dengan selamat. Lihat " + A("choutes-command.html", "The choutes command", "Arahan choutes") + ".")
     + H2("pacman", "pacman: packages of Arch Linux and ChoutesOS", "pacman: pakej Arch Linux dan ChoutesOS")
     + TABLE([("Command", "Arahan"), ("What it does", "Fungsinya")], [
         [("<code>pacman -Ss word</code>", "<code>pacman -Ss perkataan</code>"), ("Search for a package", "Cari pakej")],
         [("<code>pacman -Si name</code>", "<code>pacman -Si nama</code>"), ("Show a package of the repositories", "Tunjukkan pakej dalam repositori")],
         [("<code>sudo pacman -S name</code>", "<code>sudo pacman -S nama</code>"), ("Install a new package", "Pasang pakej baharu")],
         [("<code>sudo pacman -Rns name</code>", "<code>sudo pacman -Rns nama</code>"), ("Remove a package and what only it needed", "Buang pakej dan apa yang hanya diperlukan olehnya")],
         [("<code>pacman -Q</code>, <code>pacman -Qi name</code>", "<code>pacman -Q</code>, <code>pacman -Qi nama</code>"), ("List installed packages, show one", "Senaraikan pakej yang dipasang, tunjukkan satu")],
         [("<code>pacman -Qdt</code>", "<code>pacman -Qdt</code>"), ("Packages that nothing needs any more", "Pakej yang tidak diperlukan lagi")],
     ])
     + NOTE("info", "System updates from pacman, paru, or yay are stopped in the terminal. Use Software or <code>choutes update</code> for updates.",
            "Kemas kini sistem daripada pacman, paru atau yay dihentikan dalam terminal. Gunakan Software atau <code>choutes update</code> untuk kemas kini.")
     + P("Installing with <code>pacman -S</code> uses the package lists of the last update. If a package cannot be downloaded (error 404), install the updates in Software or with <code>choutes update</code> first, then try again.",
         "Memasang dengan <code>pacman -S</code> menggunakan senarai pakej kemas kini terakhir. Jika pakej tidak dapat dimuat turun (ralat 404), pasang kemas kini dalam Software atau dengan <code>choutes update</code> dahulu, kemudian cuba lagi.")
     + H2("paru", "The AUR", "AUR")
     + P("Install AUR packages in Software: it builds them on your computer and keeps them updated with the other updates.",
         "Pasang pakej AUR dalam Software: ia membinanya pada komputer anda dan mengemas kininya bersama kemas kini lain.")
     + H2("flatpak", "flatpak: Flathub", "flatpak: Flathub")
     + CODE("flatpak search word\nflatpak install flathub org.example.App\nflatpak list --app\nflatpak uninstall org.example.App\nflatpak uninstall --unused     # remove runtimes that nothing needs")
     + H2("lock", "\"unable to lock database\"", "\"unable to lock database\"")
     + P("pacman allows only one task at a time. Wait until Software or Drivers has finished. If no task is running (for example after the computer turned off during an update), remove the lock:",
         "pacman hanya membenarkan satu tugas pada satu masa. Tunggu sehingga Software atau Drivers selesai. Jika tiada tugas berjalan (contohnya selepas komputer mati semasa kemas kini), buang kunci:")
     + CODE("pgrep -x pacman || sudo rm /var/lib/pacman/db.lck"),
     "terminal konsole choutes pacman aur flatpak install remove search sudo command line pkgbuild db.lck lock database 404")

page("snapshots", "use", "Snapshots", "Snapshot",
     "Go back to the state of the system before an update or change.",
     "Kembali ke keadaan sistem sebelum kemas kini atau perubahan.",
     P("When ChoutesOS is installed on Btrfs (the default), Snapper keeps snapshots of the system: the state of every system file at one moment. A snapshot takes almost no space at first, because Btrfs stores only what changes afterwards.",
       "Apabila ChoutesOS dipasang pada Btrfs (lalai), Snapper menyimpan snapshot sistem: keadaan setiap fail sistem pada satu saat. Snapshot hampir tidak mengambil ruang pada mulanya, kerana Btrfs hanya menyimpan apa yang berubah selepas itu.")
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
     + NOTE("tip", "After restoring, tell me on the Discord server which update caused the problem, so that it can be fixed for everyone. The same update is offered again by Software until a fix arrives.",
            "Selepas memulihkan, beritahu saya di pelayan Discord kemas kini mana yang menyebabkan masalah, supaya ia dapat dibaiki untuk semua orang. Kemas kini yang sama akan ditawarkan semula oleh Software sehingga pembaikan tiba.")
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
             ("Clean", "Bersihkan", "Choose Clean Now; an administrator of the computer needs no password for it. The result shows how much space was freed.", "Pilih Clean Now; pentadbir komputer tidak memerlukan kata laluan untuknya. Hasilnya menunjukkan berapa banyak ruang yang dikosongkan."))
     + NOTE("info", "Snapshots are not removed by Cleaner; old snapshots are removed by themselves (see " + A("snapshots.html", "Snapshots", "Snapshot") + ").",
            "Snapshot tidak dibuang oleh Cleaner; snapshot lama dibuang sendiri (lihat " + A("snapshots.html", "Snapshots", "Snapshot") + ")."),
     "cleaner clean cleaning storage disk space free full cache paccache orphans unused flatpak runtimes logs journal thumbnails trash weekly")

page("gaming", "use", "Gaming", "Permainan",
     "Play Steam, Windows, Minecraft, and Roblox games, and get the most out of your computer.",
     "Main permainan Steam, Windows, Minecraft dan Roblox, dan dapatkan prestasi terbaik daripada komputer anda.",
     SHOT("game-1", "Zenless Zone Zero running on ChoutesOS", "Zenless Zone Zero berjalan pada ChoutesOS",
          ("Zenless Zone Zero &copy; COGNOSPHERE (HoYoverse). ChoutesOS is not affiliated with, endorsed by, or sponsored by the owners of these games.",
           "Zenless Zone Zero &copy; COGNOSPHERE (HoYoverse). ChoutesOS tidak bergabung dengan, disokong oleh atau ditaja oleh pemilik permainan ini."))
     + H2("included", "Included", "Disertakan")
     + TABLE([("Program", "Program"), ("What it is for", "Kegunaannya")], [
         [("Steam", "Steam"), ("Steam games; Windows games run through Proton", "Permainan Steam; permainan Windows berjalan melalui Proton")],
         [("Choutes Play", "Choutes Play"), ("The ChoutesOS game launcher: Windows games outside Steam (Epic Games, Battle.net, EA App, Ubisoft Connect, any .exe) with Choutes Proton, and Linux games", "Pelancar permainan ChoutesOS: permainan Windows di luar Steam (Epic Games, Battle.net, EA App, Ubisoft Connect, sebarang .exe) dengan Choutes Proton, dan permainan Linux")],
         [("Choutes Proton", "Choutes Proton"), ("The default Proton of ChoutesOS (11.19), in Choutes Play and in Steam", "Proton lalai ChoutesOS (11.19), dalam Choutes Play dan dalam Steam")],
         [("ProtonPlus", "ProtonPlus"), ("Add other Proton and Wine versions (for example GE-Proton) to Steam and the launchers", "Tambah versi Proton dan Wine lain (contohnya GE-Proton) ke Steam dan pelancar")],
         [("Prism Launcher", "Prism Launcher"), ("Minecraft: Java Edition, with mods and several instances", "Minecraft: Java Edition, dengan mod dan beberapa instans")],
         [("Sober", "Sober"), ("Roblox", "Roblox")],
         [("GameMode, MangoHud, Gamescope", "GameMode, MangoHud, Gamescope"), ("More speed, a performance overlay, and a game compositor", "Lebih laju, paparan prestasi, dan pengkomposit permainan")],
         [("Wine, Winetricks", "Wine, Winetricks"), ("Windows programs, and the parts some of them need", "Program Windows, dan komponen yang diperlukan oleh sesetengahnya")],
     ])
     + P("More games and launchers are in the " + A("software.html", "Software", "Software") + ", for example <strong>PineconeMC</strong>, a Minecraft launcher with Ely.by accounts, under Games.",
         "Lebih banyak permainan dan pelancar ada dalam " + A("software.html", "Software", "Software") + ", contohnya <strong>PineconeMC</strong>, pelancar Minecraft dengan akaun Ely.by, di bawah Games.")
     + H2("choutes-play", "Choutes Play", "Choutes Play")
     + P("Choutes Play is the game launcher of ChoutesOS. Windows games run with Choutes Proton, and Linux games sit in the same library. Open it from the Games folder of the application menu.",
         "Choutes Play ialah pelancar permainan ChoutesOS. Permainan Windows berjalan dengan Choutes Proton, dan permainan Linux berada dalam koleksi yang sama. Bukanya dari folder Games dalam menu aplikasi.")
     + UL(("<strong>Add a game:</strong> press +, choose the game's .exe, and Choutes Play gives it its own Windows prefix in ~/ChoutesPlay.", "<strong>Tambah permainan:</strong> tekan +, pilih fail .exe permainan, dan Choutes Play memberinya prefix Windows sendiri dalam ~/ChoutesPlay."),
          ("<strong>Install a store:</strong> Battle.net, Epic Games, EA App, Ubisoft Connect, and Rockstar Launcher install from Choutes Play itself.", "<strong>Pasang kedai:</strong> Battle.net, Epic Games, EA App, Ubisoft Connect dan Rockstar Launcher dipasang dari Choutes Play sendiri."),
          ("<strong>Per game:</strong> switches for GameMode and MangoHud, and shortcuts on the desktop, in the application menu, or in Steam.", "<strong>Bagi setiap permainan:</strong> suis untuk GameMode dan MangoHud, dan pintasan di desktop, dalam menu aplikasi atau dalam Steam."))
     + NOTE("info", "Choutes Play replaces Faugus Launcher, and installed systems get it with system updates. At its first start it moves the games, prefixes, covers, and settings of Faugus Launcher, and ~/Faugus becomes ~/ChoutesPlay. Games in folders you chose yourself stay where they are.",
            "Choutes Play menggantikan Faugus Launcher, dan sistem yang sudah dipasang mendapatnya melalui kemas kini sistem. Pada permulaan pertama ia memindahkan permainan, prefix, kulit muka dan tetapan Faugus Launcher, dan ~/Faugus menjadi ~/ChoutesPlay. Permainan dalam folder yang anda pilih sendiri kekal di tempatnya.")
     + H2("roblox", "Roblox", "Roblox")
     + P("Sober runs Roblox on ChoutesOS. Open it from the Games folder of the application menu, and sign in with your Roblox account.",
         "Sober menjalankan Roblox pada ChoutesOS. Bukanya dari folder Games dalam menu aplikasi, dan log masuk dengan akaun Roblox anda.")
     + SHOT("game-roblox", "Roblox in Sober on ChoutesOS", "Roblox dalam Sober pada ChoutesOS",
            ("Roblox &copy; Roblox Corporation. ChoutesOS is not affiliated with, endorsed by, or sponsored by Roblox Corporation.",
             "Roblox &copy; Roblox Corporation. ChoutesOS tidak bergabung dengan, disokong oleh atau ditaja oleh Roblox Corporation."))
     + H2("steam", "Steam", "Steam")
     + STEPS(("Sign in", "Log masuk", "Open Steam from the application menu and sign in. The first start downloads the Steam runtime.",
              "Buka Steam dari menu aplikasi dan log masuk. Permulaan pertama memuat turun runtime Steam."),
             ("Turn on Proton for all games", "Hidupkan Proton untuk semua permainan", "Steam &gt; Settings &gt; Compatibility: turn on Enable Steam Play for all other titles. Windows games then install and run like Linux games.",
              "Steam &gt; Settings &gt; Compatibility: hidupkan Enable Steam Play for all other titles. Permainan Windows kemudian dipasang dan berjalan seperti permainan Linux."),
             ("Choose a Proton version for one game", "Pilih versi Proton untuk satu permainan", "If a game does not start, right-click it &gt; Properties &gt; Compatibility, tick Force the use of a specific Steam Play compatibility tool, and try another version (for example Proton Experimental or GE-Proton from ProtonPlus).",
              "Jika permainan tidak bermula, klik kanan &gt; Properties &gt; Compatibility, tandakan Force the use of a specific Steam Play compatibility tool, dan cuba versi lain (contohnya Proton Experimental atau GE-Proton daripada ProtonPlus)."))
     + P("ProtonDB (protondb.com) lists how well each game runs and which settings other players use.",
         "ProtonDB (protondb.com) menyenaraikan sejauh mana setiap permainan berjalan dan tetapan yang digunakan pemain lain.")
     + H2("options", "Launch options", "Pilihan pelancaran")
     + P("In Steam: right-click a game &gt; Properties &gt; General &gt; Launch Options. In Choutes Play, GameMode and MangoHud are switches of each game.",
         "Dalam Steam: klik kanan permainan &gt; Properties &gt; General &gt; Launch Options. Dalam Choutes Play, GameMode dan MangoHud ialah suis bagi setiap permainan.")
     + TABLE([("Launch option", "Pilihan pelancaran"), ("What it does", "Fungsinya")], [
         [("<code>gamemoderun %command%</code>", "<code>gamemoderun %command%</code>"), ("GameMode: the processor runs at full speed while you play", "GameMode: pemproses berjalan pada kelajuan penuh semasa anda bermain")],
         [("<code>mangohud %command%</code>", "<code>mangohud %command%</code>"), ("MangoHud: frames per second, frame time, temperatures, and load on screen; " + KBD("Shift") + " (right) + " + KBD("F12") + " shows or hides it", "MangoHud: bingkai sesaat, masa bingkai, suhu dan beban pada skrin; " + KBD("Shift") + " (kanan) + " + KBD("F12") + " menunjukkan atau menyembunyikannya")],
         [("<code>gamemoderun mangohud %command%</code>", "<code>gamemoderun mangohud %command%</code>"), ("Both together", "Kedua-duanya sekali")],
         [("<code>gamescope -W 1920 -H 1080 -f -- %command%</code>", "<code>gamescope -W 1920 -H 1080 -f -- %command%</code>"), ("The game in its own compositor that fills the screen at 1920×1080; helps games with a wrong resolution or display mode", "Permainan dalam pengkompositnya sendiri yang memenuhi skrin pada 1920×1080; membantu permainan dengan resolusi atau mod paparan yang salah")],
     ])
     + H2("tuned", "Tuned for games", "Ditala untuk permainan")
     + UL(("<strong>The Choutes Kernel</strong>, one kernel for every 64-bit processor, tuned for a responsive desktop and games, with NVIDIA drivers built for it.", "<strong>Choutes Kernel</strong>, satu kernel untuk setiap pemproses 64-bit, ditala untuk desktop yang responsif dan permainan, dengan pemacu NVIDIA yang dibina untuknya."),
          ("<strong>ntsync</strong>: Windows synchronisation in the kernel, which Wine and Proton use to make many Windows games run faster and smoother.", "<strong>ntsync</strong>: penyegerakan Windows dalam kernel, yang digunakan oleh Wine dan Proton untuk menjadikan banyak permainan Windows berjalan lebih laju dan lancar."),
          ("<strong>vm.max_map_count</strong> raised, so games that need many memory areas (for example many Proton games) do not crash.", "<strong>vm.max_map_count</strong> dinaikkan, supaya permainan yang memerlukan banyak kawasan memori (contohnya banyak permainan Proton) tidak ranap."),
          ("<strong>Split lock mitigation off</strong>: some Windows games are no longer slowed down on processors that detect split locks.", "<strong>Mitigasi split lock dimatikan</strong>: sesetengah permainan Windows tidak lagi diperlahankan pada pemproses yang mengesan split lock."),
          ("<strong>Your account</strong> is in the gamemode group, and MangoHud works in Flatpak games too.", "<strong>Akaun anda</strong> berada dalam kumpulan gamemode, dan MangoHud juga berfungsi dalam permainan Flatpak."))
     + H2("tips", "Tips", "Petua")
     + UL(("Keep the graphics driver up to date: open " + A("drivers.html", "Drivers") + " before playing.", "Pastikan pemacu grafik terkini: buka " + A("drivers.html", "Drivers") + " sebelum bermain."),
          ("On laptops, choose the power profile Performance in the battery icon of the taskbar, and keep the charger connected.", "Pada komputer riba, pilih profil kuasa Performance dalam ikon bateri di bar tugas, dan kekalkan pengecas disambungkan."),
          ("On laptops with two graphics processors, Steam uses the dedicated one by itself; for other programs, right-click them in the application menu &gt; Run using dedicated graphics card... when the option is shown.", "Pada komputer riba dengan dua pemproses grafik, Steam menggunakan pemproses grafik khusus dengan sendirinya; untuk program lain, klik kanan dalam menu aplikasi &gt; Run using dedicated graphics card... jika pilihan itu ditunjukkan."),
          ("Controllers (Xbox, PlayStation, Switch) work in Steam through Steam Input.", "Pengawal (Xbox, PlayStation, Switch) berfungsi dalam Steam melalui Steam Input."))
     + NOTE("warn", "Some online games with kernel anti-cheat (for example Valorant, Fortnite, and several Call of Duty games) do not run on Linux at all, because their makers do not allow it. Check a game on areweanticheatyet.com before buying it.",
            "Sesetengah permainan dalam talian dengan anti-tipu kernel (contohnya Valorant, Fortnite dan beberapa permainan Call of Duty) langsung tidak berjalan di Linux, kerana pembuatnya tidak membenarkannya. Semak permainan di areweanticheatyet.com sebelum membelinya."),
     "gaming games steam proton protondb wine winetricks choutes play choutes proton faugus umu protonplus ge-proton prism minecraft sober roblox gamemode mangohud gamescope launch options fps ntsync kernel anti-cheat controller nvidia laptop performance")

page("appearance", "use", "Appearance", "Rupa",
     "Choutes Dark and Light, your accent colour, and how the login, lock, and boot screens follow them.",
     "Choutes Dark dan Light, warna aksen anda, dan bagaimana skrin log masuk, skrin kunci dan skrin but mengikutinya.",
     H2("theme", "Dark or light", "Gelap atau terang")
     + P("Open System Settings &gt; Colours &amp; Themes &gt; Global Theme and choose Choutes Dark or Choutes Light, then Apply. Colours, icons (WhiteSur with purple folders), cursor (Choutes or Choutes Light), the glass taskbar, menus, and pop-ups, the login splash, and the included applications change with it.",
         "Buka System Settings &gt; Colours &amp; Themes &gt; Global Theme dan pilih Choutes Dark atau Choutes Light, kemudian Apply. Warna, ikon (WhiteSur dengan folder ungu), kursor (Choutes atau Choutes Light), bar tugas, menu dan pop-up berkaca, skrin splash log masuk dan aplikasi yang disertakan berubah bersamanya.")
     + H2("accent", "Accent colour", "Warna aksen")
     + P("System Settings &gt; Colours &amp; Themes &gt; Colours: choose an accent colour, or let it follow the wallpaper. The ChoutesOS applications and the login and lock screens use it too.",
         "System Settings &gt; Colours &amp; Themes &gt; Colours: pilih warna aksen, atau biarkan ia mengikut kertas dinding. Aplikasi ChoutesOS serta skrin log masuk dan skrin kunci juga menggunakannya.")
     + H2("wallpaper", "Wallpaper", "Kertas dinding")
     + P("The default wallpaper is Choutes Night. Right-click the desktop &gt; Desktop and Wallpaper to choose another: the ChoutesOS wallpapers are listed first, and Add Image adds your own.",
         "Kertas dinding lalai ialah Choutes Night. Klik kanan desktop &gt; Desktop and Wallpaper untuk memilih yang lain: kertas dinding ChoutesOS disenaraikan dahulu, dan Add Image menambah gambar anda sendiri.")
     + H2("login", "Login and lock screen", "Skrin log masuk dan skrin kunci")
     + P("The login screen and the lock screen look the same: a large clock and the date in the middle, today's weather for your city under it, and your picture with a round glass password field below. The lock screen also shows the music that is playing (play, pause, next, previous) and your latest notifications. They follow your settings right after you log in or change them:",
         "Skrin log masuk dan skrin kunci kelihatan sama: jam besar dan tarikh di tengah, cuaca hari ini untuk bandar anda di bawahnya, dan gambar anda dengan ruang kata laluan kaca bulat di bawah. Skrin kunci juga menunjukkan muzik yang sedang dimainkan (main, jeda, seterusnya, sebelumnya) dan pemberitahuan terkini anda. Ia mengikut tetapan anda sejurus selepas anda log masuk atau mengubahnya:")
     + UL(("Light or dark, and the accent colour.", "Terang atau gelap, dan warna aksen."),
          ("The clock: 12 or 24 hours as set on the Digital Clock of the taskbar (right-click the clock &gt; Configure Digital Clock), otherwise the format of System Settings &gt; Region &amp; Language, with AM and PM in your language (for example PG and PTG in Bahasa Melayu) and the date in your language.", "Jam: 12 atau 24 jam seperti yang ditetapkan pada Digital Clock di bar tugas (klik kanan jam &gt; Configure Digital Clock), jika tidak format System Settings &gt; Region &amp; Language, dengan AM dan PM dalam bahasa anda (contohnya PG dan PTG dalam Bahasa Melayu) dan tarikh dalam bahasa anda."),
          ("Your picture, when you chose one in System Settings &gt; Users; otherwise the first letter of your name.", "Gambar anda, jika anda memilihnya dalam System Settings &gt; Users; jika tidak, huruf pertama nama anda."))
     + P("The login screen also lists the accounts of the computer (bottom left), the session and keyboard layout, Larger text, Sleep, Restart, and Shut Down (bottom right).",
         "Skrin log masuk juga menyenaraikan akaun komputer (kiri bawah), sesi dan susun atur papan kekunci, Larger text, Sleep, Restart dan Shut Down (kanan bawah).")
     + H2("boot", "Boot splash", "Skrin but")
     + P("The boot splash shows the ChoutesOS logo with a progress bar, in light or dark like the first account of the computer. When that account changes between the Light and Dark themes, the boot images are made again in the background for about a minute; turning the computer off waits until that is done.",
         "Skrin but menunjukkan logo ChoutesOS dengan bar kemajuan, terang atau gelap seperti akaun pertama komputer. Apabila akaun itu bertukar antara tema Light dan Dark, imej but dibuat semula di latar belakang selama kira-kira seminit; mematikan komputer akan menunggu sehingga ia selesai.")
     + NOTE("info", "Other desktop environments and window managers cannot be installed: ChoutesOS is made for KDE Plasma and its settings, and they would break it.",
            "Persekitaran desktop dan pengurus tetingkap lain tidak boleh dipasang: ChoutesOS dibina untuk KDE Plasma dan tetapannya, dan ia akan merosakkannya."),
     "theme dark light global theme accent colour color wallpaper icons whitesur cursor choutes login screen lock screen sddm clock 12 24 hour region language picture avatar plymouth boot splash")

page("applications", "use", "Included applications", "Aplikasi yang disertakan",
     "What is ready to use after the installation.",
     "Apa yang sedia digunakan selepas pemasangan.",
     TABLE([("Use", "Kegunaan"), ("Applications", "Aplikasi")], [
         [("Internet", "Internet"), ("Helium browser (the default browser), Discord, ZapZap (WhatsApp)", "Pelayar Helium (pelayar lalai), Discord, ZapZap (WhatsApp)")],
         [("Games", "Permainan"), ("Steam, Choutes Play, ProtonPlus, Prism Launcher, Sober", "Steam, Choutes Play, ProtonPlus, Prism Launcher, Sober")],
         [("Media", "Media"), ("Spotify, Gwenview (pictures), Okular (PDF and documents), Spectacle (screenshots and screen recording)", "Spotify, Gwenview (gambar), Okular (PDF dan dokumen), Spectacle (tangkapan skrin dan rakaman skrin)")],
         [("Everyday", "Harian"), ("Dolphin (files), Kate (text), Konsole (terminal), Ark (archives), KCalc (calculator)", "Dolphin (fail), Kate (teks), Konsole (terminal), Ark (arkib), KCalc (kalkulator)")],
         [("ChoutesOS", "ChoutesOS"), ("Software, Drivers, Restore Points, Reset System, Windows App Support, Cleaner, Task Manager, Welcome, About This System", "Software, Drivers, Restore Points, Reset System, Windows App Support, Cleaner, Task Manager, Welcome, About This System")],
         [("System", "Sistem"), ("System Settings, GNOME Disks, Btrfs Assistant, Flatseal", "System Settings, GNOME Disks, Btrfs Assistant, Flatseal")],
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
