/* choutes.com: language (English or Malay), menu, and the download button. */
(function () {
  "use strict";
  var KEY = "choutes-lang";
  var root = document.documentElement;

  function storedLang() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }
  function storeLang(lang) {
    try { localStorage.setItem(KEY, lang); } catch (e) { /* private window: not remembered */ }
  }

  function setLang(lang, remember) {
    lang = lang === "ms" ? "ms" : "en";
    root.setAttribute("lang", lang);
    var title = root.getAttribute("data-title-" + lang);
    if (title) document.title = title;
    var buttons = document.querySelectorAll("[data-set-lang]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].setAttribute("aria-pressed", buttons[i].getAttribute("data-set-lang") === lang ? "true" : "false");
    }
    if (remember) storeLang(lang);
  }

  // English first; Malay when it was chosen before or asked for with ?lang=ms.
  var asked = (location.search.match(/[?&]lang=(en|ms)\b/) || [])[1];
  root.setAttribute("data-title-en", document.title);
  setLang(asked || storedLang() || "en", !!asked);

  document.addEventListener("click", function (event) {
    var button = event.target.closest("[data-set-lang]");
    if (button) setLang(button.getAttribute("data-set-lang"), true);

    var copy = event.target.closest("[data-copy]");
    if (copy) {
      var text = document.getElementById(copy.getAttribute("data-copy")).textContent.trim();
      var done = function () {
        var en = copy.querySelector('[lang="en"]'), ms = copy.querySelector('[lang="ms"]');
        if (en) en.textContent = "Copied"; if (ms) ms.textContent = "Disalin";
        setTimeout(function () {
          if (en) en.textContent = "Copy"; if (ms) ms.textContent = "Salin";
        }, 1600);
      };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () {});
    }
  });

  // Menu on small screens.
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.getElementById("nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // Dropdown menus: open on click (and on hover with a mouse), close with Esc or a click elsewhere.
  var menus = document.querySelectorAll(".dd");
  function closeMenus(except) {
    for (var i = 0; i < menus.length; i++) {
      if (menus[i] === except) continue;
      menus[i].classList.remove("open");
      var b = menus[i].querySelector(".dd-toggle");
      if (b) b.setAttribute("aria-expanded", "false");
    }
  }
  var leaveTimer = 0, switchTimer = 0;
  function hoverMenus() {
    return window.matchMedia("(hover: hover) and (min-width: 961px)").matches;
  }
  function openMenu() {
    for (var i = 0; i < menus.length; i++) if (menus[i].classList.contains("open")) return menus[i];
    return null;
  }
  function openOnly(menu) {
    closeMenus(menu);
    menu.classList.add("open");
    var b = menu.querySelector(".dd-toggle");
    if (b) b.setAttribute("aria-expanded", "true");
  }
  for (var m = 0; m < menus.length; m++) {
    (function (menu) {
      var button = menu.querySelector(".dd-toggle");
      button.addEventListener("click", function (event) {
        event.stopPropagation();
        // With a mouse the menu is already open on the pointer: a click keeps it open.
        var open = hoverMenus() ? true : !menu.classList.contains("open");
        closeMenus(menu);
        menu.classList.toggle("open", open);
        button.setAttribute("aria-expanded", open ? "true" : "false");
      });
      // With a mouse: a menu opens when the pointer comes onto it and closes a moment after
      // the pointer leaves it, so that the pointer can travel to any link of the panel, also
      // diagonally across the other menu buttons.
      menu.addEventListener("mouseenter", function () {
        if (!hoverMenus()) return;
        clearTimeout(leaveTimer);
        clearTimeout(switchTimer);
        var other = openMenu();
        if (!other || other === menu) {
          openOnly(menu);
        } else {
          switchTimer = setTimeout(function () { openOnly(menu); }, 220);
        }
      });
      menu.addEventListener("mouseleave", function () {
        if (!hoverMenus()) return;
        clearTimeout(switchTimer);
        clearTimeout(leaveTimer);
        leaveTimer = setTimeout(function () { closeMenus(null); }, 450);
      });
    })(menus[m]);
  }
  document.addEventListener("click", function (event) {
    if (!event.target.closest(".dd")) closeMenus(null);
  });
  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") {
      closeMenus(null);
      if (nav && nav.classList.contains("open")) {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.focus();
      }
    }
  });

  // Download page: the button opens when release.js has a link.
  var release = window.CHOUTES_RELEASE;
  if (release) {
    // A placeholder that was never filled in (it contains "@") is never shown.
    var real = function (value) { return typeof value === "string" && value !== "" && value.indexOf("@") < 0; };
    if (!real(release.size)) release.size = "";
    if (!real(release.sha256)) release.sha256 = "";
    var fill = function (selector, value) {
      var nodes = document.querySelectorAll(selector);
      for (var i = 0; i < nodes.length; i++) nodes[i].textContent = value;
    };
    fill("[data-release=version]", release.version);
    if (release.size) fill("[data-release=size]", release.size);
    fill("[data-release=file]", release.file);

    // The links open by themselves at "availableFrom" (checked again every minute while the page is open).
    var opens = release.availableFrom ? Date.parse(release.availableFrom) : NaN;
    var ready = !!release.url && (isNaN(opens) || Date.now() >= opens);
    if (release.url && !ready && opens - Date.now() < 7 * 24 * 3600 * 1000) {
      var reload = setInterval(function () {
        if (Date.now() >= opens) { clearInterval(reload); window.location.reload(); }
      }, 60 * 1000);
    }
    var button = document.getElementById("download-button");
    if (button) {
      if (ready) {
        button.setAttribute("href", release.url);
        button.removeAttribute("aria-disabled");
        button.removeAttribute("tabindex");
      } else {
        button.addEventListener("click", function (event) { event.preventDefault(); });
      }
    }
    var show = function (selector, visible) {
      var nodes = document.querySelectorAll(selector);
      for (var i = 0; i < nodes.length; i++) nodes[i].hidden = !visible;
    };
    show("[data-when=ready]", ready);
    show("[data-when=waiting]", !ready);
    // A second place to download the same image.
    var mirror = document.getElementById("mirror-button");
    if (mirror) {
      // The page itself has the second link; release.js may give a newer one.
      if (release.mirror) mirror.setAttribute("href", release.mirror);
      mirror.hidden = !ready;
    }
    var mirror2 = document.getElementById("mirror2-button");
    if (mirror2) {
      if (release.mirror2) mirror2.setAttribute("href", release.mirror2);
      mirror2.hidden = !ready || !release.mirror2;
    }
    if (release.sha256) {
      fill("#sha256", release.sha256);
      show("[data-when=hash]", true);
      show("[data-when=nohash]", false);
    } else {
      show("[data-when=hash]", false);
      show("[data-when=nohash]", true);
    }
  }
})();
