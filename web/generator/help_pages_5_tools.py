# Choutes Project Help Center, part 5: the Choutes Project tools. Executed by help6.py.

page("welcome", "tools", "Welcome to Choutes Project", "Welcome to Choutes Project",
     "The home of your computer: its state at a glance, every Choutes Project tool, and the settings people look for first.",
     "Laman utama komputer anda: keadaannya sekilas pandang, setiap alat Choutes Project dan tetapan yang paling kerap dicari.",
     SHOT("welcome", "Welcome to Choutes Project", "Welcome to Choutes Project")
     + P("Welcome opens after you log in until you clear <strong>Show Welcome when I log in</strong>. Open it again any time from the application menu.",
         "Welcome dibuka selepas anda log masuk sehingga anda mengosongkan <strong>Show Welcome when I log in</strong>. Buka semula bila-bila masa dari menu aplikasi.")
     + H2("glance", "At a glance", "Sekilas pandang")
     + P("The top of Welcome shows your processor, graphics, and memory, whether updates are waiting (with <strong>Install update(s)</strong> or <strong>Check for updates</strong>), and the performance mode that is in use.",
         "Bahagian atas Welcome menunjukkan pemproses, grafik dan memori anda, sama ada kemas kini sedang menunggu (dengan <strong>Install update(s)</strong> atau <strong>Check for updates</strong>), dan mod prestasi yang sedang digunakan.")
     + H2("tools", "The Choutes Project tools", "Alat Choutes Project")
     + TABLE([("Tool", "Alat"), ("What it does", "Apa yang dilakukannya")], [
         [("Software", "Software"), ("Applications and games from Flathub and the AUR, and every update. See " + A("software.html", "Software") + ".", "Aplikasi dan permainan dari Flathub dan AUR, serta setiap kemas kini. Lihat " + A("software.html", "Software") + ".")],
         [("Drivers", "Drivers"), ("Graphics, Wi-Fi, printers, and controllers. See " + A("drivers.html", "Drivers") + ".", "Grafik, Wi-Fi, pencetak dan alat kawalan. Lihat " + A("drivers.html", "Drivers") + ".")],
         [("Game Center", "Game Center"), ("Your games and launchers, Proton, and the performance overlay. See " + A("game-center.html", "Game Center") + ".", "Permainan dan pelancar anda, Proton dan tindanan prestasi. Lihat " + A("game-center.html", "Game Center") + ".")],
         [("Windows App Support", "Windows App Support"), ("Open a .exe file with a double click; Wine is ready. See " + A("windows-apps.html", "Windows programs", "Program Windows") + ".", "Buka fail .exe dengan dwiklik; Wine sudah sedia. Lihat " + A("windows-apps.html", "Windows programs", "Program Windows") + ".")],
         [("System Health", "System Health"), ("What needs a look, at a glance. See " + A("system-health.html", "System Health") + ".", "Apa yang perlu dilihat, sekilas pandang. Lihat " + A("system-health.html", "System Health") + ".")],
         [("Restore Points", "Restore Points"), ("Go back to how the system was before a change. See " + A("restore-points.html", "Restore Points") + ".", "Kembali kepada keadaan sistem sebelum sesuatu perubahan. Lihat " + A("restore-points.html", "Restore Points") + ".")],
         [("Kernel Manager", "Kernel Manager"), ("The Choutes Project kernel or the LTS kernel, and other kernels. See " + A("kernel-manager.html", "Kernel Manager") + ".", "Kernel Choutes Project atau kernel LTS, dan kernel lain. Lihat " + A("kernel-manager.html", "Kernel Manager") + ".")],
         [("Cleaner", "Cleaner"), ("Free up space from caches and old packages. See " + A("cleaner.html", "Cleaner") + ".", "Kosongkan ruang daripada cache dan pakej lama. Lihat " + A("cleaner.html", "Cleaner") + ".")],
         [("Task Manager", "Task Manager"), ("What runs now, and how busy the processor, memory, and graphics are (Mission Center). See " + A("system-health.html#task-manager", "Task Manager") + ".", "Apa yang sedang berjalan, dan sesibuk mana pemproses, memori dan grafik (Mission Center). Lihat " + A("system-health.html#task-manager", "Task Manager") + ".")],
     ])
     + H2("performance", "Performance mode", "Mod prestasi")
     + P("Welcome has three performance modes. Your choice applies to your account at once.",
         "Welcome ada tiga mod prestasi. Pilihan anda berkuat kuasa untuk akaun anda serta-merta.")
     + TABLE([("Mode", "Mod"), ("What it does", "Apa yang dilakukannya")], [
         [("<strong>Automatic</strong> (default)", "<strong>Automatic</strong> (lalai)"), ("Balanced power. While a game runs, gaming mode switches on by itself (GameMode: priority for the game, full power), and off again when the game ends.", "Kuasa seimbang. Semasa permainan berjalan, mod permainan dihidupkan sendiri (GameMode: keutamaan untuk permainan, kuasa penuh), dan dimatikan semula apabila permainan tamat.")],
         [("<strong>Everyday</strong>", "<strong>Everyday</strong>"), ("Balanced power, and nothing else changes.", "Kuasa seimbang, dan tiada perkara lain yang berubah.")],
         [("<strong>Gaming</strong>", "<strong>Gaming</strong>"), ("The computer always runs at full power, and games get GameMode.", "Komputer sentiasa berjalan dengan kuasa penuh, dan permainan mendapat GameMode.")],
     ])
     + P("Games are found without any setting in the game: Steam games (also with Proton), Windows games and programs (Wine, Proton, umu, Faugus Launcher, Lutris, Heroic), and Gamescope. Nothing leaves the computer: the mode only looks at the programs of your account.",
         "Permainan dikesan tanpa sebarang tetapan dalam permainan: permainan Steam (juga dengan Proton), permainan dan program Windows (Wine, Proton, umu, Faugus Launcher, Lutris, Heroic), dan Gamescope. Tiada apa-apa yang keluar dari komputer: mod ini hanya melihat program akaun anda.")
     + H2("autologin", "Sign in automatically", "Log masuk secara automatik")
     + P("<strong>Sign in automatically when the computer starts</strong> opens your account without the password at every start. The lock screen and the administrator password stay. Saved passwords (the wallet) may ask for your password once after an automatic login.",
         "<strong>Sign in automatically when the computer starts</strong> membuka akaun anda tanpa kata laluan pada setiap permulaan. Skrin kunci dan kata laluan pentadbir kekal. Kata laluan yang disimpan (wallet) mungkin meminta kata laluan anda sekali selepas log masuk automatik.")
     + NOTE("warn", "Use automatic sign-in only on a computer that only you use: everyone who turns it on gets your desktop and your files.",
            "Gunakan log masuk automatik hanya pada komputer yang anda seorang sahaja gunakan: sesiapa yang menghidupkannya akan mendapat desktop dan fail anda.")
     + H2("shortcuts", "Keyboard shortcuts", "Pintasan papan kekunci")
     + P("Welcome lets you choose between the <strong>Choutes Project</strong> shortcuts (the ones you know from Windows) and the <strong>Original KDE</strong> shortcuts. Your choice is set the next time you sign in. The full list is in " + A("keyboard-shortcuts.html", "Keyboard shortcuts", "Pintasan papan kekunci") + ".",
         "Welcome membolehkan anda memilih antara pintasan <strong>Choutes Project</strong> (yang anda kenali dari Windows) dan pintasan <strong>Original KDE</strong>. Pilihan anda ditetapkan apabila anda log masuk seterusnya. Senarai penuh ada dalam " + A("keyboard-shortcuts.html", "Keyboard shortcuts", "Pintasan papan kekunci") + ".")
     + H2("look", "Dark or light", "Gelap atau cerah")
     + P("Choose dark or light, and the colour of buttons and selections. It changes at once; more is in " + A("appearance.html", "Appearance", "Rupa") + ".",
         "Pilih gelap atau cerah, dan warna butang serta pilihan. Ia berubah serta-merta; lebih lanjut dalam " + A("appearance.html", "Appearance", "Rupa") + "."),
     "welcome performance mode automatic everyday gaming gamemode autologin automatic login sign in shortcuts windows tools overview")

page("system-health", "tools", "System Health and Task Manager", "System Health dan Task Manager",
     "A check-up of the computer in plain words, and what runs on it right now.",
     "Pemeriksaan komputer dalam bahasa mudah, dan apa yang sedang berjalan padanya sekarang.",
     SHOT("health", "System Health with its score and checks", "System Health dengan skor dan semakannya")
     + P("System Health looks at the disks, updates, background services, error messages, and more, and tells in plain words what it found, why it matters, and what helps. It gives a score out of 100 and lists what needs attention first. Nothing is changed without a question first.",
         "System Health melihat cakera, kemas kini, perkhidmatan latar belakang, mesej ralat dan banyak lagi, dan memberitahu dalam bahasa mudah apa yang ditemuinya, kenapa ia penting dan apa yang membantu. Ia memberi skor daripada 100 dan menyenaraikan perkara yang perlu diberi perhatian dahulu. Tiada apa-apa diubah tanpa bertanya dahulu.")
     + H2("checks", "What it checks", "Apa yang disemaknya")
     + TABLE([("Check", "Semakan"), ("What it looks at", "Apa yang dilihatnya")], [
         [("Disks", "Cakera"), ("Free space of the system disk and of your files. Below 15% free is a warning, below 5% a problem: a full disk makes updates fail. <strong>Open Cleaner</strong> helps.", "Ruang kosong cakera sistem dan cakera fail anda. Kurang daripada 15% kosong ialah amaran, kurang daripada 5% ialah masalah: cakera penuh menyebabkan kemas kini gagal. <strong>Open Cleaner</strong> membantu.")],
         [("Updates", "Kemas kini"), ("Waiting updates, and a warning when the last system update was more than 30 days ago. Shows when updates are paused.", "Kemas kini yang menunggu, dan amaran apabila kemas kini sistem terakhir lebih daripada 30 hari lalu. Menunjukkan bila kemas kini dijeda.")],
         [("Background services", "Perkhidmatan latar belakang"), ("Services that stopped with an error; <strong>Start it again</strong> restarts one.", "Perkhidmatan yang berhenti dengan ralat; <strong>Start it again</strong> memulakan semula satu perkhidmatan.")],
         [("Programs that stopped", "Program yang berhenti"), ("Programs that crashed in the last 7 days; <strong>Copy details</strong> for a question on Discord.", "Program yang ranap dalam 7 hari lalu; <strong>Copy details</strong> untuk soalan di Discord.")],
         [("Error messages", "Mesej ralat"), ("Error messages of the system since the computer started. Most are harmless; <strong>Copy them</strong> when something does not work.", "Mesej ralat sistem sejak komputer dimulakan. Kebanyakannya tidak berbahaya; <strong>Copy them</strong> apabila sesuatu tidak berfungsi.")],
         [("Kernel", "Kernel"), ("Whether the computer must restart after a kernel update (<strong>Restart now</strong>).", "Sama ada komputer perlu dimulakan semula selepas kemas kini kernel (<strong>Restart now</strong>).")],
         [("Restore points", "Titik pemulihan"), ("How many there are and how old the newest one is.", "Berapa banyak yang ada dan berapa lama titik terbaharu.")],
         [("Memory", "Memori"), ("The memory, zram, and whether the computer often waits for memory.", "Memori, zram, dan sama ada komputer kerap menunggu memori.")],
         [("Temperature", "Suhu"), ("Processor and graphics: from 80 °C a warning, from 90 °C a problem. Clean the fans and keep the air vents free.", "Pemproses dan grafik: dari 80 °C amaran, dari 90 °C masalah. Bersihkan kipas dan pastikan lubang udara tidak terhalang.")],
         [("Battery", "Bateri"), ("On laptops: how much of its first capacity the battery still holds, and how often it was charged.", "Pada komputer riba: berapa banyak kapasiti asal yang masih dipegang bateri, dan berapa kali ia dicas.")],
         [("Clock", "Jam"), ("Whether the clock is set from the internet; <strong>Set it automatically</strong> turns that on. A wrong clock makes websites and updates fail.", "Sama ada jam ditetapkan dari internet; <strong>Set it automatically</strong> menghidupkannya. Jam yang salah menyebabkan laman web dan kemas kini gagal.")],
         [("Internet", "Internet"), ("The connection and the names of websites (DNS).", "Sambungan dan nama laman web (DNS).")],
         [("Firmware", "Perisian tegar"), ("New firmware from the maker of a device, when there is any.", "Perisian tegar baharu daripada pembuat peranti, jika ada.")],
         [("Start of the computer", "Permulaan komputer"), ("How many seconds the last start took until the login screen, and what was slow.", "Berapa saat permulaan terakhir mengambil masa sehingga skrin log masuk, dan apa yang perlahan.")],
     ])
     + H2("faster", "Make the computer faster", "Jadikan komputer lebih pantas")
     + UL(("<strong>Start with the desktop</strong>: the programs that start when you log in. Fewer programs here make the desktop ready sooner. Choutes Project and KDE parts are not shown.",
           "<strong>Start with the desktop</strong>: program yang bermula apabila anda log masuk. Lebih sedikit program di sini menjadikan desktop sedia lebih cepat. Bahagian Choutes Project dan KDE tidak ditunjukkan."),
          ("<strong>Faster on older computers</strong>: shorter animations, and search inside files (file indexing) on or off. Safe to change at any time, and back again.",
           "<strong>Faster on older computers</strong>: animasi lebih pendek, dan carian dalam fail (pengindeksan fail) hidup atau mati. Selamat diubah bila-bila masa, dan dikembalikan semula."))
     + H2("report", "Send a report", "Hantar laporan")
     + P("<strong>Copy report</strong> copies every check as text. Paste it in your question on the Choutes Project Discord server: it shows the helpers the state of your computer at once. See " + A("logs-and-reports.html", "Logs and reports", "Log dan laporan") + ".",
         "<strong>Copy report</strong> menyalin setiap semakan sebagai teks. Tampalkannya dalam soalan anda di pelayan Discord Choutes Project: ia menunjukkan keadaan komputer anda kepada pembantu dengan segera. Lihat " + A("logs-and-reports.html", "Logs and reports", "Log dan laporan") + ".")
     + H2("task-manager", "Task Manager", "Task Manager")
     + SHOT("task-manager", "Task Manager (Mission Center)", "Task Manager (Mission Center)")
     + P("Task Manager (Mission Center) shows what runs now: the use of the processor, memory, disks, network, and graphics on <strong>Performance</strong>, the open applications on <strong>Apps</strong>, and the background services on <strong>Services</strong>. Open it with " + KBD("Ctrl", "Shift", "Esc") + ".",
         "Task Manager (Mission Center) menunjukkan apa yang sedang berjalan: penggunaan pemproses, memori, cakera, rangkaian dan grafik dalam <strong>Performance</strong>, aplikasi yang dibuka dalam <strong>Apps</strong>, dan perkhidmatan latar belakang dalam <strong>Services</strong>. Bukanya dengan " + KBD("Ctrl", "Shift", "Esc") + ".")
     + NOTE("tip", "A program that does not respond: select it on Apps and end it. A whole desktop that does not respond: press " + KBD("Ctrl", "Alt", "Del") + " to sign out, or see " + A("troubleshooting.html", "Troubleshooting", "Penyelesaian masalah") + ".",
            "Program yang tidak bertindak balas: pilihnya dalam Apps dan tamatkannya. Seluruh desktop tidak bertindak balas: tekan " + KBD("Ctrl", "Alt", "Del") + " untuk log keluar, atau lihat " + A("troubleshooting.html", "Troubleshooting", "Penyelesaian masalah") + "."),
     "system health check score disk space temperature battery services crash errors clock ntp internet firmware boot time autostart animations baloo indexing task manager mission center ctrl shift esc")

page("restore-points", "tools", "Restore Points", "Restore Points",
     "Take the system back to how it was before an update or a change, in a few clicks.",
     "Kembalikan sistem kepada keadaannya sebelum kemas kini atau perubahan, dengan beberapa klik.",
     SHOT("restore", "Restore Points", "Restore Points")
     + P("A restore point is a snapshot of the system files (programs, drivers, settings of the system) at one moment. Restore Points shows them in plain words. <strong>Your files in your home folder never change</strong>, whether you go back or not.",
         "Titik pemulihan ialah snapshot fail sistem (program, pemacu, tetapan sistem) pada satu masa. Restore Points menunjukkannya dalam bahasa mudah. <strong>Fail anda dalam folder home tidak pernah berubah</strong>, sama ada anda kembali atau tidak.")
     + H2("made", "Where restore points come from", "Dari mana titik pemulihan datang")
     + TABLE([("Label", "Label"), ("When it is made", "Bila ia dibuat")], [
         [("Before an update or an installation", "Before an update or an installation"), ("By itself, before every change of packages (updates, applications, drivers).", "Secara automatik, sebelum setiap perubahan pakej (kemas kini, aplikasi, pemacu).")],
         [("Saved automatically", "Saved automatically"), ("By itself, every hour; old ones are removed by themselves.", "Secara automatik, setiap jam; yang lama dibuang dengan sendiri.")],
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
     + UL(("Restore points need the Btrfs file system. Every installation of Choutes Project uses it.", "Titik pemulihan memerlukan sistem fail Btrfs. Setiap pemasangan Choutes Project menggunakannya."),
          ("They are not a backup: they are on the same disk. Keep copies of important files on another drive.", "Ia bukan sandaran: ia berada pada cakera yang sama. Simpan salinan fail penting pada pemacu lain."),
          ("The same update is offered again by Software after you go back; tell me on Discord which update caused the problem.", "Kemas kini yang sama akan ditawarkan semula oleh Software selepas anda kembali; beritahu saya di Discord kemas kini mana yang menyebabkan masalah."),
          ("When the system does not start at all, choose a snapshot in the boot menu (GRUB). See " + A("snapshots.html", "Snapshots") + ".", "Apabila sistem langsung tidak bermula, pilih snapshot dalam menu but (GRUB). Lihat " + A("snapshots.html", "Snapshots", "Snapshot") + ".")),
     "restore points snapshot go back undo snapper btrfs before update password restart")

page("game-center", "tools", "Game Center", "Game Center",
     "Your Steam games, game launchers, Proton versions, the performance overlay, and Discord activity in one window.",
     "Permainan Steam, pelancar permainan, versi Proton, tindanan prestasi dan aktiviti Discord anda dalam satu tetingkap.",
     SHOT("game-center", "Game Center", "Game Center")
     + H2("games", "Your Steam games", "Permainan Steam anda")
     + P("The games installed in Steam appear here. <strong>Play</strong> starts a game through Steam. No games yet? Install Steam, sign in, and install a game; it shows here.",
         "Permainan yang dipasang dalam Steam dipaparkan di sini. <strong>Play</strong> memulakan permainan melalui Steam. Belum ada permainan? Pasang Steam, log masuk dan pasang permainan; ia akan dipaparkan di sini.")
     + H2("launchers", "Game launchers", "Pelancar permainan")
     + P("Steam, Faugus Launcher, Heroic (Epic Games, GOG, and Amazon games), Lutris, Prism Launcher (Minecraft), Sober (Roblox), ProtonPlus, and Bottles. <strong>Open</strong> starts one that is installed; <strong>Get</strong> opens it in Software.",
         "Steam, Faugus Launcher, Heroic (permainan Epic Games, GOG dan Amazon), Lutris, Prism Launcher (Minecraft), Sober (Roblox), ProtonPlus dan Bottles. <strong>Open</strong> memulakan yang telah dipasang; <strong>Get</strong> membukanya dalam Software.")
     + H2("proton", "Proton versions", "Versi Proton")
     + P("Game Center lists the Proton versions installed for Steam. Steam downloads Proton by itself the first time you start a Windows game; ProtonPlus installs other versions, such as GE-Proton. Choose one per game in Steam: Properties, Compatibility.",
         "Game Center menyenaraikan versi Proton yang dipasang untuk Steam. Steam memuat turun Proton sendiri kali pertama anda memulakan permainan Windows; ProtonPlus memasang versi lain, seperti GE-Proton. Pilih satu bagi setiap permainan dalam Steam: Properties, Compatibility.")
     + H2("overlay", "Performance overlay", "Tindanan prestasi")
     + P("MangoHud shows the frame rate and more in the corner of a game. Choose what it shows (for example <strong>Frame rate only</strong> or <strong>Frame rate, CPU, GPU</strong>), and whether it is shown in every game from the next sign in. " + KBD("Shift", "F12") + " hides it while you play.",
         "MangoHud menunjukkan kadar bingkai dan lain-lain di sudut permainan. Pilih apa yang ditunjukkannya (contohnya <strong>Frame rate only</strong> atau <strong>Frame rate, CPU, GPU</strong>), dan sama ada ia ditunjukkan dalam setiap permainan mulai log masuk seterusnya. " + KBD("Shift", "F12") + " menyembunyikannya semasa anda bermain.")
     + H2("launch-options", "Steam launch options", "Pilihan pelancaran Steam")
     + P("In Steam: right-click a game, Properties, General, Launch Options. Game Center has these ready to copy:",
         "Dalam Steam: klik kanan permainan, Properties, General, Launch Options. Game Center menyediakan yang berikut untuk disalin:")
     + TABLE([("Launch option", "Pilihan pelancaran"), ("What it does", "Apa yang dilakukannya")], [
         [("<code>gamemoderun %command%</code>", "<code>gamemoderun %command%</code>"), ("GameMode: full speed for the processor while you play.", "GameMode: kelajuan penuh pemproses semasa anda bermain.")],
         [("<code>mangohud %command%</code>", "<code>mangohud %command%</code>"), ("The performance overlay in this game.", "Tindanan prestasi dalam permainan ini.")],
         [("<code>gamemoderun mangohud %command%</code>", "<code>gamemoderun mangohud %command%</code>"), ("Both together.", "Kedua-duanya sekali.")],
         [("<code>gamescope -f -- %command%</code>", "<code>gamescope -f -- %command%</code>"), ("Gamescope: full screen with its own scaling, for games with problems.", "Gamescope: skrin penuh dengan penskalaan sendiri, untuk permainan yang bermasalah.")],
         [("<code>PROTON_ENABLE_WAYLAND=1 %command%</code>", "<code>PROTON_ENABLE_WAYLAND=1 %command%</code>"), ("Proton on Wayland directly (newer Proton versions).", "Proton terus pada Wayland (versi Proton yang lebih baharu).")],
     ])
     + H2("discord", "Discord activity", "Aktiviti Discord")
     + P("Discord shows the game you play on your profile, as on Windows. Discord finds most games by itself, also Windows games with Proton and Wine. Game Center can also let Sober, Prism Launcher, Faugus Launcher, Heroic, Lutris, and Bottles tell Discord what you play.",
         "Discord menunjukkan permainan yang anda main pada profil anda, seperti di Windows. Discord mengesan kebanyakan permainan sendiri, termasuk permainan Windows dengan Proton dan Wine. Game Center juga boleh membenarkan Sober, Prism Launcher, Faugus Launcher, Heroic, Lutris dan Bottles memberitahu Discord apa yang anda main.")
     + UL(("A game Discord does not know: Discord &gt; User Settings &gt; Registered Games &gt; Add it, and choose the game.", "Permainan yang Discord tidak kenal: Discord &gt; User Settings &gt; Registered Games &gt; Add it, dan pilih permainan itu."),
          ("To hide what you play: Discord &gt; User Settings &gt; Activity Privacy &gt; Share your detected activities with others: off.", "Untuk menyembunyikan apa yang anda main: Discord &gt; User Settings &gt; Activity Privacy &gt; Share your detected activities with others: off."))
     + NOTE("info", "Choutes Project sends nothing anywhere: the game and Discord talk only on your computer.",
            "Choutes Project tidak menghantar apa-apa ke mana-mana: permainan dan Discord berhubung hanya pada komputer anda.")
     + P("More about games, controllers, and anti-cheat: " + A("gaming.html", "Gaming", "Permainan") + ".",
         "Lebih lanjut tentang permainan, alat kawalan dan anti-cheat: " + A("gaming.html", "Gaming", "Permainan") + "."),
     "game center steam games launchers heroic lutris bottles prism sober protonplus proton ge-proton mangohud overlay gamescope gamemode launch options discord activity rich presence")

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
     + P("Games run best with <strong>Play a Windows game</strong> (Faugus Launcher with Proton, DXVK, and VKD3D) or through Steam. In Dolphin: right-click the game's .exe &gt; Open With &gt; Play as a Game.",
         "Permainan berjalan paling baik dengan <strong>Play a Windows game</strong> (Faugus Launcher dengan Proton, DXVK dan VKD3D) atau melalui Steam. Dalam Dolphin: klik kanan .exe permainan &gt; Open With &gt; Play as a Game.")
     + H2("parts", "Parts that Windows programs need", "Komponen yang diperlukan program Windows")
     + P("Many programs need these. They are downloaded from Microsoft once; install them when a program asks for them or does not start.",
         "Banyak program memerlukannya. Ia dimuat turun daripada Microsoft sekali; pasang apabila program memintanya atau tidak mahu bermula.")
     + UL(("<strong>Visual C++ runtimes</strong>: for most programs and games made with Visual Studio.", "<strong>Visual C++ runtimes</strong>: untuk kebanyakan program dan permainan yang dibuat dengan Visual Studio."),
          ("<strong>Microsoft fonts</strong>: Arial, Times New Roman, and the other common fonts.", "<strong>Microsoft fonts</strong>: Arial, Times New Roman dan fon biasa yang lain."),
          ("<strong>.NET Framework 4.8</strong>: for programs made with .NET.", "<strong>.NET Framework 4.8</strong>: untuk program yang dibuat dengan .NET."))
     + H2("settings", "Settings", "Tetapan")
     + UL(("<strong>Wine settings</strong>: the Windows version, the screen size (DPI), and the sound of the Windows programs.", "<strong>Wine settings</strong>: versi Windows, saiz skrin (DPI) dan bunyi program Windows."),
          ("<strong>Open the C: drive</strong>: the files of the Windows programs in Dolphin.", "<strong>Open the C: drive</strong>: fail program Windows dalam Dolphin."),
          ("<strong>Show the log</strong>: what Wine said. When a program stops, send it on the Choutes Project Discord server.", "<strong>Show the log</strong>: apa yang dikatakan Wine. Apabila program berhenti, hantarkannya di pelayan Discord Choutes Project."),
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
     "windows exe msi wine proton faugus dxvk vkd3d visual c++ vcrun fonts corefonts dotnet .net office adobe wine settings c drive log fresh start bottles")

page("kernel-manager", "tools", "Kernel Manager", "Kernel Manager",
     "Switch between the Choutes Project kernels, and add other kernels next to them.",
     "Tukar antara kernel Choutes Project, dan tambah kernel lain di sebelahnya.",
     SHOT("kernel", "Kernel Manager", "Kernel Manager")
     + P("The kernel is the heart of the system: it talks to the processor, memory, and devices. Kernel Manager shows the kernel that runs now (<strong>Running now</strong>) and which kernels your processor supports.",
         "Kernel ialah nadi sistem: ia berhubung dengan pemproses, memori dan peranti. Kernel Manager menunjukkan kernel yang sedang berjalan (<strong>Running now</strong>) dan kernel mana yang disokong oleh pemproses anda.")
     + H2("choutes", "The Choutes Project kernels", "Kernel Choutes Project")
     + TABLE([("Kernel", "Kernel"), ("For", "Untuk")], [
         [("Choutes Project kernel", "Kernel Choutes Project"), ("The fastest choice for games and everyday use: built for newer processors (Intel Core 4th generation, AMD Ryzen, and newer, with x86-64-v3), with a quick response of the desktop.", "Pilihan terpantas untuk permainan dan kegunaan harian: dibina untuk pemproses lebih baharu (Intel Core generasi ke-4, AMD Ryzen dan lebih baharu, dengan x86-64-v3), dengan tindak balas desktop yang pantas.")],
         [("Choutes Project LTS kernel", "Kernel LTS Choutes Project"), ("Long-term support: changes less often and works on every 64-bit processor. The safe choice for older computers and when something does not work with the other one.", "Sokongan jangka panjang: kurang kerap berubah dan berfungsi pada setiap pemproses 64-bit. Pilihan selamat untuk komputer lama dan apabila sesuatu tidak berfungsi dengan kernel yang satu lagi.")],
     ])
     + H3("Switch", "Tukar")
     + P("Choose <strong>Switch to this kernel</strong> and give your password. The new kernel is installed and checked first; only then is the kernel of now removed and the boot menu made again. Then restart.",
         "Pilih <strong>Switch to this kernel</strong> dan berikan kata laluan anda. Kernel baharu dipasang dan disemak dahulu; hanya selepas itu kernel semasa dibuang dan menu but dibuat semula. Kemudian mulakan semula.")
     + H2("other", "Other kernels", "Kernel lain")
     + P("Add a kernel next to the Choutes Project kernel and choose it in the boot menu. The Choutes Project kernel stays the first entry.",
         "Tambah kernel di sebelah kernel Choutes Project dan pilihnya dalam menu but. Kernel Choutes Project kekal sebagai entri pertama.")
     + TABLE([("Kernel", "Kernel"), ("What it is", "Apakah ia")], [
         [("<code>linux</code>", "<code>linux</code>"), ("The newest stable kernel of Arch Linux.", "Kernel stabil terbaharu Arch Linux.")],
         [("<code>linux-lts</code>", "<code>linux-lts</code>"), ("The long-term support kernel of Arch Linux.", "Kernel sokongan jangka panjang Arch Linux.")],
         [("<code>linux-zen</code>", "<code>linux-zen</code>"), ("Tuned for desktops and games (lower latency).", "Ditala untuk desktop dan permainan (kependaman lebih rendah).")],
         [("<code>linux-hardened</code>", "<code>linux-hardened</code>"), ("Extra security protections, a little slower.", "Perlindungan keselamatan tambahan, sedikit lebih perlahan.")],
         [("<code>linux-rt</code>, <code>linux-rt-lts</code>", "<code>linux-rt</code>, <code>linux-rt-lts</code>"), ("Real-time kernels, for audio and music production.", "Kernel masa nyata, untuk penghasilan audio dan muzik.")],
         [("CachyOS kernels (AUR)", "Kernel CachyOS (AUR)"), ("The CachyOS tuning; built on your computer by Software, which takes about an hour.", "Penalaan CachyOS; dibina pada komputer anda oleh Software, yang mengambil masa kira-kira sejam.")],
     ])
     + P("<strong>Search the AUR for more kernels</strong> finds others, for example with the words zen, lts, or cachyos; <strong>Open in Software</strong> builds one.",
         "<strong>Search the AUR for more kernels</strong> mencari kernel lain, contohnya dengan perkataan zen, lts atau cachyos; <strong>Open in Software</strong> membinanya.")
     + H2("safe", "Safe by design", "Selamat secara reka bentuk")
     + UL(("The kernel that runs now and the last kernel are never removed.", "Kernel yang sedang berjalan dan kernel terakhir tidak pernah dibuang."),
          ("XanMod is removed when you switch to a Choutes Project kernel; the kernels you added stay.", "XanMod dibuang apabila anda menukar kepada kernel Choutes Project; kernel yang anda tambah kekal."),
          ("With Secure Boot on, the kernel stays as it is, so that the computer keeps starting. Choutes Project does not support Secure Boot: turn it off in the firmware settings first.", "Dengan Secure Boot hidup, kernel kekal seperti sedia ada, supaya komputer terus boleh bermula. Choutes Project tidak menyokong Secure Boot: matikannya dalam tetapan perisian tegar dahulu."),
          ("When a kernel does not start, choose another one in the boot menu. See " + A("kernels-and-boot.html", "Kernels and the boot menu", "Kernel dan menu but") + ".", "Apabila kernel tidak bermula, pilih yang lain dalam menu but. Lihat " + A("kernels-and-boot.html", "Kernels and the boot menu", "Kernel dan menu but") + "."))
     + P("In the terminal, <code>choutes kernel</code> shows the kernel in use and the installed kernels.",
         "Dalam terminal, <code>choutes kernel</code> menunjukkan kernel yang digunakan dan kernel yang dipasang."),
     "kernel manager switch lts x86-64-v3 linux linux-lts linux-zen zen hardened rt real-time cachyos aur xanmod secure boot")

page("choutes-command", "tools", "The choutes command", "Arahan choutes",
     "Update, install, remove, and clean up from the terminal, the safe way of Software.",
     "Kemas kini, pasang, buang dan bersihkan dari terminal, dengan cara selamat Software.",
     P("<code>choutes</code> is the Choutes Project command for the terminal, in place of pacman for everyday work. Updates go the tested way of Software: the whole system together, with a snapshot before and after. Applications are installed and removed through the same helper as Software, so the parts of Choutes Project are never removed. It asks for your password when it is needed; run it as yourself, without sudo.",
       "<code>choutes</code> ialah arahan Choutes Project untuk terminal, menggantikan pacman bagi kerja harian. Kemas kini mengikut cara Software yang telah diuji: seluruh sistem sekali gus, dengan snapshot sebelum dan selepas. Aplikasi dipasang dan dibuang melalui pembantu yang sama seperti Software, jadi bahagian Choutes Project tidak pernah dibuang. Ia meminta kata laluan anda apabila perlu; jalankannya sebagai diri anda sendiri, tanpa sudo.")
     + H2("commands", "Commands", "Arahan")
     + TABLE([("Command", "Arahan"), ("What it does", "Apa yang dilakukannya")], [
         [("<code>choutes update</code>", "<code>choutes update</code>"), ("Shows the waiting updates and installs them (system, kernel, Flatpak). <code>choutes upgrade</code> is the same.", "Menunjukkan kemas kini yang menunggu dan memasangnya (sistem, kernel, Flatpak). <code>choutes upgrade</code> adalah sama.")],
         [("<code>choutes check</code>", "<code>choutes check</code>"), ("Only shows which updates are waiting.", "Hanya menunjukkan kemas kini yang menunggu.")],
         [("<code>choutes install NAME</code>", "<code>choutes install NAMA</code>"), ("Installs from the Arch Linux and Choutes Project repositories, or a Flathub ID such as <code>org.gimp.GIMP</code>.", "Memasang dari repositori Arch Linux dan Choutes Project, atau ID Flathub seperti <code>org.gimp.GIMP</code>.")],
         [("<code>choutes remove NAME</code>", "<code>choutes remove NAMA</code>"), ("Removes applications, never a part of Choutes Project. Your files of a Flatpak application in ~/.var stay.", "Membuang aplikasi, tidak pernah bahagian Choutes Project. Fail anda bagi aplikasi Flatpak dalam ~/.var kekal.")],
         [("<code>choutes search WORD</code>", "<code>choutes search PERKATAAN</code>"), ("Searches the repositories and Flathub.", "Mencari dalam repositori dan Flathub.")],
         [("<code>choutes info NAME</code>", "<code>choutes info NAMA</code>"), ("Details of a package.", "Butiran sesuatu pakej.")],
         [("<code>choutes list</code>", "<code>choutes list</code>"), ("The applications you installed (packages and Flatpak).", "Aplikasi yang anda pasang (pakej dan Flatpak).")],
         [("<code>choutes clean</code>", "<code>choutes clean</code>"), ("Frees space: old package versions, unused Flatpak runtimes, old logs.", "Mengosongkan ruang: versi pakej lama, runtime Flatpak yang tidak digunakan, log lama.")],
         [("<code>choutes kernel</code>", "<code>choutes kernel</code>"), ("The kernel in use and the installed kernels; can open Kernel Manager.", "Kernel yang digunakan dan kernel yang dipasang; boleh membuka Kernel Manager.")],
         [("<code>choutes version</code>", "<code>choutes version</code>"), ("The version of Choutes Project.", "Versi Choutes Project.")],
         [("<code>choutes help</code>", "<code>choutes help</code>"), ("The list of commands.", "Senarai arahan.")],
     ])
     + P("Add <code>-y</code> to answer every question with yes, for example:",
         "Tambah <code>-y</code> untuk menjawab ya pada setiap soalan, contohnya:")
     + CODE("choutes update -y\nchoutes install org.videolan.VLC -y\nchoutes clean -y")
     + NOTE("info", "Packages of the AUR are installed in Software, which shows a warning for packages that are new, used by few people, or have no maintainer. <code>choutes install</code> tells you when a name is only on Flathub or in the AUR.",
            "Pakej AUR dipasang dalam Software, yang menunjukkan amaran untuk pakej yang baharu, digunakan oleh sedikit orang, atau tiada penyelenggara. <code>choutes install</code> memberitahu anda apabila sesuatu nama hanya ada di Flathub atau dalam AUR.")
     + H2("protected", "What is protected", "Apa yang dilindungi")
     + P("Updates and the parts of Choutes Project are protected, like an atomic system: <code>pacman -Syu</code> outside Software, and removing a part of Choutes Project, the desktop, or the last kernel (also with paru or yay) are stopped. Every stop is written to <code>/var/log/choutes-warnings.log</code>. See " + A("terminal.html", "Software in the terminal", "Perisian dalam terminal") + " for pacman, paru, and flatpak.",
         "Kemas kini dan bahagian Choutes Project dilindungi, seperti sistem atomik: <code>pacman -Syu</code> di luar Software, dan membuang bahagian Choutes Project, desktop atau kernel terakhir (juga dengan paru atau yay) dihentikan. Setiap hentian ditulis ke <code>/var/log/choutes-warnings.log</code>. Lihat " + A("terminal.html", "Software in the terminal", "Perisian dalam terminal") + " untuk pacman, paru dan flatpak.")
     + H2("fastfetch", "The system information in every terminal", "Maklumat sistem dalam setiap terminal")
     + P("Every new terminal shows the Choutes Project logo and the system information once (Fastfetch). To turn it off for your account, and on again:",
         "Setiap terminal baharu menunjukkan logo Choutes Project dan maklumat sistem sekali (Fastfetch). Untuk mematikannya bagi akaun anda, dan menghidupkannya semula:")
     + CODE("echo off > ~/.config/choutes-fastfetch     # off\nrm ~/.config/choutes-fastfetch              # on again"),
     "choutes command terminal cli update upgrade check install remove search info list clean kernel version -y pacman guard fastfetch")
