#!/usr/bin/env python3
"""Builds repo.choutes.com, the Choutes Project mirror (English first, Malay second): the pages that the
Worker choutes-repo serves from the R2 bucket choutes-repo (under _site/), next to the files of the
mirror. index.html (the repository and its packages), package.html (one package), browse.html (every
folder of the mirror: its files, with search and download), 404.html. Every address is absolute,
because browse.html is served for every folder. reposite6.py [OUT]"""
import pathlib
import re
import shutil
import sys

HERE_DIR = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE_DIR.parent / "repo.choutes.com"
exec(compile((HERE_DIR / "common6.py").read_text(encoding="utf-8"), str(HERE_DIR / "common6.py"), "exec"))
set_site("pkgs")
V = ASSET_V
GITHUB = "https://github.com/Choutes-Project/packages/releases/tag/repo-x86_64"
FPR = "45EE 66CD 70D6 F24F 3188  C04B 9E96 425D 7F3A 3F8A"
SNAP = "2026/11/15"
MASCOT = lambda pose, cls: f'<img class="mascot {cls}" src="assets/img/mascot-{pose}.svg" width="200" height="300" alt="">'
MESH = '<div class="mesh" aria-hidden="true"><i></i><i></i><i></i><i></i></div>'


def write(name, title_en, title_ms, desc, h1_en, h1_ms, lead_en, lead_ms, body, scripts=("site.js", "packages.js")):
    head = f"""<section class="page-head">
  {MESH}<div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    {b("span", "Choutes Project", "Choutes Project", 'class="eyebrow"')}
    {b("h1", h1_en, h1_ms)}
    {b("p", lead_en, lead_ms, 'class="lead"')}
  </div>
</section>"""
    page(OUT, name, title_en, title_ms, desc, head + body, current="pkgs",
         extra_head=f'<link rel="stylesheet" href="assets/css/packages.css?v={V}">\n',
         scripts=scripts, noindex=(name in ("404.html",)))


def absolute(path):
    """The addresses of a page made absolute: the same page is served for every folder."""
    t = path.read_text(encoding="utf-8")
    t = t.replace('<base href="/">\n', "")
    t = re.sub(r'(href|src)="(assets/)', r'\1="/\2', t)
    t = t.replace('href="package.html', 'href="/package.html').replace('href="./#', 'href="/#').replace('href="./"', 'href="/"')
    t = t.replace('href="browse.html', 'href="/')
    if re.search(r'(href|src)="(?!/|https?:|mailto:|#)', t):
        sys.exit(f"reposite6: {path.name} still has a relative address: " + re.search(r'(href|src)="(?!/|https?:|mailto:|#)[^"]*', t).group(0))
    path.write_text(t, encoding="utf-8")


if OUT.exists():
    shutil.rmtree(OUT)
copy_assets(OUT, ["contour.webp", "logo-icon.webp"])
FOLDERS = [("x86_64/", "The Choutes Project repository", "Repositori Choutes Project", "choutes: the signed packages, the database, and the lists of packages and files.",
            "choutes: pakej bertandatangan, pangkalan data, dan senarai pakej dan fail."),
           (f"archive/repos/{SNAP}/core/os/x86_64/", "Arch Linux core", "Arch Linux core", f"The base system, from {SNAP}.", f"Sistem asas, dari {SNAP}."),
           (f"archive/repos/{SNAP}/extra/os/x86_64/", "Arch Linux extra", "Arch Linux extra", f"The desktop, drivers, and programs, from {SNAP}.", f"Desktop, pemacu dan program, dari {SNAP}."),
           (f"archive/repos/{SNAP}/multilib/os/x86_64/", "Arch Linux multilib", "Arch Linux multilib", f"The 32-bit libraries for games, from {SNAP}.", f"Pustaka 32-bit untuk permainan, dari {SNAP}.")]
cards = "".join(f'<a class="rb-card" href="/{p}"><strong>{t(en, ms)}</strong><small>{t(den, dms)}</small><b>/{p}</b></a>'
                for p, en, ms, den, dms in FOLDERS)
body = f"""<section class="section">
  <div class="wrap">
    <div class="pk-status">
      {MASCOT("stand", "pk-mascot")}
      <div>
        {b("h2", "The Choutes Project mirror", "Cermin Choutes Project")}
        {b("p", "Every Choutes Project computer gets its updates from here: the signed Choutes Project packages (desktop, applications, settings, kernels, and the keyring), and the Arch Linux packages of the tested date. A file that the mirror does not hold is sent on to GitHub or to the Arch Linux Archive, so an update always finds it.",
               "Setiap komputer Choutes Project mendapat kemas kini dari sini: pakej Choutes Project bertandatangan (desktop, aplikasi, tetapan, kernel dan keyring), dan pakej Arch Linux pada tarikh yang diuji. Fail yang tiada dalam cermin dihantar ke GitHub atau Arch Linux Archive, jadi kemas kini sentiasa menjumpainya.")}
        <ul class="pk-facts">
          <li><span>{t("Repository", "Repositori")}</span><code>choutes</code></li>
          <li><span>{t("Architecture", "Seni bina")}</span><code>x86_64</code></li>
          <li><span>{t("Packages", "Pakej")}</span><code id="pk-count">&ndash;</code></li>
          <li><span>{t("Last update", "Kemas kini terakhir")}</span><code id="pk-updated">&ndash;</code></li>
          <li><span>{t("Arch Linux date", "Tarikh Arch Linux")}</span><code>{SNAP}</code></li>
        </ul>
      </div>
    </div>
  </div>
</section>
<section class="section" id="packages">
  <div class="wrap">
    <div class="section-head">
      {b("h2", "Packages", "Pakej")}
      {b("p", "The Choutes Project packages that are published now. Computers with Choutes Project get them as updates in Software; nothing needs to be downloaded by hand.",
             "Pakej Choutes Project yang diterbitkan sekarang. Komputer dengan Choutes Project mendapatnya sebagai kemas kini dalam Software; tiada apa yang perlu dimuat turun secara manual.")}
    </div>
    <form class="pk-tools" id="pk-search" role="search">
      <label class="pk-field pk-q">{t("Package name or description", "Nama atau keterangan pakej")}
        <input id="pk-q" type="search" autocomplete="off" spellcheck="false" placeholder="e.g. choutes-store" data-placeholder-en="e.g. choutes-store" data-placeholder-ms="cth. choutes-store"></label>
      <label class="pk-field">{t("Architecture", "Seni bina")}
        <select id="pk-arch"><option value="" data-text-en="All architectures" data-text-ms="Semua seni bina">All architectures</option><option value="any">any</option><option value="x86_64">x86_64</option></select></label>
      <div class="pk-actions"><button class="btn btn-light" type="submit">{t("Search", "Cari")}</button><button class="btn btn-ghost" type="button" id="pk-reset">{t("Reset", "Set semula")}</button></div>
    </form>
    <p class="pk-info" id="pk-info" aria-live="polite"></p>
    <div class="table-scroll">
      <table class="req pk-table">
        <thead><tr>
          <th scope="col">{t("Package", "Pakej")}</th>
          <th scope="col">{t("Version", "Versi")}</th>
          <th scope="col">{t("Architecture", "Seni bina")}</th>
          <th scope="col">{t("Size", "Saiz")}</th>
          <th scope="col">{t("Last updated", "Kemas kini terakhir")}</th>
          <th scope="col"><span class="sr-only">{t("Download", "Muat turun")}</span></th>
        </tr></thead>
        <tbody id="pk-list">
          <tr><td colspan="6">{t("Loading the list of packages…", "Memuatkan senarai pakej…")}</td></tr>
        </tbody>
      </table>
    </div>
    <div class="pk-foot">
      <label class="pk-per">{t("Rows per page", "Baris setiap halaman")} <select id="pk-per"><option>15</option><option>30</option><option>50</option><option value="all" data-text-en="All" data-text-ms="Semua">All</option></select></label>
      <nav class="pk-pager" id="pk-pager" aria-label="Pages"></nav>
    </div>
  </div>
</section>
<section class="section" id="files">
  <div class="wrap">
    <div class="section-head">
      {b("h2", "All files", "Semua fail")}
      {b("p", 'Every folder of the mirror, with every file to download and a search. <a href="/x86_64/">Open the file list</a>.',
             'Setiap folder cermin, dengan setiap fail untuk dimuat turun dan carian. <a href="/x86_64/">Buka senarai fail</a>.')}
    </div>
    <div class="rb-cards">{cards}</div>
  </div>
</section>
<section class="section" id="use">
  <div class="wrap pk-grid">
    <div>
      {b("h2", "How computers use it", "Cara komputer menggunakannya")}
      {b("p", "Choutes Project reads the mirror through two lists. The Choutes Project repository comes before the Arch Linux repositories, so its packages take the place of packages with the same name.",
             "Choutes Project membaca cermin melalui dua senarai. Repositori Choutes Project diletakkan sebelum repositori Arch Linux, jadi pakejnya menggantikan pakej yang sama nama.")}
      <pre><code># /etc/pacman.d/choutes-mirrorlist
Server = https://repo.choutes.com/$arch
Server = https://github.com/Choutes-Project/packages/releases/download/repo-$arch

# /etc/pacman.d/choutes-snapshot
Server = https://repo.choutes.com/archive/repos/{SNAP}/$repo/os/$arch
Server = https://archive.archlinux.org/repos/{SNAP}/$repo/os/$arch</code></pre>
      {b("p", f'The same packages are also on <a href="{GITHUB}">GitHub</a>.', f'Pakej yang sama juga ada di <a href="{GITHUB}">GitHub</a>.')}
    </div>
    <div>
      {b("h2", "Signing key", "Kunci tandatangan")}
      {b("p", "The Choutes Project packages and the repository database are signed with this key. It comes with the package <code>choutes-keyring</code>, which is installed on every Choutes Project computer. The Arch Linux packages keep the signatures of Arch Linux.",
             "Pakej Choutes Project dan pangkalan data repositori ditandatangani dengan kunci ini. Ia disertakan dalam pakej <code>choutes-keyring</code>, yang dipasang pada setiap komputer Choutes Project. Pakej Arch Linux mengekalkan tandatangan Arch Linux.")}
      <pre><code>{FPR}</code></pre>
      {b("p", f'Found something wrong with a package? Report it on <a href="{DISCORD}">Discord</a> or in the <a href="{HUB}/issues">issues on GitHub</a>.',
             f'Menjumpai masalah pada pakej? Laporkan di <a href="{DISCORD}">Discord</a> atau dalam <a href="{HUB}/issues">isu di GitHub</a>.')}
    </div>
  </div>
</section>
"""
write("package.html", "Package", "Pakej",
      "A package of the Choutes Project repository: its details, dependencies, files, and download.",
      "Package", "Pakej", "Loading…", "Memuatkan…",
      f"""<section class="section pk-detail-section">
  <div class="wrap">
    <a class="pk-back" href="./#packages">{svg("M19 12H5M11 18l-6-6 6-6")}{t("Back to the packages", "Kembali ke senarai pakej")}</a>
    <div id="pk-detail"><p class="pk-note">{t("Loading the details…", "Memuatkan butiran…")}</p></div>
  </div>
</section>""")

write("browse.html", "Files", "Fail",
      "Every file of the Choutes Project mirror repo.choutes.com, with search and download.",
      "Files", "Fail",
      "Every file of the mirror. Open a folder, search, and download.",
      "Setiap fail cermin. Buka folder, cari dan muat turun.",
      f"""<section class="section pk-detail-section" id="browse">
  <div class="wrap">
    <nav class="rb-crumbs" id="rb-crumbs" aria-label="Folder"></nav>
    <form class="pk-tools rb-tools" id="rb-search" role="search">
      <label class="pk-field pk-q">{t("File name", "Nama fail")}
        <input id="rb-q" type="search" autocomplete="off" spellcheck="false" placeholder="e.g. mesa" data-placeholder-en="e.g. mesa" data-placeholder-ms="cth. mesa"></label>
      <label class="rb-all"><input type="checkbox" id="rb-all">{t("Search all folders", "Cari dalam semua folder")}</label>
      <div class="pk-actions"><button class="btn btn-light" type="submit">{t("Search", "Cari")}</button><button class="btn btn-ghost" type="button" id="rb-reset">{t("Reset", "Set semula")}</button></div>
    </form>
    <p class="pk-info" id="rb-info" aria-live="polite"></p>
    <div class="table-scroll">
      <table class="req pk-table rb-table">
        <thead><tr>
          <th scope="col">{t("Name", "Nama")}</th>
          <th scope="col">{t("Size", "Saiz")}</th>
          <th scope="col">{t("Last modified", "Terakhir diubah")}</th>
          <th scope="col"><span class="sr-only">{t("Download", "Muat turun")}</span></th>
        </tr></thead>
        <tbody id="rb-list">
          <tr><td colspan="4">{t("Loading the files…", "Memuatkan fail…")}</td></tr>
        </tbody>
      </table>
    </div>
    <div class="pk-foot">
      <label class="pk-per">{t("Rows per page", "Baris setiap halaman")} <select id="rb-per"><option>50</option><option>100</option><option>250</option><option value="all" data-text-en="All" data-text-ms="Semua">All</option></select></label>
      <nav class="pk-pager" id="rb-pager" aria-label="Pages"></nav>
    </div>
  </div>
</section>""", scripts=("site.js", "browse.js"))

write("index.html", "Package mirror", "Cermin pakej",
      "The Choutes Project mirror: the signed choutes repository and the Arch Linux packages of the tested date, with every file to browse and download.",
      "Package mirror", "Cermin pakej",
      "repo.choutes.com: the signed packages that keep every Choutes Project computer up to date.",
      "repo.choutes.com: pakej bertandatangan yang memastikan setiap komputer Choutes Project sentiasa terkini.", body)
write("404.html", "Page not found", "Halaman tidak ditemui", "This page does not exist.",
      "Page not found", "Halaman tidak ditemui",
      "This page or file does not exist.", "Halaman atau fail ini tidak wujud.",
      f'<section class="section"><div class="wrap pk-status">{MASCOT("wave", "pk-mascot")}'
      + b("p", '<a href="/">Go to the package mirror</a> or <a href="/x86_64/">browse the files</a>.', '<a href="/">Pergi ke cermin pakej</a> atau <a href="/x86_64/">semak imbas fail</a>.') + "</div></section>",
      scripts=("site.js",))

(OUT / "assets/css/packages.css").write_text("""/* repo.choutes.com: on top of the styles of choutes.com */
.pk-status { display: flex; gap: clamp(20px, 4vw, 40px); align-items: center; }
.pk-status .pk-mascot { width: clamp(64px, 10vw, 110px); flex: none; transform-origin: 50% 100%; }
.pk-status p { color: var(--muted); max-width: 42em; }
.pk-facts { list-style: none; padding: 0; margin: 18px 0 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; }
.pk-facts li { background: var(--tint); border-radius: var(--radius-s); padding: 12px 14px; display: grid; gap: 4px; }
.pk-facts span { font-size: .82rem; color: var(--muted); }
.pk-facts code { font-size: 1rem; }
.pk-table td:first-child { font-family: var(--font-mono); font-size: .9rem; }
.pk-table td { white-space: nowrap; }
.pk-note { color: var(--muted); margin-top: 14px; }
.pk-grid { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(28px, 5vw, 56px); }
.pk-grid > * { min-width: 0; }
.pk-grid pre { overflow-wrap: anywhere; white-space: pre-wrap; }
.pk-grid p code { overflow-wrap: anywhere; }
@media (max-width: 760px) {
  .pk-grid { grid-template-columns: 1fr; }
  /* the stick figure stands beside the heading, not alone above it */
  .pk-status { display: grid; grid-template-columns: 52px 1fr; column-gap: 14px; align-items: center; }
  .pk-status > div { display: contents; }
  .pk-status .pk-mascot { width: 52px; grid-row: 1; }
  .pk-status h2 { grid-column: 2; grid-row: 1; margin: 0; font-size: 1.5rem; }
  .pk-status > div > :not(h2) { grid-column: 1 / -1; }
  .pk-status > div > p:first-of-type, .pk-status > p { margin-top: 14px; }
  .pk-status > p { grid-column: 2; margin-top: 0; }
}
@media (prefers-reduced-motion: reduce) { .pk-status .pk-mascot { animation: none; } }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.pk-tools { display: grid; grid-template-columns: 2fr 1fr auto; gap: 14px; align-items: end; padding: 18px; border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); }
.pk-field { display: grid; gap: 6px; font-size: .85rem; font-weight: 600; color: var(--muted); min-width: 0; }
.pk-field input, .pk-field select, .pk-per select {
  height: 44px; padding: 0 12px; border-radius: 10px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text);
  font: 500 .95rem var(--font-text); width: 100%; min-width: 0;
}
.pk-field input:focus, .pk-field select:focus { outline: 2px solid var(--accent); outline-offset: 1px; }
.pk-actions { display: flex; gap: 8px; }
.pk-info { color: var(--muted); font-size: .92rem; margin: 18px 2px 12px; }
.pk-table td { vertical-align: middle; }
.pk-table td:first-child { font-family: var(--font-text); white-space: normal; }
.pk-name { font: 600 .95rem var(--font-mono); text-decoration: none; }
.pk-name:hover { text-decoration: underline; }
.pk-desc { display: block; color: var(--muted); font-size: .85rem; margin-top: 2px; white-space: normal; }
.pk-get { width: 56px; text-align: right; }
.pk-get .icon-btn { color: var(--accent-text); }
.pk-empty { text-align: center; color: var(--muted); padding: 28px !important; }
.pk-foot { display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap; margin-top: 14px; }
.pk-per { display: flex; align-items: center; gap: 10px; color: var(--muted); font-size: .9rem; }
.pk-per select { width: auto; height: 38px; }
.pk-pager { display: flex; gap: 4px; flex-wrap: wrap; }
.pk-pager button { min-width: 38px; height: 38px; padding: 0 10px; border-radius: 10px; border: 1px solid transparent; background: transparent; color: var(--text); font: 600 .9rem var(--font-text); cursor: var(--cur-pointer); }
.pk-pager button:hover:not(:disabled) { background: var(--tint); }
.pk-pager button[aria-current="page"] { background: var(--accent); color: var(--on-accent); }
.pk-pager button:disabled { opacity: .35; cursor: var(--cur-default); }
.pk-pager .gap { display: grid; place-items: center; min-width: 26px; color: var(--muted); }
.pk-back { display: inline-flex; align-items: center; gap: 8px; margin-bottom: 18px; text-decoration: none; font-weight: 600; font-size: .92rem; }
.pk-back svg { width: 16px; height: 16px; }
.pk-card { border: 1px solid var(--line); border-radius: var(--radius-l); background: var(--surface); padding: 8px 26px; }
.pk-dlist { margin: 0; }
.pk-row { display: grid; grid-template-columns: 220px 1fr; gap: 20px; padding: 15px 0; border-bottom: 1px solid var(--line); }
.pk-row:last-child { border-bottom: 0; }
.pk-row dt { font-weight: 600; color: var(--muted); }
.pk-row dd { margin: 0; min-width: 0; overflow-wrap: anywhere; }
.pk-chips { display: flex; flex-wrap: wrap; gap: 6px; }
.chip { display: inline-block; padding: 3px 10px; border-radius: 8px; background: var(--tint); border: 1px solid var(--line); font: 500 .82rem var(--font-mono); color: var(--text); text-decoration: none; }
a.chip:hover { border-color: var(--accent); color: var(--text); }
.chip.own { background: var(--tint-strong); color: var(--accent-text); }
.pk-na { color: var(--faint); }
.pk-opt { margin: 0; padding-left: 1.1em; }
.pk-opt li { margin-bottom: 4px; color: var(--muted); }
.pk-opt code { color: var(--text); }
.pk-dl { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 8px; }
.pk-dl .btn svg { width: 16px; height: 16px; }
.pk-url { display: block; font-size: .85rem; overflow-wrap: anywhere; }
.pk-sum { font-size: .82rem; overflow-wrap: anywhere; }
.pk-count { margin: 0 0 8px; color: var(--muted); font-size: .9rem; }
.pk-detail-section { padding-top: clamp(28px, 4vw, 44px); }
.pk-layout { display: grid; grid-template-columns: minmax(0, 1fr) 340px; gap: 20px; align-items: start; }
.pk-main, .pk-side { display: grid; gap: 20px; min-width: 0; }
.pk-panel { border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); padding: 20px 24px; min-width: 0; }
.pk-panel h2 { font: 600 .78rem/1 var(--font-text); letter-spacing: .12em; text-transform: uppercase; color: var(--muted); margin: 0 0 8px; }
.pk-panel .pk-dlist .pk-row { grid-template-columns: 160px 1fr; }
.pk-side .pk-panel { padding: 18px 20px; }
.pk-muted { color: var(--muted); font-size: .92rem; margin: 6px 0 12px; }
.pk-muted.small { font-size: .85rem; margin: 10px 0 0; }
.pk-facts-list { list-style: none; margin: 4px 0 0; padding: 0; }
.pk-facts-list li { display: flex; justify-content: space-between; gap: 12px; padding: 10px 0; border-bottom: 1px solid var(--line); font-size: .93rem; }
.pk-facts-list li:last-child { border-bottom: 0; }
.pk-facts-list span { color: var(--muted); }
.pk-facts-list b { font-weight: 600; text-align: right; overflow-wrap: anywhere; }
.pk-code { display: flex; align-items: center; gap: 8px; padding: 8px 8px 8px 12px; border-radius: 10px; background: var(--code-bg); border: 1px solid var(--line); min-width: 0; }
.pk-code code { flex: 1; min-width: 0; background: none; padding: 0; font-size: .82rem; overflow-wrap: anywhere; }
.pk-code .copy { flex: none; height: 30px; }
.pk-links { display: flex; flex-wrap: wrap; gap: 8px; }
.pk-links .btn svg { width: 16px; height: 16px; }
.pk-badges { display: flex; flex-wrap: wrap; gap: 8px; margin: 22px 0 0; }
.pk-badge { display: inline-flex; align-items: center; gap: 6px; padding: 5px 12px; border-radius: 999px; border: 1px solid var(--line-strong); background: var(--surface); font: 500 .85rem var(--font-mono); color: var(--muted); }
.pk-badge.strong { color: var(--accent-text); border-color: var(--accent); }
.pk-badge.ok { color: var(--ok); font-family: var(--font-text); }
.pk-badge svg { width: 15px; height: 15px; }
#pk-head-extra .btn-row { margin-top: 22px; }
.pk-btn-size { opacity: .75; font-weight: 500; }
.page-head .lead { max-width: 52em; }
@media (max-width: 980px) { .pk-layout { grid-template-columns: 1fr; } }
@media (max-width: 640px) {
  .pk-panel { padding: 16px; }
  .pk-panel .pk-dlist .pk-row { grid-template-columns: 1fr; }
  #pk-head-extra .btn-row .btn { width: 100%; }
}
.pk-files { max-height: 420px; overflow: auto; font-size: .82rem; line-height: 1.6; margin: 0; white-space: pre; }
@media (max-width: 820px) {
  .pk-tools { grid-template-columns: 1fr 1fr; }
  .pk-tools .pk-q { grid-column: 1 / -1; }
  .pk-actions .btn { flex: 1; }
}
@media (max-width: 640px) {
  .pk-tools { grid-template-columns: 1fr; padding: 14px; }
  .pk-actions { width: 100%; }
  .pk-row { grid-template-columns: 1fr; gap: 6px; }
  .pk-card { padding: 4px 16px; }
  .pk-get { text-align: left; width: auto; }
  .pk-foot { justify-content: center; }
  .pk-files { white-space: pre-wrap; }
  /* the list: one compact card per package (name and description, then version, architecture, size, date) */
  .pk-table tr { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 14px; padding: 12px 14px; }
  .pk-table td { padding: 0 !important; }
  .pk-table td[data-label]::before { display: none; }
  .pk-table td:first-child { flex: 1 1 0; min-width: 0; }
  .pk-table td.pk-get { order: 1; flex: none; }
  .pk-table tr::after { content: ""; order: 1; flex-basis: 100%; }
  .pk-table td:not(:first-child):not(.pk-get) { order: 2; font-size: .82rem; color: var(--muted); }
  .pk-table td.pk-empty { flex-basis: 100%; }
}
/* the file browser */
.page-head h1.rb-h1 { font-size: clamp(1.7rem, 5vw, 3.2rem); overflow-wrap: anywhere; }
.rb-crumbs { display: flex; flex-wrap: wrap; align-items: center; gap: 4px; margin: 0 0 16px; font: 500 .95rem var(--font-mono); }
.rb-crumbs a { text-decoration: none; padding: 2px 6px; border-radius: 6px; }
.rb-crumbs a:hover { background: var(--tint); }
.rb-crumbs span { color: var(--faint); }
.rb-crumbs b { padding: 2px 6px; }
.rb-tools { grid-template-columns: 1fr auto auto; }
.rb-all { display: flex; align-items: center; gap: 8px; height: 44px; font-size: .9rem; color: var(--muted); white-space: nowrap; }
.rb-all input { width: 18px; height: 18px; accent-color: var(--accent); }
.rb-table td:first-child { font-family: var(--font-text); white-space: normal; }
.rb-name { display: inline-flex; align-items: center; gap: 10px; font: 500 .92rem var(--font-mono); text-decoration: none; overflow-wrap: anywhere; word-break: break-all; }
.rb-name svg { width: 18px; height: 18px; flex: none; color: var(--muted); }
.rb-name.dir svg { color: var(--accent-text); }
.rb-name:hover { text-decoration: underline; }
.rb-path { display: block; color: var(--muted); font: .8rem var(--font-mono); margin-top: 2px; overflow-wrap: anywhere; }
.rb-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 14px; }
.rb-card { display: grid; gap: 6px; padding: 18px 20px; border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); text-decoration: none; color: var(--text); }
.rb-card:hover { border-color: var(--accent); }
.rb-card strong { font: 600 1.05rem var(--font-display); }
.rb-card small { color: var(--muted); font-size: .9rem; }
.rb-card b { font: 500 .8rem var(--font-mono); color: var(--accent-text); overflow-wrap: anywhere; margin-top: 4px; }
@media (max-width: 820px) { .rb-tools { grid-template-columns: 1fr; } .rb-all { height: auto; } }
@media (max-width: 640px) {
  .rb-table tr { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 14px; padding: 12px 14px; }
  .rb-table td { padding: 0 !important; }
  .rb-table td:first-child { flex: 1 1 100%; min-width: 0; }
  .rb-table td.pk-get { order: 3; margin-left: auto; }
  .rb-table td:not(:first-child):not(.pk-get) { order: 2; font-size: .82rem; color: var(--muted); }
  .rb-table tr::after { display: none; }
}
""", encoding="utf-8")

shutil.copy(HERE_DIR / "repo-page.js", OUT / "assets/js/packages.js")
shutil.copy(HERE_DIR / "repo-browse.js", OUT / "assets/js/browse.js")
shutil.copy(HERE_DIR / "repo-worker.js", OUT / "_worker.js")
_sp = OUT / "assets/js/splash.js"
_sp.write_text(_sp.read_text(encoding="utf-8").replace('"assets/img/splash/', '"/assets/img/splash/').replace("'assets/img/splash/", "'/assets/img/splash/"), encoding="utf-8")
if "/assets/img/splash/" not in _sp.read_text(encoding="utf-8") and "../img/splash/" not in _sp.read_text(encoding="utf-8"):
    sys.exit("reposite6: the pictures of the loading screen in splash.js were not found")
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
for h in OUT.glob("*.html"):
    absolute(h)
print(f"repo.choutes.com written to {OUT}")
