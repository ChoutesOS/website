#!/usr/bin/env python3
"""Builds packages.choutes.com, the Choutes Project package server (English first, Malay second), for
Cloudflare Pages: static pages plus _worker.js, which sends the package files of the repository to
the GitHub release that holds them. pkgsite6.py [OUT]"""
import pathlib
import shutil
import sys

HERE_DIR = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE_DIR.parent / "pkgs6"
exec(compile((HERE_DIR / "common6.py").read_text(encoding="utf-8"), str(HERE_DIR / "common6.py"), "exec"))
set_site("pkgs")
V = ASSET_V
URL = PKGS
RELEASE = "https://github.com/Choutes-Project/packages/releases/tag/repo-x86_64"
FPR = "45EE 66CD 70D6 F24F 3188  C04B 9E96 425D 7F3A 3F8A"
MASCOT = lambda pose, cls: f'<img class="mascot {cls}" src="assets/img/mascot-{pose}.svg" width="200" height="300" alt="">'
MESH = '<div class="mesh" aria-hidden="true"><i></i><i></i><i></i><i></i></div>'


def write(name, title_en, title_ms, desc, h1_en, h1_ms, lead_en, lead_ms, body):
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
         scripts=("site.js", "packages.js"), noindex=(name == "404.html"))


if OUT.exists():
    shutil.rmtree(OUT)
copy_assets(OUT, ["contour.webp"])
body = f"""<section class="section">
  <div class="wrap">
    <div class="pk-status">
      {MASCOT("stand", "pk-mascot")}
      <div>
        {b("h2", "The choutes repository", "Repositori choutes")}
        {b("p", "The Choutes Project packages: the desktop theme, the applications (Welcome, Software, Drivers, Cleaner, Reset System), settings, artwork, and the keyring. Every package is signed with the Choutes Project key, and pacman checks the signature before it installs anything.",
               "Pakej Choutes Project: tema desktop, aplikasi (Welcome, Software, Drivers, Cleaner, Reset System), tetapan, karya seni dan keyring. Setiap pakej ditandatangani dengan kunci Choutes Project, dan pacman menyemak tandatangan sebelum memasang apa-apa.")}
        <ul class="pk-facts">
          <li><span>{t("Repository", "Repositori")}</span><code>choutes</code></li>
          <li><span>{t("Architecture", "Seni bina")}</span><code>x86_64</code></li>
          <li><span>{t("Packages", "Pakej")}</span><code id="pk-count">&ndash;</code></li>
          <li><span>{t("Last update", "Kemas kini terakhir")}</span><code id="pk-updated">&ndash;</code></li>
        </ul>
      </div>
    </div>
  </div>
</section>
<section class="section" id="packages">
  <div class="wrap">
    <div class="section-head">
      {b("h2", "Packages", "Pakej")}
      {b("p", "The packages that are published now. Computers with Choutes Project get them as updates in Software; nothing needs to be downloaded by hand.",
             "Pakej yang diterbitkan sekarang. Komputer dengan Choutes Project mendapatnya sebagai kemas kini dalam Software; tiada apa yang perlu dimuat turun secara manual.")}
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
    {b("p", f'The files are also listed on <a href="{RELEASE}">GitHub</a>.',
           f'Fail-fail ini juga disenaraikan di <a href="{RELEASE}">GitHub</a>.', 'class="pk-note"')}
  </div>
</section>
<section class="section" id="use">
  <div class="wrap pk-grid">
    <div>
      {b("h2", "How computers use it", "Cara komputer menggunakannya")}
      {b("p", "Choutes Project reads the repository through <code>/etc/pacman.d/choutes-mirrorlist</code>. The repository comes before the Arch Linux repositories, so its packages take the place of packages with the same name.",
             "Choutes Project membaca repositori melalui <code>/etc/pacman.d/choutes-mirrorlist</code>. Repositori ini diletakkan sebelum repositori Arch Linux, jadi pakejnya menggantikan pakej yang sama nama.")}
      <pre><code>[choutes]
Include = /etc/pacman.d/choutes-mirrorlist</code></pre>
      {b("p", "This server answers at <code>https://packages.choutes.com/choutes/$arch</code> (pacman puts <code>x86_64</code> in the place of <code>$arch</code>) and sends each file to the GitHub release that holds it. The address is for pacman: in a browser it leads back to this page.",
             "Pelayan ini menjawab di <code>https://packages.choutes.com/choutes/$arch</code> (pacman meletakkan <code>x86_64</code> di tempat <code>$arch</code>) dan menghantar setiap fail ke keluaran GitHub yang menyimpannya. Alamat ini untuk pacman: dalam pelayar ia kembali ke halaman ini.")}
    </div>
    <div>
      {b("h2", "Signing key", "Kunci tandatangan")}
      {b("p", "The packages and the repository database are signed with this key. It comes with the package <code>choutes-keyring</code>, which is installed on every Choutes Project computer.",
             "Pakej dan pangkalan data repositori ditandatangani dengan kunci ini. Ia disertakan dalam pakej <code>choutes-keyring</code>, yang dipasang pada setiap komputer Choutes Project.")}
      <pre><code>{FPR}</code></pre>
      {b("p", f'Found something wrong with a package? Tell us on <a href="{DISCORD}">Discord</a> or in the <a href="{HUB}/issues">issues on GitHub</a>.',
             f'Menjumpai masalah pada pakej? Beritahu kami di <a href="{DISCORD}">Discord</a> atau dalam <a href="{HUB}/issues">isu di GitHub</a>.')}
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

write("index.html", "Package server", "Pelayan pakej",
      "The Choutes Project package server: the signed choutes repository for x86_64.",
      "Package server", "Pelayan pakej",
      "The signed packages that keep every Choutes Project computer up to date.",
      "Pakej bertandatangan yang memastikan setiap komputer Choutes Project sentiasa terkini.", body)
write("404.html", "Page not found", "Halaman tidak ditemui", "This page does not exist.",
      "Page not found", "Halaman tidak ditemui",
      "This page does not exist.", "Halaman ini tidak wujud.",
      f'<section class="section"><div class="wrap pk-status">{MASCOT("wave", "pk-mascot")}'
      + b("p", '<a href="/">Go to the package server</a>.', '<a href="/">Pergi ke pelayan pakej</a>.') + "</div></section>")

(OUT / "assets/css/packages.css").write_text("""/* packages.choutes.com: on top of the styles of choutes.com */
.pk-status { display: flex; gap: clamp(20px, 4vw, 40px); align-items: center; }
.pk-status .pk-mascot { width: clamp(64px, 10vw, 110px); flex: none; animation: mascot-bob 3.2s ease-in-out infinite; transform-origin: 50% 100%; }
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
""", encoding="utf-8")

shutil.copy(HERE_DIR / "pkgs-page.js", OUT / "assets/js/packages.js")
shutil.copy(HERE_DIR / "pkgs-worker.js", OUT / "_worker.js")
(OUT / "_headers").write_text("/*.html\n  Cache-Control: no-cache\n/\n  Cache-Control: no-cache\n", encoding="utf-8")
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
print(f"package server written to {OUT}")
