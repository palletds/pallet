/* Pallet button group keyboard support.
   Options are radio buttons. By default a browser selects an option as soon as the arrow keys reach it.
   In Pallet the arrow keys only move the focus ring, and Space or Enter selects the focused option.
   Tab enters the group on the selected option and leaves the group from any option. */
(function () {
  document.addEventListener("keydown", function (e) {
    var input = e.target;
    if (!(input instanceof HTMLInputElement) || input.type !== "radio") return;
    var group = input.closest(".pallet-button-group");
    if (!group) return;
    var options = Array.prototype.filter.call(group.querySelectorAll('input[type="radio"]'), function (o) { return !o.disabled; });
    var i = options.indexOf(input);
    var next = null;
    if (e.key === "ArrowRight" || e.key === "ArrowDown") next = options[(i + 1) % options.length];
    else if (e.key === "ArrowLeft" || e.key === "ArrowUp") next = options[(i - 1 + options.length) % options.length];
    else if (e.key === "Home") next = options[0];
    else if (e.key === "End") next = options[options.length - 1];
    else if (e.key === "Enter") {
      e.preventDefault();
      if (!input.checked) {
        input.checked = true;
        input.dispatchEvent(new Event("change", { bubbles: true }));
      }
      return;
    }
    if (next) {
      e.preventDefault();
      next.focus();
    }
  });
})();
