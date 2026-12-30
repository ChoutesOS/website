# ChoutesOS wiki, part 1: Getting started.
# Facts come from the ChoutesOS sources: choutes-calamares-config (installer), choutes-iso
# (image), choutes-pkgs (packages). Executed by wiki.py.

page("system-requirements", "start", "System requirements", "Keperluan sistem",
     "What a computer needs to run ChoutesOS, and how to check it before you install.",
     "Apa yang diperlukan oleh komputer untuk menjalankan ChoutesOS, dan cara menyemaknya sebelum memasang.",
     TABLE([("", ""), ("Minimum", "Minimum"), ("Recommended", "Disyorkan")], [
         [("Processor", "Pemproses"),
          ("64-bit (x86-64) with 2 cores", "64-bit (x86-64) dengan 2 teras"),
          ("4 cores or more: Intel Core i5 8th generation, AMD Ryzen 5 2000 series, or newer", "4 teras atau lebih: Intel Core i5 generasi ke-8, AMD Ryzen 5 siri 2000 atau lebih baharu")],
         [("Memory", "Memori"), ("4 GB", "4 GB"), ("8 GB; 16 GB for recent games", "8 GB; 16 GB untuk permainan terkini")],
         [("Storage", "Storan"), ("40 GB (checked by the installer)", "40 GB (disemak oleh pemasang)"), ("250 GB or more on an SSD", "250 GB atau lebih pada SSD")],
         [("Graphics", "Grafik"),
          ("OpenGL 3.3: Intel HD Graphics 2000, AMD Radeon HD 5000, NVIDIA GeForce GTX 750, or newer", "OpenGL 3.3: Intel HD Graphics 2000, AMD Radeon HD 5000, NVIDIA GeForce GTX 750 atau lebih baharu"),
          ("Vulkan 1.3: AMD Radeon RX 400 series, Intel Iris Xe or Arc, NVIDIA GeForce GTX 16 or RTX, or newer",
           "Vulkan 1.3: AMD Radeon siri RX 400, Intel Iris Xe atau Arc, NVIDIA GeForce GTX 16 atau RTX, atau lebih baharu")],
         [("Display", "Paparan"), ("1366 &times; 768", "1366 &times; 768"), ("1920 &times; 1080 or more", "1920 &times; 1080 atau lebih")],
         [("Internet", "Internet"), ("Needed for the installation (Wi-Fi or a network cable)", "Diperlukan untuk pemasangan (Wi-Fi atau kabel rangkaian)"), ("Broadband, for the installation, updates, and Software", "Jalur lebar, untuk pemasangan, kemas kini dan Software")],
         [("Firmware", "Perisian tegar"), ("UEFI or BIOS; Secure Boot off while you install", "UEFI atau BIOS; Secure Boot dimatikan semasa memasang"), ("UEFI, with Secure Boot after the installation", "UEFI, dengan Secure Boot selepas pemasangan")],
         [("Installation medium", "Media pemasangan"), ("USB drive of 8 GB (everything on it is erased)", "Pemacu USB 8 GB (semua kandungannya dipadam)"), ("USB 3 drive of 16 GB", "Pemacu USB 3 sebanyak 16 GB")],
     ])
     + H2("processor", "Processor and kernel", "Pemproses dan kernel")
     + P("ChoutesOS runs on every 64-bit (x86-64) processor, from the installation medium to the installed system. With the newest updates it uses the <strong>Choutes Kernel</strong> (<code>linux-choutes</code>): one kernel for every 64-bit processor, tuned for games and the desktop, with NVIDIA drivers built for it and Secure Boot support. See " + A("kernels-and-boot.html", "Kernels and boot", "Kernel dan but") + ".",
         "ChoutesOS berjalan pada setiap pemproses 64-bit (x86-64), daripada media pemasangan hingga sistem yang dipasang. Dengan kemas kini terbaharu ia menggunakan <strong>Choutes Kernel</strong> (<code>linux-choutes</code>): satu kernel untuk setiap pemproses 64-bit, ditala untuk permainan dan desktop, dengan pemacu NVIDIA yang dibina untuknya dan sokongan Secure Boot. Lihat " + A("kernels-and-boot.html", "Kernels and boot", "Kernel dan but") + ".")
     + H2("memory", "Memory", "Memori")
     + P("ChoutesOS uses <strong>zram</strong>: compressed memory used as swap, as large as the memory of the computer (at most 8 GB). Because zstd compresses about three to one, a computer with 4 GB has noticeably more room before programs slow down. 8 GB is recommended for a browser with many tabs and most games, and 16 GB for recent games.",
         "ChoutesOS menggunakan <strong>zram</strong>: memori termampat yang digunakan sebagai swap, sebesar memori komputer (paling banyak 8 GB). Oleh sebab zstd memampatkan kira-kira tiga kepada satu, komputer 4 GB mempunyai lebih banyak ruang sebelum program menjadi perlahan. 8 GB disyorkan untuk pelayar dengan banyak tab dan kebanyakan permainan, dan 16 GB untuk permainan terkini.")
     + H2("graphics", "Graphics", "Grafik")
     + UL(("<strong>AMD and Intel</strong>: the open-source Mesa drivers (OpenGL, Vulkan, video decoding) are included and work from the first start.",
           "<strong>AMD dan Intel</strong>: pemacu sumber terbuka Mesa (OpenGL, Vulkan, penyahkodan video) disertakan dan berfungsi sejak permulaan pertama."),
          ("<strong>NVIDIA</strong>: supported with the Choutes Kernel. " + A("drivers.html", "Drivers", "Pemacu") + " installs the NVIDIA driver built for it: 620 for GeForce GTX 16 and RTX cards, 580 for GeForce GTX 750 to GTX 10 cards. The installer of the 2026.11.28 image is older than this support: on a computer with only NVIDIA graphics it stops and tells you why.",
           "<strong>NVIDIA</strong>: disokong dengan Choutes Kernel. " + A("drivers.html", "Drivers", "Pemacu") + " memasang pemacu NVIDIA yang dibina untuknya: 620 untuk kad GeForce GTX 16 dan RTX, 580 untuk kad GeForce GTX 750 hingga GTX 10. Pemasang imej 2026.11.28 lebih lama daripada sokongan ini: pada komputer yang hanya mempunyai grafik NVIDIA ia berhenti dan memberitahu sebabnya."),
          ("<strong>Two graphics processors</strong> (most gaming laptops): ChoutesOS notices them during the installation, and the desktop can start an application on the dedicated one.",
           "<strong>Dua pemproses grafik</strong> (kebanyakan komputer riba permainan): ChoutesOS mengesannya semasa pemasangan, dan desktop boleh memulakan aplikasi pada pemproses grafik khusus."))
     + H2("firmware", "Firmware and Secure Boot", "Perisian tegar dan Secure Boot")
     + P("ChoutesOS starts on computers with UEFI and on older computers with BIOS (legacy). Turn Secure Boot off to start the installation medium. Once ChoutesOS is installed and up to date, you can set up Secure Boot in Software and turn it on again (64-bit UEFI only). See " + A("secure-boot.html", "Secure Boot") + ".",
         "ChoutesOS boleh dimulakan pada komputer UEFI dan komputer lama dengan BIOS (legasi). Matikan Secure Boot untuk memulakan media pemasangan. Selepas ChoutesOS dipasang dan dikemas kini, anda boleh menyediakan Secure Boot dalam Software dan menghidupkannya semula (UEFI 64-bit sahaja). Lihat " + A("secure-boot.html", "Secure Boot") + ".")
     + H2("vm", "Virtual machines", "Mesin maya")
     + P("ChoutesOS runs in QEMU/KVM (also GNOME Boxes and virt-manager), VirtualBox, and VMware. The guest tools of these programs are on the installation medium; the installer keeps only those of the virtual machine in use and removes them all on real hardware. Give the virtual machine at least 4 GB of memory, 40 GB of disk, UEFI firmware when it is offered, and 3D acceleration.",
         "ChoutesOS boleh dijalankan dalam QEMU/KVM (termasuk GNOME Boxes dan virt-manager), VirtualBox dan VMware. Alat tetamu program-program ini ada pada media pemasangan; pemasang hanya menyimpan alat untuk mesin maya yang digunakan dan membuang semuanya pada perkakasan sebenar. Berikan mesin maya sekurang-kurangnya 4 GB memori, cakera 40 GB, perisian tegar UEFI jika ada, dan pecutan 3D."),
     "cpu processor kernel choutes kernel linux-choutes ram memory zram disk storage gpu graphics uefi bios secure boot usb virtualbox vmware qemu kvm nvidia amd intel laptop")

page("download", "start", "Download and check the image", "Muat turun dan semak imej",
     "Get the ChoutesOS image from the official website and make sure the download is complete.",
     "Dapatkan imej ChoutesOS dari laman web rasmi dan pastikan muat turun lengkap.",
     H2("get", "Get the image", "Dapatkan imej")
     + P(f'Download ChoutesOS only from the {A(SITE + "download.html", "Download page of choutes.com", "halaman Muat turun choutes.com")}. It shows the size and the SHA-256 checksum of the image. The image is named after the release date and channel, for example <code>{ISO}</code>.',
         f'Muat turun ChoutesOS hanya dari {A(SITE + "download.html", "Download page of choutes.com", "halaman Muat turun choutes.com")}. Halaman itu menunjukkan saiz dan checksum SHA-256 imej. Imej dinamakan mengikut tarikh keluaran dan saluran, contohnya <code>{ISO}</code>.')
     + NOTE("warn", "Images from other websites can be changed or unsafe. The only official source of ChoutesOS is choutes.com.",
            "Imej dari laman web lain mungkin telah diubah atau tidak selamat. Satu-satunya sumber rasmi ChoutesOS ialah choutes.com.")
     + H2("check", "Check the SHA-256 checksum", "Semak checksum SHA-256")
     + P("A download can be cut off or damaged without an error message. The SHA-256 checksum is a fingerprint of the file: when yours is the same as the one on the Download page, the image is complete and unchanged. If they differ, download the image again before you write it to a USB drive.",
         "Muat turun boleh terputus atau rosak tanpa mesej ralat. Checksum SHA-256 ialah cap jari fail: jika checksum anda sama dengan yang di halaman Muat turun, imej lengkap dan tidak berubah. Jika berbeza, muat turun imej sekali lagi sebelum menulisnya ke pemacu USB.")
     + H3("Windows (PowerShell)", "Windows (PowerShell)")
     + P("Open PowerShell in the folder of the download (Shift + right-click in the folder, Open PowerShell window here) and run:",
         "Buka PowerShell dalam folder muat turun (Shift + klik kanan dalam folder, Open PowerShell window here) dan jalankan:")
     + CODE(f"Get-FileHash .\\{ISO} -Algorithm SHA256")
     + H3("Linux", "Linux")
     + CODE(f"sha256sum {ISO}")
     + P("The checksum is not case-sensitive: <code>E63B…</code> and <code>e63b…</code> are the same.",
         "Checksum tidak sensitif huruf besar kecil: <code>E63B…</code> dan <code>e63b…</code> adalah sama.")
     + H2("old", "Older versions", "Versi lama")
     + P("Only the newest image is offered. You never need an older one: an installed system is brought up to date in Software.",
         "Hanya imej terbaharu ditawarkan. Anda tidak perlukan yang lama: sistem yang dipasang dikemas kini dalam Software."),
     "iso image sha256 checksum hash verify download powershell")

page("usb", "start", "Create a USB installation drive", "Cipta pemacu USB pemasangan",
     "Write the ChoutesOS image to a USB drive so that a computer can start from it.",
     "Tulis imej ChoutesOS ke pemacu USB supaya komputer boleh dimulakan daripadanya.",
     NOTE("warn", "Writing the image erases everything on the USB drive. Copy what you want to keep first.",
          "Menulis imej akan memadam semua kandungan pemacu USB. Salin dahulu apa yang ingin anda simpan.")
     + P("The image is a hybrid image: written as a whole to a USB drive, it starts on UEFI and on BIOS computers. Copying the .iso file onto a drive like a normal file does not work.",
         "Imej ini ialah imej hibrid: apabila ditulis sepenuhnya ke pemacu USB, ia boleh dimulakan pada komputer UEFI dan BIOS. Menyalin fail .iso ke pemacu seperti fail biasa tidak berfungsi.")
     + H2("etcher", "balenaEtcher (Windows, Linux)", "balenaEtcher (Windows, Linux)")
     + STEPS(("Open balenaEtcher", "Buka balenaEtcher", "Download it from balena.io/etcher and open it.", "Muat turun dari balena.io/etcher dan bukanya."),
             ("Flash from file", "Flash from file", "Choose the ChoutesOS image.", "Pilih imej ChoutesOS."),
             ("Select target", "Select target", "Choose the USB drive. Check its name and size: the wrong drive is erased too.", "Pilih pemacu USB. Semak nama dan saiznya: pemacu yang salah turut dipadam."),
             ("Flash", "Flash", "Wait until it has written and validated the drive, then remove the drive.", "Tunggu sehingga ia selesai menulis dan mengesahkan pemacu, kemudian cabut pemacu."))
     + H2("rufus", "Rufus (Windows)", "Rufus (Windows)")
     + STEPS(("Choose the drive and the image", "Pilih pemacu dan imej", "Open Rufus, choose the USB drive under Device, and the ChoutesOS image with SELECT.",
              "Buka Rufus, pilih pemacu USB di bawah Device, dan imej ChoutesOS dengan SELECT."),
             ("Start", "Start", "Press START.", "Tekan START."),
             ("DD Image mode", "DD Image mode", "When Rufus asks how to write the image, choose <strong>Write in DD Image mode</strong>. The ISO mode does not start ChoutesOS.",
              "Apabila Rufus bertanya cara menulis imej, pilih <strong>Write in DD Image mode</strong>. Mod ISO tidak dapat memulakan ChoutesOS."))
     + H2("ventoy", "Ventoy", "Ventoy")
     + P("A Ventoy drive can hold the ChoutesOS image as a normal file. On UEFI computers, the default <strong>Boot in normal mode</strong> may stop before the installer starts: the boot logo stays on the screen, and " + KBD("Esc") + " shows a prompt <code>[rootfs ~]#</code> with the message <code>sh: can't access tty</code>.",
         "Pemacu Ventoy boleh menyimpan imej ChoutesOS sebagai fail biasa. Pada komputer UEFI, pilihan lalai <strong>Boot in normal mode</strong> mungkin berhenti sebelum pemasang bermula: logo but kekal di skrin, dan " + KBD("Esc") + " menunjukkan gesaan <code>[rootfs ~]#</code> dengan mesej <code>sh: can't access tty</code>.")
     + STEPS(("Choose grub2 mode", "Pilih mod grub2", "In the Ventoy menu, choose the ChoutesOS image, then <strong>Boot in grub2 mode</strong> instead of normal mode.",
              "Dalam menu Ventoy, pilih imej ChoutesOS, kemudian <strong>Boot in grub2 mode</strong> dan bukan normal mode."),
             ("Still stops?", "Masih berhenti?", "Write the image to the drive with balenaEtcher, or with Rufus in DD Image mode (above). The installer then starts on every computer that can start from USB.",
              "Tulis imej ke pemacu dengan balenaEtcher, atau dengan Rufus dalam DD Image mode (di atas). Pemasang kemudian bermula pada setiap komputer yang boleh dimulakan daripada USB."))
     + H2("linux", "Linux", "Linux")
     + P("In GNOME Disks, choose the USB drive, open the menu of the drive (the three dots), choose <strong>Restore Disk Image</strong>, and choose the image. In a terminal, find the drive with <code>lsblk</code> (for example <code>/dev/sdb</code>) and write the image to the whole drive, not to a partition such as <code>/dev/sdb1</code>:",
         "Dalam GNOME Disks, pilih pemacu USB, buka menu pemacu (tiga titik), pilih <strong>Restore Disk Image</strong> dan pilih imej. Dalam terminal, cari pemacu dengan <code>lsblk</code> (contohnya <code>/dev/sdb</code>) dan tulis imej ke seluruh pemacu, bukan ke partisyen seperti <code>/dev/sdb1</code>:")
     + CODE(f"lsblk -d -o NAME,SIZE,MODEL\nsudo dd if={ISO} of=/dev/sdX bs=4M status=progress oflag=sync")
     + NOTE("warn", "Replace /dev/sdX with your USB drive. A wrong name erases another disk.",
            "Gantikan /dev/sdX dengan pemacu USB anda. Nama yang salah akan memadam cakera lain.")
     + H2("reuse", "Use the drive normally again", "Gunakan pemacu seperti biasa semula")
     + P("After the installation, the USB drive keeps the ChoutesOS image. To use it for files again, format it, for example with GNOME Disks (Format Disk, then create a partition) or with Windows Disk Management.",
         "Selepas pemasangan, pemacu USB masih mengandungi imej ChoutesOS. Untuk menggunakannya bagi fail semula, format pemacu, contohnya dengan GNOME Disks (Format Disk, kemudian cipta partisyen) atau Windows Disk Management."),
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
     + UL(("<strong>Secure Boot</strong>: turn it off. The installation medium does not start with Secure Boot on. After the installation you can set up Secure Boot in Software and turn it on again; see " + A("secure-boot.html", "Secure Boot") + ".", "<strong>Secure Boot</strong>: matikan. Media pemasangan tidak boleh dimulakan dengan Secure Boot dihidupkan. Selepas pemasangan anda boleh menyediakan Secure Boot dalam Software dan menghidupkannya semula; lihat " + A("secure-boot.html", "Secure Boot") + "."),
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
     + P("Connect a laptop to its charger; the installer reminds you when it runs on battery. An internet connection is needed: ChoutesOS is installed from the internet, with the newest updates and its applications. Wi-Fi works in the installer, and a network cable is the easiest way.",
         "Sambungkan komputer riba ke pengecasnya; pemasang mengingatkan anda jika ia berjalan menggunakan bateri. Sambungan internet diperlukan: ChoutesOS dipasang dari internet, bersama kemas kini terbaharu dan aplikasinya. Wi-Fi berfungsi dalam pemasang, dan kabel rangkaian ialah cara paling mudah."),
     "before install backup firmware bios uefi secure boot csm legacy ahci raid rst optane windows fast startup bitlocker shrink dual boot battery")

page("installation", "start", "Install ChoutesOS", "Pasang ChoutesOS",
     "Start the computer from the USB drive and go through the installer, page by page.",
     "Mulakan komputer daripada pemacu USB dan lalui pemasang, halaman demi halaman.",
     H2("boot", "Start from the USB drive", "Mulakan daripada pemacu USB")
     + P("Plug in the USB drive, restart, and press the key of the boot menu right after the computer turns on, often F12, F11, F8, or Esc (Dell and Lenovo F12, HP F9, ASUS F8 or Esc, Acer F12, MSI F11). Choose the USB drive; on UEFI computers it can appear twice: choose the entry with UEFI.",
         "Pasang pemacu USB, mulakan semula dan tekan kekunci menu but sejurus selepas komputer dihidupkan, selalunya F12, F11, F8 atau Esc (Dell dan Lenovo F12, HP F9, ASUS F8 atau Esc, Acer F12, MSI F11). Pilih pemacu USB; pada komputer UEFI ia boleh muncul dua kali: pilih entri dengan UEFI.")
     + P("In the boot menu of the USB drive, choose <strong>Install ChoutesOS</strong>. If the screen stays black or the picture is wrong, start again and choose <strong>Install ChoutesOS (compatibility mode, basic graphics)</strong>. The ChoutesOS boot splash appears, and the installer opens by itself. The live system is only for the installation: it never dims, turns off the screen, or goes to sleep while the installer is open, and its browser opens web pages only, in a private window. Nothing is written to your disk until you confirm it on the Summary page.",
         "Dalam menu but pemacu USB, pilih <strong>Install ChoutesOS</strong>. Jika skrin kekal hitam atau paparan tidak betul, mulakan semula dan pilih <strong>Install ChoutesOS (compatibility mode, basic graphics)</strong>. Skrin but ChoutesOS muncul, dan pemasang dibuka dengan sendirinya. Sistem langsung hanya untuk pemasangan: ia tidak akan malapkan atau mematikan skrin, atau tidur, semasa pemasang dibuka, dan pelayarnya hanya membuka halaman web, dalam tetingkap peribadi. Tiada apa ditulis ke cakera anda sehingga anda mengesahkannya di halaman Summary.")
     + H2("welcome", "1. Welcome", "1. Selamat datang")
     + P("Choose the language of the installer. The installer checks that the computer has at least 40 GB of storage and enough memory, and whether a laptop is connected to power. When something is not ideal, it says so; when the computer cannot run ChoutesOS (for example a computer with only NVIDIA graphics), it tells you why before anything is changed.",
         "Pilih bahasa pemasang. Pemasang menyemak bahawa komputer mempunyai sekurang-kurangnya 40 GB storan dan memori yang mencukupi, dan sama ada komputer riba disambungkan ke kuasa. Jika ada yang kurang sesuai, ia memberitahu anda; jika komputer tidak boleh menjalankan ChoutesOS (contohnya komputer yang hanya mempunyai grafik NVIDIA), ia memberitahu sebabnya sebelum apa-apa diubah.")
     + H2("internet", "2. Network", "2. Rangkaian")
     + P("ChoutesOS is installed from the internet. Choose a Wi-Fi network on the right and type its password, or plug in a network cable. <strong>Next</strong> waits until the computer is online. USB Wi-Fi adapters work too. The <strong>Terminal</strong> button at the bottom opens a terminal for network checks only (ping, ip, nmcli, and similar).",
         "ChoutesOS dipasang dari internet. Pilih rangkaian Wi-Fi di sebelah kanan dan taip kata laluannya, atau pasang kabel rangkaian. <strong>Next</strong> menunggu sehingga komputer dalam talian. Penyesuai Wi-Fi USB juga berfungsi. Butang <strong>Terminal</strong> di bawah membuka terminal untuk semakan rangkaian sahaja (ping, ip, nmcli dan seumpamanya).")
     + H2("kernel", "3. Kernel", "3. Kernel")
     + P("Choose the kernel for this computer:", "Pilih kernel untuk komputer ini:")
     + UL(("<strong>Modern</strong>: the newest ChoutesOS kernel, built for processors with x86-64-v3 (Intel Core 4th generation, AMD Ryzen, and newer). Recommended on these processors; the LTS kernel is installed next to it as a fallback.",
           "<strong>Modern</strong>: kernel ChoutesOS terbaharu, dibina untuk pemproses dengan x86-64-v3 (Intel Core generasi ke-4, AMD Ryzen dan lebih baharu). Disyorkan pada pemproses ini; kernel LTS dipasang di sebelahnya sebagai sandaran."),
          ("<strong>LTS</strong>: the long-term support kernel, for every processor and the most compatible. On older processors it is the only choice, and the installer says so.",
           "<strong>LTS</strong>: kernel sokongan jangka panjang, untuk setiap pemproses dan paling serasi. Pada pemproses yang lebih lama ia satu-satunya pilihan, dan pemasang menyatakannya."))
     + P("If you do not choose, the installer takes the kernel marked <strong>(recommended)</strong>. Whichever you choose, the newest updates replace it with the Choutes Kernel, the one kernel of ChoutesOS for every computer; see " + A("kernels-and-boot.html", "Kernels and boot", "Kernel dan but") + ".",
         "Jika anda tidak memilih, pemasang mengambil kernel yang bertanda <strong>(recommended)</strong>. Apa pun pilihan anda, kemas kini terbaharu menggantikannya dengan Choutes Kernel, satu-satunya kernel ChoutesOS untuk setiap komputer; lihat " + A("kernels-and-boot.html", "Kernels and boot", "Kernel dan but") + ".")
     + SHOT("installer-kernel", "The kernel page of the installer", "Halaman kernel pemasang")
     + H2("system", "4. System", "4. Sistem")
     + P("Two choices about how the new system starts and when the other applications are installed:",
         "Dua pilihan tentang cara sistem baharu dimulakan dan bila aplikasi lain dipasang:")
     + UL(("<strong>Boot loader</strong>: <strong>GRUB</strong> (recommended: snapshots in the boot menu, and other systems such as Windows on every disk) or <strong>systemd-boot</strong> (UEFI only: starts directly with unified kernel images; GRUB stays installed as a fallback).",
           "<strong>Pemuat but</strong>: <strong>GRUB</strong> (disyorkan: snapshot dalam menu but, dan sistem lain seperti Windows pada setiap cakera) atau <strong>systemd-boot</strong> (UEFI sahaja: bermula terus dengan imej kernel bersatu; GRUB kekal dipasang sebagai sandaran)."),
          ("<strong>Applications</strong>: the main applications (ProtonPlus, Faugus Launcher, Flatseal, Haruna, Gwenview, Okular, KCalc, and Mission Center) come with the installation image; system updates replace Faugus Launcher with Choutes Play. The others (Sober, Spotify, ONLYOFFICE, Prism Launcher, and more) are installed <strong>now</strong>, during the installation (recommended), or <strong>after the installation</strong>, in the background at the first start with the internet. With the newest updates, the ChoutesOS Task Manager takes the place of Mission Center.",
           "<strong>Aplikasi</strong>: aplikasi utama (ProtonPlus, Faugus Launcher, Flatseal, Haruna, Gwenview, Okular, KCalc dan Mission Center) disertakan dalam imej pemasangan; kemas kini sistem menggantikan Faugus Launcher dengan Choutes Play. Yang lain (Sober, Spotify, ONLYOFFICE, Prism Launcher dan lain-lain) dipasang <strong>sekarang</strong>, semasa pemasangan (disyorkan), atau <strong>selepas pemasangan</strong>, di latar belakang pada permulaan pertama dengan internet. Dengan kemas kini terbaharu, Task Manager ChoutesOS mengambil tempat Mission Center."))
     + SHOT("installer", "The System page of the installer", "Halaman System pemasang")
     + NOTE("info", "The multimedia codecs for common audio and video formats are always installed; there is no separate choice for them.",
            "Codec multimedia untuk format audio dan video biasa sentiasa dipasang; tiada pilihan berasingan untuknya.")
     + H2("location", "5. Location", "5. Lokasi")
     + P("Choose your region and time zone, and the language and formats (dates, numbers) of the new system.",
         "Pilih wilayah dan zon waktu anda, serta bahasa dan format (tarikh, nombor) sistem baharu.")
     + H2("keyboard", "6. Keyboard", "6. Papan kekunci")
     + P("Choose the keyboard layout, its variant, and the keyboard model, and try it in the text field.",
         "Pilih susun atur papan kekunci, variannya dan model papan kekunci, dan cuba dalam ruang teks.")
     + H2("partitions", "7. Partitions", "7. Partisyen")
     + P("Choose the disk at the top, then how to use it:", "Pilih cakera di bahagian atas, kemudian cara menggunakannya:")
     + TABLE([("Choice", "Pilihan"), ("What happens", "Apa yang berlaku")], [
         [("Erase disk", "Erase disk"), ("Everything on the disk is removed and ChoutesOS uses all of it. Recommended on an empty disk or a disk only for ChoutesOS.", "Semua kandungan cakera dibuang dan ChoutesOS menggunakan seluruhnya. Disyorkan untuk cakera kosong atau cakera khas untuk ChoutesOS.")],
         [("Install alongside", "Install alongside"), ("Another system (for example Windows) is kept. Drag the divider to choose the size of each; the other partition is shrunk.", "Sistem lain (contohnya Windows) dikekalkan. Seret pembahagi untuk memilih saiz masing-masing; partisyen lain dikecilkan.")],
         [("Replace a partition", "Replace a partition"), ("ChoutesOS replaces one partition you choose; the others are kept.", "ChoutesOS menggantikan satu partisyen yang anda pilih; yang lain dikekalkan.")],
         [("Manual partitioning", "Manual partitioning"), ("You create and choose the partitions yourself (for experienced users).", "Anda mencipta dan memilih partisyen sendiri (untuk pengguna berpengalaman).")],
     ])
     + P("ChoutesOS is always installed on <strong>Btrfs</strong>: snapshots before every system update for " + A("snapshots.html", "Restore Points") + " and compression. A swap partition is not needed: ChoutesOS uses zram in memory.",
         "ChoutesOS sentiasa dipasang pada <strong>Btrfs</strong>: snapshot sebelum setiap kemas kini sistem untuk " + A("snapshots.html", "Restore Points") + " dan pemampatan. Partisyen swap tidak diperlukan: ChoutesOS menggunakan zram dalam memori.")
     + H3("Manual partitioning", "Partisyen manual")
     + UL(("UEFI: an EFI system partition of at least 512 MB, FAT32, mounted at <code>/boot/efi</code>, with the boot flag. An existing one (of Windows) can be used without formatting it.", "UEFI: partisyen sistem EFI sekurang-kurangnya 512 MB, FAT32, dilekapkan di <code>/boot/efi</code>, dengan bendera boot. Partisyen sedia ada (milik Windows) boleh digunakan tanpa memformatnya."),
          ("BIOS on a GPT disk: a BIOS boot partition of 8 MB, unformatted, with the bios_grub flag.", "BIOS pada cakera GPT: partisyen BIOS boot sebanyak 8 MB, tidak diformat, dengan bendera bios_grub."),
          ("A root partition <code>/</code> of at least 40 GB, Btrfs. ChoutesOS creates the subvolumes @ (/), @home (/home), @cache (/var/cache), and @log (/var/log), mounted with zstd compression and noatime.", "Partisyen akar <code>/</code> sekurang-kurangnya 40 GB, Btrfs. ChoutesOS mencipta subvolume @ (/), @home (/home), @cache (/var/cache) dan @log (/var/log), dilekapkan dengan pemampatan zstd dan noatime."))
     + H2("summary", "8. Summary and installation", "8. Ringkasan dan pemasangan")
     + P("Check the summary: it lists every change of the disks. Choose Install and confirm. Nothing is changed before this point. While it installs, the installer shows its steps, what it is doing at this moment, and short tips.",
         "Semak ringkasan: ia menyenaraikan setiap perubahan pada cakera. Pilih Install dan sahkan. Tiada apa diubah sebelum titik ini. Semasa pemasangan, pemasang menunjukkan langkah-langkahnya, apa yang sedang dilakukan dan tip ringkas.")
     + STEPS(("Copying ChoutesOS", "Menyalin ChoutesOS", "The system and the main applications go onto your disk.", "Sistem dan aplikasi utama disalin ke cakera anda."),
             ("Getting the newest updates", "Mendapatkan kemas kini terbaharu", "The fixes and improvements of today, the same as an update in Software.", "Pembaikan dan penambahbaikan hari ini, sama seperti kemas kini dalam Software."),
             ("The kernel for this computer", "Kernel untuk komputer ini", "The ChoutesOS kernel you chose; then the kernel of the installation image is removed.", "Kernel ChoutesOS yang anda pilih; kemudian kernel imej pemasangan dibuang."),
             ("Your applications", "Aplikasi anda", "The other applications from Flathub, one by one, with their names on the screen (or after the installation, as you chose).", "Aplikasi lain dari Flathub, satu demi satu, dengan namanya di skrin (atau selepas pemasangan, mengikut pilihan anda)."))
     + P("The installer then makes the boot images with the boot splash and adapts the system to the computer: it keeps only the processor microcode of your processor (Intel or AMD), removes the guest tools of virtual machines on real hardware, prepares laptops with two graphics processors, turns on a weekly TRIM for SSDs, and installs the boot loader you chose (GRUB or systemd-boot). With several kernels, or when it finds another system such as Windows, the boot menu is shown at every start, with the ChoutesOS kernel first.",
         "Pemasang kemudian membuat imej but dengan skrin but dan menyesuaikan sistem dengan komputer: ia hanya menyimpan mikrokod pemproses anda (Intel atau AMD), membuang alat tetamu mesin maya pada perkakasan sebenar, menyediakan komputer riba dengan dua pemproses grafik, menghidupkan TRIM mingguan untuk SSD, dan memasang pemuat but yang anda pilih (GRUB atau systemd-boot). Dengan beberapa kernel, atau apabila ia menjumpai sistem lain seperti Windows, menu but ditunjukkan pada setiap permulaan, dengan kernel ChoutesOS di atas.")
     + NOTE("info", "If Flathub cannot be reached for a moment, the installation still finishes; the missing applications are installed by themselves at the first start with the internet.",
            "Jika Flathub tidak dapat dicapai seketika, pemasangan tetap selesai; aplikasi yang tertinggal dipasang dengan sendirinya pada permulaan pertama dengan internet.")
     + H2("finish", "9. Finish", "9. Selesai")
     + P("When the installation is complete, the computer restarts by itself after 15 seconds. Take out the USB drive once the screen turns dark. <strong>Restart Now</strong> restarts at once.",
         "Apabila pemasangan selesai, komputer dimulakan semula dengan sendirinya selepas 15 saat. Cabut pemacu USB apabila skrin menjadi gelap. <strong>Restart Now</strong> memulakan semula serta-merta.")
     + NOTE("tip", "The installer does not create an account. Your account is created at the first start of the installed system; see " + A("first-start.html", "The first start", "Permulaan pertama") + ".",
            "Pemasang tidak mencipta akaun. Akaun anda dicipta semasa permulaan pertama sistem yang dipasang; lihat " + A("first-start.html", "The first start", "Permulaan pertama") + ".")
     + H2("failed", "When the installation fails", "Apabila pemasangan gagal")
     + P(f'The last page says what went wrong, and the computer does not restart. Nothing on other disks is touched. Ask on the {A(DISCORD, "ChoutesOS Discord server", "pelayan Discord ChoutesOS")} with a photo of the message and the file <code>installation.log</code> from the home folder of the live system (copy it to another USB drive).',
         f'Halaman terakhir menyatakan apa yang tidak kena, dan komputer tidak dimulakan semula. Cakera lain tidak disentuh. Tanya di {A(DISCORD, "ChoutesOS Discord server", "pelayan Discord ChoutesOS")} dengan gambar mesej dan fail <code>installation.log</code> dari folder rumah sistem langsung (salin ke pemacu USB lain).'),
     "install installer calamares boot menu key f12 compatibility mode basic graphics secure boot dual boot windows alongside erase disk replace manual partition btrfs swap zram efi subvolume codecs online internet wifi kernel modern lts x86-64-v3 flathub applications restart countdown log factory nvidia")

page("dual-boot", "start", "Dual boot with Windows", "Dwi-but dengan Windows",
     "Keep Windows and ChoutesOS on one computer and choose at every start.",
     "Kekalkan Windows dan ChoutesOS pada satu komputer dan pilih pada setiap permulaan.",
     H2("install", "Install alongside Windows", "Pasang bersebelahan Windows")
     + STEPS(("Prepare Windows", "Sediakan Windows", "Turn off Fast Startup and save the BitLocker recovery key; see " + A("before-installing.html", "Before you install", "Sebelum memasang") + ".",
              "Matikan Fast Startup dan simpan kunci pemulihan BitLocker; lihat " + A("before-installing.html", "Before you install", "Sebelum memasang") + "."),
             ("Install alongside", "Install alongside", "On the Partitions page, choose the disk of Windows, then Install alongside, and drag the divider: at least 40 GB for ChoutesOS, more for games.",
              "Di halaman Partitions, pilih cakera Windows, kemudian Install alongside, dan seret pembahagi: sekurang-kurangnya 40 GB untuk ChoutesOS, lebih untuk permainan."),
             ("Finish the installation", "Selesaikan pemasangan", "ChoutesOS uses the EFI partition of Windows for its boot loader, next to the Windows boot manager.",
              "ChoutesOS menggunakan partisyen EFI Windows untuk pemuat butnya, bersebelahan pengurus but Windows."))
     + P("A second disk only for ChoutesOS is the safest way: choose that disk and Erase disk. Each system then keeps its own disk.",
         "Cakera kedua khas untuk ChoutesOS ialah cara paling selamat: pilih cakera itu dan Erase disk. Setiap sistem kemudian mempunyai cakeranya sendiri.")
     + H2("choose", "Choose the system at every start", "Pilih sistem pada setiap permulaan")
     + P("When the installer finds Windows, the boot menu is shown for 5 seconds at every start, with ChoutesOS first and Windows Boot Manager below. Use the arrow keys and Enter.",
         "Apabila pemasang menjumpai Windows, menu but ditunjukkan selama 5 saat pada setiap permulaan, dengan ChoutesOS di atas dan Windows Boot Manager di bawah. Gunakan kekunci anak panah dan Enter.")
     + H2("time", "The clock is wrong in Windows", "Jam salah dalam Windows")
     + P("Windows keeps local time in the hardware clock, Linux keeps UTC, so the clock of one of them can be hours off after switching. The simplest fix is to let ChoutesOS use local time too:",
         "Windows menyimpan waktu tempatan dalam jam perkakasan, Linux menyimpan UTC, jadi jam salah satu sistem boleh berbeza beberapa jam selepas bertukar. Cara paling mudah ialah membiarkan ChoutesOS juga menggunakan waktu tempatan:")
     + CODE("sudo timedatectl set-local-rtc 1 --adjust-system-clock")
     + H2("order", "Windows starts directly after a Windows update", "Windows dimulakan terus selepas kemas kini Windows")
     + P("A large Windows update can put Windows Boot Manager first again. Open the boot menu of the firmware once (F12, F11, F8, or Esc) and choose ChoutesOS, or move it to the first place under Boot Order in the firmware settings.",
         "Kemas kini Windows yang besar boleh meletakkan Windows Boot Manager di tempat pertama semula. Buka menu but perisian tegar sekali (F12, F11, F8 atau Esc) dan pilih ChoutesOS, atau alihkannya ke tempat pertama di bawah Boot Order dalam tetapan perisian tegar.")
     + H2("files", "Windows files in ChoutesOS", "Fail Windows dalam ChoutesOS")
     + P("Dolphin shows the Windows partition under Devices; click it to open it (NTFS is supported). With Fast Startup turned on in Windows, the partition can only be read, not changed.",
         "Dolphin menunjukkan partisyen Windows di bawah Devices; klik untuk membukanya (NTFS disokong). Jika Fast Startup dihidupkan dalam Windows, partisyen itu hanya boleh dibaca, bukan diubah."),
     "dual boot windows alongside boot menu grub windows boot manager time clock utc local rtc bitlocker fast startup ntfs efi boot order")

page("first-start", "start", "The first start", "Permulaan pertama",
     "Create your account, make the computer yours, and get to know your new desktop.",
     "Cipta akaun anda, jadikan komputer milik anda dan kenali desktop baharu anda.",
     H2("setup", "ChoutesOS Setup", "ChoutesOS Setup")
     + P("At the first start, <strong>ChoutesOS Setup</strong> welcomes you: <em>a few steps and your computer is ready</em>. The language, keyboard, time zone, and internet connection come from the installer, so it asks only the rest. Choose <strong>Begin Setup</strong>:",
         "Pada permulaan pertama, <strong>ChoutesOS Setup</strong> mengalu-alukan anda: <em>beberapa langkah dan komputer anda sedia</em>. Bahasa, papan kekunci, zon waktu dan sambungan internet datang daripada pemasang, jadi ia hanya bertanya selebihnya. Pilih <strong>Begin Setup</strong>:")
     + STEPS(("Your account", "Akaun anda", "Your full name, a user name (small letters, for example <code>aina</code>), and a password.", "Nama penuh, nama pengguna (huruf kecil, contohnya <code>aina</code>) dan kata laluan."),
             ("The name of the computer", "Nama komputer", "How the computer is shown on the network.", "Cara komputer dipaparkan pada rangkaian."),
             ("Gaming, Daily Use, or Both", "Gaming, Daily Use atau Both", "<strong>Both</strong> (recommended) keeps everything. <strong>Gaming</strong> leaves out the office suite. <strong>Daily Use</strong> leaves out the gaming tools (Steam, GameMode, MangoHud, Gamescope, and the game launchers) and keeps Windows App Support for your Windows programs. You can add or remove applications any time in Software.",
              "<strong>Both</strong> (disyorkan) mengekalkan semuanya. <strong>Gaming</strong> tidak menyertakan suite pejabat. <strong>Daily Use</strong> tidak menyertakan alat permainan (Steam, GameMode, MangoHud, Gamescope dan pelancar permainan) dan mengekalkan Windows App Support untuk program Windows anda. Anda boleh menambah atau membuang aplikasi bila-bila masa dalam Software."),
             ("Make it yours", "Jadikan milik anda", "<strong>Dark</strong> or <strong>Light</strong>, and an accent colour (purple, blue, teal, green, amber, orange, red, or pink).", "<strong>Dark</strong> atau <strong>Light</strong>, dan warna aksen (ungu, biru, teal, hijau, ambar, oren, merah atau merah jambu)."),
             ("Picture, clock, and sign-in", "Gambar, jam dan log masuk", "A picture for your account, the clock (like your region, 12-hour, or 24-hour), and whether the account signs in by itself when the computer starts.", "Gambar untuk akaun anda, jam (mengikut kawasan anda, 12 jam atau 24 jam), dan sama ada akaun log masuk sendiri apabila komputer dihidupkan."))
     + P("Choose <strong>Finish</strong>, and the computer goes straight to your new desktop. From the next start, the login screen asks for your password, unless you chose to sign in automatically. You can change everything later in System Settings, and automatic sign-in in Welcome.",
         "Pilih <strong>Finish</strong>, dan komputer terus ke desktop baharu anda. Mulai permulaan seterusnya, skrin log masuk meminta kata laluan anda, kecuali anda memilih untuk log masuk secara automatik. Anda boleh mengubah semuanya kemudian dalam System Settings, dan log masuk automatik dalam Welcome.")
     + SHOT("setup-usage", "Gaming, Daily Use, or Both", "Gaming, Daily Use atau Both")
     + NOTE("warn", "Your password is also the administrator password of the computer (the root account is locked; administrators use sudo). It is asked for system updates, AUR packages, and other changes to the system. Keep it safe: it cannot be recovered.",
            "Kata laluan anda juga kata laluan pentadbir komputer (akaun root dikunci; pentadbir menggunakan sudo). Ia diminta untuk kemas kini sistem, pakej AUR dan perubahan lain pada sistem. Simpan dengan selamat: ia tidak boleh dipulihkan.")
     + H2("welcome", "Welcome to ChoutesOS", "Welcome to ChoutesOS")
     + P("After you log in, <strong>Welcome</strong> shows your processor, graphics, and memory, and the first things to do: drivers, updates, applications, and gaming, each in a few steps. It opens at every login until you clear <strong>Show Welcome when I log in</strong>. Open it again from the application menu.",
         "Selepas anda log masuk, <strong>Welcome</strong> menunjukkan pemproses, grafik dan memori anda, serta perkara pertama yang perlu dilakukan: pemacu, kemas kini, aplikasi dan permainan, masing-masing dalam beberapa langkah. Ia dibuka pada setiap log masuk sehingga anda mengosongkan <strong>Show Welcome when I log in</strong>. Buka semula dari menu aplikasi.")
     + SHOT("welcome", "Welcome to ChoutesOS", "Welcome to ChoutesOS")
     + H2("next", "First things to do", "Perkara pertama yang perlu dilakukan")
     + STEPS(("Check for updates", "Semak kemas kini", "The installer brought the newest updates. Later updates appear in Software; see " + A("updates.html", "Updates", "Kemas kini") + ".",
              "Pemasang sudah membawa kemas kini terbaharu. Kemas kini seterusnya muncul dalam Software; lihat " + A("updates.html", "Updates", "Kemas kini") + "."),
             ("Check the drivers", "Semak pemacu", "Open Drivers while connected to the internet, especially with Broadcom Wi-Fi or a printer. See " + A("drivers.html", "Drivers") + ".",
              "Buka Drivers semasa bersambung ke internet, terutamanya dengan Wi-Fi Broadcom atau pencetak. Lihat " + A("drivers.html", "Drivers") + "."),
             ("Choose a wallpaper", "Pilih kertas dinding", "Right-click the desktop, then Desktop and Wallpaper. See " + A("appearance.html", "Appearance", "Rupa") + ".",
              "Klik kanan desktop, kemudian Desktop and Wallpaper. Lihat " + A("appearance.html", "Appearance", "Rupa") + "."),
             ("Sign in and play", "Log masuk dan bermain", "Sign in to Steam, Discord, and the other applications. See " + A("gaming.html", "Gaming", "Permainan") + ".",
              "Log masuk ke Steam, Discord dan aplikasi lain. Lihat " + A("gaming.html", "Gaming", "Permainan") + "."))
     + H2("accounts", "More accounts", "Lebih banyak akaun")
     + P("Add accounts for other people in System Settings &gt; Users. Choose Administrator only for people who may change the system.",
         "Tambah akaun untuk orang lain dalam System Settings &gt; Users. Pilih Administrator hanya untuk orang yang boleh mengubah sistem."),
     "first start setup account user password root sudo administrator welcome login wizard plasma setup gaming daily use both profile dark light accent colour picture avatar clock 12-hour 24-hour automatic login sign in users")

