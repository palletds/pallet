/* Waybill screen viewer.
   When a screen is opened on its own, this adds a bar at the bottom with a link back to Pallet, a menu of every
   screen, previous and next buttons, and the device toggle. Screens shown inside the Pallet site as thumbnails
   don't get the bar. Buttons and radios with data-go open another screen, so the demo can be clicked through. */
(function () {
  var SCREENS = [
    ["sign-in", "Sign in"], ["create-account", "Create account"], ["carriers", "Carriers"],
    ["carriers-deactivate", "Deactivate carriers"], ["serviceability", "Serviceability"],
    ["sites", "Sites and warehouses"], ["sites-added", "Site added"], ["sites-add", "Add a site"]
  ];
  // Thumbnails on the Pallet site load the screen with #embed in its address.
  var embedded = location.hash === "#embed";
  try { embedded = embedded || !!(window.frameElement && window.frameElement.closest(".screen-frame, .crop")); } catch (e) { /* another origin */ }

  document.addEventListener("click", function (e) {
    var go = e.target.closest && e.target.closest("[data-go]");
    if (go && !embedded) location.href = go.getAttribute("data-go");
  });
  document.addEventListener("change", function (e) {
    var go = e.target.getAttribute && e.target.getAttribute("data-go");
    if (go && !embedded) location.href = go;
  });
  // Tabs with data-filter show only the table rows whose data-group matches. tabs.js selects the tab first.
  function filter() {
    document.querySelectorAll('[role="tablist"]').forEach(function (list) {
      var tab = list.querySelector('[role="tab"][aria-selected="true"][data-filter]');
      if (!tab) return;
      var f = tab.getAttribute("data-filter");
      var block = list.parentElement.querySelector(".pallet-table-block, .pallet-table");
      if (!block) return;
      block.querySelectorAll("tbody tr[data-group]").forEach(function (r) {
        var show = f === "all" || r.getAttribute("data-group") === f;
        r.hidden = !show;
        if (!show) { var box = r.querySelector('input[type="checkbox"]'); if (box && box.checked) { box.checked = false; box.dispatchEvent(new Event("change", { bubbles: true })); } }
      });
    });
  }
  document.addEventListener("click", function (e) { if (e.target.closest && e.target.closest('[role="tab"][data-filter]')) setTimeout(filter); });
  document.addEventListener("keydown", function (e) { if (e.target.closest && e.target.closest('[role="tab"][data-filter]')) setTimeout(filter); });

  if (embedded) return;

  // Centre the 1440 by 960 artboard and scale it down to fit the window, leaving room for the bar.
  document.documentElement.classList.add("wb-standalone");
  var fit = function () {
    var s = Math.min(1, (window.innerWidth - 64) / 1442, (window.innerHeight - 208) / 962);
    document.documentElement.style.setProperty("--wb-fit", Math.max(0.3, s).toFixed(3));
  };
  fit();
  window.addEventListener("resize", fit);

  var slug = location.pathname.split("/").pop().replace(/\.html$/, "");
  var i = SCREENS.findIndex(function (s) { return s[0] === slug; });
  if (i < 0) return;
  var prev = SCREENS[(i - 1 + SCREENS.length) % SCREENS.length], next = SCREENS[(i + 1) % SCREENS.length];
  var icon = function (n) { return '<span class="pallet-icon" aria-hidden="true">' + n + "</span>"; };
  var items = SCREENS.map(function (s, k) {
    return '<li role="none"><a class="pallet-menu__item" role="menuitemradio" aria-checked="' + (k === i) + '" tabindex="-1" href="' + s[0] + '.html">' + s[1] + "</a></li>";
  }).join("");
  var device = function (val, ic, label, on) {
    return '<label class="pallet-button-group__option"' + (on ? "" : ' title="Coming in the next release"') + '><input type="radio" name="wb-device" value="' + val + '"' + (on ? " checked" : " disabled") + ' aria-label="' + label + (on ? "" : ", coming in the next release") + '">' + icon(ic) + "</label>";
  };
  var bar = document.createElement("div");
  bar.className = "wb-viewer";
  bar.setAttribute("role", "region");
  bar.setAttribute("aria-label", "Screen viewer");
  bar.innerHTML =
    '<a class="pallet-link-button" href="../waybill.html#' + slug + '">' + icon("arrow_back") + "<span>Back to Pallet</span></a>" +
    '<span class="wb-viewer__sep" aria-hidden="true"></span>' +
    '<a class="pallet-button-icon pallet-button-icon--outlined" href="' + prev[0] + '.html" aria-label="Previous screen, ' + prev[1] + '">' + icon("chevron_left") + "</a>" +
    '<div class="wb-viewer__menu"><button type="button" class="pallet-button pallet-button--outlined" aria-haspopup="menu" aria-expanded="false" aria-controls="wb-screens"><span>' + (i + 1) + " of " + SCREENS.length + ": " + SCREENS[i][1] + "</span>" + icon("keyboard_arrow_up") + "</button>" +
    '<ul class="pallet-menu" id="wb-screens" role="menu" aria-label="Screens" hidden>' + items + "</ul></div>" +
    '<a class="pallet-button-icon pallet-button-icon--outlined" href="' + next[0] + '.html" aria-label="Next screen, ' + next[1] + '">' + icon("chevron_right") + "</a>" +
    '<span class="wb-viewer__sep" aria-hidden="true"></span>' +
    '<fieldset class="pallet-button-group pallet-button-group--icon"><legend class="pallet-visually-hidden">Device</legend>' +
    device("desktop", "desktop_windows", "Desktop", true) + device("tablet", "tablet", "Tablet", false) + device("mobile", "smartphone", "Mobile", false) + "</fieldset>" +
    '<span class="wb-viewer__note">Tablet and mobile layouts come in the next release.</span>';
  document.body.appendChild(bar);
})();
