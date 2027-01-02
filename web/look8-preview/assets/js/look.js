/* ChoutesOS websites, 2027 look: the language (English, Malay, Chinese), the menu on phones, and the
   dark or light theme. The language is kept in the same cookie as before (shared by the sites). */
(function () {
  "use strict";
  var root = document.documentElement;
  var SHARED = /(^|\.)choutes\.com$/.test(location.hostname) ? "; Domain=choutes.com" : "";
  function store(key, value) {
    try {
      document.cookie = key + "=" + encodeURIComponent(value) + SHARED + "; Path=/; SameSite=Lax; Max-Age=31536000" +
        (location.protocol === "https:" ? "; Secure" : "");
      localStorage.setItem(key, value);
    } catch (e) {}
  }
  function setLang(lang, remember) {
    lang = lang === "ms" || lang === "zh" ? lang : "en";
    root.setAttribute("lang", lang);
    var title = root.getAttribute("data-title-" + lang);
    if (title) document.title = title;
    document.querySelectorAll("[data-set-lang]").forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-set-lang") === lang ? "true" : "false");
    });
    if (remember) store("choutes-lang", lang);
  }
  setLang(root.getAttribute("lang"), false);
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-set-lang]");
    if (b) setLang(b.getAttribute("data-set-lang"), true);
    var off = e.target.closest('[aria-disabled="true"]');
    if (off) e.preventDefault();
  });

  var head = document.querySelector(".hd"), btn = document.querySelector(".menu-btn");
  if (head && btn) {
    var setMenu = function (open) {
      head.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    };
    btn.addEventListener("click", function () { setMenu(!head.classList.contains("open")); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && head.classList.contains("open")) { setMenu(false); btn.focus(); } });
    head.querySelectorAll(".hd-nav a").forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });
  }
  // theme: dark unless the visitor picked light; kept in the choutes-theme cookie
  document.querySelectorAll("[data-theme-toggle]").forEach(function (b) {
    var sync = function () { b.setAttribute("aria-pressed", root.getAttribute("data-theme") === "light" ? "true" : "false"); };
    sync();
    b.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
      root.setAttribute("data-theme", next);
      store("choutes-theme", next);
      sync();
    });
  });
  var y = new Date().getFullYear();
  document.querySelectorAll("[data-year]").forEach(function (el) { if (y > 2026) el.textContent = y; });
})();
