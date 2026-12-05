/* packages.choutes.com: the file browser. The same page is served for every folder (an address that ends
   with /); it lists the folder from /api/list, searches the folder or every folder (/api/search), and
   links every file for download. */
(function () {
  "use strict";
  var root = document.documentElement;
  function ms() { return root.getAttribute("lang") === "ms"; }
  function both(en, m) { return '<span lang="en">' + en + '</span><span lang="ms">' + m + "</span>"; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function href(key) { return "/" + key.split("/").map(encodeURIComponent).join("/"); }
  function size(n) {
    if (n == null) return "-";
    if (n >= 1073741824) return (n / 1073741824).toFixed(2) + " GB";
    if (n >= 1048576) return (n / 1048576).toFixed(2) + " MB";
    if (n >= 1024) return (n / 1024).toFixed(1) + " KB";
    return n + " B";
  }
  function moment(s) {
    if (!s) return "-";
    var d = new Date(s);
    return isNaN(d) ? s : d.toLocaleString(ms() ? "ms-MY" : "en-GB", { day: "numeric", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit" });
  }
  var ICON = {
    dir: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v8a2 2 0 01-2 2H5a2 2 0 01-2-2z"/></svg>',
    file: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5"/></svg>',
    pkg: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 8l-9-5-9 5 9 5 9-5z"/><path d="M3 8v8l9 5 9-5V8"/><path d="M12 13v8"/></svg>',
    up: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg>',
    dl: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'
  };
  var list = document.getElementById("rb-list");
  if (!list) return;
  var path = decodeURIComponent(location.pathname).replace(/^\/+/, "");
  if (path && path.slice(-1) !== "/") path += "/";
  var q = document.getElementById("rb-q"), all = document.getElementById("rb-all"), perSel = document.getElementById("rb-per");
  var info = document.getElementById("rb-info"), pager = document.getElementById("rb-pager"), crumbs = document.getElementById("rb-crumbs");
  var title = document.querySelector(".page-head h1"), lead = document.querySelector(".page-head .lead");
  var here = { folders: [], files: [] }, found = null, page = 1, timer = 0;
  var asked = new URLSearchParams(location.search);
  if (asked.get("q")) q.value = asked.get("q");
  if (asked.get("all") === "1") all.checked = true;

  // The folder path as links.
  var parts = path.split("/").filter(Boolean), acc = "";
  var c = '<a href="/">packages.choutes.com</a>';
  parts.forEach(function (p, i) {
    acc += p + "/";
    c += "<span>/</span>" + (i === parts.length - 1 ? "<b>" + esc(p) + "</b>" : '<a href="' + href(acc) + '">' + esc(p) + "</a>");
  });
  crumbs.innerHTML = c;
  if (title) { title.textContent = "/" + path; title.classList.add("rb-h1"); }
  document.title = "/" + path + " — Choutes Project mirror";

  function pages(total, cur) {
    if (total <= 7) return Array.from({ length: total }, function (_, i) { return i + 1; });
    var out = [1], from = Math.max(2, cur - 1), to = Math.min(total - 1, cur + 1);
    if (cur <= 3) { from = 2; to = 4; }
    if (cur >= total - 2) { from = total - 3; to = total - 1; }
    if (from > 2) out.push("…");
    for (var i = from; i <= to; i++) out.push(i);
    if (to < total - 1) out.push("…");
    out.push(total);
    return out;
  }
  function icon(name) { return /\.pkg\.tar\.(zst|xz)$/.test(name) ? ICON.pkg : ICON.file; }
  function rows() {
    var term = q.value.trim().toLowerCase();
    if (found) return found.map(function (f) { return { key: f.key, name: f.key.split("/").pop(), size: f.size, modified: f.modified, inPath: f.key.slice(0, f.key.lastIndexOf("/") + 1) }; });
    var words = term.split(/\s+/).filter(Boolean);
    function hit(n) { n = n.toLowerCase(); return words.every(function (w) { return n.indexOf(w) >= 0; }); }
    var out = [];
    here.folders.forEach(function (d) { if (hit(d)) out.push({ dir: true, key: path + d, name: d }); });
    here.files.forEach(function (f) { if (hit(f.name)) out.push({ key: path + f.name, name: f.name, size: f.size, modified: f.modified }); });
    return out;
  }
  function render() {
    var r = rows(), per = perSel.value === "all" ? r.length || 1 : parseInt(perSel.value, 10);
    var total = Math.max(1, Math.ceil(r.length / per));
    page = Math.min(page, total);
    var shown = r.slice((page - 1) * per, page * per);
    var nf = r.filter(function (x) { return !x.dir; }).length, nd = r.length - nf;
    var what = (nd ? nd + (nd === 1 ? " folder" : " folders") + (nf ? ", " : "") : "") + (nf || !nd ? nf + (nf === 1 ? " file" : " files") : "");
    var whatMs = (nd ? nd + " folder" + (nf ? ", " : "") : "") + (nf || !nd ? nf + " fail" : "");
    info.innerHTML = found
      ? both(r.length + " file" + (r.length === 1 ? "" : "s") + " in all folders" + (found.more ? " (the first " + r.length + ")" : "") + ". Page " + page + " of " + total + ".",
             r.length + " fail dalam semua folder" + (found.more ? " (" + r.length + " yang pertama)" : "") + ". Halaman " + page + " daripada " + total + ".")
      : both(what + ". Page " + page + " of " + total + ".", whatMs + ". Halaman " + page + " daripada " + total + ".");
    var up = path && !found && !q.value.trim() && page === 1
      ? '<tr><td><a class="rb-name dir" href="' + href(parts.slice(0, -1).join("/") + (parts.length > 1 ? "/" : "")) + '">' + ICON.up + "..</a></td><td></td><td></td><td></td></tr>" : "";
    list.innerHTML = up + (shown.map(function (x) {
      if (x.dir) return '<tr><td><a class="rb-name dir" href="' + href(x.key) + '">' + ICON.dir + esc(x.name) + "</a></td><td>-</td><td>-</td><td></td></tr>";
      return '<tr><td><a class="rb-name" href="' + href(x.key) + '" download>' + icon(x.name) + esc(x.name) + "</a>" +
        (x.inPath != null ? '<a class="rb-path" href="' + href(x.inPath) + '">/' + esc(x.inPath) + "</a>" : "") + "</td>" +
        "<td>" + size(x.size) + "</td><td>" + moment(x.modified) + "</td>" +
        '<td class="pk-get"><a class="icon-btn" href="' + href(x.key) + '" download title="Download ' + esc(x.name) + '" aria-label="Download ' + esc(x.name) + '">' + ICON.dl + "</a></td></tr>";
    }).join("") || '<tr><td colspan="4" class="pk-empty">' + both("No file matches your search.", "Tiada fail sepadan dengan carian anda.") + "</td></tr>");
    pager.innerHTML = total > 1 ? (
      '<button type="button" data-page="' + (page - 1) + '"' + (page === 1 ? " disabled" : "") + ' aria-label="Previous">‹</button>' +
      pages(total, page).map(function (n) {
        return n === "…" ? '<span class="gap">…</span>' : '<button type="button" data-page="' + n + '"' + (n === page ? ' aria-current="page"' : "") + ">" + n + "</button>";
      }).join("") +
      '<button type="button" data-page="' + (page + 1) + '"' + (page === total ? " disabled" : "") + ' aria-label="Next">›</button>') : "";
    var url = new URL(location.href);
    if (q.value.trim()) url.searchParams.set("q", q.value.trim()); else url.searchParams.delete("q");
    if (all.checked) url.searchParams.set("all", "1"); else url.searchParams.delete("all");
    history.replaceState(null, "", url.pathname + url.search);
  }
  function search() {
    page = 1;
    var term = q.value.trim();
    if (!all.checked || term.length < 2) { found = null; render(); return; }
    info.innerHTML = both("Searching all folders…", "Mencari dalam semua folder…");
    fetch("/api/search?q=" + encodeURIComponent(term)).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (d) {
      if (q.value.trim() !== term || !all.checked) return;
      found = d.results || [];
      found.more = d.more;
      render();
    }).catch(function () {
      found = null;
      info.innerHTML = both("The search cannot be done right now. Try again in a moment.", "Carian tidak dapat dibuat sekarang. Cuba lagi sebentar lagi.");
    });
  }
  pager.addEventListener("click", function (e) {
    var bt = e.target.closest("button[data-page]");
    if (!bt || bt.disabled) return;
    page = parseInt(bt.getAttribute("data-page"), 10);
    render();
    document.getElementById("browse").scrollIntoView({ behavior: "smooth", block: "start" });
  });
  q.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(search, all.checked ? 350 : 0); });
  all.addEventListener("change", search);
  perSel.addEventListener("change", function () { page = 1; render(); });
  document.getElementById("rb-reset").addEventListener("click", function () { q.value = ""; all.checked = false; found = null; page = 1; render(); q.focus(); });
  document.getElementById("rb-search").addEventListener("submit", function (e) { e.preventDefault(); search(); });
  document.querySelectorAll("[data-set-lang]").forEach(function (b) { b.addEventListener("click", function () { setTimeout(render, 0); }); });
  fetch("/api/list?path=" + encodeURIComponent(path)).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (d) {
    here = { folders: d.folders || [], files: d.files || [] };
    if (lead) {
      var total = here.files.reduce(function (s, f) { return s + (f.size || 0); }, 0);
      var nd = here.folders.length, nf = here.files.length;
      var en = [nd ? nd + (nd === 1 ? " folder" : " folders") : "", nf ? nf + (nf === 1 ? " file" : " files") + " (" + size(total) + ")" : ""].filter(Boolean).join(" and ");
      var m = [nd ? nd + " folder" : "", nf ? nf + " fail (" + size(total) + ")" : ""].filter(Boolean).join(" dan ");
      lead.innerHTML = both((en || "Nothing") + " in this folder. Open a folder, search, and download.", (m || "Tiada apa-apa") + " dalam folder ini. Buka folder, cari dan muat turun.");
    }
    if (all.checked && q.value.trim()) search(); else render();
  }).catch(function () {
    list.innerHTML = '<tr><td colspan="4" class="pk-empty">' + both("The files cannot be loaded right now. Try again in a moment.", "Fail tidak dapat dimuatkan sekarang. Cuba lagi sebentar lagi.") + "</td></tr>";
  });
})();
