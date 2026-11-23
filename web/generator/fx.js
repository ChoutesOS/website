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
    ["assets/js/vendor/gsap.min.js", "https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js", "gsap", true],
    ["assets/js/vendor/ScrollTrigger.min.js", "https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js", "ScrollTrigger", true],
    ["assets/js/vendor/lenis.min.js", "https://cdn.jsdelivr.net/npm/lenis@1.3.27/dist/lenis.min.js", "Lenis", false]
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
    ScrollTrigger.config({ ignoreMobileResize: true });   // the address bar of a phone must not re-measure everything
    root.classList.add("fx-on");
    var wide = window.matchMedia("(min-width: 900px)");

    // ---- Lenis smooth scroll, driven by the GSAP ticker so ScrollTrigger stays in step ----
    var lenis = null;
    var touch = window.matchMedia("(hover: none), (pointer: coarse)").matches;
    if (window.Lenis && !touch) {   // phones and tablets keep their own, native scrolling
      lenis = new Lenis({ lerp: 0.08, smoothWheel: true, wheelMultiplier: .9, anchors: { offset: -70 } });
      lenis.on("scroll", ScrollTrigger.update);                       // official GSAP + Lenis hookup
      gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
      gsap.ticker.lagSmoothing(0);
      // the language / theme buttons and the menu keep working; popups can opt out with data-lenis-prevent
    }

    // The gradient of the hero headline is split into words; give every word its slice of one continuous gradient.
    function fitGradient() {
      q(".hero h1 .grad").forEach(function (g) {
        var h = g.closest("h1"); if (!h || !h.offsetWidth) return;
        var hr = h.getBoundingClientRect();
        q(".fx-wi", g).forEach(function (w) {
          var r = w.getBoundingClientRect();
          w.style.backgroundSize = hr.width + "px 100%";
          w.style.backgroundPosition = (hr.left - r.left) + "px 0";
        });
      });
    }
    var q = function (sel, ctx) { return Array.prototype.slice.call((ctx || doc).querySelectorAll(sel)); };
    var hero = doc.querySelector(".hero");

    // ---- hero: intro timeline + parallax ----
    if (hero) {
      var h1Words = [];
      q("h1", hero).forEach(function (h) { h1Words = h1Words.concat(splitWords(h)); });
      gsap.set(h1Words, { yPercent: 115 });
      fitGradient();
      window.addEventListener("resize", fitGradient);
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitGradient);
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
      if (logo && wide.matches) gsap.to(logo, { yPercent: -45, ease: "none", scrollTrigger: { trigger: hero, start: "top top", end: "bottom top", scrub: true } });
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
    if (wide.matches) q("main .shot img").forEach(function (img) {   // pictures keep still on a phone: nothing gets cropped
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
        var prog = story.querySelector(".story-progress i");
        var n = steps.length, seg = 1;                // one timeline unit per step
        steps.forEach(function (st, i) {
          if (i === 0) return;                         // the first step is already in place when the pin starts
          gsap.set(st, { autoAlpha: 0 });
          gsap.set(storyWords[i], { yPercent: 110 });
          gsap.set(q(".story-copy > *:not(h2)", st), { autoAlpha: 0, y: 30, filter: "blur(6px)" });
          gsap.set(st.querySelector(".story-shot"), { clipPath: "inset(100% 0% 0% 0%)" });
          gsap.set(st.querySelector(".story-shot img"), { scale: 1.12 });
        });
        // the pinned section is the trigger; only its children move
        var tl = gsap.timeline({
          defaults: { ease: "power3.out" },
          scrollTrigger: { trigger: story, start: "top top", end: "+=" + (n * 85) + "%", pin: true, scrub: 1, anticipatePin: 1, invalidateOnRefresh: true }
        });
        if (prog) tl.to(prog, { scaleX: 1, duration: n * seg, ease: "none" }, 0);
        steps.forEach(function (st, i) {
          var at = i * seg;
          var fig = st.querySelector(".story-shot"), img = fig.querySelector("img");
          var copy = q(".story-copy > *:not(h2)", st);
          if (i > 0) {
            tl.set(st, { autoAlpha: 1 }, at);
            // picture: wipes up over the previous one and settles from a slightly closer shot
            tl.to(fig, { clipPath: "inset(0% 0% 0% 0%)", duration: .55, ease: "power4.inOut" }, at);
            tl.to(img, { scale: 1, duration: .7, ease: "power2.out" }, at);
            // words rise out of their masks, then the small text blurs in
            tl.to(storyWords[i], { yPercent: 0, duration: .5, stagger: .05 }, at + .12);
            tl.to(copy, { autoAlpha: 1, y: 0, filter: "blur(0px)", duration: .5, stagger: .08 }, at + .3);
          }
          // the camera: a very slow push-in while the step is on screen
          tl.to(img, { scale: 1.05, duration: seg - (i ? .6 : .2), ease: "none" }, at + (i ? .65 : 0));
          if (i < n - 1) {
            var out = at + seg - .22;
            tl.to(storyWords[i], { yPercent: -110, duration: .3, stagger: .02, ease: "power2.in" }, out);
            tl.to(copy, { autoAlpha: 0, y: -18, duration: .25, ease: "power2.in" }, out);
            tl.set(st, { autoAlpha: 0 }, out + .8);
          }
        });
        tl.to({}, { duration: .25 });                 // a short hold on the last step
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
