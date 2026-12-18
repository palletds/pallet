/* Pallet table sorting and selection.
   A column title that is a button.pallet-table__sort sorts the rows by that column. The first press sorts ascending,
   the next descending, and aria-sort on the header cell says which way the column is sorted.
   Inside .pallet-table-block, the checkbox in the header selects or clears every row, and shows the indeterminate state when only some rows are checked.
   While any row is checked, the block gets .is-selecting, which swaps the toolbar for the bulk action bar, and [data-count] shows how many rows are selected.
   A button with data-batch-cancel clears the selection. */
(function () {
  function parts(block) {
    const table = block.querySelector(".pallet-table");
    return {
      all: table && table.querySelector("thead .is-check input[type=checkbox]"),
      rows: table ? [...table.querySelectorAll("tbody .is-check input[type=checkbox]")].filter((r) => !r.closest("tr").hidden) : [],
    };
  }
  function sync(block) {
    const { all, rows } = parts(block);
    const on = rows.filter((r) => r.checked).length;
    rows.forEach((r) => r.closest("tr") && r.closest("tr").classList.toggle("is-selected", r.checked));
    if (all) { all.checked = on > 0 && on === rows.length; all.indeterminate = on > 0 && on < rows.length; }
    block.classList.toggle("is-selecting", on > 0);
    block.querySelectorAll("[data-count]").forEach((el) => { el.textContent = on === 1 ? "1 row selected" : on + " rows selected"; });
  }
  document.addEventListener("change", (e) => {
    const box = e.target;
    const block = box instanceof HTMLInputElement && box.type === "checkbox" && box.closest(".pallet-table-block");
    if (!block) return;
    const { all, rows } = parts(block);
    if (box === all) rows.forEach((r) => { r.checked = box.checked; });
    sync(block);
  });
  document.addEventListener("click", (e) => {
    const btn = e.target.closest && e.target.closest("[data-batch-cancel]");
    const block = btn && btn.closest(".pallet-table-block");
    if (!block) return;
    parts(block).rows.forEach((r) => { r.checked = false; });
    sync(block);
    const all = parts(block).all; if (all) all.focus();
  });
  function init(root) {
    root = root || document;
    const own = root.closest && root.closest(".pallet-table-block");
    if (own) sync(own);
    root.querySelectorAll(".pallet-table-block").forEach(sync);
  }
  // Parts of the page added later, such as by React or Vue, are set up as they appear.
  function watch(found) {
    if (!window.MutationObserver) return;
    new MutationObserver(function (list) {
      list.forEach(function (m) { m.addedNodes.forEach(function (n) { if (n.nodeType === 1) found(n); }); });
    }).observe(document.documentElement, { childList: true, subtree: true });
  }
  window.Pallet = window.Pallet || {};
  window.Pallet.table = { init: init, update: sync };
  function start() { init(document); watch(init); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();

(function () {
  const num = (t) => { const n = parseFloat(t.replace(/[^0-9.\-]/g, "")); return isNaN(n) ? null : n; };
  function value(row, i, numeric) {
    const cell = row.cells[i];
    // Sort by data-sort when a cell has one, and by the name in an entity cell, not its code badge.
    const entity = cell && cell.querySelector(".pallet-table__entity");
    const text = !cell ? "" : cell.dataset.sort != null ? cell.dataset.sort
      : (entity ? entity.lastChild.textContent : cell.textContent).trim();
    return numeric ? num(text) : text;
  }
  document.addEventListener("click", (e) => {
    const btn = e.target.closest && e.target.closest("button.pallet-table__sort");
    const th = btn && btn.closest("th");
    const table = th && th.closest("table");
    const body = table && table.tBodies[0];
    if (!body) return;
    const dir = th.getAttribute("aria-sort") === "ascending" ? "descending" : "ascending";
    table.querySelectorAll("thead th[aria-sort]").forEach((h) => h.setAttribute("aria-sort", "none"));
    th.setAttribute("aria-sort", dir);
    const i = th.cellIndex;
    const rows = [...body.rows].filter((r) => r.cells.length > i && !r.querySelector("[colspan]"));
    const numeric = th.classList.contains("is-number") || rows.every((r) => num(value(r, i, false)) !== null);
    const sign = dir === "ascending" ? 1 : -1;
    rows.map((r, k) => [r, value(r, i, numeric), k])
      .sort((a, b) => {
        if (a[1] === b[1]) return a[2] - b[2];
        if (a[1] === null || a[1] === "") return 1;
        if (b[1] === null || b[1] === "") return -1;
        return sign * (numeric ? a[1] - b[1] : String(a[1]).localeCompare(String(b[1]), undefined, { numeric: true }));
      })
      .forEach(([r]) => body.appendChild(r));
  });
})();
