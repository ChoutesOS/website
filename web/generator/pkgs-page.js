/* packages.choutes.com: the list of packages (search, pages) and the page of one package, from
   /api/packages.json and /api/files/<name>.json (made by _worker.js). */
(function () {
  "use strict";
  var root = document.documentElement;
  function ms() { return root.getAttribute("lang") === "ms"; }
  function both(en, m) { return '<span lang="en">' + en + '</span><span lang="ms">' + m + "</span>"; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function size(n) {
    if (!n) return "-";
    if (n >= 1073741824) return (n / 1073741824).toFixed(2) + " GB";
    if (n >= 1048576) return (n / 1048576).toFixed(2) + " MB";
    return (n / 1024).toFixed(2) + " KB";
  }
  function day(s) {
    if (!s) return "-";
    var d = new Date(s);
    return isNaN(d) ? s.slice(0, 10) : d.toLocaleDateString(ms() ? "ms-MY" : "en-GB", { day: "numeric", month: "short", year: "numeric" });
  }
  function moment(s) {
    if (!s) return "-";
    var d = new Date(s);
    return isNaN(d) ? s : d.toLocaleString(ms() ? "ms-MY" : "en-GB", { day: "numeric", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit" });
  }
  var ICON_DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>';
  var data = null;
  function load() {
    if (!data) data = fetch("/api/packages.json", { cache: "no-store" }).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.json();
    });
    return data;
  }

  // ---- the list ----
  var list = document.getElementById("pk-list");
  if (list) {
    var q = document.getElementById("pk-q"), archSel = document.getElementById("pk-arch"), perSel = document.getElementById("pk-per");
    var info = document.getElementById("pk-info"), pager = document.getElementById("pk-pager");
    var all = [], page = 1;
    var asked = new URLSearchParams(location.search);
    if (asked.get("q")) q.value = asked.get("q");
    function matches() {
      var term = q.value.trim().toLowerCase(), arch = archSel.value;
      return all.filter(function (p) {
        if (arch && p.arch !== arch) return false;
        if (!term) return true;
        return p.name.toLowerCase().indexOf(term) >= 0 || (p.desc || "").toLowerCase().indexOf(term) >= 0;
      });
    }
    function pages(total, cur) {
      if (total <= 7) return Array.from({ length: total }, function (_, i) { return i + 1; });
      var out = [1];
      var from = Math.max(2, cur - 1), to = Math.min(total - 1, cur + 1);
      if (cur <= 3) { from = 2; to = 4; }
      if (cur >= total - 2) { from = total - 3; to = total - 1; }
      if (from > 2) out.push("…");
      for (var i = from; i <= to; i++) out.push(i);
      if (to < total - 1) out.push("…");
      out.push(total);
      return out;
    }
    function render() {
      var found = matches(), per = perSel.value === "all" ? found.length || 1 : parseInt(perSel.value, 10);
      var total = Math.max(1, Math.ceil(found.length / per));
      page = Math.min(page, total);
      var shown = found.slice((page - 1) * per, page * per);
      info.innerHTML = found.length
        ? both("Found " + found.length + " package" + (found.length === 1 ? "" : "s") + ". Page " + page + " of " + total + ".",
               found.length + " pakej dijumpai. Halaman " + page + " daripada " + total + ".")
        : both("No package matches your search.", "Tiada pakej sepadan dengan carian anda.");
      list.innerHTML = shown.map(function (p) {
        return "<tr>" +
          '<td><a class="pk-name" href="package.html?name=' + encodeURIComponent(p.name) + '">' + esc(p.name) + "</a>" +
          (p.desc ? '<span class="pk-desc">' + esc(p.desc) + "</span>" : "") + "</td>" +
          "<td>" + esc(p.version) + "</td><td>" + esc(p.arch) + "</td><td>" + size(p.csize || p.size) + "</td><td>" + day(p.updated) + "</td>" +
          '<td class="pk-get"><a class="icon-btn" href="' + esc(p.download) + '" title="Download ' + esc(p.filename) + '" aria-label="Download ' + esc(p.name) + '">' + ICON_DL + "</a></td></tr>";
      }).join("") || '<tr><td colspan="6" class="pk-empty">' + both("No package matches your search.", "Tiada pakej sepadan dengan carian anda.") + "</td></tr>";
      pager.innerHTML = total > 1 ? (
        '<button type="button" data-page="' + (page - 1) + '"' + (page === 1 ? " disabled" : "") + ' aria-label="Previous">‹</button>' +
        pages(total, page).map(function (n) {
          return n === "…" ? '<span class="gap">…</span>' : '<button type="button" data-page="' + n + '"' + (n === page ? ' aria-current="page"' : "") + ">" + n + "</button>";
        }).join("") +
        '<button type="button" data-page="' + (page + 1) + '"' + (page === total ? " disabled" : "") + ' aria-label="Next">›</button>') : "";
      var url = new URL(location.href);
      if (q.value.trim()) url.searchParams.set("q", q.value.trim()); else url.searchParams.delete("q");
      history.replaceState(null, "", url.pathname + url.search + url.hash);
    }
    pager.addEventListener("click", function (e) {
      var bt = e.target.closest("button[data-page]");
      if (!bt || bt.disabled) return;
      page = parseInt(bt.getAttribute("data-page"), 10);
      render();
      document.getElementById("packages").scrollIntoView({ behavior: "smooth", block: "start" });
    });
    q.addEventListener("input", function () { page = 1; render(); });
    archSel.addEventListener("change", function () { page = 1; render(); });
    perSel.addEventListener("change", function () { page = 1; render(); });
    document.getElementById("pk-reset").addEventListener("click", function () { q.value = ""; archSel.value = ""; page = 1; render(); q.focus(); });
    document.getElementById("pk-search").addEventListener("submit", function (e) { e.preventDefault(); page = 1; render(); });
    load().then(function (d) {
      all = d.packages || [];
      document.getElementById("pk-count").textContent = all.length;
      document.getElementById("pk-updated").textContent = day(d.updated);
      render();
    }).catch(function () {
      list.innerHTML = '<tr><td colspan="6" class="pk-empty">' + both("The list cannot be loaded right now. The packages are listed on GitHub (link below).",
        "Senarai tidak dapat dimuatkan sekarang. Pakej disenaraikan di GitHub (pautan di bawah).") + "</td></tr>";
      info.textContent = "";
    });
    document.querySelectorAll("[data-set-lang]").forEach(function (b) { b.addEventListener("click", function () { if (all.length) render(); }); });
  }

  // ---- the page of one package ----
  var box = document.getElementById("pk-detail");
  if (box) {
    var name = new URLSearchParams(location.search).get("name") || "";
    var title = document.querySelector(".page-head h1"), lead = document.querySelector(".page-head .lead");
    function chips(items, own) {
      if (!items || !items.length) return '<span class="pk-na">' + both("None", "Tiada") + "</span>";
      return '<span class="pk-chips">' + items.map(function (d) {
        var bare = d.split(/[<>=:]/)[0].trim();
        var mine = own[bare];
        var href = mine ? "package.html?name=" + encodeURIComponent(bare) : "https://archlinux.org/packages/?q=" + encodeURIComponent(bare);
        var note = d.indexOf(":") > 0 ? ' title="' + esc(d.slice(d.indexOf(":") + 1).trim()) + '"' : "";
        return '<a class="chip' + (mine ? " own" : "") + '" href="' + href + '"' + note + (mine ? "" : ' rel="noopener"') + ">" + esc(d.split(":")[0]) + "</a>";
      }).join("") + "</span>";
    }
    function optdeps(items) {
      if (!items || !items.length) return '<span class="pk-na">' + both("None", "Tiada") + "</span>";
      return '<ul class="pk-opt">' + items.map(function (d) {
        var i = d.indexOf(":");
        return "<li><code>" + esc(i > 0 ? d.slice(0, i) : d) + "</code>" + (i > 0 ? " " + esc(d.slice(i + 1).trim()) : "") + "</li>";
      }).join("") + "</ul>";
    }
    function row(en, m, html) { return '<div class="pk-row"><dt>' + both(en, m) + "</dt><dd>" + html + "</dd></div>"; }
    function show(p, d) {
      var own = {};
      (d.packages || []).forEach(function (x) { own[x.name] = true; });
      document.title = p.name + " — Choutes Project packages";
      if (title) title.innerHTML = esc(p.name);
      if (lead) lead.innerHTML = both("Version " + esc(p.version) + " from choutes (" + esc(p.arch) + ")", "Versi " + esc(p.version) + " daripada choutes (" + esc(p.arch) + ")");
      var rows = "";
      if (p.desc) rows += row("Description", "Keterangan", esc(p.desc));
      if (p.url) rows += row("Homepage", "Laman utama", '<a href="' + esc(p.url) + '" rel="noopener">' + esc(p.url) + "</a>");
      if (p.licenses && p.licenses.length) rows += row("Licences", "Lesen", '<span class="pk-chips">' + p.licenses.map(function (l) { return '<span class="chip">' + esc(l) + "</span>"; }).join("") + "</span>");
      rows += row("Build date", "Tarikh dibina", moment(p.updated));
      if (p.packager) rows += row("Packager", "Pembungkus", esc(p.packager));
      rows += row("Package size", "Saiz pakej", size(p.csize || p.size));
      if (p.isize) rows += row("Installed size", "Saiz dipasang", size(p.isize));
      rows += row("Download", "Muat turun",
        '<span class="pk-dl"><a class="btn btn-light btn-small" href="' + esc(p.download) + '">' + ICON_DL + both("Download", "Muat turun") + "</a>" +
        '<a class="btn btn-glass btn-small" href="' + esc(p.signature) + '">' + both("Signature (.sig)", "Tandatangan (.sig)") + "</a></span>" +
        '<a class="pk-url" href="' + esc(p.download) + '">' + esc(p.download) + "</a>");
      if (p.sha256) rows += row("SHA-256", "SHA-256", '<code class="pk-sum">' + esc(p.sha256) + "</code>");
      if (d.detailed) {
        rows += row("Dependencies", "Kebergantungan", chips(p.depends, own));
        rows += row("Optional dependencies", "Kebergantungan pilihan", optdeps(p.optdepends));
        rows += row("Provides", "Menyediakan", chips(p.provides, own));
        rows += row("Conflicts with", "Bercanggah dengan", chips(p.conflicts, own));
        rows += row("Replaces", "Menggantikan", chips(p.replaces, own));
        rows += row("Package files", "Fail pakej", '<button type="button" class="btn btn-glass btn-small" id="pk-files-btn">' + both("Show the files", "Tunjukkan fail") + '</button><div id="pk-files"></div>');
      }
      box.innerHTML = '<dl class="pk-dlist">' + rows + "</dl>" + (d.detailed ? "" :
        '<p class="pk-note">' + both("More details appear here after the next update of the repository.", "Butiran lanjut akan muncul di sini selepas kemas kini repositori seterusnya.") + "</p>");
      var fb = document.getElementById("pk-files-btn");
      if (fb) fb.addEventListener("click", function () {
        fb.disabled = true;
        fetch("/api/files/" + encodeURIComponent(p.name) + ".json").then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (f) {
          var files = (f.files || []).filter(function (x) { return x.slice(-1) !== "/"; });
          fb.remove();
          document.getElementById("pk-files").innerHTML = '<p class="pk-count">' + both(files.length + " files", files.length + " fail") + '</p><pre class="pk-files">' + files.map(function (x) { return "/" + esc(x); }).join("\n") + "</pre>";
        }).catch(function () {
          fb.disabled = false;
          document.getElementById("pk-files").innerHTML = '<p class="pk-note">' + both("The list of files cannot be loaded right now.", "Senarai fail tidak dapat dimuatkan sekarang.") + "</p>";
        });
      });
    }
    load().then(function (d) {
      var p = (d.packages || []).filter(function (x) { return x.name === name; })[0];
      if (!p) {
        if (title) title.innerHTML = both("Package not found", "Pakej tidak ditemui");
        box.innerHTML = '<p class="pk-note">' + both("There is no package called <code>" + esc(name) + "</code> in the choutes repository.",
          "Tiada pakej bernama <code>" + esc(name) + "</code> dalam repositori choutes.") + "</p>";
        return;
      }
      show(p, d);
    }).catch(function () {
      box.innerHTML = '<p class="pk-note">' + both("The details cannot be loaded right now. Try again in a moment.", "Butiran tidak dapat dimuatkan sekarang. Cuba lagi sebentar lagi.") + "</p>";
    });
  }
})();
