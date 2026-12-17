"""Build the Waybill templates in waybill/ from Pallet's CSS. Each page matches a frame on the Patterns page in Figma.

Run from the repo root:  python3 scripts/build_templates.py
"""
from pathlib import Path

from brands import brand

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "waybill"


def icon(name):
    return f'<span class="pallet-icon" aria-hidden="true">{name}</span>'


def page(slug, title, body, extra_class=""):
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1440">
<title>{title} | Waybill, built with Pallet</title>
<link rel="icon" href="../assets/logo/pallet-logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Sans+Arabic:wght@400&family=IBM+Plex+Sans+Devanagari:wght@400&family=IBM+Plex+Sans+JP:wght@400&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20,400,0..1,0&display=block">
<link rel="stylesheet" href="../dist/tokens.css">
<link rel="stylesheet" href="../dist/typography.css">
<link rel="stylesheet" href="../dist/actions.css">
<link rel="stylesheet" href="../dist/components.css">
<script src="../dist/button-group.js" defer></script>
<script src="../dist/dropdown.js" defer></script>
<script src="../dist/tabs.js" defer></script>
<script src="../dist/table.js" defer></script>
<script src="../dist/menu.js" defer></script>
<script src="assets/viewer.js" defer></script>
<link rel="stylesheet" href="assets/waybill.css">
</head>
<body>
<div class="wb-screen {extra_class}">
{body}
</div>
</body>
</html>
"""
    (OUT / f"{slug}.html").write_text(html)


def btn(typ, label, left=None, kind="button", extra=""):
    return (f'<button type="button" class="pallet-{kind} pallet-{kind}--{typ}"{extra}>'
            f'{icon(left) if left else ""}<span>{label}</span></button>')


def ibtn(typ, name, label, disabled=False):
    dis = ' aria-disabled="true"' if disabled else ""
    return f'<button type="button" class="pallet-button-icon pallet-button-icon--{typ}" aria-label="{label}"{dis}>{icon(name)}</button>'


def field(placeholder="", value="", left=None, right=None, typ="text", width=None, label=None, hint=None, aside="", name=""):
    style = f' style="width:{width}px"' if width else ""
    inner = (icon(left) if left else "")
    inner += f'<input type="{typ}" aria-label="{label or placeholder}" placeholder="{placeholder}" value="{value}">'
    if right == "visibility":
        inner += f'<button type="button" class="pallet-field__toggle" aria-label="Show password">{icon("visibility")}</button>'
    elif right:
        inner += icon(right)
    box = f'<div class="pallet-field">{inner}</div>'
    if not label:
        return f'<div class="pallet-input-field"{style}>{box}</div>'
    head = f'<div class="pallet-input-field__label-row"><label class="pallet-label">{label}</label>{aside}</div>'
    h = f'<p class="pallet-input-field__hint">{hint}</p>' if hint else ""
    return f'<div class="pallet-input-field"{style}>{head}{box}{h}</div>'


def select(value, options=None, width=None, label=None, prompt=False, label_aria=None):
    """A Pallet dropdown. With prompt=True, value is the filter name shown until people pick an option."""
    options = options or [value]
    style = f' style="width:{width}px"' if width else ""
    first = f'<option value="" selected disabled>{value}</option>' if prompt else ""
    opts = first + "".join(f'<option{" selected" if (o == value and not prompt) else ""}>{o}</option>' for o in options)
    box = f'<div class="pallet-dropdown"><div class="pallet-field{" is-prompt" if prompt else ""}"><select aria-label="{label or label_aria or value}">{opts}</select>{icon("keyboard_arrow_down")}</div></div>'
    head = f'<div class="pallet-input-field__label-row"><label class="pallet-label">{label}</label></div>' if label else ""
    return f'<div class="pallet-input-field"{style}>{head}{box}</div>'


def group(name, options, icons=None, width=None):
    style = f' style="width:{width}px"' if width else ""
    html = f'<fieldset class="pallet-button-group wb-group"{style}><legend class="pallet-visually-hidden">{name}</legend>'
    for i, (label, checked) in enumerate(options):
        ic = icon(icons[i]) if icons else ""
        html += (f'<label class="pallet-button-group__option"><input type="radio" name="{name}"{" checked" if checked else ""}>'
                 f'{ic}<span>{label}</span></label>')
    return html + "</fieldset>"


NAV = [("home", "Home"), ("local_shipping", "Carriers"), ("article", "Carrier services"), ("location_on", "Serviceability"),
       ("receipt_long", "Rate cards"), ("warehouse", "Warehouses")]


def shell(current, crumbs, content, overlay=""):
    links = {"Carriers": "carriers.html", "Serviceability": "serviceability.html", "Warehouses": "sites.html"}
    items = "".join(f'<li><a class="pallet-nav-item" href="{links.get(label, "#")}"{" aria-current=\"page\"" if label == current else ""}>{icon(ic)}<span>{label}</span></a></li>' for ic, label in NAV)
    crumb_html = "".join(f'<li><a href="#">{c}</a></li>' for c in crumbs[:-1]) + f'<li><span aria-current="page">{crumbs[-1]}</span></li>'
    return f"""<nav class="pallet-side-nav wb-nav" aria-label="Main">
  <div class="pallet-workspace-menu">
    <button type="button" class="pallet-workspace" aria-haspopup="menu" aria-expanded="false" aria-controls="account-menu"><img src="assets/waybill-mark.svg" alt=""><span class="pallet-workspace__text"><span class="pallet-workspace__name">Waybill</span><span class="pallet-workspace__org" data-menu-value>Acme Retail</span></span>{icon("keyboard_arrow_down")}</button>
    <ul class="pallet-menu" id="account-menu" role="menu" aria-label="Accounts" hidden>{"".join(f'<li class="pallet-menu__item" role="menuitemradio" aria-checked="{"true" if a == "Acme Retail" else "false"}" tabindex="-1">{a}</li>' for a in ["Acme Retail", "Acme Wholesale", "Acme Exports"])}<li class="pallet-menu__divider" role="separator"></li><li class="pallet-menu__item" role="menuitem" tabindex="-1">Account settings</li><li class="pallet-menu__item" role="menuitem" tabindex="-1">Sign out</li></ul>
  </div>
  <ul class="pallet-side-nav__main">{items}</ul>
  <ul class="pallet-side-nav__bottom"><li><a class="pallet-nav-item" href="#">{icon("settings")}<span>Settings</span></a></li><li><a class="pallet-nav-item" href="#">{icon("help")}<span>Help and docs</span></a></li></ul>
  <hr class="pallet-separator">
  <div class="pallet-avatar-label"><img class="pallet-avatar" src="assets/avatar.png" alt=""><div class="pallet-avatar-label__text"><span class="pallet-avatar-label__name">Mayank Jain</span><span class="pallet-avatar-label__role">Admin</span></div></div>
</nav>
<div class="wb-main">
  <header class="pallet-header"><ol class="pallet-breadcrumb">{crumb_html}</ol>{btn("outlined", "Ask assistant", "try")}{ibtn("outlined", "notifications", "Notifications")}</header>
  <main class="wb-content">
{content}
  </main>
</div>
{overlay}"""


def heading(title, desc, actions):
    return f'<div class="wb-row wb-head"><div class="pallet-page-heading"><h1>{title}</h1><p>{desc}</p></div><div class="wb-actions">{actions}</div></div>'


def badge(text, kind=None):
    return f'<span class="pallet-status-badge{" pallet-status-badge--" + kind if kind else ""}">{text}</span>'


def table(cols, rows, pagination="", row_attrs=None):
    widths = "".join(f'<col style="width:{w}px">' for _, w, _ in cols)
    head = ""
    for label, w, opts in cols:
        cls = []
        if "check" in opts:
            head += '<th class="is-check"><label class="pallet-checkbox"><input type="checkbox" aria-label="Select all"></label></th>'
            continue
        if "num" in opts:
            cls.append("is-number")
        if "center" in opts:
            cls.append("is-center")
        inner = f'<button type="button" class="pallet-table__sort">{label}</button>' if "sort" in opts else (label or '<span class="pallet-visually-hidden">Actions</span>' if "center" in opts else label)
        srt = ' aria-sort="none"' if "sort" in opts else ""
        head += f'<th{" class=\"" + " ".join(cls) + "\"" if cls else ""} scope="col"{srt}>{inner}</th>'
    body = ""
    for k, r in enumerate(rows):
        body += f"<tr{row_attrs[k] if row_attrs else ''}>"
        for (label, w, opts), cell in zip(cols, r):
            cls = " ".join(c for c, k in (("is-check", "check"), ("is-number", "num"), ("is-center", "center")) if k in opts)
            body += f'<td{" class=\"" + cls + "\"" if cls else ""}>{cell}</td>'
        body += "</tr>"
    return f'<div class="pallet-table-wrap"><table class="pallet-table"><colgroup>{widths}</colgroup><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>{pagination}</div>'


CHECK = '<label class="pallet-checkbox"><input type="checkbox" aria-label="Select row"></label>'


def entity(code, name):
    return f'<span class="pallet-table__entity"><span class="pallet-badge-counter">{code}</span>{name}</span>'


# ---------------------------------------------------------------- Carriers
CARRIERS = [("DL", "Delhivery", "Express, Expedited", "18,742", "6", ("Active", "success"), "4 min ago"),
            ("BD", "Blue Dart", "Air, Express", "21,310", "8", ("Needs attention", "warning"), "12 min ago"),
            ("DT", "DTDC", "Express, Expedited", "14,905", "10", ("Active", "success"), "1 hr ago"),
            ("XB", "Xpressbees", "Same day, Air", "27,118", "2", ("Active", "success"), "9 min ago"),
            ("IP", "India Post", "Speed Post", "19,860", "21", ("Inactive", None), "22 min ago"),
            ("EK", "Ekart", "None", "16,522", "4", ("Sync failed", "error"), "Yesterday"),
            ("US", "USPS", "Express, Expedited", "12,873", "9", ("Active", "success"), "2 days ago"),
            ("DL", "DHL", "Express, Expedited", "8,983", "14", ("Active", "success"), "6 days ago")]


def carriers_content(selected=()):
    cols = [("", 38, {"check"}), ("Carrier", 178, set()), ("Services", 266, set()), ("Pincodes", 146, {"num", "sort"}),
            ("Sites", 146, {"num", "sort"}), ("Status", 140, {"sort"}), ("Last sync", 170, set()), ("", 56, {"center"})]
    check = lambda n: f'<label class="pallet-checkbox"><input type="checkbox" aria-label="Select {n}"{" checked" if n in selected else ""}></label>'
    rows = [[check(n), entity(c, n), s, p, si, badge(*st), ls, ibtn("transparent", "more_vert", f"More actions for {n}")] for c, n, s, p, si, st, ls in CARRIERS]
    lb = lambda label, go="": f'<button type="button" class="pallet-link-button"{go}><span>{label}</span></button>'
    batch = ('<div class="pallet-table-batch" role="region" aria-label="Bulk actions"><span data-count aria-live="polite">0 rows selected</span>'
             '<div class="pallet-table-batch__actions">' + lb("Deactivate", ' data-go="carriers-deactivate.html"') + lb("Export")
             + ibtn("transparent", "more_vert", "More bulk actions") + "</div></div>")
    group = {"Active": "active", "Needs attention": "attention", "Sync failed": "attention", "Inactive": "inactive"}
    row_attrs = [f' data-group="{group[st[0]]}"' for c, n, s, p, si, st, ls in CARRIERS]
    count = lambda g: sum(1 for a in row_attrs if f'"{g}"' in a)
    tab_list = [("All", "all", len(CARRIERS)), ("Active", "active", count("active")), ("Need attention", "attention", count("attention")), ("Inactive", "inactive", count("inactive"))]
    tabs = "".join(f'<button type="button" class="pallet-tab" role="tab" data-filter="{f}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{t}<span class="pallet-badge-counter">{n}</span></button>'
                   for i, (t, f, n) in enumerate(tab_list))
    return (heading("Carriers", "8 carriers connected to Acme Retail. Rates and coverage sync every 15 minutes.",
                    btn("outlined", "Import CSV", "upload_file") + btn("filled", "Add carrier", "add"))
            + f'<div class="pallet-tabs wb-tabs" role="tablist" aria-label="Filter carriers by status">{tabs}</div>'
            + '<div class="pallet-table-block">' + f'<div class="wb-row wb-toolbar pallet-table-toolbar"><div class="wb-filters">{field("Search by carrier or account ID", left="search", width=360)}{select("Service type", ["Surface", "Express", "Air"], width=151, prompt=True)}{select("Coverage", ["Pan-India", "Regional", "Metro only"], width=132, prompt=True)}{select("Rate card", ["Prepaid", "COD", "Prepaid and COD"], width=131, prompt=True)}</div>{btn("outlined", "Columns", "view_column")}</div>'
            + batch + table(cols, rows, row_attrs=row_attrs) + '</div>')


def build_carriers():
    page("carriers", "Carriers", shell("Carriers", ["Shipping network", "Carriers"], carriers_content()))
    modal = """<div class="pallet-backdrop"></div>
<div class="pallet-modal wb-modal" role="dialog" aria-modal="true" aria-labelledby="m-title">
  <h2 id="m-title">Deactivate 2 carriers?</h2>
  <p>Blue Dart and DTDC stop getting new orders from all your sites.</p>
  <p>Shipments already booked still go out. You can turn them back on from the Inactive view.</p>
  <hr class="pallet-separator">
  <div class="pallet-modal__actions">""" + btn("outlined", "Cancel", extra=' data-go="carriers.html"') + btn("filled", "Deactivate", kind="destructive-button", extra=' data-go="carriers.html"') + "</div>\n</div>"
    page("carriers-deactivate", "Deactivate carriers", shell("Carriers", ["Shipping network", "Carriers"], carriers_content(selected=("Blue Dart", "DTDC")), modal))


# ---------------------------------------------------------------- Serviceability
def build_serviceability():
    kpis = [("map", "", "Pincodes you deliver to", "19,840", "Shipped from FC-1"),
            ("local_shipping", "success", "Covered by a carrier", "19,212", "96.8% coverage"),
            ("credit_card", "warning", "Prepaid orders only", "1,252", "42 more than last week"),
            ("block", "error", "No carrier delivers", "628", "North East and Ladakh")]
    kpi_html = "".join(f'<div class="pallet-kpi-card"><span class="pallet-icon-item{" pallet-icon-item--" + k if k else ""}">{icon(ic)}</span>'
                       f'<div class="pallet-key-value"><span class="pallet-key-value__label">{l}</span><span class="pallet-key-value__value">{v}</span><span class="pallet-key-value__meta">{m}</span></div></div>'
                       for ic, k, l, v, m in kpis)
    data = [("110017", "ND", "New Delhi", "Delhi", "6 of 8", "Express, Expedited", True, ("Covered", "success")),
            ("560034", "BL", "Bengaluru", "Karnataka", "5 of 8", "Air, Express", False, ("Prepaid only", "warning")),
            ("560034", "MI", "Mumbai", "Maharashtra", "8 of 8", "Express, Expedited", True, ("Covered", "success")),
            ("123029", "KL", "Kolkata", "West Bengal", "7 of 8", "Same day, Air", False, ("Prepaid only", "warning")),
            ("194101", "NH", "Nuh", "Haryana", "6 of 8", "Speed Post", True, ("Prepaid only", "warning")),
            ("791110", "IN", "Itanagar", "Arunachal Pradesh", "0 of 8", "None", False, ("Not covered", "error")),
            ("251002", "LH", "Leh", "Ladakh", "6 of 8", "Express, Expedited", True, ("Covered", "success")),
            ("259212", "ME", "Mahendragarh", "Haryana", "6 of 8", "Express, Expedited", True, ("Covered", "success"))]
    cols = [("Pincode", 130, {"sort"}), ("City", 178, {"sort"}), ("State", 197, {"sort"}), ("Carriers", 122, set()),
            ("Fastest option", 266, set()), ("COD", 107, {"sort", "center"}), ("Coverage", 140, {"sort"})]
    cod = lambda ok: f'<span class="wb-cod wb-cod--{"yes" if ok else "no"}" aria-label="{"COD available" if ok else "No COD"}">{icon("event_available" if ok else "event_busy")}</span>'
    rows = [[f'<a href="#">{p}</a>', entity(c, city), st, n, f, cod(ok), badge(*cov)] for p, c, city, st, n, f, ok, cov in data]
    pagination = ('<div class="pallet-pagination"><div class="pallet-pagination__group"><span>Rows per page</span>' + select("10", ["10", "25", "50"], width=80, label_aria="Rows per page") + '</div>'
                  '<div class="pallet-pagination__group">' + ibtn("outlined", "first_page", "First page", True) + ibtn("outlined", "chevron_left", "Previous page", True)
                  + '<span>Page</span>' + field(value="1", width=36, label=None) + '<span>of 145</span>' + ibtn("outlined", "chevron_right", "Next page") + ibtn("outlined", "last_page", "Last page") + '</div></div>')
    content = (heading("Serviceability", "Which carriers deliver to each pincode, and how fast, from the site you pick.",
                       btn("outlined", "Download CSV", "download") + btn("filled", "Upload pincodes", "upload"))
               + f'<div class="wb-kpis">{kpi_html}</div>'
               + f'<div class="wb-row wb-toolbar"><div class="wb-filters">{field("Search pincode or city", left="search", width=360)}{select("Gurugram FC-1", ["Gurugram FC-1", "Bhiwandi FC-2", "Hoskote FC"], width=213)}{select("All carriers", ["All carriers", "Delhivery", "Blue Dart", "DTDC", "Ecom Express", "Xpressbees"], width=138)}</div>'
               + group("Pincodes", [("All pincodes", True), ("Gaps only", False)], width=255) + '</div>'
               + table(cols, rows, pagination))
    page("serviceability", "Serviceability", shell("Serviceability", ["Shipping network", "Serviceability"], content))


# ---------------------------------------------------------------- Sites and warehouses
SITES = [("Gurugram FC-1", "GGN1, Gurugram, Haryana", ("Active", "success"), 78, 80, "", "3,420", "6", "Own warehouse", "06:00 to 23:00"),
         ("Bhiwandi FC-2", "BHW1, Bhiwandi, Maharashtra", ("Needs attention", "warning"), 91, 90, "warning", "5,180", "5", "Own warehouse", "Open 24 hours"),
         ("Hoskote FC", "BLR1, Hoskote, Karnataka", ("Active", "success"), 64, 60, "", "2,760", "4", "3pl partner", "07:00 to 22:00"),
         ("Dankuni FC", "CCU1, Dankuni, West Bengal", ("Active", "success"), 42, 40, "", "1,190", "3", "3pl partner", "08:00 to 20:00"),
         ("Okhla dark store", "DEL1, New Delhi, Delhi", ("Active", "success"), 55, 50, "", "860", "2", "Dark store", "07:00 to 01:00"),
         ("Sriperumbudur FC", "MAA1, Sriperumbudur, Tamil Nadu", ("Setting up", None), 0, 0, "", "0", "0", "Own warehouse", "Hours not set")]


def sites_content():
    cards = ""
    for name, sub, st, pct, bar, kind, orders, carriers, typ, hours in SITES:
        cards += (f'<article class="pallet-card wb-site"><div class="pallet-card__head"><div><div class="pallet-card__title">{name}</div><div class="pallet-card__sub" title="{sub}">{sub}</div></div>{badge(*st)}</div>'
                  f'<div class="pallet-progress{" pallet-progress--" + kind if kind else ""} wb-site__progress"><div class="pallet-progress__row"><span>Capacity used</span><b>{pct}%</b></div>'
                  f'<div class="pallet-progress__track" role="progressbar" aria-valuenow="{pct}" aria-valuemin="0" aria-valuemax="100" aria-label="Capacity used"><div class="pallet-progress__bar" style="width:{bar}%"></div></div></div>'
                  f'<div class="wb-site__stats"><div class="pallet-key-value"><span class="pallet-key-value__label">Orders today</span><span class="pallet-key-value__value">{orders}</span></div>'
                  f'<div class="pallet-key-value"><span class="pallet-key-value__label">Carriers mapped</span><span class="pallet-key-value__value">{carriers}</span></div></div>'
                  f'<hr class="pallet-separator wb-site__sep"><div class="pallet-card__foot"><span>{typ}</span><span>{icon("schedule")}{hours}</span></div></article>')
    return (heading("Sites and warehouses", "6 sites across 6 states. Capacity updates every hour from your WMS.",
                    btn("outlined", "Import sites", "upload_file") + btn("filled", "Add sites", "add", extra=' data-go="sites-add.html"'))
            + f'<div class="wb-row wb-toolbar wb-toolbar--sites"><div class="wb-filters">{field("Search sites by name or code", left="search", width=300)}{select("Type", ["Fulfillment centre", "Warehouse", "Dark store"], width=101, prompt=True)}{select("State", ["Haryana", "Maharashtra", "Karnataka", "Tamil Nadu"], width=101, prompt=True)}{select("Status", ["Active", "Inactive"], width=101, prompt=True)}</div>'
            + group("View", [("Cards", True), ("Table", False)], ["grid_view", "table_chart"], width=200) + '</div>'
            + f'<div class="wb-sites">{cards}</div>')


def build_sites():
    crumbs = ["Fulfillment network", "Warehouses"]
    page("sites", "Sites and warehouses", shell("Warehouses", crumbs, sites_content()))
    snack = ('<div class="pallet-snackbar pallet-snackbar--success wb-snackbar" role="status">' + icon("info")
             + '<div class="pallet-snackbar__body"><span class="pallet-snackbar__title">Sriperumbudur FC added</span><p class="pallet-snackbar__text">Carriers can book pickups from tomorrow, 3 Dec.</p><a class="pallet-link-button" href="#"><span>View site</span></a></div>'
             + '<button type="button" class="pallet-snackbar__close" aria-label="Dismiss" data-go="sites.html">' + icon("close") + '</button></div>')
    page("sites-added", "Site added", shell("Warehouses", crumbs, sites_content(), snack))
    steps = "".join(f'<li{" aria-current=\"step\"" if i == 0 else ""}>{s}</li>' for i, s in enumerate(["Details", "Address", "Hours &amp; capacity", "Carriers"]))
    radios = "".join(f'<label class="pallet-radio"><input type="radio" name="site-type"{" checked" if i == 0 else ""}><span class="pallet-radio__text"><span class="pallet-radio__title">{t}</span><span class="pallet-radio__desc">{d}</span></span></label>'
                     for i, (t, d) in enumerate([("Own warehouse", "You run it and set its hours"), ("3PL partner", "Run by a partner and capacity comes from their WMS"), ("Dark store", "Small city site for same-day orders")]))
    drawer = f"""<div class="pallet-backdrop"></div>
<aside class="pallet-drawer" role="dialog" aria-modal="true" aria-labelledby="d-title">
  <div class="pallet-drawer__head"><div class="pallet-page-heading"><h2 id="d-title">Add a site</h2><p>Step 1 of 4</p></div>{ibtn("transparent", "close", "Close").replace("<button ", '<button data-go="sites.html" ', 1)}</div>
  <ol class="pallet-stepper wb-stepper">{steps}</ol>
  <hr class="pallet-separator wb-drawer-sep">
  <div class="pallet-drawer__body wb-drawer-body">
    {field("Bhiwandi FC-2", label="Site name", hint="This will show in the sidebar, reports and the carrier portal")}
    {field("BHW1", label="Site code", hint="Must be 4 characters. This will print on every label from this site")}
    <fieldset class="wb-radios"><legend class="pallet-text-label-semibold">Site type</legend>{radios}</fieldset>
  </div>
  <hr class="pallet-separator">
  <div class="pallet-drawer__foot wb-drawer-foot">{btn("outlined", "Back", extra=' data-go="sites.html"')}{btn("filled", "Next", extra=' data-go="sites-added.html"')}</div>
</aside>"""
    page("sites-add", "Add a site", shell("Warehouses", crumbs, sites_content(), drawer))


# ---------------------------------------------------------------- Sign in and create account
STEPS = [("Create your workspace", "Company name and country, which sets your currency"), ("Add a fulfillment site", "Where it is and how many orders it packs a day"),
         ("Connect a carrier", "API credentials, checked before saving"), ("Upload a rate card", "CSV or XLSX, or start from a template"),
         ("Check serviceability", "See which pincodes each carrier covers")]


def auth(form, signin):
    steps = "".join(f'<li class="pallet-list__item"><span class="pallet-list__marker">{i + 1}</span><div><div class="pallet-list__title">{t}</div><div class="pallet-list__desc">{d}</div></div></li>' for i, (t, d) in enumerate(STEPS))
    return f"""<div class="wb-auth">
  <section class="wb-auth__left">
    <div class="pallet-workspace wb-auth__logo"><img src="assets/waybill-mark.svg" alt=""><span class="pallet-workspace__name">Waybill</span></div>
    <div class="wb-auth__form">
      {group("Account", [("Sign in", signin), ("Create account", not signin)], width=400).replace('<input type="radio" name="Account">', '<input type="radio" name="Account" data-go="' + ("create-account.html" if signin else "sign-in.html") + '">', 1)}
      {form}
    </div>
    <footer class="wb-auth__footer">{select("English", ["English", "हिन्दी", "العربية", "日本語"], width=116)}<nav class="wb-auth__links" aria-label="Legal"><a class="pallet-link-button" href="#"><span>Privacy</span></a><a class="pallet-link-button" href="#"><span>Terms</span></a><a class="pallet-link-button" href="#"><span>System status</span></a></nav></footer>
  </section>
  <section class="wb-auth__right">
    <h2 class="pallet-h4">New workspaces start with five setup steps</h2>
    <p class="pallet-body wb-auth__lead">New workspaces open on a checklist. You can stop after any step and come back to it from Home.</p>
    <ol class="pallet-list wb-auth__steps">{steps}</ol>
    <p class="pallet-body wb-auth__lang">Available in English, <span lang="hi">हिन्दी</span>, <span lang="ar">العربية</span> and <span lang="ja">日本語</span>.</p>
  </section>
</div>"""


def build_auth():
    forgot = '<a class="pallet-link-button" href="#"><span>Forgot password?</span></a>'
    login = (f'<div class="pallet-page-heading wb-auth__heading"><h1>Sign in to your workspace</h1><p>Use the work email your admin invited.</p></div>'
             f'<div class="wb-auth__fields">{field("name@company.com", label="Work email", typ="email")}{field("Enter your password", right="visibility", label="Password", typ="password", aside=forgot)}</div>'
             f'<label class="pallet-checkbox wb-auth__check"><input type="checkbox"><span>Keep me signed in on this device</span></label>'
             f'{btn("filled", "Sign in", extra=" style=\"width:100%\" data-go=\"carriers.html\"")}<hr class="pallet-separator wb-auth__or">'
             f'<div class="wb-auth__sso">{btn("outlined", "Continue with SSO", extra=" style=\"width:100%\"")}{btn("outlined", "Continue with Google", extra=" style=\"width:100%\"").replace("<span>Continue", brand("google") + "<span>Continue")}</div>')
    page("sign-in", "Sign in", auth(login, True))
    signup = (f'<div class="pallet-page-heading wb-auth__heading"><h1>Create your workspace</h1><p>You will add sites and carriers right after this.</p></div>'
              f'<div class="wb-auth__fields wb-auth__fields--signup">{field("Priya Sharma", label="Full name")}{field("name@company.com", label="Work email", typ="email")}'
              f'<div class="wb-auth__pair">{field("Acme Retail", label="Company")}{select("India", ["India", "United Arab Emirates", "Japan", "United States"], label="Country or region")}</div>'
              f'{field("Enter your password", right="visibility", label="Password", typ="password", hint="At least 12 characters")}</div>'
              f'<label class="pallet-checkbox wb-auth__check wb-auth__check--signup"><input type="checkbox"><span>I agree to the <a href="#">Terms</a> and <a href="#">Privacy policy</a></span></label>'
              f'{btn("filled", "Create workspace", extra=" style=\"width:100%\" data-go=\"sites-add.html\"")}')
    page("create-account", "Create account", auth(signup, False), "wb-screen--signup")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build_auth()
    build_carriers()
    build_serviceability()
    build_sites()
    print("templates built")
