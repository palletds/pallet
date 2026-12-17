// Highlights the section you are reading in the "On this page" menu.
// A click highlights its link straight away. While you scroll, the menu shows
// the last section whose top has passed the header, and the last section once
// the page reaches the bottom, since short end sections can't reach the top.
(function () {
  var links = Array.prototype.slice.call(document.querySelectorAll(".toc a"));
  if (!links.length) return;
  var items = links.map(function (a) {
    return { a: a, el: document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1))) };
  }).filter(function (i) { return i.el; });
  var OFFSET = 120;
  var lockUntil = 0;
  var timer = null;

  function setActive(a) {
    links.forEach(function (l) { if (l !== a) l.removeAttribute("aria-current"); });
    if (a) a.setAttribute("aria-current", "true");
  }

  function update() {
    if (Date.now() < lockUntil) return;
    var doc = document.documentElement;
    var atBottom = window.innerHeight + window.scrollY >= doc.scrollHeight - 2;
    var current = items[0];
    if (atBottom) current = items[items.length - 1];
    else items.forEach(function (i) { if (i.el.getBoundingClientRect().top - OFFSET <= 0) current = i; });
    setActive(current && current.a);
  }

  links.forEach(function (a) {
    a.addEventListener("click", function () {
      setActive(a);
      // Keep the clicked link while the page scrolls to it.
      lockUntil = Date.now() + 1000;
    });
  });

  var ticking = false;
  window.addEventListener("scroll", function () {
    if (Date.now() < lockUntil) {
      // Release the lock shortly after the scroll from the click settles.
      clearTimeout(timer);
      timer = setTimeout(function () { lockUntil = 0; }, 150);
      return;
    }
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () { ticking = false; update(); });
  }, { passive: true });

  if (location.hash) {
    var h = links.filter(function (a) { return a.getAttribute("href") === location.hash; })[0];
    if (h) { setActive(h); return; }
  }
  update();
})();
