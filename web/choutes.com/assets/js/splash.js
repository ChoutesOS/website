/* The loading screen of the Choutes Project websites: the boot splash of Choutes Project, drawn the
   same way as at a real start (same pictures, same tables, 50 frames a second), on frosted glass:
   the dots of the "C" light up one after another and back, and the dot of the "j" drops, becomes the
   stick figure, climbs the "j", becomes the dot again, and sparkles. The screen leaves when the page
   has loaded and the stick figure is done (sooner on a click, a tap, or a key).
   Shown when a visitor arrives from outside the site or loads a page again (see common6.py). */
(function () {
  "use strict";
  var root = document.documentElement, box = document.getElementById("splash");
  if (!box) return;
  if (!root.classList.contains("splash-on")) { box.parentNode.removeChild(box); return; }
var A = {"seqY":[198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.39,199.0,200.02,201.45,203.28,205.52,208.17,211.22,214.68,218.55,222.82,227.51,232.6,238.09,244.0,250.31,257.03,264.15,271.69,279.63,287.98,296.73,305.89,315.46,325.44,335.82,346.61,357.81,357.81,357.81,357.81,357.81,357.81,352.87,348.45,344.55,341.17,338.31,335.97,334.15,332.85,332.07,331.81,332.07,332.85,334.15,335.97,338.31,341.17,344.55,348.45,352.87,357.81,357.81,357.81,357.81,357.81,354.97,352.6,350.71,349.29,348.34,347.87,347.87,348.34,349.29,350.71,352.6,354.97,357.81,357.81,357.81,357.81,357.81,357.81,357.81,357.81,357.81,357.81,351.29,345.2,339.52,334.27,329.43,325.02,321.03,317.45,314.3,311.57,309.25,307.36,305.89,304.84,304.21,304.0,304.0,304.0,304.0,304.0,304.0,304.0,304.0,304.0,304.0,304.0,303.39,302.75,302.06,301.34,300.59,299.8,298.98,298.12,297.23,296.31,295.36,294.38,293.37,292.33,291.26,290.17,289.06,287.92,286.75,285.57,284.36,283.13,281.88,280.61,279.33,278.02,276.7,275.37,274.01,272.65,271.27,269.88,268.48,267.07,265.65,264.21,262.78,261.33,259.88,258.43,256.96,255.5,254.03,252.56,251.09,249.63,248.16,246.69,245.23,243.76,242.31,240.86,239.41,237.97,236.54,235.12,233.71,232.31,230.92,229.54,228.18,226.82,225.49,224.17,222.86,221.58,220.31,219.06,217.83,216.62,215.44,214.27,213.13,212.02,210.93,209.86,208.82,207.81,206.83,205.88,204.96,204.07,203.22,202.39,201.6,200.85,200.13,199.44,198.8,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19,198.19],"seqPose":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,2,2,2,2,2,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,5,5,5,5,5,5,5,5,5,5,5,5,7,7,7,7,7,7,7,7,7,7,7,7,6,6,6,6,6,6,6,6,6,6,6,6,7,7,7,7,7,7,7,7,7,7,7,7,5,5,5,5,5,5,5,5,5,5,5,5,7,7,7,7,7,7,7,7,7,7,7,7,6,6,6,6,6,6,6,6,6,6,6,6,7,7,7,7,7,7,5,5,5,5,5,5,5,5,8,8,8,8,8,8,9,9,9,9,9,0,0,0],"starLv":[-1,1,1,2,2,3,3,4,4,4,5,5,5,5,5,5,5,4,4,4,3,3,2,2,1,1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,0,1,1,1,2,2,2,2,3,3,3,3,3,3,3,3,3,2,2,2,2,1,1,1,0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,0,1,1,1,2,2,2,2,3,3,3,3,3,3,3,3,3,2,2,2,2,1,1,1,0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,0,1,1,1,2,2,2,2,3,3,3,3,3,3,3,3,3,2,2,2,2,1,1,1,0,-1,-1,-1,-1],"starOp":[0.0,0.181,0.359,0.532,0.697,0.852,0.995,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,0.995,0.852,0.697,0.532,0.359,0.181,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.181,0.359,0.532,0.697,0.852,0.995,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,0.995,0.852,0.697,0.532,0.359,0.181,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.181,0.359,0.532,0.697,0.852,0.995,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,0.995,0.852,0.697,0.532,0.359,0.181,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.181,0.359,0.532,0.697,0.852,0.995,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,0.995,0.852,0.697,0.532,0.359,0.181,0.0,0.0,0.0,0.0],"haloLv":[-1,-1,0,0,1,1,1,1,1,1,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,2,2,2,2,2,2,1,1,1,1,1,1,0,0,-1,-1],"haloOp":[0.0,0.0,0.099,0.148,0.197,0.245,0.292,0.339,0.384,0.428,0.471,0.513,0.553,0.591,0.628,0.662,0.695,0.725,0.753,0.779,0.803,0.824,0.843,0.859,0.872,0.883,0.891,0.897,0.9,0.9,0.897,0.891,0.883,0.872,0.859,0.843,0.824,0.803,0.779,0.753,0.725,0.695,0.662,0.628,0.591,0.553,0.513,0.471,0.428,0.384,0.339,0.292,0.245,0.197,0.148,0.099,0.0,0.0],"fx":[0.1832,0.1368,0.08591,0.03204,-0.02319,-0.07814,-0.13115,-0.18064,-0.22513,-0.26329,-0.29397,-0.31627,-0.32951,-0.33329,-0.32751,-0.31233,-0.28821,-0.25587,-0.21629,-0.17063,-0.12028,-0.06673,-0.01159,0.0435,0.09687,0.14695,0.19222],"fy":[0.23832,0.26844,0.29012,0.30271,0.30582,0.29937,0.28355,0.25883,0.22595,0.1859,0.13987,0.08924,0.03553,-0.01966,-0.07468,-0.12788,-0.17767,-0.22255,-0.26119,-0.29244,-0.31534,-0.32923,-0.33368,-0.32857,-0.31403,-0.29052,-0.25873]};
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var canvas = box.querySelector("canvas"), ctx = canvas.getContext("2d");
  var base = "assets/img/splash/", img = {};
  var names = ["icon", "text", "tittle", "dot-dim", "dot-lit", "dot-head"];
  for (var p = 0; p < 10; p++) names.push("pose-" + p);
  for (var h = 0; h < 4; h++) names.push("halo-" + h);
  for (var s = 0; s < 6; s++) names.push("star-" + s);
  var waiting = names.length;
  names.forEach(function (n) {
    var im = new Image();
    im.onload = im.onerror = function () { waiting--; };
    im.src = base + n + ".webp?v=2026.11.19-1";
    img[n] = im;
  });

  // The boot splash at its largest size (pixels of that size; scaled to the window below).
  var ICON = 448, TEXT_W = 470, TEXT_H = 211, DOT = 16, TIT = 34, TIT_CX = 231.612, TIT_CY = 112.601;
  var PXU = 0.77024, POSE_AX = 23, POSE_AY = 16.405, POSE_W = 46, POSE_H = 80, STAR = 66, HALO = 58;
  var STAR_OX = [0, 32, -30, 24], STAR_OY = [0, -20, 18, 26];
  var DOTS = 27, CYCLE = 2 * (DOTS * 2 + 10), AF = 231, SP = 58, START = 10, SPEED = 1.35;
  var TOTAL = AF + SP;

  function anim_pos(t) {
    var c = t % CYCLE, up = DOTS * 2;
    if (c < up) return Math.floor(c / 2) + 1;
    if (c < up + 10) return DOTS;
    if (c < up + 10 + DOTS * 2) return DOTS - Math.floor((c - up - 10) / 2);
    return 1;
  }

  var W = 0, H = 0, dpr = 1, scale = 1;
  function size() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = window.innerWidth; H = window.innerHeight;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    var tall = ICON + ICON * 0.14 + TEXT_H;
    scale = Math.min(Math.min(W, H) * 0.30 / ICON, H * 0.62 / tall, 0.5);
  }
  size();
  window.addEventListener("resize", size);

  function put(im, x, y, w, h, alpha) {
    if (!im || !im.complete || !im.naturalWidth) return;
    ctx.globalAlpha = alpha == null ? 1 : alpha;
    ctx.drawImage(im, x, y, w, h);
  }

  var t0 = performance.now(), loaded = document.readyState === "complete", leaving = false, raf = 0;
  window.addEventListener("load", function () { loaded = true; });

  function draw(now) {
    var frame = Math.floor((now - t0) / 20);        // 50 frames a second, like the boot splash
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    var tall = ICON + ICON * 0.14 + TEXT_H;
    ctx.setTransform(dpr * scale, 0, 0, dpr * scale, dpr * W / 2, dpr * (H / 2 - tall * scale / 2 + ICON * scale / 2));
    // the composition, with (0, 0) at the middle of the logo
    put(img.icon, -ICON / 2, -ICON / 2, ICON, ICON);
    var pos = reduce ? DOTS : anim_pos(frame);
    for (var j = 0; j < DOTS; j++) {
      var d = j < pos - 1 ? img["dot-lit"] : (j === pos - 1 ? img["dot-head"] : img["dot-dim"]);
      put(d, A.fx[j] * ICON - DOT / 2, A.fy[j] * ICON - DOT / 2, DOT, DOT);
    }
    var tx = -TEXT_W / 2, ty = ICON / 2 + ICON * 0.14;
    put(img.text, tx, ty, TEXT_W, TEXT_H);

    var k = reduce ? TOTAL : Math.floor((frame - START) * SPEED);
    if (k < 0 || k >= TOTAL) {
      put(img.tittle, tx + TIT_CX - TIT / 2, ty + TIT_CY - TIT / 2, TIT, TIT);
    } else if (k < AF) {
      put(img["pose-" + A.seqPose[k]], tx + 300.702 * PXU - POSE_AX, ty + (A.seqY[k] - 52) * PXU - POSE_AY, POSE_W, POSE_H);
    } else {
      put(img.tittle, tx + TIT_CX - TIT / 2, ty + TIT_CY - TIT / 2, TIT, TIT);
      var f = k - AF, dcx = tx + 300.702 * PXU, dcy = ty + (198.19 - 52) * PXU;
      if (A.haloLv[f] >= 0) put(img["halo-" + A.haloLv[f]], dcx - HALO / 2, dcy - HALO / 2, HALO, HALO, A.haloOp[f]);
      for (var s2 = 0; s2 < 4; s2++) {
        var lv = A.starLv[s2 * SP + f];
        if (lv >= 0) put(img["star-" + lv], dcx + STAR_OX[s2] * PXU - STAR / 2, dcy + STAR_OY[s2] * PXU - STAR / 2, STAR, STAR, A.starOp[s2 * SP + f]);
      }
    }
    ctx.globalAlpha = 1;
    if (!leaving && loaded && waiting <= 0 && (k >= TOTAL || now - t0 > 7000)) leave();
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
