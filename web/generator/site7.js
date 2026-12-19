/* choutes.com, help.choutes.com, packages.choutes.com: language (English, Malay, or Chinese), theme (the
   device's, light, or dark), the menu, the header on scroll, sections that appear on scroll, the
   3D logo, and the download (a quick check, then a countdown, then SourceForge in a new tab). */
(function () {
  "use strict";
  var root = document.documentElement;
  root.classList.remove("no-js");
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  // Settings live in a cookie of choutes.com (shared by choutes.com, help.choutes.com, and
  // packages.choutes.com, so all three follow the same choice) and in local storage.
  var SHARED = /(^|\.)choutes\.com$/.test(location.hostname) ? "; Domain=choutes.com" : "";
  function cookie(key, value) {
    try {
      document.cookie = key + "=" + (value === null ? "" : encodeURIComponent(value)) + SHARED + "; Path=/; SameSite=Lax" +
        (location.protocol === "https:" ? "; Secure" : "") + (value === null ? "; Max-Age=0" : "; Max-Age=31536000");
    } catch (e) {}
  }
  function store(key, value) {
    cookie(key, value);
    try { if (value === null) localStorage.removeItem(key); else localStorage.setItem(key, value); } catch (e) {}
  }
  function stored(key) {
    var m = document.cookie.match(new RegExp("(?:^|; )" + key + "=([^;]*)"));
    if (m) return decodeURIComponent(m[1]);
    try { return localStorage.getItem(key); } catch (e) { return null; }
  }
  function isMs() { return root.getAttribute("lang") === "ms"; }

  // ---- language ----
  function setLang(lang, remember) {
    lang = lang === "ms" || lang === "zh" ? lang : "en";
    root.setAttribute("lang", lang);
    var title = root.getAttribute("data-title-" + lang) || root.getAttribute("data-title-en");
    if (title) document.title = title;
    document.querySelectorAll("[data-set-lang]").forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-set-lang") === lang ? "true" : "false");
    });
    document.querySelectorAll("[data-placeholder-en]").forEach(function (el) {
      el.setAttribute("placeholder", el.getAttribute("data-placeholder-" + lang) || el.getAttribute("data-placeholder-en"));
    });
    // Texts that cannot hold two languages (such as the choices of a list): swapped here.
    document.querySelectorAll("[data-text-en]").forEach(function (el) {
      el.textContent = el.getAttribute("data-text-" + lang) || el.getAttribute("data-text-en");
    });
    if (remember) {
      store("choutes-lang", lang);
      root.removeAttribute("data-lang-auto");
      var n = document.getElementById("lang-notice");
      if (n) n.remove();
    }
    labelTables();
  }
  // On phones a table is shown as cards: every cell gets the heading of its column.
  function labelTables() {
    document.querySelectorAll("table.req").forEach(function (table) {
      var lang = root.getAttribute("lang") || "en";
      var heads = [].map.call(table.querySelectorAll("thead th"), function (th) {
        var own = th.querySelector('[lang="' + lang + '"]') || th.querySelector('[lang="en"]');
        return (own || th).textContent.trim();
      });
      table.querySelectorAll("tbody tr").forEach(function (tr) {
        [].forEach.call(tr.children, function (cell, i) {
          if (cell.tagName === "TD" && heads[i]) cell.setAttribute("data-label", heads[i]);
        });
      });
    });
  }
  if ("MutationObserver" in window) {
    new MutationObserver(function (list) {
      for (var i = 0; i < list.length; i++) if (list[i].target.closest && list[i].target.closest("table.req")) { labelTables(); return; }
    }).observe(document.documentElement, { childList: true, subtree: true });
  }
  var asked = (location.search.match(/[?&]lang=(en|ms|zh)\b/) || [])[1];
  // Settings saved before the shared cookie existed: copied into it once.
  ["choutes-lang", "choutes-theme", "choutes-cookie-notice"].forEach(function (k) {
    if (document.cookie.indexOf(k + "=") >= 0) return;
    try { var v = localStorage.getItem(k); if (v) cookie(k, v); } catch (e) {}
  });
  // Without a chosen language, the country of the visitor decides (see the script in <head>), and a
  // small notice says so once per visit, with the other two languages one tap away.
  function countryLang() {
    var cc = root.getAttribute("data-cc") || "";
    return /^(MY|BN)$/.test(cc) ? "ms" : /^(CN|TW|HK|MO)$/.test(cc) ? "zh" : "en";
  }
  var chosen = stored("choutes-lang");
  if (chosen !== "en" && chosen !== "ms" && chosen !== "zh") chosen = null;
  setLang(asked || chosen || countryLang(), !!asked);
  if (!asked && !chosen) langNotice();
  function langNotice() {
    try { if (sessionStorage.getItem("choutes-lang-notice")) return; sessionStorage.setItem("choutes-lang-notice", "1"); } catch (e) { return; }
    var cur = root.getAttribute("lang");
    var NAMES = { en: "English", ms: "Bahasa Melayu", zh: "中文" };
    var SAY = {
      en: ["This website is in English.", "Also in"],
      ms: ["Laman web ini dalam Bahasa Melayu mengikut negara anda.", "Juga dalam"],
      zh: ["根据您所在的地区，本网站以中文显示。", "其他语言"],
    };
    var box = document.createElement("div");
    box.id = "lang-notice";
    box.className = "lang-notice";
    box.setAttribute("role", "status");
    box.setAttribute("lang", cur === "zh" ? "zh-Hans" : cur);
    var p = document.createElement("p");
    p.textContent = SAY[cur][0] + (cur === "zh" ? SAY[cur][1] + "：" : " " + SAY[cur][1] + ": ");
    ["en", "ms", "zh"].forEach(function (l) {
      if (l === cur) return;
      var b = document.createElement("button");
      b.type = "button";
      b.setAttribute("data-set-lang", l);
      b.textContent = NAMES[l];
      p.appendChild(b);
    });
    var x = document.createElement("button");
    x.type = "button";
    x.className = "lang-notice-x";
    x.setAttribute("aria-label", cur === "ms" ? "Tutup" : cur === "zh" ? "关闭" : "Close");
    x.textContent = "\u00d7";
    x.addEventListener("click", function () { box.remove(); });
    box.appendChild(p);
    box.appendChild(x);
    document.body.appendChild(box);
    setTimeout(function () { box.classList.add("show"); }, 600);
    setTimeout(function () { if (box.parentNode) { box.classList.remove("show"); setTimeout(function () { box.remove(); }, 400); } }, 12000);
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-set-lang]");
    if (b) setLang(b.getAttribute("data-set-lang"), true);
  });

  // ---- theme: "system" follows the device (dark when the device has no preference) ----
  var lightQuery = window.matchMedia ? window.matchMedia("(prefers-color-scheme: light)") : null;
  function applyTheme(pref, animate) {
    if (pref !== "light" && pref !== "dark") pref = "system";
    var theme = pref === "system" ? (lightQuery && lightQuery.matches ? "light" : "dark") : pref;
    if (animate && !reduce) {
      root.classList.add("theme-anim");
      clearTimeout(applyTheme.t);
      applyTheme.t = setTimeout(function () { root.classList.remove("theme-anim"); }, 400);
    }
    root.setAttribute("data-theme", theme);
    root.setAttribute("data-theme-pref", pref);
    document.querySelectorAll("[data-set-theme]").forEach(function (b) {
      b.setAttribute("aria-checked", b.getAttribute("data-set-theme") === pref ? "true" : "false");
    });
  }
  applyTheme(stored("choutes-theme") || "system", false);
  if (lightQuery) {
    var follow = function () { if (root.getAttribute("data-theme-pref") === "system") applyTheme("system", true); };
    if (lightQuery.addEventListener) lightQuery.addEventListener("change", follow);
    else if (lightQuery.addListener) lightQuery.addListener(follow);
  }
  document.querySelectorAll("[data-theme-picker]").forEach(function (picker) {
    var btn = picker.querySelector(".theme-btn");
    function close() { picker.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); }
    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      var open = !picker.classList.contains("open");
      picker.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    picker.querySelectorAll("[data-set-theme]").forEach(function (b) {
      b.addEventListener("click", function () {
        var pref = b.getAttribute("data-set-theme");
        store("choutes-theme", pref === "system" ? null : pref);
        applyTheme(pref, true);
        close();
        btn.focus();
      });
    });
    document.addEventListener("click", function (e) { if (!picker.contains(e.target)) close(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && picker.classList.contains("open")) { close(); btn.focus(); } });
  });

  // ---- menu and header ----
  var head = document.querySelector("[data-header]"), toggle = document.querySelector(".menu-toggle");
  function setMenu(open) {
    if (!head || !toggle) return;
    head.classList.toggle("open", open);
    root.classList.toggle("menu-open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  }
  if (toggle && head) {
    toggle.addEventListener("click", function () { setMenu(!head.classList.contains("open")); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && head.classList.contains("open")) { setMenu(false); toggle.focus(); } });
    head.querySelectorAll(".nav a").forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });
    window.addEventListener("resize", function () { if (window.innerWidth > 980 && head.classList.contains("open")) setMenu(false); });
  }
  function onScroll() { if (head) head.classList.toggle("scrolled", window.scrollY > 8); }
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
    var tx = 0, ty = 0, cx = 0, cy = 0, lastMove = 0, MAX = 18;
    if (reduce || !layer || root.classList.contains("lite")) return;
    area.addEventListener("pointermove", function (e) {
      var r = logo.getBoundingClientRect();
      var dx = (e.clientX - (r.left + r.width / 2)) / (window.innerWidth / 2);
      var dy = (e.clientY - (r.top + r.height / 2)) / (window.innerHeight / 2);
      tx = Math.max(-1, Math.min(1, dx)); ty = Math.max(-1, Math.min(1, dy));
      lastMove = performance.now();
    });
    function tick(now) {
      if (now - lastMove > 2500) { tx = Math.sin(now / 2100) * 0.55; ty = Math.cos(now / 2700) * 0.35; }
      cx += (tx - cx) * 0.08; cy += (ty - cy) * 0.08;
      layer.style.setProperty("--ry", (cx * MAX).toFixed(2) + "deg");
      layer.style.setProperty("--rx", (-cy * MAX).toFixed(2) + "deg");
      logo.style.setProperty("--mx", (50 - cx * 35).toFixed(1) + "%");
      logo.style.setProperty("--my", (30 - cy * 30).toFixed(1) + "%");
      requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  });

  // ---- the window on the home page: drag it, minimise, maximise, close; after 5 seconds without
  //      a touch it goes back to its place by itself ----
  document.querySelectorAll("[data-win]").forEach(function (win) {
    var bar = win.querySelector(".window-bar"), home = win.parentNode, dock = home.querySelector("[data-win-dock]");
    var dx = 0, dy = 0, mode = "normal", drag = null, idle = null, IDLE = 5000;
    function place() {
      var t = "";
      if (mode === "max") {
        // Fills the browser window below the bar of the website (so its buttons stay free),
        // measured from its own place on the page.
        var r = home.getBoundingClientRect(), w = win.offsetWidth, h = win.offsetHeight;
        var head = document.querySelector("[data-header]"), top = (head ? head.getBoundingClientRect().bottom : 0) + 12;
        var availW = window.innerWidth - 24, availH = window.innerHeight - top - 12;
        var s = Math.min(availW / w, availH / h);
        var tx = window.innerWidth / 2 - (r.left + w / 2), ty = top + availH / 2 - (r.top + h / 2);
        t = "translate(" + tx + "px," + ty + "px) scale(" + s.toFixed(3) + ")";
      } else if (mode === "min") {
        t = "translate(" + dx + "px," + (dy + win.offsetHeight * 0.6) + "px) scale(.15)";
      } else if (mode === "closed") {
        t = "translate(" + dx + "px," + dy + "px) scale(.92)";
      } else if (dx || dy) {
        t = "translate(" + dx + "px," + dy + "px)";
      }
      win.style.transform = t;
      win.classList.toggle("is-max", mode === "max");
      win.classList.toggle("is-min", mode === "min");
      win.classList.toggle("is-closed", mode === "closed");
      win.classList.toggle("floating", mode !== "normal" || !!(dx || dy));
      if (dock) {
        var away = mode === "min" || mode === "closed";
        dock.classList.toggle("show", away);
        dock.tabIndex = away ? 0 : -1;
      }
    }
    function wait() {
      clearTimeout(idle);
      if (mode === "normal" && !dx && !dy) return;
      idle = setTimeout(function () { mode = "normal"; dx = 0; dy = 0; place(); }, IDLE);
    }
    function set(m) { mode = mode === m ? "normal" : m; place(); wait(); }
    if (dock) dock.addEventListener("click", function () { clearTimeout(idle); mode = "normal"; place(); wait(); });
    win.querySelector("[data-win-min]").addEventListener("click", function () { set("min"); });
    win.querySelector("[data-win-max]").addEventListener("click", function () { set("max"); });
    win.querySelector("[data-win-close]").addEventListener("click", function () { set("closed"); });
    bar.addEventListener("dblclick", function (e) { if (!e.target.closest("button")) set("max"); });
    bar.addEventListener("pointerdown", function (e) {
      if (e.button > 0 || e.target.closest("button") || mode !== "normal") return;
      drag = { x: e.clientX - dx, y: e.clientY - dy, id: e.pointerId };
      bar.setPointerCapture(e.pointerId);
      win.classList.add("dragging");
      clearTimeout(idle);
    });
    bar.addEventListener("pointermove", function (e) {
      if (!drag || e.pointerId !== drag.id) return;
      // It can move anywhere, but never further than the browser window.
      var r = home.getBoundingClientRect();
      dx = Math.max(-r.right + 80, Math.min(window.innerWidth - r.left - 80, e.clientX - drag.x));
      dy = Math.max(-r.top, Math.min(window.innerHeight - r.top - 40, e.clientY - drag.y));
      place();
    });
    function end(e) {
      if (!drag || (e && e.pointerId !== drag.id)) return;
      drag = null;
      win.classList.remove("dragging");
      wait();
    }
    bar.addEventListener("pointerup", end);
    bar.addEventListener("pointercancel", end);
    win.addEventListener("pointermove", function () { if (!drag && mode !== "normal") wait(); });
    window.addEventListener("scroll", function () { if (mode === "max") place(); }, { passive: true });
    window.addEventListener("resize", function () { if (mode === "max") place(); });
  });

  // ---- home: the light and dark look, and the light that follows the pointer on the tiles ----
  document.querySelectorAll("[data-look]").forEach(function (b) {
    b.addEventListener("click", function () {
      var light = b.getAttribute("data-look") === "light";
      document.querySelectorAll("[data-look-shots]").forEach(function (s) { s.classList.toggle("light", light); });
      document.querySelectorAll("[data-look]").forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); });
    });
  });
  document.querySelectorAll(".bento-tile").forEach(function (tile) {
    tile.addEventListener("pointermove", function (e) {
      var r = tile.getBoundingClientRect();
      tile.style.setProperty("--mx", (e.clientX - r.left) + "px");
      tile.style.setProperty("--my", (e.clientY - r.top) + "px");
    });
  });

  // ---- the cookie notice: shown until "Got it" is pressed (remembered in this browser) ----
  (function () {
    if (!document.querySelector("[data-header]") || stored("choutes-cookie-notice") === "ok") return;
    var main = /(^|\.)choutes\.com$/.test(location.hostname) && location.hostname !== "choutes.com" ? "https://choutes.com/" : "";
    var bar = document.createElement("div");
    bar.className = "cookie-note";
    bar.setAttribute("role", "region");
    bar.setAttribute("aria-label", "Cookies");
    bar.innerHTML =
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.5A9 9 0 1111.5 3a3 3 0 003.5 3.5 3 3 0 003.5 3.5 3 3 0 002.5 2.5z"/><path d="M8.5 9h.01M15.5 14.5h.01M9 15h.01M12 12h.01"/></svg>' +
      '<p><span lang="en" data-hz>This website uses only the cookies and browser storage it needs to work: your language and theme, your sign-in and your likes on the news, and the protection of Cloudflare. No tracking, no ads. </span>' +
      '<span lang="ms">Laman web ini hanya menggunakan kuki dan storan pelayar yang diperlukan untuk berfungsi: bahasa dan tema anda, log masuk dan suka anda di berita, serta perlindungan Cloudflare. Tiada penjejakan, tiada iklan. </span><span lang="zh">本网站只使用运行所需的 Cookie 和浏览器存储：您的语言和主题、您在新闻网站的登录和点赞，以及 Cloudflare 的防护。没有跟踪，没有广告。</span>' +
      '<a href="' + main + 'cookies.html"><span lang="en" data-hz>Cookie Policy</span><span lang="ms">Dasar Kuki</span><span lang="zh">Cookie 政策</span></a></p>' +
      '<button type="button" class="btn btn-light btn-small"><span lang="en" data-hz>Got it</span><span lang="ms">Faham</span><span lang="zh">知道了</span></button>';
    document.body.appendChild(bar);
    setTimeout(function () { bar.classList.add("show"); }, 900);
    bar.querySelector("button").addEventListener("click", function () {
      store("choutes-cookie-notice", "ok");
      bar.classList.remove("show");
      setTimeout(function () { if (bar.parentNode) bar.parentNode.removeChild(bar); }, 400);
    });
  })();

  // ---- the DistroWatch notice: the close button hides it for good in this browser ----
  document.addEventListener("click", function (e) {
    if (!e.target.closest("[data-dw-close]")) return;
    store("choutes-dw-notice", "closed");
    root.classList.add("dw-off");
  });

  // ---- copy buttons ----
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-copy]");
    if (!b) return;
    var done = function () { b.classList.add("copied"); setTimeout(function () { b.classList.remove("copied"); }, 1600); };
    if (navigator.clipboard) navigator.clipboard.writeText(b.getAttribute("data-copy")).then(done, function () {});
  });

  // ---- a countdown with rolling numbers, in a ring ----
  var SECONDS = 10, ARC = 289;
  function countdown(box, seconds, done) {
    var digits = box.querySelector("[data-digits]"), arc = box.querySelector(".arc");
    var secs = box.querySelectorAll(".sec"), start = performance.now(), shown = null, stopped = false;
    if (digits) digits.innerHTML = "";
    function show(n) {
      secs.forEach(function (s) { s.textContent = n; });
      if (!digits) return;
      var old = digits.querySelector("span:not(.leave)");
      if (old) { old.classList.remove("enter"); old.classList.add("leave"); setTimeout(function () { if (old.parentNode) old.parentNode.removeChild(old); }, 520); }
      var el = document.createElement("span");
      el.textContent = n;
      el.className = old ? "enter" : "";
      digits.appendChild(el);
    }
    function frame(now) {
      if (stopped) return;
      var gone = (now - start) / 1000, left = Math.max(0, seconds - gone), n = Math.ceil(left);
      if (n !== shown) { shown = n; show(n); }
      if (arc) arc.style.strokeDashoffset = (ARC * (1 - left / seconds)).toFixed(1);
      if (left <= 0) { stopped = true; done(); return; }
      requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
    return function () { stopped = true; };
  }

  // ---- confetti: two bursts from the lower corners and one from the middle ----
  function confetti() {
    if (reduce) return;
    var c = document.createElement("canvas"), ctx = c.getContext("2d");
    if (!ctx) return;
    c.className = "confetti";
    c.setAttribute("aria-hidden", "true");
    document.body.appendChild(c);
    var dpr = Math.min(window.devicePixelRatio || 1, 2), W, H;
    function size() { W = innerWidth; H = innerHeight; c.width = W * dpr; c.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
    size();
    window.addEventListener("resize", size);
    var colours = ["#8B5CF6", "#A78BFA", "#6366F1", "#EC4899", "#F59E0B", "#34D399", "#38BDF8", "#FFFFFF"];
    var bits = [];
    function burst(x, y, angle, spread, count, speed) {
      for (var i = 0; i < count; i++) {
        var a = (angle + (Math.random() - .5) * spread) * Math.PI / 180, v = speed * (.55 + Math.random() * .6);
        bits.push({ x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, w: 6 + Math.random() * 6, h: 4 + Math.random() * 6,
                    r: Math.random() * 6.28, vr: (Math.random() - .5) * .35, t: Math.random() * 6.28,
                    col: colours[(Math.random() * colours.length) | 0], round: Math.random() < .3 });
      }
    }
    var s = Math.max(W, H) / 900;
    burst(0, H, -60, 40, 110, 22 * s);
    burst(W, H, -120, 40, 110, 22 * s);
    var mid = document.querySelector(".start-party"), m = mid ? mid.getBoundingClientRect() : null;
    burst(m ? m.left + m.width / 2 : W / 2, m ? m.top + m.height / 2 : H / 2.6, -90, 360, 90, 12 * s);
    var start = performance.now();
    (function frame(now) {
      var life = (now - start) / 1000;
      ctx.clearRect(0, 0, W, H);
      bits.forEach(function (p) {
        p.vy += .38; p.vx *= .985; p.vy *= .985; p.x += p.vx + Math.sin(p.t) * .6; p.y += p.vy; p.r += p.vr; p.t += .08;
        ctx.save();
        ctx.globalAlpha = Math.max(0, Math.min(1, 4.2 - life));
        ctx.translate(p.x, p.y); ctx.rotate(p.r); ctx.scale(1, Math.cos(p.t));
        ctx.fillStyle = p.col;
        if (p.round) { ctx.beginPath(); ctx.arc(0, 0, p.h / 2, 0, 6.28); ctx.fill(); }
        else ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
        ctx.restore();
      });
      if (life < 4.3) requestAnimationFrame(frame);
      else { window.removeEventListener("resize", size); c.remove(); }
    })(start);
  }

  // ---- the sound of the surprise: a party popper, a rising sparkle, a bright chord, glitter ----
  // Made with Web Audio (no sound file). Browsers play sound only after a click on the page, so the
  // sound is prepared when the visitor answers the question (on download.html) and played at zero.
  var audio = null;
  function unlockAudio() {
    try {
      var AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return null;
      if (!audio) audio = new AC();
      if (audio.state === "suspended") audio.resume();
    } catch (e) { audio = null; }
    return audio;
  }
  function partySound() {
    var ac = audio || unlockAudio();
    if (!ac || ac.state !== "running") return;
    var t = ac.currentTime + 0.02;
    var out = ac.createGain(); out.gain.value = 0.75;
    var comp = ac.createDynamicsCompressor(); out.connect(comp); comp.connect(ac.destination);
    // party popper: a short burst of noise, high and quick
    var len = Math.floor(ac.sampleRate * 0.25), buf = ac.createBuffer(1, len, ac.sampleRate), d = buf.getChannelData(0);
    for (var i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3);
    var pop = ac.createBufferSource(); pop.buffer = buf;
    var bp = ac.createBiquadFilter(); bp.type = "bandpass"; bp.frequency.setValueAtTime(1800, t); bp.frequency.exponentialRampToValueAtTime(5200, t + 0.12); bp.Q.value = 0.9;
    var pg = ac.createGain(); pg.gain.setValueAtTime(2.2, t); pg.gain.exponentialRampToValueAtTime(0.001, t + 0.22);
    pop.connect(bp); bp.connect(pg); pg.connect(out); pop.start(t); pop.stop(t + 0.25);
    function note(freq, at, dur, type, vol) {
      var o = ac.createOscillator(), g = ac.createGain();
      o.type = type || "sine"; o.frequency.setValueAtTime(freq, at);
      g.gain.setValueAtTime(0.0001, at); g.gain.exponentialRampToValueAtTime(vol, at + 0.015);
      g.gain.exponentialRampToValueAtTime(0.0001, at + dur);
      o.connect(g); g.connect(out); o.start(at); o.stop(at + dur + 0.05);
    }
    // rising sparkle (C6 E6 G6 C7 E7)
    [1046.5, 1318.5, 1568, 2093, 2637].forEach(function (f, n) { note(f, t + 0.1 + n * 0.07, 0.35, "triangle", 0.22); });
    // bright chord (C5 E5 G5 C6), a bell: the note and a soft octave above
    [523.25, 659.25, 783.99, 1046.5].forEach(function (f) {
      note(f, t + 0.48, 1.9, "sine", 0.16); note(f * 2, t + 0.48, 1.1, "sine", 0.05);
    });
    // glitter: small random pings while the confetti falls
    for (var k = 0; k < 14; k++) note(2000 + Math.random() * 2600, t + 0.6 + Math.random() * 1.9, 0.18, "sine", 0.05 + Math.random() * 0.05);
  }

  // ---- is the download link working? (asked through /api/link of choutes.com) ----
  function linkCheck(server) {
    if (!window.fetch) return Promise.resolve({ ok: true, status: 0 });
    return fetch("/api/link?s=" + server, { cache: "no-store" })
      .then(function (r) { return r.ok ? r.json() : { ok: true, status: 0 }; })
      .then(function (j) { return { ok: j.ok !== false, status: j.status || 0 }; },
            function () { return { ok: true, status: 0 }; });      // no answer: do not stop the download
  }
  function showFailure(box, result, url) {
    var code = result.status ? (isMs() ? "(Ralat " : "(Error ") + result.status + ")" : (isMs() ? "(Tiada jawapan)" : "(No answer)");
    box.querySelectorAll(".fail-code").forEach(function (el) { el.textContent = code; });
    var rep = box.querySelector("[data-report]");
    if (rep) {
      var subject = "Download link not working (" + (result.status || "no answer") + ")";
      var body = "This download link of ChoutesOS does not work:\n" + url + "\n\nAnswer of the server: " +
        (result.status || "none") + "\nPage: " + location.href + "\n";
      rep.setAttribute("href", "mailto:admin@choutes.com?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body));
    }
  }

  // ---- the page in the new tab: counts down, then goes to SourceForge ----
  var startBox = document.querySelector("[data-start]");
  if (startBox) {
    var url = startBox.getAttribute("data-url"), list = [];
    try { list = JSON.parse(startBox.getAttribute("data-servers") || "[]"); } catch (e) {}
    var pick = parseInt((location.search.match(/[?&]s=(\d+)/) || [])[1], 10);
    if (pick >= 0 && pick < list.length) url = list[pick];
    unlockAudio();     // made now, so it is ready (where the browser allows it) when the count reaches zero
    var again = startBox.querySelector("[data-start-again]");
    if (again) again.setAttribute("href", url);
    var step = function (name, state) {
      var li = startBox.querySelector('[data-step="' + name + '"]');
      if (li) { li.classList.remove("active"); li.classList.add(state); }
    };
    step("link", "active");
    var at = parseInt((location.search.match(/[?&]at=(\d+)/) || [])[1], 10);
    var left = at ? Math.min(SECONDS, Math.max(0.2, (at - Date.now()) / 1000)) : SECONDS;
    var result = linkCheck(pick >= 0 && pick < list.length ? pick : -1), failed = false;
    var fail = function (r) { failed = true; showFailure(startBox, r, url); startBox.classList.add("failed"); };
    result.then(function (r) { if (!r.ok) { stop(); fail(r); } else step("link", "done"); });
    // At zero: a small celebration for three seconds, then the download; after that, a link to start it again.
    var go = function () {
      result.then(function (r) {
        if (!r.ok) { fail(r); return; }
        startBox.classList.add("ready");
        confetti();
        // The sound plays in this tab; a browser that does not allow it here asks download.html,
        // where the visitor clicked the answer.
        if (audio && audio.state === "running") partySound();
        else { try { if (window.opener) window.opener.postMessage("choutes-party-sound", location.origin); } catch (e) {} }
        setTimeout(function () {
          step("go", "done");
          startBox.classList.remove("ready");
          startBox.classList.add("started");
          location.href = url;
        }, 3000);
      });
    };
    var stop = countdown(startBox, left, go);
    return;
  }

  // ---- download: a quick check, a countdown, then SourceForge in a new tab ----
  var page = document.querySelector("[data-download]");
  if (!page) return;
  var REL = window.CHOUTES_RELEASE || {};
  var dlg = document.getElementById("check"), box = dlg.querySelector(".check-box");
  var qEl = document.getElementById("check-q"), opts = document.getElementById("check-opts"), msg = document.getElementById("check-msg");
  var answer = null, used = {}, tab = null, stopCount = null, opener = null, server = -1, checked = null;
  function target() { return server >= 0 && REL.servers && REL.servers[server] ? REL.servers[server] : REL.download; }

  function rand(min, max) {
    var span = max - min + 1, v;
    if (window.crypto && crypto.getRandomValues) { var a = new Uint32Array(1); crypto.getRandomValues(a); v = a[0] % span; }
    else v = Math.floor(Math.random() * span);
    return min + v;
  }
  function shuffle(list) {
    for (var i = list.length - 1; i > 0; i--) { var j = rand(0, i), x = list[i]; list[i] = list[j]; list[j] = x; }
    return list;
  }
  function newQuestion() {
    var a, b, op, q, key, tries = 0;
    do {
      var kind = rand(0, 2);
      if (kind === 0) { a = rand(3, 29); b = rand(2, 19); op = "+"; q = a + b; }
      else if (kind === 1) { a = rand(12, 39); b = rand(2, a - 3); op = "−"; q = a - b; }
      else { a = rand(2, 9); b = rand(2, 9); op = "×"; q = a * b; }
      key = a + op + b;
    } while (used[key] && ++tries < 50);
    used[key] = true; answer = q;
    qEl.classList.remove("flip"); void qEl.offsetWidth; qEl.classList.add("flip");
    qEl.innerHTML = '<span class="n">' + a + '</span><span class="op">' + op + '</span><span class="n">' + b +
      '</span><span class="eq">=</span><span class="n ask">?</span>';
    var choices = [q], d;
    while (choices.length < 4) {
      d = q + (rand(0, 1) ? 1 : -1) * rand(1, 6);
      if (d >= 0 && choices.indexOf(d) < 0) choices.push(d);
    }
    opts.innerHTML = "";
    shuffle(choices).forEach(function (c) {
      var bt = document.createElement("button");
      bt.type = "button"; bt.textContent = c; bt.setAttribute("data-answer", c);
      opts.appendChild(bt);
    });
  }
  function openCheck() {
    checked = linkCheck(server);     // asked while the visitor answers
    dlg.classList.remove("counting", "failed");
    newQuestion();
    msg.textContent = "";
    dlg.classList.add("show");
    dlg.setAttribute("aria-hidden", "false");
    opener = document.activeElement;
    setTimeout(function () { var f = opts.querySelector("button"); if (f) f.focus(); }, 80);
  }
  function closeCheck() {
    if (stopCount) { stopCount(); stopCount = null; }
    if (tab && dlg.classList.contains("counting")) { try { tab.close(); } catch (e) {} tab = null; }
    dlg.classList.remove("show", "counting", "failed", "moved");
    dlg.setAttribute("aria-hidden", "true");
    if (opener && opener.focus) opener.focus();
  }
  function finish() {
    stopCount = null;
    dlg.classList.remove("show", "counting");
    dlg.setAttribute("aria-hidden", "true");
    page.classList.add("dl-done");
    var fb = document.getElementById("dl-fallback");
    if (fb) fb.hidden = false;
    window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
    var h = document.getElementById("dl-thanks-title");
    if (h) h.focus({ preventScroll: true });
  }
  function failed(r) {
    // The new tab says the same by itself (it asks too); this window offers the other servers.
    if (stopCount) { stopCount(); stopCount = null; }
    tab = null;
    showFailure(dlg, r, target());
    dlg.classList.remove("counting");
    dlg.classList.add("failed");
  }
  function verified() {
    // Opened now, while the click still counts as the visitor's: the countdown, the surprise, and
    // the download are all in the new tab; this window only says so. Without a new tab (a blocked
    // pop-up), this tab goes there itself.
    unlockAudio();     // only for a browser that lets the new tab ask this one to play the sound
    var at = Date.now() + SECONDS * 1000;
    var href = "download-start.html?at=" + at + (server >= 0 ? "&s=" + server : "") + (isMs() ? "&lang=ms" : "");
    try { tab = window.open(href, "_blank"); } catch (e) { tab = null; }
    if (!tab) { location.href = href; return; }
    tab = null;
    dlg.classList.add("moved");
    var close = dlg.querySelector(".moved-view [data-close]");
    if (close) close.focus();
  }
  // The new tab asks for the sound here only when its browser does not let it play it itself.
  window.addEventListener("message", function (e) {
    if (e.origin === location.origin && e.data === "choutes-party-sound") partySound();
  });
  opts.addEventListener("click", function (e) {
    var bt = e.target.closest("button[data-answer]");
    if (!bt || dlg.classList.contains("counting") || dlg.classList.contains("moved")) return;
    if (parseInt(bt.getAttribute("data-answer"), 10) === answer) {
      bt.classList.add("right");
      verified();
      return;
    }
    bt.classList.add("wrong");
    msg.textContent = isMs() ? "Belum tepat. Cuba soalan baharu ini." : "Not quite. Try this new one.";
    box.classList.remove("shake"); void box.offsetWidth; box.classList.add("shake");
    setTimeout(newQuestion, 380);
  });
  document.querySelectorAll("[data-start-download]").forEach(function (b) {
    b.addEventListener("click", function (e) {
      e.preventDefault();
      var n = b.getAttribute("data-server");
      server = n === null ? -1 : parseInt(n, 10);
      openCheck();
    });
  });
  document.getElementById("check-new").addEventListener("click", function () { newQuestion(); msg.textContent = ""; });
  dlg.querySelectorAll("[data-other]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      e.preventDefault();
      closeCheck();
      showServers(true);
      if (list) list.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "center" });
    });
  });
  dlg.querySelectorAll("[data-close]").forEach(function (b) { b.addEventListener("click", closeCheck); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) closeCheck(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && dlg.classList.contains("show")) closeCheck(); });

  var other = document.getElementById("other-servers"), list = document.getElementById("servers");
  function showServers(show) {
    list.classList.toggle("show", show);
    other.setAttribute("aria-expanded", show ? "true" : "false");
  }
  if (other && list) {
    other.addEventListener("click", function () { showServers(!list.classList.contains("show")); });
    if (location.hash === "#servers") showServers(true);
  }
})();

/* ---- the warning shown when "Download" is pressed (progressive: without JavaScript the link goes straight on) ---- */
(function () {
  var dlg = document.getElementById("dl-warn");
  var btn = document.querySelector("[data-dl-warn]");
  if (!dlg || !btn) return;
  var opener = null;
  function open() {
    opener = document.activeElement;
    dlg.classList.add("show"); dlg.setAttribute("aria-hidden", "false");
    setTimeout(function () { var g = dlg.querySelector("[data-warn-go]"); if (g) g.focus(); }, 80);
  }
  function close() {
    dlg.classList.remove("show"); dlg.setAttribute("aria-hidden", "true");
    if (opener && opener.focus) opener.focus();
  }
  btn.addEventListener("click", function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault(); open();
  });
  Array.prototype.forEach.call(dlg.querySelectorAll("[data-warn-close]"), function (b) { b.addEventListener("click", close); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) close(); });
  var go = dlg.querySelector("[data-warn-go]");
  if (go) go.addEventListener("click", function () { setTimeout(close, 50); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && dlg.classList.contains("show")) close(); });
})();

/* ---- rust-glass touches: the light that follows the pointer over a panel, and the sliding lens ---- */
(function () {
  var root = document.documentElement;
  var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var PANELS = ".card, .bento-tile, .app, .faq-item, .partner, .hn-card, .svc, .give-card, .wiki-card, .pk-card, .bl-box, .bl-card";
  if (!still && window.matchMedia && window.matchMedia("(hover: hover)").matches) {
    var raf = 0, last = null, ev = null;
    document.addEventListener("pointermove", function (e) {
      ev = e;
      if (raf) return;
      raf = requestAnimationFrame(function () {
        raf = 0;
        if (root.classList.contains("lite")) return;
        var el = ev.target && ev.target.closest ? ev.target.closest(PANELS) : null;
        if (!el) return;
        var r = el.getBoundingClientRect();
        el.style.setProperty("--mx", (ev.clientX - r.left) + "px");
        el.style.setProperty("--my", (ev.clientY - r.top) + "px");
        last = el;
      });
    }, { passive: true });
  }
  function lens(group) {
    var buttons = group.querySelectorAll("button[aria-pressed]");
    if (buttons.length < 2) return;
    var glass = document.createElement("span");
    glass.className = "rg-lens"; glass.setAttribute("aria-hidden", "true");
    group.insertBefore(glass, group.firstChild);
    group.classList.add("rg-switch");
    function place(animate) {
      var on = group.querySelector('button[aria-pressed="true"]');
      if (!on) { glass.style.opacity = "0"; return; }
      if (!animate) glass.style.transition = "none";
      glass.style.opacity = "1";
      glass.style.width = on.offsetWidth + "px";
      glass.style.height = on.offsetHeight + "px";
      glass.style.transform = "translate(" + on.offsetLeft + "px," + on.offsetTop + "px)";
      if (!animate) { void glass.offsetWidth; glass.style.transition = ""; }
    }
    place(false);
    new MutationObserver(function () { place(!still); }).observe(group, { attributes: true, subtree: true, attributeFilter: ["aria-pressed"] });
    window.addEventListener("resize", function () { place(false); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { place(false); });
  }
  Array.prototype.forEach.call(document.querySelectorAll(".lang, .look-switch"), lens);
})();
