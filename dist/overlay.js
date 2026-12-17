/* Pallet overlays: modals and drawers built on <dialog>.
   A button with data-pallet-open="dialog-id" opens that dialog, and any button inside it with data-pallet-close closes it.
   The browser keeps focus inside the dialog, closes it on Escape and puts focus back on the button that opened it.
   Give the field or button that should get focus first the autofocus attribute.
   A modal with data-dismissible, which only shows information, also closes when people click the backdrop. */
(function () {
  document.addEventListener("click", (e) => {
    const opener = e.target.closest && e.target.closest("[data-pallet-open]");
    if (opener) {
      const dlg = document.getElementById(opener.getAttribute("data-pallet-open"));
      if (dlg && typeof dlg.showModal === "function" && !dlg.open) dlg.showModal();
      return;
    }
    const closer = e.target.closest && e.target.closest("[data-pallet-close]");
    if (closer) { const dlg = closer.closest("dialog"); if (dlg) dlg.close(); return; }
    const dlg = e.target;
    if (dlg instanceof HTMLDialogElement && dlg.open && dlg.hasAttribute("data-dismissible")) {
      const r = dlg.getBoundingClientRect();
      const inside = e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom;
      if (!inside) dlg.close();
    }
  });
})();
