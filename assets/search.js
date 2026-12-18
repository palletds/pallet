// Guide search: filters the sidebar list as people type.
// It matches the guide name, its group and other names people use, such as toast for Snackbar.
// Press / to jump to the search, Enter to open the first match and Escape to clear it.
(function () {
  function norm(s) { return (s || "").toLowerCase().replace(/[^a-z0-9.]+/g, " ").trim(); }

  function setup(nav) {
    var input = nav.querySelector(".nav-search__input");
    if (!input) return;
    var empty = nav.querySelector(".nav-empty");
    var groups = Array.prototype.slice.call(nav.querySelectorAll(".nav-group"));
    var links = Array.prototype.slice.call(nav.querySelectorAll(".nav-group a"));
    links.forEach(function (a) {
      a._name = norm(a.textContent);
      a._words = a._name + " " + norm(a.getAttribute("data-keywords"));
    });

    function filter() {
      var terms = norm(input.value).split(" ").filter(Boolean);
      var shown = 0;
      links.forEach(function (a) {
        var hit = terms.every(function (t) {
          return a._words.split(" ").some(function (w) { return w.indexOf(t) === 0; }) || a._name.indexOf(t) !== -1;
        });
        a.parentNode.hidden = !hit;
        if (hit) shown++;
      });
      groups.forEach(function (g) {
        g.hidden = !g.querySelector("li:not([hidden])");
      });
      if (empty) empty.hidden = shown > 0;
      nav.classList.toggle("is-searching", terms.length > 0);
    }

    // The first match, preferring a guide whose name starts with what was typed.
    function first() {
      var shown = links.filter(function (a) { return !a.parentNode.hidden; });
      var q = norm(input.value);
      return shown.filter(function (a) { return q && a._name.indexOf(q) === 0; })[0] || shown[0];
    }

    input.addEventListener("input", filter);
    input.addEventListener("keydown", function (e) {
      if (e.key === "Enter") {
        var a = first();
        if (a && input.value.trim()) { e.preventDefault(); window.location.href = a.href; }
      } else if (e.key === "Escape" && input.value) {
        e.preventDefault(); e.stopPropagation();
        input.value = ""; filter();
      } else if (e.key === "ArrowDown") {
        var b = first();
        if (b) { e.preventDefault(); b.focus(); }
      }
    });
  }

  Array.prototype.forEach.call(document.querySelectorAll(".sidebar"), setup);

  // Press / anywhere outside a text box to jump to the search in the visible sidebar.
  document.addEventListener("keydown", function (e) {
    if (e.key !== "/" || e.metaKey || e.ctrlKey || e.altKey) return;
    var t = e.target;
    if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
    var inputs = Array.prototype.slice.call(document.querySelectorAll(".nav-search__input"));
    var visible = inputs.filter(function (i) { return i.offsetParent !== null; })[0];
    if (visible) { e.preventDefault(); visible.focus(); visible.select(); }
  });
})();
