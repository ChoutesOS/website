# Choutes Project wiki, part 3: System and hardware. Executed by wiki.py.

page("drivers", "system", "Drivers", "Drivers",
     "Find and install the drivers your computer needs, safely.",
     "Cari dan pasang pemacu yang diperlukan oleh komputer anda.",
     SHOT("drivers", "Drivers", "Drivers")
     + P("Drivers checks every device of your computer (processor, graphics, network, Wi-Fi, sound, printers) against the newest drivers of Choutes Project and Arch Linux, and marks each one as missing, out of date, needing attention, or up to date. Most devices need nothing: the Linux kernel and Mesa include their drivers.",
         "Drivers menyemak setiap peranti komputer anda (pemproses, grafik, rangkaian, Wi-Fi, bunyi, pencetak) dengan pemacu terbaharu Choutes Project dan Arch Linux, dan menandakan setiap satu sebagai tiada, lapuk, perlu perhatian atau terkini. Kebanyakan peranti tidak memerlukan apa-apa: kernel Linux dan Mesa sudah mengandungi pemacunya.")
     + H2("what", "What Drivers installs", "Apa yang dipasang oleh Drivers")
     + TABLE([("Device", "Peranti"), ("Driver", "Pemacu")], [
         [("NVIDIA GeForce 16, RTX 20, and newer", "NVIDIA GeForce 16, RTX 20 dan lebih baharu"), ("The NVIDIA driver with the open kernel modules, for every installed kernel", "Pemacu NVIDIA dengan modul kernel terbuka, untuk setiap kernel yang dipasang")],
         [("NVIDIA GeForce 900 and 10", "NVIDIA GeForce 900 dan 10"), ("The NVIDIA 580 legacy driver, built from the AUR", "Pemacu legasi NVIDIA 580, dibina daripada AUR")],
         [("Older NVIDIA cards", "Kad NVIDIA yang lebih lama"), ("Nouveau (open source, already in use)", "Nouveau (sumber terbuka, sudah digunakan)")],
         [("Broadcom Wi-Fi that needs it", "Wi-Fi Broadcom yang memerlukannya"), ("broadcom-wl", "broadcom-wl")],
         [("HP printers (USB)", "Pencetak HP (USB)"), ("HPLIP", "HPLIP")],
         [("Intel and AMD processors", "Pemproses Intel dan AMD"), ("Processor microcode: security and stability fixes loaded at every start", "Mikrokod pemproses: pembaikan keselamatan dan kestabilan yang dimuatkan pada setiap permulaan")],
     ])
     + H2("use", "Change a driver", "Tukar pemacu")
     + STEPS(("Connect to the internet", "Sambung ke internet", "Drivers checks and downloads drivers only when the computer is online; offline it says so.",
              "Drivers menyemak dan memuat turun pemacu hanya apabila komputer dalam talian; jika luar talian ia akan memberitahu."),
             ("Choose the driver", "Pilih pemacu", "Open a device and choose its driver. The recommended one is marked Recommended; the one in use is marked In use. Fix All chooses the recommended driver for every device.",
              "Buka peranti dan pilih pemacunya. Yang disyorkan ditandakan Recommended; yang sedang digunakan ditandakan In use. Fix All memilih pemacu yang disyorkan untuk setiap peranti."),
             ("Apply Changes", "Apply Changes", "Give your password. The drivers are installed together with the newest updates (Arch Linux needs a complete update), with snapshots before and after. Revert undoes your choices before you apply them.",
              "Berikan kata laluan anda. Pemacu dipasang bersama kemas kini terbaharu (Arch Linux memerlukan kemas kini lengkap), dengan snapshot sebelum dan selepas. Revert membatalkan pilihan anda sebelum anda menggunakannya."),
             ("Restart", "Mulakan semula", "Restart the computer to use the new driver.", "Mulakan semula komputer untuk menggunakan pemacu baharu."))
     + H2("check", "Check the graphics driver", "Semak pemacu grafik")
     + CODE("lspci -k | grep -A3 -E 'VGA|3D'      # 'Kernel driver in use' shows the driver\nnvidia-smi                            # with the NVIDIA driver: the card and its load")
     + NOTE("tip", "If the screen stays black after installing the NVIDIA driver, open the boot menu and start the LTS kernel or restore the snapshot from before; see " + A("troubleshooting.html#black-screen", "Troubleshooting", "Penyelesaian masalah") + ".",
            "Jika skrin kekal hitam selepas memasang pemacu NVIDIA, buka menu but dan mulakan kernel LTS atau pulihkan snapshot sebelumnya; lihat " + A("troubleshooting.html#black-screen", "Troubleshooting", "Penyelesaian masalah") + "."),
     "driver manager nvidia geforce rtx gtx open kernel modules 580 legacy nouveau broadcom wl wifi hp printer hplip microcode intel amd lspci nvidia-smi fix all revert")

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
     + P("Choutes Project uses PipeWire, which also serves programs made for PulseAudio and JACK. Choose the output and input in the sound icon of the system tray, or in System Settings &gt; Sound, where each device has profiles (for example HDMI or analog output).",
         "Choutes Project menggunakan PipeWire, yang juga melayan program yang dibuat untuk PulseAudio dan JACK. Pilih output dan input dalam ikon bunyi di dulang sistem, atau dalam System Settings &gt; Sound, di mana setiap peranti mempunyai profil (contohnya output HDMI atau analog).")
     + H2("printers", "Printers and scanners", "Pencetak dan pengimbas")
     + P("Network printers are found by themselves (CUPS with Avahi); most current printers print without a driver (IPP Everywhere). Add a printer in System Settings &gt; Printers. For HP USB printers, Drivers installs HPLIP.",
         "Pencetak rangkaian dijumpai dengan sendirinya (CUPS dengan Avahi); kebanyakan pencetak semasa boleh mencetak tanpa pemacu (IPP Everywhere). Tambah pencetak dalam System Settings &gt; Printers. Untuk pencetak USB HP, Drivers memasang HPLIP.")
     + H2("firewall", "Firewall", "Tembok api")
     + P("firewalld is on from the first start and blocks connections from outside that nothing asked for; everything you start yourself works. Change it in System Settings &gt; Firewall, for example to allow a game server or a program that shares files in your network.",
         "firewalld dihidupkan sejak permulaan pertama dan menyekat sambungan dari luar yang tidak diminta; semua yang anda mulakan sendiri berfungsi. Ubah dalam System Settings &gt; Firewall, contohnya untuk membenarkan pelayan permainan atau program yang berkongsi fail dalam rangkaian anda.")
     + H2("displays", "Displays", "Paparan")
     + P("System Settings &gt; Display &amp; Monitor sets resolution, refresh rate, scale (for example 125% on small high-resolution screens), arrangement of several screens, HDR, and adaptive sync (FreeSync, G-Sync Compatible) when the screen supports them. Choutes Project uses the Wayland session by default.",
         "System Settings &gt; Display &amp; Monitor menetapkan resolusi, kadar segar semula, skala (contohnya 125% pada skrin kecil beresolusi tinggi), susunan beberapa skrin, HDR dan adaptive sync (FreeSync, G-Sync Compatible) jika skrin menyokongnya. Choutes Project menggunakan sesi Wayland secara lalai.")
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
     "What Choutes Project sets up for a fast, responsive computer, and the exact values.",
     "Apa yang disediakan oleh Choutes Project untuk komputer yang pantas dan responsif, dan nilai tepatnya.",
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
     + NOTE("info", "Change these settings only when you know why: put your own values in /etc/sysctl.d/ or /etc/systemd/zram-generator.conf, which take precedence over the files of Choutes Project and are kept on updates.",
            "Ubah tetapan ini hanya jika anda tahu sebabnya: letakkan nilai anda sendiri dalam /etc/sysctl.d/ atau /etc/systemd/zram-generator.conf, yang diutamakan berbanding fail Choutes Project dan dikekalkan semasa kemas kini."),
     "performance tuning zram swap swappiness sysctl vm.max_map_count dirty bytes nmi watchdog split lock io scheduler nvme bfq mq-deadline btrfs compression zstd noatime trim ntsync gamemode baloo boot quiet splash")

page("kernels-and-boot", "system", "Kernels and the boot menu", "Kernel dan menu but",
     "The Choutes Project kernels and the LTS kernel, the boot menu, and how to start the computer when something is wrong.",
     "Kernel Choutes Project dan kernel LTS, menu but, dan cara memulakan komputer apabila ada masalah.",
     H2("kernels", "The kernels", "Kernel")
     + TABLE([("Kernel", "Kernel"), ("Use", "Kegunaan")], [
         [("<code>linux-choutesproject</code>", "<code>linux-choutesproject</code>"), ("The newest stable series (currently 7.3), built from linux-tkg for x86-64-v3: Intel Haswell and newer, AMD Ryzen and newer.", "Siri stabil terbaharu (kini 7.3), dibina daripada linux-tkg untuk x86-64-v3: Intel Haswell dan lebih baharu, AMD Ryzen dan lebih baharu.")],
         [("<code>linux-choutesproject-lts</code>", "<code>linux-choutesproject-lts</code>"), ("The long-term series (currently 6.18), built from linux-tkg for every 64-bit x86 processor, including older ones without AVX2.", "Siri jangka panjang (kini 6.18), dibina daripada linux-tkg untuk setiap pemproses x86 64-bit, termasuk yang lebih lama tanpa AVX2.")],
         [("Linux LTS (<code>linux-lts</code>)", "Linux LTS (<code>linux-lts</code>)"), ("The long-term support kernel of Arch Linux. It stays installed as a fallback in the boot menu.", "Kernel sokongan jangka panjang Arch Linux. Ia kekal dipasang sebagai sandaran dalam menu but.")],
     ])
     + P("Choutes Project picks the kernel that matches the processor. The kernels are updated in Software. See which one is running with <code>uname -r</code>. Every setting is public in the <a href=\"https://github.com/Choutes-Project/linux-choutesproject\" target=\"_blank\" rel=\"noopener\">linux-choutesproject</a> repository.",
         "Choutes Project memilih kernel yang sepadan dengan pemproses. Kernel dikemas kini oleh Software. Lihat yang sedang berjalan dengan <code>uname -r</code>. Setiap tetapan terbuka di repositori <a href=\"https://github.com/Choutes-Project/linux-choutesproject\" target=\"_blank\" rel=\"noopener\">linux-choutesproject</a>.")
     + H2("menu", "Open the boot menu", "Buka menu but")
     + P("On a computer with only Choutes Project, the GRUB boot menu is hidden and waits one second. To show it, hold " + KBD("Shift") + " or press " + KBD("Esc") + " repeatedly right after the firmware logo disappears. With another system such as Windows, the menu is always shown for 5 seconds.",
         "Pada komputer dengan Choutes Project sahaja, menu but GRUB disembunyikan dan menunggu satu saat. Untuk menunjukkannya, tahan " + KBD("Shift") + " atau tekan " + KBD("Esc") + " berulang kali sejurus selepas logo perisian tegar hilang. Dengan sistem lain seperti Windows, menu sentiasa ditunjukkan selama 5 saat.")
     + P("The menu lists Choutes Project with each kernel, its recovery entries, and other systems. Choose the LTS kernel when the default one does not start.",
         "Menu menyenaraikan Choutes Project dengan setiap kernel, entri pemulihannya, dan sistem lain. Pilih kernel LTS apabila kernel lalai tidak bermula.")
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
     + P("With Encrypt system chosen in the installer, the passphrase is asked at every start, before Choutes Project starts. Type it and press Enter; unlocking takes a few seconds. If it is not accepted although it is right, the prompt may use the US English keyboard layout: type it as on a US keyboard.",
         "Jika Encrypt system dipilih dalam pemasang, frasa laluan diminta pada setiap permulaan, sebelum Choutes Project dimulakan. Taip dan tekan Enter; membuka kunci mengambil masa beberapa saat. Jika ia tidak diterima walaupun betul, ruang itu mungkin menggunakan susun atur papan kekunci Inggeris AS: taip seperti pada papan kekunci AS."),
     "kernel linux-choutesproject linux-tkg lts linux-lts x86-64-v3 uname grub boot menu shift esc timeout recovery nomodeset quiet splash parameters cmdline grub-mkconfig encryption luks passphrase")

page("reset-system", "system", "Reset System", "Reset System",
     "Start over with a fresh, up-to-date Choutes Project, as if it was just installed.",
     "Mulakan semula dengan Choutes Project yang baharu dan terkini, seolah-olah baru dipasang.",
     NOTE("warn", "Reset System erases everything on the computer: every account and all of its files (documents, pictures, music, videos, downloads, the desktop, and saved games), the applications you installed, your settings, saved Wi-Fi passwords, and browser data. None of it can be brought back afterwards. Copy everything you want to keep to a USB drive or to the cloud first.",
          "Reset System memadam semua kandungan komputer: setiap akaun dan semua failnya (dokumen, gambar, muzik, video, muat turun, desktop dan simpanan permainan), aplikasi yang anda pasang, tetapan anda, kata laluan Wi-Fi yang disimpan dan data pelayar. Tiada satu pun boleh dikembalikan selepas itu. Salin dahulu semua yang ingin anda simpan ke pemacu USB atau ke awan.")
     + H2("how", "Reset the computer", "Set semula komputer")
     + STEPS(("Open Reset System", "Buka Reset System", "Open Reset System from the application menu. Plug in the charger first: a reset can take a long time, and it must not stop halfway.",
              "Buka Reset System dari menu aplikasi. Pasang pengecas dahulu: set semula boleh mengambil masa yang lama, dan ia tidak boleh berhenti separuh jalan."),
             ("Confirm twice", "Sahkan dua kali", "Tick that you have copied everything you want to keep, choose <strong>Reset This Computer</strong>, type <code>RESET</code>, and choose <strong>Erase and Reset</strong>. Nothing is erased until you confirm twice.",
              "Tandakan bahawa anda telah menyalin semua yang ingin disimpan, pilih <strong>Reset This Computer</strong>, taip <code>RESET</code>, dan pilih <strong>Erase and Reset</strong>. Tiada apa dipadam sehingga anda mengesahkan dua kali."),
             ("The newest updates are downloaded", "Kemas kini terbaharu dimuat turun", "So the fresh system is up to date right away. The internet is only needed when there are updates that are not downloaded yet.",
              "Supaya sistem baharu terus terkini. Internet hanya diperlukan jika ada kemas kini yang belum dimuat turun."),
             ("The computer restarts and resets", "Komputer dimulakan semula dan diset semula", "The start screen shows <strong>Resetting Choutes Project</strong> and the progress. It can take from a few minutes to over an hour; keep the power on. If anything goes wrong, nothing is changed and your current system starts again.",
              "Skrin permulaan menunjukkan <strong>Resetting Choutes Project</strong> dan kemajuannya. Ia boleh mengambil masa beberapa minit hingga lebih sejam; pastikan kuasa sentiasa ada. Jika ada yang tidak kena, tiada apa diubah dan sistem semasa anda dimulakan semula."),
             ("Choutes Project starts like new", "Choutes Project bermula seperti baharu", "You set up an account again, just like the first time; see " + A("first-start.html", "The first start", "Permulaan pertama") + ".",
              "Anda menyediakan akaun semula, sama seperti kali pertama; lihat " + A("first-start.html", "The first start", "Permulaan pertama") + "."))
     + H2("works", "How it works", "Cara ia berfungsi")
     + P("The installer keeps a factory copy of the new system on the disk (a read-only Btrfs snapshot). Reset System makes a new system from that copy, brings it up to date with the downloaded packages, and only when that worked, puts the new system and an empty home folder in the place of the old ones. The old ones are deleted after the new system has started.",
         "Pemasang menyimpan salinan kilang sistem baharu pada cakera (snapshot Btrfs baca sahaja). Reset System membuat sistem baharu daripada salinan itu, mengemas kininya dengan pakej yang dimuat turun, dan hanya apabila ia berjaya, meletakkan sistem baharu dan folder rumah kosong di tempat yang lama. Yang lama dipadam selepas sistem baharu dimulakan.")
     + H2("unavailable", "When Reset System is not possible", "Apabila Reset System tidak boleh digunakan")
     + UL(("The computer was installed with ext4 or XFS, or with manual partitions without the Btrfs layout of the installer.", "Komputer dipasang dengan ext4 atau XFS, atau dengan partisyen manual tanpa susun atur Btrfs pemasang."),
          ("The computer was installed with a version before Reset System existed (2026.11.07 and earlier): it has no factory copy.", "Komputer dipasang dengan versi sebelum Reset System wujud (2026.11.07 dan lebih awal): ia tiada salinan kilang."))
     + P("In both cases, Reset System says so. To start fresh, " + A("installation.html", "install Choutes Project again", "pasang Choutes Project semula") + " from the installation medium.",
         "Dalam kedua-dua kes, Reset System memberitahunya. Untuk bermula semula, " + A("installation.html", "install Choutes Project again", "pasang Choutes Project semula") + " daripada media pemasangan."),
     "reset system factory erase fresh start over restore reinstall wipe snapshot btrfs")
