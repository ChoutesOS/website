/* choutes.com, help.choutes.com, packages.choutes.com: language (English or Malay), the menu, the
   header on scroll, sections that appear on scroll, the 3D logo, and the download. */
(function () {
  "use strict";
  var root = document.documentElement;
  root.classList.remove("no-js");
  var KEY = "choutes-lang";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ---- language ----
  function setLang(lang, remember) {
    lang = lang === "ms" ? "ms" : "en";
    root.setAttribute("lang", lang);
    var title = root.getAttribute("data-title-" + lang);
    if (title) document.title = title;
    document.querySelectorAll("[data-set-lang]").forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-set-lang") === lang ? "true" : "false");
    });
    document.querySelectorAll("[data-placeholder-" + lang + "]").forEach(function (el) {
      el.setAttribute("placeholder", el.getAttribute("data-placeholder-" + lang));
    });
    if (remember) { try { localStorage.setItem(KEY, lang); } catch (e) {} }
  }
  var asked = (location.search.match(/[?&]lang=(en|ms)\b/) || [])[1], saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) {}
  setLang(asked || saved || "en", !!asked);
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-set-lang]");
    if (b) setLang(b.getAttribute("data-set-lang"), true);
  });

  // ---- menu and header ----
  var head = document.querySelector("[data-header]"), toggle = document.querySelector(".menu-toggle");
  if (toggle && head) {
    toggle.addEventListener("click", function () {
      var open = !head.classList.contains("open");
      head.classList.toggle("open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && head.classList.contains("open")) { head.classList.remove("open"); toggle.setAttribute("aria-expanded", "false"); }
    });
  }
  function onScroll() { if (head) head.classList.toggle("scrolled", window.scrollY > 12); }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  // ---- sections appear on scroll ----
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }

  // ---- the 3D logo: follows the pointer, and sways by itself when the pointer is away ----
  document.querySelectorAll(".logo3d").forEach(function (logo) {
    var layer = logo.querySelector(".l3"), area = logo.closest(".hero") || logo;
    var tx = 0, ty = 0, cx = 0, cy = 0, lastMove = 0, MAX = 16;
    if (reduce) return;
    area.addEventListener("pointermove", function (e) {
      var r = logo.getBoundingClientRect();
      var dx = (e.clientX - (r.left + r.width / 2)) / (window.innerWidth / 2);
      var dy = (e.clientY - (r.top + r.height / 2)) / (window.innerHeight / 2);
      tx = Math.max(-1, Math.min(1, dx)); ty = Math.max(-1, Math.min(1, dy));
      lastMove = performance.now();
    });
    function tick(now) {
      if (now - lastMove > 2500) {          // nobody moves the pointer: a slow sway
        tx = Math.sin(now / 2100) * 0.55; ty = Math.cos(now / 2700) * 0.35;
      }
      cx += (tx - cx) * 0.08; cy += (ty - cy) * 0.08;
      layer.style.setProperty("--ry", (cx * MAX).toFixed(2) + "deg");
      layer.style.setProperty("--rx", (-cy * MAX).toFixed(2) + "deg");
      logo.style.setProperty("--mx", (50 - cx * 35).toFixed(1) + "%");
      logo.style.setProperty("--my", (30 - cy * 30).toFixed(1) + "%");
      requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  });

  // ---- copy buttons ----
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-copy]");
    if (!b) return;
    var text = b.getAttribute("data-copy");
    var done = function () { b.classList.add("copied"); setTimeout(function () { b.classList.remove("copied"); }, 1600); };
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () {});
  });

  // ---- download: a random sum first, then SourceForge in a new tab ----
  var page = document.querySelector("[data-download]");
  if (!page) return;
  var REL = window.CHOUTES_RELEASE || {};
  var dlg = document.getElementById("check"), box = dlg && dlg.querySelector(".check-box");
  var sumEl = document.getElementById("check-sum"), input = document.getElementById("check-answer");
  var msg = document.getElementById("check-msg"), answer = null, last = "";

  function rand(min, max) {
    var span = max - min + 1, v;
    if (window.crypto && crypto.getRandomValues) { var a = new Uint32Array(1); crypto.getRandomValues(a); v = a[0] % span; }
    else v = Math.floor(Math.random() * span);
    return min + v;
  }
  function newQuestion() {
    var q, a, b, kind, text;
    do {
      kind = rand(0, 2);
      if (kind === 0) { a = rand(3, 29); b = rand(2, 19); q = a + b; text = a + " + " + b; }
      else if (kind === 1) { a = rand(12, 39); b = rand(2, a - 3); q = a - b; text = a + " − " + b; }
      else { a = rand(2, 9); b = rand(2, 9); q = a * b; text = a + " × " + b; }
    } while (text === last);
    last = text; answer = q;
    sumEl.textContent = text + " = ?";
    input.value = "";
  }
  function openCheck() {
    newQuestion();
    msg.textContent = "";
    dlg.classList.add("show");
    dlg.setAttribute("aria-hidden", "false");
    setTimeout(function () { input.focus(); }, 60);
  }
  function closeCheck() {
    dlg.classList.remove("show");
    dlg.setAttribute("aria-hidden", "true");
  }
  function startDownload() {
    var w = null;
    try { w = window.open(REL.download, "_blank", "noopener"); } catch (e) {}
    page.classList.add("dl-done");
    var fb = document.getElementById("dl-fallback");
    if (fb) fb.hidden = false;
    window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
    var h = document.getElementById("dl-thanks-title");
    if (h) h.focus({ preventScroll: true });
  }
  document.querySelectorAll("[data-start-download]").forEach(function (b) {
    b.addEventListener("click", function (e) { e.preventDefault(); openCheck(); });
  });
  document.getElementById("check-form").addEventListener("submit", function (e) {
    e.preventDefault();
    var given = parseInt(String(input.value).trim().replace(/^−/, "-"), 10);
    if (given === answer) { closeCheck(); startDownload(); return; }
    var ms = root.getAttribute("lang") === "ms";
    msg.textContent = ms ? "Jawapan itu tidak betul. Cuba soalan baharu ini." : "That answer is not right. Try this new one.";
    box.classList.remove("shake"); void box.offsetWidth; box.classList.add("shake");
    newQuestion();
    input.focus();
  });
  document.getElementById("check-new").addEventListener("click", function () { newQuestion(); msg.textContent = ""; input.focus(); });
  dlg.querySelectorAll("[data-close]").forEach(function (b) { b.addEventListener("click", closeCheck); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) closeCheck(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && dlg.classList.contains("show")) closeCheck(); });
  var other = document.getElementById("other-servers"), list = document.getElementById("servers");
  if (other && list) other.addEventListener("click", function () {
    var show = !list.classList.contains("show");
    list.classList.toggle("show", show);
    other.setAttribute("aria-expanded", show ? "true" : "false");
  });
})();
