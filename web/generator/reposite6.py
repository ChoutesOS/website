#!/usr/bin/env python3
"""Builds packages.choutes.com, the ChoutesOS mirror (English first, Malay second): the pages that the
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
FPR = KEY_FPR
ZH_NEW = {
    'The ChoutesOS package server': 'ChoutesOS 软件包服务器',
    'Every ChoutesOS PC gets its updates from here: the signed ChoutesOS packages, in two channels. <strong>Stable</strong> gets updates after they are tested, and <strong>Beta</strong> gets them before. The list on this page is the Stable channel.':
        '每台 ChoutesOS 电脑都从这里获取更新：已签名的 ChoutesOS 软件包，分为两个通道。<strong>Stable</strong> 在测试之后获得更新，<strong>Beta</strong> 在测试之前获得。本页的列表是 Stable 通道。',
    'Channel': '通道',
    'Last Stable update': 'Stable 最近更新',
    'The packages of the Stable channel that are published now. ChoutesOS PCs get them as updates in Settings, Updates: nothing needs to be downloaded by hand.':
        '目前已发布的 Stable 通道软件包。ChoutesOS 电脑会在“设置 › 更新”中获得这些更新：无需手动下载。',
    'The files of each channel, with a search. <a href="/x86_64/">Open the Stable files</a>.': '每个通道的文件，可搜索。<a href="/x86_64/">打开 Stable 文件</a>。',
    'Stable': 'Stable', 'Beta': 'Beta',
    'The packages of the Stable channel, tested before they are published.': 'Stable 通道的软件包，发布前经过测试。',
    'The packages of the Beta channel, published before they are tested.': 'Beta 通道的软件包，在测试之前发布。',
    'How PCs use it': '电脑如何使用它',
    'Settings, Updates reads this server by itself, so nothing needs to be set up. Stable is the default. To get updates earlier, choose Beta in Settings, Updates, Update channel: Beta updates are not tested yet, so things can break.':
        '“设置 › 更新”会自动读取此服务器，无需任何设置。默认是 Stable。想更早获得更新，可在“设置 › 更新 › 更新通道”中选择 Beta：Beta 更新尚未测试，可能会出问题。',
    f'The ChoutesOS packages and their database are signed with this key: <code>{KEY_UID}</code>.': f'ChoutesOS 软件包及其数据库使用此密钥签名：<code>{KEY_UID}</code>。',
    f'Found something wrong with a package? Report it on <a href="{DISCORD}">Discord</a> or in the <a href="{ISSUES}">issues on GitHub</a>.':
        f'发现软件包有问题？请在 <a href="{DISCORD}">Discord</a> 或 <a href="{ISSUES}">GitHub 的 issues</a> 中报告。',
    'packages.choutes.com: the signed packages that keep every ChoutesOS PC up to date.': 'packages.choutes.com：让每台 ChoutesOS 电脑保持最新的已签名软件包。',
    'The files of the package server. Open a folder, search, and download.': '软件包服务器的文件。打开文件夹、搜索并下载。',
    '<a href="/">Go to the package server</a> or <a href="/x86_64/">browse the files</a>.': '<a href="/">前往软件包服务器</a>或<a href="/x86_64/">浏览文件</a>。',
    'Package server': '软件包服务器', 'Files': '文件', 'Package': '软件包',
}
for _en, _zh in ZH_NEW.items():
    ZH[zh_key(_en)] = _zh
MESH = '<div class="mesh" aria-hidden="true"><i></i><i></i><i></i><i></i></div>'


def write(name, title_en, title_ms, desc, h1_en, h1_ms, lead_en, lead_ms, body, scripts=("site.js", "packages.js")):
    head = f"""<section class="page-head">
  {MESH}<div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    {b("span", "ChoutesOS", "ChoutesOS", 'class="eyebrow"')}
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
FOLDERS = [("x86_64/", "Stable", "Stable", "The packages of the Stable channel, tested before they are published.",
            "Pakej saluran Stable, diuji sebelum diterbitkan."),
           ("beta/x86_64/", "Beta", "Beta", "The packages of the Beta channel, published before they are tested.",
            "Pakej saluran Beta, diterbitkan sebelum diuji.")]
cards = "".join(f'<a class="rb-card" href="/{p}"><strong>{t(en, ms)}</strong><small>{t(den, dms)}</small><b>/{p}</b></a>'
                for p, en, ms, den, dms in FOLDERS)
body = f"""<section class="section">
  <div class="wrap">
    <div class="pk-status">
      <div>
        {b("h2", "The ChoutesOS package server", "Pelayan pakej ChoutesOS")}
        {b("p", "Every ChoutesOS PC gets its updates from here: the signed ChoutesOS packages, in two channels. <strong>Stable</strong> gets updates after they are tested, and <strong>Beta</strong> gets them before. The list on this page is the Stable channel.",
               "Setiap PC ChoutesOS mendapat kemas kini dari sini: pakej ChoutesOS bertandatangan, dalam dua saluran. <strong>Stable</strong> menerima kemas kini selepas diuji, dan <strong>Beta</strong> menerimanya lebih awal. Senarai di halaman ini ialah saluran Stable.")}
        <ul class="pk-facts">
          <li><span>{t("Channel", "Saluran")}</span><code>Stable</code></li>
          <li><span>{t("Architecture", "Seni bina")}</span><code>x86_64</code></li>
          <li><span>{t("Packages", "Pakej")}</span><code id="pk-count">&ndash;</code></li>
          <li><span>{t("Last Stable update", "Kemas kini Stable terakhir")}</span><code id="pk-updated">&ndash;</code></li>
        </ul>
      </div>
    </div>
  </div>
</section>
<section class="section" id="packages">
  <div class="wrap">
    <div class="section-head">
      {b("h2", "Packages", "Pakej")}
      {b("p", "The packages of the Stable channel that are published now. ChoutesOS PCs get them as updates in Settings, Updates: nothing needs to be downloaded by hand.",
             "Pakej saluran Stable yang diterbitkan sekarang. PC ChoutesOS mendapatnya sebagai kemas kini dalam Settings, Updates: tiada apa yang perlu dimuat turun secara manual.")}
    </div>
    <form class="pk-tools" id="pk-search" role="search">
      <label class="pk-field pk-q">{t("Package name or description", "Nama atau keterangan pakej")}
        <input id="pk-q" type="search" autocomplete="off" spellcheck="false" placeholder="e.g. choutes-settings" data-placeholder-en="e.g. choutes-settings" data-placeholder-ms="cth. choutes-settings"></label>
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
      {b("p", 'The files of each channel, with a search. <a href="/x86_64/">Open the Stable files</a>.',
             'Fail setiap saluran, dengan carian. <a href="/x86_64/">Buka fail Stable</a>.')}
    </div>
    <div class="rb-cards">{cards}</div>
  </div>
</section>
<section class="section" id="use">
  <div class="wrap pk-grid">
    <div>
      {b("h2", "How PCs use it", "Cara PC menggunakannya")}
      {b("p", "Settings, Updates reads this server by itself, so nothing needs to be set up. Stable is the default. To get updates earlier, choose Beta in Settings, Updates, Update channel: Beta updates are not tested yet, so things can break.",
             "Settings, Updates membaca pelayan ini dengan sendirinya, jadi tiada apa yang perlu disediakan. Stable ialah lalai. Untuk mendapat kemas kini lebih awal, pilih Beta dalam Settings, Updates, Update channel: kemas kini Beta belum diuji, jadi sesuatu boleh rosak.")}
    </div>
    <div>
      {b("h2", "Signing key", "Kunci tandatangan")}
      {b("p", f"The ChoutesOS packages and their database are signed with this key: <code>{KEY_UID}</code>.",
             f"Pakej ChoutesOS dan pangkalan datanya ditandatangani dengan kunci ini: <code>{KEY_UID}</code>.")}
      <pre><code>{FPR}</code></pre>
      {b("p", f'Found something wrong with a package? Report it on <a href="{DISCORD}">Discord</a> or in the <a href="{ISSUES}">issues on GitHub</a>.',
             f'Menjumpai masalah pada pakej? Laporkan di <a href="{DISCORD}">Discord</a> atau dalam <a href="{ISSUES}">isu di GitHub</a>.')}
    </div>
  </div>
</section>
"""
write("package.html", "Package", "Pakej",
      "A package of the ChoutesOS repository: its details, dependencies, files, and download.",
      "Package", "Pakej", "Loading…", "Memuatkan…",
      f"""<section class="section pk-detail-section">
  <div class="wrap">
    <a class="pk-back" href="./#packages">{svg("M19 12H5M11 18l-6-6 6-6")}{t("Back to the packages", "Kembali ke senarai pakej")}</a>
    <div id="pk-detail"><p class="pk-note">{t("Loading the details…", "Memuatkan butiran…")}</p></div>
  </div>
</section>""")

write("browse.html", "Files", "Fail",
      "The files of the ChoutesOS package server, with search and download.",
      "Files", "Fail",
      "The files of the package server. Open a folder, search, and download.",
      "Fail pelayan pakej. Buka folder, cari dan muat turun.",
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

write("index.html", "Package server", "Pelayan pakej",
      "The ChoutesOS package server: the signed packages of the Stable and Beta channels.",
      "Package server", "Pelayan pakej",
      "packages.choutes.com: the signed packages that keep every ChoutesOS PC up to date.",
      "packages.choutes.com: pakej bertandatangan yang memastikan setiap PC ChoutesOS sentiasa terkini.", body)
write("404.html", "Page not found", "Halaman tidak ditemui", "This page does not exist.",
      "Page not found", "Halaman tidak ditemui",
      "This page or file does not exist.", "Halaman atau fail ini tidak wujud.",
      f'<section class="section"><div class="wrap pk-status">'
      + b("p", '<a href="/">Go to the package server</a> or <a href="/x86_64/">browse the files</a>.', '<a href="/">Pergi ke pelayan pakej</a> atau <a href="/x86_64/">semak imbas fail</a>.') + "</div></section>",
      scripts=("site.js",))

(OUT / "assets/css/packages.css").write_text("""/* packages.choutes.com: on top of the styles of choutes.com */
.pk-status { display: flex; gap: clamp(20px, 4vw, 40px); align-items: center; }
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
  .pk-status h2 { grid-column: 2; grid-row: 1; margin: 0; font-size: 1.5rem; }
  .pk-status > div > :not(h2) { grid-column: 1 / -1; }
  .pk-status > div > p:first-of-type, .pk-status > p { margin-top: 14px; }
  .pk-status > p { grid-column: 2; margin-top: 0; }
}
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
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
for h in OUT.glob("*.html"):
    absolute(h)
print(f"packages.choutes.com written to {OUT}")
