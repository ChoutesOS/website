# Choutes Project Help Center, part 6: more pages for every part, and additions to the pages of
# parts 1 to 4 (extra). Executed by help6.py.

# --- Using Choutes Project ---------------------------------------------------------------------
page("keyboard-shortcuts", "use", "Keyboard shortcuts", "Pintasan papan kekunci",
     "The shortcuts you know from Windows, the ones of KDE Plasma, and how to change them.",
     "Pintasan yang anda kenali dari Windows, pintasan KDE Plasma, dan cara mengubahnya.",
     P("Choutes Project gives the keys the actions you know from Windows. <kbd>Meta</kbd> is the Windows key. The action that KDE Plasma had on such a key is not lost: it moves to another key. Shortcuts that you changed yourself are never touched.",
       "Choutes Project memberikan kekunci tindakan yang anda kenali dari Windows. <kbd>Meta</kbd> ialah kekunci Windows. Tindakan asal KDE Plasma pada kekunci itu tidak hilang: ia dipindahkan ke kekunci lain. Pintasan yang anda ubah sendiri tidak pernah disentuh.")
     + H2("windows", "Like Windows", "Seperti Windows")
     + TABLE([("Keys", "Kekunci"), ("Action", "Tindakan")], [
         [(KBD("Meta"), KBD("Meta")), ("Open the application menu (also " + KBD("Ctrl", "Esc") + " and " + KBD("Alt", "F1") + ")", "Buka menu aplikasi (juga " + KBD("Ctrl", "Esc") + " dan " + KBD("Alt", "F1") + ")")],
         [(KBD("Meta", "S"), KBD("Meta", "S")), ("Search and run (KRunner; also " + KBD("Meta", "R") + " and " + KBD("Alt", "F2") + ")", "Cari dan jalankan (KRunner; juga " + KBD("Meta", "R") + " dan " + KBD("Alt", "F2") + ")")],
         [(KBD("Meta", "E"), KBD("Meta", "E")), ("Files (Dolphin)", "Fail (Dolphin)")],
         [(KBD("Meta", "I"), KBD("Meta", "I")), ("System Settings", "System Settings")],
         [(KBD("Meta", "L"), KBD("Meta", "L")), ("Lock the screen", "Kunci skrin")],
         [(KBD("Meta", "D"), KBD("Meta", "D")), ("Show the desktop", "Tunjukkan desktop")],
         [(KBD("Meta", "Tab"), KBD("Meta", "Tab")), ("All windows and desktops (Overview; also " + KBD("Meta", "W") + ")", "Semua tetingkap dan desktop (Overview; juga " + KBD("Meta", "W") + ")")],
         [(KBD("Alt", "Tab"), KBD("Alt", "Tab")), ("Switch between windows", "Bertukar antara tetingkap")],
         [(KBD("Alt", "F4"), KBD("Alt", "F4")), ("Close the window", "Tutup tetingkap")],
         [(KBD("Meta", "←") + " / " + KBD("Meta", "→"), KBD("Meta", "←") + " / " + KBD("Meta", "→")), ("Snap to the left or right half", "Letak di separuh kiri atau kanan")],
         [(KBD("Meta", "↑") + " / " + KBD("Meta", "↓"), KBD("Meta", "↑") + " / " + KBD("Meta", "↓")), ("Maximize / minimize", "Maksimumkan / minimumkan")],
         [(KBD("Meta", "Alt", "↑") + " / " + KBD("Meta", "Alt", "↓"), KBD("Meta", "Alt", "↑") + " / " + KBD("Meta", "Alt", "↓")), ("Snap to the top or bottom half", "Letak di separuh atas atau bawah")],
         [(KBD("Alt", "Space"), KBD("Alt", "Space")), ("The menu of the window (also " + KBD("Alt", "F3") + ")", "Menu tetingkap (juga " + KBD("Alt", "F3") + ")")],
         [(KBD("Meta", "V"), KBD("Meta", "V")), ("Clipboard history", "Sejarah papan keratan")],
         [(KBD("Meta", "."), KBD("Meta", ".")), ("Emoji", "Emoji")],
         [(KBD("Ctrl", "Shift", "Esc"), KBD("Ctrl", "Shift", "Esc")), ("Task Manager (Mission Center)", "Task Manager (Mission Center)")],
         [(KBD("Ctrl", "Alt", "Del"), KBD("Ctrl", "Alt", "Del")), ("Sign out, restart, or shut down", "Log keluar, mulakan semula atau tutup")],
         [(KBD("Ctrl", "Alt", "T"), KBD("Ctrl", "Alt", "T")), ("Terminal (Konsole)", "Terminal (Konsole)")],
     ])
     + H2("screenshots", "Screenshots", "Tangkapan skrin")
     + TABLE([("Keys", "Kekunci"), ("Action", "Tindakan")], [
         [(KBD("Print"), KBD("Print")), ("Open Spectacle to take a screenshot", "Buka Spectacle untuk mengambil tangkapan skrin")],
         [(KBD("Meta", "Shift", "S"), KBD("Meta", "Shift", "S")), ("A screenshot of an area you draw (also " + KBD("Meta", "Shift", "Print") + ")", "Tangkapan skrin kawasan yang anda lukis (juga " + KBD("Meta", "Shift", "Print") + ")")],
         [(KBD("Alt", "Print"), KBD("Alt", "Print")), ("A screenshot of the active window", "Tangkapan skrin tetingkap aktif")],
         [(KBD("Meta", "Print"), KBD("Meta", "Print")), ("A screenshot of the full screen (also " + KBD("Shift", "Print") + ")", "Tangkapan skrin seluruh skrin (juga " + KBD("Shift", "Print") + ")")],
     ])
     + H2("plasma", "More of KDE Plasma", "Lagi daripada KDE Plasma")
     + TABLE([("Keys", "Kekunci"), ("Action", "Tindakan")], [
         [(KBD("Meta", "1") + " … " + KBD("Meta", "9"), KBD("Meta", "1") + " … " + KBD("Meta", "9")), ("Open or switch to the application at that place of the panel", "Buka atau bertukar ke aplikasi pada kedudukan itu dalam panel")],
         [(KBD("Meta", "Ctrl", "←") + " / " + KBD("Meta", "Ctrl", "→"), KBD("Meta", "Ctrl", "←") + " / " + KBD("Meta", "Ctrl", "→")), ("Go to the desktop on the left or right (with several virtual desktops)", "Pergi ke desktop di kiri atau kanan (dengan beberapa desktop maya)")],
         [(KBD("Meta", "Shift", "←") + " / " + KBD("Meta", "Shift", "→"), KBD("Meta", "Shift", "←") + " / " + KBD("Meta", "Shift", "→")), ("Move the window to the other screen", "Alihkan tetingkap ke skrin lain")],
         [(KBD("Meta", "=") + " / " + KBD("Meta", "-"), KBD("Meta", "=") + " / " + KBD("Meta", "-")), ("Zoom in or out of the screen", "Zum masuk atau keluar skrin")],
         [(KBD("Meta", "Alt", "K"), KBD("Meta", "Alt", "K")), ("Switch to the next keyboard layout", "Tukar ke susun atur papan kekunci seterusnya")],
     ])
     + H2("kde", "The original KDE shortcuts", "Pintasan asal KDE")
     + P("Prefer the shortcuts of KDE Plasma? Open Welcome and choose <strong>Original KDE</strong> under Keyboard Shortcuts. The choice is set the next time you sign in. With it, for example, " + KBD("Meta", "W") + " is the Overview, " + KBD("Meta", "PgUp") + " maximizes, and " + KBD("Alt", "Space") + " opens KRunner.",
         "Lebih suka pintasan KDE Plasma? Buka Welcome dan pilih <strong>Original KDE</strong> di bawah Keyboard Shortcuts. Pilihan ditetapkan apabila anda log masuk seterusnya. Dengannya, contohnya, " + KBD("Meta", "W") + " ialah Overview, " + KBD("Meta", "PgUp") + " memaksimumkan, dan " + KBD("Alt", "Space") + " membuka KRunner.")
     + H2("change", "Change a shortcut", "Ubah pintasan")
     + P("System Settings &gt; Keyboard &gt; Shortcuts lists every action. Choose one, then <strong>Add custom shortcut</strong> and press the keys. A shortcut you change yourself stays, also after updates and when you switch between the Choutes Project and KDE shortcuts.",
         "System Settings &gt; Keyboard &gt; Shortcuts menyenaraikan setiap tindakan. Pilih satu, kemudian <strong>Add custom shortcut</strong> dan tekan kekunci. Pintasan yang anda ubah sendiri kekal, juga selepas kemas kini dan apabila anda bertukar antara pintasan Choutes Project dan KDE."),
     "keyboard shortcuts keys meta windows key win super screenshot print clipboard emoji overview snap maximize minimize krunner search lock task manager kde original zoom layout")

page("everyday-tasks", "use", "Everyday tasks", "Tugasan harian",
     "Quick answers for the things people do every day: screenshots, files, languages, default applications, and more.",
     "Jawapan pantas untuk perkara yang dilakukan setiap hari: tangkapan skrin, fail, bahasa, aplikasi lalai dan banyak lagi.",
     NOTE("tip", "Cannot find a setting? Open System Settings (" + KBD("Meta", "I") + ") and type what you look for, for example “night” or “mouse”: the search finds the right page.",
          "Tidak jumpa sesuatu tetapan? Buka System Settings (" + KBD("Meta", "I") + ") dan taip apa yang anda cari, contohnya “night” atau “mouse”: carian akan menemui halaman yang betul.")
     + H2("screenshot", "Take a screenshot or record the screen", "Ambil tangkapan skrin atau rakam skrin")
     + P("Press " + KBD("Meta", "Shift", "S") + " and draw an area, or press " + KBD("Print") + " to open Spectacle. Spectacle copies, saves, or annotates the picture, and records the screen or an area as a video. Screenshots are saved in the Pictures folder.",
         "Tekan " + KBD("Meta", "Shift", "S") + " dan lukis satu kawasan, atau tekan " + KBD("Print") + " untuk membuka Spectacle. Spectacle menyalin, menyimpan atau menganotasi gambar, dan merakam skrin atau satu kawasan sebagai video. Tangkapan skrin disimpan dalam folder Pictures.")
     + H2("clipboard", "Copy and paste, and the clipboard history", "Salin dan tampal, dan sejarah papan keratan")
     + P(KBD("Ctrl", "C") + " and " + KBD("Ctrl", "V") + " work as everywhere; in Konsole use " + KBD("Ctrl", "Shift", "C") + " and " + KBD("Ctrl", "Shift", "V") + ". " + KBD("Meta", "V") + " shows what you copied before, to paste it again. " + KBD("Meta", ".") + " opens the emoji.",
         KBD("Ctrl", "C") + " dan " + KBD("Ctrl", "V") + " berfungsi seperti biasa; dalam Konsole gunakan " + KBD("Ctrl", "Shift", "C") + " dan " + KBD("Ctrl", "Shift", "V") + ". " + KBD("Meta", "V") + " menunjukkan apa yang anda salin sebelum ini, untuk ditampal semula. " + KBD("Meta", ".") + " membuka emoji.")
     + H2("find-files", "Find a file", "Cari fail")
     + P("In Dolphin, press " + KBD("Ctrl", "F") + " and type a part of the name. To find files by the words inside them, turn on File Search in System Settings (it is off by default, so that it does not keep the disk busy). " + KBD("Meta", "S") + " also finds applications, settings, and files.",
         "Dalam Dolphin, tekan " + KBD("Ctrl", "F") + " dan taip sebahagian daripada nama. Untuk mencari fail mengikut perkataan di dalamnya, hidupkan File Search dalam System Settings (ia mati secara lalai, supaya cakera tidak sentiasa sibuk). " + KBD("Meta", "S") + " juga mencari aplikasi, tetapan dan fail.")
     + H2("archives", "Zip and unzip", "Zip dan nyahzip")
     + P("Right-click files in Dolphin &gt; Compress to make a .zip or .tar archive. Right-click an archive &gt; Extract to unpack it. Ark opens .zip, .rar, .7z, .tar, and more.",
         "Klik kanan fail dalam Dolphin &gt; Compress untuk membuat arkib .zip atau .tar. Klik kanan arkib &gt; Extract untuk membukanya. Ark membuka .zip, .rar, .7z, .tar dan banyak lagi.")
     + H2("default-apps", "Choose the application that opens a file", "Pilih aplikasi yang membuka fail")
     + P("Right-click the file &gt; Open With &gt; Other Application, choose the application, and tick that it is remembered for this kind of file. The default browser, email program, and file manager are in System Settings &gt; Default Applications.",
         "Klik kanan fail &gt; Open With &gt; Other Application, pilih aplikasi, dan tandakan supaya ia diingati untuk jenis fail ini. Pelayar, program e-mel dan pengurus fail lalai ada dalam System Settings &gt; Default Applications.")
     + H2("language", "Language, formats, and keyboard layouts", "Bahasa, format dan susun atur papan kekunci")
     + UL(("<strong>Language and formats</strong> (dates, numbers, currency): System Settings &gt; Region &amp; Language. Sign out and in again afterwards.", "<strong>Bahasa dan format</strong> (tarikh, nombor, mata wang): System Settings &gt; Region &amp; Language. Log keluar dan masuk semula selepas itu."),
          ("<strong>Another keyboard layout</strong>: System Settings &gt; Keyboard &gt; Layouts &gt; Add. Switch between them with " + KBD("Meta", "Alt", "K") + " or the layout icon in the system tray.", "<strong>Susun atur papan kekunci lain</strong>: System Settings &gt; Keyboard &gt; Layouts &gt; Add. Bertukar antaranya dengan " + KBD("Meta", "Alt", "K") + " atau ikon susun atur dalam dulang sistem."),
          ("<strong>Date and time</strong>: set from the internet by default. Change the time zone in System Settings &gt; Date &amp; Time.", "<strong>Tarikh dan masa</strong>: ditetapkan dari internet secara lalai. Ubah zon waktu dalam System Settings &gt; Date &amp; Time."))
     + H2("night", "Warmer colours at night", "Warna lebih hangat pada waktu malam")
     + P("Night Light makes the screen warmer in the evening, which is easier on the eyes. Search for <strong>Night Light</strong> in System Settings and choose when it is on.",
         "Night Light menjadikan skrin lebih hangat pada waktu petang, yang lebih selesa untuk mata. Cari <strong>Night Light</strong> dalam System Settings dan pilih bila ia hidup.")
     + H2("autostart", "Start a program when you log in", "Mulakan program apabila anda log masuk")
     + P("System Settings &gt; Autostart &gt; Add. To make the desktop ready sooner, turn programs off in " + A("system-health.html", "System Health") + " under Start with the desktop.",
         "System Settings &gt; Autostart &gt; Add. Untuk menjadikan desktop sedia lebih cepat, matikan program dalam " + A("system-health.html", "System Health") + " di bawah Start with the desktop.")
     + H2("usb", "Format a USB drive", "Format pemacu USB")
     + P("Open GNOME Disks, choose the USB drive on the left, then the menu (⋮) &gt; Format Disk, and create a partition with + . Choose exFAT for a drive that Windows and other computers can read too.",
         "Buka GNOME Disks, pilih pemacu USB di sebelah kiri, kemudian menu (⋮) &gt; Format Disk, dan cipta partisyen dengan + . Pilih exFAT untuk pemacu yang boleh dibaca oleh Windows dan komputer lain juga.")
     + NOTE("warn", "Formatting erases everything on the drive. Check the name and size of the drive before you confirm.",
            "Memformat memadam segala-galanya dalam pemacu. Semak nama dan saiz pemacu sebelum anda mengesahkan.")
     + H2("users", "Another account", "Akaun lain")
     + P("System Settings &gt; Users &gt; Add New. Give each person an own account: their files and settings stay apart. Choose Administrator only for people who may change the system.",
         "System Settings &gt; Users &gt; Add New. Berikan setiap orang akaun sendiri: fail dan tetapan mereka berasingan. Pilih Administrator hanya untuk orang yang boleh mengubah sistem."),
     "everyday how to screenshot screen recording spectacle clipboard copy paste emoji find files search zip unzip ark compress extract open with default applications language region formats keyboard layout date time night light autostart format usb exfat users account")

page("older-versions", "use", "Update from an earlier version", "Kemas kini dari versi terdahulu",
     "Bring a computer with an older version of Choutes Project to the newest one, without installing again.",
     "Bawa komputer dengan versi Choutes Project yang lebih lama ke versi terbaharu, tanpa memasang semula.",
     P("Choutes Project never needs to be installed again for a new version: every version arrives as an update. Your files, accounts, and applications stay.",
       "Choutes Project tidak perlu dipasang semula untuk versi baharu: setiap versi tiba sebagai kemas kini. Fail, akaun dan aplikasi anda kekal.")
     + H2("which", "Which version do I have?", "Versi mana yang saya ada?")
     + P("About This System shows your version, and so does this command in a terminal:",
         "About This System menunjukkan versi anda, begitu juga arahan ini dalam terminal:")
     + CODE("choutes version")
     + H2("how", "How to update", "Cara mengemas kini")
     + TABLE([("Your version", "Versi anda"), ("What to do", "Apa yang perlu dilakukan")], [
         [("2026.11.21", "2026.11.21"), ("Open Software &gt; Updates and choose Update All. Restart when asked.", "Buka Software &gt; Updates dan pilih Update All. Mulakan semula apabila diminta.")],
         [("2026.11.14", "2026.11.14"), ("Run the command below once in a terminal, then update in Software.", "Jalankan arahan di bawah sekali dalam terminal, kemudian kemas kini dalam Software.")],
     ])
     + CODE("sudo /usr/lib/choutes/system-update choutes choutes-release")
     + P("This moves the computer to the tested date of the packages, so that the update can be installed in one piece.",
         "Ini memindahkan komputer ke tarikh pakej yang telah diuji, supaya kemas kini boleh dipasang sekali gus.")
     + H2("before", "Before you update", "Sebelum anda mengemas kini")
     + UL(("Connect a laptop to power, and use a stable internet connection.", "Sambungkan komputer riba kepada kuasa, dan gunakan sambungan internet yang stabil."),
          ("Keep at least a few GB free on the system disk; " + A("cleaner.html", "Cleaner") + " frees space.", "Pastikan sekurang-kurangnya beberapa GB kosong pada cakera sistem; " + A("cleaner.html", "Cleaner") + " mengosongkan ruang."),
          ("A restore point is made by itself before the update, so you can go back with " + A("restore-points.html", "Restore Points") + ".", "Titik pemulihan dibuat sendiri sebelum kemas kini, jadi anda boleh kembali dengan " + A("restore-points.html", "Restore Points") + "."))
     + H2("after", "After the update", "Selepas kemas kini")
     + P("The new kernel is installed while the computer restarts. Afterwards the computer has everything of the new version: the new Software, Kernel Manager with other kernels, the Choutes Project boot menu, and the updates from packages.choutes.com. What is new is listed in the release notes on GitHub and on the " + A("https://blog.choutes.com", "News &amp; Updates", "Berita &amp; Kemas Kini") + " site.",
         "Kernel baharu dipasang semasa komputer dimulakan semula. Selepas itu komputer mempunyai segala-galanya daripada versi baharu: Software baharu, Kernel Manager dengan kernel lain, menu but Choutes Project, dan kemas kini dari packages.choutes.com. Apa yang baharu disenaraikan dalam nota keluaran di GitHub dan di laman " + A("https://blog.choutes.com", "News &amp; Updates", "Berita &amp; Kemas Kini") + ".")
     + NOTE("info", "When the update stops with a message, choose Copy Log in Software and paste it on the Choutes Project Discord server. An update that fails before it starts changes nothing.",
            "Apabila kemas kini berhenti dengan mesej, pilih Copy Log dalam Software dan tampalkannya di pelayan Discord Choutes Project. Kemas kini yang gagal sebelum ia bermula tidak mengubah apa-apa."),
     "update upgrade earlier older version 2026.11.14 2026.11.21 2026.11.28 new version release choutes-release system-update")

# --- System and hardware -----------------------------------------------------------------------
page("laptops", "system", "Laptops", "Komputer riba",
     "Battery, power, two graphics processors, the touchpad, and sleep.",
     "Bateri, kuasa, dua pemproses grafik, pad sentuh dan tidur.",
     H2("power", "Power profiles", "Profil kuasa")
     + P("Click the battery icon in the system tray and choose <strong>Power Save</strong>, <strong>Balanced</strong>, or <strong>Performance</strong>. Balanced is right for most of the time; Performance with the charger connected for games.",
         "Klik ikon bateri dalam dulang sistem dan pilih <strong>Power Save</strong>, <strong>Balanced</strong> atau <strong>Performance</strong>. Balanced sesuai untuk kebanyakan masa; Performance dengan pengecas disambungkan untuk permainan.")
     + P("The performance mode of " + A("welcome.html#performance", "Welcome") + " decides what happens while you play: <strong>Automatic</strong> gives games full power and saves power the rest of the time.",
         "Mod prestasi dalam " + A("welcome.html#performance", "Welcome") + " menentukan apa yang berlaku semasa anda bermain: <strong>Automatic</strong> memberi permainan kuasa penuh dan menjimatkan kuasa pada masa lain.")
     + H2("battery", "Battery health", "Kesihatan bateri")
     + P(A("system-health.html", "System Health") + " shows how much of its first capacity the battery still holds and how often it was charged. Below 80% the battery runs out noticeably sooner; below 60% a new battery helps. Battery and power settings, such as what happens when the lid is closed, are in System Settings &gt; Power Management.",
         A("system-health.html", "System Health") + " menunjukkan berapa banyak kapasiti asal yang masih dipegang bateri dan berapa kali ia dicas. Di bawah 80% bateri habis dengan lebih cepat; di bawah 60% bateri baharu membantu. Tetapan bateri dan kuasa, seperti apa yang berlaku apabila penutup ditutup, ada dalam System Settings &gt; Power Management.")
     + H2("graphics", "Two graphics processors", "Dua pemproses grafik")
     + P("The installer prepares laptops with two graphics processors. The integrated one runs the desktop to save power; Steam and applications that ask for it start on the dedicated one. For another program, right-click it in the application menu &gt; Run using dedicated graphics card, when the option is shown.",
         "Pemasang menyediakan komputer riba dengan dua pemproses grafik. Grafik bersepadu menjalankan desktop untuk menjimatkan kuasa; Steam dan aplikasi yang memintanya bermula pada grafik khusus. Untuk program lain, klik kanan dalam menu aplikasi &gt; Run using dedicated graphics card, apabila pilihan itu ditunjukkan.")
     + NOTE("warn", "NVIDIA graphics are not supported. On laptops with Intel or AMD graphics and an extra NVIDIA chip, Choutes Project uses the Intel or AMD graphics.",
            "Grafik NVIDIA tidak disokong. Pada komputer riba dengan grafik Intel atau AMD dan cip NVIDIA tambahan, Choutes Project menggunakan grafik Intel atau AMD.")
     + H2("touchpad", "Touchpad", "Pad sentuh")
     + P("Tap to click, the direction of scrolling, and gestures are in System Settings &gt; Touchpad. Swipe up with four fingers for the Overview and sideways to switch virtual desktops.",
         "Ketik untuk klik, arah tatal dan gerak isyarat ada dalam System Settings &gt; Touchpad. Leret ke atas dengan empat jari untuk Overview dan ke tepi untuk menukar desktop maya.")
     + H2("sleep", "Sleep", "Tidur")
     + P("Sleep is at the bottom of the application menu and in " + KBD("Ctrl", "Alt", "Del") + ". While an update is installed, Sleep, Restart, and Shut Down wait until it is done.",
         "Tidur ada di bahagian bawah menu aplikasi dan dalam " + KBD("Ctrl", "Alt", "Del") + ". Semasa kemas kini dipasang, Sleep, Restart dan Shut Down menunggu sehingga ia selesai.")
     + NOTE("tip", "Laptop does not wake up from sleep? Try the LTS kernel in " + A("kernel-manager.html", "Kernel Manager") + ", and tell me the model on the Discord server.",
            "Komputer riba tidak bangun dari tidur? Cuba kernel LTS dalam " + A("kernel-manager.html", "Kernel Manager") + ", dan beritahu saya modelnya di pelayan Discord."),
     "laptop notebook battery health power profile power save balanced performance lid sleep suspend touchpad gestures two graphics hybrid prime dedicated nvidia")

page("accessibility", "system", "Accessibility", "Kebolehcapaian",
     "Larger text, zoom, colours, and help for the keyboard and hearing.",
     "Teks lebih besar, zum, warna, dan bantuan untuk papan kekunci dan pendengaran.",
     P("KDE Plasma has many settings that make the computer easier to see, hear, and use. Most are in System Settings &gt; Accessibility; search System Settings for the others.",
       "KDE Plasma mempunyai banyak tetapan yang menjadikan komputer lebih mudah dilihat, didengar dan digunakan. Kebanyakannya ada dalam System Settings &gt; Accessibility; cari tetapan lain dalam System Settings.")
     + H2("see", "Seeing", "Penglihatan")
     + UL(("<strong>Everything larger</strong>: System Settings &gt; Display &amp; Monitor &gt; Scale, for example 125% or 150%.", "<strong>Semuanya lebih besar</strong>: System Settings &gt; Display &amp; Monitor &gt; Scale, contohnya 125% atau 150%."),
          ("<strong>Only the text larger</strong>: search for <strong>Fonts</strong> in System Settings and choose a larger size.", "<strong>Hanya teks lebih besar</strong>: cari <strong>Fonts</strong> dalam System Settings dan pilih saiz yang lebih besar."),
          ("<strong>Zoom</strong>: " + KBD("Meta", "=") + " and " + KBD("Meta", "-") + " zoom the screen in and out around the mouse pointer.", "<strong>Zum</strong>: " + KBD("Meta", "=") + " dan " + KBD("Meta", "-") + " mengezum skrin masuk dan keluar di sekitar penunjuk tetikus."),
          ("<strong>Light or dark</strong>: Choutes Light can be easier to read in bright rooms. See " + A("appearance.html", "Appearance", "Rupa") + ".", "<strong>Cerah atau gelap</strong>: Choutes Light mungkin lebih mudah dibaca dalam bilik yang terang. Lihat " + A("appearance.html", "Appearance", "Rupa") + "."),
          ("<strong>A larger pointer</strong>: search for <strong>Cursors</strong> in System Settings, then choose the size.", "<strong>Penunjuk lebih besar</strong>: cari <strong>Cursors</strong> dalam System Settings, kemudian pilih saiznya."),
          ("<strong>Colour blindness correction</strong>: in System Settings &gt; Accessibility.", "<strong>Pembetulan buta warna</strong>: dalam System Settings &gt; Accessibility."),
          ("The login screen has <strong>Larger text</strong> at the bottom right.", "Skrin log masuk mempunyai <strong>Larger text</strong> di bahagian bawah kanan."))
     + H2("keyboard", "Keyboard", "Papan kekunci")
     + UL(("<strong>Sticky keys</strong>: press " + KBD("Ctrl") + ", " + KBD("Alt") + ", or " + KBD("Shift") + " one after another instead of together (Accessibility &gt; Modifier Keys).", "<strong>Kekunci melekit</strong>: tekan " + KBD("Ctrl") + ", " + KBD("Alt") + " atau " + KBD("Shift") + " satu demi satu dan bukannya serentak (Accessibility &gt; Modifier Keys)."),
          ("<strong>Slow and bounce keys</strong>: keys react only when held a moment, or ignore quick repeats (Accessibility &gt; Keyboard Filters).", "<strong>Kekunci perlahan dan lantun</strong>: kekunci hanya bertindak balas apabila ditekan seketika, atau mengabaikan tekanan berulang yang pantas (Accessibility &gt; Keyboard Filters)."))
     + H2("hear", "Hearing", "Pendengaran")
     + P("A visible bell flashes the screen instead of a sound (Accessibility &gt; Bell). Sound devices and their volume are in System Settings &gt; Sound.",
         "Loceng visual mengelipkan skrin dan bukannya berbunyi (Accessibility &gt; Bell). Peranti bunyi dan kelantangannya ada dalam System Settings &gt; Sound.")
     + H2("motion", "Less motion", "Kurang pergerakan")
     + P("Shorter animations make the desktop calmer and feel faster: turn them on in " + A("system-health.html#faster", "System Health") + ", or search for <strong>Animation speed</strong> in System Settings.",
         "Animasi yang lebih pendek menjadikan desktop lebih tenang dan terasa lebih pantas: hidupkannya dalam " + A("system-health.html#faster", "System Health") + ", atau cari <strong>Animation speed</strong> dalam System Settings."),
     "accessibility a11y larger text scale font size zoom magnifier contrast cursor size pointer colour blindness sticky keys slow keys bounce keys bell animations")

# --- Help --------------------------------------------------------------------------------------
page("logs-and-reports", "help", "Logs and reports", "Log dan laporan",
     "Where Choutes Project writes what happened, and how to send it so that a problem is solved quickly.",
     "Di mana Choutes Project menulis apa yang berlaku, dan cara menghantarnya supaya masalah diselesaikan dengan cepat.",
     P("A report shows the helpers what your computer did, so that they do not have to guess. Nothing on this page is sent anywhere by itself: you decide what you share.",
       "Laporan menunjukkan kepada pembantu apa yang dilakukan oleh komputer anda, supaya mereka tidak perlu meneka. Tiada apa-apa di halaman ini dihantar ke mana-mana dengan sendiri: anda yang menentukan apa yang dikongsi.")
     + H2("quick", "The quickest reports", "Laporan paling pantas")
     + TABLE([("Report", "Laporan"), ("How", "Cara")], [
         [("The whole computer", "Seluruh komputer"), ("Run <code>choutes-diag</code> in a terminal. It shows the system, memory, services, boot settings, and graphics, and saves it as <code>choutes-diag.txt</code> in your home folder.", "Jalankan <code>choutes-diag</code> dalam terminal. Ia menunjukkan sistem, memori, perkhidmatan, tetapan but dan grafik, dan menyimpannya sebagai <code>choutes-diag.txt</code> dalam folder home anda.")],
         [("A check-up in plain words", "Pemeriksaan dalam bahasa mudah"), ("System Health &gt; <strong>Copy report</strong>.", "System Health &gt; <strong>Copy report</strong>.")],
         [("A failed update", "Kemas kini yang gagal"), ("Software &gt; <strong>Copy Log</strong>.", "Software &gt; <strong>Copy Log</strong>.")],
         [("A Windows program that stops", "Program Windows yang berhenti"), ("Windows App Support &gt; <strong>Show the log</strong>.", "Windows App Support &gt; <strong>Show the log</strong>.")],
         [("A failed kernel switch", "Pertukaran kernel yang gagal"), ("Kernel Manager &gt; <strong>Copy the log</strong>.", "Kernel Manager &gt; <strong>Copy the log</strong>.")],
         [("A failed installation", "Pemasangan yang gagal"), ("<code>installation.log</code> in the home folder of the live system (copy it to another USB drive).", "<code>installation.log</code> dalam folder home sistem langsung (salin ke pemacu USB lain).")],
     ])
     + H2("crash", "After a crash", "Selepas ranap")
     + P("When the computer stopped because of a system error and restarted by itself, a notification tells you after you log in: <strong>Choutes Project restarted after a problem</strong>. <strong>Save the Report</strong> saves the report of the error as a text file in your home folder, to attach to a question; <strong>Get Help</strong> opens this Help Center.",
         "Apabila komputer berhenti kerana ralat sistem dan dimulakan semula dengan sendiri, pemberitahuan memberitahu anda selepas anda log masuk: <strong>Choutes Project restarted after a problem</strong>. <strong>Save the Report</strong> menyimpan laporan ralat sebagai fail teks dalam folder home anda, untuk dilampirkan pada soalan; <strong>Get Help</strong> membuka Pusat Bantuan ini.")
     + P("Programs that stopped in the last 7 days are listed in System Health, with <strong>Copy details</strong>.",
         "Program yang berhenti dalam 7 hari lalu disenaraikan dalam System Health, dengan <strong>Copy details</strong>.")
     + H2("journal", "The system log", "Log sistem")
     + P("Everything the system says is in the journal. These commands show the useful parts:",
         "Segala yang dikatakan sistem ada dalam journal. Arahan ini menunjukkan bahagian yang berguna:")
     + CODE("journalctl -b -p 3            # the errors since this start\njournalctl -b -1 -p 3         # the errors of the start before (after a freeze)\njournalctl -b -f              # what happens now (Ctrl+C stops it)\nsystemctl --failed            # services that stopped with an error")
     + H2("files", "Log files", "Fail log")
     + TABLE([("File", "Fail"), ("What is in it", "Apa yang ada di dalamnya")], [
         [("<code>/var/log/pacman.log</code>", "<code>/var/log/pacman.log</code>"), ("Every package that was installed, updated, or removed. Software shows the same as Update history.", "Setiap pakej yang dipasang, dikemas kini atau dibuang. Software menunjukkan perkara yang sama sebagai Update history.")],
         [("<code>/var/log/choutes-warnings.log</code>", "<code>/var/log/choutes-warnings.log</code>"), ("Every time the protection of Choutes Project stopped or asked about a change (for example <code>pacman -Syu</code>).", "Setiap kali perlindungan Choutes Project menghentikan atau bertanya tentang sesuatu perubahan (contohnya <code>pacman -Syu</code>).")],
         [("<code>~/.local/state/choutes/windows-apps.log</code>", "<code>~/.local/state/choutes/windows-apps.log</code>"), ("What Wine said when Windows programs ran.", "Apa yang dikatakan Wine semasa program Windows berjalan.")],
     ])
     + NOTE("warn", "Logs can contain the names of your files, networks, and devices. Read a log before you post it in a public channel, and never post passwords or keys.",
            "Log boleh mengandungi nama fail, rangkaian dan peranti anda. Baca log sebelum anda menyiarkannya dalam saluran awam, dan jangan sekali-kali menyiarkan kata laluan atau kunci.")
     + P("Where to send a report: " + A("get-help.html", "Get help", "Dapatkan bantuan") + ".",
         "Di mana hendak menghantar laporan: " + A("get-help.html", "Get help", "Dapatkan bantuan") + "."),
     "logs report choutes-diag diagnostics crash report pstore kernel panic journalctl journal errors failed services pacman.log warnings log wine log copy log installation.log")

# --- Privacy and the project -------------------------------------------------------------------
page("privacy-and-security", "more", "Privacy and security", "Privasi dan keselamatan",
     "What Choutes Project sends (nothing about you), and what keeps your computer safe.",
     "Apa yang dihantar oleh Choutes Project (tiada apa-apa tentang anda), dan apa yang memastikan komputer anda selamat.",
     H2("privacy", "No telemetry", "Tiada telemetri")
     + P("Choutes Project collects no data about you and has no telemetry. The connections it makes are only the ones needed for its work:",
         "Choutes Project tidak mengumpul data tentang anda dan tidak mempunyai telemetri. Sambungan yang dibuatnya hanyalah yang diperlukan untuk kerjanya:")
     + UL(("<strong>Software</strong>: the package servers (packages.choutes.com, with the Arch Linux Archive and GitHub as the fallback), Flathub, and the AUR, to find applications and updates.", "<strong>Software</strong>: pelayan pakej (packages.choutes.com, dengan Arch Linux Archive dan GitHub sebagai sandaran), Flathub dan AUR, untuk mencari aplikasi dan kemas kini."),
          ("<strong>Ratings and reviews</strong> of Flatpak applications come from the Open Desktop Ratings Service, the service of GNOME Software and KDE Discover. Nothing about your computer is sent: a new random number is used for every request.", "<strong>Penilaian dan ulasan</strong> aplikasi Flatpak datang dari Open Desktop Ratings Service, perkhidmatan GNOME Software dan KDE Discover. Tiada apa-apa tentang komputer anda dihantar: nombor rawak baharu digunakan untuk setiap permintaan."),
          ("<strong>System Health, crash reports, and logs</strong> stay on your computer. You decide what you copy and share.", "<strong>System Health, laporan ranap dan log</strong> kekal pada komputer anda. Anda yang menentukan apa yang disalin dan dikongsi."),
          ("<strong>Game Center and Discord</strong> talk only on your computer.", "<strong>Game Center dan Discord</strong> berhubung hanya pada komputer anda."))
     + H2("protection", "What protects the computer", "Apa yang melindungi komputer")
     + TABLE([("Protection", "Perlindungan"), ("What it does", "Apa yang dilakukannya")], [
         [("Signed packages", "Pakej bertandatangan"), ("pacman checks the signature of every package before it is installed.", "pacman menyemak tandatangan setiap pakej sebelum ia dipasang.")],
         [("Updates", "Kemas kini"), ("Security fixes of the kernel and the system packages arrive with the updates of Choutes Project.", "Pembaikan keselamatan kernel dan pakej sistem tiba bersama kemas kini Choutes Project.")],
         [("Firewall", "Tembok api"), ("firewalld blocks connections from outside that nothing asked for. See " + A("hardware.html", "Network", "Rangkaian") + ".", "firewalld menyekat sambungan dari luar yang tidak diminta. Lihat " + A("hardware.html", "Network", "Rangkaian") + ".")],
         [("Administrator password", "Kata laluan pentadbir"), ("The root account is locked; system changes ask for the password of an administrator (sudo).", "Akaun root dikunci; perubahan sistem meminta kata laluan pentadbir (sudo).")],
         [("Flatpak permissions", "Kebenaran Flatpak"), ("Flatpak applications see only what they are allowed to; Flatseal shows and changes it.", "Aplikasi Flatpak hanya melihat apa yang dibenarkan; Flatseal menunjukkan dan mengubahnya.")],
         [("AUR warning", "Amaran AUR"), ("Software warns before an AUR package that is new, used by few people, or has no maintainer.", "Software memberi amaran sebelum pakej AUR yang baharu, digunakan oleh sedikit orang, atau tiada penyelenggara.")],
         [("Restore points", "Titik pemulihan"), ("A snapshot before every change of packages, so a bad change can be undone.", "Snapshot sebelum setiap perubahan pakej, jadi perubahan buruk boleh dibatalkan.")],
         [("Disk encryption", "Penyulitan cakera"), ("Choose Encrypt system in the installer: without the passphrase, nobody can read the disk, also when the computer is stolen.", "Pilih Encrypt system dalam pemasang: tanpa frasa laluan, tiada sesiapa boleh membaca cakera, walaupun komputer dicuri.")],
     ])
     + H2("habits", "Good habits", "Tabiat yang baik")
     + UL(("Install updates soon; System Health reminds you after 30 days.", "Pasang kemas kini dengan segera; System Health mengingatkan anda selepas 30 hari."),
          ("Install applications from Software, not from random websites. Prefer Flathub; use the AUR only for packages you trust.", "Pasang aplikasi dari Software, bukan dari laman web sembarangan. Utamakan Flathub; gunakan AUR hanya untuk pakej yang anda percayai."),
          ("Never paste commands from strangers into a terminal, especially with <code>sudo</code> or <code>curl … | sh</code>.", "Jangan sekali-kali menampal arahan daripada orang yang tidak dikenali ke dalam terminal, terutamanya dengan <code>sudo</code> atau <code>curl … | sh</code>."),
          ("Never give your password or a recovery key to anyone, also not to helpers on Discord.", "Jangan sekali-kali memberikan kata laluan atau kunci pemulihan anda kepada sesiapa, termasuk pembantu di Discord."),
          ("Keep a backup of important files on another drive: snapshots are not a backup.", "Simpan sandaran fail penting pada pemacu lain: snapshot bukan sandaran."))
     + NOTE("info", "Secure Boot is not supported: turn it off before you install. Found a security problem? Report it privately, as described in the security policy (see " + A("get-help.html", "Get help", "Dapatkan bantuan") + ").",
            "Secure Boot tidak disokong: matikannya sebelum memasang. Menemui masalah keselamatan? Laporkannya secara peribadi, seperti yang diterangkan dalam dasar keselamatan (lihat " + A("get-help.html", "Get help", "Dapatkan bantuan") + ")."),
     "privacy telemetry data tracking security firewall firewalld signature signed packages sudo root flatpak permissions aur warning encryption luks secure boot backup reviews odrs")

page("repo-mirror", "more", "Where the packages come from", "Dari mana pakej datang",
     "packages.choutes.com, the tested date of the Arch Linux packages, and the fallbacks that keep updates working.",
     "packages.choutes.com, tarikh pakej Arch Linux yang telah diuji, dan sandaran yang memastikan kemas kini berfungsi.",
     P("Every installation and every update of Choutes Project gets its packages from one place: <strong>" + A("https://packages.choutes.com", "packages.choutes.com") + "</strong>, the mirror of Choutes Project.",
       "Setiap pemasangan dan setiap kemas kini Choutes Project mendapatkan pakejnya dari satu tempat: <strong>" + A("https://packages.choutes.com", "packages.choutes.com") + "</strong>, cermin Choutes Project.")
     + H2("what", "What is on it", "Apa yang ada di dalamnya")
     + UL(("The Choutes Project packages (themes, tools, settings, kernels), signed with the key of the project.", "Pakej Choutes Project (tema, alat, tetapan, kernel), ditandatangani dengan kunci projek."),
          ("The Arch Linux packages (core, extra, multilib) of the tested date.", "Pakej Arch Linux (core, extra, multilib) bagi tarikh yang telah diuji."))
     + H2("date", "One tested date", "Satu tarikh yang diuji")
     + P("The Arch Linux packages of Choutes Project come from one date that was tested with the Choutes Project desktop; for 2026.11.28 it is 15 November 2026. A new version of Choutes Project moves that date for all packages together, after testing. This keeps the system stable: an update is always a complete, tested set, never a mix.",
         "Pakej Arch Linux bagi Choutes Project datang dari satu tarikh yang telah diuji dengan desktop Choutes Project; bagi 2026.11.28 ia ialah 15 November 2026. Versi Choutes Project baharu memindahkan tarikh itu untuk semua pakej sekali gus, selepas diuji. Ini memastikan sistem stabil: kemas kini sentiasa satu set lengkap yang telah diuji, tidak pernah bercampur.")
     + H2("fallback", "When the mirror cannot be reached", "Apabila cermin tidak dapat dicapai")
     + P("GitHub (for the Choutes Project packages) and the Arch Linux Archive (for the Arch Linux packages) stay as the fallback, so an update always finds its files. You do not choose a server: this is set up by the installer.",
         "GitHub (untuk pakej Choutes Project) dan Arch Linux Archive (untuk pakej Arch Linux) kekal sebagai sandaran, jadi kemas kini sentiasa menemui failnya. Anda tidak perlu memilih pelayan: ini disediakan oleh pemasang.")
     + H2("browse", "Browse the packages", "Lihat pakej")
     + P(A("https://packages.choutes.com", "packages.choutes.com") + " lists every package and every file in a web browser, with search and download. The earlier address repo.choutes.com leads there too.",
         A("https://packages.choutes.com", "packages.choutes.com") + " menyenaraikan setiap pakej dan setiap fail dalam pelayar web, dengan carian dan muat turun. Alamat lama repo.choutes.com juga membawa ke sana.")
     + NOTE("info", "Applications from Flathub and AUR packages do not come from the mirror: Flathub delivers its applications itself, and AUR packages are built on your computer.",
            "Aplikasi dari Flathub dan pakej AUR tidak datang dari cermin: Flathub menghantar aplikasinya sendiri, dan pakej AUR dibina pada komputer anda."),
     "packages.choutes.com mirror repository packages server arch linux archive github fallback tested date snapshot stable repo.choutes.com signed")

page("news-site", "more", "News & Updates and your account", "Berita & Kemas Kini dan akaun anda",
     "blog.choutes.com: the news of Choutes Project, comments, accounts, and what is kept about you.",
     "blog.choutes.com: berita Choutes Project, komen, akaun, dan apa yang disimpan tentang anda.",
     P(A("https://blog.choutes.com", "blog.choutes.com") + " has the news of Choutes Project: new versions, fixes, and plans. The newest posts are also on the home page of choutes.com.",
       A("https://blog.choutes.com", "blog.choutes.com") + " mempunyai berita Choutes Project: versi baharu, pembaikan dan rancangan. Siaran terbaharu juga ada di halaman utama choutes.com.")
     + H2("without", "Without an account", "Tanpa akaun")
     + P("Everyone can read the posts and the comments, translate a comment, and like or dislike a post or a comment. One connection likes or dislikes once: clearing the cookies does not give a second like.",
         "Semua orang boleh membaca siaran dan komen, menterjemah komen, serta suka atau tidak suka siaran atau komen. Satu sambungan hanya boleh suka atau tidak suka sekali: memadam kuki tidak memberi suka kedua.")
     + H2("account", "With an account", "Dengan akaun")
     + STEPS(("Create the account", "Cipta akaun", "Choose a username and a password of at least 10 characters; an e-mail address is optional. Passwords that are known from leaks are refused. Tick that you agree to the " + A("https://choutes.com/terms.html#news", "Terms of Use") + " and the " + A("https://choutes.com/privacy.html#news", "Privacy Policy") + ", and that you are at least 13 years old. A short check (captcha) keeps robots out. One connection can make one account in 3 weeks.",
              "Pilih nama pengguna dan kata laluan sekurang-kurangnya 10 aksara; alamat e-mel adalah pilihan. Kata laluan yang diketahui daripada kebocoran ditolak. Tandakan bahawa anda bersetuju dengan " + A("https://choutes.com/terms.html#news", "Terma Penggunaan") + " dan " + A("https://choutes.com/privacy.html#news", "Dasar Privasi") + ", dan bahawa anda berumur sekurang-kurangnya 13 tahun. Semakan ringkas (captcha) menghalang robot. Satu sambungan boleh membuat satu akaun dalam 3 minggu."),
             ("Keep the recovery key", "Simpan kunci pemulihan", "After you sign up, a recovery key is shown once. Save it: with it you can set a new password when you forget yours. No mail is ever sent, also not to your e-mail address, so the key is the only way.",
              "Selepas anda mendaftar, kunci pemulihan ditunjukkan sekali. Simpannya: dengannya anda boleh menetapkan kata laluan baharu apabila terlupa. Tiada mel dihantar, termasuk ke alamat e-mel anda, jadi kunci itu satu-satunya cara."),
             ("Sign in", "Log masuk", "Sign in with your username or with your e-mail address, if you gave one.",
              "Log masuk dengan nama pengguna atau alamat e-mel anda, jika anda memberikannya."),
             ("Make it yours", "Jadikannya milik anda", "Add a name, a picture (PNG, JPEG, or WebP, at most 500 KB), a short bio, and, if you like, your gender. Without a picture, your account has a colour of its own. Others see them on your profile.",
              "Tambah nama, gambar (PNG, JPEG atau WebP, paling besar 500 KB), bio ringkas dan, jika mahu, jantina anda. Tanpa gambar, akaun anda mempunyai warnanya sendiri. Orang lain melihatnya pada profil anda."))
     + H2("comments", "Comments", "Komen")
     + UL(("Comment on a post, or reply to a comment. Replies of the maintainer are marked as Choutes Project.", "Komen pada siaran, atau balas komen. Balasan penyelenggara ditandakan sebagai Choutes Project."),
          ("Sort the comments by Newest or Top. Every comment shows the flag of the country it was written from.", "Susun komen mengikut Newest atau Top. Setiap komen menunjukkan bendera negara tempat ia ditulis."),
          ("<strong>Translate</strong> under a comment shows it in your language (English, Malay, or Chinese).", "<strong>Translate</strong> di bawah komen menunjukkannya dalam bahasa anda (Inggeris, Melayu atau Cina)."),
          ("Click a name to see that person's profile.", "Klik nama untuk melihat profil orang itu."),
          ("<strong>Report</strong> a comment that is rude, spam, or harmful; it is looked at by the maintainer.", "<strong>Report</strong> komen yang kasar, spam atau berbahaya; ia akan diperiksa oleh penyelenggara."),
          ("Not allowed: rude words, links (except to Choutes Project, GitHub, Arch Linux, KDE, and Flathub), phone numbers, promotion, gambling, scams, adult content, nonsense, and the same comment again and again. Accounts that keep trying cannot comment for a while. The full rules are in the " + A("https://choutes.com/terms.html#news", "Terms of Use") + ".",
           "Tidak dibenarkan: perkataan kasar, pautan (kecuali ke Choutes Project, GitHub, Arch Linux, KDE dan Flathub), nombor telefon, promosi, perjudian, penipuan, kandungan lucah, ulasan mengarut, dan ulasan yang sama berulang kali. Akaun yang terus mencuba tidak boleh mengulas untuk satu tempoh. Peraturan penuh ada dalam " + A("https://choutes.com/terms.html#news", "Terma Penggunaan") + "."))
     + H2("kept", "What is kept", "Apa yang disimpan")
     + UL(("An account that is not used for <strong>30 days</strong> is deleted by itself, with its picture. Its comments stay, shown as from a deleted account.", "Akaun yang tidak digunakan selama <strong>30 hari</strong> dipadam dengan sendiri, bersama gambarnya. Komennya kekal, ditunjukkan sebagai daripada akaun yang dipadam."),
          ("Your e-mail address only if you gave one; it is never shown and no mail is sent to it. The IP address and country of the connection are kept with the account; only the maintainer sees the IP address, to stop spam and misuse. Passwords are stored only as a salted hash.",
           "Alamat e-mel anda hanya jika anda memberikannya; ia tidak pernah ditunjukkan dan tiada mel dihantar kepadanya. Alamat IP dan negara sambungan disimpan bersama akaun; hanya penyelenggara melihat alamat IP, untuk menghalang spam dan salah guna. Kata laluan hanya disimpan sebagai hash bergaram."),
          ("Cookies only keep you signed in and remember your likes and dislikes; there are no advertising or tracking cookies.", "Kuki hanya memastikan anda kekal log masuk dan mengingati suka dan tidak suka anda; tiada kuki pengiklanan atau penjejakan."))
     + P("All details are in the " + A("https://choutes.com/privacy.html", "Privacy Policy", "Dasar Privasi") + " and the " + A("https://choutes.com/cookies.html", "Cookie Policy", "Dasar Kuki") + ".",
         "Semua butiran ada dalam " + A("https://choutes.com/privacy.html", "Privacy Policy", "Dasar Privasi") + " dan " + A("https://choutes.com/cookies.html", "Cookie Policy", "Dasar Kuki") + "."),
     "blog news updates account sign up register login e-mail email password recovery key profile bio gender picture avatar comments reply translate country flag report like dislike 30 days deleted privacy cookie captcha")

page("glossary", "more", "Glossary", "Glosari",
     "The words of Linux and Choutes Project, in plain words.",
     "Perkataan Linux dan Choutes Project, dalam bahasa mudah.",
     TABLE([("Word", "Perkataan"), ("Meaning", "Maksud")], [
         [("Arch Linux", "Arch Linux"), ("The Linux system that Choutes Project is based on, and the source of most of its packages.", "Sistem Linux yang menjadi asas Choutes Project, dan sumber kebanyakan pakejnya.")],
         [("AUR", "AUR"), ("The Arch User Repository: recipes by the community, built on your computer. Not checked by Arch Linux or Choutes Project.", "Arch User Repository: resipi oleh komuniti, dibina pada komputer anda. Tidak disemak oleh Arch Linux atau Choutes Project.")],
         [("Boot loader", "Pemuat but"), ("The program that starts first and starts the system: GRUB or systemd-boot. It shows the boot menu.", "Program yang bermula dahulu dan memulakan sistem: GRUB atau systemd-boot. Ia menunjukkan menu but.")],
         [("Btrfs", "Btrfs"), ("The file system of Choutes Project. It makes snapshots and compresses files.", "Sistem fail Choutes Project. Ia membuat snapshot dan memampatkan fail.")],
         [("Firmware (UEFI, BIOS)", "Perisian tegar (UEFI, BIOS)"), ("The settings of the computer itself, before any system starts; opened with a key such as F2 or Del at power on.", "Tetapan komputer itu sendiri, sebelum mana-mana sistem bermula; dibuka dengan kekunci seperti F2 atau Del semasa dihidupkan.")],
         [("Flatpak, Flathub", "Flatpak, Flathub"), ("Applications in their own box, kept apart from the system; Flathub is where they come from.", "Aplikasi dalam kotak tersendiri, berasingan daripada sistem; Flathub ialah sumbernya.")],
         [("GameMode", "GameMode"), ("Gives a game priority and full processor power while it runs.", "Memberi permainan keutamaan dan kuasa pemproses penuh semasa ia berjalan.")],
         [("Kernel", "Kernel"), ("The heart of the system, between the programs and the hardware.", "Nadi sistem, di antara program dan perkakasan.")],
         [("KDE Plasma", "KDE Plasma"), ("The desktop of Choutes Project: panel, windows, and System Settings.", "Desktop Choutes Project: panel, tetingkap dan System Settings.")],
         [("LTS", "LTS"), ("Long-term support: a version that changes less often and gets fixes for a long time.", "Sokongan jangka panjang: versi yang kurang kerap berubah dan mendapat pembaikan untuk tempoh yang lama.")],
         [("MangoHud", "MangoHud"), ("The performance overlay: frame rate and more in the corner of a game.", "Tindanan prestasi: kadar bingkai dan lain-lain di sudut permainan.")],
         [("Package", "Pakej"), ("A program or a part of the system in one file, ready to be installed.", "Program atau bahagian sistem dalam satu fail, sedia untuk dipasang.")],
         [("pacman, paru", "pacman, paru"), ("The package manager of Arch Linux, and the helper for the AUR. Software uses them for you.", "Pengurus pakej Arch Linux, dan pembantu untuk AUR. Software menggunakannya untuk anda.")],
         [("Proton, Wine", "Proton, Wine"), ("Make Windows games (Proton) and programs (Wine) run on Linux.", "Menjalankan permainan (Proton) dan program (Wine) Windows di Linux.")],
         [("Restore point, snapshot", "Titik pemulihan, snapshot"), ("The state of the system files at one moment, to go back to.", "Keadaan fail sistem pada satu masa, untuk kembali kepadanya.")],
         [("Root, sudo", "Root, sudo"), ("The administrator. <code>sudo</code> runs one command as administrator after your password.", "Pentadbir. <code>sudo</code> menjalankan satu arahan sebagai pentadbir selepas kata laluan anda.")],
         [("Secure Boot", "Secure Boot"), ("A firmware setting that starts only signed systems. Turn it off for Choutes Project.", "Tetapan perisian tegar yang hanya memulakan sistem bertandatangan. Matikannya untuk Choutes Project.")],
         [("Terminal", "Terminal"), ("A window for typing commands (Konsole).", "Tetingkap untuk menaip arahan (Konsole).")],
         [("Wayland", "Wayland"), ("The modern way the desktop draws on the screen; the default session of Choutes Project.", "Cara moden desktop melukis pada skrin; sesi lalai Choutes Project.")],
         [("x86-64-v3", "x86-64-v3"), ("Newer processors (Intel Core 4th generation, AMD Ryzen, and newer) that can run the Choutes Project kernel.", "Pemproses lebih baharu (Intel Core generasi ke-4, AMD Ryzen dan lebih baharu) yang boleh menjalankan kernel Choutes Project.")],
         [("zram", "zram"), ("Compressed memory used as swap, instead of a swap file on the disk.", "Memori termampat yang digunakan sebagai swap, dan bukannya fail swap pada cakera.")],
     ]),
     "glossary words terms meaning arch aur boot loader btrfs firmware uefi bios flatpak flathub gamemode kernel kde plasma lts mangohud package pacman paru proton wine snapshot root sudo secure boot terminal wayland x86-64-v3 zram")

# --- Additions to the pages of parts 1 to 4 ------------------------------------------------------
extra("software",
      H2("design", "The new Software", "Software baharu")
      + UL(("<strong>The places on the left</strong> (Discover, the categories, Installed, Updates): hide them with the button at the top to give the applications more room.", "<strong>Tempat di sebelah kiri</strong> (Discover, kategori, Installed, Updates): sembunyikannya dengan butang di atas untuk memberi lebih ruang kepada aplikasi."),
           ("<strong>Large pictures of the picks</strong> and wide tiles with <strong>Get</strong> or <strong>Open</strong>.", "<strong>Gambar besar aplikasi pilihan</strong> dan jubin lebar dengan <strong>Get</strong> atau <strong>Open</strong>."),
           ("<strong>A large card for every application</strong>: screenshots, the developer, the size, the source, and <strong>ratings and reviews</strong> of Flatpak applications (from the Open Desktop Ratings Service; nothing about your computer is sent).", "<strong>Kad besar untuk setiap aplikasi</strong>: tangkapan skrin, pembangun, saiz, sumber, dan <strong>penilaian serta ulasan</strong> aplikasi Flatpak (dari Open Desktop Ratings Service; tiada apa-apa tentang komputer anda dihantar)."),
           ("<strong>Categories that are never empty</strong>: the list of Flathub applications is downloaded by itself.", "<strong>Kategori yang tidak pernah kosong</strong>: senarai aplikasi Flathub dimuat turun dengan sendiri."),
           ("<strong>Several at once</strong>: choose more applications while one installs; they wait in a queue (<strong>Remove from queue</strong> takes one out).", "<strong>Beberapa sekali gus</strong>: pilih lebih banyak aplikasi semasa satu sedang dipasang; ia menunggu dalam baris gilir (<strong>Remove from queue</strong> mengeluarkan satu)."))
      + H2("aur-warning", "The AUR warning", "Amaran AUR")
      + P("Before an AUR package that is new, used by few people, or has no maintainer, Software asks first: harmful packages have appeared in the AUR this way. Read about the application and its publisher on their official page, and install it only if you trust them. A package that many people have used for a long time and that has a maintainer is installed without this question.",
          "Sebelum pakej AUR yang baharu, digunakan oleh sedikit orang, atau tiada penyelenggara, Software bertanya dahulu: pakej berbahaya pernah muncul dalam AUR dengan cara ini. Baca tentang aplikasi dan penerbitnya di laman rasminya, dan pasang hanya jika anda mempercayai mereka. Pakej yang telah digunakan ramai orang untuk masa yang lama dan mempunyai penyelenggara dipasang tanpa soalan ini.")
      + P("From the terminal, use " + A("choutes-command.html", "the choutes command", "arahan choutes") + ".",
          "Dari terminal, gunakan " + A("choutes-command.html", "the choutes command", "arahan choutes") + "."))

extra("updates",
      H2("pause", "Pause updates", "Jeda kemas kini")
      + P("No updates and no update notifications for a while, for example during a trip or before an exam: Software &gt; Updates &gt; <strong>Pause updates</strong>, for 1 week, 2 weeks, 3 weeks, or 1 month. Then updates come back by themselves; <strong>Resume updates</strong> ends the pause earlier.",
          "Tiada kemas kini dan tiada pemberitahuan kemas kini untuk seketika, contohnya semasa perjalanan atau sebelum peperiksaan: Software &gt; Updates &gt; <strong>Pause updates</strong>, selama 1 minggu, 2 minggu, 3 minggu atau 1 bulan. Kemudian kemas kini kembali dengan sendiri; <strong>Resume updates</strong> menamatkan jeda lebih awal.")
      + NOTE("warn", "Fixes for security problems wait too, so do not pause for longer than you need.",
             "Pembaikan masalah keselamatan juga menunggu, jadi jangan jeda lebih lama daripada yang perlu.")
      + H2("history", "Update history", "Sejarah kemas kini")
      + P("<strong>Update history</strong> in Software lists what was installed, updated, and removed on this computer, newest first.",
          "<strong>Update history</strong> dalam Software menyenaraikan apa yang dipasang, dikemas kini dan dibuang pada komputer ini, yang terbaharu dahulu.")
      + P("Coming from an older version? See " + A("older-versions.html", "Update from an earlier version", "Kemas kini dari versi terdahulu") + ".",
          "Datang dari versi yang lebih lama? Lihat " + A("older-versions.html", "Update from an earlier version", "Kemas kini dari versi terdahulu") + "."))

extra("terminal",
      NOTE("tip", "Easier: the " + A("choutes-command.html", "choutes command", "arahan choutes") + " does updates, installations, removals, and cleaning the safe way of Software, for example <code>choutes update</code> or <code>choutes install org.gimp.GIMP</code>.",
           "Lebih mudah: " + A("choutes-command.html", "arahan choutes", "arahan choutes") + " melakukan kemas kini, pemasangan, pembuangan dan pembersihan dengan cara selamat Software, contohnya <code>choutes update</code> atau <code>choutes install org.gimp.GIMP</code>."))

extra("snapshots",
      P("More about going back with Restore Points: " + A("restore-points.html", "Restore Points") + ".",
        "Lebih lanjut tentang kembali dengan Restore Points: " + A("restore-points.html", "Restore Points") + "."))

extra("gaming",
      P("Your games, launchers, Proton versions, the performance overlay, and Discord activity in one window: " + A("game-center.html", "Game Center") + ". Windows programs: " + A("windows-apps.html", "Windows programs", "Program Windows") + ".",
        "Permainan, pelancar, versi Proton, tindanan prestasi dan aktiviti Discord anda dalam satu tetingkap: " + A("game-center.html", "Game Center") + ". Program Windows: " + A("windows-apps.html", "Windows programs", "Program Windows") + "."))

extra("kernels-and-boot",
      P("Switching kernels and adding others: " + A("kernel-manager.html", "Kernel Manager") + ".",
        "Menukar kernel dan menambah yang lain: " + A("kernel-manager.html", "Kernel Manager") + "."))

extra("desktop",
      P("All shortcuts, and how to switch to the original ones of KDE: " + A("keyboard-shortcuts.html", "Keyboard shortcuts", "Pintasan papan kekunci") + ". Quick answers for everyday things: " + A("everyday-tasks.html", "Everyday tasks", "Tugasan harian") + ".",
        "Semua pintasan, dan cara bertukar kepada pintasan asal KDE: " + A("keyboard-shortcuts.html", "Keyboard shortcuts", "Pintasan papan kekunci") + ". Jawapan pantas untuk perkara harian: " + A("everyday-tasks.html", "Everyday tasks", "Tugasan harian") + "."))

extra("troubleshooting",
      P("Before you ask: " + A("system-health.html", "System Health") + " often names the problem, and " + A("logs-and-reports.html", "Logs and reports", "Log dan laporan") + " shows what to send.",
        "Sebelum anda bertanya: " + A("system-health.html", "System Health") + " selalunya menamakan masalah itu, dan " + A("logs-and-reports.html", "Logs and reports", "Log dan laporan") + " menunjukkan apa yang perlu dihantar."))
