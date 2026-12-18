"""Guides for the Navigation family: side nav, header, breadcrumb, tabs, pagination and stepper.

These guides are kept short on purpose: Pallet is early and more use cases will be added as Waybill needs them.
They cover only the rows marked Include in the "Research by component" sheet (decided 15 Dec 2026):
- side nav: use it when there are more than five sections or people switch between them often
- header: holds only app-wide tools, such as search, notifications, help and account
- breadcrumb: only for products more than one level deep, never replaces the main navigation; Pallet shows the current page last
- tabs: never used to move between pages; one or two word labels that say what view people see; arrow keys move between tabs
- pagination: sits right under the table; shows the page with the page count (no item range, by choice); short rows per page label
- stepper: only for fixed-order tasks of three or more steps; five states: done, current, not started, error and disabled
- logo: the product mark, name and account at the top of the side nav and on sign-in pages; it opens the account menu (added in 0.1.3)
Nav item is part of the side nav, not a guide of its own.
"""
import build_site as S
import inputs_guides as IG

UP = "../waybill/assets"
NAV = [("home", "Home"), ("local_shipping", "Carriers"), ("article", "Carrier services"), ("location_on", "Serviceability"),
       ("receipt_long", "Rate cards"), ("warehouse", "Warehouses")]


def nav_item(label, ic, current=False, state=None, compact=False):
    cls = "pallet-nav-item" + (f" is-{state}" if state else "")
    cur = ' aria-current="page"' if current else ""
    title = f' title="{label}"' if compact else ""
    return f'<a class="{cls}" href="#"{cur}{title}>{S.icon(ic)}<span>{label}</span></a>'


def side_nav(current="Carriers", compact=False, height=640):
    items = "".join(f"<li>{nav_item(l, i, l == current, compact=compact)}</li>" for i, l in NAV)
    bottom = "".join(f"<li>{nav_item(l, i, compact=compact)}</li>" for i, l in [("settings", "Settings"), ("help", "Help and docs")])
    if compact:
        return (f'<nav class="pallet-side-nav pallet-side-nav--compact" aria-label="Main" style="height:{height}px">'
                f'<button type="button" class="pallet-nav-item" aria-label="Open the menu" aria-expanded="false" title="Open the menu">{S.icon("menu")}</button>'
                f'<ul class="pallet-side-nav__main">{items}</ul><ul class="pallet-side-nav__bottom">{bottom}</ul></nav>')
    return (f'<nav class="pallet-side-nav" aria-label="Main" style="height:{height}px">'
            f'<div class="pallet-workspace"><img src="{UP}/waybill-mark.svg" alt=""><div class="pallet-workspace__text"><span class="pallet-workspace__name">Waybill</span>'
            f'<span class="pallet-workspace__org">Acme Retail</span></div>{S.icon("keyboard_arrow_down")}</div>'
            f'<ul class="pallet-side-nav__main">{items}</ul><ul class="pallet-side-nav__bottom">{bottom}</ul><hr class="pallet-separator">'
            f'<div class="pallet-avatar-label"><img class="pallet-avatar" src="{UP}/avatar.png" alt=""><div class="pallet-avatar-label__text">'
            f'<span class="pallet-avatar-label__name">Mayank Jain</span><span class="pallet-avatar-label__role">Admin</span></div></div></nav>')


def breadcrumb(crumbs, state=None):
    lis = "".join(f'<li{" class=\"is-" + state + "\"" if state and i == 0 else ""}><a href="#">{c}</a></li>' for i, c in enumerate(crumbs[:-1]))
    return f'<nav aria-label="Breadcrumb"><ol class="pallet-breadcrumb">{lis}<li><span aria-current="page">{crumbs[-1]}</span></li></ol></nav>'


def header(crumbs=("Warehouses", "Sites", "Gurugram FC-1")):
    return (f'<header class="pallet-header" style="width:100%">{breadcrumb(list(crumbs))}'
            f'{S.btn("button", "outlined", "Ask assistant", left="try")}{S.ibtn("outlined", "notifications", "Notifications")}</header>')


def tab(label, count=None, selected=False, state=None, disabled=False, ic=None):
    cls = "pallet-tab" + (f" is-{state}" if state else "")
    attrs = f' role="tab" aria-selected="{"true" if selected else "false"}"' + (' tabindex="-1"' if not selected else "") + (" disabled" if disabled else "")
    badge = f'<span class="pallet-badge-counter">{count}</span>' if count is not None else ""
    return f'<button type="button" class="{cls}"{attrs}>{S.icon(ic) if ic else ""}<span>{label}</span>{badge}</button>'


def tabs(items, label="Carrier views"):
    return f'<div class="pallet-tabs" role="tablist" aria-label="{label}">{"".join(items)}</div>'


def pagination(page=1, pages=145, total="1,450", rows=10):
    sel = (
        '<div class="pallet-input-field" style="width:80px"><div class="pallet-dropdown"><div class="pallet-field"><select aria-label="Rows per page">'
        + "".join(f"<option>{o}</option>" for o in ["10", "25", "50"]) + f'</select>{S.icon("keyboard_arrow_down")}</div></div></div>')
    pg = ('<div class="pallet-input-field" style="width:48px"><div class="pallet-field"><input aria-label="Page" value="' + str(page) + '"></div></div>')
    return ('<div class="pallet-pagination"><div class="pallet-pagination__group"><span>Rows per page</span>' + sel
            + '</div>'
            + '<div class="pallet-pagination__group">' + S.ibtn("outlined", "first_page", "First page", disabled=page == 1)
            + S.ibtn("outlined", "chevron_left", "Previous page", disabled=page == 1) + "<span>Page</span>" + pg + f"<span>of {pages}</span>"
            + S.ibtn("outlined", "chevron_right", "Next page") + S.ibtn("outlined", "last_page", "Last page") + "</div></div>")


def mini_table():
    rows = [("Blue Dart", "Express", "Active"), ("Delhivery", "Surface", "Active"), ("DTDC", "Surface", "Paused")]
    body = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return ('<div class="pallet-table-wrap"><table class="pallet-table"><thead><tr><th>Carrier</th><th>Service</th><th>Status</th></tr></thead>'
            f"<tbody>{body}</tbody></table>{pagination()}</div>")


def stepper(steps, current, label="Add a site", extra=None):
    extra = extra or {}
    def attrs(i):
        if i in extra:
            return f' class="is-{extra[i]}"' + (' aria-disabled="true"' if extra[i] == "disabled" else "")
        return " aria-current=\"step\"" if i == current else (" class=\"is-done\"" if i < current else "")
    lis = "".join(f'<li{attrs(i)}>{s}</li>' for i, s in enumerate(steps))
    return f'<ol class="pallet-stepper" aria-label="{label}">{lis}</ol>'


def frame(inner, width=None, pad=True, bg="var(--pallet-surface-default)"):
    w = f"width:{width}px;max-width:100%;" if width else "width:100%;"
    p = "padding:var(--pallet-spacing-lg);" if pad else ""
    return f'<div class="nav-frame" style="{w}{p}background:{bg};border:var(--pallet-border-weight-sm) solid var(--pallet-border-default);border-radius:var(--pallet-radius-md);overflow:hidden">{inner}</div>'


STATES3 = ["Default", "Hover", "Focus"]


# ---------------------------------------------------------------- Side nav
def build_side_nav():
    b = S.intro("Side nav", "The side nav lists the main sections of Waybill and shows which one people are in. It runs down the left of every page.")
    b += S.section("when-to-use", "When to use", S.example("Main sections", '<div class="mock-row" style="align-items:flex-start;gap:var(--pallet-spacing-2xl)">' + side_nav() + "</div>",
        S.points("Use a side nav when a product has more than five sections, or when people switch between sections often.",
                 "Waybill has six sections, and people move between Carriers and Serviceability many times a day, so it uses a side nav.",
                 "Show the side nav on every page, so people always know where they are.")))

    b += S.section("anatomy", "Anatomy", S.anatomy(
        side_nav(height=560),
        [{"n": 1, "sel": ".pallet-workspace", "side": "top", "frac": 0.2},
         {"n": 2, "sel": ".pallet-side-nav__main .pallet-nav-item[aria-current]", "side": "top", "frac": 0.75},
         {"n": 3, "sel": ".pallet-side-nav__bottom", "side": "bottom", "frac": 0.3},
         {"n": 4, "sel": ".pallet-avatar-label", "side": "bottom", "frac": 0.8}],
        ".pallet-side-nav",
        ["The logo shows the Waybill mark, the product name and the account. The arrow opens a menu to switch accounts. The logo has its own guide.",
         "Nav items link to the main sections. The section people are in has a light blue background and blue text.",
         "Settings and help sit at the bottom, apart from the main sections.",
         "The avatar shows who is signed in and their role."], wide=True))

    def cell(selected):
        def make(i):
            st = [None, "hover", "focus"][i]
            return f'<div style="width:200px">{nav_item("Carriers", "local_shipping", current=selected, state=st)}</div>'
        return make
    b += S.section("states", "States", S.example("Nav item states", S.states_grid(STATES3, [("Unselected", cell(False)), ("Selected", cell(True))]),
        "Each nav item has default, hover and focus states, and can be selected or not."))

    b += S.section("variants", "Variants and properties", S.variants("Expanded and compact", [[("Expanded", side_nav(height=520)), ("Compact, for tablets", side_nav(compact=True, height=520))]]) + S.props_table([
        ["Type", "Type can be expanded or compact. Compact shows only icons, with a menu button at the top that opens the full nav. Use it on tablets.", "Add <code>pallet-side-nav--compact</code>. Each label stays in the page for screen readers."],
        ["Nav item type and state", "Each nav item can be selected or unselected, with default, hover and focus states.", "Add <code>aria-current=\"page\"</code> to the link for the section people are in."],
        ["Nav item icon", "Swap icon changes the icon. Show icon hides it.", "Put a <code>.pallet-icon</code> span before the label."],
        ["Logo", "Show Waybill text, Show sub account and Show chevron turn the parts of the logo on or off.", "Use <code>.pallet-workspace</code> with the mark, name and account. The logo guide has the full markup, with the account menu."],
    ]))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "Wrap the side nav in <code>&lt;nav aria-label=\"Main\"&gt;</code>, with each section as a link in a list."),
        ("Current section", "Add <code>aria-current=\"page\"</code> to the link for the section people are in, so screen readers say \"current page\"."),
        ("Keyboard", "Press <kbd>Tab</kbd> to move through the nav items and <kbd>Enter</kbd> to open one."),
        ("Compact", "Icons in the compact nav keep their labels for screen readers, and show them as tooltips."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part and state", "Fill", "Border", "Text and icon"], [
        ["side nav", "surface/default", "border/default on the right", "None"],
        ["nav item", "surface/default", "None", "text/default and icons/default"],
        ["nav item hover", "surface/hover-subtle", "None", "text/default and icons/default"],
        ["nav item selected", "surface/selected-strong", "None", "text/action and icons/action"],
        ["nav item selected hover", "surface/selected-strong", "None", "text/action-hover and icons/action-hover"],
        ["nav item focus", "Same as the state", "border/focus ring, at border-weight/md", "Same as the state"],
        ["logo name and account", "None", "None", "text/default and text/body"],
    ]) + "<p>The side nav is 250px wide, or 60px when compact, with spacing/xl padding above and below and spacing/md at the sides. Nav items are 36px tall, with spacing/sm padding, radius/lg corners and label-semibold text, spacing/xs apart.</p>")

    b += S.section("page-height", "Fill the page height", S.points(
        "Put the side nav and the main area inside a div with the class <code>pallet-app-shell</code>, with the main area in <code>pallet-app-shell__main</code>.",
        "The shell fills the window, and the side nav stays at full window height while the main area scrolls.",
        "The bottom links, such as Settings, stay at the bottom of the window.",
        "Don't set a height on the side nav yourself. Change the container around it instead.",
    ) + S.code('''
<div class="pallet-app-shell">
  <nav class="pallet-side-nav" aria-label="Main">...</nav>
  <div class="pallet-app-shell__main">
    <header class="pallet-header">...</header>
    <main>...</main>
  </div>
</div>
'''))
    b += S.section("code", "Use it in code", S.code('''
<nav class="pallet-side-nav" aria-label="Main">
  <div class="pallet-workspace">
    <img src="waybill-mark.svg" alt="">
    <div class="pallet-workspace__text">
      <span class="pallet-workspace__name">Waybill</span>
      <span class="pallet-workspace__org">Acme Retail</span>
    </div>
    <span class="pallet-icon" aria-hidden="true">keyboard_arrow_down</span>
  </div>
  <ul class="pallet-side-nav__main">
    <li><a class="pallet-nav-item" href="/home"><span class="pallet-icon" aria-hidden="true">home</span><span>Home</span></a></li>
    <li><a class="pallet-nav-item" href="/carriers" aria-current="page"><span class="pallet-icon" aria-hidden="true">local_shipping</span><span>Carriers</span></a></li>
  </ul>
  <ul class="pallet-side-nav__bottom">
    <li><a class="pallet-nav-item" href="/settings"><span class="pallet-icon" aria-hidden="true">settings</span><span>Settings</span></a></li>
  </ul>
</nav>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Logo", "logo.html", '<span class="mock-text">Waybill, Acme Retail</span>', "Use the logo at the top of the side nav, and to switch accounts."),
        ("Header", "header.html", breadcrumb(["Warehouses", "Sites"]), "Use the header for the breadcrumb and app-wide tools."),
        ("Tabs", "tabs.html", tabs([tab("All", 8, True), tab("Active", 5)], "Related tabs"), "Use tabs to switch between views inside a page."),
    ]))
    S.page("components/side-nav.html", "Side nav", b, "How to use the Pallet side nav.")


# ---------------------------------------------------------------- Logo
ACCOUNTS = ["Acme Retail", "Acme Wholesale", "Acme Exports"]


def logo(name=True, account=True, chevron=True, button=False, menu_id=None, open_=False, mark_only=False):
    mark = f'<img src="{UP}/waybill-mark.svg" alt="">'
    if mark_only:
        return f'<div class="pallet-workspace">{mark}</div>'
    text = ""
    if name or account:
        text = '<span class="pallet-workspace__text">' + (
            '<span class="pallet-workspace__name">Waybill</span>' if name else "") + (
            f'<span class="pallet-workspace__org"{" data-menu-value" if button else ""}>Acme Retail</span>' if account else "") + "</span>"
    arrow = S.icon("keyboard_arrow_down") if chevron else ""
    if not button:
        return f'<div class="pallet-workspace">{mark}{text}{arrow}</div>'
    items = "".join(f'<li class="pallet-menu__item" role="menuitemradio" aria-checked="{"true" if a == ACCOUNTS[0] else "false"}" tabindex="-1">{a}</li>' for a in ACCOUNTS)
    items += ('<li class="pallet-menu__divider" role="separator"></li>'
              '<li class="pallet-menu__item" role="menuitem" tabindex="-1">Account settings</li>'
              '<li class="pallet-menu__item" role="menuitem" tabindex="-1">Sign out</li>')
    # An open example is a still picture: no aria-controls, so menu.js leaves it open when people click elsewhere.
    wire = f' aria-haspopup="menu" aria-expanded="false" aria-controls="{menu_id}"' if not open_ else ' aria-expanded="true" tabindex="-1"'
    return (f'<div class="pallet-workspace-menu" style="width:226px"{" inert" if open_ else ""}>'
            f'<button type="button" class="pallet-workspace"{wire}>{mark}{text}{arrow}</button>'
            f'<ul class="pallet-menu" id="{menu_id}" role="menu" aria-label="Accounts"{"" if open_ else " hidden"}>{items}</ul></div>')


def build_logo():
    b = S.intro("Logo", "The logo shows the product mark, the product name and the account people are working in. It sits at the top of the side nav and on sign-in pages.")
    b += S.section("when-to-use", "When to use", S.example("At the top of the side nav", '<div style="width:226px">' + logo(button=True, menu_id="logo-demo-menu") + "</div>",
        S.points("Use the logo at the top of the side nav, with the account under the product name.",
                 "When people belong to more than one account, make the logo a button that opens the account menu. Try it here.",
                 "When people have only one account, show the logo without the arrow, because there is nothing to switch to.")) +
        S.example("On sign-in pages", logo(account=False, chevron=False),
        S.points("Use the logo with the product name only on sign-in and create account pages, before anyone has picked an account.")))

    b += S.section("anatomy", "Anatomy", S.anatomy(
        logo(),
        [{"n": 1, "sel": "img", "side": "top"},
         {"n": 2, "sel": ".pallet-workspace__name", "side": "top"},
         {"n": 3, "sel": ".pallet-workspace__org", "side": "bottom"},
         {"n": 4, "sel": ".pallet-icon", "side": "bottom"}],
        ".pallet-workspace",
        ["The mark is the product's symbol. It is 36px and always shows.",
         "The product name says which product people are in.",
         "The account says which business people are working for, such as Acme Retail.",
         "The arrow shows that the logo opens the account menu."]))

    b += S.section("states", "States", S.example("Closed and open", '<div class="mock-row" style="align-items:flex-start;gap:var(--pallet-spacing-4xl);min-height:300px">'
        + logo(button=True, menu_id="logo-state-closed") + logo(button=True, menu_id="logo-state-open", open_=True) + "</div>",
        S.points("Closed is the default.",
                 "Open shows the account menu 4px under the logo, at the same width.",
                 "The logo also has hover and focus states from the browser, like any button.")))

    b += S.section("variants", "Variants and properties", S.variants("What the logo shows", [[
        ("Full", logo()), ("Without the account", logo(account=False)), ("Mark only", logo(mark_only=True))]]) + S.props_table([
        ["Type", "Type is close or open. Open shows the account menu under the logo.", "Set <code>aria-expanded</code> on the button. <code>menu.js</code> does this when people click it."],
        ["Show Waybill text", "This shows or hides the product name.", "Add or remove <code>.pallet-workspace__name</code>."],
        ["Show sub account and Sub account name", "These show the account and set its name.", "Add <code>.pallet-workspace__org</code> with the account name."],
        ["Show chevron", "This shows the arrow when the logo opens a menu.", "Add a <code>keyboard_arrow_down</code> icon after the text."],
        ["Swap icon", "This swaps the mark for your product's own.", "Change the <code>img</code> inside <code>.pallet-workspace</code>."],
    ]) + S.points("Use the mark only where space is tight, such as the compact side nav on tablets.",
                  "Keep the mark the same size in every variant, so the logo doesn't jump when the text is hidden."))

    b += S.section("content", "Content", S.example("The account menu", '<div style="min-height:300px">' + logo(button=True, menu_id="logo-content-menu", open_=True) + "</div>",
        S.points("List the accounts first. The account people are in shows in blue.",
                 "Put Account settings and Sign out after a divider, with Sign out last.",
                 "Show each account by the name people know it by, such as Acme Wholesale, not by an ID.")))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "When the logo opens a menu, make it a <code>&lt;button&gt;</code> with <code>aria-haspopup=\"menu\"</code> and <code>aria-controls</code> set to the menu's id. Otherwise use a <code>&lt;div&gt;</code>."),
        ("Accounts", "Give each account <code>role=\"menuitemradio\"</code> and mark the current one with <code>aria-checked=\"true\"</code>, so screen readers say which account is chosen."),
        ("Keyboard", "Press <kbd>Enter</kbd> or <kbd>Space</kbd> to open the menu, the arrow keys to move through it, and Escape to close it. <code>menu.js</code> handles this."),
        ("Mark", "Give the mark <code>alt=\"\"</code> when the product name is shown next to it. When the mark is alone, set its <code>alt</code> to the product name."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part", "Text and icon", "Font"], [
        ["product name", "text/default", "label-semibold"],
        ["account", "text/body", "label-regular"],
        ["arrow", "icons/default", "None"],
        ["focus ring", "border/focus at border-weight/md", "None"],
    ]) + "<p>The mark is 36px, with spacing/md between the mark, the text and the arrow. The menu opens spacing/xs under the logo.</p>")

    b += S.section("code", "Use it in code", "<p>Add <code>menu.js</code> once per page when the logo opens a menu.</p>" + S.code(f'''
<script src="{S.CDN}/menu.js" defer></script>

<div class="pallet-workspace-menu">
  <button type="button" class="pallet-workspace" aria-haspopup="menu" aria-expanded="false" aria-controls="account-menu">
    <img src="logo-mark.svg" alt="">
    <span class="pallet-workspace__text">
      <span class="pallet-workspace__name">Waybill</span>
      <span class="pallet-workspace__org" data-menu-value>Acme Retail</span>
    </span>
    <span class="pallet-icon" aria-hidden="true">keyboard_arrow_down</span>
  </button>
  <ul class="pallet-menu" id="account-menu" role="menu" aria-label="Accounts" hidden>
    <li class="pallet-menu__item" role="menuitemradio" aria-checked="true" tabindex="-1">Acme Retail</li>
    <li class="pallet-menu__item" role="menuitemradio" aria-checked="false" tabindex="-1">Acme Wholesale</li>
    <li class="pallet-menu__divider" role="separator"></li>
    <li class="pallet-menu__item" role="menuitem" tabindex="-1">Account settings</li>
    <li class="pallet-menu__item" role="menuitem" tabindex="-1">Sign out</li>
  </ul>
</div>
''') + "<p>When people pick an account, <code>menu.js</code> marks it as the chosen account and copies its name into the element marked <code>data-menu-value</code>.</p>")

    b += S.section("related", "Related", S.related_list([
        ("Side nav", "side-nav.html", f'<div style="width:200px">{nav_item("Carriers", "local_shipping", True)}</div>', "Use the side nav, which holds the logo at the top."),
        ("Dropdown", "dropdown.html", '<span class="mock-text">Menu</span>', "Use the dropdown guide for the rules every Pallet menu follows."),
        ("Avatar", "avatar.html", '<span class="mock-text">Mayank Jain</span>', "Use an avatar to show the person who is signed in, at the bottom of the side nav."),
    ]))
    S.page("components/logo.html", "Logo", b, "How to use the Pallet logo and its account menu.")


# ---------------------------------------------------------------- Header
def build_header():
    b = S.intro("Header", "The header runs across the top of every page. It shows where people are and holds the tools they can use from anywhere in Waybill.")
    b += S.section("when-to-use", "When to use", S.example("App-wide tools", frame(header(), pad=False),
        S.points("Put only app-wide tools in the header, such as search, notifications, help and the account menu.",
                 "Keep actions for the page, such as Add carrier, in the page heading instead.",
                 "In Pallet, the breadcrumb sits in the header, on the left.")))

    b += S.section("anatomy", "Anatomy", S.anatomy(
        frame(header(("Carriers", "Blue Dart")), pad=False),
        [{"n": 1, "sel": ".pallet-breadcrumb", "side": "top", "frac": 0.15},
         {"n": 2, "sel": ".pallet-button", "side": "top", "frac": 0.5},
         {"n": 3, "sel": ".pallet-button-icon", "side": "top", "frac": 0.5}],
        ".nav-frame",
        ["The breadcrumb shows where people are. It fills the space on the left.",
         "Ask assistant is an outlined button that opens the assistant from any page.",
         "Notifications is an outlined button icon. More app-wide tools sit next to it."], wide=True))

    b += S.section("variants", "Variants and properties", S.variants("Desktop and mobile", [[("Desktop", frame(header(), 720, pad=False))], [("Mobile", frame('<header class="pallet-header" style="width:100%;padding-inline:var(--pallet-spacing-lg)">' + breadcrumb(["Sites", "Gurugram FC-1"]) + S.ibtn("outlined", "try", "Ask assistant") + S.ibtn("outlined", "notifications", "Notifications") + '<span class="pallet-avatar pallet-avatar--initials" role="img" aria-label="Mayank Jain">MJ</span></header>', 400, pad=False))]]) + S.props_table([
        ["Device", "Device can be desktop, tablet or mobile. Tablet adds the avatar on the right, and mobile shortens the breadcrumb and uses button icons only.", "Change what sits in <code>.pallet-header</code> at each breakpoint."],
    ]))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "Use a <code>&lt;header&gt;</code> element, with the breadcrumb in its own <code>&lt;nav aria-label=\"Breadcrumb\"&gt;</code>."),
        ("Icon buttons", "Give every button icon in the header an <code>aria-label</code>, such as Notifications."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part", "Fill", "Border", "Text and icon"], [
        ["header", "surface/default", "border/default at the bottom", "None"],
    ]) + "<p>The header has spacing/md padding above and below and spacing/2xl at the sides, with spacing/lg between its parts. Buttons inside it are outlined.</p>")

    b += S.section("code", "Use it in code", S.code('''
<header class="pallet-header">
  <nav aria-label="Breadcrumb">
    <ol class="pallet-breadcrumb">
      <li><a href="/warehouses">Warehouses</a></li>
      <li><span aria-current="page">Gurugram FC-1</span></li>
    </ol>
  </nav>
  <button type="button" class="pallet-button pallet-button--outlined"><span class="pallet-icon" aria-hidden="true">try</span><span>Ask assistant</span></button>
  <button type="button" class="pallet-button-icon pallet-button-icon--outlined" aria-label="Notifications"><span class="pallet-icon" aria-hidden="true">notifications</span></button>
</header>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Breadcrumb", "breadcrumb.html", breadcrumb(["Warehouses", "Sites"]), "Use the breadcrumb inside the header to show where people are."),
        ("Side nav", "side-nav.html", f'<div style="width:200px">{nav_item("Carriers", "local_shipping", True)}</div>', "Use the side nav to move between the main sections."),
    ]))
    S.page("components/header.html", "Header", b, "How to use the Pallet header.")


# ---------------------------------------------------------------- Breadcrumb
def build_breadcrumb():
    b = S.intro("Breadcrumb", "A breadcrumb shows where a page sits in Waybill, from the section down to the page people are on.")
    b += S.section("when-to-use", "When to use", S.example("A page inside a section", frame(breadcrumb(["Warehouses", "Sites", "Gurugram FC-1"]), 520),
        S.points("Use a breadcrumb when a page sits more than one level below a main section, such as a single site inside Warehouses.",
                 "Leave it out on the main section pages, where the side nav already shows where people are.",
                 "A breadcrumb never replaces the side nav. It sits alongside it.")))

    b += S.section("anatomy", "Anatomy", S.anatomy(
        breadcrumb(["Warehouses", "Sites", "Gurugram FC-1"]),
        [{"n": 1, "sel": "li:first-child a", "side": "top", "frac": 0.5},
         {"n": 2, "sel": "li:nth-child(2)", "side": "bottom", "frac": 0.05},
         {"n": 3, "sel": "[aria-current]", "side": "top", "frac": 0.5}],
        ".pallet-breadcrumb",
        ["Each level above the page is a link.", "A slash separates the levels, spacing/md on each side.",
         "The current page comes last, in label-semibold. It isn't a link."]))

    def cell(current):
        def make(i):
            st = [None, "hover", "focus"][i]
            if current:
                return '<ol class="pallet-breadcrumb"><li><span aria-current="page">Gurugram FC-1</span></li></ol>'
            return f'<ol class="pallet-breadcrumb"><li{" class=\"is-" + st + "\"" if st else ""}><a href="#">Warehouses</a></li></ol>'
        return make
    b += S.section("states", "States", S.example("Breadcrumb states", S.states_grid(STATES3, [("Link", cell(False)), ("Current page", cell(True))]),
        S.points("Links have default, hover and focus states. On hover the link turns from text/body to text/default.",
                 "The current page always uses text/default in label-semibold.")))

    b += S.section("variants", "Variants and properties", "" + S.props_table([
        ["Type", "Type can be unselected (a link) or selected (the current page).", "Use a link for each level, and a <code>&lt;span aria-current=\"page\"&gt;</code> for the last one."],
        ["Show separator", "This shows or hides the slash after an item.", "The slash is added by CSS before every item but the first."],
    ]))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "Wrap the list in <code>&lt;nav aria-label=\"Breadcrumb\"&gt;</code> and use an ordered list. The slashes come from CSS, so screen readers skip them."),
        ("Current page", "Mark the last item with <code>aria-current=\"page\"</code>."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part and state", "Text", "Font"], [
        ["link", "text/body", "label-regular"],
        ["link hover", "text/default", "label-regular"],
        ["link focus", "border/focus ring, at border-weight/md", "label-regular"],
        ["current page", "text/default", "label-semibold"],
        ["separator", "text/body", "label-regular"],
    ]))

    b += S.section("code", "Use it in code", S.code('''
<nav aria-label="Breadcrumb">
  <ol class="pallet-breadcrumb">
    <li><a href="/warehouses">Warehouses</a></li>
    <li><a href="/warehouses/sites">Sites</a></li>
    <li><span aria-current="page">Gurugram FC-1</span></li>
  </ol>
</nav>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Header", "header.html", S.ibtn("outlined", "notifications", "Notifications"), "Use the header to hold the breadcrumb and app-wide tools."),
        ("Link button", "link-button.html", S.link("View rate card"), "Use link button for a single link to another page."),
    ]))
    S.page("components/breadcrumb.html", "Breadcrumb", b, "How to use the Pallet breadcrumb.")


# ---------------------------------------------------------------- Tabs
def build_tabs():
    b = S.intro("Tabs", "Tabs switch between views inside one page, such as all carriers and the ones that need attention.")
    b += S.section("when-to-use", "When to use", S.example("Views inside a page",
        tabs([tab("All", 8, True), tab("Active", 5), tab("Need attention", 3)]),
        S.points("Use tabs to switch between views of related content on the same page.",
                 "Never use tabs to move to another page. Use the side nav or a link for that.")))

    b += S.section("anatomy", "Anatomy", S.anatomy(
        tabs([tab("All", 8, True), tab("Active", 5)]),
        [{"n": 1, "sel": ".pallet-tab:first-child span:not(.pallet-badge-counter)", "side": "top", "frac": 0.5},
         {"n": 2, "sel": ".pallet-tab:first-child .pallet-badge-counter", "side": "top", "frac": 0.5},
         {"n": 3, "sel": ".pallet-tab:first-child", "side": "bottom", "frac": 0.3},
         {"n": 4, "sel": ".pallet-tabs", "side": "bottom", "frac": 0.85}],
        ".pallet-tabs",
        ["The label says what people will see, in label-medium.",
         "The optional badge counter shows how many items are in that view.",
         "The selected tab has a 2px blue line under it.",
         "A 1px line runs under all the tabs."]))

    def cell(selected):
        def make(i):
            st = STATE_KEYS4[i]
            return tabs([tab("Active", 5, selected, state=st if st in ("hover", "focus") else None, disabled=st == "disabled")], "State")
        return make
    b += S.section("states", "States", S.example("Tab states", S.states_grid(["Default", "Hover", "Focus", "Disabled"], [("Unselected", cell(False)), ("Selected", cell(True))]),
        "Each tab has default, hover, focus and disabled states, and can be selected or not."))

    b += S.section("variants", "Variants and properties", S.variants("Label, badge and icon", [[("Label", tabs([tab("All", selected=True)], "Label only")), ("With badge", tabs([tab("Active", 5, selected=True)], "With badge")), ("With icon", tabs([tab("Rate cards", selected=True, ic="receipt_long")], "With icon"))]]) + S.props_table([
        ["Type and state", "Type can be selected or unselected, with default, hover, focus and disabled states.", "Use <code>aria-selected</code> on each <code>role=\"tab\"</code> button. Add <code>disabled</code> for the disabled state."],
        ["Show badge", "This shows a badge counter after the label.", "Add a <code>.pallet-badge-counter</code> span."],
        ["Show icon and Swap icon", "These add an icon before the label and change it.", "Add a <code>.pallet-icon</code> span before the label."],
    ]))

    b += S.section("content", "Content", S.example("Labels", tabs([tab("Details", selected=True), tab("Rate cards"), tab("Activity")], "Carrier details"),
        S.points("Write each label in one or two words.", "Say what view people will see, such as Rate cards, not a vague word such as More.")))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Keyboard", "Press <kbd>Tab</kbd> to reach the selected tab. The arrow keys move to the next tab and show its view, and <kbd>Home</kbd> and <kbd>End</kbd> jump to the first and last tab. Load <code>tabs.js</code> for this."),
        ("Screen reader", "People hear the tab, whether it is selected and its position, such as \"Active, tab, 2 of 3\"."),
        ("Build it with", "Use <code>role=\"tablist\"</code> with an <code>aria-label</code>, and <code>role=\"tab\"</code> buttons with <code>aria-selected</code>. Link each tab to its panel with <code>aria-controls</code>."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part and state", "Line", "Text"], [
        ["tab", "None", "text/body"],
        ["tab hover", "None", "text/default"],
        ["tab selected", "border/action, at border-weight/md", "text/default"],
        ["tab focus", "border/focus ring, at border-weight/md", "Same as the state"],
        ["tab disabled", "None", "text/disabled"],
        ["tab list", "border/default, at border-weight/sm", "None"],
    ]) + "<p>Each tab has spacing/md padding above and below, spacing/lg at the sides and spacing/sm between its parts. Labels use label-medium.</p>")

    b += S.section("code", "Use it in code", "<p>Add <code>tabs.js</code> once per page for the arrow keys.</p>" + S.code(f'<script src="{S.CDN}/tabs.js" defer></script>\n' + '''
<div class="pallet-tabs" role="tablist" aria-label="Carrier views">
  <button type="button" class="pallet-tab" role="tab" aria-selected="true" aria-controls="all-panel">
    <span>All</span><span class="pallet-badge-counter">8</span>
  </button>
  <button type="button" class="pallet-tab" role="tab" aria-selected="false" aria-controls="active-panel" tabindex="-1">
    <span>Active</span><span class="pallet-badge-counter">5</span>
  </button>
</div>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Button group", "button-group.html", S.group("View", [("Grid", "grid_view", True), ("Table", "table_rows", False)]), "Use a button group to switch how the same content is shown."),
        ("Side nav", "side-nav.html", f'<div style="width:200px">{nav_item("Carriers", "local_shipping", True)}</div>', "Use the side nav to move to another section."),
    ]))
    S.page("components/tabs.html", "Tabs", b, "How to use Pallet tabs.")


STATE_KEYS4 = [None, "hover", "focus", "disabled"]


# ---------------------------------------------------------------- Pagination
def build_pagination():
    b = S.intro("Pagination", "Pagination splits a long table into pages and lets people move between them.")
    b += S.section("when-to-use", "When to use", S.example("Under a table", mini_table(),
        S.points("Use pagination when a table has more rows than fit on one page.",
                 "Put it right under the table, with no gap, so it reads as part of the table.")))

    b += S.section("anatomy", "Anatomy", S.anatomy(
        frame(pagination(), pad=False),
        [{"n": 1, "sel": ".pallet-pagination__group:first-child .pallet-field", "side": "top", "frac": 0.5},
         {"n": 2, "sel": ".pallet-pagination__group:last-child .pallet-button-icon:nth-child(2)", "side": "top", "frac": 0.5},
         {"n": 3, "sel": ".pallet-pagination__group:last-child .pallet-input-field", "side": "top", "frac": 0.5}],
        ".nav-frame",
        ["Rows per page sets how many rows the table shows.",
         "Button icons move to the first, previous, next and last page. They are disabled when there is nowhere to go.",
         "The page field shows the current page with the page count, and people can type a page number to jump to it."], wide=True))

    b += S.section("content", "Content", S.example("Page count", frame(pagination(page=3), pad=False),
        S.points("Show the current page with the page count, such as Page 3 of 145.",
                 "Keep the rows per page label short and clear about what it does.")))

    b += S.section("variants", "Variants and properties", S.variants("First page and a later page", [[("First page, First and Previous disabled", frame(pagination(page=1), 760, pad=False))], [("A later page", frame(pagination(page=12).replace('aria-disabled="true"', ''), 760, pad=False))]])
        + S.props_table([
            ["Rows per page", "The rows per page part holds the label and a dropdown without a label.", "Use a <code>.pallet-pagination__group</code> with a span and a dropdown."],
            ["Paginator", "The paginator part holds the four button icons, the page field and the page count.", "Use a second <code>.pallet-pagination__group</code>. Add <code>aria-disabled=\"true\"</code> to buttons with nowhere to go."],
        ]))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "Give each button icon an <code>aria-label</code>, such as Next page, and label the page field and the rows per page dropdown."),
        ("Disabled buttons", "Use <code>aria-disabled=\"true\"</code> on the first and previous buttons on page 1, so they stay reachable but do nothing."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part", "Fill", "Border", "Text"], [
        ["pagination", "surface/default", "border/default at the bottom", "text/body"],
    ]) + "<p>Pagination has spacing/md padding above and below and spacing/lg at the sides, with spacing/md between its parts. Text uses label-medium. The buttons are outlined button icons.</p>")

    b += S.section("code", "Use it in code", S.code('''
<div class="pallet-pagination">
  <div class="pallet-pagination__group">
    <span>Rows per page</span>
    <div class="pallet-input-field" style="width:80px"><div class="pallet-dropdown"><div class="pallet-field"><select aria-label="Rows per page"><option>10</option><option>25</option><option>50</option></select><span class="pallet-icon" aria-hidden="true">keyboard_arrow_down</span></div></div></div>
  </div>
  <div class="pallet-pagination__group">
    <button type="button" class="pallet-button-icon pallet-button-icon--outlined" aria-label="Previous page" aria-disabled="true"><span class="pallet-icon" aria-hidden="true">chevron_left</span></button>
    <span>Page</span>
    <div class="pallet-input-field"><div class="pallet-field"><input aria-label="Page" value="1"></div></div>
    <span>of 145</span>
    <button type="button" class="pallet-button-icon pallet-button-icon--outlined" aria-label="Next page"><span class="pallet-icon" aria-hidden="true">chevron_right</span></button>
  </div>
</div>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Button icon", "button-icon.html", S.ibtn("outlined", "chevron_right", "Next page"), "Use outlined button icons to move between pages."),
        ("Dropdown", "dropdown.html", IG.dropdown_closed("Origin site", "Gurugram FC-1", show_label=False, width=200, live=False), "Use a dropdown for rows per page."),
    ]))
    S.page("components/pagination.html", "Pagination", b, "How to use Pallet pagination.")


# ---------------------------------------------------------------- Stepper
def build_stepper():
    b = S.intro("Stepper", "A stepper shows the steps of a longer task and where people are in it, such as adding a new site.")
    steps = ["Details", "Address", "Hours and capacity", "Carriers"]
    b += S.section("when-to-use", "When to use", S.example("A task in a fixed order", frame(stepper(steps, 1), 560),
        S.points("Use a stepper for a task of three or more steps that always run in the same order.",
                 "Leave it out when the steps change based on people's answers, because the count would be wrong.")))

    b += S.section("states", "States", S.example("Step states", frame(stepper(["Done", "Current", "Error", "Not started", "Disabled"], 1, "Step states", {2: "error", 4: "disabled"}), 760),
        S.points("A step can be done, current, not started, in error or disabled.",
                 "Done and current steps have a blue bar. The current step's label is in label-semibold.",
                 "An error step has a red bar and red label. Use it when a step people already passed has a problem to fix.",
                 "A disabled step has a grey bar and label. Use it for a step that doesn't apply, such as Carriers for a site that isn't live yet.")))

    b += S.section("variants", "Variants and properties", S.variants("With and without headings", [[("With headings", frame(stepper(["Details", "Address", "Hours", "Carriers"], 1, "With headings"), 560))],
        [("Without headings", frame('<ol class="pallet-stepper" aria-label="Without headings">' + "".join(f'<li{a}><span class="pallet-visually-hidden">{s}</span></li>' for s, a in [("Details", ' class="is-done"'), ("Address", ' aria-current="step"'), ("Hours", ""), ("Carriers", "")]) + "</ol>", 560))]]) + S.props_table([
        ["Type", "Type can be default (not started), active (current), filled (done), error or disabled.", "Add <code>aria-current=\"step\"</code> to the current step, and <code>is-done</code>, <code>is-error</code> or <code>is-disabled</code> to the others."],
        ["Show heading", "This shows or hides the step label under the bar.", "Leave out the text only when the step names are shown elsewhere."],
    ]))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "Use an ordered list with an <code>aria-label</code> that names the task, such as Add a site."),
        ("Current step", "Mark the current step with <code>aria-current=\"step\"</code>, and say which step people are on in text too, such as Step 2 of 4."),
        ("Errors", "Colour alone doesn't explain an error. Say what went wrong in the step's form, and add it to the step label for screen readers, such as Address, has an error."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part and state", "Bar", "Label"], [
        ["not started", "border/default", "text/body, label-regular"],
        ["current", "surface/action", "text/default, label-semibold"],
        ["done", "surface/action", "text/default, label-regular"],
        ["error", "surface/error", "text/error, label-regular"],
        ["disabled", "surface/disabled", "text/disabled, label-regular"],
    ]) + "<p>Each bar is 8px tall with radius/full ends. Steps are spacing/md apart, with spacing/sm between the bar and the label.</p>")

    b += S.section("code", "Use it in code", S.code('''
<ol class="pallet-stepper" aria-label="Add a site">
  <li class="is-done">Details</li>
  <li aria-current="step">Address</li>
  <li>Hours and capacity</li>
  <li>Carriers</li>
</ol>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Tabs", "tabs.html", tabs([tab("Details", selected=True), tab("Activity")], "Related tabs"), "Use tabs when people can move between views in any order."),
    ]))
    S.page("components/stepper.html", "Stepper", b, "How to use the Pallet stepper.")


def build_all():
    build_side_nav()
    build_logo()
    build_header()
    build_breadcrumb()
    build_tabs()
    build_pagination()
    build_stepper()
