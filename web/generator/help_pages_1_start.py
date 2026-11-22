# Choutes Project wiki, part 1: Getting started.
# Facts come from the Choutes Project sources: choutes-calamares-config (installer), choutes-iso
# (image), choutes-pkgs (packages). Executed by wiki.py.

page("system-requirements", "start", "System requirements", "Keperluan sistem",
     "What a computer needs to run Choutes Project, and how to check it before you install.",
     "Apa yang diperlukan oleh komputer untuk menjalankan Choutes Project, dan cara menyemaknya sebelum memasang.",
     TABLE([("", ""), ("Minimum", "Minimum"), ("Recommended", "Disyorkan")], [
         [("Processor", "Pemproses"),
          ("64-bit (x86-64) with 2 cores", "64-bit (x86-64) dengan 2 teras"),
          ("4 cores or more with x86-64-v2: Intel Core i5 8th generation, AMD Ryzen 5 2000 series, or newer", "4 teras atau lebih dengan x86-64-v2: Intel Core i5 generasi ke-8, AMD Ryzen 5 siri 2000 atau lebih baharu")],
         [("Memory", "Memori"), ("4 GB (the installer itself needs 3 GB)", "4 GB (pemasang sendiri memerlukan 3 GB)"), ("8 GB; 16 GB for recent games", "8 GB; 16 GB untuk permainan terkini")],
         [("Storage", "Storan"), ("40 GB (checked by the installer)", "40 GB (disemak oleh pemasang)"), ("250 GB or more on an SSD", "250 GB atau lebih pada SSD")],
         [("Graphics", "Grafik"),
          ("OpenGL 3.3: Intel HD Graphics 2000, AMD Radeon HD 5000, NVIDIA GeForce 400, or newer", "OpenGL 3.3: Intel HD Graphics 2000, AMD Radeon HD 5000, NVIDIA GeForce 400 atau lebih baharu"),
          ("Vulkan 1.3: AMD Radeon RX 400 series, Intel Iris Xe or Arc, NVIDIA GeForce GTX 16 or RTX 20 series, or newer",
           "Vulkan 1.3: AMD Radeon siri RX 400, Intel Iris Xe atau Arc, NVIDIA GeForce siri GTX 16 atau RTX 20 atau lebih baharu")],
         [("Display", "Paparan"), ("1366 &times; 768", "1366 &times; 768"), ("1920 &times; 1080 or more", "1920 &times; 1080 atau lebih")],
         [("Internet", "Internet"), ("Not needed for the installation", "Tidak diperlukan untuk pemasangan"), ("Broadband, for updates, Software, and the NVIDIA driver", "Jalur lebar, untuk kemas kini, Software dan pemacu NVIDIA")],
         [("Firmware", "Perisian tegar"), ("UEFI or BIOS; Secure Boot turned off", "UEFI atau BIOS; Secure Boot dimatikan"), ("UEFI", "UEFI")],
         [("Installation medium", "Media pemasangan"), ("USB drive of 8 GB (everything on it is erased)", "Pemacu USB 8 GB (semua kandungannya dipadam)"), ("USB 3 drive of 16 GB", "Pemacu USB 3 sebanyak 16 GB")],
     ])
     + H2("processor", "Processor and kernel", "Pemproses dan kernel")
     + P("Choutes Project has its own kernels, built from linux-tkg. The newest one, <code>linux-choutesproject</code>, is built for <strong>x86-64-v3</strong>: Intel Haswell and newer, and AMD Ryzen and newer (it needs the instructions AVX2, BMI2, and FMA). Older 64-bit processors, including those without AVX2, use <code>linux-choutesproject-lts</code>, which is built for every 64-bit x86 processor. Choutes Project picks the kernel that matches the processor.",
         "Choutes Project mempunyai kernel sendiri, dibina daripada linux-tkg. Yang terbaharu, <code>linux-choutesproject</code>, dibina untuk <strong>x86-64-v3</strong>: Intel Haswell dan lebih baharu, serta AMD Ryzen dan lebih baharu (ia memerlukan arahan AVX2, BMI2 dan FMA). Pemproses 64-bit yang lebih lama, termasuk yang tiada AVX2, menggunakan <code>linux-choutesproject-lts</code>, yang dibina untuk setiap pemproses x86 64-bit. Choutes Project memilih kernel yang sepadan dengan pemproses.")
     + P("To check a processor from another Linux system, run:", "Untuk menyemak pemproses dari sistem Linux lain, jalankan:")
     + CODE("/lib/ld-linux-x86-64.so.2 --help | grep x86-64-v")
     + P("The line <code>x86-64-v3 (supported, searched)</code> means the processor can use the newest kernel. If only <code>x86-64-v2</code> or <code>x86-64</code> is listed as supported, the long-term kernel is used.",
         "Baris <code>x86-64-v3 (supported, searched)</code> bermaksud pemproses boleh menggunakan kernel terbaharu. Jika hanya <code>x86-64-v2</code> atau <code>x86-64</code> disenaraikan sebagai disokong, kernel jangka panjang digunakan.")
     + H2("memory", "Memory", "Memori")
     + P("Choutes Project uses <strong>zram</strong>: compressed memory used as swap, as large as the memory of the computer (at most 8 GB). Because zstd compresses about three to one, a computer with 4 GB has noticeably more room before programs slow down. 8 GB is recommended for a browser with many tabs and most games, and 16 GB for recent games.",
         "Choutes Project menggunakan <strong>zram</strong>: memori termampat yang digunakan sebagai swap, sebesar memori komputer (paling banyak 8 GB). Oleh sebab zstd memampatkan kira-kira tiga kepada satu, komputer 4 GB mempunyai lebih banyak ruang sebelum program menjadi perlahan. 8 GB disyorkan untuk pelayar dengan banyak tab dan kebanyakan permainan, dan 16 GB untuk permainan terkini.")
     + H2("graphics", "Graphics", "Grafik")
     + UL(("<strong>AMD and Intel</strong>: the open-source Mesa drivers (OpenGL, Vulkan, video decoding) are included and work from the first start.",
           "<strong>AMD dan Intel</strong>: pemacu sumber terbuka Mesa (OpenGL, Vulkan, penyahkodan video) disertakan dan berfungsi sejak permulaan pertama."),
          ("<strong>NVIDIA</strong>: Choutes Project starts with the open-source Nouveau driver. After the installation, Drivers installs the NVIDIA driver with an internet connection: the driver with the open kernel modules for GeForce GTX 16, RTX 20, and newer, and the 580 legacy driver for GeForce 900 and 10 series. Older cards stay on Nouveau.",
           "<strong>NVIDIA</strong>: Choutes Project bermula dengan pemacu sumber terbuka Nouveau. Selepas pemasangan, Drivers memasang pemacu NVIDIA dengan sambungan internet: pemacu dengan modul kernel terbuka untuk GeForce GTX 16, RTX 20 dan lebih baharu, dan pemacu legasi 580 untuk GeForce siri 900 dan 10. Kad yang lebih lama kekal dengan Nouveau."),
          ("<strong>Two graphics processors</strong> (most gaming laptops): Choutes Project notices them during the installation, and Plasma can start an application on the dedicated one.",
           "<strong>Dua pemproses grafik</strong> (kebanyakan komputer riba permainan): Choutes Project mengesannya semasa pemasangan, dan Plasma boleh memulakan aplikasi pada pemproses grafik khusus."))
     + H2("firmware", "Firmware and Secure Boot", "Perisian tegar dan Secure Boot")
     + P("Choutes Project starts on computers with UEFI and on older computers with BIOS (legacy). Secure Boot is not supported yet: turn it off in the firmware settings. See " + A("before-installing.html", "Before you install", "Sebelum memasang") + ".",
         "Choutes Project boleh dimulakan pada komputer UEFI dan komputer lama dengan BIOS (legasi). Secure Boot belum disokong: matikan dalam tetapan perisian tegar. Lihat " + A("before-installing.html", "Before you install", "Sebelum memasang") + ".")
     + H2("vm", "Virtual machines", "Mesin maya")
     + P("Choutes Project runs in QEMU/KVM (also GNOME Boxes and virt-manager), VirtualBox, and VMware. The guest tools of these programs are on the installation medium; the installer keeps only those of the virtual machine in use and removes them all on real hardware. Give the virtual machine at least 4 GB of memory, 40 GB of disk, UEFI firmware when it is offered, and 3D acceleration.",
         "Choutes Project boleh dijalankan dalam QEMU/KVM (termasuk GNOME Boxes dan virt-manager), VirtualBox dan VMware. Alat tetamu program-program ini ada pada media pemasangan; pemasang hanya menyimpan alat untuk mesin maya yang digunakan dan membuang semuanya pada perkakasan sebenar. Berikan mesin maya sekurang-kurangnya 4 GB memori, cakera 40 GB, perisian tegar UEFI jika ada, dan pecutan 3D."),
     "cpu processor x86-64-v2 sse4.2 ram memory zram disk storage gpu graphics uefi bios secure boot usb virtualbox vmware qemu kvm nvidia amd intel laptop")

page("download", "start", "Download and check the image", "Muat turun dan semak imej",
     "Get the Choutes Project image from the official website and make sure the download is complete.",
     "Dapatkan imej Choutes Project dari laman web rasmi dan pastikan muat turun lengkap.",
     H2("get", "Get the image", "Dapatkan imej")
     + P(f'Download Choutes Project only from the {A(SITE + "download.html", "Download page of choutes.com", "halaman Muat turun choutes.com")}. It shows the size and the SHA-256 checksum of the image. The image is named after the release date and channel, for example <code>choutes-project-2026.11.14-stable-x86_64.iso</code>.',
         f'Muat turun Choutes Project hanya dari {A(SITE + "download.html", "Download page of choutes.com", "halaman Muat turun choutes.com")}. Halaman itu menunjukkan saiz dan checksum SHA-256 imej. Imej dinamakan mengikut tarikh keluaran dan saluran, contohnya <code>choutes-project-2026.11.14-stable-x86_64.iso</code>.')
     + NOTE("warn", "Images from other websites can be changed or unsafe. The only official source of Choutes Project is choutes.com.",
            "Imej dari laman web lain mungkin telah diubah atau tidak selamat. Satu-satunya sumber rasmi Choutes Project ialah choutes.com.")
     + H2("check", "Check the SHA-256 checksum", "Semak checksum SHA-256")
     + P("A download can be cut off or damaged without an error message. The SHA-256 checksum is a fingerprint of the file: when yours is the same as the one on the Download page, the image is complete and unchanged. If they differ, download the image again before you write it to a USB drive.",
         "Muat turun boleh terputus atau rosak tanpa mesej ralat. Checksum SHA-256 ialah cap jari fail: jika checksum anda sama dengan yang di halaman Muat turun, imej lengkap dan tidak berubah. Jika berbeza, muat turun imej sekali lagi sebelum menulisnya ke pemacu USB.")
     + H3("Windows (PowerShell)", "Windows (PowerShell)")
     + P("Open PowerShell in the folder of the download (Shift + right-click in the folder, Open PowerShell window here) and run:",
         "Buka PowerShell dalam folder muat turun (Shift + klik kanan dalam folder, Open PowerShell window here) dan jalankan:")
     + CODE("Get-FileHash .\\choutes-project-2026.11.14-stable-x86_64.iso -Algorithm SHA256")
     + H3("Linux", "Linux")
     + CODE("sha256sum choutes-project-2026.11.14-stable-x86_64.iso")
     + H3("macOS", "macOS")
     + CODE("shasum -a 256 choutes-project-2026.11.14-stable-x86_64.iso")
     + P("The checksum is not case-sensitive: <code>E63B…</code> and <code>e63b…</code> are the same.",
         "Checksum tidak sensitif huruf besar kecil: <code>E63B…</code> dan <code>e63b…</code> adalah sama.")
     + H2("old", "Older versions", "Versi lama")
     + P("Only the newest image is offered. You never need an older one: an installed system is brought up to date in Software.",
         "Hanya imej terbaharu ditawarkan. Anda tidak perlukan yang lama: sistem yang dipasang dikemas kini dalam Software."),
     "iso image sha256 checksum hash verify download powershell")

page("usb", "start", "Create a USB installation drive", "Cipta pemacu USB pemasangan",
     "Write the Choutes Project image to a USB drive so that a computer can start from it.",
     "Tulis imej Choutes Project ke pemacu USB supaya komputer boleh dimulakan daripadanya.",
     NOTE("warn", "Writing the image erases everything on the USB drive. Copy what you want to keep first.",
          "Menulis imej akan memadam semua kandungan pemacu USB. Salin dahulu apa yang ingin anda simpan.")
     + P("The image is a hybrid image: written as a whole to a USB drive, it starts on UEFI and on BIOS computers. Copying the .iso file onto a drive like a normal file does not work.",
         "Imej ini ialah imej hibrid: apabila ditulis sepenuhnya ke pemacu USB, ia boleh dimulakan pada komputer UEFI dan BIOS. Menyalin fail .iso ke pemacu seperti fail biasa tidak berfungsi.")
     + H2("etcher", "balenaEtcher (Windows, macOS, Linux)", "balenaEtcher (Windows, macOS, Linux)")
     + STEPS(("Open balenaEtcher", "Buka balenaEtcher", "Download it from balena.io/etcher and open it.", "Muat turun dari balena.io/etcher dan bukanya."),
             ("Flash from file", "Flash from file", "Choose the Choutes Project image.", "Pilih imej Choutes Project."),
             ("Select target", "Select target", "Choose the USB drive. Check its name and size: the wrong drive is erased too.", "Pilih pemacu USB. Semak nama dan saiznya: pemacu yang salah turut dipadam."),
             ("Flash", "Flash", "Wait until it has written and validated the drive, then remove the drive.", "Tunggu sehingga ia selesai menulis dan mengesahkan pemacu, kemudian cabut pemacu."))
     + H2("rufus", "Rufus (Windows)", "Rufus (Windows)")
     + STEPS(("Choose the drive and the image", "Pilih pemacu dan imej", "Open Rufus, choose the USB drive under Device, and the Choutes Project image with SELECT.",
              "Buka Rufus, pilih pemacu USB di bawah Device, dan imej Choutes Project dengan SELECT."),
             ("Start", "Start", "Press START.", "Tekan START."),
             ("DD Image mode", "DD Image mode", "When Rufus asks how to write the image, choose <strong>Write in DD Image mode</strong>. The ISO mode does not start Choutes Project.",
              "Apabila Rufus bertanya cara menulis imej, pilih <strong>Write in DD Image mode</strong>. Mod ISO tidak dapat memulakan Choutes Project."))
     + H2("ventoy", "Ventoy", "Ventoy")
     + P("A Ventoy drive can hold the Choutes Project image as a normal file. On UEFI computers, the default <strong>Boot in normal mode</strong> may stop before the installer starts: the boot logo stays on the screen, and " + KBD("Esc") + " shows a prompt <code>[rootfs ~]#</code> with the message <code>sh: can't access tty</code>.",
         "Pemacu Ventoy boleh menyimpan imej Choutes Project sebagai fail biasa. Pada komputer UEFI, pilihan lalai <strong>Boot in normal mode</strong> mungkin berhenti sebelum pemasang bermula: logo but kekal di skrin, dan " + KBD("Esc") + " menunjukkan gesaan <code>[rootfs ~]#</code> dengan mesej <code>sh: can't access tty</code>.")
     + STEPS(("Choose grub2 mode", "Pilih mod grub2", "In the Ventoy menu, choose the Choutes Project image, then <strong>Boot in grub2 mode</strong> instead of normal mode.",
              "Dalam menu Ventoy, pilih imej Choutes Project, kemudian <strong>Boot in grub2 mode</strong> dan bukan normal mode."),
             ("Still stops?", "Masih berhenti?", "Write the image to the drive with balenaEtcher, or with Rufus in DD Image mode (above). The installer then starts on every computer that can start from USB.",
              "Tulis imej ke pemacu dengan balenaEtcher, atau dengan Rufus dalam DD Image mode (di atas). Pemasang kemudian bermula pada setiap komputer yang boleh dimulakan daripada USB."))
     + H2("linux", "Linux", "Linux")
     + P("In GNOME Disks, choose the USB drive, open the menu of the drive (the three dots), choose <strong>Restore Disk Image</strong>, and choose the image. In a terminal, find the drive with <code>lsblk</code> (for example <code>/dev/sdb</code>) and write the image to the whole drive, not to a partition such as <code>/dev/sdb1</code>:",
         "Dalam GNOME Disks, pilih pemacu USB, buka menu pemacu (tiga titik), pilih <strong>Restore Disk Image</strong> dan pilih imej. Dalam terminal, cari pemacu dengan <code>lsblk</code> (contohnya <code>/dev/sdb</code>) dan tulis imej ke seluruh pemacu, bukan ke partisyen seperti <code>/dev/sdb1</code>:")
     + CODE("lsblk -d -o NAME,SIZE,MODEL\nsudo dd if=choutes-project-2026.11.14-stable-x86_64.iso of=/dev/sdX bs=4M status=progress oflag=sync")
     + NOTE("warn", "Replace /dev/sdX with your USB drive. A wrong name erases another disk.",
            "Gantikan /dev/sdX dengan pemacu USB anda. Nama yang salah akan memadam cakera lain.")
     + H2("macos", "macOS", "macOS")
     + P("Use balenaEtcher (above).", "Gunakan balenaEtcher (di atas).")
     + H2("reuse", "Use the drive normally again", "Gunakan pemacu seperti biasa semula")
     + P("After the installation, the USB drive keeps the Choutes Project image. To use it for files again, format it, for example with GNOME Disks (Format Disk, then create a partition) or with Windows Disk Management.",
         "Selepas pemasangan, pemacu USB masih mengandungi imej Choutes Project. Untuk menggunakannya bagi fail semula, format pemacu, contohnya dengan GNOME Disks (Format Disk, kemudian cipta partisyen) atau Windows Disk Management."),
     "usb flash drive etcher rufus dd image mode gnome disks write lsblk hybrid format ventoy grub2 mode normal mode rootfs can't access tty")

page("before-installing", "start", "Before you install", "Sebelum memasang",
     "Back up your files and prepare the firmware and, for dual boot, Windows.",
     "Sandarkan fail anda dan sediakan perisian tegar dan, untuk dwi-but, Windows.",
     H2("backup", "Back up your files", "Sandarkan fail anda")
     + P("Installing an operating system changes the disk. Copy your important files to another drive or to the cloud first, also when you install alongside another system.",
         "Memasang sistem pengendalian mengubah cakera. Salin dahulu fail penting anda ke pemacu lain atau ke awan, walaupun anda memasang bersebelahan sistem lain.")
     + H2("firmware", "Firmware settings", "Tetapan perisian tegar")
     + P("Open the firmware settings (often F2, Del, F10, or Esc right after you turn the computer on; on Windows 11 also Settings &gt; System &gt; Recovery &gt; Advanced startup &gt; UEFI Firmware Settings).",
         "Buka tetapan perisian tegar (selalunya F2, Del, F10 atau Esc sejurus selepas komputer dihidupkan; pada Windows 11 juga Settings &gt; System &gt; Recovery &gt; Advanced startup &gt; UEFI Firmware Settings).")
     + UL(("<strong>Secure Boot</strong>: turn it off. Choutes Project does not start with Secure Boot turned on.", "<strong>Secure Boot</strong>: matikan. Choutes Project tidak boleh dimulakan dengan Secure Boot dihidupkan."),
          ("<strong>Boot mode</strong>: keep UEFI if the computer has it. Install in the same mode as the other system for dual boot (UEFI with UEFI).", "<strong>Mod but</strong>: kekalkan UEFI jika komputer mempunyainya. Pasang dalam mod yang sama dengan sistem lain untuk dwi-but (UEFI dengan UEFI)."),
          ("<strong>SATA mode</strong>: if the installer finds no disk, change Intel RST, RAID, or Optane to <strong>AHCI</strong>. Windows needs preparation for this change; ask on Discord first if Windows is installed.", "<strong>Mod SATA</strong>: jika pemasang tidak menjumpai cakera, tukar Intel RST, RAID atau Optane kepada <strong>AHCI</strong>. Windows memerlukan persediaan untuk perubahan ini; tanya di Discord dahulu jika Windows dipasang."))
     + NOTE("info", "Older UEFI computers (around 2011 to 2013): if the boot logo stays on the screen, see " + A("troubleshooting.html#logo-stays", "Troubleshooting", "Penyelesaian masalah") + ". With Ventoy, choose Boot in grub2 mode; see " + A("usb.html#ventoy", "Ventoy", "Ventoy") + ".",
            "Komputer UEFI lama (sekitar 2011 hingga 2013): jika logo but kekal di skrin, lihat " + A("troubleshooting.html#logo-stays", "Troubleshooting", "Penyelesaian masalah") + ". Dengan Ventoy, pilih Boot in grub2 mode; lihat " + A("usb.html#ventoy", "Ventoy", "Ventoy") + ".")
     + H2("windows", "With Windows on the same computer", "Dengan Windows pada komputer yang sama")
     + STEPS(("Turn off Fast Startup", "Matikan Fast Startup", "Control Panel &gt; Power Options &gt; Choose what the power buttons do &gt; Change settings that are currently unavailable, then clear Turn on fast startup. Otherwise Windows leaves its disk locked, and its time and files can be wrong after switching systems.",
              "Control Panel &gt; Power Options &gt; Choose what the power buttons do &gt; Change settings that are currently unavailable, kemudian kosongkan Turn on fast startup. Jika tidak, Windows membiarkan cakeranya terkunci, dan masa serta failnya boleh menjadi salah selepas bertukar sistem."),
             ("Save the BitLocker recovery key", "Simpan kunci pemulihan BitLocker", "If the Windows disk is encrypted with BitLocker (Device encryption), save the recovery key first (account.microsoft.com/devices/recoverykey). Windows can ask for it after a new system is installed.",
              "Jika cakera Windows disulitkan dengan BitLocker (Device encryption), simpan kunci pemulihan dahulu (account.microsoft.com/devices/recoverykey). Windows boleh memintanya selepas sistem baharu dipasang."),
             ("Make room, if you like", "Sediakan ruang, jika mahu", "The installer can shrink the Windows partition by itself (Install alongside). You can also do it first in Windows: Disk Management, right-click the Windows partition, Shrink Volume.",
              "Pemasang boleh mengecilkan partisyen Windows sendiri (Install alongside). Anda juga boleh melakukannya dahulu dalam Windows: Disk Management, klik kanan partisyen Windows, Shrink Volume."))
     + H2("power", "Power and internet", "Kuasa dan internet")
     + P("Connect a laptop to its charger; the installer reminds you when it runs on battery. An internet connection is strongly recommended: online, Choutes Project is installed with the newest fixes.",
         "Sambungkan komputer riba ke pengecasnya; pemasang mengingatkan anda jika ia berjalan menggunakan bateri. Sambungan internet sangat disyorkan: dalam talian, Choutes Project dipasang bersama pembaikan terbaharu."),
     "before install backup firmware bios uefi secure boot csm legacy ahci raid rst optane windows fast startup bitlocker shrink dual boot battery")

page("installation", "start", "Install Choutes Project", "Pasang Choutes Project",
     "Start the computer from the USB drive and go through the installer, page by page.",
     "Mulakan komputer daripada pemacu USB dan lalui pemasang, halaman demi halaman.",
     H2("boot", "Start from the USB drive", "Mulakan daripada pemacu USB")
     + P("Plug in the USB drive, restart, and press the key of the boot menu right after the computer turns on, often F12, F11, F8, or Esc (Dell and Lenovo F12, HP F9, ASUS F8 or Esc, Acer F12, MSI F11). Choose the USB drive; on UEFI computers it can appear twice: choose the entry with UEFI.",
         "Pasang pemacu USB, mulakan semula dan tekan kekunci menu but sejurus selepas komputer dihidupkan, selalunya F12, F11, F8 atau Esc (Dell dan Lenovo F12, HP F9, ASUS F8 atau Esc, Acer F12, MSI F11). Pilih pemacu USB; pada komputer UEFI ia boleh muncul dua kali: pilih entri dengan UEFI.")
     + P("The Choutes Project boot splash appears, and the installer opens by itself. The live system never dims, turns off the screen, or goes to sleep while the installer is open. Nothing is written to your disk until you confirm it on the Summary page.",
         "Skrin but Choutes Project muncul, dan pemasang dibuka dengan sendirinya. Sistem langsung tidak akan malapkan atau mematikan skrin, atau tidur, semasa pemasang dibuka. Tiada apa ditulis ke cakera anda sehingga anda mengesahkannya di halaman Summary.")
     + H2("welcome", "1. Welcome", "1. Selamat datang")
     + P("Choose the language of the installer. The installer checks that the computer has at least 40 GB of storage and 3 GB of memory, and whether a laptop is connected to power. When something is not ideal, it says so; when the computer cannot run Choutes Project, it tells you why.",
         "Pilih bahasa pemasang. Pemasang menyemak bahawa komputer mempunyai sekurang-kurangnya 40 GB storan dan 3 GB memori, dan sama ada komputer riba disambungkan ke kuasa. Jika ada yang kurang sesuai, ia memberitahu anda; jika komputer tidak boleh menjalankan Choutes Project, ia memberitahu sebabnya.")
     + H2("internet", "2. Internet", "2. Internet")
     + P("Choose a Wi-Fi network on the right and type its password, or plug in a network cable. <strong>Online (recommended)</strong>, the newest fixes and improvements are installed together with Choutes Project, before its first start.",
         "Pilih rangkaian Wi-Fi di sebelah kanan dan taip kata laluannya, atau pasang kabel rangkaian. <strong>Online (recommended)</strong>, pembaikan dan penambahbaikan terbaharu dipasang bersama Choutes Project, sebelum permulaan pertamanya.")
     + P("<strong>Offline</strong> is possible with <strong>Stay Offline Anyway</strong>: only the versions on the installation medium are installed, and problems that are already fixed online may show up until the first update. Connect any time later, and Software brings Choutes Project up to date.",
         "<strong>Offline</strong> boleh dipilih dengan <strong>Stay Offline Anyway</strong>: hanya versi pada media pemasangan dipasang, dan masalah yang sudah dibaiki dalam talian mungkin muncul sehingga kemas kini pertama. Sambung bila-bila masa kemudian, dan Software mengemas kini Choutes Project.")
     + NOTE("info", "The multimedia codecs for common audio and video formats are always installed; there is no separate choice for them.",
            "Codec multimedia untuk format audio dan video biasa sentiasa dipasang; tiada pilihan berasingan untuknya.")
     + H2("location", "3. Location", "3. Lokasi")
     + P("Choose your region and time zone on the map, and the language and formats (dates, numbers) of the new system.",
         "Pilih wilayah dan zon waktu anda pada peta, serta bahasa dan format (tarikh, nombor) sistem baharu.")
     + H2("keyboard", "4. Keyboard", "4. Papan kekunci")
     + P("Choose the keyboard model and layout, and try it in the text field.",
         "Pilih model dan susun atur papan kekunci, dan cuba dalam ruang teks.")
     + H2("partitions", "5. Partitions", "5. Partisyen")
     + P("Choose the disk at the top, then how to use it:", "Pilih cakera di bahagian atas, kemudian cara menggunakannya:")
     + TABLE([("Choice", "Pilihan"), ("What happens", "Apa yang berlaku")], [
         [("Erase disk", "Erase disk"), ("Everything on the disk is removed and Choutes Project uses all of it. Recommended on an empty disk or a disk only for Choutes Project.", "Semua kandungan cakera dibuang dan Choutes Project menggunakan seluruhnya. Disyorkan untuk cakera kosong atau cakera khas untuk Choutes Project.")],
         [("Install alongside", "Install alongside"), ("Another system (for example Windows) is kept. Drag the divider to choose the size of each; the other partition is shrunk.", "Sistem lain (contohnya Windows) dikekalkan. Seret pembahagi untuk memilih saiz masing-masing; partisyen lain dikecilkan.")],
         [("Replace a partition", "Replace a partition"), ("Choutes Project replaces one partition you choose; the others are kept.", "Choutes Project menggantikan satu partisyen yang anda pilih; yang lain dikekalkan.")],
         [("Manual partitioning", "Manual partitioning"), ("You create and choose the partitions yourself (for experienced users).", "Anda mencipta dan memilih partisyen sendiri (untuk pengguna berpengalaman).")],
     ])
     + H3("Options below the choices", "Pilihan di bawah pilihan utama")
     + UL(("<strong>File system</strong>: Btrfs (default and recommended: snapshots before and after every update, compression, and " + A("reset-system.html", "Reset System") + "), ext4, or XFS (no snapshots and no Reset System).", "<strong>Sistem fail</strong>: Btrfs (lalai dan disyorkan: snapshot sebelum dan selepas setiap kemas kini, pemampatan, dan " + A("reset-system.html", "Reset System") + "), ext4 atau XFS (tiada snapshot dan tiada Reset System)."),
          ("<strong>Swap</strong>: No swap (default; Choutes Project uses zram in memory), Swap (with Hibernate) for a swap partition as large as the memory, or Swap to file.", "<strong>Swap</strong>: No swap (lalai; Choutes Project menggunakan zram dalam memori), Swap (with Hibernate) untuk partisyen swap sebesar memori, atau Swap to file."),
          ("<strong>Encrypt system</strong>: the system is encrypted with a passphrase that you type at every start, before Choutes Project starts. Without the passphrase, nobody can read the disk, also not you: keep it safe.", "<strong>Encrypt system</strong>: sistem disulitkan dengan frasa laluan yang anda taip pada setiap permulaan, sebelum Choutes Project dimulakan. Tanpa frasa laluan, tiada sesiapa boleh membaca cakera, termasuk anda: simpan dengan selamat."))
     + H3("Manual partitioning", "Partisyen manual")
     + UL(("UEFI: an EFI system partition of at least 512 MB, FAT32, mounted at <code>/boot/efi</code>, with the boot flag. An existing one (of Windows) can be used without formatting it.", "UEFI: partisyen sistem EFI sekurang-kurangnya 512 MB, FAT32, dilekapkan di <code>/boot/efi</code>, dengan bendera boot. Partisyen sedia ada (milik Windows) boleh digunakan tanpa memformatnya."),
          ("BIOS on a GPT disk: a BIOS boot partition of 8 MB, unformatted, with the bios_grub flag.", "BIOS pada cakera GPT: partisyen BIOS boot sebanyak 8 MB, tidak diformat, dengan bendera bios_grub."),
          ("A root partition <code>/</code> of at least 40 GB, preferably Btrfs. On Btrfs, Choutes Project creates the subvolumes @ (/), @home (/home), @cache (/var/cache), and @log (/var/log), mounted with zstd compression and noatime.", "Partisyen akar <code>/</code> sekurang-kurangnya 40 GB, sebaiknya Btrfs. Pada Btrfs, Choutes Project mencipta subvolume @ (/), @home (/home), @cache (/var/cache) dan @log (/var/log), dilekapkan dengan pemampatan zstd dan noatime."))
     + H2("summary", "6. Summary and installation", "6. Ringkasan dan pemasangan")
     + P("Check the summary: it lists every change of the disks. Choose Install and confirm. Nothing is changed before this point. While it installs, a slideshow shows what Choutes Project offers.",
         "Semak ringkasan: ia menyenaraikan setiap perubahan pada cakera. Pilih Install dan sahkan. Tiada apa diubah sebelum titik ini. Semasa pemasangan, tayangan slaid menunjukkan apa yang ditawarkan Choutes Project.")
     + P("The installer then copies the system with the kernel that matches the processor and the Arch Linux LTS kernel (as a fallback), installs the updates when you are online, makes the boot images with the boot splash, and adapts the system to the computer: it keeps only the processor microcode of your processor (Intel or AMD), removes the guest tools of virtual machines on real hardware, prepares laptops with two graphics processors, turns on a weekly TRIM for SSDs, and installs the GRUB boot loader. When it finds another system such as Windows, the boot menu is shown at every start. On Btrfs, it keeps a factory copy of the new system for Reset System as its last step.",
         "Pemasang kemudian menyalin sistem dengan kernel yang sepadan dengan pemproses dan kernel LTS Arch Linux (sebagai sandaran), memasang kemas kini jika anda dalam talian, membuat imej but dengan skrin but, dan menyesuaikan sistem dengan komputer: ia hanya menyimpan mikrokod pemproses anda (Intel atau AMD), membuang alat tetamu mesin maya pada perkakasan sebenar, menyediakan komputer riba dengan dua pemproses grafik, menghidupkan TRIM mingguan untuk SSD, dan memasang pemuat but GRUB. Apabila ia menjumpai sistem lain seperti Windows, menu but ditunjukkan pada setiap permulaan. Pada Btrfs, ia menyimpan salinan kilang sistem baharu untuk Reset System sebagai langkah terakhir.")
     + H2("finish", "7. Finish", "7. Selesai")
     + P("When the installation is complete, the computer restarts by itself after 15 seconds, while the Choutes Project mascot celebrates. Take out the USB drive once the screen turns dark. <strong>Restart Now</strong> restarts at once.",
         "Apabila pemasangan selesai, komputer dimulakan semula dengan sendirinya selepas 15 saat, sambil maskot Choutes Project meraikannya. Cabut pemacu USB apabila skrin menjadi gelap. <strong>Restart Now</strong> memulakan semula serta-merta.")
     + NOTE("tip", "The installer does not create an account. Your account is created at the first start of the installed system; see " + A("first-start.html", "The first start", "Permulaan pertama") + ".",
            "Pemasang tidak mencipta akaun. Akaun anda dicipta semasa permulaan pertama sistem yang dipasang; lihat " + A("first-start.html", "The first start", "Permulaan pertama") + ".")
     + H2("failed", "When the installation fails", "Apabila pemasangan gagal")
     + P(f'The last page says what went wrong, and the computer does not restart. Nothing on other disks is touched. Ask on the {A(DISCORD, "Choutes Project Discord server", "pelayan Discord Choutes Project")} with a photo of the message and the file <code>installation.log</code> from the home folder of the live system (copy it to another USB drive).',
         f'Halaman terakhir menyatakan apa yang tidak kena, dan komputer tidak dimulakan semula. Cakera lain tidak disentuh. Tanya di {A(DISCORD, "Choutes Project Discord server", "pelayan Discord Choutes Project")} dengan gambar mesej dan fail <code>installation.log</code> dari folder rumah sistem langsung (salin ke pemacu USB lain).'),
     "install installer calamares boot menu key f12 secure boot dual boot windows alongside erase disk replace manual partition btrfs ext4 xfs swap hibernate encryption luks efi subvolume codecs online offline wifi restart countdown log linux-choutesproject linux-tkg lts factory")

page("dual-boot", "start", "Dual boot with Windows", "Dwi-but dengan Windows",
     "Keep Windows and Choutes Project on one computer and choose at every start.",
     "Kekalkan Windows dan Choutes Project pada satu komputer dan pilih pada setiap permulaan.",
     H2("install", "Install alongside Windows", "Pasang bersebelahan Windows")
     + STEPS(("Prepare Windows", "Sediakan Windows", "Turn off Fast Startup and save the BitLocker recovery key; see " + A("before-installing.html", "Before you install", "Sebelum memasang") + ".",
              "Matikan Fast Startup dan simpan kunci pemulihan BitLocker; lihat " + A("before-installing.html", "Before you install", "Sebelum memasang") + "."),
             ("Install alongside", "Install alongside", "On the Partitions page, choose the disk of Windows, then Install alongside, and drag the divider: at least 40 GB for Choutes Project, more for games.",
              "Di halaman Partitions, pilih cakera Windows, kemudian Install alongside, dan seret pembahagi: sekurang-kurangnya 40 GB untuk Choutes Project, lebih untuk permainan."),
             ("Finish the installation", "Selesaikan pemasangan", "Choutes Project uses the EFI partition of Windows for its boot loader, next to the Windows boot manager.",
              "Choutes Project menggunakan partisyen EFI Windows untuk pemuat butnya, bersebelahan pengurus but Windows."))
     + P("A second disk only for Choutes Project is the safest way: choose that disk and Erase disk. Each system then keeps its own disk.",
         "Cakera kedua khas untuk Choutes Project ialah cara paling selamat: pilih cakera itu dan Erase disk. Setiap sistem kemudian mempunyai cakeranya sendiri.")
     + H2("choose", "Choose the system at every start", "Pilih sistem pada setiap permulaan")
     + P("When the installer finds Windows, the boot menu is shown for 5 seconds at every start, with Choutes Project first and Windows Boot Manager below. Use the arrow keys and Enter.",
         "Apabila pemasang menjumpai Windows, menu but ditunjukkan selama 5 saat pada setiap permulaan, dengan Choutes Project di atas dan Windows Boot Manager di bawah. Gunakan kekunci anak panah dan Enter.")
     + H2("time", "The clock is wrong in Windows", "Jam salah dalam Windows")
     + P("Windows keeps local time in the hardware clock, Linux keeps UTC, so the clock of one of them can be hours off after switching. The simplest fix is to let Choutes Project use local time too:",
         "Windows menyimpan waktu tempatan dalam jam perkakasan, Linux menyimpan UTC, jadi jam salah satu sistem boleh berbeza beberapa jam selepas bertukar. Cara paling mudah ialah membiarkan Choutes Project juga menggunakan waktu tempatan:")
     + CODE("sudo timedatectl set-local-rtc 1 --adjust-system-clock")
     + H2("order", "Windows starts directly after a Windows update", "Windows dimulakan terus selepas kemas kini Windows")
     + P("A large Windows update can put Windows Boot Manager first again. Open the boot menu of the firmware once (F12, F11, F8, or Esc) and choose Choutes Project, or move it to the first place under Boot Order in the firmware settings.",
         "Kemas kini Windows yang besar boleh meletakkan Windows Boot Manager di tempat pertama semula. Buka menu but perisian tegar sekali (F12, F11, F8 atau Esc) dan pilih Choutes Project, atau alihkannya ke tempat pertama di bawah Boot Order dalam tetapan perisian tegar.")
     + H2("files", "Windows files in Choutes Project", "Fail Windows dalam Choutes Project")
     + P("Dolphin shows the Windows partition under Devices; click it to open it (NTFS is supported). With Fast Startup turned on in Windows, the partition can only be read, not changed.",
         "Dolphin menunjukkan partisyen Windows di bawah Devices; klik untuk membukanya (NTFS disokong). Jika Fast Startup dihidupkan dalam Windows, partisyen itu hanya boleh dibaca, bukan diubah."),
     "dual boot windows alongside boot menu grub windows boot manager time clock utc local rtc bitlocker fast startup ntfs efi boot order")

page("first-start", "start", "The first start", "Permulaan pertama",
     "Create your account, choose your look, and get to know your new desktop.",
     "Cipta akaun anda, pilih rupa anda dan kenali desktop baharu anda.",
     H2("setup", "Choutes Project Setup", "Choutes Project Setup")
     + P("At the first start, <strong>Choutes Project Setup</strong> welcomes you: <em>a few steps and your computer is ready</em>. Choose <strong>Begin Setup</strong>, then go through the language and keyboard, the network, and your account: your full name, a user name (small letters, for example <code>aina</code>), and a password.",
         "Pada permulaan pertama, <strong>Choutes Project Setup</strong> mengalu-alukan anda: <em>beberapa langkah dan komputer anda sedia</em>. Pilih <strong>Begin Setup</strong>, kemudian lalui bahasa dan papan kekunci, rangkaian, dan akaun anda: nama penuh, nama pengguna (huruf kecil, contohnya <code>aina</code>) dan kata laluan.")
     + P("The last step is the look: <strong>Dark</strong> or <strong>Light</strong>, and an accent colour (purple, blue, teal, green, amber, orange, red, or pink). You can change both any time in System Settings. Then the desktop starts.",
         "Langkah terakhir ialah rupa: <strong>Dark</strong> atau <strong>Light</strong>, dan warna aksen (ungu, biru, teal, hijau, ambar, oren, merah atau merah jambu). Anda boleh mengubah kedua-duanya bila-bila masa dalam System Settings. Kemudian desktop dimulakan.")
     + NOTE("warn", "Your password is also the administrator password of the computer (the root account is locked; administrators use sudo). It is asked for updates, drivers, and system changes. Keep it safe: it cannot be recovered.",
            "Kata laluan anda juga kata laluan pentadbir komputer (akaun root dikunci; pentadbir menggunakan sudo). Ia diminta untuk kemas kini, pemacu dan perubahan sistem. Simpan dengan selamat: ia tidak boleh dipulihkan.")
     + H2("welcome", "Welcome to Choutes Project", "Welcome to Choutes Project")
     + P("After you log in, <strong>Welcome</strong> shows your processor, graphics, and memory, and the first things to do: drivers, updates, applications, and gaming, each in a few steps. It opens at every login until you clear <strong>Show this window at login</strong>. Open it again from the application menu.",
         "Selepas anda log masuk, <strong>Welcome</strong> menunjukkan pemproses, grafik dan memori anda, serta perkara pertama yang perlu dilakukan: pemacu, kemas kini, aplikasi dan permainan, masing-masing dalam beberapa langkah. Ia dibuka pada setiap log masuk sehingga anda mengosongkan <strong>Show this window at login</strong>. Buka semula dari menu aplikasi.")
     + SHOT("welcome", "Welcome to Choutes Project", "Welcome to Choutes Project")
     + H2("next", "First things to do", "Perkara pertama yang perlu dilakukan")
     + STEPS(("Install the updates", "Pasang kemas kini", "Open Software, choose Updates, then Update All. See " + A("updates.html", "Updates", "Kemas kini") + ".",
              "Buka Software, pilih Updates, kemudian Update All. Lihat " + A("updates.html", "Updates", "Kemas kini") + "."),
             ("Check the drivers", "Semak pemacu", "Open Drivers while connected to the internet, especially with NVIDIA graphics or Broadcom Wi-Fi. See " + A("drivers.html", "Drivers") + ".",
              "Buka Drivers semasa bersambung ke internet, terutamanya dengan grafik NVIDIA atau Wi-Fi Broadcom. Lihat " + A("drivers.html", "Drivers") + "."),
             ("Choose your look", "Pilih rupa anda", "Choutes Dark or Choutes Light, your accent colour, and a wallpaper. See " + A("appearance.html", "Appearance", "Rupa") + ".",
              "Choutes Dark atau Choutes Light, warna aksen anda dan kertas dinding. Lihat " + A("appearance.html", "Appearance", "Rupa") + "."),
             ("Sign in and play", "Log masuk dan bermain", "Sign in to Steam, Vesktop (Discord), and the other applications. See " + A("gaming.html", "Gaming", "Permainan") + ".",
              "Log masuk ke Steam, Vesktop (Discord) dan aplikasi lain. Lihat " + A("gaming.html", "Gaming", "Permainan") + "."))
     + H2("accounts", "More accounts", "Lebih banyak akaun")
     + P("Add accounts for other people in System Settings &gt; Users. Choose Administrator only for people who may change the system.",
         "Tambah akaun untuk orang lain dalam System Settings &gt; Users. Pilih Administrator hanya untuk orang yang boleh mengubah sistem."),
     "first start setup account user password root sudo administrator welcome login wizard plasma setup dark light accent colour users")
