/* choutes.com home: motion layer.
   Lenis smooth scroll, GSAP ScrollTrigger, parallax, text reveal, and a pinned scrollytelling section.
   The libraries are loaded from /assets/js/vendor/ first (put gsap.min.js, ScrollTrigger.min.js, and
   lenis.min.js there to keep every request on choutes.com), and from jsDelivr when that fails.
   If they cannot be loaded at all, or the visitor asked for reduced motion, nothing changes on the page. */
(function () {
  "use strict";
  var doc = document, root = doc.documentElement;
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  var LIBS = [
    ["assets/js/vendor/gsap.min.js", "https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js", "gsap", true],
    ["assets/js/vendor/ScrollTrigger.min.js", "https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js", "ScrollTrigger", true],
    ["assets/js/vendor/lenis.min.js", "https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js", "Lenis", false]
  ];

  function load(src, done) {
    var s = doc.createElement("script");
    s.src = src; s.async = true;
    s.onload = function () { done(true); };
    s.onerror = function () { s.remove(); done(false); };
    doc.head.appendChild(s);
  }
  function loadLib(i, cb) {
    if (i >= LIBS.length) return cb(true);
    var lib = LIBS[i];
    function next() { loadLib(i + 1, cb); }
    function failed() { if (lib[3]) cb(false); else next(); }
    if (window[lib[2]]) return next();
    load(lib[0], function (ok) {
      if (ok && window[lib[2]]) return next();
      load(lib[1], function (ok2) { if (ok2 && window[lib[2]]) next(); else failed(); });
    });
  }

  function whenReady(fn) {
    // wait for the loading screen (splash.js), so the first animation is not played behind it
    if (!root.classList.contains("splash-on")) return fn();
    var done = false;
    function go() { if (done) return; done = true; fn(); }
    window.addEventListener("splash-done", go, { once: true });
    setTimeout(go, 12000);
  }

  loadLib(0, function (ok) {
    if (!ok) return;
    whenReady(function () {
      try { init(); } catch (e) {
        // never leave the page hidden or half animated
        root.classList.remove("fx-on", "fx-pin");
        if (window.gsap) { try { gsap.set(".fx-wi, .story-step, .story-shot, .hero *", { clearProps: "all" }); } catch (e2) {} }
        if (window.console) console.warn("fx.js stopped:", e);
      }
    });
  });

  // ---- text reveal: wraps every word of a heading in a mask ----
  function splitWords(el) {
    var words = [];
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = doc.createDocumentFragment();
          n.nodeValue.split(/(\s+)/).forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(doc.createTextNode(" ")); return; }
            var o = doc.createElement("span"), i = doc.createElement("span");
            o.className = "fx-w"; i.className = "fx-wi"; i.textContent = p;
            o.appendChild(i); frag.appendChild(o); words.push(i);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== "BR" && n.tagName !== "svg") {
          walk(n);
        }
      });
    })(el);
    return words;
  }

  function init() {
    gsap.registerPlugin(ScrollTrigger);
    root.classList.add("fx-on");
    var wide = window.matchMedia("(min-width: 900px)");

    // ---- Lenis smooth scroll, driven by the GSAP ticker so ScrollTrigger stays in step ----
    var lenis = null;
    if (window.Lenis) {
      lenis = new Lenis({ lerp: 0.1, smoothWheel: true });
      lenis.on("scroll", ScrollTrigger.update);
      gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
      gsap.ticker.lagSmoothing(0);
      doc.addEventListener("click", function (e) {
        var a = e.target.closest && e.target.closest("a[href*='#']");
        if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || a.target) return;
        if (a.pathname.replace(/\/index\.html$/, "/") !== location.pathname.replace(/\/index\.html$/, "/") || !a.hash || a.hash.length < 2) return;
        var target = doc.getElementById(decodeURIComponent(a.hash.slice(1)));
        if (!target) return;
        e.preventDefault();
        lenis.scrollTo(target, { offset: -70, duration: 1.3 });
        try { history.pushState(null, "", a.hash); } catch (er) {}
      });
      // the language / theme buttons and the menu keep working; popups can opt out with data-lenis-prevent
    }

    var q = function (sel, ctx) { return Array.prototype.slice.call((ctx || doc).querySelectorAll(sel)); };
    var hero = doc.querySelector(".hero");

    // ---- hero: intro timeline + parallax ----
    if (hero) {
      var h1Words = [];
      q("h1", hero).forEach(function (h) { h1Words = h1Words.concat(splitWords(h)); });
      gsap.set(h1Words, { yPercent: 115 });
      var logo = hero.querySelector(".logo3d"), pill = hero.querySelector(".pill");
      var rest = q(".lead, .hero-note, .btn-row", hero);
      var shot = hero.querySelector(".hero-shot");
      var tl = gsap.timeline({ defaults: { ease: "power3.out" } });
      if (pill) tl.from(pill, { y: 18, autoAlpha: 0, duration: .7, clearProps: "all" }, 0);
      if (logo) tl.from(logo, { scale: .6, autoAlpha: 0, duration: 1.1, ease: "back.out(1.5)", clearProps: "opacity,visibility,scale" }, 0.05);
      tl.to(h1Words, { yPercent: 0, duration: 1, stagger: .06, clearProps: "transform" }, 0.2);
      tl.from(rest, { y: 24, autoAlpha: 0, duration: .8, stagger: .1, clearProps: "all" }, 0.65);
      if (shot) tl.from(shot, { y: 70, autoAlpha: 0, duration: 1.2, clearProps: "opacity,visibility,transform" }, 0.8);
      // parallax: the logo drifts up faster than the page, the glow slower
      if (logo) gsap.to(logo, { yPercent: -45, ease: "none", scrollTrigger: { trigger: hero, start: "top top", end: "bottom top", scrub: true } });
    }

    // ---- text reveal for the other headings (the story headings are handled by the timeline) ----
    q("main h2, main .cta h2, .page-head h1").forEach(function (h) {
      if (h.closest(".hero") || h.closest("[data-story]")) return;
      var words = splitWords(h);
      if (!words.length) return;
      gsap.set(words, { yPercent: 115 });
      ScrollTrigger.create({
        trigger: h, start: "top 90%", once: true,
        onEnter: function () { gsap.to(words, { yPercent: 0, duration: .9, ease: "power3.out", stagger: .05, clearProps: "transform" }); }
      });
    });

    // ---- parallax: glow blobs of every section, and the pictures inside their frames ----
    q(".mesh").forEach(function (m) {
      var host = m.parentNode;
      q("i", m).forEach(function (blob, i) {
        gsap.fromTo(blob, { y: i % 2 ? 60 : -60 }, { y: i % 2 ? -60 : 60, ease: "none",
          scrollTrigger: { trigger: host, start: "top bottom", end: "bottom top", scrub: true } });
      });
    });
    q("main .shot img").forEach(function (img) {
      if (img.closest(".hero") || img.closest("[data-story]")) return;
      var fig = img.closest(".shot");
      gsap.fromTo(img, { scale: 1.16, yPercent: -5 }, { scale: 1.16, yPercent: 5, ease: "none",
        scrollTrigger: { trigger: fig, start: "top bottom", end: "bottom top", scrub: true } });
    });
    q(".bento-tile .bt-shot, .cta .mascot-pair").forEach(function (el) {
      gsap.fromTo(el, { y: 28 }, { y: -28, ease: "none",
        scrollTrigger: { trigger: el, start: "top bottom", end: "bottom top", scrub: true } });
    });

    // ---- cinematic scrollytelling: pinned on wide screens, a normal stacked list on narrow ones ----
    var story = doc.querySelector("[data-story]");
    var mm = gsap.matchMedia();
    if (story) {
      var storyWords = {};
      q(".story-step", story).forEach(function (st, i) {
        var w = [];
        q("h2", st).forEach(function (h) { w = w.concat(splitWords(h)); });
        storyWords[i] = w;
      });
      mm.add("(min-width: 900px)", function () {
        root.classList.add("fx-pin");
        var steps = q(".story-step", story);
        var bars = q(".story-bar", story), prog = story.querySelector(".story-progress i");
        var n = steps.length, seg = 1;   // one unit of timeline per step
        gsap.set(steps, { autoAlpha: 0 });
        steps.forEach(function (st, i) {
          gsap.set(storyWords[i], { yPercent: 115 });
          gsap.set(q(".story-copy > *:not(h2)", st), { autoAlpha: 0, y: 24 });
          gsap.set(q(".story-shot", st), { scale: 1.12, autoAlpha: 0, rotateY: -6, transformPerspective: 1200 });
        });
        var tl = gsap.timeline({
          defaults: { ease: "power2.inOut" },
          scrollTrigger: { trigger: story, start: "top top", end: "+=" + (n * 90) + "%", pin: true, scrub: .6, anticipatePin: 1, invalidateOnRefresh: true }
        });
        // letterbox bars close in at the start
        tl.to(bars, { scaleY: 1, duration: .35, ease: "power2.out" }, 0);
        if (prog) tl.to(prog, { scaleX: 1, duration: n * seg, ease: "none" }, 0);
        steps.forEach(function (st, i) {
          var at = i * seg + .15;
          var copy = q(".story-copy > *:not(h2)", st), shotEl = st.querySelector(".story-shot");
          tl.set(st, { autoAlpha: 1 }, at);
          tl.to(storyWords[i], { yPercent: 0, duration: .5, stagger: .05, ease: "power3.out" }, at);
          tl.to(copy, { autoAlpha: 1, y: 0, duration: .45, stagger: .08, ease: "power3.out" }, at + .1);
          tl.to(shotEl, { scale: 1, autoAlpha: 1, rotateY: 0, duration: .6, ease: "power3.out" }, at);
          // slow push-in while the step is on screen (the "camera")
          tl.to(shotEl, { scale: 1.06, duration: seg * .55, ease: "none" }, at + .6);
          if (i < n - 1) {
            var out = (i + 1) * seg - .02;
            tl.to(storyWords[i], { yPercent: -115, duration: .3, stagger: .02, ease: "power2.in" }, out - .1);
            tl.to(copy, { autoAlpha: 0, y: -20, duration: .25 }, out - .1);
            tl.to(shotEl, { autoAlpha: 0, scale: 1.2, duration: .3, ease: "power2.in" }, out - .1);
            tl.set(st, { autoAlpha: 0 }, out + .2);
          }
        });
        tl.to({}, { duration: .25 });   // a short hold on the last step
        return function () { root.classList.remove("fx-pin"); };   // matchMedia puts every tween back
      });
      mm.add("(max-width: 899px)", function () {
        // stacked: each heading reveals when it scrolls into view
        q(".story-step", story).forEach(function (st, i) {
          var w = storyWords[i];
          gsap.set(w, { yPercent: 115 });
          ScrollTrigger.create({ trigger: st, start: "top 80%", once: true,
            onEnter: function () { gsap.to(w, { yPercent: 0, duration: .9, stagger: .05, ease: "power3.out" }); } });
        });
      });
    }

    // ---- keep the trigger positions right: language, accordions, late pictures ----
    var t = null;
    function refresh() { clearTimeout(t); t = setTimeout(function () { ScrollTrigger.refresh(); if (lenis) lenis.resize(); }, 120); }
    new MutationObserver(refresh).observe(root, { attributes: true, attributeFilter: ["lang", "data-theme"] });
    doc.addEventListener("toggle", refresh, true);
    q("img[loading=lazy]").forEach(function (im) { if (!im.complete) im.addEventListener("load", refresh, { once: true }); });
    window.addEventListener("load", refresh);
    window.addEventListener("fx-refresh", refresh);
  }
})();
