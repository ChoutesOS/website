# ChoutesOS Help Center: every page, in English, Malay, and Chinese.
# Facts come from the ChoutesOS sources of the Stable channel: choutes-system-settings (Settings),
# choutes-apps (Software, Welcome, keyboard shortcuts), choutes-settings (Storage Sense, internet
# check), and the installer (its checks and pages). Executed by help6.py.
# The Chinese of each text is written next to it (Z), so it never goes missing.


def Z(en, zh_):
    """Remember the Chinese of an English text."""
    if zh_:
        ZH[zh_key(en)] = zh_
    return en


def P3(en, ms, zh_):
    return P(Z(en, zh_), ms)


def H3X(ident, en, ms, zh_):
    return H2(ident, Z(en, zh_), ms)


def UL3(*items):
    return UL(*[(Z(en, zh_), ms) for en, ms, zh_ in items])


def STEPS3(*items):
    return STEPS(*[(Z(te, tz), tm, Z(en, zh_), ms) for te, tm, tz, en, ms, zh_ in items])


def NOTE3(kind, en, ms, zh_):
    return NOTE(kind, Z(en, zh_), ms)


def TABLE3(head, rows):
    return TABLE([(Z(en, zh_), ms) for en, ms, zh_ in head],
                 [[(Z(en, zh_), ms) for en, ms, zh_ in row] for row in rows])


def PAGE3(slug, section, title, lead, body, keywords=""):
    page(slug, section, Z(title[0], title[2]), title[1], Z(lead[0], lead[2]), lead[1], body, keywords)


def a(href, text):
    return f'<a href="{href}">{text}</a>'


def k(*keys):
    return KBD(*keys)


for _en, _zh in [("Tip", "提示"), ("Important", "重要"), ("Good to know", "须知"),
                 ("Getting started", "入门"), ("Using ChoutesOS", "使用 ChoutesOS"),
                 ("System and hardware", "系统和硬件"), ("Help", "帮助"),
                 ("Privacy and the project", "隐私和项目"), ("Previous", "上一页"), ("Next", "下一页"),
                 ("Contents", "目录"), ("Help Center home", "帮助中心首页")]:
    Z(_en, _zh)

S = "https://choutes.com/"

# ============================================================================================
# Getting started
# ============================================================================================
PAGE3("system-requirements", "start",
      ("System requirements", "Keperluan sistem", "系统要求"),
      ("What a PC needs to run ChoutesOS.", "Apa yang diperlukan oleh PC untuk menjalankan ChoutesOS.", "运行 ChoutesOS 的电脑需要什么。"),
      TABLE3([("", "", ""), ("Minimum", "Minimum", "最低"), ("Recommended", "Disyorkan", "推荐")], [
          [("Processor", "Pemproses", "处理器"), ("64-bit (x86-64)", "64-bit (x86-64)", "64 位 (x86-64)"),
           ("4 cores or more", "4 teras atau lebih", "4 核或以上")],
          [("Memory", "Memori", "内存"), ("2 GB", "2 GB", "2 GB"), ("8 GB or more", "8 GB atau lebih", "8 GB 或以上")],
          [("Storage", "Storan", "存储"), ("25 GB", "25 GB", "25 GB"), ("64 GB or more on an SSD", "64 GB atau lebih pada SSD", "SSD 上 64 GB 或以上")],
          [("Firmware", "Perisian tegar", "固件"), ("UEFI or BIOS", "UEFI atau BIOS", "UEFI 或 BIOS"), ("UEFI", "UEFI", "UEFI")],
          [("Internet", "Internet", "网络"), ("Needed for the installation", "Diperlukan untuk pemasangan", "安装时需要"),
           ("Broadband, for updates and apps", "Jalur lebar, untuk kemas kini dan aplikasi", "宽带，用于更新和应用")],
          [("USB drive", "Pemacu USB", "U 盘"), ("8 GB", "8 GB", "8 GB"), ("16 GB, USB 3", "16 GB, USB 3", "16 GB，USB 3")],
      ])
      + P3("The installer checks the memory and the free space before it starts, and tells you when the PC has too little.",
           "Pemasang menyemak memori dan ruang kosong sebelum bermula, dan memberitahu anda jika PC tidak mencukupi.",
           "安装程序会在开始前检查内存和可用空间，不足时会提示你。")
      + H3X("graphics", "Graphics", "Grafik", "显卡")
      + UL3(("<strong>AMD and Intel</strong>: the drivers are included and work from the first start.",
             "<strong>AMD dan Intel</strong>: pemacu disertakan dan berfungsi sejak permulaan pertama.",
             "<strong>AMD 和 Intel</strong>：驱动程序已包含，首次启动即可使用。"),
            ("<strong>NVIDIA</strong>: install the recommended driver in Settings, Updates, Drivers.",
             "<strong>NVIDIA</strong>: pasang pemacu yang disyorkan dalam Settings, Updates, Drivers.",
             "<strong>NVIDIA</strong>：在“设置 &gt; 更新 &gt; 驱动程序”中安装推荐的驱动程序。")),
      "cpu processor ram memory disk storage gpu graphics nvidia amd intel uefi bios usb requirements")

PAGE3("download", "start",
      ("Download", "Muat turun", "下载"),
      ("Where the ChoutesOS image comes from, and how to check it.", "Dari mana imej ChoutesOS datang, dan cara menyemaknya.", "ChoutesOS 镜像从哪里获取，以及如何校验。"),
      NOTE3("info", "The new version of ChoutesOS is not released yet, so there is nothing to download right now. Version 2026.11.28 reached its end of life on 30 December 2026, and its links no longer work. PCs that already run ChoutesOS keep getting updates.",
            "Versi baharu ChoutesOS belum dikeluarkan, jadi tiada apa-apa untuk dimuat turun buat masa ini. Versi 2026.11.28 tamat hayat pada 30 Disember 2026, dan pautannya tidak berfungsi lagi. PC yang sudah menjalankan ChoutesOS terus menerima kemas kini.",
            "ChoutesOS 新版本尚未发布，所以目前没有可下载的内容。2026.11.28 版本已于 2026 年 12 月 30 日终止支持，其链接已失效。已在运行 ChoutesOS 的电脑会继续获得更新。")
      + H3X("get", "Get the image", "Dapatkan imej", "获取镜像")
      + P3(f'When the new version is out, download it only from the {a(S + "download.html", "Download page of choutes.com")}. The page shows the size of the image and its SHA-256 checksum.',
           f'Apabila versi baharu keluar, muat turun hanya dari {a(S + "download.html", "halaman Muat turun choutes.com")}. Halaman itu menunjukkan saiz imej dan checksum SHA-256nya.',
           f'新版本发布后，请只从 {a(S + "download.html", "choutes.com 的下载页面")}下载。该页面会显示镜像大小和 SHA-256 校验值。')
      + H3X("check", "Check the download", "Semak muat turun", "校验下载")
      + P3("A download can be cut off without an error. Compare the SHA-256 checksum of your file with the one on the Download page. If they differ, download the image again. On Windows, open PowerShell in the folder of the file and run:",
           "Muat turun boleh terputus tanpa mesej ralat. Bandingkan checksum SHA-256 fail anda dengan yang di halaman Muat turun. Jika berbeza, muat turun imej sekali lagi. Pada Windows, buka PowerShell dalam folder fail itu dan jalankan:",
           "下载可能会在没有报错的情况下中断。请将文件的 SHA-256 校验值与下载页面上的进行比较。如果不同，请重新下载。在 Windows 上，在文件所在文件夹中打开 PowerShell 并运行：")
      + CODE(f"Get-FileHash .\\{ISO} -Algorithm SHA256"),
      "iso image download sha256 checksum verify powershell end of life")

PAGE3("usb", "start",
      ("Make a USB installation drive", "Buat pemacu USB pemasangan", "制作 U 盘安装盘"),
      ("Write the ChoutesOS image to a USB drive so that a PC can start from it.", "Tulis imej ChoutesOS ke pemacu USB supaya PC boleh dimulakan daripadanya.", "将 ChoutesOS 镜像写入 U 盘，让电脑可以从它启动。"),
      NOTE3("warn", "Writing the image erases everything on the USB drive. Copy what you want to keep first.",
            "Menulis imej memadam semua kandungan pemacu USB. Salin dahulu apa yang ingin anda simpan.",
            "写入镜像会清除 U 盘上的所有内容。请先复制要保留的文件。")
      + P3("Copying the .iso file onto the drive like a normal file does not work: use a program that writes the whole image.",
           "Menyalin fail .iso ke pemacu seperti fail biasa tidak berfungsi: gunakan program yang menulis seluruh imej.",
           "像普通文件一样把 .iso 复制到 U 盘是不行的：请使用能写入整个镜像的程序。")
      + STEPS3(("Open balenaEtcher or Rufus", "Buka balenaEtcher atau Rufus", "打开 balenaEtcher 或 Rufus",
                "Both are free, on Windows. In Rufus, choose DD image mode when it asks.",
                "Kedua-duanya percuma, pada Windows. Dalam Rufus, pilih mod imej DD apabila ditanya.",
                "两者都是免费的 Windows 程序。在 Rufus 中，询问时请选择 DD 镜像模式。"),
               ("Choose the image and the drive", "Pilih imej dan pemacu", "选择镜像和 U 盘",
                "Check the name and size of the drive: the wrong drive would be erased too.",
                "Semak nama dan saiz pemacu: pemacu yang salah turut akan dipadam.",
                "请核对 U 盘的名称和容量：选错的盘同样会被清除。"),
               ("Write it", "Tulis", "写入",
                "Wait until the program has written and checked the drive, then remove it.",
                "Tunggu sehingga program selesai menulis dan menyemak pemacu, kemudian cabut pemacu.",
                "等待程序写入并校验完成，然后拔出 U 盘。")),
      "usb stick flash balenaetcher rufus dd write image")

PAGE3("installation", "start",
      ("Install ChoutesOS", "Pasang ChoutesOS", "安装 ChoutesOS"),
      ("Start the PC from the USB drive and follow the installer, alone or next to Windows.", "Mulakan PC daripada pemacu USB dan ikut pemasang, bersendirian atau di sebelah Windows.", "从 U 盘启动电脑并按照安装程序操作，可单独安装或与 Windows 并存。"),
      NOTE3("warn", "Back up your files before you install. Erasing a disk or a partition can't be undone.",
            "Sandarkan fail anda sebelum memasang. Memadam cakera atau partisyen tidak boleh dibatalkan.",
            "安装前请备份文件。清除磁盘或分区无法撤销。")
      + H3X("start", "Start from the USB drive", "Mulakan daripada pemacu USB", "从 U 盘启动")
      + P3("Plug in the drive, turn the PC on, and open its boot menu (often F12, F11, F8 or Esc). Choose the USB drive. If the PC won't start from it, turn Secure Boot off in the firmware settings for the installation. You can turn it on again afterwards: see " + a("secure-boot.html", "Secure Boot") + ".",
           "Pasang pemacu, hidupkan PC, dan buka menu butnya (selalunya F12, F11, F8 atau Esc). Pilih pemacu USB. Jika PC tidak mahu bermula daripadanya, matikan Secure Boot dalam tetapan perisian tegar untuk pemasangan. Anda boleh menghidupkannya semula selepas itu: lihat " + a("secure-boot.html", "Secure Boot") + ".",
           "插入 U 盘，打开电脑，进入启动菜单（通常是 F12、F11、F8 或 Esc），选择 U 盘。如果电脑无法从 U 盘启动，请在固件设置中暂时关闭安全启动，安装后可以重新开启：参见" + a("secure-boot.html", "安全启动") + "。")
      + H3X("steps", "The installer, step by step", "Pemasang, langkah demi langkah", "安装程序步骤")
      + STEPS3(("Language and keyboard", "Bahasa dan papan kekunci", "语言和键盘",
                "Choose your language, region, and keyboard layout.", "Pilih bahasa, wilayah dan susun atur papan kekunci anda.", "选择语言、地区和键盘布局。"),
               ("Network", "Rangkaian", "网络",
                "Connect to Wi-Fi or plug in a network cable. The installation needs the internet.",
                "Sambung ke Wi-Fi atau pasang kabel rangkaian. Pemasangan memerlukan internet.",
                "连接 Wi-Fi 或插入网线。安装需要联网。"),
               ("Disk", "Cakera", "磁盘",
                "Install next to what is already on the disk, erase the whole disk, or replace one partition. You can encrypt ChoutesOS with a password.",
                "Pasang di sebelah kandungan sedia ada pada cakera, padam seluruh cakera, atau ganti satu partisyen. Anda boleh menyulitkan ChoutesOS dengan kata laluan.",
                "可以安装在磁盘现有内容旁边、清除整个磁盘，或替换一个分区。你也可以用密码加密 ChoutesOS。"),
               ("Your account", "Akaun anda", "你的账户",
                "Choose your name, the PC name, and a password. You can also sign in with a PIN and set security questions, to set a new password if you forget it.",
                "Pilih nama anda, nama PC dan kata laluan. Anda juga boleh log masuk dengan PIN dan menetapkan soalan keselamatan, untuk menetapkan kata laluan baharu jika anda terlupa.",
                "设置你的名字、电脑名称和密码。你也可以使用 PIN 登录，并设置安全问题，以便忘记密码时重新设置。"),
               ("Install", "Pasang", "安装",
                "Check the summary and start. When it is done, restart and remove the USB drive.",
                "Semak ringkasan dan mulakan. Apabila selesai, mulakan semula dan cabut pemacu USB.",
                "检查摘要后开始安装。完成后重启并拔出 U 盘。"))
      + H3X("windows", "Next to Windows", "Di sebelah Windows", "与 Windows 并存")
      + P3("Choose to install next to what is already on the disk, and pick how much room ChoutesOS gets. If Windows is encrypted with BitLocker, start Windows first, open Manage BitLocker and choose Suspend protection, and keep your recovery key at hand. At every start, a menu lets you choose ChoutesOS or Windows. You can also go back to Windows from Settings, System, Recovery, Restart to Windows.",
           "Pilih untuk memasang di sebelah kandungan sedia ada pada cakera, dan tentukan berapa banyak ruang untuk ChoutesOS. Jika Windows disulitkan dengan BitLocker, mulakan Windows dahulu, buka Manage BitLocker dan pilih Suspend protection, dan simpan kunci pemulihan anda. Pada setiap permulaan, menu membolehkan anda memilih ChoutesOS atau Windows. Anda juga boleh kembali ke Windows dari Settings, System, Recovery, Restart to Windows.",
           "选择安装在磁盘现有内容旁边，并决定给 ChoutesOS 多少空间。如果 Windows 使用 BitLocker 加密，请先启动 Windows，打开“管理 BitLocker”并选择“暂停保护”，同时准备好恢复密钥。每次启动时都会出现菜单，让你选择 ChoutesOS 或 Windows。你也可以在“设置 &gt; 系统 &gt; 恢复 &gt; 重启到 Windows”中切换到 Windows。"),
      "install installer disk partition erase encrypt bitlocker windows dual boot next to account pin security questions boot menu")

PAGE3("first-start", "start",
      ("After the installation", "Selepas pemasangan", "安装之后"),
      ("The first things to do on a new ChoutesOS PC.", "Perkara pertama yang perlu dilakukan pada PC ChoutesOS baharu.", "在新装的 ChoutesOS 电脑上首先要做的事。"),
      SHOT("welcome", "Welcome", "Welcome")
      + P3("After the first sign-in, <strong>Welcome</strong> opens: your PC at a glance, with updates, storage, the ChoutesOS tools, your apps and games, and help. If you encrypted the disk, ChoutesOS first asks you to save your recovery key: keep it somewhere other than this PC.",
           "Selepas log masuk pertama, <strong>Welcome</strong> dibuka: gambaran ringkas PC anda, dengan kemas kini, storan, alat ChoutesOS, aplikasi dan permainan anda, dan bantuan. Jika anda menyulitkan cakera, ChoutesOS terlebih dahulu meminta anda menyimpan kunci pemulihan: simpan di tempat lain selain PC ini.",
           "首次登录后会打开<strong>欢迎</strong>：一目了然地查看电脑的更新、存储、ChoutesOS 工具、应用和游戏以及帮助。如果你加密了磁盘，ChoutesOS 会先请你保存恢复密钥：请把它保存在这台电脑以外的地方。")
      + STEPS3(("Update", "Kemas kini", "更新",
                "Open Settings, Updates, and install what it finds.", "Buka Settings, Updates, dan pasang apa yang ditemui.", "打开“设置 &gt; 更新”，安装找到的更新。"),
               ("Drivers", "Pemacu", "驱动程序",
                "In Settings, Updates, Drivers, install the recommended drivers (NVIDIA graphics, for example).",
                "Dalam Settings, Updates, Drivers, pasang pemacu yang disyorkan (contohnya grafik NVIDIA).",
                "在“设置 &gt; 更新 &gt; 驱动程序”中安装推荐的驱动程序（例如 NVIDIA 显卡驱动）。"),
               ("Apps", "Aplikasi", "应用",
                "Open Software to find your apps and games.", "Buka Software untuk mencari aplikasi dan permainan anda.", "打开“软件”查找你的应用和游戏。"),
               ("Make it yours", "Jadikan milik anda", "个性化",
                "Choose a theme, colours, and wallpaper in Settings, Personalization.",
                "Pilih tema, warna dan kertas dinding dalam Settings, Personalization.",
                "在“设置 &gt; 个性化”中选择主题、颜色和壁纸。")),
      "welcome first start after install recovery key setup")

# ============================================================================================
# Using ChoutesOS
# ============================================================================================
PAGE3("desktop", "use",
      ("The desktop", "Desktop", "桌面"),
      ("The taskbar, Start, search, and the keyboard shortcuts of ChoutesOS.", "Bar tugas, Start, carian dan pintasan papan kekunci ChoutesOS.", "ChoutesOS 的任务栏、开始菜单、搜索和键盘快捷键。"),
      SHOT("desktop", "The ChoutesOS desktop", "Desktop ChoutesOS")
      + P3("The taskbar holds Start, search, your pinned and open apps, and the clock and quick settings. Choose how it looks in Settings, Personalization, Taskbar and Start. Files opens your folders, and Settings holds every setting of the PC.",
           "Bar tugas memuatkan Start, carian, aplikasi yang disematkan dan dibuka, serta jam dan tetapan pantas. Pilih rupanya dalam Settings, Personalization, Taskbar dan Start. Files membuka folder anda, dan Settings memuatkan setiap tetapan PC.",
           "任务栏包含开始菜单、搜索、固定和打开的应用，以及时钟和快速设置。在“设置 &gt; 个性化 &gt; 任务栏”和“开始”中选择它的外观。“文件”打开你的文件夹，“设置”包含电脑的所有设置。")
      + H3X("shortcuts", "Keyboard shortcuts", "Pintasan papan kekunci", "键盘快捷键")
      + TABLE3([("Keys", "Kekunci", "按键"), ("What they do", "Fungsinya", "作用")], [
          [(k("Meta"), k("Meta"), k("Meta")), ("Open Start", "Buka Start", "打开开始菜单")],
          [(k("Meta", "S"), k("Meta", "S"), k("Meta", "S")), ("Search", "Cari", "搜索")],
          [(k("Meta", "I"), k("Meta", "I"), k("Meta", "I")), ("Open Settings", "Buka Settings", "打开设置")],
          [(k("Ctrl", "Shift", "Esc"), k("Ctrl", "Shift", "Esc"), k("Ctrl", "Shift", "Esc")), ("Open Task Manager", "Buka Task Manager", "打开任务管理器")],
          [(k("Meta", "Tab"), k("Meta", "Tab"), k("Meta", "Tab")), ("See all open windows", "Lihat semua tetingkap terbuka", "查看所有打开的窗口")],
          [(k("Meta", "Up"), k("Meta", "Up"), k("Meta", "Up")), ("Maximize a window", "Maksimumkan tetingkap", "最大化窗口")],
          [(k("Meta", "Down"), k("Meta", "Down"), k("Meta", "Down")), ("Minimize a window", "Minimumkan tetingkap", "最小化窗口")],
          [(k("Meta", "Shift", "S"), k("Meta", "Shift", "S"), k("Meta", "Shift", "S")), ("Screenshot of an area", "Tangkapan skrin kawasan", "截取区域")],
          [(k("Meta", "Print"), k("Meta", "Print"), k("Meta", "Print")), ("Screenshot of the whole screen", "Tangkapan skrin seluruh skrin", "截取整个屏幕")],
          [(k("Ctrl", "Alt", "Del"), k("Ctrl", "Alt", "Del"), k("Ctrl", "Alt", "Del")), ("Sleep, Restart, Shut Down, or Sign Out", "Tidur, Mula Semula, Matikan atau Log Keluar", "睡眠、重启、关机或注销")],
      ])
      + P3("<kbd>Meta</kbd> is the key with the Windows logo on most keyboards.",
           "<kbd>Meta</kbd> ialah kekunci dengan logo Windows pada kebanyakan papan kekunci.",
           "<kbd>Meta</kbd> 是大多数键盘上带 Windows 标志的键。")
      + H3X("access", "Accessibility", "Kebolehcapaian", "辅助功能")
      + P3("Larger text, colour filters, the mouse pointer, and keyboard help are in Settings, Accessibility.",
           "Teks lebih besar, penapis warna, penuding tetikus dan bantuan papan kekunci ada dalam Settings, Accessibility.",
           "更大的文字、颜色滤镜、鼠标指针和键盘辅助都在“设置 &gt; 辅助功能”中。"),
      "desktop taskbar start menu search shortcuts keyboard meta windows key screenshot overview task manager accessibility")

PAGE3("software", "use",
      ("Software", "Software", "软件"),
      ("Find, install, update, and remove apps.", "Cari, pasang, kemas kini dan buang aplikasi.", "查找、安装、更新和移除应用。"),
      SHOT("software", "Software", "Software")
      + P3("<strong>Software</strong> is where you find apps and games. Search or browse, then choose Install. Your installed apps and their updates are in Library.",
           "<strong>Software</strong> ialah tempat anda mencari aplikasi dan permainan. Cari atau semak imbas, kemudian pilih Install. Aplikasi yang dipasang dan kemas kininya ada dalam Library.",
           "<strong>软件</strong>是查找应用和游戏的地方。搜索或浏览，然后选择“安装”。已安装的应用及其更新在“库”中。")
      + H3X("sources", "Where apps come from", "Dari mana aplikasi datang", "应用来源")
      + UL3(("<strong>Flathub</strong> and <strong>FlatPark</strong>: apps that run in their own sandbox.",
             "<strong>Flathub</strong> dan <strong>FlatPark</strong>: aplikasi yang berjalan dalam kotak pasir sendiri.",
             "<strong>Flathub</strong> 和 <strong>FlatPark</strong>：在各自沙盒中运行的应用。"),
            ("<strong>ChoutesOS packages</strong>: the apps made for ChoutesOS.",
             "<strong>Pakej ChoutesOS</strong>: aplikasi yang dibuat untuk ChoutesOS.",
             "<strong>ChoutesOS 软件包</strong>：为 ChoutesOS 制作的应用。"),
            ("<strong>AUR</strong>: apps built by the community. Check what you install from it.",
             "<strong>AUR</strong>: aplikasi yang dibina oleh komuniti. Semak apa yang anda pasang daripadanya.",
             "<strong>AUR</strong>：社区构建的应用。请确认你从中安装的内容。"))
      + P3("Software shows the source of each app. System updates are not in Software: they are in " + a("updates.html", "Settings, Updates") + ".",
           "Software menunjukkan sumber setiap aplikasi. Kemas kini sistem tiada dalam Software: ia ada dalam " + a("updates.html", "Settings, Updates") + ".",
           "“软件”会显示每个应用的来源。系统更新不在“软件”中，而在" + a("updates.html", "“设置 &gt; 更新”") + "中。"),
      "software app store install remove apps flathub flatpark aur flatpak library updates")

PAGE3("updates", "use",
      ("Updates", "Kemas kini", "更新"),
      ("How ChoutesOS stays up to date, and the Stable and Beta channels.", "Cara ChoutesOS kekal terkini, dan saluran Stable serta Beta.", "ChoutesOS 如何保持最新，以及稳定版和测试版通道。"),
      SHOT("updates", "Settings, Updates", "Settings, Updates")
      + P3("ChoutesOS checks for updates in the background and shows a notification when it finds some. Open <strong>Settings, Updates</strong> to see and install them. System updates are installed when you restart, on the updating screen: choose <strong>Restart now</strong> when you are ready, and keep the PC on until it is done.",
           "ChoutesOS menyemak kemas kini di latar belakang dan menunjukkan pemberitahuan apabila menemuinya. Buka <strong>Settings, Updates</strong> untuk melihat dan memasangnya. Kemas kini sistem dipasang apabila anda memulakan semula, pada skrin pengemaskinian: pilih <strong>Restart now</strong> apabila anda bersedia, dan biarkan PC hidup sehingga selesai.",
           "ChoutesOS 会在后台检查更新，找到时显示通知。打开<strong>“设置 &gt; 更新”</strong>查看并安装。系统更新会在重启时于更新界面中安装：准备好后选择<strong>“立即重启”</strong>，并在完成前保持电脑开机。")
      + H3X("options", "Options", "Pilihan", "选项")
      + UL3(("<strong>Pause updates</strong>: wait a while before the next ones.",
             "<strong>Pause updates</strong>: tunggu seketika sebelum kemas kini seterusnya.",
             "<strong>暂停更新</strong>：推迟一段时间再更新。"),
            ("<strong>Drivers</strong>: graphics and hardware drivers. See " + a("drivers.html", "Drivers") + ".",
             "<strong>Drivers</strong>: pemacu grafik dan perkakasan. Lihat " + a("drivers.html", "Drivers") + ".",
             "<strong>驱动程序</strong>：显卡和硬件驱动。参见" + a("drivers.html", "驱动程序") + "。"),
            ("<strong>Update history</strong>: what was installed and when.",
             "<strong>Update history</strong>: apa yang dipasang dan bila.",
             "<strong>更新历史记录</strong>：安装了什么以及何时安装。"),
            ("<strong>Advanced options</strong>: how often to check, your active hours, and restarting outside them.",
             "<strong>Advanced options</strong>: kekerapan semakan, waktu aktif anda, dan memulakan semula di luar waktu itu.",
             "<strong>高级选项</strong>：检查频率、活跃时段，以及在活跃时段外重启。"))
      + H3X("channel", "Stable and Beta", "Stable dan Beta", "稳定版和测试版")
      + P3("<strong>Stable</strong> is the default: it gets updates after I have tested them. <strong>Beta</strong> gets new updates before they are tested, so things can break. Choose the channel in Settings, Updates, Update channel. If you go back to Stable, nothing is taken away: newer versions stay until Stable catches up.",
           "<strong>Stable</strong> ialah lalai: ia menerima kemas kini selepas saya mengujinya. <strong>Beta</strong> menerima kemas kini baharu sebelum diuji, jadi sesuatu boleh rosak. Pilih saluran dalam Settings, Updates, Update channel. Jika anda kembali ke Stable, tiada apa yang diambil: versi lebih baharu kekal sehingga Stable menyusul.",
           "<strong>稳定版</strong>是默认通道：更新经过我测试后才会推送。<strong>测试版</strong>会在测试前获得新更新，可能出现问题。在“设置 &gt; 更新 &gt; 更新通道”中选择。切回稳定版不会删除任何内容：较新的版本会保留，直到稳定版赶上。")
      + P3("App updates are in Software, and Settings, Updates shows them too.",
           "Kemas kini aplikasi ada dalam Software, dan Settings, Updates turut menunjukkannya.",
           "应用更新在“软件”中，“设置 &gt; 更新”也会显示它们。"),
      "updates update restart now pause history advanced active hours stable beta channel notification")

PAGE3("gaming", "use",
      ("Gaming", "Permainan", "游戏"),
      ("Game Mode, Choutes Play, and the game settings of ChoutesOS.", "Game Mode, Choutes Play dan tetapan permainan ChoutesOS.", "游戏模式、Choutes Play 和 ChoutesOS 的游戏设置。"),
      SHOT("play", "Choutes Play", "Choutes Play")
      + P3("Install Steam or other launchers in Software. The game settings are in <strong>Settings, Gaming</strong>.",
           "Pasang Steam atau pelancar lain dalam Software. Tetapan permainan ada dalam <strong>Settings, Gaming</strong>.",
           "在“软件”中安装 Steam 或其他启动器。游戏设置在<strong>“设置 &gt; 游戏”</strong>中。")
      + UL3(("<strong>Game Mode</strong> turns on by itself when a game starts: best performance, a game scheduler, and no transparency while you play.",
             "<strong>Game Mode</strong> hidup dengan sendirinya apabila permainan bermula: prestasi terbaik, penjadual permainan, dan tiada ketelusan semasa bermain.",
             "<strong>游戏模式</strong>会在游戏启动时自动开启：最佳性能、游戏调度器，游戏时关闭透明效果。"),
            ("<strong>Frame rate overlay</strong> and <strong>Stretched resolution</strong> for each game.",
             "<strong>Frame rate overlay</strong> dan <strong>Stretched resolution</strong> untuk setiap permainan.",
             "每个游戏都可设置<strong>帧率叠加层</strong>和<strong>拉伸分辨率</strong>。"),
            ("<strong>Controllers</strong> and <strong>Captures</strong>, next to the game settings.",
             "<strong>Controllers</strong> dan <strong>Captures</strong>, di sebelah tetapan permainan.",
             "<strong>控制器</strong>和<strong>捕获</strong>就在游戏设置旁边。"))
      + H3X("play", "Choutes Play", "Choutes Play", "Choutes Play")
      + P3("Choutes Play runs Windows and Linux games that are not in Steam, with Choutes Proton. Its settings are in Settings, Gaming, Choutes Play: Proton versions, Winetricks, the frame rate overlay, Discord, and cloud saves.",
           "Choutes Play menjalankan permainan Windows dan Linux yang tiada dalam Steam, dengan Choutes Proton. Tetapannya ada dalam Settings, Gaming, Choutes Play: versi Proton, Winetricks, tindihan kadar bingkai, Discord dan simpanan awan.",
           "Choutes Play 使用 Choutes Proton 运行不在 Steam 中的 Windows 和 Linux 游戏。其设置在“设置 &gt; 游戏 &gt; Choutes Play”中：Proton 版本、Winetricks、帧率叠加层、Discord 和云存档。"),
      "gaming games steam game mode choutes play proton controllers overlay fps stretched resolution")

PAGE3("windows-apps", "use",
      ("Windows programs", "Program Windows", "Windows 程序"),
      ("Run Windows programs and games on ChoutesOS.", "Jalankan program dan permainan Windows pada ChoutesOS.", "在 ChoutesOS 上运行 Windows 程序和游戏。"),
      P3("Open <strong>Settings, Gaming, Windows programs</strong> and install Windows app support: Wine, Visual C++, Microsoft fonts, and .NET 4.8. Then open an .exe or .msi file in Files to run it. For a Windows game, use " + a("gaming.html", "Choutes Play") + ".",
         "Buka <strong>Settings, Gaming, Windows programs</strong> dan pasang sokongan aplikasi Windows: Wine, Visual C++, fon Microsoft dan .NET 4.8. Kemudian buka fail .exe atau .msi dalam Files untuk menjalankannya. Untuk permainan Windows, gunakan " + a("gaming.html", "Choutes Play") + ".",
         "打开<strong>“设置 &gt; 游戏 &gt; Windows 程序”</strong>，安装 Windows 应用支持：Wine、Visual C++、微软字体和 .NET 4.8。然后在“文件”中打开 .exe 或 .msi 文件即可运行。Windows 游戏请使用" + a("gaming.html", "Choutes Play") + "。")
      + NOTE3("info", "Not every Windows program works. Programs with anti-cheat or that need Windows drivers often don't.",
              "Bukan semua program Windows berfungsi. Program dengan anti-cheat atau yang memerlukan pemacu Windows selalunya tidak berfungsi.",
              "并非所有 Windows 程序都能运行。带有反作弊或需要 Windows 驱动的程序通常无法运行。"),
      "windows programs exe msi wine dotnet visual c++ fonts windows apps")

PAGE3("appearance", "use",
      ("Personalization", "Pemperibadian", "个性化"),
      ("Themes, colours, wallpaper, taskbar, and lock screen.", "Tema, warna, kertas dinding, bar tugas dan skrin kunci.", "主题、颜色、壁纸、任务栏和锁屏。"),
      SHOT("colors", "Settings, Personalization, Colors", "Settings, Personalization, Colors")
      + P3("Everything about the look of ChoutesOS is in <strong>Settings, Personalization</strong>: Background, Colors (dark or light, and the accent colour), Themes, Lock screen, Start, Taskbar, Fonts, Sounds, and Weather.",
           "Segala-galanya tentang rupa ChoutesOS ada dalam <strong>Settings, Personalization</strong>: Background, Colors (gelap atau terang, dan warna aksen), Themes, Lock screen, Start, Taskbar, Fonts, Sounds dan Weather.",
           "ChoutesOS 外观的一切设置都在<strong>“设置 &gt; 个性化”</strong>中：背景、颜色（深色或浅色及强调色）、主题、锁屏、开始、任务栏、字体、声音和天气。"),
      "personalization appearance theme dark light colours accent wallpaper background lock screen taskbar start fonts sounds weather")

# ============================================================================================
# System and hardware
# ============================================================================================
PAGE3("drivers", "system",
      ("Drivers", "Pemacu", "驱动程序"),
      ("Graphics and hardware drivers, installed from Settings.", "Pemacu grafik dan perkakasan, dipasang dari Settings.", "通过“设置”安装的显卡和硬件驱动。"),
      P3("Open <strong>Settings, Updates, Drivers</strong>. ChoutesOS shows the drivers your PC needs and marks the recommended ones. Choose Install or Remove: the change is made at the next restart.",
         "Buka <strong>Settings, Updates, Drivers</strong>. ChoutesOS menunjukkan pemacu yang diperlukan oleh PC anda dan menandakan yang disyorkan. Pilih Install atau Remove: perubahan dibuat pada permulaan semula seterusnya.",
         "打开<strong>“设置 &gt; 更新 &gt; 驱动程序”</strong>。ChoutesOS 会显示电脑所需的驱动并标出推荐项。选择“安装”或“移除”：更改会在下次重启时生效。")
      + UL3(("<strong>AMD and Intel graphics</strong>: the drivers are already included.",
             "<strong>Grafik AMD dan Intel</strong>: pemacu sudah disertakan.",
             "<strong>AMD 和 Intel 显卡</strong>：驱动已包含。"),
            ("<strong>NVIDIA graphics</strong>: install the recommended NVIDIA driver, then restart.",
             "<strong>Grafik NVIDIA</strong>: pasang pemacu NVIDIA yang disyorkan, kemudian mulakan semula.",
             "<strong>NVIDIA 显卡</strong>：安装推荐的 NVIDIA 驱动，然后重启。"),
            ("<strong>Wi-Fi, printers, and game controllers</strong>: drivers appear here when your PC needs them.",
             "<strong>Wi-Fi, pencetak dan pengawal permainan</strong>: pemacu muncul di sini apabila PC anda memerlukannya.",
             "<strong>Wi-Fi、打印机和游戏手柄</strong>：电脑需要时驱动会出现在这里。")),
      "drivers nvidia amd intel graphics wifi printer controller driver manager")

PAGE3("devices", "system",
      ("Bluetooth and devices", "Bluetooth dan peranti", "蓝牙和设备"),
      ("Connect Bluetooth devices, printers, phones, and more.", "Sambungkan peranti Bluetooth, pencetak, telefon dan lain-lain.", "连接蓝牙设备、打印机、手机等。"),
      P3("Open <strong>Settings, Bluetooth &amp; devices</strong>: Bluetooth, Printers &amp; scanners, Phone, Cameras, Mouse, Touchpad, Pen &amp; tablet, and AutoPlay (what happens when you plug in a USB drive). Displays, sound, and power are in Settings, System.",
         "Buka <strong>Settings, Bluetooth &amp; devices</strong>: Bluetooth, Printers &amp; scanners, Phone, Cameras, Mouse, Touchpad, Pen &amp; tablet dan AutoPlay (apa yang berlaku apabila anda memasang pemacu USB). Paparan, bunyi dan kuasa ada dalam Settings, System.",
         "打开<strong>“设置 &gt; 蓝牙和设备”</strong>：蓝牙、打印机和扫描仪、手机、摄像头、鼠标、触摸板、笔和平板，以及自动播放（插入 U 盘时的操作）。显示、声音和电源在“设置 &gt; 系统”中。"),
      "bluetooth devices printer scanner phone camera mouse touchpad pen tablet autoplay usb display sound power")

PAGE3("storage", "system",
      ("Storage and Storage Sense", "Storan dan Storage Sense", "存储和存储感知"),
      ("See what uses space, and let ChoutesOS free it for you.", "Lihat apa yang menggunakan ruang, dan biarkan ChoutesOS mengosongkannya untuk anda.", "查看占用空间的内容，并让 ChoutesOS 为你释放空间。"),
      SHOT("cleaner", "Settings, System, Storage", "Settings, System, Storage")
      + P3("Open <strong>Settings, System, Storage</strong> to see what uses space and the cleanup recommendations. <strong>Storage Sense</strong> frees space by itself, once a week unless you choose every day or every month: it can empty the trash, clear old files in Downloads, and remove thumbnails.",
           "Buka <strong>Settings, System, Storage</strong> untuk melihat apa yang menggunakan ruang dan cadangan pembersihan. <strong>Storage Sense</strong> mengosongkan ruang dengan sendirinya, seminggu sekali kecuali anda memilih setiap hari atau setiap bulan: ia boleh mengosongkan tong sampah, membuang fail lama dalam Downloads, dan membuang lakaran kecil.",
           "打开<strong>“设置 &gt; 系统 &gt; 存储”</strong>查看空间占用和清理建议。<strong>存储感知</strong>会自动释放空间，默认每周一次，也可改为每天或每月：它可以清空回收站、清理“下载”中的旧文件并删除缩略图。"),
      "storage sense cleaner clean disk space trash downloads thumbnails cleanup")

PAGE3("recovery", "system",
      ("Recovery", "Pemulihan", "恢复"),
      ("Repair ChoutesOS, go back to an earlier state, or reset the PC.", "Baiki ChoutesOS, kembali ke keadaan terdahulu, atau set semula PC.", "修复 ChoutesOS、回到之前的状态或重置电脑。"),
      SHOT("restore", "Settings, System, Recovery", "Settings, System, Recovery")
      + P3("Open <strong>Settings, System, Recovery</strong>. Try the options in this order: the first ones keep everything.",
           "Buka <strong>Settings, System, Recovery</strong>. Cuba pilihan mengikut susunan ini: pilihan pertama mengekalkan semuanya.",
           "打开<strong>“设置 &gt; 系统 &gt; 恢复”</strong>。请按以下顺序尝试：前面的选项会保留所有内容。")
      + UL3(("<strong>Repair ChoutesOS</strong>: puts back system files that are damaged or missing. Your files and apps stay.",
             "<strong>Repair ChoutesOS</strong>: memulihkan fail sistem yang rosak atau hilang. Fail dan aplikasi anda kekal.",
             "<strong>修复 ChoutesOS</strong>：恢复损坏或丢失的系统文件。你的文件和应用会保留。"),
            ("<strong>Go back to an earlier state</strong>: starts a restore point from before the problem. ChoutesOS makes one before every system update.",
             "<strong>Go back to an earlier state</strong>: memulakan titik pemulihan dari sebelum masalah berlaku. ChoutesOS membuatnya sebelum setiap kemas kini sistem.",
             "<strong>回到之前的状态</strong>：启动问题出现之前的还原点。ChoutesOS 会在每次系统更新前创建一个还原点。"),
            ("<strong>Reset your settings</strong>: the look and settings of your account go back to the start. You can undo it.",
             "<strong>Reset your settings</strong>: rupa dan tetapan akaun anda kembali ke asal. Anda boleh membatalkannya.",
             "<strong>重置你的设置</strong>：账户的外观和设置恢复为初始状态，可以撤销。"),
            ("<strong>Advanced startup</strong>: restart into the recovery options.",
             "<strong>Advanced startup</strong>: mulakan semula ke pilihan pemulihan.",
             "<strong>高级启动</strong>：重启进入恢复选项。"),
            ("<strong>Reset this PC</strong>: removes everything and installs ChoutesOS again. This can't be undone.",
             "<strong>Reset this PC</strong>: membuang semuanya dan memasang ChoutesOS semula. Ini tidak boleh dibatalkan.",
             "<strong>重置此电脑</strong>：删除所有内容并重新安装 ChoutesOS。此操作无法撤销。")),
      "recovery repair restore point snapshot earlier state reset settings reset this pc advanced startup reinstall")

PAGE3("secure-boot", "system",
      ("Secure Boot", "Secure Boot", "安全启动"),
      ("Turn on Secure Boot on a ChoutesOS PC, in two steps.", "Hidupkan Secure Boot pada PC ChoutesOS, dalam dua langkah.", "分两步在 ChoutesOS 电脑上开启安全启动。"),
      SHOT("device-security", "Settings, Privacy &amp; security, Device security", "Settings, Privacy &amp; security, Device security")
      + P3("With Secure Boot on, your PC checks everything that starts before ChoutesOS. Open <strong>Settings, Privacy &amp; security, Device security</strong> and follow the Secure Boot card.",
           "Apabila Secure Boot hidup, PC anda menyemak semua yang bermula sebelum ChoutesOS. Buka <strong>Settings, Privacy &amp; security, Device security</strong> dan ikut kad Secure Boot.",
           "开启安全启动后，电脑会检查 ChoutesOS 之前启动的所有内容。打开<strong>“设置 &gt; 隐私和安全性 &gt; 设备安全性”</strong>，按照“安全启动”卡片操作。")
      + STEPS3(("Add ChoutesOS's key", "Tambah kunci ChoutesOS", "添加 ChoutesOS 的密钥",
                "Choose <strong>Add ChoutesOS's key</strong>, then <strong>Restart now</strong>. On the blue screen, select Enroll MOK, Continue, Yes, type the password <code>choutesproject</code>, then select Reboot.",
                "Pilih <strong>Add ChoutesOS's key</strong>, kemudian <strong>Restart now</strong>. Pada skrin biru, pilih Enroll MOK, Continue, Yes, taip kata laluan <code>choutesproject</code>, kemudian pilih Reboot.",
                "选择<strong>“添加 ChoutesOS 的密钥”</strong>，然后选择<strong>“立即重启”</strong>。在蓝色界面上依次选择 Enroll MOK、Continue、Yes，输入密码 <code>choutesproject</code>，然后选择 Reboot。"),
               ("Turn on Secure Boot", "Hidupkan Secure Boot", "开启安全启动",
                "Choose <strong>Restart to firmware settings</strong>, turn Secure Boot on, then save and exit. You can also press the key your PC shows when it starts, often F2, F10, Del or Esc.",
                "Pilih <strong>Restart to firmware settings</strong>, hidupkan Secure Boot, kemudian simpan dan keluar. Anda juga boleh menekan kekunci yang ditunjukkan oleh PC semasa bermula, selalunya F2, F10, Del atau Esc.",
                "选择<strong>“重启到固件设置”</strong>，开启安全启动，然后保存并退出。你也可以在开机时按电脑提示的按键，通常是 F2、F10、Del 或 Esc。"))
      + NOTE3("tip", "The password is the same on every ChoutesOS PC. The Copy password button on the card copies it. The blue screen may use the US keyboard layout, and the letters don't show while you type.",
              "Kata laluan itu sama pada setiap PC ChoutesOS. Butang Copy password pada kad menyalinnya. Skrin biru mungkin menggunakan susun atur papan kekunci AS, dan huruf tidak ditunjukkan semasa anda menaip.",
              "每台 ChoutesOS 电脑的密码都相同。卡片上的“复制密码”按钮可以复制它。蓝色界面可能使用美式键盘布局，输入时不会显示字符。")
      + P3("A PC that starts in legacy (BIOS) mode can't use Secure Boot.",
           "PC yang bermula dalam mod legasi (BIOS) tidak boleh menggunakan Secure Boot.",
           "以传统（BIOS）模式启动的电脑无法使用安全启动。"),
      "secure boot mok mokmanager enroll key choutesproject password firmware uefi device security")

PAGE3("task-manager", "system",
      ("Task Manager", "Task Manager", "任务管理器"),
      ("See what runs on your PC, and close a program that doesn't respond.", "Lihat apa yang berjalan pada PC anda, dan tutup program yang tidak bertindak balas.", "查看电脑上运行的内容，并关闭无响应的程序。"),
      SHOT("task-manager", "Task Manager", "Task Manager")
      + P3("Press " + k("Ctrl", "Shift", "Esc") + " to open Task Manager. It shows the programs that run, and how much processor, memory, disk, and network they use. Select a program and choose End task to close it.",
           "Tekan " + k("Ctrl", "Shift", "Esc") + " untuk membuka Task Manager. Ia menunjukkan program yang berjalan, dan berapa banyak pemproses, memori, cakera dan rangkaian yang digunakan. Pilih program dan pilih End task untuk menutupnya.",
           "按 " + k("Ctrl", "Shift", "Esc") + " 打开任务管理器。它显示正在运行的程序及其处理器、内存、磁盘和网络占用。选择程序后点“结束任务”即可关闭。"),
      "task manager processes cpu memory end task not responding ctrl shift esc")

# ============================================================================================
# Help
# ============================================================================================
PAGE3("troubleshooting", "help",
      ("Fix a problem", "Baiki masalah", "解决问题"),
      ("What to try when something doesn't work.", "Apa yang perlu dicuba apabila sesuatu tidak berfungsi.", "出现问题时可以尝试的方法。"),
      P3("Open <strong>Settings, System, Troubleshoot</strong>. It checks and fixes audio, internet connections, printers, updates, Bluetooth, and the display.",
         "Buka <strong>Settings, System, Troubleshoot</strong>. Ia menyemak dan membaiki audio, sambungan internet, pencetak, kemas kini, Bluetooth dan paparan.",
         "打开<strong>“设置 &gt; 系统 &gt; 疑难解答”</strong>。它会检查并修复音频、网络连接、打印机、更新、蓝牙和显示问题。")
      + H3X("after-update", "After an update", "Selepas kemas kini", "更新之后")
      + P3("If something changed after an update, go back to the state before it in " + a("recovery.html", "Settings, System, Recovery") + ". If ChoutesOS doesn't start at all, choose an earlier restore point in the menu that appears when the PC starts.",
           "Jika sesuatu berubah selepas kemas kini, kembali ke keadaan sebelumnya dalam " + a("recovery.html", "Settings, System, Recovery") + ". Jika ChoutesOS langsung tidak bermula, pilih titik pemulihan terdahulu dalam menu yang muncul semasa PC bermula.",
           "如果更新后出现变化，请在" + a("recovery.html", "“设置 &gt; 系统 &gt; 恢复”") + "中回到更新前的状态。如果 ChoutesOS 完全无法启动，请在开机时出现的菜单中选择较早的还原点。")
      + H3X("black", "Black screen with NVIDIA", "Skrin hitam dengan NVIDIA", "NVIDIA 黑屏")
      + P3("Install the recommended driver in " + a("drivers.html", "Settings, Updates, Drivers") + " and restart.",
           "Pasang pemacu yang disyorkan dalam " + a("drivers.html", "Settings, Updates, Drivers") + " dan mulakan semula.",
           "在" + a("drivers.html", "“设置 &gt; 更新 &gt; 驱动程序”") + "中安装推荐的驱动并重启。")
      + H3X("app", "A program doesn't respond", "Program tidak bertindak balas", "程序无响应")
      + P3("Close it in " + a("task-manager.html", "Task Manager") + " (" + k("Ctrl", "Shift", "Esc") + ").",
           "Tutupnya dalam " + a("task-manager.html", "Task Manager") + " (" + k("Ctrl", "Shift", "Esc") + ").",
           "在" + a("task-manager.html", "任务管理器") + "（" + k("Ctrl", "Shift", "Esc") + "）中关闭它。")
      + P3("Still stuck? See " + a("get-help.html", "Get help") + ".",
           "Masih tersekat? Lihat " + a("get-help.html", "Dapatkan bantuan") + ".",
           "仍未解决？参见" + a("get-help.html", "获取帮助") + "。"),
      "troubleshoot fix problem audio sound internet wifi printer bluetooth display black screen nvidia not responding update broke restore")

PAGE3("faq", "help",
      ("Questions", "Soalan", "常见问题"),
      ("Short answers to common questions.", "Jawapan ringkas kepada soalan biasa.", "常见问题的简短解答。"),
      TABLE3([("Question", "Soalan", "问题"), ("Answer", "Jawapan", "回答")], [
          [("Is ChoutesOS free?", "Adakah ChoutesOS percuma?", "ChoutesOS 免费吗？"),
           ("Yes, and it is open source.", "Ya, dan ia sumber terbuka.", "是的，而且是开源的。")],
          [("Can I download it now?", "Bolehkah saya memuat turunnya sekarang?", "现在可以下载吗？"),
           ("Not yet: the new version is not released. See " + a("download.html", "Download") + ".",
            "Belum: versi baharu belum dikeluarkan. Lihat " + a("download.html", "Muat turun") + ".",
            "还不行：新版本尚未发布。参见" + a("download.html", "下载") + "。")],
          [("Can I keep Windows?", "Bolehkah saya kekalkan Windows?", "可以保留 Windows 吗？"),
           ("Yes. Install ChoutesOS next to it, and choose at every start.", "Ya. Pasang ChoutesOS di sebelahnya, dan pilih pada setiap permulaan.", "可以。将 ChoutesOS 安装在它旁边，每次启动时选择。")],
          [("Do my games work?", "Adakah permainan saya berfungsi?", "我的游戏能运行吗？"),
           ("Most Steam games do. Games with some anti-cheat systems don't.", "Kebanyakan permainan Steam berfungsi. Permainan dengan sesetengah sistem anti-cheat tidak.", "大多数 Steam 游戏可以。使用某些反作弊系统的游戏不行。")],
          [("Where are system updates?", "Di mana kemas kini sistem?", "系统更新在哪里？"),
           ("In Settings, Updates. Software has app updates.", "Dalam Settings, Updates. Software mempunyai kemas kini aplikasi.", "在“设置 &gt; 更新”中。“软件”中是应用更新。")],
          [("Do I need a terminal?", "Perlukah saya terminal?", "需要使用终端吗？"),
           ("No. Everything is in Settings and Software.", "Tidak. Semuanya ada dalam Settings dan Software.", "不需要。一切都在“设置”和“软件”中。")],
      ]),
      "faq questions free open source windows games updates terminal")

PAGE3("get-help", "help",
      ("Get help", "Dapatkan bantuan", "获取帮助"),
      ("Where to ask, and how to report a problem.", "Tempat untuk bertanya, dan cara melaporkan masalah.", "在哪里提问，以及如何报告问题。"),
      UL3((f'<strong>Discord</strong>: ask on the {a(DISCORD, "ChoutesOS server")}.',
           f'<strong>Discord</strong>: tanya di {a(DISCORD, "pelayan ChoutesOS")}.',
           f'<strong>Discord</strong>：在 {a(DISCORD, "ChoutesOS 服务器")}提问。'),
          (f'<strong>GitHub</strong>: report a problem in the {a(ISSUES, "ChoutesOS issues")}.',
           f'<strong>GitHub</strong>: laporkan masalah dalam {a(ISSUES, "isu ChoutesOS")}.',
           f'<strong>GitHub</strong>：在 {a(ISSUES, "ChoutesOS 问题")}中报告问题。'),
          ('<strong>Email</strong>: write to me at <a href="mailto:admin@choutes.com">admin@choutes.com</a>.',
           '<strong>E-mel</strong>: tulis kepada saya di <a href="mailto:admin@choutes.com">admin@choutes.com</a>.',
           '<strong>电子邮件</strong>：写信给我：<a href="mailto:admin@choutes.com">admin@choutes.com</a>。'))
      + P3("Say what you did, what you expected, and what happened instead. Add a screenshot and the ChoutesOS version from Settings, System, About.",
           "Nyatakan apa yang anda lakukan, apa yang anda jangka, dan apa yang berlaku. Sertakan tangkapan skrin dan versi ChoutesOS dari Settings, System, About.",
           "请说明你做了什么、预期结果以及实际发生了什么。附上截图和“设置 &gt; 系统 &gt; 关于”中的 ChoutesOS 版本。"),
      "help support discord github issue bug report email contact")

# ============================================================================================
# Privacy and the project
# ============================================================================================
PAGE3("privacy-and-security", "more",
      ("Privacy and security", "Privasi dan keselamatan", "隐私和安全"),
      ("What ChoutesOS sends, and how it keeps your PC safe.", "Apa yang dihantar oleh ChoutesOS, dan cara ia menjaga PC anda.", "ChoutesOS 会发送什么，以及如何保护你的电脑。"),
      UL3(("ChoutesOS has no telemetry and no ads.", "ChoutesOS tiada telemetri dan tiada iklan.", "ChoutesOS 没有遥测，也没有广告。"),
          ("Updates come from packages.choutes.com and are signed. Apps come from the sources you choose in Software.",
           "Kemas kini datang dari packages.choutes.com dan ditandatangani. Aplikasi datang dari sumber yang anda pilih dalam Software.",
           "更新来自 packages.choutes.com 并经过签名。应用来自你在“软件”中选择的来源。"),
          ("To check the internet connection, ChoutesOS contacts a few well-known servers. It sends nothing about you.",
           "Untuk menyemak sambungan internet, ChoutesOS menghubungi beberapa pelayan terkenal. Ia tidak menghantar apa-apa tentang anda.",
           "为检查网络连接，ChoutesOS 会访问几个知名服务器，不会发送任何关于你的信息。"),
          ("Settings, Privacy &amp; security holds Device security, with " + a("secure-boot.html", "Secure Boot") + ".",
           "Settings, Privacy &amp; security memuatkan Device security, dengan " + a("secure-boot.html", "Secure Boot") + ".",
           "“设置 &gt; 隐私和安全性”中包含设备安全性和" + a("secure-boot.html", "安全启动") + "。"))
      + P3(f'Read the {a(S + "privacy.html", "privacy policy")} for the details.',
           f'Baca {a(S + "privacy.html", "dasar privasi")} untuk butirannya.',
           f'详情请阅读{a(S + "privacy.html", "隐私政策")}。'),
      "privacy security telemetry data signed updates internet check device security")

PAGE3("packages", "more",
      ("The package server", "Pelayan pakej", "软件包服务器"),
      ("packages.choutes.com: where ChoutesOS updates come from.", "packages.choutes.com: dari mana kemas kini ChoutesOS datang.", "packages.choutes.com：ChoutesOS 更新的来源。"),
      P3(f'ChoutesOS updates come from {a("https://packages.choutes.com/", "packages.choutes.com")}, in two channels: Stable and Beta. Settings uses it by itself: you don\'t need to do anything. The page lists the packages of the Stable channel.',
         f'Kemas kini ChoutesOS datang dari {a("https://packages.choutes.com/", "packages.choutes.com")}, dalam dua saluran: Stable dan Beta. Settings menggunakannya dengan sendirinya: anda tidak perlu melakukan apa-apa. Halaman itu menyenaraikan pakej saluran Stable.',
         f'ChoutesOS 的更新来自 {a("https://packages.choutes.com/", "packages.choutes.com")}，分为稳定版和测试版两个通道。“设置”会自动使用它，你无需任何操作。该页面列出稳定版通道的软件包。')
      + H3X("key", "Signing key", "Kunci tandatangan", "签名密钥")
      + P3(f"Every package is signed with this key: <code>{KEY_UID}</code>, fingerprint:",
           f"Setiap pakej ditandatangani dengan kunci ini: <code>{KEY_UID}</code>, cap jari:",
           f"每个软件包都使用此密钥签名：<code>{KEY_UID}</code>，指纹：")
      + CODE(KEY_FPR),
      "packages repository repo server stable beta channel signing key fingerprint gpg")

PAGE3("news-site", "more",
      ("The news site", "Laman berita", "新闻站"),
      ("blog.choutes.com: news about ChoutesOS.", "blog.choutes.com: berita tentang ChoutesOS.", "blog.choutes.com：ChoutesOS 新闻。"),
      P3(f'I write the news about ChoutesOS on {a(BLOG, "blog.choutes.com")}. There are no accounts and no comments. You can like or dislike a post, once, and share it.',
         f'Saya menulis berita tentang ChoutesOS di {a(BLOG, "blog.choutes.com")}. Tiada akaun dan tiada komen. Anda boleh suka atau tidak suka sesuatu hantaran, sekali, dan berkongsinya.',
         f'我在 {a(BLOG, "blog.choutes.com")} 上发布 ChoutesOS 的新闻。没有账户，也没有评论。你可以对文章点赞或点踩（一次），并分享它。')
      + P3("A like or dislike sets one cookie, so that it counts only once. Nothing else is kept about you.",
           "Suka atau tidak suka menetapkan satu kuki, supaya ia dikira sekali sahaja. Tiada apa-apa lagi tentang anda disimpan.",
           "点赞或点踩会设置一个 Cookie，以确保只计一次。不会保存关于你的其他信息。"),
      "news blog like dislike share cookie")
