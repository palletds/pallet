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

/* Home page: on phones the Waybill screens scroll sideways. Keep the "1 of 8" count in step with the screen in view. */
(function () {
  var row = document.querySelector(".thumbs");
  var count = document.querySelector(".thumbs-count");
  if (!row || !count) return;
  var items = row.children;
  var timer;
  row.addEventListener("scroll", function () {
    clearTimeout(timer);
    timer = setTimeout(function () {
      var step = items.length > 1 ? items[1].offsetLeft - items[0].offsetLeft : row.clientWidth;
      var i = Math.min(items.length - 1, Math.round(row.scrollLeft / step));
      count.textContent = (i + 1) + " of " + items.length;
    }, 80);
  }, { passive: true });
})();
