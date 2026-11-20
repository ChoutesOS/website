/* The loading screen of the Choutes Project websites: the boot splash of Choutes Project (the original
   logo, the name, and a thin loading bar), on frosted glass. The bar fills while the page loads; the
   screen leaves when the page has loaded (sooner on a click, a tap, or a key).
   Shown when a visitor arrives from outside the site or loads a page again (see common6.py). */
(function () {
  "use strict";
  var root = document.documentElement, box = document.getElementById("splash");
  if (!box) return;
  if (!root.classList.contains("splash-on")) { box.parentNode.removeChild(box); return; }
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var canvas = box.querySelector("canvas"), ctx = canvas.getContext("2d");
  var base = "assets/img/splash/", img = {};
  var names = ["icon", "text", "tittle"];
  var waiting = names.length;
  names.forEach(function (n) {
    var im = new Image();
    im.onload = im.onerror = function () { waiting--; };
    im.src = base + n + ".webp?v=2026.11.20";
    img[n] = im;
  });

  // The boot splash at its largest size (pixels of that size; scaled to the window below).
  var ICON = 448, TEXT_W = 470, TEXT_H = 211, TIT = 34, TIT_CX = 231.612, TIT_CY = 112.601;
  var GAP = ICON * 0.14, BAR_GAP = 46, BAR_W = ICON * 0.86, BAR_H = 10;
  var TALL = ICON + GAP + TEXT_H + BAR_GAP + BAR_H;

  var W = 0, H = 0, dpr = 1, scale = 1;
  function size() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = window.innerWidth; H = window.innerHeight;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    scale = Math.min(Math.min(W, H) * 0.30 / ICON, H * 0.62 / TALL, 0.5);
  }
  size();
  window.addEventListener("resize", size);

  function put(im, x, y, w, h) {
    if (!im || !im.complete || !im.naturalWidth) return;
    ctx.drawImage(im, x, y, w, h);
  }
  function pill(x, y, w, h) {
    var r = h / 2;
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.lineTo(x + w - r, y);
    ctx.arc(x + w - r, y + r, r, -Math.PI / 2, Math.PI / 2);
    ctx.lineTo(x + r, y + h);
    ctx.arc(x + r, y + r, r, Math.PI / 2, Math.PI * 1.5);
    ctx.closePath();
    ctx.fill();
  }

  var t0 = performance.now(), loaded = document.readyState === "complete", leaving = false, raf = 0, shown = 0;
  window.addEventListener("load", function () { loaded = true; });

  function draw(now) {
    var t = now - t0;
    // While the page loads the bar goes to 85% at most; when it has loaded, to the end.
    var target = loaded && waiting <= 0 ? 1 : Math.min(0.85, t / 2600 * 0.85);
    shown = reduce ? target : shown + (target - shown) * 0.12 + 0.002;
    if (shown > target) shown = target;

    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.setTransform(dpr * scale, 0, 0, dpr * scale, dpr * W / 2, dpr * (H / 2 - TALL * scale / 2 + ICON * scale / 2));
    // the composition, with (0, 0) at the middle of the logo
    put(img.icon, -ICON / 2, -ICON / 2, ICON, ICON);
    var tx = -TEXT_W / 2, ty = ICON / 2 + GAP;
    put(img.text, tx, ty, TEXT_W, TEXT_H);
    put(img.tittle, tx + TIT_CX - TIT / 2, ty + TIT_CY - TIT / 2, TIT, TIT);
    var bx = -BAR_W / 2, by = ty + TEXT_H + BAR_GAP;
    ctx.fillStyle = "rgba(255, 255, 255, 0.16)";
    pill(bx, by, BAR_W, BAR_H);
    var fw = Math.max(BAR_H, BAR_W * shown), g = ctx.createLinearGradient(bx, 0, bx + fw, 0);
    g.addColorStop(0, "#B98CFF");
    g.addColorStop(1, "#6A2DEB");
    ctx.fillStyle = g;
    pill(bx, by, fw, BAR_H);

    if (!leaving && ((loaded && waiting <= 0 && shown >= 0.999) || t > 7000)) leave();
    raf = requestAnimationFrame(draw);
  }

  function leave() {
    if (leaving) return;
    leaving = true;
    box.classList.add("out");
    setTimeout(function () {
      cancelAnimationFrame(raf);
      root.classList.remove("splash-on");
      if (box.parentNode) box.parentNode.removeChild(box);
      window.dispatchEvent(new Event("splash-done"));
    }, reduce ? 50 : 600);
  }
  ["pointerdown", "keydown", "wheel", "touchstart"].forEach(function (e) {
    box.addEventListener(e, function () { if (loaded) leave(); }, { passive: true });
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && loaded) leave(); });
  raf = requestAnimationFrame(draw);
})();
