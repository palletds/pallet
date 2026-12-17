/* Pallet tabs.
   In every [role="tablist"], the arrow keys move to the next or previous tab and select it, and Home and End jump to the first and last tab.
   Only the selected tab is in the Tab order. If a tab has aria-controls, its panel is shown and the others are hidden. */
(function () {
  function tabsOf(list) { return [...list.querySelectorAll('[role="tab"]')].filter((t) => !t.disabled && t.getAttribute("aria-disabled") !== "true"); }
  function select(list, tab) {
    list.querySelectorAll('[role="tab"]').forEach((t) => {
      const on = t === tab;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      const panel = t.getAttribute("aria-controls") && document.getElementById(t.getAttribute("aria-controls"));
      if (panel) panel.hidden = !on;
    });
  }
  document.addEventListener("keydown", (e) => {
    const tab = e.target.closest && e.target.closest('[role="tab"]');
    const list = tab && tab.closest('[role="tablist"]');
    if (!list) return;
    const all = tabsOf(list);
    let i = all.indexOf(tab);
    if (e.key === "ArrowRight") i = (i + 1) % all.length;
    else if (e.key === "ArrowLeft") i = (i - 1 + all.length) % all.length;
    else if (e.key === "Home") i = 0;
    else if (e.key === "End") i = all.length - 1;
    else return;
    e.preventDefault();
    select(list, all[i]);
    all[i].focus();
  });
  document.addEventListener("click", (e) => {
    const tab = e.target.closest && e.target.closest('[role="tab"]');
    const list = tab && tab.closest('[role="tablist"]');
    if (list && !tab.disabled && tab.getAttribute("aria-disabled") !== "true") select(list, tab);
  });
  function init() {
    document.querySelectorAll('[role="tablist"]').forEach((list) => {
      const tabs = [...list.querySelectorAll('[role="tab"]')];
      const sel = tabs.find((t) => t.getAttribute("aria-selected") === "true") || tabs[0];
      tabs.forEach((t) => { t.tabIndex = t === sel ? 0 : -1; });
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
