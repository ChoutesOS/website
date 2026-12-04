/* The loading screen of the Choutes Project websites: the boot screen v10 of Choutes Project, exactly as at a
   real start (recorded from the boot screen itself): the orb, the ring of the C, the logo with the name
   Choutes Project, then the colours flowing inside the logo. Dark or Light, as the website.
   The screen leaves when the page has loaded and the logo has come (sooner on a click, a tap, or a key).
   Shown when a visitor arrives from outside the Choutes Project websites or loads a page again (see
   common6.py). When the animation cannot start within 1.5 seconds (a slow connection), the screen leaves
   as soon as the page is there. With "reduce motion", the logo is shown without moving. */
(function () {
  "use strict";
  var root = document.documentElement, box = document.getElementById("splash");
  if (!box) return;
  if (!root.classList.contains("splash-on")) { box.parentNode.removeChild(box); return; }
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var light = root.getAttribute("data-theme") === "light";
  var base = new URL("../img/splash/", (document.currentScript && document.currentScript.src) || location.href);
  // blog.choutes.com takes this script from choutes.com, but its pages may only play videos from their own
  // address: it passes /assets/ on from choutes.com, so the videos come from there.
  if (base.origin !== location.origin) base = new URL("/assets/img/splash/", location.href);
  base = base.href;
  var INTRO = 4.5;          // seconds: the intro of the boot screen; then the colours flow in cycles of 4.5 s
  var old = box.querySelector("canvas");
  if (old) old.parentNode.removeChild(old);
  if (light) box.classList.add("light");

  var v = document.createElement("video");
  v.muted = true; v.defaultMuted = true; v.playsInline = true; v.preload = "auto";
  v.setAttribute("muted", ""); v.setAttribute("playsinline", ""); v.setAttribute("aria-hidden", "true");
  v.disablePictureInPicture = true;
  [["webm", "video/webm"], ["mp4", "video/mp4"]].forEach(function (k) {
    var s = document.createElement("source");
    s.src = base + "boot-" + (light ? "light" : "dark") + "." + k[0] + "?v=2026.12.05-1";
    s.type = k[1];
    v.appendChild(s);
  });
  box.appendChild(v);

  var loaded = document.readyState === "complete", started = false, leaving = false;
  function check() {
    if (!leaving && loaded && started && (reduce || v.ended || v.currentTime >= INTRO - 0.05)) leave();
  }
  window.addEventListener("load", function () { loaded = true; setTimeout(check, reduce ? 300 : 0); });
  v.addEventListener("playing", function () { started = true; });
  v.addEventListener("timeupdate", check);
  v.addEventListener("ended", function () {
    if (loaded) { leave(); return; }
    try { v.currentTime = INTRO; v.play(); } catch (e) { leave(); }   // the colours flow again until the page is there
  });
  if (reduce) {
    // The logo, still: the first picture after the intro.
    v.addEventListener("loadeddata", function () { try { v.currentTime = INTRO + 0.05; } catch (e) {} started = true; check(); });
  } else {
    var p = v.play();
    if (p && p.catch) p.catch(function () {});
  }
  // The animation could not start (a slow connection, a browser without these videos): no waiting for it.
  setTimeout(function () {
    if (started) return;
    if (loaded) leave(); else window.addEventListener("load", leave);
  }, 1500);
  setTimeout(leave, 9000);

  function leave() {
    if (leaving) return;
    leaving = true;
    box.classList.add("out");
    setTimeout(function () {
      try { v.pause(); } catch (e) {}
      root.classList.remove("splash-on");
      if (box.parentNode) box.parentNode.removeChild(box);
      window.dispatchEvent(new Event("splash-done"));
    }, reduce ? 50 : 600);
  }
  ["pointerdown", "keydown", "wheel", "touchstart"].forEach(function (e) {
    box.addEventListener(e, function () { if (loaded) leave(); }, { passive: true });
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && loaded) leave(); });
})();
