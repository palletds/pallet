/* Pallet menu button.
   A button with aria-haspopup="menu" and aria-controls opens the .pallet-menu with that id.
   Arrow keys move between items, Enter or Space picks one, and Escape or a click outside closes the menu
   and returns focus to the button. Picking a menuitemradio checks it and, if the button has a
   [data-menu-value] element, shows its text there. */
(function () {
  const itemsOf = (menu) => [...menu.querySelectorAll('[role^="menuitem"]:not([aria-disabled="true"])')];
  function open(btn, focusLast) {
    const menu = document.getElementById(btn.getAttribute("aria-controls"));
    if (!menu) return;
    closeAll(btn);
    menu.hidden = false;
    btn.setAttribute("aria-expanded", "true");
    const items = itemsOf(menu);
    const checked = items.find((i) => i.getAttribute("aria-checked") === "true");
    const target = focusLast ? items[items.length - 1] : checked || items[0];
    if (target) target.focus();
  }
  function close(btn, refocus) {
    const menu = document.getElementById(btn.getAttribute("aria-controls"));
    if (menu) menu.hidden = true;
    btn.setAttribute("aria-expanded", "false");
    if (refocus) btn.focus();
  }
  function closeAll(except) {
    document.querySelectorAll('[aria-haspopup="menu"][aria-expanded="true"]').forEach((b) => { if (b !== except) close(b, false); });
  }
  function pick(item) {
    const menu = item.closest(".pallet-menu");
    const btn = menu && document.querySelector('[aria-controls="' + menu.id + '"]');
    if (item.getAttribute("role") === "menuitemradio") {
      menu.querySelectorAll('[role="menuitemradio"]').forEach((i) => i.setAttribute("aria-checked", String(i === item)));
      const out = btn && btn.querySelector("[data-menu-value]");
      if (out) out.textContent = item.textContent.trim();
    }
    if (btn) close(btn, true);
  }
  document.addEventListener("click", (e) => {
    const btn = e.target.closest('[aria-haspopup="menu"][aria-controls]');
    if (btn) { btn.getAttribute("aria-expanded") === "true" ? close(btn, false) : open(btn); return; }
    const item = e.target.closest('.pallet-menu [role^="menuitem"]');
    if (item && item.getAttribute("aria-disabled") !== "true") { pick(item); return; }
    if (!e.target.closest(".pallet-menu")) closeAll(null);
  });
  document.addEventListener("keydown", (e) => {
    const btn = e.target.closest && e.target.closest('[aria-haspopup="menu"][aria-controls]');
    if (btn && (e.key === "ArrowDown" || e.key === "ArrowUp")) { e.preventDefault(); open(btn, e.key === "ArrowUp"); return; }
    const item = e.target.closest && e.target.closest('.pallet-menu [role^="menuitem"]');
    if (!item) return;
    const menu = item.closest(".pallet-menu");
    const owner = document.querySelector('[aria-controls="' + menu.id + '"]');
    const items = itemsOf(menu);
    const i = items.indexOf(item);
    if (e.key === "ArrowDown") { e.preventDefault(); items[(i + 1) % items.length].focus(); }
    else if (e.key === "ArrowUp") { e.preventDefault(); items[(i - 1 + items.length) % items.length].focus(); }
    else if (e.key === "Home") { e.preventDefault(); items[0].focus(); }
    else if (e.key === "End") { e.preventDefault(); items[items.length - 1].focus(); }
    else if ((e.key === "Enter" || e.key === " ") && item.tagName === "A") { if (e.key === " ") { e.preventDefault(); item.click(); } }
    else if (e.key === "Enter" || e.key === " ") { e.preventDefault(); pick(item); }
    else if (e.key === "Escape" || e.key === "Tab") { if (e.key === "Escape") e.preventDefault(); if (owner) close(owner, e.key === "Escape"); }
  });
})();
