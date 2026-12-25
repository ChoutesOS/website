# ChoutesOS Help Center, part 5: the ChoutesOS tools. Executed by help6.py.

page("welcome", "tools", "Welcome to ChoutesOS", "Welcome to ChoutesOS",
     "The home of your computer: its state at a glance, every ChoutesOS tool, and the settings people look for first.",
     "Laman utama komputer anda: keadaannya sekilas pandang, setiap alat ChoutesOS dan tetapan yang paling kerap dicari.",
     SHOT("welcome", "Welcome to ChoutesOS", "Welcome to ChoutesOS")
     + P("Welcome opens after you log in until you clear <strong>Show Welcome when I log in</strong>. Open it again any time from the application menu.",
         "Welcome dibuka selepas anda log masuk sehingga anda mengosongkan <strong>Show Welcome when I log in</strong>. Buka semula bila-bila masa dari menu aplikasi.")
     + H2("glance", "At a glance", "Sekilas pandang")
     + P("The top of Welcome shows your processor, graphics, and memory, whether updates are waiting (with <strong>Install update(s)</strong> or <strong>Check for updates</strong>), and the performance mode that is in use.",
         "Bahagian atas Welcome menunjukkan pemproses, grafik dan memori anda, sama ada kemas kini sedang menunggu (dengan <strong>Install update(s)</strong> atau <strong>Check for updates</strong>), dan mod prestasi yang sedang digunakan.")
     + H2("tools", "The ChoutesOS tools", "Alat ChoutesOS")
     + TABLE([("Tool", "Alat"), ("What it does", "Apa yang dilakukannya")], [
         [("Software", "Software"), ("Applications and games from Flathub and the AUR, and every update. See " + A("software.html", "Software") + ".", "Aplikasi dan permainan dari Flathub dan AUR, serta setiap kemas kini. Lihat " + A("software.html", "Software") + ".")],
         [("Drivers", "Drivers"), ("Graphics, Wi-Fi, printers, and controllers. See " + A("drivers.html", "Drivers") + ".", "Grafik, Wi-Fi, pencetak dan alat kawalan. Lihat " + A("drivers.html", "Drivers") + ".")],
         [("Cleaner", "Cleaner"), ("Free up space from caches and old packages. See " + A("cleaner.html", "Cleaner") + ".", "Kosongkan ruang daripada cache dan pakej lama. Lihat " + A("cleaner.html", "Cleaner") + ".")],
         [("System Settings", "System Settings"), ("Display, sound, network, printers, and more. See " + A("appearance.html", "Appearance", "Rupa") + ".", "Paparan, bunyi, rangkaian, pencetak dan banyak lagi. Lihat " + A("appearance.html", "Appearance", "Rupa") + ".")],
         [("Windows App Support", "Windows App Support"), ("Open a .exe file with a double click; Wine is ready. See " + A("windows-apps.html", "Windows programs", "Program Windows") + ".", "Buka fail .exe dengan dwiklik; Wine sudah sedia. Lihat " + A("windows-apps.html", "Windows programs", "Program Windows") + ".")],
         [("Task Manager", "Task Manager"), ("What runs now, and how busy the processor, memory, and graphics are. See " + A("task-manager.html", "Task Manager") + ".", "Apa yang sedang berjalan, dan sesibuk mana pemproses, memori dan grafik. Lihat " + A("task-manager.html", "Task Manager") + ".")],
         [("Restore Points", "Restore Points"), ("Go back to how the system was before a change. See " + A("restore-points.html", "Restore Points") + ".", "Kembali kepada keadaan sistem sebelum sesuatu perubahan. Lihat " + A("restore-points.html", "Restore Points") + ".")],
     ])
     + H2("performance", "Performance mode", "Mod prestasi")
     + P("Welcome has three performance modes. Your choice applies to your account at once.",
         "Welcome ada tiga mod prestasi. Pilihan anda berkuat kuasa untuk akaun anda serta-merta.")
     + TABLE([("Mode", "Mod"), ("What it does", "Apa yang dilakukannya")], [
         [("<strong>Automatic</strong> (default)", "<strong>Automatic</strong> (lalai)"), ("Balanced power. While a game runs, gaming mode switches on by itself (GameMode: priority for the game, full power), and off again when the game ends.", "Kuasa seimbang. Semasa permainan berjalan, mod permainan dihidupkan sendiri (GameMode: keutamaan untuk permainan, kuasa penuh), dan dimatikan semula apabila permainan tamat.")],
         [("<strong>Everyday</strong>", "<strong>Everyday</strong>"), ("Balanced power, and nothing else changes.", "Kuasa seimbang, dan tiada perkara lain yang berubah.")],
         [("<strong>Gaming</strong>", "<strong>Gaming</strong>"), ("The computer always runs at full power, and games get GameMode.", "Komputer sentiasa berjalan dengan kuasa penuh, dan permainan mendapat GameMode.")],
     ])
     + P("Games are found without any setting in the game: Steam games (also with Proton), Windows games and programs (Wine, Proton, umu, Choutes Play, Lutris, Heroic), and Gamescope. Nothing leaves the computer: the mode only looks at the programs of your account.",
         "Permainan dikesan tanpa sebarang tetapan dalam permainan: permainan Steam (juga dengan Proton), permainan dan program Windows (Wine, Proton, umu, Choutes Play, Lutris, Heroic), dan Gamescope. Tiada apa-apa yang keluar dari komputer: mod ini hanya melihat program akaun anda.")
     + H2("autologin", "Sign in automatically", "Log masuk secara automatik")
     + P("<strong>Sign in automatically when the computer starts</strong> opens your account without the password at every start. The lock screen and the administrator password stay. Saved passwords (the wallet) may ask for your password once after an automatic login.",
         "<strong>Sign in automatically when the computer starts</strong> membuka akaun anda tanpa kata laluan pada setiap permulaan. Skrin kunci dan kata laluan pentadbir kekal. Kata laluan yang disimpan (wallet) mungkin meminta kata laluan anda sekali selepas log masuk automatik.")
     + NOTE("warn", "Use automatic sign-in only on a computer that only you use: everyone who turns it on gets your desktop and your files.",
            "Gunakan log masuk automatik hanya pada komputer yang anda seorang sahaja gunakan: sesiapa yang menghidupkannya akan mendapat desktop dan fail anda.")
     + H2("shortcuts", "Keyboard shortcuts", "Pintasan papan kekunci")
     + P("Welcome lets you choose between the <strong>ChoutesOS</strong> shortcuts (the ones you know from Windows) and the <strong>Original KDE</strong> shortcuts. Your choice is set the next time you sign in. The full list is in " + A("keyboard-shortcuts.html", "Keyboard shortcuts", "Pintasan papan kekunci") + ".",
         "Welcome membolehkan anda memilih antara pintasan <strong>ChoutesOS</strong> (yang anda kenali dari Windows) dan pintasan <strong>Original KDE</strong>. Pilihan anda ditetapkan apabila anda log masuk seterusnya. Senarai penuh ada dalam " + A("keyboard-shortcuts.html", "Keyboard shortcuts", "Pintasan papan kekunci") + ".")
     + H2("look", "Dark or light", "Gelap atau cerah")
     + P("Choose dark or light, and the colour of buttons and selections. It changes at once; more is in " + A("appearance.html", "Appearance", "Rupa") + ".",
         "Pilih gelap atau cerah, dan warna butang serta pilihan. Ia berubah serta-merta; lebih lanjut dalam " + A("appearance.html", "Appearance", "Rupa") + "."),
     "welcome performance mode automatic everyday gaming gamemode autologin automatic login sign in shortcuts windows tools overview")

page("task-manager", "tools", "Task Manager", "Task Manager",
     "What runs on the computer right now, how busy it is, and how to end a program that does not respond.",
     "Apa yang sedang berjalan pada komputer sekarang, sesibuk mana ia, dan cara menamatkan program yang tidak bertindak balas.",
     P("Task Manager is the ChoutesOS tool that shows what runs now. Open it with " + KBD("Ctrl", "Shift", "Esc") + ", from Welcome, or from the application menu. It replaces Mission Center since ChoutesOS " + LATEST + ".",
       "Task Manager ialah alat ChoutesOS yang menunjukkan apa yang sedang berjalan. Bukanya dengan " + KBD("Ctrl", "Shift", "Esc") + ", dari Welcome, atau dari menu aplikasi. Ia menggantikan Mission Center sejak ChoutesOS " + LATEST + ".")
     + H2("pages", "What it shows", "Apa yang ditunjukkannya")
     + TABLE([("Page", "Halaman"), ("What is on it", "Apa yang ada padanya")], [
         [("<strong>Processes</strong>", "<strong>Processes</strong>"), ("The open applications and the background processes, with the use of the processor, memory, disk, and graphics of each. Search by name or by process number.", "Aplikasi yang dibuka dan proses latar belakang, dengan penggunaan pemproses, memori, cakera dan grafik bagi setiap satu. Cari mengikut nama atau nombor proses.")],
         [("<strong>Performance</strong>", "<strong>Performance</strong>"), ("Graphs of the processor, memory, every disk, the network, and the graphics.", "Graf pemproses, memori, setiap cakera, rangkaian dan grafik.")],
         [("<strong>Startup apps</strong>", "<strong>Startup apps</strong>"), ("The programs that start when you log in. Fewer programs here make the desktop ready sooner.", "Program yang bermula apabila anda log masuk. Lebih sedikit program di sini menjadikan desktop sedia lebih cepat.")],
         [("<strong>Users</strong>", "<strong>Users</strong>"), ("The accounts that are signed in, and what each one uses.", "Akaun yang sedang log masuk, dan apa yang digunakan oleh setiap satu.")],
         [("<strong>Details</strong>", "<strong>Details</strong>"), ("Every process with its number, state, and owner.", "Setiap proses dengan nombor, keadaan dan pemiliknya.")],
         [("<strong>Services</strong>", "<strong>Services</strong>"), ("The background services of the system and whether they run.", "Perkhidmatan latar belakang sistem dan sama ada ia berjalan.")],
     ])
     + H2("end", "A program that does not respond", "Program yang tidak bertindak balas")
     + STEPS(("Find it", "Cari", "Press " + KBD("Ctrl", "Shift", "Esc") + " and find the program on <strong>Processes</strong>.",
              "Tekan " + KBD("Ctrl", "Shift", "Esc") + " dan cari program itu dalam <strong>Processes</strong>."),
             ("End it", "Tamatkan", "Select it and choose <strong>End task</strong>. Work that was not saved in that program is lost.",
              "Pilihnya dan pilih <strong>End task</strong>. Kerja yang belum disimpan dalam program itu akan hilang."))
     + P("<strong>Run new task</strong> opens a program or a command by its name. When the whole desktop does not respond, press " + KBD("Ctrl", "Alt", "Del") + " to sign out, or see " + A("troubleshooting.html", "Troubleshooting", "Penyelesaian masalah") + ".",
         "<strong>Run new task</strong> membuka program atau arahan mengikut namanya. Apabila seluruh desktop tidak bertindak balas, tekan " + KBD("Ctrl", "Alt", "Del") + " untuk log keluar, atau lihat " + A("troubleshooting.html", "Troubleshooting", "Penyelesaian masalah") + "."),
     "task manager ctrl shift esc processes performance startup apps users details services end task run new task cpu memory disk gpu mission center")

page("restore-points", "tools", "Restore Points", "Restore Points",
     "Take the system back to how it was before an update or a change, in a few clicks.",
     "Kembalikan sistem kepada keadaannya sebelum kemas kini atau perubahan, dengan beberapa klik.",
     SHOT("restore", "Restore Points", "Restore Points")
     + P("A restore point is a snapshot of the system files (programs, drivers, settings of the system) at one moment. Restore Points shows them in plain words. <strong>Your files in your home folder never change</strong>, whether you go back or not.",
         "Titik pemulihan ialah snapshot fail sistem (program, pemacu, tetapan sistem) pada satu masa. Restore Points menunjukkannya dalam bahasa mudah. <strong>Fail anda dalam folder home tidak pernah berubah</strong>, sama ada anda kembali atau tidak.")
     + H2("made", "Where restore points come from", "Dari mana titik pemulihan datang")
     + TABLE([("Label", "Label"), ("When it is made", "Bila ia dibuat")], [
         [("Before an update or an installation", "Before an update or an installation"), ("By itself, before every update and every installation of applications or drivers. Only the newest of these points is kept.", "Secara automatik, sebelum setiap kemas kini dan setiap pemasangan aplikasi atau pemacu. Hanya titik terbaharu jenis ini yang disimpan.")],
         [("Before the usage profile changed", "Before the usage profile changed"), ("By itself, before the usage profile (Gaming, Daily Use, or Both) adds or removes applications.", "Secara automatik, sebelum profil penggunaan (Gaming, Daily Use atau Both) menambah atau membuang aplikasi.")],
         [("Your own name", "Nama anda sendiri"), ("When you choose <strong>Make a restore point</strong>, for example “Before new drivers”.", "Apabila anda memilih <strong>Make a restore point</strong>, contohnya “Before new drivers”.")],
         [("Before going back to an earlier point (undo)", "Before going back to an earlier point (undo)"), ("Before the system goes back, so that going back can be undone.", "Sebelum sistem kembali, supaya tindakan kembali itu boleh dibatalkan.")],
     ])
     + H2("go-back", "Go back to a restore point", "Kembali ke titik pemulihan")
     + STEPS(("Choose the point", "Pilih titik", "Open Restore Points and find the point from just before the problem started, for example the one before the update that caused it.",
              "Buka Restore Points dan cari titik sejurus sebelum masalah bermula, contohnya titik sebelum kemas kini yang menyebabkannya."),
             ("Go back", "Kembali", "Choose <strong>Go back to this point</strong> and give your password. Nothing changes yet.",
              "Pilih <strong>Go back to this point</strong> dan berikan kata laluan anda. Belum ada apa-apa yang berubah."),
             ("Restart", "Mulakan semula", "Choose <strong>Restart now</strong>, or restart later. At the next start, before anyone logs in, the system files go back to that point.",
              "Pilih <strong>Restart now</strong>, atau mulakan semula kemudian. Pada permulaan seterusnya, sebelum sesiapa log masuk, fail sistem kembali ke titik itu."))
     + NOTE("tip", "Changed your mind? A restore point of the moment before is made first, so you can go back to it the same way.",
            "Ubah fikiran? Titik pemulihan bagi saat sebelumnya dibuat dahulu, jadi anda boleh kembali kepadanya dengan cara yang sama.")
     + H2("password", "When the password is asked", "Bila kata laluan diminta")
     + P("Looking at the restore points and making one need no password. Going back and deleting a restore point ask for the administrator password.",
         "Melihat titik pemulihan dan membuat satu tidak memerlukan kata laluan. Kembali dan memadam titik pemulihan meminta kata laluan pentadbir.")
     + H2("limits", "Good to know", "Perlu tahu")
     + UL(("Restore points need the Btrfs file system. Every installation of ChoutesOS uses it.", "Titik pemulihan memerlukan sistem fail Btrfs. Setiap pemasangan ChoutesOS menggunakannya."),
          ("They are not a backup: they are on the same disk. Keep copies of important files on another drive.", "Ia bukan sandaran: ia berada pada cakera yang sama. Simpan salinan fail penting pada pemacu lain."),
          ("The same update is offered again by Software after you go back; tell me on Discord which update caused the problem.", "Kemas kini yang sama akan ditawarkan semula oleh Software selepas anda kembali; beritahu saya di Discord kemas kini mana yang menyebabkan masalah."),
          ("When the system does not start at all, choose a snapshot in the boot menu (GRUB). See " + A("snapshots.html", "Snapshots") + ".", "Apabila sistem langsung tidak bermula, pilih snapshot dalam menu but (GRUB). Lihat " + A("snapshots.html", "Snapshots", "Snapshot") + ".")),
     "restore points snapshot go back undo snapper btrfs before update password restart")

page("windows-apps", "tools", "Windows programs", "Program Windows",
     "Open .exe and .msi files with a double click, install the parts Windows programs need, and know what works.",
     "Buka fail .exe dan .msi dengan dwiklik, pasang komponen yang diperlukan program Windows, dan ketahui apa yang berfungsi.",
     SHOT("windows", "Windows App Support", "Windows App Support")
     + P("Windows App Support runs Windows programs with <strong>Wine</strong> and Windows games with <strong>Proton</strong>. A double-click on a .exe, .msi, .bat, or .lnk file in Dolphin runs it, as on Windows. The first time, the Windows environment is made in about a minute (<strong>Get ready now</strong> does it in advance).",
         "Windows App Support menjalankan program Windows dengan <strong>Wine</strong> dan permainan Windows dengan <strong>Proton</strong>. Dwiklik pada fail .exe, .msi, .bat atau .lnk dalam Dolphin menjalankannya, seperti di Windows. Kali pertama, persekitaran Windows dibuat dalam kira-kira satu minit (<strong>Get ready now</strong> melakukannya lebih awal).")
     + H2("programs", "Install a Windows program", "Pasang program Windows")
     + STEPS(("Run the installer", "Jalankan pemasang", "Double-click the setup file (.exe or .msi), or choose <strong>Open a Windows program</strong> in Windows App Support.",
              "Dwiklik fail pemasangan (.exe atau .msi), atau pilih <strong>Open a Windows program</strong> dalam Windows App Support."),
             ("Install as on Windows", "Pasang seperti di Windows", "The installer works as on Windows. Programs are installed in the Windows environment of your account (the C: drive, in the hidden folder .wine of your home folder).",
              "Pemasang berfungsi seperti di Windows. Program dipasang dalam persekitaran Windows akaun anda (pemacu C:, dalam folder tersembunyi .wine dalam folder home anda)."),
             ("Open it", "Bukanya", "The installed programs appear under <strong>Your Windows programs</strong> and in the application menu.",
              "Program yang dipasang dipaparkan di bawah <strong>Your Windows programs</strong> dan dalam menu aplikasi."))
     + H2("games", "Windows games", "Permainan Windows")
     + P("Games run best with <strong>Play a Windows game</strong> (Choutes Play with Choutes Proton, DXVK, and VKD3D) or through Steam. In Dolphin: right-click the game's .exe &gt; Open With &gt; Play as a Game.",
         "Permainan berjalan paling baik dengan <strong>Play a Windows game</strong> (Choutes Play dengan Choutes Proton, DXVK dan VKD3D) atau melalui Steam. Dalam Dolphin: klik kanan .exe permainan &gt; Open With &gt; Play as a Game.")
     + H2("parts", "Parts that Windows programs need", "Komponen yang diperlukan program Windows")
     + P("Many programs need these. They are downloaded from Microsoft once; install them when a program asks for them or does not start.",
         "Banyak program memerlukannya. Ia dimuat turun daripada Microsoft sekali; pasang apabila program memintanya atau tidak mahu bermula.")
     + UL(("<strong>Visual C++ runtimes</strong>: for most programs and games made with Visual Studio.", "<strong>Visual C++ runtimes</strong>: untuk kebanyakan program dan permainan yang dibuat dengan Visual Studio."),
          ("<strong>Microsoft fonts</strong>: Arial, Times New Roman, and the other common fonts.", "<strong>Microsoft fonts</strong>: Arial, Times New Roman dan fon biasa yang lain."),
          ("<strong>.NET Framework 4.8</strong>: for programs made with .NET.", "<strong>.NET Framework 4.8</strong>: untuk program yang dibuat dengan .NET."))
     + H2("settings", "Settings", "Tetapan")
     + UL(("<strong>Wine settings</strong>: the Windows version, the screen size (DPI), and the sound of the Windows programs.", "<strong>Wine settings</strong>: versi Windows, saiz skrin (DPI) dan bunyi program Windows."),
          ("<strong>Open the C: drive</strong>: the files of the Windows programs in Dolphin.", "<strong>Open the C: drive</strong>: fail program Windows dalam Dolphin."),
          ("<strong>Show the log</strong>: what Wine said. When a program stops, send it on the ChoutesOS Discord server.", "<strong>Show the log</strong>: apa yang dikatakan Wine. Apabila program berhenti, hantarkannya di pelayan Discord ChoutesOS."),
          ("<strong>Fresh start</strong>: a new Windows environment, as on the first day. The old one is kept as a folder next to it, so nothing is lost; the Windows programs have to be installed again.", "<strong>Fresh start</strong>: persekitaran Windows baharu, seperti hari pertama. Yang lama disimpan sebagai folder di sebelahnya, jadi tiada apa yang hilang; program Windows perlu dipasang semula."))
     + H2("works", "What works", "Apa yang berfungsi")
     + TABLE([("Program", "Program"), ("Works?", "Berfungsi?")], [
         [("Most Windows programs and their installers", "Kebanyakan program Windows dan pemasangnya"), ("Usually yes, with Wine.", "Biasanya ya, dengan Wine.")],
         [("Microsoft Office 2016 and older", "Microsoft Office 2016 dan lebih lama"), ("Often.", "Selalunya.")],
         [("Microsoft 365, Adobe Creative Cloud", "Microsoft 365, Adobe Creative Cloud"), ("No: their sign-in and protection need Windows. ONLYOFFICE, LibreOffice, and the web versions of Office are good choices.", "Tidak: log masuk dan perlindungannya memerlukan Windows. ONLYOFFICE, LibreOffice dan versi web Office ialah pilihan yang baik.")],
         [("Games with anti-cheat that blocks Linux (for example Valorant)", "Permainan dengan anti-cheat yang menyekat Linux (contohnya Valorant)"), ("No.", "Tidak.")],
     ])
     + NOTE("tip", "Look for a Linux version first: many programs have one in " + A("software.html", "Software") + ", and it always runs better than a Windows version.",
            "Cari versi Linux dahulu: banyak program ada versi Linux dalam " + A("software.html", "Software") + ", dan ia sentiasa berjalan lebih baik daripada versi Windows."),
     "windows exe msi wine proton choutes play faugus dxvk vkd3d visual c++ vcrun fonts corefonts dotnet .net office adobe wine settings c drive log fresh start bottles")

page("choutes-command", "tools", "The choutes command", "Arahan choutes",
     "Update, install, remove, and clean up from the terminal, the safe way of Software.",
     "Kemas kini, pasang, buang dan bersihkan dari terminal, dengan cara selamat Software.",
     P("<code>choutes</code> is the ChoutesOS command for the terminal, in place of pacman for everyday work. Updates go the tested way of Software: the whole system together, with a snapshot before and after. Applications are installed and removed through the same helper as Software, so the parts of ChoutesOS are never removed. It asks for your password when it is needed; run it as yourself, without sudo.",
       "<code>choutes</code> ialah arahan ChoutesOS untuk terminal, menggantikan pacman bagi kerja harian. Kemas kini mengikut cara Software yang telah diuji: seluruh sistem sekali gus, dengan snapshot sebelum dan selepas. Aplikasi dipasang dan dibuang melalui pembantu yang sama seperti Software, jadi bahagian ChoutesOS tidak pernah dibuang. Ia meminta kata laluan anda apabila perlu; jalankannya sebagai diri anda sendiri, tanpa sudo.")
     + H2("commands", "Commands", "Arahan")
     + TABLE([("Command", "Arahan"), ("What it does", "Apa yang dilakukannya")], [
         [("<code>choutes update</code>", "<code>choutes update</code>"), ("Shows the waiting updates and installs them (system, kernel, Flatpak). <code>choutes upgrade</code> is the same.", "Menunjukkan kemas kini yang menunggu dan memasangnya (sistem, kernel, Flatpak). <code>choutes upgrade</code> adalah sama.")],
         [("<code>choutes check</code>", "<code>choutes check</code>"), ("Only shows which updates are waiting.", "Hanya menunjukkan kemas kini yang menunggu.")],
         [("<code>choutes install NAME</code>", "<code>choutes install NAMA</code>"), ("Installs from the Arch Linux and ChoutesOS repositories, or a Flathub ID such as <code>org.gimp.GIMP</code>.", "Memasang dari repositori Arch Linux dan ChoutesOS, atau ID Flathub seperti <code>org.gimp.GIMP</code>.")],
         [("<code>choutes remove NAME</code>", "<code>choutes remove NAMA</code>"), ("Removes applications, never a part of ChoutesOS. Your files of a Flatpak application in ~/.var stay.", "Membuang aplikasi, tidak pernah bahagian ChoutesOS. Fail anda bagi aplikasi Flatpak dalam ~/.var kekal.")],
         [("<code>choutes search WORD</code>", "<code>choutes search PERKATAAN</code>"), ("Searches the repositories and Flathub.", "Mencari dalam repositori dan Flathub.")],
         [("<code>choutes info NAME</code>", "<code>choutes info NAMA</code>"), ("Details of a package.", "Butiran sesuatu pakej.")],
         [("<code>choutes list</code>", "<code>choutes list</code>"), ("The applications you installed (packages and Flatpak).", "Aplikasi yang anda pasang (pakej dan Flatpak).")],
         [("<code>choutes clean</code>", "<code>choutes clean</code>"), ("Frees space: old package versions, unused Flatpak runtimes, old logs.", "Mengosongkan ruang: versi pakej lama, runtime Flatpak yang tidak digunakan, log lama.")],
         [("<code>choutes kernel</code>", "<code>choutes kernel</code>"), ("The kernel in use and the installed kernels.", "Kernel yang digunakan dan kernel yang dipasang.")],
         [("<code>choutes version</code>", "<code>choutes version</code>"), ("The version of ChoutesOS.", "Versi ChoutesOS.")],
         [("<code>choutes help</code>", "<code>choutes help</code>"), ("The list of commands.", "Senarai arahan.")],
     ])
     + P("Add <code>-y</code> to answer every question with yes, for example:",
         "Tambah <code>-y</code> untuk menjawab ya pada setiap soalan, contohnya:")
     + CODE("choutes update -y\nchoutes install org.videolan.VLC -y\nchoutes clean -y")
     + NOTE("info", "Packages of the AUR are installed in Software, which shows a warning for packages that are new, used by few people, or have no maintainer. <code>choutes install</code> tells you when a name is only on Flathub or in the AUR.",
            "Pakej AUR dipasang dalam Software, yang menunjukkan amaran untuk pakej yang baharu, digunakan oleh sedikit orang, atau tiada penyelenggara. <code>choutes install</code> memberitahu anda apabila sesuatu nama hanya ada di Flathub atau dalam AUR.")
     + H2("protected", "What is protected", "Apa yang dilindungi")
     + P("Updates and the parts of ChoutesOS are protected, like an atomic system: <code>pacman -Syu</code> outside Software, and removing a part of ChoutesOS, the desktop, or the last kernel (also with paru or yay) are stopped. Every stop is written to <code>/var/log/choutes-warnings.log</code>. See " + A("terminal.html", "Software in the terminal", "Perisian dalam terminal") + " for pacman, paru, and flatpak.",
         "Kemas kini dan bahagian ChoutesOS dilindungi, seperti sistem atomik: <code>pacman -Syu</code> di luar Software, dan membuang bahagian ChoutesOS, desktop atau kernel terakhir (juga dengan paru atau yay) dihentikan. Setiap hentian ditulis ke <code>/var/log/choutes-warnings.log</code>. Lihat " + A("terminal.html", "Software in the terminal", "Perisian dalam terminal") + " untuk pacman, paru dan flatpak.")
     + H2("fastfetch", "The system information in every terminal", "Maklumat sistem dalam setiap terminal")
     + P("Every new terminal shows the ChoutesOS logo and the system information once (Fastfetch). To turn it off for your account, and on again:",
         "Setiap terminal baharu menunjukkan logo ChoutesOS dan maklumat sistem sekali (Fastfetch). Untuk mematikannya bagi akaun anda, dan menghidupkannya semula:")
     + CODE("echo off > ~/.config/choutes-fastfetch     # off\nrm ~/.config/choutes-fastfetch              # on again"),
     "choutes command terminal cli update upgrade check install remove search info list clean kernel version -y pacman guard fastfetch")
