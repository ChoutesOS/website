"""The Terms of Use, the Privacy Policy, and the Cookie Policy of Choutes Project (English and Malay).
Facts they rest on (keep them true when something changes):
- the websites are static pages on Cloudflare Pages; no analytics, no advertising, no accounts,
  no forms; the language and theme choices and the closed cookie notice are kept in a first-party cookie of choutes.com and in localStorage ("choutes-lang", "choutes-theme", "choutes-cookie-notice");
- repo.choutes.com reads its list of packages on the Cloudflare server, not from
  the visitor's browser;
- downloads are served by SourceForge (the Download button) and the other hosts on download.html;
- the operating system has no telemetry; it connects to the Arch Linux mirrors, the Choutes
  Project repository on GitHub, Flathub, the AUR (when used), and, to test the connection,
  github.com, dl.flathub.org, geo.mirror.pkgbuild.com, 1.1.1.1, and 9.9.9.9 (choutes-apps
  internet_available); the new tab page of the browser loads site icons from icons.duckduckgo.com.
"""


def _ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


_MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

TERMS = [
    ("about", "About these terms", "Tentang terma ini",
     f"<p>These Terms of Use apply to the websites choutes.com, help.choutes.com, and repo.choutes.com, and to downloading and using Choutes Project. Choutes Project is an independent project based in Malaysia; you can reach it at {_MAIL}.</p>"
     "<p>By using the websites or downloading Choutes Project, you accept these terms. If you do not accept them, please do not use the websites or the downloads.</p>",
     f"<p>Terma Penggunaan ini terpakai pada laman web choutes.com, help.choutes.com dan repo.choutes.com, serta pada muat turun dan penggunaan Choutes Project. Choutes Project ialah projek bebas yang berpangkalan di Malaysia; ia boleh dihubungi di {_MAIL}.</p>"
     "<p>Dengan menggunakan laman web atau memuat turun Choutes Project, anda menerima terma ini. Jika anda tidak menerimanya, sila jangan gunakan laman web atau muat turun tersebut.</p>"),
    ("what", "What Choutes Project is", "Apakah Choutes Project",
     "<p>Choutes Project is a Linux distribution: a collection of free and open-source software, put together and configured so that it can be installed as a complete operating system. It is built on <a href=\"https://archlinux.org/\">Arch Linux</a> and uses the KDE Plasma desktop.</p>"
     "<p>Choutes Project did not create Linux and does not own it. The Linux kernel was created by Linus Torvalds and is developed by thousands of contributors around the world. Arch Linux, KDE Plasma, and the other programs in Choutes Project belong to their own authors. Choutes Project combines this software with its own packages, settings, applications, and artwork.</p>",
     "<p>Choutes Project ialah taburan Linux: himpunan perisian bebas dan sumber terbuka yang disusun dan dikonfigurasikan supaya boleh dipasang sebagai sistem pengendalian yang lengkap. Ia dibina di atas <a href=\"https://archlinux.org/\">Arch Linux</a> dan menggunakan desktop KDE Plasma.</p>"
     "<p>Choutes Project tidak mencipta Linux dan tidak memilikinya. Kernel Linux dicipta oleh Linus Torvalds dan dibangunkan oleh ribuan penyumbang di seluruh dunia. Arch Linux, KDE Plasma dan program lain dalam Choutes Project milik pengarang masing-masing. Choutes Project menggabungkan perisian ini dengan pakej, tetapan, aplikasi dan karya senianya sendiri.</p>"),
    ("licences", "Licences of the software", "Lesen perisian",
     "<p>Every program in Choutes Project is licensed by its authors under its own licence, for example the GNU General Public License (GPL) for the Linux kernel. Those licences, not these terms, decide how you may use, copy, change, and share that software, and nothing in these terms limits the rights they give you.</p>"
     "<p>The packages made by Choutes Project are licensed under the GNU General Public License, version 3 or later. The Choutes Project artwork (logo, wallpapers, stick figure, boot splash, and sounds) is not covered by that licence and may only be used to show or talk about Choutes Project, unless we agree otherwise in writing.</p>"
     f"<p>The source code of the software is available from Arch Linux, the AUR, and the authors of each program. If you cannot find the source code of a package that Choutes Project distributes, write to {_MAIL}.</p>",
     "<p>Setiap program dalam Choutes Project dilesenkan oleh pengarangnya di bawah lesennya sendiri, contohnya GNU General Public License (GPL) bagi kernel Linux. Lesen tersebut, bukan terma ini, yang menentukan cara anda boleh menggunakan, menyalin, mengubah dan berkongsi perisian itu, dan tiada apa dalam terma ini yang mengehadkan hak yang diberikannya kepada anda.</p>"
     "<p>Pakej yang dibuat oleh Choutes Project dilesenkan di bawah GNU General Public License, versi 3 atau lebih baharu. Karya seni Choutes Project (logo, kertas dinding, watak orang lidi, skrin but dan bunyi) tidak termasuk dalam lesen itu dan hanya boleh digunakan untuk menunjukkan atau membincangkan Choutes Project, melainkan kami bersetuju sebaliknya secara bertulis.</p>"
     f"<p>Kod sumber perisian boleh didapati daripada Arch Linux, AUR dan pengarang setiap program. Jika anda tidak menjumpai kod sumber bagi pakej yang diedarkan oleh Choutes Project, tulis kepada {_MAIL}.</p>"),
    ("trademarks", "Names and trademarks", "Nama dan tanda dagangan",
     "<p>The name Choutes Project, its logo, and its stick figure are trademarks of Choutes Project. You may use them to refer to Choutes Project, for example in an article, a review, or a video. You may not use them in a way that suggests that something is made, approved, or supported by Choutes Project when it is not, and a changed version of Choutes Project that you share must use another name and logo.</p>"
     "<p>Linux&reg; is the registered trademark of Linus Torvalds in the U.S. and other countries. Arch Linux is a trademark of its owner; Choutes Project is not affiliated with or endorsed by the Arch Linux project. KDE&reg; is a registered trademark of KDE e.V. Steam&reg; is a trademark of Valve Corporation. All other names and logos belong to their owners and are used only to describe the software.</p>",
     "<p>Nama Choutes Project, logonya dan watak orang lidinya ialah tanda dagangan Choutes Project. Anda boleh menggunakannya untuk merujuk kepada Choutes Project, contohnya dalam artikel, ulasan atau video. Anda tidak boleh menggunakannya dengan cara yang membayangkan sesuatu dibuat, diluluskan atau disokong oleh Choutes Project sedangkan ia tidak, dan versi Choutes Project yang diubah yang anda kongsikan mesti menggunakan nama dan logo lain.</p>"
     "<p>Linux&reg; ialah tanda dagangan berdaftar Linus Torvalds di Amerika Syarikat dan negara lain. Arch Linux ialah tanda dagangan pemiliknya; Choutes Project tidak bergabung dengan atau disokong oleh projek Arch Linux. KDE&reg; ialah tanda dagangan berdaftar KDE e.V. Steam&reg; ialah tanda dagangan Valve Corporation. Semua nama dan logo lain milik pemiliknya dan digunakan hanya untuk menerangkan perisian.</p>"),
    ("downloads", "Downloads", "Muat turun",
     "<p>The installation image is stored on third-party file hosts: SourceForge serves the Download button, and the other hosts are listed on the download page. Their own terms and policies apply while you use them. Download Choutes Project only through choutes.com, and compare the SHA-256 checksum of the file with the one on the download page before you use it.</p>",
     "<p>Imej pemasangan disimpan pada hos fail pihak ketiga: SourceForge melayani butang Muat turun, dan hos lain disenaraikan di halaman muat turun. Terma dan dasar mereka sendiri terpakai semasa anda menggunakannya. Muat turun Choutes Project hanya melalui choutes.com, dan bandingkan checksum SHA-256 fail dengan yang ada di halaman muat turun sebelum menggunakannya.</p>"),
    ("warranty", "No warranty", "Tiada waranti",
     "<p>Choutes Project is offered free of charge and is provided \"as is\", without warranty of any kind, to the extent permitted by law. Installing an operating system can erase the data on a disk. Back up your files before you install Choutes Project and before large changes to your computer.</p>"
     "<p>To the extent permitted by law, Choutes Project and the people who make it are not liable for any loss or damage arising from the use of the websites or the software, including loss of data, loss of profits, or damage to hardware. Nothing in these terms excludes liability that cannot be excluded under the law that applies to you.</p>",
     "<p>Choutes Project ditawarkan secara percuma dan disediakan \"sebagaimana adanya\", tanpa sebarang waranti, setakat yang dibenarkan oleh undang-undang. Memasang sistem pengendalian boleh memadam data pada cakera. Sandarkan fail anda sebelum memasang Choutes Project dan sebelum perubahan besar pada komputer anda.</p>"
     "<p>Setakat yang dibenarkan oleh undang-undang, Choutes Project dan orang yang membuatnya tidak bertanggungjawab atas sebarang kerugian atau kerosakan akibat penggunaan laman web atau perisian, termasuk kehilangan data, kehilangan keuntungan atau kerosakan perkakasan. Tiada apa dalam terma ini mengecualikan liabiliti yang tidak boleh dikecualikan di bawah undang-undang yang terpakai kepada anda.</p>"),
    ("thirdparty", "Third-party services and apps", "Perkhidmatan dan aplikasi pihak ketiga",
     "<p>The websites link to services that Choutes Project does not run, such as Discord, GitHub, SourceForge, and Sociabuzz. Choutes Project also includes or offers programs made by others, such as Steam, Spotify, and the apps on Flathub and in the AUR. Those services and programs have their own terms, and you accept them with their providers when you use them.</p>",
     "<p>Laman web memaut kepada perkhidmatan yang tidak dikendalikan oleh Choutes Project, seperti Discord, GitHub, SourceForge dan Sociabuzz. Choutes Project juga menyertakan atau menawarkan program yang dibuat oleh pihak lain, seperti Steam, Spotify serta aplikasi di Flathub dan AUR. Perkhidmatan dan program tersebut mempunyai terma sendiri, dan anda menerimanya dengan penyedianya apabila menggunakannya.</p>"),
    ("conduct", "Community", "Komuniti",
     f"<p>In the community spaces of Choutes Project (the Discord server and the GitHub repositories), please follow the <a href=\"{CONDUCT}\">Code of Conduct</a>. Messages that break it may be removed, and accounts that keep breaking it may be excluded.</p>",
     f"<p>Di ruang komuniti Choutes Project (pelayan Discord dan repositori GitHub), sila patuhi <a href=\"{CONDUCT}\">Kod Etika</a>. Mesej yang melanggarnya boleh dibuang, dan akaun yang berulang kali melanggarnya boleh disingkirkan.</p>"),
    ("donations", "Donations", "Derma",
     "<p>Donations are voluntary gifts to support the development of Choutes Project. They do not buy any product, service, licence, or priority support. Donations are processed by Sociabuzz under its terms; questions about a payment can be sent to Sociabuzz or to us.</p>",
     "<p>Derma ialah pemberian sukarela untuk menyokong pembangunan Choutes Project. Ia tidak membeli sebarang produk, perkhidmatan, lesen atau sokongan keutamaan. Derma diproses oleh Sociabuzz di bawah termanya; soalan tentang bayaran boleh dihantar kepada Sociabuzz atau kepada kami.</p>"),
    ("changes", "Changes and applicable law", "Perubahan dan undang-undang terpakai",
     "<p>These terms may change when Choutes Project or the law changes. The date at the top of this page shows the current version; important changes are also announced on the Discord server. These terms are governed by the laws of Malaysia.</p>",
     "<p>Terma ini boleh berubah apabila Choutes Project atau undang-undang berubah. Tarikh di bahagian atas halaman ini menunjukkan versi semasa; perubahan penting juga diumumkan di pelayan Discord. Terma ini ditadbir oleh undang-undang Malaysia.</p>"),
    ("contact", "Contact", "Hubungi",
     f"<p>Questions about these terms: {_MAIL}.</p>",
     f"<p>Soalan tentang terma ini: {_MAIL}.</p>"),
]

PRIVACY = [
    ("summary", "In short", "Secara ringkas",
     "<p>Choutes Project does not want your data. The websites have no accounts, no analytics, no advertising, and no tracking, and the operating system sends no usage data or telemetry. The only data that is handled is what any website or internet connection needs to work, described below.</p>",
     "<p>Choutes Project tidak mahukan data anda. Laman web tiada akaun, tiada analitik, tiada iklan dan tiada penjejakan, dan sistem pengendalian tidak menghantar data penggunaan atau telemetri. Satu-satunya data yang dikendalikan ialah apa yang diperlukan oleh mana-mana laman web atau sambungan internet untuk berfungsi, seperti diterangkan di bawah.</p>"),
    ("who", "Who is responsible", "Siapa yang bertanggungjawab",
     f"<p>Choutes Project, an independent project based in Malaysia, is responsible for the websites choutes.com, help.choutes.com, blog.choutes.com, and repo.choutes.com and for the Choutes Project operating system. Contact: {_MAIL}.</p>",
     f"<p>Choutes Project, projek bebas yang berpangkalan di Malaysia, bertanggungjawab atas laman web choutes.com, help.choutes.com, blog.choutes.com dan repo.choutes.com serta sistem pengendalian Choutes Project. Hubungi: {_MAIL}.</p>"),
    ("websites", "When you visit the websites", "Apabila anda melawat laman web",
     "<p>The websites are hosted on Cloudflare Pages. To deliver the pages and protect them against attacks, Cloudflare processes technical data of every request: your IP address, the address of the page, the time, and the browser and device information that your browser sends. Choutes Project does not receive a list of visitors and does not combine this data with anything else. Cloudflare handles it under the <a href=\"https://www.cloudflare.com/privacypolicy/\">Cloudflare Privacy Policy</a>.</p>"
     "<p>The websites load no third-party scripts, fonts, advertising, or social media buttons; everything comes from the website itself. The one exception is the account page of the news (below), which uses Cloudflare Turnstile. The sum before a download is checked in your browser and nothing is sent.</p>"
     "<p>repo.choutes.com serves its files from Cloudflare; files that it does not hold are sent on to the Arch Linux Archive or to GitHub, which then receive the request of your browser or of pacman.</p>",
     "<p>Laman web dihoskan di Cloudflare Pages. Untuk menghantar halaman dan melindunginya daripada serangan, Cloudflare memproses data teknikal setiap permintaan: alamat IP anda, alamat halaman, masa, serta maklumat pelayar dan peranti yang dihantar oleh pelayar anda. Choutes Project tidak menerima senarai pelawat dan tidak menggabungkan data ini dengan apa-apa lagi. Cloudflare mengendalikannya di bawah <a href=\"https://www.cloudflare.com/privacypolicy/\">Dasar Privasi Cloudflare</a>.</p>"
     "<p>Laman web tidak memuatkan skrip, fon, iklan atau butang media sosial pihak ketiga; semuanya datang daripada laman web itu sendiri. Satu-satunya pengecualian ialah halaman akaun berita (di bawah), yang menggunakan Cloudflare Turnstile. Soalan matematik sebelum muat turun disemak dalam pelayar anda dan tiada apa dihantar.</p>"
     "<p>repo.choutes.com menyajikan failnya dari Cloudflare; fail yang tiada padanya dihantar ke Arch Linux Archive atau GitHub, yang kemudian menerima permintaan pelayar anda atau pacman.</p>"),
    ("storage", "What is stored in your browser", "Apa yang disimpan dalam pelayar anda",
     "<p>Only three small settings are kept in your browser, in small cookies of choutes.com and in its local storage: your language (English or Malay), your theme (light or dark) if you picked one, and that you closed the cookie notice. The cookies are shared by choutes.com, help.choutes.com, and repo.choutes.com, so all three open the same way. They never leave your browser. See the <a href=\"cookies.html\">Cookie Policy</a>.</p>",
     "<p>Hanya tiga tetapan kecil disimpan dalam pelayar anda, dalam kuki kecil choutes.com dan dalam storan tempatannya: bahasa anda (Inggeris atau Melayu), tema anda (cerah atau gelap) jika anda memilihnya, dan bahawa anda telah menutup notis kuki, supaya laman web dibuka dengan cara yang sama pada kali seterusnya. Ia tidak pernah keluar dari pelayar anda. Lihat <a href=\"cookies.html\">Dasar Kuki</a>.</p>"),
    ("downloads", "When you download Choutes Project", "Apabila anda memuat turun Choutes Project",
     "<p>The Download button opens SourceForge in a new tab; the other download servers are listed on the download page. These hosts receive your request directly and handle it under their own privacy policies, which each of them links at the bottom of its pages.</p>"
     "<p>Before a download starts, the website checks from the servers of Cloudflare whether the chosen download link still works. That check is a request from Cloudflare to the download host; it carries nothing about you.</p>",
     "<p>Butang Muat turun membuka SourceForge dalam tab baharu; pelayan muat turun lain disenaraikan di halaman muat turun. Hos ini menerima permintaan anda secara terus dan mengendalikannya di bawah dasar privasi mereka sendiri, yang dipautkan oleh setiap hos di bahagian bawah halamannya.</p>"
     "<p>Sebelum muat turun bermula, laman web menyemak dari pelayan Cloudflare sama ada pautan muat turun yang dipilih masih berfungsi. Semakan itu ialah permintaan daripada Cloudflare kepada hos muat turun; ia tidak membawa apa-apa tentang anda.</p>"),
    ("system", "The Choutes Project operating system", "Sistem pengendalian Choutes Project",
     "<p>Choutes Project has no telemetry, no crash reporting to us, and no advertising ID. It connects to the internet only to do what you expect from it:</p>"
     + _ul(["<strong>Updates</strong>: the Choutes Project mirror repo.choutes.com (Cloudflare), with GitHub and the Arch Linux Archive as the fallback. They see your IP address and which packages are downloaded, as every download server does.",
            "<strong>Apps</strong>: Flathub, and the AUR when you install an app from it.",
            "<strong>The internet check</strong> of the Choutes Project apps: when the network does not report a working connection, the apps open a connection to github.com, dl.flathub.org, geo.mirror.pkgbuild.com, 1.1.1.1, or 9.9.9.9 and close it again. Nothing is sent.",
            "<strong>The new tab page</strong> of the browser loads the small icons of your shortcuts from the icon service of DuckDuckGo."])
     + "<p>The programs you use may connect to their own services, for example Steam, Spotify, Discord, ZapZap (WhatsApp), and the Helium browser; their providers' privacy policies apply. The report of <code>choutes-diag</code> is made on your computer and is only shared if you share it yourself.</p>",
     "<p>Choutes Project tiada telemetri, tiada laporan ranap kepada kami dan tiada ID pengiklanan. Ia hanya menyambung ke internet untuk melakukan apa yang anda jangkakan:</p>"
     + _ul(["<strong>Kemas kini</strong>: cermin pakej Arch Linux dan repositori pakej Choutes Project di GitHub. Mereka melihat alamat IP anda dan pakej yang dimuat turun, sama seperti setiap pelayan muat turun.",
            "<strong>Aplikasi</strong>: Flathub, dan AUR apabila anda memasang aplikasi daripadanya.",
            "<strong>Semakan internet</strong> aplikasi Choutes Project: apabila rangkaian tidak melaporkan sambungan yang berfungsi, aplikasi membuka sambungan ke github.com, dl.flathub.org, geo.mirror.pkgbuild.com, 1.1.1.1 atau 9.9.9.9 dan menutupnya semula. Tiada apa dihantar.",
            "<strong>Halaman tab baharu</strong> pelayar memuatkan ikon kecil pintasan anda daripada perkhidmatan ikon DuckDuckGo."])
     + "<p>Program yang anda gunakan mungkin menyambung ke perkhidmatan mereka sendiri, contohnya Steam, Spotify, Discord, ZapZap (WhatsApp) dan pelayar Helium; dasar privasi penyedia mereka terpakai. Laporan <code>choutes-diag</code> dibuat pada komputer anda dan hanya dikongsi jika anda sendiri mengongsikannya.</p>"),
    ("news", "The news at blog.choutes.com", "Berita di blog.choutes.com",
     "<p>Reading the news needs no account. To comment, and to like or dislike posts and comments, you make an account with a username and a password; no e-mail address is asked. When the account is made, the website shows a recovery key once: it is the only way to set a new password when you forget it.</p>"
     "<p>Choutes Project keeps: your username; your display name; your picture (one of the pictures of the website, or a picture you upload: PNG, JPEG, or WebP of at most 500 KB, stored on Cloudflare R2); a salted hash of your password and a fingerprint of your recovery key (never the password or the key themselves); your comments, likes, and dislikes; when you made the account and when you last used it; and, when you wrote something rude, how often and until when you cannot comment.</p>"
     "<p>For the safety of the news, what an account does is written down: signing in and out, wrong passwords, comments, likes and dislikes, changes to the profile, the picture, and the password, and rude texts. Only the maintainer of Choutes Project can see it, to stop misuse; it is deleted after 90 days. No IP address and no information about your device are kept.</p>"
     "<p>Your username, display name, picture, and comments are public. When you make an account, Cloudflare Turnstile checks that you are a person (it runs from challenges.cloudflare.com under the privacy policy of Cloudflare). An account that is not used for 30 days is deleted by itself, with its password, picture, and activity; its comments stay, shown as &ldquo;Deleted account&rdquo;, and its likes and dislikes keep counting without a name. On the account page you can delete your account yourself, and choose to delete your comments with it. The maintainer can delete comments and accounts that break the rules.</p>",
     "<p>Membaca berita tidak memerlukan akaun. Untuk mengulas, dan untuk suka atau tidak suka hantaran dan ulasan, anda membuat akaun dengan nama pengguna dan kata laluan; tiada alamat e-mel diminta. Semasa akaun dibuat, laman web menunjukkan kunci pemulihan sekali sahaja: ia satu-satunya cara untuk menetapkan kata laluan baharu apabila anda terlupa.</p>"
     "<p>Choutes Project menyimpan: nama pengguna anda; nama paparan anda; gambar anda (salah satu gambar laman web, atau gambar yang anda muat naik: PNG, JPEG atau WebP paling besar 500 KB, disimpan di Cloudflare R2); cincangan bergaram kata laluan anda dan cap jari kunci pemulihan anda (bukan kata laluan atau kunci itu sendiri); ulasan, suka dan tidak suka anda; bila anda membuat akaun dan bila anda terakhir menggunakannya; dan, apabila anda menulis sesuatu yang kasar, berapa kerap dan sehingga bila anda tidak boleh mengulas.</p>"
     "<p>Demi keselamatan berita, apa yang dilakukan oleh akaun dicatat: log masuk dan log keluar, kata laluan salah, ulasan, suka dan tidak suka, perubahan profil, gambar dan kata laluan, serta teks kasar. Hanya penyelenggara Choutes Project boleh melihatnya, untuk menghentikan salah guna; ia dipadam selepas 90 hari. Tiada alamat IP dan tiada maklumat tentang peranti anda disimpan.</p>"
     "<p>Nama pengguna, nama paparan, gambar dan ulasan anda adalah awam. Apabila anda membuat akaun, Cloudflare Turnstile menyemak bahawa anda manusia (ia berjalan dari challenges.cloudflare.com di bawah dasar privasi Cloudflare). Akaun yang tidak digunakan selama 30 hari dipadam dengan sendirinya, bersama kata laluan, gambar dan aktivitinya; ulasannya kekal, ditunjukkan sebagai &ldquo;Akaun dipadam&rdquo;, dan suka serta tidak sukanya terus dikira tanpa nama. Di halaman akaun anda boleh memadam akaun anda sendiri, dan memilih untuk memadam ulasan anda bersamanya. Penyelenggara boleh memadam ulasan dan akaun yang melanggar peraturan.</p>"),
    ("contact", "When you contact us", "Apabila anda menghubungi kami",
     "<p>If you write to us by email, we use your address and your message only to answer you, and we delete them when they are no longer needed. On Discord and GitHub, what you post is handled by those services under their policies and can be seen by other members.</p>",
     "<p>Jika anda menulis kepada kami melalui e-mel, kami menggunakan alamat dan mesej anda hanya untuk menjawab anda, dan kami memadamnya apabila tidak lagi diperlukan. Di Discord dan GitHub, apa yang anda siarkan dikendalikan oleh perkhidmatan tersebut di bawah dasar mereka dan boleh dilihat oleh ahli lain.</p>"),
    ("rights", "Your rights", "Hak anda",
     f"<p>Because Choutes Project keeps almost no personal data, there is usually nothing to look up or delete. If you believe we hold data about you, write to {_MAIL}: you can ask what we hold, ask us to correct or delete it, and complain to the data protection authority of your country. In Malaysia, personal data is protected by the Personal Data Protection Act 2010.</p>",
     f"<p>Oleh sebab Choutes Project hampir tidak menyimpan data peribadi, biasanya tiada apa untuk dicari atau dipadam. Jika anda percaya kami menyimpan data tentang anda, tulis kepada {_MAIL}: anda boleh bertanya apa yang kami simpan, meminta kami membetulkan atau memadamnya, dan membuat aduan kepada pihak berkuasa perlindungan data di negara anda. Di Malaysia, data peribadi dilindungi oleh Akta Perlindungan Data Peribadi 2010.</p>"),
    ("changes", "Changes", "Perubahan",
     "<p>When the websites or the system start to handle data in another way, this policy is changed first. The date at the top shows the current version.</p>",
     "<p>Apabila laman web atau sistem mula mengendalikan data dengan cara lain, dasar ini diubah terlebih dahulu. Tarikh di bahagian atas menunjukkan versi semasa.</p>"),
]

COOKIES = [
    ("summary", "In short", "Secara ringkas",
     "<p>The Choutes Project websites use no advertising or tracking cookies. They keep three settings in your browser, in small first-party cookies and in local storage: your language, your theme, and that you closed the cookie notice. The cookies belong to choutes.com and are shared with help.choutes.com, blog.choutes.com, and repo.choutes.com, so the websites open in the same language and theme; they are never sent to anyone else. When you sign in to the news at blog.choutes.com, one more cookie keeps you signed in.</p>",
     "<p>Laman web Choutes Project tidak menggunakan kuki pengiklanan atau penjejakan. Ia menyimpan tiga tetapan dalam pelayar anda, dalam kuki pihak pertama yang kecil dan dalam storan tempatan: bahasa, tema anda, dan bahawa anda telah menutup notis kuki. Kuki ini milik choutes.com dan dikongsi dengan help.choutes.com, blog.choutes.com dan repo.choutes.com, supaya laman web dibuka dalam bahasa dan tema yang sama; ia tidak pernah dihantar kepada pihak lain. Apabila anda log masuk ke berita di blog.choutes.com, satu kuki lagi mengekalkan log masuk anda.</p>"),
    ("stored", "What is stored", "Apa yang disimpan",
     "<table class=\"data-table\"><thead><tr><th>Name</th><th>Where</th><th>Purpose</th><th>How long</th></tr></thead><tbody>"
     "<tr><td><code>choutes-lang</code></td><td>Cookie of choutes.com (shared with its subdomains) and local storage of your browser</td><td>Remembers whether you chose English or Malay</td><td>One year, or until you clear the data of the site</td></tr>"
     "<tr><td><code>choutes-theme</code></td><td>Cookie of choutes.com (shared with its subdomains) and local storage, only when you pick light or dark</td><td>Remembers your theme; without it the websites follow the theme of your device</td><td>One year, or until you clear the data of the site</td></tr>"
     "<tr><td><code>choutes-cookie-notice</code></td><td>Cookie of choutes.com (shared with its subdomains) and local storage, after you press Got it</td><td>Remembers that you closed the cookie notice, so it is not shown again</td><td>One year, or until you clear the data of the site</td></tr>"
     "<tr><td><code>cb_session</code></td><td>Cookie of blog.choutes.com, only when you sign in to the news</td><td>Keeps you signed in, so that you can comment and like</td><td>30 days, or until you sign out</td></tr>"
     "<tr><td><code>__cf_bm</code>, <code>cf_clearance</code></td><td>Cookies of Cloudflare, only when its protection is active</td><td>Tell people and automated traffic apart, and keep the websites safe from attacks; strictly necessary</td><td>30 minutes (<code>__cf_bm</code>) or as set by Cloudflare</td></tr>"
     "</tbody></table>",
     "<table class=\"data-table\"><thead><tr><th>Nama</th><th>Di mana</th><th>Tujuan</th><th>Berapa lama</th></tr></thead><tbody>"
     "<tr><td><code>choutes-lang</code></td><td>Kuki choutes.com (dikongsi dengan subdomainnya) dan storan tempatan pelayar anda</td><td>Mengingati sama ada anda memilih bahasa Inggeris atau Melayu</td><td>Setahun, atau sehingga anda mengosongkan data laman</td></tr>"
     "<tr><td><code>choutes-theme</code></td><td>Kuki choutes.com (dikongsi dengan subdomainnya) dan storan tempatan, hanya apabila anda memilih cerah atau gelap</td><td>Mengingati tema anda; tanpanya laman web mengikut tema peranti anda</td><td>Setahun, atau sehingga anda mengosongkan data laman</td></tr>"
     "<tr><td><code>choutes-cookie-notice</code></td><td>Kuki choutes.com (dikongsi dengan subdomainnya) dan storan tempatan, selepas anda menekan Faham</td><td>Mengingati bahawa anda telah menutup notis kuki, supaya ia tidak dipaparkan lagi</td><td>Setahun, atau sehingga anda mengosongkan data laman</td></tr>"
     "<tr><td><code>cb_session</code></td><td>Kuki blog.choutes.com, hanya apabila anda log masuk ke berita</td><td>Mengekalkan log masuk anda, supaya anda boleh mengulas dan suka</td><td>30 hari, atau sehingga anda log keluar</td></tr>"
     "<tr><td><code>__cf_bm</code>, <code>cf_clearance</code></td><td>Kuki Cloudflare, hanya apabila perlindungannya aktif</td><td>Membezakan manusia daripada trafik automatik, dan melindungi laman web daripada serangan; benar-benar perlu</td><td>30 minit (<code>__cf_bm</code>) atau seperti ditetapkan oleh Cloudflare</td></tr>"
     "</tbody></table>"),
    ("thirdparty", "Other websites", "Laman web lain",
     "<p>When you follow a link to another website, such as SourceForge, the other download servers, Discord, GitHub, or Sociabuzz, that website may set its own cookies under its own policy.</p>",
     "<p>Apabila anda mengikuti pautan ke laman web lain, seperti SourceForge, pelayan muat turun lain, Discord, GitHub atau Sociabuzz, laman web itu mungkin menetapkan kukinya sendiri di bawah dasarnya sendiri.</p>"),
    ("control", "Your choice", "Pilihan anda",
     "<p>Because there are no optional cookies, the websites do not ask for consent. You can clear the language setting and any cookies at any time in the settings of your browser, or block cookies completely; the websites keep working, and only the language choice is forgotten.</p>",
     "<p>Oleh sebab tiada kuki pilihan, laman web tidak meminta kebenaran. Anda boleh mengosongkan tetapan bahasa dan sebarang kuki bila-bila masa dalam tetapan pelayar anda, atau menyekat kuki sepenuhnya; laman web terus berfungsi, dan hanya pilihan bahasa dilupakan.</p>"),
    ("contact", "Contact", "Hubungi",
     f"<p>Questions about cookies or this policy: {_MAIL}.</p>",
     f"<p>Soalan tentang kuki atau dasar ini: {_MAIL}.</p>"),
]

LEGAL = [
    ("terms.html", "Terms of Use", "Terma Penggunaan", "The Terms of Use of the Choutes Project websites and downloads.",
     "The rules for using the Choutes Project websites and downloads, in plain words.",
     "Peraturan penggunaan laman web dan muat turun Choutes Project, dalam bahasa yang mudah.", TERMS),
    ("privacy.html", "Privacy Policy", "Dasar Privasi", "How the Choutes Project websites and operating system handle data.",
     "What happens with your data when you use the websites and the Choutes Project operating system.",
     "Apa yang berlaku kepada data anda apabila menggunakan laman web dan sistem pengendalian Choutes Project.", PRIVACY),
    ("cookies.html", "Cookie Policy", "Dasar Kuki", "The cookies and browser storage of the Choutes Project websites.",
     "Which cookies and browser storage the Choutes Project websites use, and why.",
     "Kuki dan storan pelayar yang digunakan oleh laman web Choutes Project, dan sebabnya.", COOKIES),
]
