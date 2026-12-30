# ChoutesOS wiki, part 3: System and hardware. Executed by wiki.py.

page("drivers", "system", "Drivers", "Drivers",
     "Find and install the drivers your computer needs, safely.",
     "Cari dan pasang pemacu yang diperlukan oleh komputer anda.",
     SHOT("drivers", "Drivers", "Drivers")
     + P("Drivers checks every device of your computer (processor, graphics, network, Wi-Fi, sound, printers) against the newest drivers in the ChoutesOS and system package repositories, and marks each one as missing, out of date, needing attention, or up to date. Most devices need nothing: the Linux kernel and Mesa include their drivers.",
         "Drivers menyemak setiap peranti komputer anda (pemproses, grafik, rangkaian, Wi-Fi, bunyi, pencetak) dengan pemacu terbaharu dalam repositori pakej ChoutesOS dan sistem, dan menandakan setiap satu sebagai tiada, lapuk, perlu perhatian atau terkini. Kebanyakan peranti tidak memerlukan apa-apa: kernel Linux dan Mesa sudah mengandungi pemacunya.")
     + H2("what", "What Drivers installs", "Apa yang dipasang oleh Drivers")
     + TABLE([("Device", "Peranti"), ("Driver", "Pemacu")], [
         [("NVIDIA graphics", "Grafik NVIDIA"), ("The NVIDIA driver built and signed for the Choutes Kernel: 620 for GeForce GTX 16 and RTX cards, 580 for GeForce GTX 750 to GTX 10 cards. It works with Secure Boot. Until it is installed, the open-source Nouveau driver shows the desktop.", "Pemacu NVIDIA yang dibina dan ditandatangani untuk Choutes Kernel: 620 untuk kad GeForce GTX 16 dan RTX, 580 untuk kad GeForce GTX 750 hingga GTX 10. Ia berfungsi dengan Secure Boot. Sehingga ia dipasang, pemacu sumber terbuka Nouveau memaparkan desktop.")],
         [("NVIDIA on laptops with Intel or AMD graphics", "NVIDIA pada komputer riba dengan grafik Intel atau AMD"), ("prime-run starts a game on the NVIDIA chip", "prime-run memulakan permainan pada cip NVIDIA")],
         [("AMD and Intel graphics", "Grafik AMD dan Intel"), ("Mesa (open source, already in use)", "Mesa (sumber terbuka, sudah digunakan)")],
         [("Game controllers", "Pengawal permainan"), ("In the kernel (already in use)", "Dalam kernel (sudah digunakan)")],
         [("Broadcom Wi-Fi that needs it", "Wi-Fi Broadcom yang memerlukannya"), ("broadcom-wl", "broadcom-wl")],
         [("HP printers (USB)", "Pencetak HP (USB)"), ("HPLIP", "HPLIP")],
         [("Intel and AMD processors", "Pemproses Intel dan AMD"), ("Processor microcode: security and stability fixes loaded at every start", "Mikrokod pemproses: pembaikan keselamatan dan kestabilan yang dimuatkan pada setiap permulaan")],
     ])
     + H2("use", "Change a driver", "Tukar pemacu")
     + STEPS(("Connect to the internet", "Sambung ke internet", "Drivers checks and downloads drivers only when the computer is online; offline it says so.",
              "Drivers menyemak dan memuat turun pemacu hanya apabila komputer dalam talian; jika luar talian ia akan memberitahu."),
             ("Choose the driver", "Pilih pemacu", "Open a device and choose its driver. The recommended one is marked Recommended; the one in use is marked In use. Fix All chooses the recommended driver for every device.",
              "Buka peranti dan pilih pemacunya. Yang disyorkan ditandakan Recommended; yang sedang digunakan ditandakan In use. Fix All memilih pemacu yang disyorkan untuk setiap peranti."),
             ("Apply Changes", "Apply Changes", "Choose Apply Changes (an administrator of the computer needs no password for it). The drivers are installed together with the newest updates (the system is always updated as a whole), with snapshots before and after. Revert undoes your choices before you apply them.",
              "Pilih Apply Changes (pentadbir komputer tidak memerlukan kata laluan untuknya). Pemacu dipasang bersama kemas kini terbaharu (sistem sentiasa dikemas kini secara keseluruhan), dengan snapshot sebelum dan selepas. Revert membatalkan pilihan anda sebelum anda menggunakannya."),
             ("Restart", "Mulakan semula", "Restart the computer to use the new driver.", "Mulakan semula komputer untuk menggunakan pemacu baharu."))
     + H2("check", "Check the graphics driver", "Semak pemacu grafik")
     + CODE("lspci -k | grep -A3 -E 'VGA|3D'      # 'Kernel driver in use' shows the driver\ncat /sys/class/drm/card*/device/vendor # 0x1002 is AMD, 0x8086 is Intel, 0x10de is NVIDIA")
     + NOTE("tip", "If the screen stays black after a driver change, open the boot menu and start the snapshot from before the change; see " + A("troubleshooting.html#black-screen", "Troubleshooting", "Penyelesaian masalah") + ".",
            "Jika skrin kekal hitam selepas pertukaran pemacu, buka menu but dan mulakan snapshot sebelum perubahan itu; lihat " + A("troubleshooting.html#black-screen", "Troubleshooting", "Penyelesaian masalah") + "."),
     "driver manager amd intel mesa graphics nvidia geforce rtx gtx 620 580 nouveau prime broadcom wl wifi hp printer hplip microcode intel amd lspci fix all revert")

page("hardware", "system", "Network, Bluetooth, sound, and printers", "Rangkaian, Bluetooth, bunyi dan pencetak",
     "Connect to networks and devices, and the firewall that protects the computer.",
     "Bersambung ke rangkaian dan peranti, dan tembok api yang melindungi komputer.",
     H2("network", "Wi-Fi and network", "Wi-Fi dan rangkaian")
     + P("Click the network icon in the system tray and choose a Wi-Fi network. NetworkManager manages wired, Wi-Fi, mobile (USB tethering of a phone), and VPN connections; more settings are in System Settings &gt; Wi-Fi &amp; Networking. When a Wi-Fi card is not found, see " + A("troubleshooting.html#wifi", "Troubleshooting", "Penyelesaian masalah") + ".",
         "Klik ikon rangkaian dalam dulang sistem dan pilih rangkaian Wi-Fi. NetworkManager menguruskan sambungan berwayar, Wi-Fi, mudah alih (USB tethering telefon) dan VPN; lebih banyak tetapan ada dalam System Settings &gt; Wi-Fi &amp; Networking. Apabila kad Wi-Fi tidak dijumpai, lihat " + A("troubleshooting.html#wifi", "Troubleshooting", "Penyelesaian masalah") + ".")
     + H2("bluetooth", "Bluetooth", "Bluetooth")
     + P("Click the Bluetooth icon in the system tray, turn Bluetooth on, and choose Pair Device. Headphones, controllers, keyboards, and mice work; a headset can be switched between music quality and headset (with microphone) in the sound settings.",
         "Klik ikon Bluetooth dalam dulang sistem, hidupkan Bluetooth dan pilih Pair Device. Fon kepala, pengawal, papan kekunci dan tetikus berfungsi; set kepala boleh ditukar antara kualiti muzik dan set kepala (dengan mikrofon) dalam tetapan bunyi.")
     + H2("sound", "Sound", "Bunyi")
     + P("ChoutesOS uses PipeWire, which also serves programs made for PulseAudio and JACK. Choose the output and input in the sound icon of the system tray, or in System Settings &gt; Sound, where each device has profiles (for example HDMI or analog output).",
         "ChoutesOS menggunakan PipeWire, yang juga melayan program yang dibuat untuk PulseAudio dan JACK. Pilih output dan input dalam ikon bunyi di dulang sistem, atau dalam System Settings &gt; Sound, di mana setiap peranti mempunyai profil (contohnya output HDMI atau analog).")
     + H2("printers", "Printers and scanners", "Pencetak dan pengimbas")
     + P("Network printers are found by themselves (CUPS with Avahi); most current printers print without a driver (IPP Everywhere). Add a printer in System Settings &gt; Printers. For HP USB printers, Drivers installs HPLIP.",
         "Pencetak rangkaian dijumpai dengan sendirinya (CUPS dengan Avahi); kebanyakan pencetak semasa boleh mencetak tanpa pemacu (IPP Everywhere). Tambah pencetak dalam System Settings &gt; Printers. Untuk pencetak USB HP, Drivers memasang HPLIP.")
     + H2("firewall", "Firewall", "Tembok api")
     + P("firewalld is on from the first start and blocks connections from outside that nothing asked for; everything you start yourself works. Change it in System Settings &gt; Firewall, for example to allow a game server or a program that shares files in your network.",
         "firewalld dihidupkan sejak permulaan pertama dan menyekat sambungan dari luar yang tidak diminta; semua yang anda mulakan sendiri berfungsi. Ubah dalam System Settings &gt; Firewall, contohnya untuk membenarkan pelayan permainan atau program yang berkongsi fail dalam rangkaian anda.")
     + H2("displays", "Displays", "Paparan")
     + P("System Settings &gt; Display &amp; Monitor sets resolution, refresh rate, scale (for example 125% on small high-resolution screens), arrangement of several screens, HDR, and adaptive sync (FreeSync, G-Sync Compatible) when the screen supports them. ChoutesOS uses the Wayland session by default.",
         "System Settings &gt; Display &amp; Monitor menetapkan resolusi, kadar segar semula, skala (contohnya 125% pada skrin kecil beresolusi tinggi), susunan beberapa skrin, HDR dan adaptive sync (FreeSync, G-Sync Compatible) jika skrin menyokongnya. ChoutesOS menggunakan sesi Wayland secara lalai.")
     + H2("laptops", "Laptops", "Komputer riba")
     + UL(("<strong>Power profiles</strong>: Power Save, Balanced, or Performance in the battery icon of the system tray.", "<strong>Profil kuasa</strong>: Power Save, Balanced atau Performance dalam ikon bateri di dulang sistem."),
          ("<strong>Two graphics processors</strong>: the integrated one runs the desktop to save power; applications that ask for it, such as Steam, start on the dedicated one.", "<strong>Dua pemproses grafik</strong>: yang bersepadu menjalankan desktop untuk menjimatkan kuasa; aplikasi yang memintanya, seperti Steam, dimulakan pada yang khusus."),
          ("<strong>Touchpad</strong>: tap to click, scrolling, and gestures in System Settings &gt; Touchpad.", "<strong>Pad sentuh</strong>: ketik untuk klik, menatal dan gerak isyarat dalam System Settings &gt; Touchpad."))
     + H2("disks", "Disks and USB drives", "Cakera dan pemacu USB")
     + P("USB drives and other disks appear in Dolphin under Devices; click one to open it, and use the eject icon before removing it. NTFS (Windows), exFAT, and FAT drives work. GNOME Disks formats drives, checks their health (SMART), and creates disk images. SSDs are trimmed once a week.",
         "Pemacu USB dan cakera lain muncul dalam Dolphin di bawah Devices; klik untuk membukanya, dan gunakan ikon keluarkan sebelum mencabutnya. Pemacu NTFS (Windows), exFAT dan FAT berfungsi. GNOME Disks memformat pemacu, menyemak kesihatannya (SMART) dan mencipta imej cakera. SSD di-TRIM seminggu sekali.")
     + H2("phones", "Android phones", "Telefon Android")
     + P("Connect the phone with USB and choose File transfer on the phone; it appears in Dolphin. adb and fastboot are installed for developers.",
         "Sambungkan telefon dengan USB dan pilih File transfer pada telefon; ia muncul dalam Dolphin. adb dan fastboot dipasang untuk pembangun."),
     "network wifi wireless ethernet vpn tethering networkmanager bluetooth headphones controller sound audio pipewire pulseaudio hdmi printer scanner cups avahi ipp hplip firewall firewalld display monitor scale hdr freesync gsync wayland laptop power profile battery touchpad usb ntfs exfat disks smart trim android mtp adb")

page("performance", "system", "Performance and tuning", "Prestasi dan penalaan",
     "What ChoutesOS sets up for a fast, responsive computer, and the exact values.",
     "Apa yang disediakan oleh ChoutesOS untuk komputer yang pantas dan responsif, dan nilai tepatnya.",
     H2("memory", "Memory and zram", "Memori dan zram")
     + P("Swap lives in compressed memory (zram) instead of on the disk: <code>/dev/zram0</code>, as large as the memory but at most 8 GB, compressed with zstd, with priority 100. The settings are in <code>/usr/lib/systemd/zram-generator.conf</code>. Check it with:",
         "Swap berada dalam memori termampat (zram) dan bukan pada cakera: <code>/dev/zram0</code>, sebesar memori tetapi paling banyak 8 GB, dimampatkan dengan zstd, dengan keutamaan 100. Tetapannya ada dalam <code>/usr/lib/systemd/zram-generator.conf</code>. Semak dengan:")
     + CODE("zramctl\nswapon --show")
     + H2("sysctl", "Kernel settings", "Tetapan kernel")
     + P("Set in <code>/usr/lib/sysctl.d/70-choutes.conf</code>:", "Ditetapkan dalam <code>/usr/lib/sysctl.d/70-choutes.conf</code>:")
     + TABLE([("Setting", "Tetapan"), ("Value", "Nilai"), ("Why", "Sebab")], [
         [("<code>vm.swappiness</code>", "<code>vm.swappiness</code>"), ("100", "100"), ("Swapping to zram is cheap, so it is preferred over dropping file caches.", "Swap ke zram adalah murah, jadi ia diutamakan berbanding membuang cache fail.")],
         [("<code>vm.page-cluster</code>", "<code>vm.page-cluster</code>"), ("0", "0"), ("zram reads one page at a time fastest.", "zram paling pantas membaca satu halaman pada satu masa.")],
         [("<code>vm.vfs_cache_pressure</code>", "<code>vm.vfs_cache_pressure</code>"), ("50", "50"), ("Keeps the lists of files and folders in memory longer.", "Menyimpan senarai fail dan folder dalam memori lebih lama.")],
         [("<code>vm.max_map_count</code>", "<code>vm.max_map_count</code>"), ("2147483642", "2147483642"), ("Games that map many memory areas, often through Proton, need a high limit.", "Permainan yang memetakan banyak kawasan memori, selalunya melalui Proton, memerlukan had yang tinggi.")],
         [("<code>vm.dirty_bytes</code>, <code>vm.dirty_background_bytes</code>", "<code>vm.dirty_bytes</code>, <code>vm.dirty_background_bytes</code>"), ("256 MB, 64 MB", "256 MB, 64 MB"), ("Writes in smaller batches, so large copies do not stall the desktop.", "Menulis dalam kelompok lebih kecil, supaya salinan besar tidak menyekat desktop.")],
         [("<code>kernel.nmi_watchdog</code>", "<code>kernel.nmi_watchdog</code>"), ("0", "0"), ("No periodic wake-up of every processor core; only needed for kernel debugging.", "Tiada bangun berkala setiap teras pemproses; hanya diperlukan untuk penyahpepijatan kernel.")],
         [("<code>kernel.split_lock_mitigate</code>", "<code>kernel.split_lock_mitigate</code>"), ("0", "0"), ("Programs that cause split locks, for example some Windows games, are not slowed down.", "Program yang menyebabkan split lock, contohnya sesetengah permainan Windows, tidak diperlahankan.")],
     ])
     + H2("io", "Disks", "Cakera")
     + UL(("I/O scheduler by disk type: none for NVMe SSDs, mq-deadline for SATA SSDs and memory cards, BFQ for hard disks.", "Penjadual I/O mengikut jenis cakera: none untuk SSD NVMe, mq-deadline untuk SSD SATA dan kad memori, BFQ untuk cakera keras."),
          ("Btrfs with transparent zstd compression (level 1) and noatime: less writing and often faster reading.", "Btrfs dengan pemampatan zstd telus (tahap 1) dan noatime: kurang penulisan dan selalunya bacaan lebih pantas."),
          ("A weekly TRIM (fstrim.timer) keeps SSDs fast.", "TRIM mingguan (fstrim.timer) memastikan SSD kekal pantas."))
     + H2("gaming", "For games", "Untuk permainan")
     + UL(("The <strong>ntsync</strong> kernel module is loaded at every start, and <code>/dev/ntsync</code> can be used by your account, for Wine and Proton.", "Modul kernel <strong>ntsync</strong> dimuatkan pada setiap permulaan, dan <code>/dev/ntsync</code> boleh digunakan oleh akaun anda, untuk Wine dan Proton."),
          ("GameMode raises the processor speed while a game runs; your account is in the gamemode group.", "GameMode meningkatkan kelajuan pemproses semasa permainan berjalan; akaun anda berada dalam kumpulan gamemode."))
     + H2("startup", "A clean start", "Permulaan yang bersih")
     + P("The boot menu is hidden (it is shown when another system is installed), the kernel starts quietly (<code>quiet splash loglevel=3</code>), and the boot splash covers the start. File indexing (Baloo) is turned off, so it does not keep the disk busy in the background; turn it on in System Settings &gt; Search &gt; File Search to find files by their contents.",
         "Menu but disembunyikan (ia ditunjukkan apabila sistem lain dipasang), kernel bermula dengan senyap (<code>quiet splash loglevel=3</code>), dan skrin but menutupi permulaan. Pengindeksan fail (Baloo) dimatikan, jadi ia tidak menyibukkan cakera di latar belakang; hidupkan dalam System Settings &gt; Search &gt; File Search untuk mencari fail mengikut kandungannya.")
     + NOTE("info", "Change these settings only when you know why: put your own values in /etc/sysctl.d/ or /etc/systemd/zram-generator.conf, which take precedence over the files of ChoutesOS and are kept on updates.",
            "Ubah tetapan ini hanya jika anda tahu sebabnya: letakkan nilai anda sendiri dalam /etc/sysctl.d/ atau /etc/systemd/zram-generator.conf, yang diutamakan berbanding fail ChoutesOS dan dikekalkan semasa kemas kini."),
     "performance tuning zram swap swappiness sysctl vm.max_map_count dirty bytes nmi watchdog split lock io scheduler nvme bfq mq-deadline btrfs compression zstd noatime trim ntsync gamemode baloo boot quiet splash")

page("kernels-and-boot", "system", "Kernels and the boot menu", "Kernel dan menu but",
     "The Choutes Kernel, the boot menu, and how to start the computer when something is wrong.",
     "Choutes Kernel, menu but, dan cara memulakan komputer apabila ada masalah.",
     H2("kernels", "The Choutes Kernel", "Choutes Kernel")
     + P("ChoutesOS has one kernel: the <strong>Choutes Kernel</strong> (<code>linux-choutes</code>), version 7.3.8. It runs on every 64-bit processor and is tuned for games and the desktop. It comes with NVIDIA drivers built and signed for it (see " + A("drivers.html", "Drivers") + "), and it works with " + A("secure-boot.html", "Secure Boot") + ".",
         "ChoutesOS mempunyai satu kernel: <strong>Choutes Kernel</strong> (<code>linux-choutes</code>), versi 7.3.8. Ia berjalan pada setiap pemproses 64-bit dan ditala untuk permainan dan desktop. Ia disertakan dengan pemacu NVIDIA yang dibina dan ditandatangani untuknya (lihat " + A("drivers.html", "Drivers") + "), dan ia berfungsi dengan " + A("secure-boot.html", "Secure Boot") + ".")
     + P("Computers move to the Choutes Kernel with the system update in Software. Every earlier kernel (the Modern and LTS kernels of the installer, and any other) is removed only after the Choutes Kernel is in place with its startup files, its NVIDIA driver when one is in use, and its boot menu entry. The kernel is updated with the system updates. In a terminal, <code>choutes kernel</code> shows the kernel in use and the installed ones.",
         "Komputer beralih ke Choutes Kernel dengan kemas kini sistem dalam Software. Setiap kernel terdahulu (kernel Modern dan LTS daripada pemasang, dan mana-mana yang lain) dibuang hanya selepas Choutes Kernel tersedia dengan fail permulaannya, pemacu NVIDIA jika ada yang digunakan, dan entri menu butnya. Kernel dikemas kini bersama kemas kini sistem. Dalam terminal, <code>choutes kernel</code> menunjukkan kernel yang digunakan dan yang dipasang.")
     + H2("menu", "Open the boot menu", "Buka menu but")
     + P("With one kernel and only ChoutesOS on the computer, the boot menu is hidden and waits one second. To show it, hold " + KBD("Shift") + " or press " + KBD("Esc") + " repeatedly right after the firmware logo disappears. With another system such as Windows, the menu is shown for 5 seconds, with ChoutesOS first. The same applies to systemd-boot (hold " + KBD("Space") + " to show its menu).",
         "Dengan satu kernel dan ChoutesOS sahaja pada komputer, menu but disembunyikan dan menunggu satu saat. Untuk menunjukkannya, tahan " + KBD("Shift") + " atau tekan " + KBD("Esc") + " berulang kali sejurus selepas logo perisian tegar hilang. Dengan sistem lain seperti Windows, menu ditunjukkan selama 5 saat, dengan ChoutesOS di atas. Begitu juga untuk systemd-boot (tahan " + KBD("Space") + " untuk menunjukkan menunya).")
     + P("The menu of GRUB lists ChoutesOS, its recovery entry, the snapshots, Restart, Shut Down, the memory test, and other systems. When ChoutesOS does not start after a change, start the snapshot from before it; see " + A("snapshots.html", "Restore Points") + ".",
         "Menu GRUB menyenaraikan ChoutesOS, entri pemulihannya, snapshot, Restart, Shut Down, ujian memori dan sistem lain. Apabila ChoutesOS tidak bermula selepas sesuatu perubahan, mulakan snapshot sebelum perubahan itu; lihat " + A("snapshots.html", "Restore Points") + ".")
     + H2("params", "Start once with other settings", "Mulakan sekali dengan tetapan lain")
     + P("In the boot menu, select an entry and press " + KBD("e") + ". On the line that starts with <code>linux</code>, add a setting at the end, then press " + KBD("Ctrl", "X") + " to start. It applies to this start only. Useful settings:",
         "Dalam menu but, pilih entri dan tekan " + KBD("e") + ". Pada baris yang bermula dengan <code>linux</code>, tambah tetapan di hujungnya, kemudian tekan " + KBD("Ctrl", "X") + " untuk bermula. Ia hanya berkuat kuasa untuk permulaan ini. Tetapan berguna:")
     + TABLE([("Setting", "Tetapan"), ("When", "Bila")], [
         [("<code>nomodeset</code>", "<code>nomodeset</code>"), ("Black screen with new graphics: starts with a basic display driver, so you can install the right driver.", "Skrin hitam dengan grafik baharu: bermula dengan pemacu paparan asas, supaya anda boleh memasang pemacu yang betul.")],
         [("Remove <code>quiet splash</code>", "Buang <code>quiet splash</code>"), ("See the messages of the start, to find where it stops.", "Lihat mesej permulaan, untuk mencari di mana ia berhenti.")],
     ])
     + H2("permanent", "Change the boot settings permanently", "Ubah tetapan but secara kekal")
     + P("The settings of the boot menu are in <code>/etc/default/grub</code> (for example <code>GRUB_TIMEOUT</code>, <code>GRUB_TIMEOUT_STYLE</code>, and <code>GRUB_CMDLINE_LINUX_DEFAULT</code>). Edit the file with Kate (Open as Administrator in Dolphin), then make the menu again:",
         "Tetapan menu but ada dalam <code>/etc/default/grub</code> (contohnya <code>GRUB_TIMEOUT</code>, <code>GRUB_TIMEOUT_STYLE</code> dan <code>GRUB_CMDLINE_LINUX_DEFAULT</code>). Edit fail dengan Kate (Open as Administrator dalam Dolphin), kemudian buat semula menu:")
     + CODE("sudo grub-mkconfig -o /boot/grub/grub.cfg")
     + H2("encrypted", "Encrypted disk", "Cakera tersulit")
     + P("With Encrypt system chosen in the installer, the passphrase is asked at every start, before ChoutesOS starts. Type it and press Enter; unlocking takes a few seconds. If it is not accepted although it is right, the prompt may use the US English keyboard layout: type it as on a US keyboard.",
         "Jika Encrypt system dipilih dalam pemasang, frasa laluan diminta pada setiap permulaan, sebelum ChoutesOS dimulakan. Taip dan tekan Enter; membuka kunci mengambil masa beberapa saat. Jika ia tidak diterima walaupun betul, ruang itu mungkin menggunakan susun atur papan kekunci Inggeris AS: taip seperti pada papan kekunci AS."),
     "kernel choutes kernel linux-choutes 7.3.8 nvidia secure boot choutes kernel command uname grub boot menu shift esc timeout recovery nomodeset quiet splash parameters cmdline grub-mkconfig encryption luks passphrase")

# Secure Boot guide (English, Malay, and Chinese from zh.json).
page("secure-boot", "system", "Secure Boot", "Secure Boot",
     "Set up Secure Boot on ChoutesOS: the steps in Software, the blue MokManager screen, and the ChoutesOS password.",
     "Sediakan Secure Boot pada ChoutesOS: langkah dalam Software, skrin biru MokManager dan kata laluan ChoutesOS.",
     H2("password", "The ChoutesOS password", "Kata laluan ChoutesOS")
     + P("When MokManager asks for a password, type:", "Apabila MokManager meminta kata laluan, taip:")
     + CODE("choutesproject")
     + P("All lowercase letters, with no space. It is the same on every ChoutesOS computer and it does not change. It is not your account password: it only shows that a person at the computer agreed to add the ChoutesOS key.",
         "Semuanya huruf kecil, tanpa jarak. Ia sama pada setiap komputer ChoutesOS dan tidak berubah. Ia bukan kata laluan akaun anda: ia hanya menunjukkan bahawa seseorang di komputer itu bersetuju menambah kunci ChoutesOS.")
     + H2("what", "What the setup does", "Apa yang dilakukan oleh persediaan")
     + P("With Secure Boot on, the firmware starts only software that is signed. ChoutesOS starts with shim, which is signed by Microsoft, and signs GRUB and the ChoutesOS kernel with a key made on your computer. The firmware has to learn that key once, in MokManager. After that, Software signs every new kernel by itself.",
         "Apabila Secure Boot dihidupkan, perisian tegar hanya memulakan perisian yang ditandatangani. ChoutesOS bermula dengan shim, yang ditandatangani oleh Microsoft, dan menandatangani GRUB serta kernel ChoutesOS dengan kunci yang dibuat pada komputer anda. Perisian tegar perlu mengenali kunci itu sekali, dalam MokManager. Selepas itu, Software menandatangani setiap kernel baharu dengan sendirinya.")
     + H2("steps", "Set up Secure Boot", "Sediakan Secure Boot")
     + STEPS(
         ("Set up in Software", "Sediakan dalam Software",
          "Open Software, choose Library, then Updates, and choose <strong>Set Up Secure Boot</strong> on the Secure Boot card. Type your account password when asked.",
          "Buka Software, pilih Library, kemudian Updates, dan pilih <strong>Set Up Secure Boot</strong> pada kad Secure Boot. Taip kata laluan akaun anda apabila diminta."),
         ("Restart", "Mulakan semula",
          "Choose <strong>Restart Now</strong>. A blue screen, MokManager, appears before ChoutesOS starts.",
          "Pilih <strong>Restart Now</strong>. Skrin biru, MokManager, muncul sebelum ChoutesOS bermula."),
         ("Enroll the key", "Daftarkan kunci",
          "With the arrow keys and " + KBD("Enter") + ", choose <strong>Enroll MOK</strong>, then <strong>Continue</strong>, then <strong>Yes</strong>.",
          "Dengan kekunci anak panah dan " + KBD("Enter") + ", pilih <strong>Enroll MOK</strong>, kemudian <strong>Continue</strong>, kemudian <strong>Yes</strong>."),
         ("Type the password", "Taip kata laluan",
          "Type <code>choutesproject</code> and press " + KBD("Enter") + ". The letters do not show while you type.",
          "Taip <code>choutesproject</code> dan tekan " + KBD("Enter") + ". Huruf tidak ditunjukkan semasa anda menaip."),
         ("Reboot", "But semula",
          "Choose <strong>Reboot</strong>. ChoutesOS starts as usual.",
          "Pilih <strong>Reboot</strong>. ChoutesOS bermula seperti biasa."),
         ("Turn Secure Boot on", "Hidupkan Secure Boot",
          "In Software, choose <strong>Open Firmware Settings</strong> on the Secure Boot card, turn Secure Boot on, then save and exit. The card shows when Secure Boot is on.",
          "Dalam Software, pilih <strong>Open Firmware Settings</strong> pada kad Secure Boot, hidupkan Secure Boot, kemudian simpan dan keluar. Kad itu menunjukkan apabila Secure Boot sudah hidup."),
     )
     + NOTE("tip", "If the password is not accepted, the screen may use the US English keyboard layout: type it as on a US keyboard. After a wrong password, press " + KBD("Enter") + " and type it again.",
            "Jika kata laluan tidak diterima, skrin itu mungkin menggunakan susun atur papan kekunci Inggeris AS: taip seperti pada papan kekunci AS. Selepas kata laluan salah, tekan " + KBD("Enter") + " dan taip sekali lagi.")
     + H2("missed", "If MokManager did not appear", "Jika MokManager tidak muncul")
     + P("MokManager appears at the next restart only, and goes away if nothing is chosen. If it was missed, choose <strong>Ask Again</strong> on the Secure Boot card in Software, then restart and follow the steps above.",
         "MokManager hanya muncul pada permulaan semula yang seterusnya, dan hilang jika tiada apa-apa dipilih. Jika terlepas, pilih <strong>Ask Again</strong> pada kad Secure Boot dalam Software, kemudian mulakan semula dan ikut langkah di atas.")
     + P("If the computer started ChoutesOS without the blue screen, the Secure Boot card shows <strong>Fix Startup</strong>. Choose it, then restart. Some firmware keeps its own startup order: if the blue screen still does not appear, open the boot menu while the computer starts (" + KBD("F11") + " on MSI, " + KBD("F12") + " or " + KBD("F8") + " on many other computers) and choose ChoutesOS.",
         "Jika komputer memulakan ChoutesOS tanpa skrin biru, kad Secure Boot menunjukkan <strong>Fix Startup</strong>. Pilih butang itu, kemudian mulakan semula. Sesetengah perisian tegar menyimpan susunan permulaannya sendiri: jika skrin biru masih tidak muncul, buka menu but semasa komputer bermula (" + KBD("F11") + " pada MSI, " + KBD("F12") + " atau " + KBD("F8") + " pada banyak komputer lain) dan pilih ChoutesOS.")
     + NOTE("tip", "If the computer stops at <code>grub rescue&gt;</code> with the message \"prohibited by secure boot policy\" after you turn Secure Boot on, turn Secure Boot off again in the firmware. ChoutesOS then starts as before. Update it in Software, choose <strong>Fix Startup</strong> or <strong>Set Up Secure Boot</strong>, and follow the steps above before you turn Secure Boot on.",
            "Jika komputer berhenti di <code>grub rescue&gt;</code> dengan mesej \"prohibited by secure boot policy\" selepas anda menghidupkan Secure Boot, matikan semula Secure Boot dalam perisian tegar. ChoutesOS kemudian bermula seperti sebelumnya. Kemas kininya dalam Software, pilih <strong>Fix Startup</strong> atau <strong>Set Up Secure Boot</strong>, dan ikut langkah di atas sebelum anda menghidupkan Secure Boot.")
     + H2("undo", "Undo", "Buat asal")
     + P("Turn Secure Boot off in the firmware first, then choose <strong>Undo</strong> on the Secure Boot card in Software.",
         "Matikan Secure Boot dalam perisian tegar dahulu, kemudian pilih <strong>Undo</strong> pada kad Secure Boot dalam Software.")
     + NOTE("info", "Secure Boot works on computers with 64-bit UEFI. It is not available with an encrypted /boot partition. With Secure Boot on, the boot menu is shown as text.",
            "Secure Boot berfungsi pada komputer dengan UEFI 64-bit. Ia tidak tersedia dengan partisyen /boot yang disulitkan. Apabila Secure Boot dihidupkan, menu but ditunjukkan sebagai teks."),
     "secure boot mok mokmanager enroll mok password choutesproject shim uefi signed kernel key firmware bios grub rescue prohibited fix startup boot menu f11 msi kata laluan daftar kunci")

page("reset-system", "system", "Starting fresh", "Bermula semula",
     "Reset System puts back a fresh, up-to-date ChoutesOS; Restore Points undoes a single change.",
     "Reset System mengembalikan ChoutesOS yang baharu dan terkini; Restore Points membatalkan satu perubahan.",
     H2("removed", "Reset System", "Reset System")
     + P("Reset System erases every account, file, app, and setting, and puts back a fresh ChoutesOS with the newest updates, as if it was just installed. Open it from the application menu, read what happens, tick that you have copied what you want to keep, and choose <strong>Reset This Computer</strong>; you confirm twice. ChoutesOS downloads the newest updates and restarts, and the start screen shows the progress. If anything goes wrong, nothing is changed. Afterwards you set up an account again, like the first time.",
         "Reset System memadam setiap akaun, fail, aplikasi dan tetapan, dan mengembalikan ChoutesOS yang baharu dengan kemas kini terbaharu, seolah-olah baru dipasang. Bukanya dari menu aplikasi, baca apa yang berlaku, tandakan bahawa anda sudah menyalin apa yang mahu disimpan, dan pilih <strong>Reset This Computer</strong>; anda mengesahkan dua kali. ChoutesOS memuat turun kemas kini terbaharu dan dimulakan semula, dan skrin permulaan menunjukkan kemajuannya. Jika ada yang tidak kena, tiada apa yang diubah. Selepas itu anda menyediakan akaun semula, seperti kali pertama.")
     + NOTE("warn", "Copy everything you want to keep to a USB drive or the cloud first. On a laptop, plug in the charger: a reset can take from a few minutes to over an hour.",
            "Salin dahulu semua yang mahu disimpan ke pemacu USB atau awan. Pada komputer riba, pasang pengecas: set semula boleh mengambil masa beberapa minit hingga lebih sejam.")
     + P("Reset System needs the factory copy that the installer keeps on a Btrfs disk. When a computer has none, for example because it was installed before Reset System existed, the app says so: then install ChoutesOS again, as below.",
         "Reset System memerlukan salinan kilang yang disimpan oleh pemasang pada cakera Btrfs. Jika komputer tiada salinan itu, contohnya kerana ia dipasang sebelum Reset System wujud, aplikasi akan memberitahu: kemudian pasang semula ChoutesOS, seperti di bawah.")
     + H2("undo", "Undo a change", "Batalkan perubahan")
     + P("To take the system back to how it was before an update or an installation, use " + A("snapshots.html", "Restore Points") + ". Your files stay as they are.",
         "Untuk mengembalikan sistem seperti sebelum kemas kini atau pemasangan, gunakan " + A("snapshots.html", "Restore Points") + ". Fail anda kekal seperti biasa.")
     + H2("fresh", "Start fresh", "Bermula semula")
     + P("To start with a clean system, save your files on another drive, then " + A("installation.html", "install ChoutesOS again", "pasang ChoutesOS semula") + " from the installation medium.",
         "Untuk bermula dengan sistem yang bersih, simpan fail anda pada pemacu lain, kemudian " + A("installation.html", "install ChoutesOS again", "pasang ChoutesOS semula") + " daripada media pemasangan."),
     "reset system factory erase fresh start over restore reinstall wipe snapshot btrfs")
