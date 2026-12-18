/* Pallet checkbox tree.
   Inside .pallet-checkbox-tree, the first checkbox is the parent and the ones in .pallet-checkbox-tree__children are its children.
   Checking the parent checks every child. When only some children are checked, the parent shows the indeterminate state. */
(function () {
  function sync(tree) {
    const parent = tree.querySelector(":scope > .pallet-checkbox input[type=checkbox]");
    const kids = [...tree.querySelectorAll(":scope > .pallet-checkbox-tree__children input[type=checkbox]:not(:disabled)")];
    if (!parent || !kids.length) return;
    const on = kids.filter((k) => k.checked).length;
    parent.checked = on === kids.length;
    parent.indeterminate = on > 0 && on < kids.length;
  }
  document.addEventListener("change", (e) => {
    const box = e.target;
    if (!(box instanceof HTMLInputElement) || box.type !== "checkbox") return;
    const tree = box.closest(".pallet-checkbox-tree");
    if (!tree) return;
    const parent = tree.querySelector(":scope > .pallet-checkbox input[type=checkbox]");
    if (box === parent) {
      tree.querySelectorAll(":scope > .pallet-checkbox-tree__children input[type=checkbox]:not(:disabled)").forEach((k) => { k.checked = box.checked; });
    }
    sync(tree);
  });
  function init(root) {
    root = root || document;
    const own = root.closest && root.closest(".pallet-checkbox-tree");
    if (own) sync(own);
    root.querySelectorAll(".pallet-checkbox-tree").forEach(sync);
  }
  // Parts of the page added later, such as by React or Vue, are set up as they appear.
  function watch(found) {
    if (!window.MutationObserver) return;
    new MutationObserver(function (list) {
      list.forEach(function (m) { m.addedNodes.forEach(function (n) { if (n.nodeType === 1) found(n); }); });
    }).observe(document.documentElement, { childList: true, subtree: true });
  }
  window.Pallet = window.Pallet || {};
  window.Pallet.checkbox = { init: init, update: sync };
  function start() { init(document); watch(init); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
