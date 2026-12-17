// Scales each live Waybill screen (1440 by 960) to fit its frame.
// .screen-frame shows the whole screen. .crop shows one part of it, set by --x, --y, --w and --h.
(function () {
  var frames = document.querySelectorAll(".screen-frame, .crop");
  function fit() {
    frames.forEach(function (f) {
      if (f.classList.contains("crop")) {
        f.style.setProperty("--k", f.clientWidth / parseFloat(getComputedStyle(f).getPropertyValue("--w")));
      } else {
        f.style.setProperty("--s", f.clientWidth / 1440);
      }
    });
  }
  fit();
  if ("ResizeObserver" in window) { var ro = new ResizeObserver(fit); frames.forEach(function (f) { ro.observe(f); }); }
  else window.addEventListener("resize", fit);
})();
