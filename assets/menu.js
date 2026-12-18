// Mobile menu: the header button opens a full-height panel with every page link.
(function () {
  var btn = document.querySelector(".menu-toggle");
  var menu = document.getElementById("site-menu");
  if (!btn || !menu) return;
  var icon = btn.querySelector(".pallet-icon");
  function set(open) {
    menu.hidden = !open;
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    btn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    if (icon) icon.textContent = open ? "close" : "menu";
    document.body.classList.toggle("menu-open", open);
    if (open) {
      var current = menu.querySelector('[aria-current="page"]');
      if (current) current.scrollIntoView({ block: "center" });
    }
  }
  btn.addEventListener("click", function () { set(menu.hidden); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !menu.hidden) { set(false); btn.focus(); }
  });
  menu.addEventListener("click", function (e) { if (e.target.closest("a")) set(false); });
  window.addEventListener("resize", function () { if (window.innerWidth > 960 && !menu.hidden) set(false); });
})();
