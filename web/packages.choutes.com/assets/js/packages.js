/* packages.choutes.com: the list of packages, from /api/packages.json (made by _worker.js). */
(function () {
  var list = document.getElementById("pk-list");
  if (!list) return;
  function both(en, ms) { return '<span lang="en">' + en + '</span><span lang="ms">' + ms + '</span>'; }
  function size(n) { return n >= 1048576 ? (n / 1048576).toFixed(1) + " MB" : Math.max(1, Math.round(n / 1024)) + " KB"; }
  function day(s) { return s ? s.slice(0, 10) : ""; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]; }); }
  fetch("/api/packages.json", {cache: "no-store"}).then(function (r) {
    if (!r.ok) throw new Error(r.status);
    return r.json();
  }).then(function (data) {
    var p = data.packages || [];
    document.getElementById("pk-count").textContent = p.length;
    document.getElementById("pk-updated").textContent = day(data.updated) || "-";
    list.innerHTML = p.map(function (x) {
      return "<tr><td>" + esc(x.name) + "</td><td>" + esc(x.version) + "</td><td>" + size(x.size) + "</td><td>" + day(x.updated) + "</td></tr>";
    }).join("") || "<tr><td colspan=\"4\">" + both("No packages are published.", "Tiada pakej diterbitkan.") + "</td></tr>";
  }).catch(function () {
    list.innerHTML = "<tr><td colspan=\"4\">" + both("The list cannot be loaded right now. The packages are listed on GitHub (link below).",
      "Senarai tidak dapat dimuatkan sekarang. Pakej disenaraikan di GitHub (pautan di bawah).") + "</td></tr>";
  });
})();
