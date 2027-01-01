"""The Terms of Use, the Privacy Policy, and the Cookie Policy of ChoutesOS (English and Malay).
Facts they rest on (keep them true when something changes):
- the websites are static pages on Cloudflare Pages; no analytics, no advertising, no accounts,
  no forms; the language and theme choices and the closed cookie notice are kept in a first-party
  cookie of choutes.com and in localStorage ("choutes-lang", "choutes-theme", "choutes-cookie-notice");
- blog.choutes.com has no accounts and no comments: readers can like, dislike, and share a post;
  a like or dislike sets the cookie __Host-cb_anon and is kept with keyed hashes of that cookie and
  of the IP address (web/blog/worker-src.js);
- packages.choutes.com reads its list of packages on the Cloudflare server, not from
  the visitor's browser; files it does not hold are redirected to the Arch Linux Archive or GitHub;
- nothing can be downloaded at the moment: 2026.11.28 reached its end of life on 30 December 2026
  and the new version is not released;
- the operating system has no telemetry; it connects to packages.choutes.com, Flathub, FlatPark
  (Software, show_flatpark), the AUR (when used), and, to test the connection, github.com,
  dl.flathub.org, geo.mirror.pkgbuild.com, 1.1.1.1, and 9.9.9.9 (choutes-apps internet_available).
"""


def _ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


_MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

TERMS = [
    ("about", "About these terms", "Tentang terma ini",
     f"<p>These Terms of Use apply to the websites choutes.com, help.choutes.com, packages.choutes.com, and blog.choutes.com (the news), and to downloading and using ChoutesOS. ChoutesOS is an independent project based in Malaysia; you can reach it at {_MAIL}.</p>"
     "<p>By using the websites or downloading ChoutesOS, you accept these terms. If you do not accept them, please do not use the websites or the downloads.</p>",
     f"<p>Terma Penggunaan ini terpakai pada laman web choutes.com, help.choutes.com, packages.choutes.com dan blog.choutes.com (berita), serta pada muat turun dan penggunaan ChoutesOS. ChoutesOS ialah projek bebas yang berpangkalan di Malaysia; ia boleh dihubungi di {_MAIL}.</p>"
     "<p>Dengan menggunakan laman web atau memuat turun ChoutesOS, anda menerima terma ini. Jika anda tidak menerimanya, sila jangan gunakan laman web atau muat turun tersebut.</p>"),
    ("what", "What ChoutesOS is", "Apakah ChoutesOS",
     "<p>ChoutesOS is a Linux distribution: a collection of free and open-source software, put together and configured so that it can be installed as a complete operating system. It is built on <a href=\"https://archlinux.org/\">Arch Linux</a>, and its desktop is based on KDE Plasma.</p>"
     "<p>ChoutesOS did not create Linux and does not own it. The Linux kernel was created by Linus Torvalds and is developed by thousands of contributors around the world. Arch Linux, KDE Plasma, and the other programs in ChoutesOS belong to their own authors. ChoutesOS combines this software with its own packages, settings, applications, and artwork.</p>",
     "<p>ChoutesOS ialah taburan Linux: himpunan perisian bebas dan sumber terbuka yang disusun dan dikonfigurasikan supaya boleh dipasang sebagai sistem pengendalian yang lengkap. Ia dibina di atas <a href=\"https://archlinux.org/\">Arch Linux</a>, dan desktopnya berasaskan KDE Plasma.</p>"
     "<p>ChoutesOS tidak mencipta Linux dan tidak memilikinya. Kernel Linux dicipta oleh Linus Torvalds dan dibangunkan oleh ribuan penyumbang di seluruh dunia. Arch Linux, KDE Plasma dan program lain dalam ChoutesOS milik pengarang masing-masing. ChoutesOS menggabungkan perisian ini dengan pakej, tetapan, aplikasi dan karya senianya sendiri.</p>"),
    ("licences", "Licences of the software", "Lesen perisian",
     "<p>Every program in ChoutesOS is licensed by its authors under its own licence, for example the GNU General Public License (GPL) for the Linux kernel. Those licences, not these terms, decide how you may use, copy, change, and share that software, and nothing in these terms limits the rights they give you.</p>"
     "<p>The packages made by ChoutesOS are licensed under the GNU General Public License, version 3 or later. The ChoutesOS artwork (logo, wallpapers, stick figure, boot splash, and sounds) is not covered by that licence and may only be used to show or talk about ChoutesOS, unless I agree otherwise in writing.</p>"
     f"<p>The source code of the ChoutesOS packages is in the <a href=\"{HUB}\">ChoutesOS repositories on GitHub</a>; the source code of the other software is available from Arch Linux, the AUR, and the authors of each program. If you cannot find the source code of a package that ChoutesOS distributes, write to {_MAIL}.</p>",
     "<p>Setiap program dalam ChoutesOS dilesenkan oleh pengarangnya di bawah lesennya sendiri, contohnya GNU General Public License (GPL) bagi kernel Linux. Lesen tersebut, bukan terma ini, yang menentukan cara anda boleh menggunakan, menyalin, mengubah dan berkongsi perisian itu, dan tiada apa dalam terma ini yang mengehadkan hak yang diberikannya kepada anda.</p>"
     "<p>Pakej yang dibuat oleh ChoutesOS dilesenkan di bawah GNU General Public License, versi 3 atau lebih baharu. Karya seni ChoutesOS (logo, kertas dinding, watak orang lidi, skrin but dan bunyi) tidak termasuk dalam lesen itu dan hanya boleh digunakan untuk menunjukkan atau membincangkan ChoutesOS, melainkan saya bersetuju sebaliknya secara bertulis.</p>"
     f"<p>Kod sumber pakej ChoutesOS ada dalam <a href=\"{HUB}\">repositori ChoutesOS di GitHub</a>; kod sumber perisian lain boleh didapati daripada Arch Linux, AUR dan pengarang setiap program. Jika anda tidak menjumpai kod sumber bagi pakej yang diedarkan oleh ChoutesOS, tulis kepada {_MAIL}.</p>"),
    ("trademarks", "Names and trademarks", "Nama dan tanda dagangan",
     "<p>The name ChoutesOS, its logo, and its stick figure are trademarks of ChoutesOS. You may use them to refer to ChoutesOS, for example in an article, a review, or a video. You may not use them in a way that suggests that something is made, approved, or supported by ChoutesOS when it is not, and a changed version of ChoutesOS that you share must use another name and logo.</p>"
     "<p><strong>Using the logo.</strong> Use the official files of the <a href=\"press.html\">press kit</a>. Keep the logo as it is: its shapes, its colours, its proportions, and the dots of the C. Leave free space around it, use the dark logo on light backgrounds and the white one on dark or coloured backgrounds, and do not stretch, rotate, recolour, or add shadows or other effects to it. Do not use the logo or the stick figure in the name or logo of your own product. Write the name as <strong>ChoutesOS</strong>: one word, with a capital C, O, and S.</p>"
     "<p>Linux&reg; is the registered trademark of Linus Torvalds in the U.S. and other countries. Arch Linux is a trademark of its owner; ChoutesOS is not affiliated with or endorsed by the Arch Linux project. KDE&reg; is a registered trademark of KDE e.V. Steam&reg; is a trademark of Valve Corporation. All other names and logos belong to their owners and are used only to describe the software.</p>",
     "<p>Nama ChoutesOS, logonya dan watak orang lidinya ialah tanda dagangan ChoutesOS. Anda boleh menggunakannya untuk merujuk kepada ChoutesOS, contohnya dalam artikel, ulasan atau video. Anda tidak boleh menggunakannya dengan cara yang membayangkan sesuatu dibuat, diluluskan atau disokong oleh ChoutesOS sedangkan ia tidak, dan versi ChoutesOS yang diubah yang anda kongsikan mesti menggunakan nama dan logo lain.</p>"
     "<p><strong>Menggunakan logo.</strong> Gunakan fail rasmi dalam <a href=\"press.html\">kit media</a>. Kekalkan logo seperti asal: bentuk, warna, perkadaran dan titik-titik huruf C. Biarkan ruang kosong di sekelilingnya, gunakan logo gelap pada latar cerah dan logo putih pada latar gelap atau berwarna, dan jangan meregang, memutar, menukar warna, atau menambah bayang atau kesan lain padanya. Jangan gunakan logo atau watak orang lidi dalam nama atau logo produk anda sendiri. Tulis nama sebagai <strong>ChoutesOS</strong>: satu perkataan, dengan huruf besar C, O dan S.</p>"
     "<p>Linux&reg; ialah tanda dagangan berdaftar Linus Torvalds di Amerika Syarikat dan negara lain. Arch Linux ialah tanda dagangan pemiliknya; ChoutesOS tidak bergabung dengan atau disokong oleh projek Arch Linux. KDE&reg; ialah tanda dagangan berdaftar KDE e.V. Steam&reg; ialah tanda dagangan Valve Corporation. Semua nama dan logo lain milik pemiliknya dan digunakan hanya untuk menerangkan perisian.</p>"),
    ("downloads", "Downloads", "Muat turun",
     "<p>ChoutesOS 2026.11.28 reached its end of life on 30 December 2026, and its installation image is no longer offered. The new version is not released yet; until then, there is nothing to download. When it is released, download ChoutesOS only through choutes.com, and compare the SHA-256 checksum of the file with the one on the download page before you use it. If the image is stored on a third-party file host, the terms and policies of that host apply while you use it.</p>",
     "<p>ChoutesOS 2026.11.28 telah tamat hayat pada 30 Disember 2026, dan imej pemasangannya tidak lagi ditawarkan. Versi baharu belum dikeluarkan; sehingga itu, tiada apa untuk dimuat turun. Apabila ia dikeluarkan, muat turun ChoutesOS hanya melalui choutes.com, dan bandingkan checksum SHA-256 fail dengan yang ada di halaman muat turun sebelum menggunakannya. Jika imej disimpan pada hos fail pihak ketiga, terma dan dasar hos itu terpakai semasa anda menggunakannya.</p>"),
    ("warranty", "No warranty", "Tiada waranti",
     "<p>ChoutesOS is offered free of charge and is provided \"as is\", without warranty of any kind, to the extent permitted by law. Installing an operating system can erase the data on a disk. Back up your files before you install ChoutesOS and before large changes to your computer.</p>"
     "<p>To the extent permitted by law, ChoutesOS and the people who make it are not liable for any loss or damage arising from the use of the websites or the software, including loss of data, loss of profits, or damage to hardware. Nothing in these terms excludes liability that cannot be excluded under the law that applies to you.</p>",
     "<p>ChoutesOS ditawarkan secara percuma dan disediakan \"sebagaimana adanya\", tanpa sebarang waranti, setakat yang dibenarkan oleh undang-undang. Memasang sistem pengendalian boleh memadam data pada cakera. Sandarkan fail anda sebelum memasang ChoutesOS dan sebelum perubahan besar pada komputer anda.</p>"
     "<p>Setakat yang dibenarkan oleh undang-undang, ChoutesOS dan orang yang membuatnya tidak bertanggungjawab atas sebarang kerugian atau kerosakan akibat penggunaan laman web atau perisian, termasuk kehilangan data, kehilangan keuntungan atau kerosakan perkakasan. Tiada apa dalam terma ini mengecualikan liabiliti yang tidak boleh dikecualikan di bawah undang-undang yang terpakai kepada anda.</p>"),
    ("thirdparty", "Third-party services and apps", "Perkhidmatan dan aplikasi pihak ketiga",
     "<p>The websites link to services that ChoutesOS does not run, such as Discord, GitHub, SourceForge, and Sociabuzz. ChoutesOS also includes or offers programs made by others, such as Steam, Spotify, and the apps on Flathub and in the AUR. Those services and programs have their own terms, and you accept them with their providers when you use them.</p>",
     "<p>Laman web memaut kepada perkhidmatan yang tidak dikendalikan oleh ChoutesOS, seperti Discord, GitHub, SourceForge dan Sociabuzz. ChoutesOS juga menyertakan atau menawarkan program yang dibuat oleh pihak lain, seperti Steam, Spotify serta aplikasi di Flathub dan AUR. Perkhidmatan dan program tersebut mempunyai terma sendiri, dan anda menerimanya dengan penyedianya apabila menggunakannya.</p>"),
    ("conduct", "Community", "Komuniti",
     f"<p>In the community spaces of ChoutesOS (the Discord server and the GitHub repositories), please follow the <a href=\"{CONDUCT}\">Code of Conduct</a>. Messages that break it may be removed, and accounts that keep breaking it may be excluded.</p>",
     f"<p>Di ruang komuniti ChoutesOS (pelayan Discord dan repositori GitHub), sila patuhi <a href=\"{CONDUCT}\">Kod Etika</a>. Mesej yang melanggarnya boleh dibuang, dan akaun yang berulang kali melanggarnya boleh disingkirkan.</p>"),
    ("news", "The news at blog.choutes.com", "Berita di blog.choutes.com",
     "<p>Reading blog.choutes.com needs no account, and the news has no accounts and no comments. You can like or dislike a post and share it. Please count once: likes and dislikes made with scripts or other tricks may be removed.</p>",
     "<p>Membaca blog.choutes.com tidak memerlukan akaun, dan laman berita tiada akaun dan tiada ulasan. Anda boleh suka atau tidak suka sesuatu hantaran dan berkongsinya. Sila kira sekali sahaja: suka dan tidak suka yang dibuat dengan skrip atau helah lain boleh dibuang.</p>"),
    ("donations", "Donations", "Derma",
     "<p>Donations are voluntary gifts to support the development of ChoutesOS. They do not buy any product, service, licence, or priority support. Donations are processed by Sociabuzz under its terms; questions about a payment can be sent to Sociabuzz or to me.</p>",
     "<p>Derma ialah pemberian sukarela untuk menyokong pembangunan ChoutesOS. Ia tidak membeli sebarang produk, perkhidmatan, lesen atau sokongan keutamaan. Derma diproses oleh Sociabuzz di bawah termanya; soalan tentang bayaran boleh dihantar kepada Sociabuzz atau kepada saya.</p>"),
    ("changes", "Changes and applicable law", "Perubahan dan undang-undang terpakai",
     "<p>These terms may change when ChoutesOS or the law changes. The date at the top of this page shows the current version; important changes are also announced on the Discord server. These terms are governed by the laws of Malaysia.</p>",
     "<p>Terma ini boleh berubah apabila ChoutesOS atau undang-undang berubah. Tarikh di bahagian atas halaman ini menunjukkan versi semasa; perubahan penting juga diumumkan di pelayan Discord. Terma ini ditadbir oleh undang-undang Malaysia.</p>"),
    ("contact", "Contact", "Hubungi",
     f"<p>Questions about these terms: {_MAIL}.</p>",
     f"<p>Soalan tentang terma ini: {_MAIL}.</p>"),
]

PRIVACY = [
    ("summary", "In short", "Secara ringkas",
     "<p>ChoutesOS does not want your data. The websites have no accounts, no analytics, no advertising, and no tracking, and the operating system sends no usage data or telemetry. The only data that is handled is what any website or internet connection needs to work, described below.</p>",
     "<p>ChoutesOS tidak mahukan data anda. Laman web tiada akaun, tiada analitik, tiada iklan dan tiada penjejakan, dan sistem pengendalian tidak menghantar data penggunaan atau telemetri. Satu-satunya data yang dikendalikan ialah apa yang diperlukan oleh mana-mana laman web atau sambungan internet untuk berfungsi, seperti diterangkan di bawah.</p>"),
    ("who", "Who is responsible", "Siapa yang bertanggungjawab",
     f"<p>ChoutesOS, an independent project based in Malaysia, is responsible for the websites choutes.com, help.choutes.com, blog.choutes.com, and packages.choutes.com and for the ChoutesOS operating system. Contact: {_MAIL}.</p>",
     f"<p>ChoutesOS, projek bebas yang berpangkalan di Malaysia, bertanggungjawab atas laman web choutes.com, help.choutes.com, blog.choutes.com dan packages.choutes.com serta sistem pengendalian ChoutesOS. Hubungi: {_MAIL}.</p>"),
    ("websites", "When you visit the websites", "Apabila anda melawat laman web",
     "<p>The websites are hosted on Cloudflare Pages. To deliver the pages and protect them against attacks, Cloudflare processes technical data of every request: your IP address, the address of the page, the time, and the browser and device information that your browser sends. ChoutesOS does not receive a list of visitors and does not combine this data with anything else. Cloudflare handles it under the <a href=\"https://www.cloudflare.com/privacypolicy/\">Cloudflare Privacy Policy</a>.</p>"
     "<p>The websites load no third-party scripts, fonts, advertising, or social media buttons; everything comes from the website itself. The exceptions are the badges on the download and community pages: their pictures come from DistroScope (distroscope.com) and shields.io, and the two SourceForge award badges load a script from SourceForge (sf-syn.com), so these services receive the request of your browser.</p>"
     "<p>packages.choutes.com serves its files from Cloudflare; files that it does not hold are sent on to the Arch Linux Archive or to GitHub, which then receive the request of your browser or of your computer.</p>",
     "<p>Laman web dihoskan di Cloudflare Pages. Untuk menghantar halaman dan melindunginya daripada serangan, Cloudflare memproses data teknikal setiap permintaan: alamat IP anda, alamat halaman, masa, serta maklumat pelayar dan peranti yang dihantar oleh pelayar anda. ChoutesOS tidak menerima senarai pelawat dan tidak menggabungkan data ini dengan apa-apa lagi. Cloudflare mengendalikannya di bawah <a href=\"https://www.cloudflare.com/privacypolicy/\">Dasar Privasi Cloudflare</a>.</p>"
     "<p>Laman web tidak memuatkan skrip, fon, iklan atau butang media sosial pihak ketiga; semuanya datang daripada laman web itu sendiri. Pengecualiannya ialah lencana di halaman muat turun dan komuniti: gambarnya datang daripada DistroScope (distroscope.com) dan shields.io, dan dua lencana anugerah SourceForge memuatkan skrip daripada SourceForge (sf-syn.com), jadi perkhidmatan ini menerima permintaan pelayar anda.</p>"
     "<p>packages.choutes.com menyajikan failnya dari Cloudflare; fail yang tiada padanya dihantar ke Arch Linux Archive atau GitHub, yang kemudian menerima permintaan pelayar atau komputer anda.</p>"),
    ("storage", "What is stored in your browser", "Apa yang disimpan dalam pelayar anda",
     "<p>Only three small settings are kept in your browser, in small cookies of choutes.com and in its local storage: your language (English, Malay, or Chinese), your theme (light or dark) if you picked one, and that you closed the cookie notice. The cookies are shared by choutes.com, help.choutes.com, and packages.choutes.com, so all three open the same way. They never leave your browser. See the <a href=\"cookies.html\">Cookie Policy</a>.</p>",
     "<p>Hanya tiga tetapan kecil disimpan dalam pelayar anda, dalam kuki kecil choutes.com dan dalam storan tempatannya: bahasa anda (Inggeris, Melayu atau Cina), tema anda (cerah atau gelap) jika anda memilihnya, dan bahawa anda telah menutup notis kuki. Kuki ini dikongsi oleh choutes.com, help.choutes.com dan packages.choutes.com, supaya ketiga-tiganya dibuka dengan cara yang sama. Ia tidak pernah keluar dari pelayar anda. Lihat <a href=\"cookies.html\">Dasar Kuki</a>.</p>"),
    ("downloads", "Downloads", "Muat turun",
     "<p>There is nothing to download at the moment: ChoutesOS 2026.11.28 reached its end of life, and the new version is not released yet. When it is, this policy will say which hosts serve the installation image before the download page offers it.</p>",
     "<p>Tiada apa untuk dimuat turun buat masa ini: ChoutesOS 2026.11.28 telah tamat hayat, dan versi baharu belum dikeluarkan. Apabila ia dikeluarkan, dasar ini akan menyatakan hos mana yang menyajikan imej pemasangan sebelum halaman muat turun menawarkannya.</p>"),
    ("system", "The ChoutesOS operating system", "Sistem pengendalian ChoutesOS",
     "<p>ChoutesOS has no telemetry, no crash reporting to me, and no advertising ID. It connects to the internet only to do what you expect from it:</p>"
     + _ul(["<strong>Updates</strong>: packages.choutes.com (Cloudflare), which sends files it does not hold on to GitHub or the Arch Linux Archive. They see your IP address and which packages are downloaded, as every download server does.",
            "<strong>Apps</strong>: Flathub and FlatPark (FlatPark can be turned off in the settings of Software), and the AUR or the Flatpak repository of an app when you install an app from it.",
            "<strong>The internet check</strong> of the ChoutesOS apps: when the network does not report a working connection, the apps open a connection to github.com, dl.flathub.org, geo.mirror.pkgbuild.com, 1.1.1.1, or 9.9.9.9 and close it again. Nothing is sent."])
     + "<p>The programs you use may connect to their own services, for example Steam, Spotify, Discord, or your web browser; their providers' privacy policies apply. The report of <code>choutes-diag</code> is made on your computer and is only shared if you share it yourself.</p>",
     "<p>ChoutesOS tiada telemetri, tiada laporan ranap kepada saya dan tiada ID pengiklanan. Ia hanya menyambung ke internet untuk melakukan apa yang anda jangkakan:</p>"
     + _ul(["<strong>Kemas kini</strong>: packages.choutes.com (Cloudflare), yang menghantar fail yang tiada padanya ke GitHub atau Arch Linux Archive. Mereka melihat alamat IP anda dan pakej yang dimuat turun, sama seperti setiap pelayan muat turun.",
            "<strong>Aplikasi</strong>: Flathub dan FlatPark (FlatPark boleh dimatikan dalam tetapan Software), dan AUR atau repositori Flatpak sesuatu aplikasi apabila anda memasang aplikasi daripadanya.",
            "<strong>Semakan internet</strong> aplikasi ChoutesOS: apabila rangkaian tidak melaporkan sambungan yang berfungsi, aplikasi membuka sambungan ke github.com, dl.flathub.org, geo.mirror.pkgbuild.com, 1.1.1.1 atau 9.9.9.9 dan menutupnya semula. Tiada apa dihantar."])
     + "<p>Program yang anda gunakan mungkin menyambung ke perkhidmatan mereka sendiri, contohnya Steam, Spotify, Discord atau pelayar web anda; dasar privasi penyedia mereka terpakai. Laporan <code>choutes-diag</code> dibuat pada komputer anda dan hanya dikongsi jika anda sendiri mengongsikannya.</p>"),
    ("news", "The news at blog.choutes.com", "Berita di blog.choutes.com",
     "<p>The news has no accounts and no comments, so it keeps nothing about who you are. You can like, dislike, and share a post.</p>"
     "<p>When you like or dislike a post, blog.choutes.com sets a cookie with a random number, so that you can change your choice and cannot count twice. ChoutesOS keeps, with each like or dislike, only a keyed hash of that number and a keyed hash of your IP address (so that one connection counts once), never the number or the address itself. Share opens the share menu of your device, or copies the address of the post; nothing is sent to ChoutesOS.</p>",
     "<p>Laman berita tiada akaun dan tiada ulasan, jadi ia tidak menyimpan apa-apa tentang siapa anda. Anda boleh suka, tidak suka dan berkongsi hantaran.</p>"
     "<p>Apabila anda suka atau tidak suka sesuatu hantaran, blog.choutes.com menetapkan kuki dengan nombor rawak, supaya anda boleh mengubah pilihan anda dan tidak dikira dua kali. ChoutesOS hanya menyimpan, bersama setiap suka atau tidak suka, cincangan berkunci nombor itu dan cincangan berkunci alamat IP anda (supaya satu sambungan dikira sekali), bukan nombor atau alamat itu sendiri. Kongsi membuka menu kongsi peranti anda, atau menyalin alamat hantaran; tiada apa dihantar kepada ChoutesOS.</p>"),
    ("contact", "When you contact me", "Apabila anda menghubungi saya",
     "<p>If you write to me by email, I use your address and your message only to answer you, and I delete them when they are no longer needed. On Discord and GitHub, what you post is handled by those services under their policies and can be seen by other members.</p>",
     "<p>Jika anda menulis kepada saya melalui e-mel, saya menggunakan alamat dan mesej anda hanya untuk menjawab anda, dan saya memadamnya apabila tidak lagi diperlukan. Di Discord dan GitHub, apa yang anda siarkan dikendalikan oleh perkhidmatan tersebut di bawah dasar mereka dan boleh dilihat oleh ahli lain.</p>"),
    ("rights", "Your rights", "Hak anda",
     f"<p>ChoutesOS keeps almost no personal data: what the news keeps is listed above. If you believe I hold data about you, write to {_MAIL}: you can ask what I hold, ask me to correct or delete it, and complain to the data protection authority of your country. In Malaysia, personal data is protected by the Personal Data Protection Act 2010.</p>",
     f"<p>ChoutesOS hampir tidak menyimpan data peribadi: apa yang disimpan oleh laman berita disenaraikan di atas. Jika anda percaya saya menyimpan data tentang anda, tulis kepada {_MAIL}: anda boleh bertanya apa yang saya simpan, meminta saya membetulkan atau memadamnya, dan membuat aduan kepada pihak berkuasa perlindungan data di negara anda. Di Malaysia, data peribadi dilindungi oleh Akta Perlindungan Data Peribadi 2010.</p>"),
    ("changes", "Changes", "Perubahan",
     "<p>When the websites or the system start to handle data in another way, this policy is changed first. The date at the top shows the current version.</p>",
     "<p>Apabila laman web atau sistem mula mengendalikan data dengan cara lain, dasar ini diubah terlebih dahulu. Tarikh di bahagian atas menunjukkan versi semasa.</p>"),
]

COOKIES = [
    ("summary", "In short", "Secara ringkas",
     "<p>The ChoutesOS websites use no advertising or tracking cookies. They keep three settings in your browser, in small first-party cookies and in local storage: your language, your theme, and that you closed the cookie notice. The cookies belong to choutes.com and are shared with help.choutes.com, blog.choutes.com, and packages.choutes.com, so the websites open in the same language and theme; they are never sent to anyone else. When you like or dislike a post at blog.choutes.com, one more cookie remembers it.</p>",
     "<p>Laman web ChoutesOS tidak menggunakan kuki pengiklanan atau penjejakan. Ia menyimpan tiga tetapan dalam pelayar anda, dalam kuki pihak pertama yang kecil dan dalam storan tempatan: bahasa, tema anda, dan bahawa anda telah menutup notis kuki. Kuki ini milik choutes.com dan dikongsi dengan help.choutes.com, blog.choutes.com dan packages.choutes.com, supaya laman web dibuka dalam bahasa dan tema yang sama; ia tidak pernah dihantar kepada pihak lain. Apabila anda suka atau tidak suka hantaran di blog.choutes.com, satu kuki lagi mengingatinya.</p>"),
    ("stored", "What is stored", "Apa yang disimpan",
     "<table class=\"data-table\"><thead><tr><th>Name</th><th>Where</th><th>Purpose</th><th>How long</th></tr></thead><tbody>"
     "<tr><td><code>choutes-lang</code></td><td>Cookie of choutes.com (shared with its subdomains) and local storage of your browser</td><td>Remembers whether you chose English, Malay, or Chinese</td><td>One year, or until you clear the data of the site</td></tr>"
     "<tr><td><code>choutes-theme</code></td><td>Cookie of choutes.com (shared with its subdomains) and local storage, only when you pick light or dark</td><td>Remembers your theme; without it the websites follow the theme of your device</td><td>One year, or until you clear the data of the site</td></tr>"
     "<tr><td><code>choutes-cookie-notice</code></td><td>Cookie of choutes.com (shared with its subdomains) and local storage, after you press Got it</td><td>Remembers that you closed the cookie notice, so it is not shown again</td><td>One year, or until you clear the data of the site</td></tr>"
     "<tr><td><code>__Host-cb_anon</code></td><td>Cookie of blog.choutes.com, only after you like or dislike something without an account</td><td>A random number that remembers your likes and dislikes, so you can change them and cannot count twice</td><td>One year</td></tr>"
     "<tr><td><code>__cf_bm</code>, <code>cf_clearance</code></td><td>Cookies of Cloudflare, only when its protection is active</td><td>Tell people and automated traffic apart, and keep the websites safe from attacks; strictly necessary</td><td>30 minutes (<code>__cf_bm</code>) or as set by Cloudflare</td></tr>"
     "</tbody></table>",
     "<table class=\"data-table\"><thead><tr><th>Nama</th><th>Di mana</th><th>Tujuan</th><th>Berapa lama</th></tr></thead><tbody>"
     "<tr><td><code>choutes-lang</code></td><td>Kuki choutes.com (dikongsi dengan subdomainnya) dan storan tempatan pelayar anda</td><td>Mengingati sama ada anda memilih bahasa Inggeris, Melayu atau Cina</td><td>Setahun, atau sehingga anda mengosongkan data laman</td></tr>"
     "<tr><td><code>choutes-theme</code></td><td>Kuki choutes.com (dikongsi dengan subdomainnya) dan storan tempatan, hanya apabila anda memilih cerah atau gelap</td><td>Mengingati tema anda; tanpanya laman web mengikut tema peranti anda</td><td>Setahun, atau sehingga anda mengosongkan data laman</td></tr>"
     "<tr><td><code>choutes-cookie-notice</code></td><td>Kuki choutes.com (dikongsi dengan subdomainnya) dan storan tempatan, selepas anda menekan Faham</td><td>Mengingati bahawa anda telah menutup notis kuki, supaya ia tidak dipaparkan lagi</td><td>Setahun, atau sehingga anda mengosongkan data laman</td></tr>"
     "<tr><td><code>__Host-cb_anon</code></td><td>Kuki blog.choutes.com, hanya selepas anda suka atau tidak suka sesuatu tanpa akaun</td><td>Nombor rawak yang mengingati suka dan tidak suka anda, supaya anda boleh mengubahnya dan tidak dikira dua kali</td><td>Setahun</td></tr>"
     "<tr><td><code>__cf_bm</code>, <code>cf_clearance</code></td><td>Kuki Cloudflare, hanya apabila perlindungannya aktif</td><td>Membezakan manusia daripada trafik automatik, dan melindungi laman web daripada serangan; benar-benar perlu</td><td>30 minit (<code>__cf_bm</code>) atau seperti ditetapkan oleh Cloudflare</td></tr>"
     "</tbody></table>"),
    ("thirdparty", "Other websites", "Laman web lain",
     "<p>When you follow a link to another website, such as SourceForge, Discord, GitHub, or Sociabuzz, that website may set its own cookies under its own policy.</p>",
     "<p>Apabila anda mengikuti pautan ke laman web lain, seperti SourceForge, Discord, GitHub atau Sociabuzz, laman web itu mungkin menetapkan kukinya sendiri di bawah dasarnya sendiri.</p>"),
    ("control", "Your choice", "Pilihan anda",
     "<p>Because there are no optional cookies, the websites do not ask for consent. You can clear the language setting and any cookies at any time in the settings of your browser, or block cookies completely; the websites keep working, and only the language choice is forgotten.</p>",
     "<p>Oleh sebab tiada kuki pilihan, laman web tidak meminta kebenaran. Anda boleh mengosongkan tetapan bahasa dan sebarang kuki bila-bila masa dalam tetapan pelayar anda, atau menyekat kuki sepenuhnya; laman web terus berfungsi, dan hanya pilihan bahasa dilupakan.</p>"),
    ("contact", "Contact", "Hubungi",
     f"<p>Questions about cookies or this policy: {_MAIL}.</p>",
     f"<p>Soalan tentang kuki atau dasar ini: {_MAIL}.</p>"),
]

LEGAL = [
    ("terms.html", "Terms of Use", "Terma Penggunaan", "The Terms of Use of the ChoutesOS websites and downloads.",
     "The rules for using the ChoutesOS websites and downloads, in plain words.",
     "Peraturan penggunaan laman web dan muat turun ChoutesOS, dalam bahasa yang mudah.", TERMS),
    ("privacy.html", "Privacy Policy", "Dasar Privasi", "How the ChoutesOS websites and operating system handle data.",
     "What happens with your data when you use the websites and the ChoutesOS operating system.",
     "Apa yang berlaku kepada data anda apabila menggunakan laman web dan sistem pengendalian ChoutesOS.", PRIVACY),
    ("cookies.html", "Cookie Policy", "Dasar Kuki", "The cookies and browser storage of the ChoutesOS websites.",
     "Which cookies and browser storage the ChoutesOS websites use, and why.",
     "Kuki dan storan pelayar yang digunakan oleh laman web ChoutesOS, dan sebabnya.", COOKIES),
]
