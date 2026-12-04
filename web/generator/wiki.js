/* Notes that are only true until a date (data-until="2026-11-11T00:00:00+08:00") disappear by themselves. */
(function () {
  "use strict";
  var nodes = document.querySelectorAll("[data-until]");
  for (var i = 0; i < nodes.length; i++) {
    var until = Date.parse(nodes[i].getAttribute("data-until"));
    if (!isNaN(until) && Date.now() >= until) nodes[i].hidden = true;
  }
})();
/* help.choutes.com: search in the pages of the Help Center (English and Malay). */
(function () {
  "use strict";
  var input = document.getElementById("wiki-search");
  var list = document.getElementById("wiki-results");
  var pages = window.CHOUTES_HELP || [];
  if (!input || !list) return;
  var root = document.documentElement;
  var active = -1;

  function lang() { var l = root.getAttribute("lang"); return l === "ms" || l === "zh" ? l : "en"; }
  function placeholder() {
    if (!input.getAttribute("data-placeholder-en")) input.setAttribute("data-placeholder-en", input.placeholder);
    input.placeholder = input.getAttribute("data-placeholder-" + lang()) || input.getAttribute("data-placeholder-en");
    input.setAttribute("aria-label", input.placeholder);
  }
  placeholder();
  new MutationObserver(function () { placeholder(); if (!list.hidden) show(); })
    .observe(root, { attributes: true, attributeFilter: ["lang"] });

  // On the small screens the contents start closed.
  var details = document.querySelector(".wiki-nav");
  if (details && window.matchMedia("(max-width: 900px)").matches) details.removeAttribute("open");

  function score(page, words) {
    var total = 0;
    var title = (page.en + " " + page.ms + " " + (page.zh || "")).toLowerCase();
    for (var i = 0; i < words.length; i++) {
      var w = words[i];
      if (title.indexOf(w) >= 0) total += 10;
      else if (page.k.indexOf(w) >= 0) total += 1;
      else return 0;
    }
    return total;
  }

  function show() {
    var q = input.value.trim().toLowerCase();
    list.innerHTML = "";
    active = -1;
    if (!q) { list.hidden = true; return; }
    var words = q.split(/\s+/);
    var found = pages.map(function (p) { return { p: p, s: score(p, words) }; })
      .filter(function (r) { return r.s > 0; })
      .sort(function (a, b) { return b.s - a.s; })
      .slice(0, 8);
    var l = lang();
    if (!found.length) {
      var none = document.createElement("li");
      none.className = "none";
      none.textContent = l === "ms" ? "Tiada halaman ditemui." : l === "zh" ? "没有找到页面。" : "No page found.";
      list.appendChild(none);
    }
    found.forEach(function (r) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = r.p.u;
      a.textContent = l === "ms" ? r.p.ms : l === "zh" ? (r.p.zh || r.p.en) : r.p.en;
      var small = document.createElement("small");
      small.textContent = l === "ms" ? r.p.sm : l === "zh" ? (r.p.sz || r.p.se) : r.p.se;
      a.appendChild(small);
      li.appendChild(a);
      list.appendChild(li);
    });
    list.hidden = false;
  }

  function links() { return list.querySelectorAll("a"); }
  function mark(i) {
    var all = links();
    for (var k = 0; k < all.length; k++) all[k].classList.toggle("active", k === i);
    active = i;
  }

  input.addEventListener("input", show);
  input.addEventListener("focus", function () { if (input.value.trim()) show(); });
  input.addEventListener("keydown", function (event) {
    var all = links();
    if (event.key === "ArrowDown" && all.length) { event.preventDefault(); mark((active + 1) % all.length); }
    else if (event.key === "ArrowUp" && all.length) { event.preventDefault(); mark((active - 1 + all.length) % all.length); }
    else if (event.key === "Enter") {
      var target = all[active >= 0 ? active : 0];
      if (target) { event.preventDefault(); location.href = target.href; }
    } else if (event.key === "Escape") { list.hidden = true; input.blur(); }
  });
  document.addEventListener("click", function (event) {
    if (!event.target.closest(".wiki-search")) list.hidden = true;
  });
  // Ctrl+K (or Cmd+K, or /) goes to the search from anywhere on the page.
  document.addEventListener("keydown", function (event) {
    var typing = /^(INPUT|TEXTAREA|SELECT)$/.test((event.target.tagName || "")) || event.target.isContentEditable;
    if (((event.ctrlKey || event.metaKey) && (event.key === "k" || event.key === "K")) || (event.key === "/" && !typing)) {
      event.preventDefault();
      input.focus();
      input.select();
    }
  });
})();
