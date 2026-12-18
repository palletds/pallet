/* Pallet dropdown.
   Put a native <select> inside <div class="pallet-dropdown"><div class="pallet-field">…</div></div>.
   This script hides the select and draws Pallet's own field and menu in its place, so the open list
   looks the same on every system. The select stays in the page and in sync, so forms still get the value.
   The menu opens under the field. When there isn't room for it there, before the edge of the window or of a box
   that clips its content (such as a table or a scrolling panel), and there is more room above, it opens above.
   Keyboard follows the select-only combobox pattern: focus stays on the field, and the option in focus
   is shown with a blue border. */
(function () {
  var count = 0;

  function enhance(wrap) {
    var select = wrap.querySelector("select");
    var field = select && select.closest(".pallet-field");
    if (!select || !field || wrap.dataset.ready) return;
    wrap.dataset.ready = "1";
    var uid = "pallet-dd-" + (++count);

    // Options people can pick. A disabled option with an empty value is the prompt.
    var prompt = null;
    var opts = [];
    Array.prototype.forEach.call(select.options, function (o) {
      if (o.disabled && o.value === "") prompt = o.textContent;
      else opts.push(o);
    });

    // Field: a focusable element with the combobox role, built from the existing field.
    var trigger = document.createElement("div");
    trigger.className = field.className.replace(/\bis-(focus|prompt)\b/g, "").trim() + " pallet-dropdown__trigger";
    trigger.setAttribute("role", "combobox");
    trigger.setAttribute("tabindex", select.disabled ? "-1" : "0");
    trigger.setAttribute("aria-haspopup", "listbox");
    trigger.setAttribute("aria-expanded", "false");
    trigger.setAttribute("aria-controls", uid + "-list");
    if (select.disabled) trigger.setAttribute("aria-disabled", "true");
    var label = select.id && document.querySelector('label[for="' + select.id + '"]');
    var valueEl = document.createElement("span");
    valueEl.className = "pallet-dropdown__value";
    valueEl.id = uid + "-value";
    if (label) {
      if (!label.id) label.id = uid + "-label";
      trigger.setAttribute("aria-labelledby", label.id + " " + valueEl.id);
      label.addEventListener("click", function (e) { e.preventDefault(); trigger.focus(); });
    } else if (select.getAttribute("aria-label")) {
      trigger.setAttribute("aria-label", select.getAttribute("aria-label"));
    }
    var arrow = document.createElement("span");
    arrow.className = "pallet-icon";
    arrow.setAttribute("aria-hidden", "true");
    arrow.textContent = "keyboard_arrow_down";
    trigger.appendChild(valueEl);
    trigger.appendChild(arrow);

    // Menu
    var list = document.createElement("ul");
    list.className = "pallet-menu pallet-dropdown__menu";
    list.id = uid + "-list";
    list.setAttribute("role", "listbox");
    list.setAttribute("tabindex", "-1");
    if (label) list.setAttribute("aria-labelledby", label.id);
    else if (select.getAttribute("aria-label")) list.setAttribute("aria-label", select.getAttribute("aria-label"));
    list.hidden = true;
    var items = opts.map(function (o, i) {
      var li = document.createElement("li");
      li.className = "pallet-menu__item";
      li.id = uid + "-opt-" + i;
      li.setAttribute("role", "option");
      li.textContent = o.textContent;
      if (o.disabled) li.setAttribute("aria-disabled", "true");
      li.addEventListener("mousedown", function (e) { e.preventDefault(); });
      li.addEventListener("click", function () { if (!o.disabled) { choose(i); close(); } });
      list.appendChild(li);
      return li;
    });

    field.hidden = true;
    select.setAttribute("tabindex", "-1");
    select.setAttribute("aria-hidden", "true");
    wrap.appendChild(trigger);
    wrap.appendChild(list);

    var active = -1;
    var byKeyboard = false; // the focus border on an option shows only when people use the keyboard

    function chosenIndex() {
      for (var i = 0; i < opts.length; i++) if (opts[i].selected && !(prompt !== null && select.value === "" && opts[i].value === "")) return i;
      return -1;
    }
    function render() {
      var c = chosenIndex();
      var showPrompt = c === -1 || (prompt !== null && select.selectedIndex >= 0 && select.options[select.selectedIndex].disabled);
      valueEl.textContent = showPrompt ? (prompt || "") : opts[c].textContent;
      trigger.classList.toggle("is-prompt", showPrompt);
      items.forEach(function (li, i) { li.setAttribute("aria-selected", (!showPrompt && i === c) ? "true" : "false"); });
    }
    function setActive(i) {
      if (active >= 0) items[active].classList.remove("is-focus");
      active = i;
      if (i < 0) { trigger.removeAttribute("aria-activedescendant"); return; }
      if (byKeyboard) items[i].classList.add("is-focus");
      trigger.setAttribute("aria-activedescendant", items[i].id);
      var top = items[i].offsetTop, bottom = top + items[i].offsetHeight;
      if (top < list.scrollTop) list.scrollTop = top;
      else if (bottom > list.scrollTop + list.clientHeight) list.scrollTop = bottom - list.clientHeight;
    }
    function step(from, dir) {
      var i = from;
      for (var n = 0; n < items.length; n++) {
        i += dir;
        if (i < 0 || i >= items.length) return from;
        if (!opts[i].disabled) return i;
      }
      return from;
    }
    function edge(first) {
      var i = first ? -1 : items.length;
      return step(i, first ? 1 : -1);
    }
    function isOpen() { return trigger.getAttribute("aria-expanded") === "true"; }
    // Open above the field when the menu doesn't fit below it and there is more room above.
    function place() {
      list.classList.remove("is-up");
      var r = trigger.getBoundingClientRect();
      var lo = window.innerHeight, hi = 0;
      for (var p = wrap.parentElement; p && p !== document.body && p !== document.documentElement; p = p.parentElement) {
        var cs = getComputedStyle(p);
        if (/hidden|auto|scroll|clip/.test(cs.overflowY)) { var pr = p.getBoundingClientRect(); lo = Math.min(lo, pr.bottom); hi = Math.max(hi, pr.top); }
      }
      var need = list.getBoundingClientRect().height + 4;
      var below = lo - r.bottom, above = r.top - hi;
      if (below < need && above > below) list.classList.add("is-up");
    }
    function open(at) {
      if (select.disabled || isOpen()) return;
      list.hidden = false;
      place();
      trigger.setAttribute("aria-expanded", "true");
      trigger.classList.add("is-open");
      arrow.textContent = "keyboard_arrow_up";
      var c = chosenIndex();
      setActive(at != null ? at : (c >= 0 ? c : edge(true)));
    }
    function close() {
      if (!isOpen()) return;
      list.hidden = true;
      trigger.setAttribute("aria-expanded", "false");
      trigger.classList.remove("is-open");
      arrow.textContent = "keyboard_arrow_down";
      setActive(-1);
    }
    function choose(i) {
      if (i < 0 || opts[i].disabled) return;
      if (select.selectedIndex !== opts[i].index) {
        select.selectedIndex = opts[i].index;
        select.dispatchEvent(new Event("change", { bubbles: true }));
      }
      render();
    }

    // Typing a letter jumps to the next option that starts with what was typed.
    var typed = "", typedAt = 0;
    function typeAhead(ch) {
      var now = Date.now();
      typed = (now - typedAt > 600 ? "" : typed) + ch.toLowerCase();
      typedAt = now;
      var start = active >= 0 ? active : chosenIndex();
      var offset = typed.length > 1 ? 0 : 1;
      for (var n = 0; n < items.length; n++) {
        var i = ((start + offset + n) % items.length + items.length) % items.length;
        if (!opts[i].disabled && opts[i].textContent.toLowerCase().indexOf(typed) === 0) return i;
      }
      return -1;
    }

    trigger.addEventListener("click", function () { byKeyboard = false; isOpen() ? close() : open(); });
    trigger.addEventListener("blur", function () { if (isOpen()) close(); });
    trigger.addEventListener("keydown", function (e) {
      if (select.disabled) return;
      if (e.key !== "Tab") byKeyboard = true;
      var k = e.key;
      if (!isOpen()) {
        if (k === "ArrowDown" || k === "ArrowUp" || k === "Enter" || k === " ") { e.preventDefault(); open(k === "ArrowUp" ? (chosenIndex() >= 0 ? chosenIndex() : edge(false)) : null); }
        else if (k === "Home") { e.preventDefault(); open(edge(true)); }
        else if (k === "End") { e.preventDefault(); open(edge(false)); }
        else if (k.length === 1 && !e.ctrlKey && !e.metaKey && !e.altKey) { var t = typeAhead(k); if (t >= 0) { open(t); } }
        return;
      }
      if (k === "ArrowDown") { e.preventDefault(); if (e.altKey) return; setActive(step(active, 1)); }
      else if (k === "ArrowUp") { e.preventDefault(); if (e.altKey) { choose(active); close(); return; } setActive(step(active, -1)); }
      else if (k === "Home") { e.preventDefault(); setActive(edge(true)); }
      else if (k === "End") { e.preventDefault(); setActive(edge(false)); }
      else if (k === "PageDown") { e.preventDefault(); var d = active; for (var a = 0; a < 10; a++) d = step(d, 1); setActive(d); }
      else if (k === "PageUp") { e.preventDefault(); var u = active; for (var b = 0; b < 10; b++) u = step(u, -1); setActive(u); }
      else if (k === "Enter" || k === " ") { e.preventDefault(); choose(active); close(); }
      else if (k === "Escape") { e.preventDefault(); close(); }
      else if (k === "Tab") { choose(active); close(); }
      else if (k.length === 1 && !e.ctrlKey && !e.metaKey && !e.altKey) { var j = typeAhead(k); if (j >= 0) setActive(j); }
    });
    function outside(e) { if (isOpen() && !wrap.contains(e.target)) close(); }
    document.addEventListener("mousedown", outside);
    select.addEventListener("change", render);

    // What update() needs: the options this menu was built from, a way to redraw the value, and a way to undo the setup.
    wrap._pallet = {
      signature: signature(select),
      render: render,
      destroy: function () {
        document.removeEventListener("mousedown", outside);
        select.removeEventListener("change", render);
        trigger.remove(); list.remove();
        field.hidden = false;
        select.removeAttribute("tabindex"); select.removeAttribute("aria-hidden");
        delete wrap.dataset.ready; delete wrap._pallet;
      }
    };
    render();
  }

  function signature(select) {
    return Array.prototype.map.call(select.options, function (o) { return o.value + "|" + o.textContent + "|" + o.disabled; }).join("\n");
  }
  // Call after code changes the select's value or options. New options rebuild the menu; a new value redraws the field.
  function update(wrap) {
    wrap = wrap && (wrap.closest ? wrap.closest(".pallet-dropdown") : null);
    if (!wrap) return;
    var state = wrap._pallet, select = wrap.querySelector("select");
    if (!state || !select) { enhance(wrap); return; }
    if (state.signature !== signature(select)) { state.destroy(); enhance(wrap); }
    else state.render();
  }
  function init(root) {
    root = root || document;
    if (root.matches && root.matches(".pallet-dropdown")) enhance(root);
    root.querySelectorAll(".pallet-dropdown").forEach(enhance);
  }
  // Parts of the page added later, such as by React or Vue, are set up as they appear.
  function watch(found) {
    if (!window.MutationObserver) return;
    new MutationObserver(function (list) {
      list.forEach(function (m) { m.addedNodes.forEach(function (n) { if (n.nodeType === 1) found(n); }); });
    }).observe(document.documentElement, { childList: true, subtree: true });
  }
  window.Pallet = window.Pallet || {};
  window.Pallet.dropdown = { init: init, update: update };
  function start() {
    init(document);
    watch(function (n) {
      // An option added to a select that is already set up rebuilds its menu. Anything else is checked for new dropdowns.
      if (n.tagName === "OPTION" || n.tagName === "OPTGROUP") { update(n); return; }
      init(n);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();

/* Multiselect menus: keep each option's selected state in step with its checkbox. */
document.addEventListener("change", (e) => {
  const box = e.target;
  if (!(box instanceof HTMLInputElement) || box.type !== "checkbox") return;
  const item = box.closest('.pallet-menu[aria-multiselectable="true"] .pallet-menu__item');
  if (item) item.setAttribute("aria-selected", box.checked ? "true" : "false");
});
