/* choutes.com: the video on the home page.
   It starts by itself and plays once; it cannot be paused. It starts with sound when the browser
   allows it; otherwise it starts without sound and the sound comes on with the first click, tap,
   or key anywhere on the page. When it has played to the end, its section fades out and folds
   away, and the page closes up. Loading the page again shows the video again. */
(function () {
  "use strict";
  var video = document.getElementById("promo-video");
  if (!video) return;
  var section = video.closest(".promo") || video.parentNode;
  var gone = false;
  video.loop = false;
  video.removeAttribute("loop");

  function play(sound) {
    video.muted = !sound;
    if (sound) video.volume = 1;
    try {
      var p = video.play();
      if (p && p.then) return p.then(function () { return true; }, function (e) {
        if (e && e.name === "AbortError") return new Promise(function (r) { setTimeout(function () { play(sound).then(r); }, 200); });
        return false;
      });
    } catch (e) { return Promise.resolve(false); }
    return Promise.resolve(!video.paused);
  }

  function start() {
    play(true).then(function (ok) {
      if (ok) { done(); return; }
      play(false);           // without sound until the first click, tap, or key
    });
  }

  function soundOn() {
    if (gone) { done(); return; }
    if (!video.muted) { done(); return; }
    play(true).then(function (ok) { if (ok) done(); else play(false); });
  }

  var events = ["pointerdown", "touchend", "keydown", "click"];
  function done() { events.forEach(function (e) { document.removeEventListener(e, soundOn, true); }); }
  events.forEach(function (e) { document.addEventListener(e, soundOn, true); });

  // After the end: fade out, then fold the section away.
  function leave() {
    if (gone) return;
    gone = true;
    done();
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    // The section folds to the space of its top padding, so the next section keeps its distance
    // to the top of the page.
    var keep = parseFloat(getComputedStyle(section).paddingTop) || 0;
    section.style.height = section.offsetHeight + "px";
    section.classList.add("promo-leaving");
    setTimeout(function () {
      section.classList.add("promo-folding");
      void section.offsetHeight;
      section.style.height = keep + "px";
      setTimeout(function () {
        var inner = section.firstElementChild;
        if (inner) inner.hidden = true;
        try { video.removeAttribute("src"); video.load(); } catch (e) {}
      }, reduce ? 50 : 800);
    }, reduce ? 50 : 650);
  }

  video.addEventListener("ended", leave);
  // A video that cannot be loaded at all leaves quietly too.
  video.addEventListener("error", function () { setTimeout(leave, 1500); });
  // It cannot be paused: play again whenever something stops it before the end.
  video.addEventListener("pause", function () {
    if (!gone && !video.ended) setTimeout(function () { if (!video.ended) play(!video.muted); }, 50);
  });
  video.addEventListener("contextmenu", function (e) { e.preventDefault(); });
  document.addEventListener("visibilitychange", function () {
    if (!document.hidden && !gone && video.paused && !video.ended) play(!video.muted);
  });

  start();
})();
