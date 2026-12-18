"""Build the Pallet documentation site into the repo root.

Run from the repo root:  python3 scripts/build_tokens.py && python3 scripts/build_site.py
"""
import html
import json
import re
from pathlib import Path

from brands import brand

ROOT = Path(__file__).resolve().parent.parent
VERSION = "0.1.3"
FIGMA = "https://www.figma.com/design/ME7OKQgKS7rRMrIN3tU7XL/Pallet-Design-System"
GITHUB_ORG = "palletds"  # GitHub organisation that holds the repo. jsDelivr builds the CDN address from it.
GITHUB = f"https://github.com/{GITHUB_ORG}/pallet"
TOOLS = ('<ul class="tool-logos" aria-label="AI tools">'
         + "".join(f'<li>{brand(k, 24 if k == "v0" else 20)}<span{" class=\"pallet-visually-hidden\"" if k == "v0" else ""}>{n}</span></li>' for k, n in [("claude", "Claude"), ("cursor", "Cursor"), ("v0", "v0")])
         + "</ul>")
CDN = f"https://cdn.jsdelivr.net/gh/{GITHUB_ORG}/pallet@v{VERSION}/dist"
SITE = "https://pallet.mayankjaindesign.com"

TOKENS = {r[1]: r for r in json.loads((ROOT / "tokens" / "figma-export.json").read_text())}

# ---------------------------------------------------------------- navigation
NAV = [
    ("Getting started", [("Using Pallet", "start.html"), ("Using Pallet with AI", "ai.html")]),
    ("Foundations", [("Colour", "foundations/colour.html"),
                     ("Typography", "foundations/typography.html"),
                     ("Spacing and size", "foundations/spacing.html")]),
    ("Actions", [("Button", "components/button.html"),
                 ("Destructive button", "components/destructive-button.html"),
                 ("Link button", "components/link-button.html"),
                 ("Button icon", "components/button-icon.html"),
                 ("Button group", "components/button-group.html")]),
    ("Inputs", [("Input field", "components/input-field.html"),
                ("Text area", "components/text-area.html"),
                ("Dropdown", "components/dropdown.html")]),
    ("Selection", [("Checkbox", "components/checkbox.html"),
                   ("Radio", "components/radio.html"),
                   ("Switch", "components/switch.html")]),
    ("Navigation", [("Side nav", "components/side-nav.html"),
                    ("Logo", "components/logo.html"),
                    ("Header", "components/header.html"),
                    ("Breadcrumb", "components/breadcrumb.html"),
                    ("Tabs", "components/tabs.html"),
                    ("Pagination", "components/pagination.html"),
                    ("Stepper", "components/stepper.html")]),
    ("Feedback", [("Status badge", "components/status-badge.html"),
                  ("Badge counter", "components/badge-counter.html"),
                  ("Snackbar", "components/snackbar.html"),
                  ("Progress bar", "components/progress-bar.html"),
                  ("Empty state", "components/empty-state.html")]),
    ("Data display", [("Table", "components/table.html"),
                      ("Card", "components/card.html"),
                      ("KPI card", "components/kpi-card.html"),
                      ("Key value", "components/key-value.html"),
                      ("List", "components/list.html"),
                      ("Avatar", "components/avatar.html"),
                      ("Page heading", "components/page-heading.html"),
                      ("Icon item", "components/icon-item.html"),
                      ("Separator", "components/separator.html")]),
    ("Overlays", [("Modal", "components/modal.html"),
                  ("Drawer", "components/drawer.html")]),
]

# Material Symbols icon shown before each group heading in the side menu
NAV_ICONS = {"Getting started": "flag", "Foundations": "palette",
             "Actions": "touch_app", "Inputs": "edit_note", "Selection": "check_box", "Navigation": "explore", "Feedback": "notifications", "Data display": "table_chart", "Overlays": "layers", "Other components": "widgets"}


# Other names people search by, so "toast" finds Snackbar and "select" finds Dropdown.
SEARCH_KEYWORDS = {
    "start.html": "install setup cdn react vue framework license getting started",
    "ai.html": "ai llm prompt claude cursor v0 emergent llms.txt",
    "foundations/colour.html": "color colour tokens palette surface text border",
    "foundations/typography.html": "type font text heading body label",
    "foundations/spacing.html": "space spacing padding gap size radius",
    "components/button.html": "cta primary secondary action submit",
    "components/destructive-button.html": "delete remove danger red",
    "components/link-button.html": "link anchor text button",
    "components/button-icon.html": "icon button more kebab close",
    "components/button-group.html": "segmented toggle group view",
    "components/input-field.html": "text input textbox form label field search",
    "components/text-area.html": "textarea multiline notes comment",
    "components/dropdown.html": "select combobox picker options menu",
    "components/checkbox.html": "check tick multi select",
    "components/radio.html": "radio button option single choice",
    "components/switch.html": "toggle on off setting",
    "components/side-nav.html": "sidebar navigation menu app shell left nav",
    "components/logo.html": "brand account switcher workspace",
    "components/header.html": "top bar app bar topbar",
    "components/breadcrumb.html": "path trail",
    "components/tabs.html": "tab bar segmented",
    "components/pagination.html": "pages paging next previous",
    "components/stepper.html": "steps wizard progress multi step",
    "components/status-badge.html": "tag chip pill label status",
    "components/badge-counter.html": "count number notification badge",
    "components/snackbar.html": "toast notification message alert",
    "components/progress-bar.html": "loader loading progress meter",
    "components/empty-state.html": "no data zero state blank no results",
    "components/table.html": "data grid rows columns sort bulk action select",
    "components/card.html": "panel container box tile",
    "components/kpi-card.html": "metric stat number dashboard",
    "components/key-value.html": "details description list label value",
    "components/list.html": "rows items list",
    "components/avatar.html": "profile user initials photo",
    "components/page-heading.html": "title page header actions",
    "components/icon-item.html": "icon label meta",
    "components/separator.html": "divider line hr rule",
    "components/modal.html": "dialog popup confirm backdrop",
    "components/drawer.html": "side panel sheet slide over",
}


def page(path, title, body, description, home=False, root=False):
    depth = path.count("/")
    up = "/" if root else "../" * depth
    full_title = "Pallet design system" if title == "Pallet design system" else title + " | Pallet design system"
    nav = []
    for group, links in NAV:
        items = []
        for label, href in links:
            current = ' aria-current="page"' if href == path else ""
            kw = SEARCH_KEYWORDS.get(href, "")
            items.append(f'<li><a href="{up}{href}"{current} data-keywords="{group.lower()} {kw}">{label}</a></li>')
        nav.append(f'<div class="nav-group"><p class="nav-heading"><span class="pallet-icon" aria-hidden="true">{NAV_ICONS[group]}</span>{group}</p><ul>{"".join(items)}</ul></div>')
    search = ('<div class="nav-search" role="search"><div class="pallet-field">'
              '<span class="pallet-icon" aria-hidden="true">search</span>'
              '<input type="search" class="nav-search__input" aria-label="Search guides" placeholder="Search guides" autocomplete="off" spellcheck="false">'
              '</div></div>')
    empty = '<p class="nav-empty" hidden>No guides match. Try another word, such as table or modal.</p>'
    nav_html = search + "".join(nav) + empty
    top = 'waybill' if path == 'waybill.html' else 'moodboard' if path == 'moodboard.html' else ('' if home else 'guides')
    toc = ""
    if not home:
        heads = re.findall(r'<section id="([^"]+)"><h2>(.*?)</h2>', body)
        if len(heads) > 2:
            toc = '<nav class="toc" aria-label="On this page"><p class="toc-title">On this page</p><ul>' + "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", t)}</a></li>' for i, t in heads) + '</ul></nav>'
    guide_bar = ""
    flat = [(l, h) for _, links in NAV for l, h in links]
    idx = next((i for i, (_, h) in enumerate(flat) if h == path), None)
    if idx is not None and not home:
        def side(i, cls, icon_name, label_word):
            if i < 0 or i >= len(flat):
                return f'<span class="guide-bar__{cls}"></span>'
            l, h = flat[i]
            ic = f'<span class="pallet-icon" aria-hidden="true">{icon_name}</span>'
            inner = (ic + f'<span class="guide-bar__text"><small>{label_word}</small><span class="guide-bar__label">{l}</span></span>') if cls == "prev" else (f'<span class="guide-bar__text"><small>{label_word}</small><span class="guide-bar__label">{l}</span></span>' + ic)
            return f'<a class="guide-bar__{cls}" href="{up}{h}">{inner}</a>'
        guide_bar = ('<nav class="guide-bar" aria-label="Previous and next guide">'
                     + side(idx - 1, "prev", "chevron_left", "Previous")
                     + side(idx + 1, "next", "chevron_right", "Next")
                     + '</nav>')
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{"Pallet design system" if title == "Pallet design system" else title + " | Pallet design system"}</title>
<meta name="claude:search" content="Documentation site for Pallet, a design system for enterprise fulfillment software. People read component guides with live examples, browse colour, type and spacing tokens, and copy HTML snippets. It looks like a white docs site with a left sidebar, similar to other public design system sites.">
<meta name="description" content="{html.escape(description)}">
<link rel="icon" href="{up}assets/logo/pallet-logo.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Pallet design system">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{SITE}/{"" if path == "index.html" else path}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The Carriers screen from Waybill, built with Pallet">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20,400,0..1,0&display=block">
<link rel="stylesheet" href="{up}dist/tokens.css">
<link rel="stylesheet" href="{up}dist/typography.css">
<link rel="stylesheet" href="{up}dist/actions.css">
<link rel="stylesheet" href="{up}dist/components.css">
<script src="{up}dist/button-group.js" defer></script>
<script src="{up}dist/dropdown.js" defer></script>
<script src="{up}dist/checkbox.js" defer></script>
<script src="{up}dist/tabs.js" defer></script>
<script src="{up}dist/table.js" defer></script>
<script src="{up}dist/overlay.js" defer></script>
<script src="{up}dist/menu.js" defer></script>
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <a class="brand" href="{up}index.html"><img src="{up}assets/logo/pallet-logo.svg" alt="" width="28" height="28"><span>Pallet</span></a>
  <span class="version">Version {VERSION}</span>
  <nav class="header-links" aria-label="Site">
    <a href="{up}start.html"{' aria-current="page"' if top == 'guides' else ''}>Guides</a>
    <a href="{up}waybill.html"{' aria-current="page"' if top == 'waybill' else ''}>Waybill</a>
    <a href="{up}moodboard.html"{' aria-current="page"' if top == 'moodboard' else ''}>Moodboard</a>
  </nav>
  <button type="button" class="pallet-button-icon pallet-button-icon--transparent menu-toggle" aria-expanded="false" aria-controls="site-menu" aria-label="Open menu"><span class="pallet-icon" aria-hidden="true">menu</span></button>
  <div class="header-external">
    <a class="pallet-link-button" href="{FIGMA}">{brand("figma")}<span>Figma file</span><span class="pallet-visually-hidden">, opens in a new tab</span><span class="pallet-icon" aria-hidden="true">open_in_new</span></a>
    <a class="pallet-link-button" href="{GITHUB}">{brand("github")}<span>GitHub</span><span class="pallet-visually-hidden">, opens in a new tab</span><span class="pallet-icon" aria-hidden="true">open_in_new</span></a>
  </div>
</header>
<div id="site-menu" class="mobile-menu" hidden>
  <nav class="mobile-menu__top" aria-label="Site">
    <a href="{up}start.html"{' aria-current="page"' if top == 'guides' else ''}>Guides</a>
    <a href="{up}waybill.html"{' aria-current="page"' if top == 'waybill' else ''}>Waybill</a>
    <a href="{up}moodboard.html"{' aria-current="page"' if top == 'moodboard' else ''}>Moodboard</a>
    <a class="mobile-menu__ext" href="{FIGMA}">{brand("figma")}<span>Figma file</span><span class="pallet-visually-hidden">, opens in a new tab</span><span class="pallet-icon" aria-hidden="true">open_in_new</span></a>
    <a class="mobile-menu__ext" href="{GITHUB}">{brand("github")}<span>GitHub</span><span class="pallet-visually-hidden">, opens in a new tab</span><span class="pallet-icon" aria-hidden="true">open_in_new</span></a>
  </nav>
  <nav class="sidebar mobile-menu__guides" aria-label="Guides">{nav_html}</nav>
</div>
<div class="{'home-layout' if home else 'layout'}{'' if (home or toc) else ' no-toc'}">
  {'' if home else '<nav class="sidebar" aria-label="Main navigation">' + nav_html + '</nav>'}
  <main id="main" class="content">
{body}
<footer class="site-footer"><p class="site-footer__license">Pallet is free for personal and other noncommercial use under the <a href="{GITHUB}/blob/main/LICENSE">PolyForm Noncommercial License</a>. Commercial use needs a paid license, which you can get by emailing <a href="mailto:mayankjain1717@gmail.com">mayankjain1717@gmail.com</a>.</p></footer>
  </main>
  {toc}
</div>
{guide_bar}
<script src="{up}assets/anatomy.js" defer></script>
<script src="{up}assets/toc.js" defer></script>
<script src="{up}assets/frames.js" defer></script>
<script src="{up}assets/copy.js" defer></script>
<script src="{up}assets/menu.js" defer></script>
<script src="{up}assets/search.js" defer></script>
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    doc = re.sub(r'<a ((?:(?!>)[^>])*?)href="(https?://[^"]+)"', lambda m: m.group(0) if 'target=' in m.group(1) else f'<a {m.group(1)}href="{m.group(2)}" target="_blank" rel="noopener"', doc)
    out.write_text(doc)


# ---------------------------------------------------------------- helpers
def icon(name):
    return f'<span class="pallet-icon" aria-hidden="true">{name}</span>'


def btn(kind, typ, label, left=None, right=None, state=None, disabled=False, attrs=""):
    cls = f"pallet-{kind} pallet-{kind}--{typ}"
    if state:
        cls += f" is-{state}"
    dis = ' aria-disabled="true"' if disabled else ""
    inner = (icon(left) if left else "") + f"<span>{label}</span>" + (icon(right) if right else "")
    return f'<button type="button" class="{cls}"{dis}{attrs}>{inner}</button>'


def ibtn(typ, name, label, state=None, disabled=False):
    cls = f"pallet-button-icon pallet-button-icon--{typ}" + (f" is-{state}" if state else "")
    dis = ' aria-disabled="true"' if disabled else ""
    return f'<button type="button" class="{cls}" aria-label="{label}" title="{label}"{dis}>{icon(name)}</button>'


def link(label, left=None, right=None, state=None, href="#", disabled=False):
    cls = "pallet-link-button" + (f" is-{state}" if state else "")
    inner = (icon(left) if left else "") + f"<span>{label}</span>" + (icon(right) if right else "")
    if disabled:
        return f'<button type="button" class="{cls}" aria-disabled="true">{inner}</button>'
    return f'<a class="{cls}" href="{href}">{inner}</a>'


_group_id = [0]

TABS_DEMO = '<div class="pallet-tabs" role="tablist"><button type="button" class="pallet-tab" role="tab" aria-selected="true">All<span class="pallet-badge-counter">8</span></button><button type="button" class="pallet-tab" role="tab" aria-selected="false">Active<span class="pallet-badge-counter">5</span></button></div>'
RADIO_DEMO = '<div class="related-radios"><label class="pallet-radio"><input type="radio" name="rel-site" checked><span>Own warehouse</span></label><label class="pallet-radio"><input type="radio" name="rel-site"><span>3PL partner</span></label></div>'


def option(label, ic=None, checked=False, state=None, disabled=False, name=None, icon_only=False):
    _group_id[0] += 1
    name = name or f"demo-{_group_id[0]}"
    cls = "pallet-button-group__option" + (f" is-{state}" if state else "")
    attrs = (" checked" if checked else "") + (" disabled" if disabled else "")
    text = f'<span class="pallet-visually-hidden">{label}</span>' if icon_only else f"<span>{label}</span>"
    title = f' title="{label}"' if icon_only else ""
    return (f'<label class="{cls}"{title}><input type="radio" name="{name}"{attrs}>'
            f'{icon(ic) if ic else ""}{text}</label>')


def group(group_label, opts, icon_only=False):
    _group_id[0] += 1
    name = f"group-{_group_id[0]}"
    cls = "pallet-button-group" + (" pallet-button-group--icon" if icon_only else "")
    inner = "".join(option(l, i, c, name=name, icon_only=icon_only) for l, i, c in opts)
    return f'<fieldset class="{cls}"><legend class="pallet-visually-hidden">{group_label}</legend>{inner}</fieldset>'


def example(title, stage, caption, cls=""):
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return (f'<figure class="example"><h3 class="example-title">{title}</h3>'
            f'<div class="stage {cls}">{stage}</div>{cap}</figure>')


def variants(title, rows, cls=""):
    """Variants shown side by side, each with a short heading above it inside the card.
    rows: a list of rows, each a list of (heading, html)."""
    body = "".join('<div class="variant-row">' + "".join(
        ('<div class="variant-cell">' + ('' if h == title else f'<span class="variant-label">{h}</span>') + f'{html}</div>') for h, html in row) + "</div>" for row in rows)
    return example(title, f'<div class="variant-rows">{body}</div>', "", ("top " + cls).strip())


def points(*items):
    """A long caption broken into short points. Each item is a full sentence or two."""
    return '<ul class="caption-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def a11y(rows):
    """Accessibility notes as short labelled rows. rows: (label, sentence)."""
    keys = {"Tab": "keyboard_tab", "Space": "space_bar", "Enter": "keyboard_return"}
    def key(m):
        name = m.group(1)
        return f'<kbd><span class="pallet-icon" aria-hidden="true">{keys[name]}</span>{name}</kbd>'
    rows = [(k, re.sub(r"<kbd>(Tab|Space|Enter)</kbd>", key, v)) for k, v in rows]
    items = "".join(f'<div class="a11y-row"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)
    return f'<dl class="a11y-list">{items}</dl>'


def section(sid, title, inner):
    return f'<section id="{sid}"><h2>{title}</h2>{inner}</section>'


def table(headers, rows, cls=""):
    head = "".join(f"<th scope=\"col\">{h}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table class="{cls}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def tok(name):
    """Token name plus its CSS variable, for token tables."""
    if name in ("None", "Same as the type", "Same as the option") or name not in TOKENS:
        return name
    var = TOKENS[name][4].replace("var(", "").replace(")", "")
    return f"{name}<br><code>{var}</code>"


_code_id = [0]


def code(snippet, label="Copy code"):
    _code_id[0] += 1
    cid = f"code-{_code_id[0]}"
    return (f'<div class="code-block"><div class="code-head"><button type="button" class="pallet-button pallet-button--transparent code-copy" data-copy="{cid}">'
            f'<span class="pallet-icon" aria-hidden="true">content_copy</span><span>{label}</span></button></div>'
            f'<pre id="{cid}"><code>{html.escape(snippet.strip())}</code></pre></div>')


def anatomy(figure_html, marks, outer, notes, wide=False):
    data = html.escape(json.dumps({"outer": outer, "marks": marks}))
    items = "".join(f"<li>{n}</li>" for n in notes)
    return (f'<div class="anatomy{" anatomy--wide" if wide else ""}"><div class="anatomy-figure" data-anatomy="{data}">'
            f'<div class="anatomy-zoom">{figure_html}</div></div>'
            f'<ol class="anatomy-notes">{items}</ol></div>')


def states_grid(cols, rows):
    head = '<div class="grid-head"></div>' + "".join(f'<div class="grid-head">{c}</div>' for c in cols)
    body = ""
    for label, make in rows:
        body += f'<div class="grid-label">{label}</div>' + "".join(f'<div class="grid-cell">{make(i)}</div>' for i in range(len(cols)))
    return f'<div class="states-grid" style="--cols:{len(cols)}">{head}{body}</div>'


def related(text):
    return f"<p>{text}</p>"


def related_list(items, note=""):
    """Related components, each with a small live example. items: (name, href, example_html, sentence)."""
    rows = "".join(
        f'<li class="related-item"><div class="related-demo" inert>{demo}</div>'
        f'<div class="related-text"><a class="related-name" href="{href}">{name}</a><p>{sentence}</p></div></li>'
        for name, href, demo, sentence in items)
    return f'<ul class="related-list">{rows}</ul>' + (f"<p>{note}</p>" if note else "")


def intro(title, lead):
    return f'<h1 class="page-title">{title}</h1><p class="lead">{lead}</p>'


STATES = ["default", "hover", "pressed", "focus", "disabled"]
STATE_LABELS = ["Default", "Hover", "Pressed", "Focus", "Disabled"]
# Button group options have no pressed state.
GROUP_STATES = ["default", "hover", "focus", "disabled"]
GROUP_LABELS = ["Default", "Hover", "Focus", "Disabled"]


def state_btn(kind, typ, label, i, left=None):
    s = STATES[i]
    return btn(kind, typ, label, left=left,
               state=s if s in ("hover", "pressed", "focus") else None, disabled=(s == "disabled"))


def rel(path):
    """Link from a component page to another page."""
    return path


# ---------------------------------------------------------------- getting started
def build_index():
    body = intro("Using Pallet", "Pallet is a design system for enterprise software that runs fulfillment, such as carriers, rate cards and warehouses. This page shows what is in it, and how to use it in Figma, in code and with AI tools.")

    body += section("whats-in", "What is in this version", """
<ul class="rules">
<li>Version 0.1 has the foundations, which are colour, typography, and spacing and size.</li>
<li>It has 33 components in seven families: actions, inputs, selection, navigation, feedback, data display and overlays.</li>
<li>Every component has a guide with live examples, and CSS you can use in your own pages today.</li>
<li>The Waybill screens on this site are built only from these components, so they show how the parts fit together.</li>
</ul>""")
    body += section("figma", "Use Pallet in Figma", f"""
<ul class="rules">
<li>Open the <a class="pallet-link-button inline" href="{FIGMA}">Pallet Figma file</a> to see every component, its variants and its guide.</li>
<li>Read the Start here page in the file first. It shows where everything is and how the component pages are laid out.</li>
<li>Duplicate the whole file into your drafts, or turn it on as a library for your team.</li>
<li>Change components through their properties, such as Type, State and Label, and avoid detaching them, so your screens keep getting updates.</li>
<li>Anything you change in your copy stays in your copy. The original file only changes when a new version of Pallet is released.</li>
</ul>""")

    # Code
    scripts = [
        ("Button group", "button-group.js", "Moves between options with the arrow keys."),
        ("Dropdown", "dropdown.js", "Turns a native select into Pallet's field and menu."),
        ("Checkbox", "checkbox.js", "Keeps a parent checkbox in step with the options under it."),
        ("Tabs", "tabs.js", "Moves between tabs with the arrow keys, Home and End."),
        ("Table", "table.js", "Selects rows and shows the bulk action bar."),
        ("Modal and drawer", "overlay.js", "Opens and closes the overlay, and moves focus into it."),
        ("Menu button", "menu.js", "Opens a menu from a button, such as the account menu on the logo in the side nav."),
    ]
    body += section("code", "Use Pallet in code", f"""
<ol class="use-codesteps">
<li><h3>Link the stylesheets</h3><p>You don't need to install anything. Add the fonts and Pallet's stylesheets to the <code>&lt;head&gt;</code> of your page, starting with the tokens.</p>
{code(f'''
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20,400,0..1,0">
<link rel="stylesheet" href="{CDN}/tokens.css">
<link rel="stylesheet" href="{CDN}/typography.css">
<link rel="stylesheet" href="{CDN}/actions.css">
<link rel="stylesheet" href="{CDN}/components.css">
''')}</li>
<li><h3>Write HTML with Pallet's classes</h3><p>Every Waybill screen on this site is built this way, so you can open one and copy its markup.</p>
<div class="use-coderesult">{code('''
<button type="button" class="pallet-button pallet-button--filled">
  <span class="pallet-icon" aria-hidden="true">add</span>
  <span>Add carrier</span>
</button>
''')}<div class="use-result"><span class="use-result__label">Result</span>{btn("button", "filled", "Add carrier", left="add")}</div></div></li>
<li><h3>Add scripts for the parts that move</h3><p>Some components need a small script for keyboard and selection behaviour. Add the ones you use at the end of the <code>&lt;body&gt;</code>, from the same address as the stylesheets.</p>
{code(f'''
<script src="{CDN}/tabs.js" defer></script>
''')}
{table(["Component", "Script", "What it does"], [[c, f"<code>{f}</code>", d] for c, f, d in scripts])}</li>
</ol>
<p>The version number in the address, such as <code>@v{VERSION}</code>, keeps your screens on that release. Updates only reach your project when you change the number yourself.</p>""")

    body += section("frameworks", "Use Pallet in React and other frameworks", f"""
<ul class="rules">
<li>Pallet is CSS and a few small scripts, so it works in React, Vue, Svelte and Angular without a separate package.</li>
<li>Load the stylesheets and scripts once, in the page that holds your app, such as <code>index.html</code>.</li>
<li>Write Pallet's markup in your components. In React, use <code>className</code> instead of <code>class</code>.</li>
<li>The scripts set up dropdowns, tabs, tables and checkbox groups on their own when your app adds them, so you don't need to call anything when a component appears.</li>
<li>When your code changes a dropdown's value or options, call <code>Pallet.dropdown.update(select)</code> so the field shows the change. Pallet does this for you when someone picks an option.</li>
<li>When your code checks table rows, call <code>Pallet.table.update(block)</code> so the header checkbox and the bulk action bar follow.</li>
<li>Don't rebuild these components yourself. The scripts already handle the keyboard and screen readers.</li>
</ul>
{code('''
function ServiceField({ value, onChange }) {
  const select = useRef(null);
  // Show a value that was set in code, not picked from the menu.
  useEffect(() => { window.Pallet?.dropdown.update(select.current); }, [value]);
  return (
    <div className="pallet-input-field">
      <label className="pallet-label" htmlFor="service">Service type</label>
      <div className="pallet-dropdown">
        <div className="pallet-field">
          <select id="service" ref={select} value={value} onChange={(e) => onChange(e.target.value)}>
            <option value="surface">Surface</option>
            <option value="air">Air</option>
            <option value="express">Express</option>
            <option value="same-day">Same day</option>
            <option value="next-day">Next day</option>
          </select>
          <span className="pallet-icon" aria-hidden="true">keyboard_arrow_down</span>
        </div>
      </div>
    </div>
  );
}
''')}""")

    # AI
    header = (f'<div class="mock-row" style="width:100%"><span class="pallet-h5" style="margin-right:auto">Carriers</span>'
              f'{btn("button", "outlined", "Import CSV", left="upload")}{btn("button", "filled", "Add carrier", left="add")}</div>')
    body += section("ai", "Use Pallet with an AI tool", f"""
<div class="use-ai">
<div class="use-ai__part"><span class="use-result__label">You paste the prompt</span><div class="use-prompt"><p>Use the Pallet design system to build this screen.</p><p>Read {SITE}/llms-full.txt first. Before you write code, list each Pallet component you'll use and the rules from its guide.</p><p>The screen I want: a Carriers page with a table of carriers, and Import CSV and Add carrier buttons in the header.</p></div></div>
<div class="use-ai__part"><span class="use-result__label">The tool builds it with Pallet</span><div class="use-ai__result" inert>{header}</div></div>
</div>
<p>Claude, Cursor and v0 can all draft screens this way. <a class="pallet-link-button inline" href="ai.html">Using Pallet with AI</a> has the full prompt and a checklist for reviewing what the tool makes.</p>""")

    body += section("rules", "Rules for using Pallet", """
<ul class="rules">
<li>Use the semantic tokens in your own CSS, such as <code>var(--pallet-surface-action)</code>, instead of copying hex values. If a colour changes in a future version, your screens follow it.</li>
<li>Don't edit Pallet's files. Load Pallet's stylesheets first and your own after them.</li>
<li>To change a Pallet component, add your own class to it and style that, such as <code>.dl-nav.pallet-side-nav</code>, instead of relying on the order of the files.</li>
<li>Don't change a component's size, padding or colour. Change the container around it.</li>
<li>Keep one filled button per page, for the main action.</li>
<li>Pair every status colour with a word, so the meaning never depends on colour alone.</li>
<li>Write labels, titles and buttons in sentence case.</li>
<li>Follow the guide for each component before you add your own variations.</li>
</ul>""")
    body += section("updates", "How Pallet changes", """
<ul class="rules">
<li>Figma is the source for every value in Pallet. A change starts as an edit to a Figma variable or component.</li>
<li>The change is then exported to the CSS files in the GitHub repository and released as a new version.</li>
<li>Each release has a note on what was added, changed and fixed. The notes are on the Changelog page in the Figma file.</li>
</ul>
<p>Only the Pallet team can change the Figma file or the repository.</p>""")
    body += section("license", "License", f"""
<ul class="rules">
<li>Pallet is free for personal use and other noncommercial purposes, such as study, research, nonprofits and government work. This covers the Figma file, the CSS and the guides.</li>
<li>Any commercial use needs a paid license. That includes using Pallet in a product you sell, in client work, or in a company's own tools.</li>
<li>To buy a commercial license, email <a href="mailto:mayankjain1717@gmail.com">mayankjain1717@gmail.com</a> with your company name and what you plan to build.</li>
<li>The full terms are the <a href="{GITHUB}/blob/main/LICENSE">PolyForm Noncommercial License 1.0.0</a>, in the LICENSE file on GitHub.</li>
</ul>""")
    page("start.html", "Using Pallet", body, "How to use the Pallet design system in Figma, in code and with AI tools.")


# ---------------------------------------------------------------- foundations
def colour_order(item):
    # Greys first, then the dark greys, then each colour family from lightest to strongest.
    name = item[0].split("/", 1)[1]
    families = {"action": 2, "focus": 2, "selected": 2.5, "error": 3, "success": 4, "warning": 5}
    fam = next((f for f in families if name.startswith(f)), None)
    if fam is None:
        return (1 if name in ("inverse", "overlay") else 0, 0, name)
    steps = ["-subtle", "", "-hover", "-pressed", "-strong", "-stronger"]
    rest = name[len(fam):]
    return (families[fam], steps.index(rest) if rest in steps else 9, name)


def build_colour():
    groups = {}
    for name, (col, n, kind, val, web) in TOKENS.items():
        if kind != "C":
            continue
        groups.setdefault(name.split("/")[0], []).append((name, web.replace("var(", "").replace(")", ""), val))
    intros = {
        "surface": "Surface colours fill backgrounds, from the page itself to a filled button.",
        "text": "Text colours set the colour of words. Use text/default for most text and text/body for supporting text.",
        "border": "Border colours outline fields, cards and outlined buttons, and draw the focus ring.",
        "icons": "Icon colours match the text colour they sit next to, so an icon and its label always look like a pair.",
    }
    body = intro("Colour", "Pallet names each colour by what it is for, such as surface/action for a filled button or text/error for an error message. Pick a colour by its purpose, so it stays right when the palette changes.")
    body += "<p>The raw palette behind these names isn't published. That keeps designs from picking a colour the system doesn't use.</p>"
    for key in ("surface", "text", "border", "icons"):
        rows = []
        for name, var, val in sorted(groups[key], key=colour_order):
            rows.append([f'<span class="swatch" style="background:{val}"></span>', name, f"<code>{var}</code>", f"<code>{val}</code>"])
        body += section(key, key.capitalize(), f"<p>{intros[key]}</p>" + table(["", "Token", "CSS variable", "Value"], rows, "token-table"))
    page("foundations/colour.html", "Colour", body, "Pallet's semantic colour tokens.")


def build_type():
    styles = ["display", "h1", "h2", "h3", "h4", "h5", "body", "body-small", "label-regular", "label-medium", "label-semibold"]
    uses = {
        "display": "Large numbers or a page hero, used rarely.",
        "h1": "The title of a marketing or docs page.",
        "h2": "The title of a page inside the app.",
        "h3": "A large section title.",
        "h4": "A section title inside a page.",
        "h5": "A card, drawer or modal title.",
        "body": "Most reading text, such as descriptions and help text.",
        "body-small": "Small supporting text, such as table captions. This is the smallest text Pallet allows.",
        "label-regular": "Text in fields and table cells.",
        "label-medium": "Button and link labels.",
        "label-semibold": "Button group labels and other short labels that need weight.",
    }
    rows = []
    for s in styles:
        size, lh, w = (TOKENS[f"{s}/{p}"][3] for p in ("font-size", "line-height", "font-weight"))
        rows.append([f'<span class="pallet-{s}">Bhiwandi FC-2</span>', f"{s}<br><code>.pallet-{s}</code>", f"{size}px / {lh}px, weight {w}", uses[s]])
    body = intro("Typography", "Pallet uses IBM Plex Sans for everything. It has clear numbers, which matters in tables full of pincodes and order counts, and it covers many scripts for teams that work across languages.")
    weights = "".join(
        f'<div class="type-weight"><p class="type-weight__name">{n} {w}</p><p style="font-weight:{w}">Carriers, rate cards and fulfillment sites</p><p class="nums" style="font-weight:{w}">1,248 orders shipped at ₹42.50 each</p></div>'
        for n, w in [("Regular", 400), ("Medium", 500), ("SemiBold", 600)])
    body += section("typeface", "Typeface", "<p>Pallet uses three weights of IBM Plex Sans. Regular is for reading text, Medium is for button and link labels, and SemiBold is for headings and short labels that need weight. Code examples on this site use IBM Plex Mono.</p>"
                    f'<div class="type-weights">{weights}</div>')
    body += section("styles", "Text styles", "<p>The scale grows by a ratio of 1.2 from a 16px base, and every size and line height is rounded to a multiple of 4. No text in Pallet is smaller than 14px. Each style below is a text style in Figma and a class in <code>typography.css</code>, so use a style instead of setting a size by hand.</p>"
                    + table(["Sample", "Style and class", "Size, line height and weight", "Use it for"], rows, "type-table"))
    scripts_rows = [("English", "en", "ltr", "Rate card updated for 1,248 pincodes"),
                    ("Hindi", "hi", "ltr", "1,248 पिनकोड के लिए रेट कार्ड अपडेट किया गया"),
                    ("Arabic", "ar", "rtl", "تم تحديث بطاقة الأسعار لـ 1,248 رمزًا بريديًا"),
                    ("Japanese", "ja", "ltr", "1,248件の郵便番号の料金表を更新しました"),
                    ("Russian", "ru", "ltr", "Тарифы обновлены для 1 248 индексов")]
    scripts_html = "".join(f'<div class="script-row"><span class="script-row__name">{n}</span><span lang="{l}" dir="{d}">{t}</span></div>' for n, l, d, t in scripts_rows)
    body += section("scripts", "One family for every script",
                    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400&family=IBM+Plex+Sans+Devanagari:wght@400&family=IBM+Plex+Sans+JP:wght@400&display=swap">'
                    "<p>IBM Plex Sans covers Latin and Cyrillic, and it has sister families for Devanagari, Arabic and Japanese. A Hindi label next to an English one has the same weight and rhythm.</p>"
                    "<p>Set <code>lang</code> on every translated string, so the browser picks the matching Plex family. Arabic also needs <code>dir=\"rtl\"</code>, which mirrors the side nav and the alignment of tables.</p>"
                    f'<div class="script-rows">{scripts_html}</div>')
    nums = [("Bhiwandi FC-2", "₹1,248.00"), ("Gurugram FC-1", "₹42.50"), ("Sriperumbudur FC", "₹11,090.75")]
    nums_html = "".join(f'<div class="num-row"><span>{s}</span><span class="nums">{v}</span></div>' for s, v in nums)
    body += section("numbers", "Numbers that line up",
                    "<p>IBM Plex Sans draws every figure at the same width, so amounts in a table line up digit for digit. Numeric cells still set <code>font-variant-numeric: tabular-nums</code>, so columns stay aligned if the font ever changes.</p>"
                    "<p>IDs such as AWB numbers also turn on the slashed zero with <code>font-variant-numeric: slashed-zero</code>, so 0 and O are never confused on a label.</p>"
                    f'<div class="num-demo"><div class="num-rows">{nums_html}</div><p class="awb">AWB 7800 4012 0090</p></div>')
    page("foundations/typography.html", "Typography", body, "Pallet's type scale and text styles.")


def build_spacing():
    def scale(prefix):
        out = []
        for name, r in TOKENS.items():
            if name.startswith(prefix + "/"):
                out.append((r[3], name, r[4].replace("var(", "").replace(")", "")))
        return sorted(out)

    sp_rows = [[f'<span class="bar" style="width:{v}px"></span>', n, f"<code>{c}</code>", f"{v}px"] for v, n, c in scale("spacing")]
    size_rows = [[n, f"<code>{c}</code>", f"{v}px"] for v, n, c in scale("size")]
    rad_rows = [[f'<span class="radius-sample" style="border-radius:{min(v, 24)}px"></span>', n, f"<code>{c}</code>", "Fully round" if v >= 999 else f"{v}px"] for v, n, c in scale("radius")]
    bw_rows = [[f'<span class="border-sample" style="border-width:{v}px"></span>', n, f"<code>{c}</code>", f"{v}px"] for v, n, c in scale("border-weight")]
    body = intro("Spacing and size", "Every gap, padding, corner and border in Pallet comes from these scales. Using the same steps everywhere is what makes screens built by different people line up.")
    body += section("spacing", "Spacing", "<p>Use spacing for padding inside components and gaps between them. Most screens only need sm, md and lg.</p>" + table(["", "Token", "CSS variable", "Value"], sp_rows, "token-table"))
    body += section("size", "Size", "<p>Size tokens set the minimum height of controls and table rows, so a field and a button placed side by side are the same height.</p>" + table(["Token", "CSS variable", "Value"], size_rows, "token-table"))
    body += section("radius", "Radius", "<p>Buttons and fields use radius/lg. Larger containers, such as cards and the button group track, use radius/xl.</p>" + table(["", "Token", "CSS variable", "Value"], rad_rows, "token-table"))
    body += section("border-weight", "Border weight", "<p>Buttons use border-weight/md. Fields, cards and dividers use border-weight/sm.</p>" + table(["", "Token", "CSS variable", "Value"], bw_rows, "token-table"))
    page("foundations/spacing.html", "Spacing and size", body, "Pallet's spacing, size, radius and border weight tokens.")


# ---------------------------------------------------------------- component pages
def props_table(rows):
    return table(["Property", "What it does", "In code"], rows)


def tokens_table(headers, rows):
    return table(headers, [[r[0]] + [tok(c) for c in r[1:]] for r in rows], "token-table")


def build_button():
    B = lambda *a, **k: btn("button", *a, **k)
    b = intro("Button", "A button runs an action on the current page, such as Add carrier or Import CSV.")
    when = example("Button or link button",
                   B("filled", "Save changes") + link("View rate card", right="open_in_new"),
                   "Save changes updates this screen, so it is a button. View rate card opens a different screen, so it is a link button.")
    when += example("One filled button per page",
                    f'<div class="mock mock-page"><div class="mock-row between"><span class="pallet-h5">Carriers</span><span class="mock-row">{B("outlined", "Import CSV", left="upload")}{B("filled", "Add carrier", left="add")}</span></div><p class="mock-text">8 carriers connected to Acme Retail</p></div>'
                    f'<div class="mock mock-drawer"><span class="pallet-h5">Add a carrier</span><p class="mock-text">Carrier name, pincodes and pickup times go here.</p><div class="mock-row end">{B("outlined", "Cancel")}{B("filled", "Save carrier")}</div></div>',
                    "Add carrier is the one filled button on Carriers, and Import CSV uses outlined. The drawer is a separate area, so Save carrier gets its own filled button. Modals and the header work the same way.", "top")
    when += example("Up to three actions in a row",
                    B("outlined", "Export", left="download") + B("outlined", "Import CSV", left="upload") + B("filled", "Add carrier", left="add") + ibtn("outlined", "more_vert", "More actions"),
                    "Export, Import CSV and Add carrier share the row. A fourth action, such as Archive carrier, moves into the More actions menu.")
    b += section("when-to-use", "When to use", when)
    b += section("anatomy", "Anatomy", anatomy(
        B("filled", "Add carrier", left="add", right="arrow_forward", state="focus"),
        [{"n": 2, "sel": ".pallet-icon:first-child", "side": "top"}, {"n": 3, "sel": "span:not(.pallet-icon)", "side": "top"},
         {"n": 4, "sel": ".pallet-icon:last-child", "side": "top"}, {"n": 1, "sel": "button", "side": "bottom", "frac": 0.62},
         {"n": 5, "sel": "button", "side": "bottom", "frac": 0.08, "ring": True}],
        "button",
        ["The container changes its fill and border with the type and state.", "The left icon is optional. Use it when it helps people scan, like the plus on Add carrier.",
         "The label says what happens when the button is clicked.", "The right icon is optional. Keep it for direction, such as an arrow or a chevron.",
         "The focus ring appears when someone reaches the button with the keyboard."]))
    grid = states_grid(STATE_LABELS, [("Filled", lambda i: state_btn("button", "filled", "Add carrier", i)),
                                      ("Outlined", lambda i: state_btn("button", "outlined", "Add carrier", i)),
                                      ("Transparent", lambda i: state_btn("button", "transparent", "Add carrier", i))])
    st = example("Types and states", grid, "Every type has default, hover, pressed, focus and disabled states. Pressed shows while someone holds the mouse button or key down, and it is one step darker than hover.", "column")
    st += example("When a button has to be disabled",
                  f'<div class="stack">{B("filled", "Create shipment", disabled=True)}<span class="pallet-body-small reason">Add a pickup address first</span></div>',
                  "It is better to keep a button enabled and explain the problem when it is clicked. If it must be disabled, show the reason next to it and keep it reachable by keyboard.")
    b += section("states", "States", st)
    b += section("variants", "Variants and properties", "" + props_table([
        ["Type", "Filled is for the one main action on a page. Outlined and transparent are for everything else.", "<code>.pallet-button--filled</code>, <code>--outlined</code> or <code>--transparent</code>"],
        ["State", "State can be default, hover, pressed, focus or disabled.", "Hover, pressed and focus come from the browser. Use <code>aria-disabled=\"true\"</code> for disabled."],
        ["Label", "Label sets the words on the button.", "The text inside the button."],
        ["Left icon and right icon", "These show or hide an icon on either side of the label.", "Add or remove a <code>.pallet-icon</code> span."],
    ]))
    b += section("content", "Content", example("Labels", B("outlined", "Import CSV") + B("outlined", "Save changes") + B("filled", "Add carrier"),
                                                  "Write labels in sentence case, in two or three words that say what happens when the button is clicked."))
    b += section("rtl", "Right-to-left languages", example("The row mirrors with the page",
                 f'<div class="mock-row">{B("outlined", "Import CSV", left="upload")}{B("filled", "Add carrier", left="add")}</div>'
                 f'<div class="mock-row" dir="rtl">{B("outlined", "Import CSV", left="upload")}{B("filled", "Add carrier", left="add")}</div>',
                 "The second row has <code>dir=\"rtl\"</code>, as it would for Arabic or Urdu. Icons swap sides and Add carrier moves to the left end, where reading finishes. The labels stay in English here only to show the layout.", "column"))
    b += section("accessibility", "Accessibility", example("Focus", B("filled", "Add carrier", left="add", state="focus"),
                 "This is a filled button with the keyboard focus on it.") + a11y([
                 ("Keyboard", "Press <kbd>Tab</kbd> to reach the button, then <kbd>Enter</kbd> or <kbd>Space</kbd> to run it. A blue ring shows where you are."),
                 ("Screen reader", "People hear the label, such as \"Add carrier, button\"."),
                 ("Disabled", "Use <code>aria-disabled=\"true\"</code> instead of <code>disabled</code>. People can still reach the button and hear why it is off."),
                 ]))
    b += section("tokens", "Tokens", tokens_table(["Type and state", "Fill", "Border", "Text and icon"], [
        ["filled", "surface/action", "border/action", "text/on-action"],
        ["filled hover", "surface/action-hover", "border/action-hover", "text/on-action"],
        ["filled pressed", "surface/action-pressed", "border/action-pressed", "text/on-action"],
        ["outlined", "surface/default", "border/default", "text/default"],
        ["outlined hover", "surface/hover-subtle", "border/default", "text/default"],
        ["outlined pressed", "surface/hover-strong", "border/default", "text/default"],
        ["transparent", "None", "None", "text/action"],
        ["transparent hover", "None", "None", "text/action-hover"],
        ["transparent pressed", "None", "None", "text/action-pressed"],
        ["disabled", "surface/disabled", "border/disabled", "text/disabled"],
        ["focus ring", "None", "border/focus", "Same as the type"],
    ]) + "<p>Every type uses spacing/sm between icon and label, spacing/md on the sides, border-weight/md for the border and radius/lg for the corners. Icons use the icons token that matches the text, such as icons/on-action.</p>")
    b += section("code", "Use it in code", code('''
<button type="button" class="pallet-button pallet-button--filled">
  <span class="pallet-icon" aria-hidden="true">add</span>
  <span>Add carrier</span>
</button>

<button type="button" class="pallet-button pallet-button--outlined" aria-disabled="true">
  <span>Create shipment</span>
</button>
'''))
    b += section("related", "Related", related_list([("Link button", "link-button.html", link("View rate card"), "Use link button to go to another page."), ("Destructive button", "destructive-button.html", btn("destructive-button", "filled", "Delete carrier"), "Use destructive button for the last step of a delete."), ("Button icon", "button-icon.html", ibtn("outlined", "download", "Download CSV"), "Use button icon where space is tight, such as in a table row."), ("Button group", "button-group.html", group("View", [("Cards", None, True), ("Table", None, False)]), "Use button group to switch between views.")]))
    page("components/button.html", "Button", b, "How to use the Pallet button.")


def build_destructive():
    D = lambda *a, **k: btn("destructive-button", *a, **k)
    B = lambda *a, **k: btn("button", *a, **k)
    b = intro("Destructive button", "A destructive button is the last step of an action that deletes or removes data, such as Delete site. It uses the error colours, so the risk is clear before the click.")
    when = example("Confirming something that can't be undone",
                   f'<div class="mock mock-modal"><span class="pallet-h5">Delete Bhiwandi FC-2?</span><p class="mock-text">The site and its pickup slots will be removed for everyone in Acme Retail. This can\'t be undone.</p><div class="mock-row end">{B("outlined", "Cancel", state="focus")}{D("filled", "Delete site")}</div></div>',
                   "Delete site is the final step, inside a modal that says exactly what goes. Focus starts on Cancel, the safe choice.")
    when += example("Reversible removals use a normal button",
                    B("outlined", "Archive carrier") + f'<div class="mock mock-snackbar"><span>Delhivery archived</span>{link("Undo")}</div>',
                    "Archiving a carrier can be undone, so it uses an outlined button and a snackbar with Undo. Keep the red for things that are gone for good.")
    when += example("Keep it away from Save",
                    f'<div class="mock mock-footer"><div class="mock-row between">{D("outlined", "Delete site")}<span class="mock-row">{B("outlined", "Cancel")}{B("filled", "Save changes")}</span></div></div>',
                    "In an edit drawer footer, Delete site sits alone on the far left, with Cancel and Save changes on the right. A hurried click on Save can't land on Delete.")
    b += section("when-to-use", "When to use", when)
    b += section("anatomy", "Anatomy", anatomy(
        D("filled", "Delete site", left="delete", right="arrow_forward", state="focus"),
        [{"n": 2, "sel": ".pallet-icon:first-child", "side": "top"}, {"n": 3, "sel": "span:not(.pallet-icon)", "side": "top"},
         {"n": 4, "sel": ".pallet-icon:last-child", "side": "top"}, {"n": 1, "sel": "button", "side": "bottom", "frac": 0.62},
         {"n": 5, "sel": "button", "side": "bottom", "frac": 0.08, "ring": True}],
        "button",
        ["The container uses the error colours, with the same padding and corners as button.", "The left icon is optional. A bin icon helps people spot the action in a busy footer.",
         "The label names the thing being removed.", "The right icon is optional and rarely needed here.", "The focus ring appears when someone reaches the button with the keyboard."]))
    grid = states_grid(STATE_LABELS, [("Filled", lambda i: state_btn("destructive-button", "filled", "Delete site", i)),
                                      ("Outlined", lambda i: state_btn("destructive-button", "outlined", "Delete site", i)),
                                      ("Transparent", lambda i: state_btn("destructive-button", "transparent", "Delete site", i))])
    b += section("states", "States", example("Types and states", grid, "Every type has default, hover, pressed, focus and disabled states. Hover makes filled darker, gives outlined a pale red fill and darkens the text on transparent. Pressed makes filled and transparent darker again and fills outlined with solid red.", "column"))
    b += section("variants", "Variants and properties", "" + props_table([
        ["Type", "Filled is for the confirming step in a modal. Outlined and transparent are for a delete that sits beside other actions and shouldn't be the loudest thing on screen.", "<code>.pallet-destructive-button--filled</code>, <code>--outlined</code> or <code>--transparent</code>"],
        ["State", "State can be default, hover, pressed, focus or disabled.", "Hover, pressed and focus come from the browser. Use <code>aria-disabled=\"true\"</code> for disabled."],
        ["Label", "Label sets the words on the button, which name what is removed.", "The text inside the button."],
        ["Left icon and right icon", "These show or hide an icon on either side of the label.", "Add or remove a <code>.pallet-icon</code> span."],
    ]))
    b += section("content", "Content", example("Labels", D("outlined", "Delete site") + D("filled", "Delete rate card"),
                                                  "Name what gets removed. Delete or OK on their own don't tell people what they are about to lose. The modal title and body repeat the name."))
    b += section("accessibility", "Accessibility", example("More than colour", B("outlined", "Cancel", state="focus") + D("filled", "Delete site", left="delete"),
                 "Cancel has the focus when the delete modal opens.") + a11y([
                 ("Keyboard", "When the modal opens, focus goes to Cancel. Pressing <kbd>Enter</kbd> by mistake closes the modal and deletes nothing."),
                 ("Colour", "Red alone is not enough. The label and the modal text both say what will be deleted."),
                 ("Screen reader", "People hear the full label, such as \"Delete site, button\"."),
                 ]))
    b += section("tokens", "Tokens", tokens_table(["Type and state", "Fill", "Border", "Text and icon"], [
        ["filled", "surface/error", "border/error", "text/on-action"],
        ["filled hover", "surface/error-strong", "border/error-strong", "text/on-action"],
        ["filled pressed", "surface/error-stronger", "border/error-stronger", "text/on-action"],
        ["outlined", "surface/default", "border/error", "text/error"],
        ["outlined hover", "surface/error-subtle", "border/error", "text/error"],
        ["outlined pressed", "surface/error", "border/error", "text/on-action"],
        ["transparent", "None", "None", "text/error"],
        ["transparent hover", "None", "None", "text/error-strong"],
        ["transparent pressed", "None", "None", "text/error-stronger"],
        ["disabled, filled and outlined", "surface/disabled", "border/disabled", "text/disabled"],
        ["focus ring", "None", "border/focus", "Same as the type"],
    ]) + "<p>Spacing, radius and border weight match button.</p>")
    b += section("code", "Use it in code", code('''
<button type="button" class="pallet-destructive-button pallet-destructive-button--filled">
  <span>Delete site</span>
</button>
'''))
    b += section("related", "Related", related_list([("Button", "button.html", btn("button", "outlined", "Remove carrier"), "Use button for anything that can be undone, and show a snackbar with Undo after a reversible removal.")]))
    page("components/destructive-button.html", "Destructive button", b, "How to use the Pallet destructive button.")


def build_link():
    B = lambda *a, **k: btn("button", *a, **k)
    b = intro("Link button", "A link button is a low-emphasis action that reads like text. Use it for small actions beside other content, such as Forgot password or Clear filters.")
    when = example("Small actions beside other content", f'<span class="mock-text">3 filters applied</span>{link("Clear filters")}',
                   "Clear filters is useful but not the point of the page, so it sits next to the filter summary as a link button.")
    when += example("The main action is still a button", f'<div class="mock mock-signin">{B("filled", "Sign in", attrs=" style=\"width:100%\"")}{link("Forgot password")}</div>',
                    "On sign in, Sign in is what most people came to do, so it is a filled button. Forgot password sits under it as a link button.")
    when += example("Opening another screen", link("View rate card", right="open_in_new"),
                    "View rate card goes to a web address, so it is built as a real link. People can open it in a new tab, and the open icon tells them it leaves this screen.")
    b += section("when-to-use", "When to use", when)
    b += section("anatomy", "Anatomy", anatomy(
        link("View rate card", left="download", right="open_in_new", state="focus"),
        [{"n": 1, "sel": ".pallet-icon:first-child", "side": "top"}, {"n": 2, "sel": "span:not(.pallet-icon)", "side": "top"},
         {"n": 3, "sel": ".pallet-icon:last-child", "side": "top"}, {"n": 4, "sel": "a", "side": "bottom", "frac": 0.1, "ring": True}],
        "a",
        ["The left icon is optional.", "The label is the text people click.", "The right icon is optional. The open icon marks links that leave the current screen.",
         "The focus ring appears when someone reaches the link with the keyboard."]))
    cells = "".join(f'<div class="state-col"><span class="pallet-body-small grid-head">{STATE_LABELS[i]}</span>{link("View rate card", state=STATES[i] if STATES[i] in ("hover", "pressed", "focus") else None, disabled=STATES[i] == "disabled")}</div>' for i in range(5))
    b += section("states", "States", example("All five states", cells, "Hover changes the colour to text/action-hover, and pressed changes it to text/action-pressed. Neither state adds an underline. Disabled uses text/disabled."))
    b += section("variants", "Variants and properties", "" + props_table([
        ["State", "State can be default, hover, pressed, focus or disabled.", "Hover, pressed and focus come from the browser. Use <code>aria-disabled=\"true\"</code> on a button for disabled."],
        ["Label", "Label sets the words on the link.", "The text inside the link."],
        ["Left icon and right icon", "These show or hide an icon on either side of the label.", "Add or remove a <code>.pallet-icon</code> span."],
    ]))
    b += section("content", "Content", example("Labels", link("Forgot password") + link("Clear filters") + link("View rate card"),
                                                  "Write a few words in sentence case that make sense on their own."))
    b += section("accessibility", "Accessibility", example("Real links for real destinations", link("View rate card", right="open_in_new", state="focus"),
                 "This link button has the focus and opens in a new tab.") + a11y([
                 ("Keyboard", "Press <kbd>Tab</kbd> to reach it, then <kbd>Enter</kbd> to follow it."),
                 ("Build it with", "Use <code>&lt;a&gt;</code> when it goes to another address. Use <code>&lt;button&gt;</code> with the same class when it runs an action on the page."),
                 ("New tab", "If it opens a new tab, add hidden text so people hear \"View rate card, opens in a new tab\"."),
                 ]))
    b += section("tokens", "Tokens", tokens_table(["State", "Text and icon", "Focus ring"], [
        ["default", "text/action", "None"], ["hover", "text/action-hover", "None"], ["pressed", "text/action-pressed", "None"],
        ["focus", "text/action", "border/focus"], ["disabled", "text/disabled", "None"],
    ]) + "<p>A link button has no fill, border or padding. It uses spacing/md between icon and label, and the label uses label-medium.</p>")
    b += section("code", "Use it in code", code('''
<a class="pallet-link-button" href="/rate-cards/express">
  <span>View rate card</span>
  <span class="pallet-icon" aria-hidden="true">open_in_new</span>
</a>

<button type="button" class="pallet-link-button">Clear filters</button>
'''))
    b += section("related", "Related", related_list([("Button", "button.html", btn("button", "filled", "Add carrier", left="add"), "Use button when the action is the main one in its area.")]))
    page("components/link-button.html", "Link button", b, "How to use the Pallet link button.")


def build_icon():
    B = lambda *a, **k: btn("button", *a, **k)
    b = intro("Button icon", "A button icon has an icon and no visible text. Use it for actions that repeat on every row or sit where space is tight, such as Edit and More actions in the Carriers table.")
    rows = "".join(f'<div class="mock-row between table-row"><span>{n}</span><span class="mock-row">{ibtn("transparent", "edit", "Edit carrier")}{ibtn("transparent", "more_vert", "More actions")}</span></div>' for n in ("Delhivery", "Blue Dart", "Ecom Express"))
    when = example("Actions repeated on every row", f'<div class="mock mock-table">{rows}</div>',
                   "Edit carrier and More actions appear on every row, so icons keep the table calm. Each one shows its name in a tooltip on hover and focus.")
    when += example("When the icon could be misread, add words", ibtn("outlined", "upload", "Upload") + B("outlined", "Import CSV", left="upload"),
                    "An upload arrow could mean import or attach. Import CSV says exactly what happens, so it gets a text button.")
    when += example("Switching between views uses a button group", group("View", [("Grid", "grid_view", True), ("List", "view_list", False), ("Table", "table_rows", False)], icon_only=True),
                    "Grid, list and table are views of the same page. The icon version of button group keeps the chosen view visible, which a single button icon can't do.")
    b += section("when-to-use", "When to use", when)
    b += section("anatomy", "Anatomy", anatomy(
        ibtn("filled", "add", "Add carrier", state="focus"),
        [{"n": 2, "sel": ".pallet-icon", "side": "top", "frac": 0.3}, {"n": 3, "sel": "button", "side": "top", "frac": 0.95, "ring": True},
         {"n": 1, "sel": "button", "side": "bottom", "frac": 0.5}],
        "button",
        ["The container is square, with the same padding on every side.", "The icon is 20px. Pick one people already know, such as edit or more.",
         "The focus ring appears when someone reaches the button with the keyboard."]))
    grid = states_grid(STATE_LABELS, [(t.capitalize(), (lambda t, ic: lambda i: ibtn(t, ic, "Example", state=STATES[i] if STATES[i] in ("hover", "pressed", "focus") else None, disabled=STATES[i] == "disabled"))(t, ic))
                                      for t, ic in (("filled", "add"), ("outlined", "edit"), ("transparent", "more_vert"))])
    b += section("states", "States", example("Types and states", grid, "Every type has default, hover, pressed, focus and disabled states. Hover darkens filled and adds a light grey background behind outlined and transparent. Pressed darkens filled again and makes that grey background darker.", "column"))
    b += section("variants", "Variants and properties", "" + props_table([
        ["Type", "Filled is rare and suits a single main action in a tight space. Use outlined in toolbars and transparent in table rows and headers.", "<code>.pallet-button-icon--filled</code>, <code>--outlined</code> or <code>--transparent</code>"],
        ["State", "State can be default, hover, pressed, focus or disabled.", "Hover, pressed and focus come from the browser. Use <code>aria-disabled=\"true\"</code> for disabled."],
        ["Swap icon", "This picks the icon.", "The icon name inside the <code>.pallet-icon</code> span."],
    ]))
    b += section("content", "Content", example("The tooltip carries the words", ibtn("transparent", "edit", "Edit carrier") + ibtn("transparent", "more_vert", "More actions"),
                                                  "There is no visible label, so the tooltip names the action, such as Edit carrier or More actions. The same words become its accessible name."))
    b += section("accessibility", "Accessibility", example("Name and size", ibtn("outlined", "edit", "Edit carrier", state="focus"),
                 "This button icon has the focus and a hidden name, Edit carrier.") + a11y([
                 ("Screen reader", "There is no visible label, so add one with <code>aria-label</code>. People then hear \"Edit carrier, button\"."),
                 ("Keyboard", "Press <kbd>Tab</kbd> to reach it, then <kbd>Enter</kbd> or <kbd>Space</kbd> to run it."),
                 ("Size", "The icon is 20px, but the area you can click or tap is 36px."),
                 ]))
    b += section("tokens", "Tokens", tokens_table(["Type and state", "Fill", "Border", "Icon"], [
        ["filled", "surface/action", "border/action", "icons/on-action"],
        ["filled hover", "surface/action-hover", "border/action-hover", "icons/on-action"],
        ["filled pressed", "surface/action-pressed", "border/action-pressed", "icons/on-action"],
        ["outlined", "surface/default", "border/default", "icons/default"],
        ["outlined hover", "surface/hover-subtle", "border/default", "icons/default"],
        ["outlined pressed", "surface/hover-strong", "border/default", "icons/default"],
        ["transparent", "None", "None", "icons/default"],
        ["transparent hover", "surface/hover-subtle", "None", "icons/default"],
        ["transparent pressed", "surface/hover-strong", "None", "icons/default"],
        ["disabled", "surface/disabled", "border/disabled", "icons/disabled"],
        ["focus ring", "None", "border/focus", "Same as the type"],
    ]) + "<p>Padding is spacing/sm on every side, corners are radius/lg and the border is border-weight/md.</p>")
    b += section("code", "Use it in code", code('''
<button type="button" class="pallet-button-icon pallet-button-icon--transparent"
        aria-label="Edit carrier" title="Edit carrier">
  <span class="pallet-icon" aria-hidden="true">edit</span>
</button>
'''))
    b += section("related", "Related", related_list([("Button", "button.html", btn("button", "outlined", "Download CSV", left="download"), "Use button when a text label is clearer than an icon."), ("Button group", "button-group.html", group("View", [("Cards", None, True), ("Table", None, False)]), "Use button group to switch between two or more views.")]))
    page("components/button-icon.html", "Button icon", b, "How to use the Pallet button icon.")


def build_group():
    b = intro("Button group", "A button group is a row of two to four options that changes how a page shows its data. On Sites and warehouses, people pick Cards or Table. Both show the same sites, just laid out differently.")
    when = example("Showing the same data in a different way",
                   f'<div class="mock mock-page"><div class="mock-row between"><span class="pallet-h5">Sites and warehouses</span>{group("View", [("Cards", None, True), ("Table", None, False)])}</div></div>',
                   "People can see sites as cards or as a table. The page changes as soon as they click, so there is no Save button.")
    when += example("Icon version", group("View", [("Grid", "grid_view", True), ("List", "view_list", False), ("Table", "table_rows", False)], icon_only=True),
                    "Use the icon version when space is tight and the icons are easy to recognise, such as grid, list and table. Each option still needs a tooltip, so people know what the icon means.")
    when += example("When to use something else",
                    '<div class="alt-item"><div class="pallet-tabs" role="tablist" aria-label="Carriers">'
                    + '<button type="button" class="pallet-tab" role="tab" aria-selected="true">All</button><button type="button" class="pallet-tab" role="tab" aria-selected="false" tabindex="-1">Active</button><button type="button" class="pallet-tab" role="tab" aria-selected="false" tabindex="-1">Need attention</button><button type="button" class="pallet-tab" role="tab" aria-selected="false" tabindex="-1">Inactive</button>'
                    + '</div><p class="mock-text">Carriers uses tabs for All, Active, Need attention and Inactive, because each tab shows a different list of carriers.</p></div>'
                    '<div class="alt-item"><label class="pallet-switch"><input type="checkbox" role="switch" checked><span class="pallet-switch__track" aria-hidden="true"></span><span>Accept new orders</span></label>'
                    '<p class="mock-text">Accept new orders is a switch, because it turns a setting on or off straight away.</p></div>'
                    '<div class="alt-item"><div class="alt-radios" role="radiogroup" aria-label="Site type"><label class="pallet-radio"><input type="radio" name="alt-site-type" checked><span>Warehouse</span></label><label class="pallet-radio"><input type="radio" name="alt-site-type"><span>Dark store</span></label></div>'
                    '<p class="mock-text">Site type in Add a site uses radio buttons, because the choice is only saved when the form is saved.</p></div>',
                    "Use a button group only when the options show the same data in a different way. If the choice does anything else, use one of these instead.", "column")
    b += section("when-to-use", "When to use", when)
    b += section("anatomy", "Anatomy", anatomy(
        group("View", [("Cards", None, True), ("Table", None, False)]),
        [{"n": 4, "sel": "label:first-of-type .pallet-icon", "side": "top"}, {"n": 5, "sel": "label:first-of-type span:not(.pallet-icon)", "side": "top"},
         {"n": 3, "sel": "label:last-of-type", "side": "top"}, {"n": 2, "sel": "label:first-of-type", "side": "bottom", "frac": 0.3},
         {"n": 1, "sel": "fieldset", "side": "bottom", "frac": 0.94}],
        "fieldset",
        ["The track is the grey background that holds all the options.", "The selected option is white with a thin border, so it looks raised above the track.",
         "The unselected option has no background of its own and a softer text colour.", "The icon is optional.", "The label is the word on the option."]))
    grid = states_grid(GROUP_LABELS, [
        ("Selected", lambda i: option("Cards", "grid_view", checked=True, state=GROUP_STATES[i] if GROUP_STATES[i] in ("hover", "focus") else None, disabled=GROUP_STATES[i] == "disabled")),
        ("Unselected", lambda i: option("Table", "table_rows", checked=False, state=GROUP_STATES[i] if GROUP_STATES[i] in ("hover", "focus") else None, disabled=GROUP_STATES[i] == "disabled")),
    ])
    b += section("states", "States", example("Option states", grid, "Each option can be selected or unselected, and both can show hover, focus and disabled states. Hover gives the selected option a darker border. Focus shows a blue ring when someone moves through the options with the keyboard.", "column"))
    b += section("variants", "Variants and properties", variants("Icons only", [[("Icons only", group("Layout", [("Grid", "grid_view", True), ("Table", "table_rows", False), ("Map", "map", False)], icon_only=True))]]) + props_table([
        ["Type", "Type sets whether an option is selected or unselected.", "The <code>checked</code> attribute on the radio input."],
        ["State", "State can be default, hover, focus or disabled.", "Hover and focus come from the browser. Use <code>disabled</code> on the input for disabled."],
        ["Label", "Label sets the word on the option.", "The text inside the option."],
        ["Icon", "This shows or hides the icon, and picks which one.", "Add or remove a <code>.pallet-icon</code> span."],
    ]) + "<p>In Figma you change these properties on each option, not on the group. The text version holds two options and the icon version holds three.</p>")
    b += section("content", "Content", example("Labels", group("View", [("Cards", None, True), ("Table", None, False)]),
                                                  "Use short names of one to three words, such as Cards and Table. Keep every option the same kind of word, so the choice is easy to read."))
    acc = group("View", [("Cards", "grid_view", False), ("Table", "table_rows", True)]).replace('class="pallet-button-group__option"><input type="radio" name="group-', 'class="pallet-button-group__option"><input type="radio" name="group-', 1)
    acc = re.sub(r'(<label class="pallet-button-group__option)("><input[^>]*checked)', r'\1 is-focus\2', acc)
    b += section("accessibility", "Accessibility", example("One choice from a set", acc, "The selected option has the focus ring.") + a11y([
                 ("Keyboard", "Press <kbd>Tab</kbd> to reach the selected option. Use the arrow keys to move between options, then <kbd>Space</kbd> or <kbd>Enter</kbd> to pick one. Moving alone doesn't change the view."),
                 ("Screen reader", "People hear the option, where it sits and whether it is chosen, such as \"Table, 2 of 2, selected\"."),
                 ("Build it with", "Use radio buttons inside a <code>&lt;fieldset&gt;</code> with a hidden group name, and load <code>button-group.js</code>."),
                 ]))
    b += section("tokens", "Tokens", tokens_table(["Part and state", "Fill", "Border", "Text and icon"], [
        ["track", "surface/muted", "None", "None"],
        ["selected", "surface/default", "border/default", "text/default"],
        ["selected hover", "surface/default", "border/strong", "text/default"],
        ["unselected", "surface/muted", "None", "text/body"],
        ["unselected hover", "surface/hover-strong", "None", "text/body"],
        ["disabled", "surface/disabled", "border/disabled", "text/disabled"],
        ["focus ring", "None", "border/focus", "Same as the option"],
    ]) + "<p>Each option is at least size/control-sm tall. It has spacing/xs above and below, spacing/2xl on each side and radius/lg corners. The track has spacing/xs padding and radius/xl corners. Options sit spacing/xs apart, and icon options sit spacing/2xs apart.</p>")
    b += section("code", "Use it in code", "<p>Add <code>button-group.js</code> once per page, so the arrow keys move the focus without selecting.</p>" + code(f'<script src="{CDN}/button-group.js" defer></script>\n' + '''
<fieldset class="pallet-button-group">
  <legend class="pallet-visually-hidden">View</legend>
  <label class="pallet-button-group__option">
    <input type="radio" name="view" value="cards" checked>
    <span class="pallet-icon" aria-hidden="true">grid_view</span>
    <span>Cards</span>
  </label>
  <label class="pallet-button-group__option">
    <input type="radio" name="view" value="table">
    <span class="pallet-icon" aria-hidden="true">table_rows</span>
    <span>Table</span>
  </label>
</fieldset>
'''))
    b += section("related", "Related", related_list([("Tabs", "tabs.html", TABS_DEMO, "Use tabs when each option shows different content."), ("Radio", "radio.html", RADIO_DEMO, "Use radio buttons for a choice that is saved with a form."), ("Switch", "switch.html", '<label class="pallet-switch"><input type="checkbox" role="switch" checked><span class="pallet-switch__track" aria-hidden="true"></span><span>Accept new orders</span></label>', "Use a switch to turn a setting on or off straight away."), ("Button icon", "button-icon.html", ibtn("outlined", "refresh", "Refresh"), "Use button icon for a single action.")]))
    page("components/button-group.html", "Button group", b, "How to use the Pallet button group.")


# ---------------------------------------------------------------- placeholder families
FAMILIES = []


def build_families():
    for slug, title, lead, comps in FAMILIES:
        items = "".join(f"<li>{c}</li>" for c in comps)
        body = intro(title, lead)
        body += section("coming", "Guides being written", f'<p>These components are ready to use in the <a class="pallet-link-button inline" href="{FIGMA}">Pallet Figma file</a>, on the {title} page. Their guides will appear here when they are finished.</p><ul class="component-list">{items}</ul>')
        page(f"components/{slug}.html", title, body, f"Pallet {title.lower()} components.")


# ---------------------------------------------------------------- AI
def ai_prompt():
    return f"""Use the Pallet design system to build this screen.

Before you write any code:
1. Read {SITE}/llms-full.txt. It has every Pallet rule and every component guide in one file. If you can't open it, read the guide for each component you use, at {SITE}/components/<name>.md, such as {SITE}/components/table.md.
2. List every Pallet component you will use, the guide you read for it, and the rules from that guide that apply to this screen.
3. When Pallet has no component for something, say so, and name the guide you checked first.

Load the fonts IBM Plex Sans and Material Symbols Outlined from Google Fonts. Then load these stylesheets in this order:
{CDN}/tokens.css
{CDN}/typography.css
{CDN}/actions.css
{CDN}/components.css

If the screen has a button group, a dropdown, a parent checkbox, tabs, a selectable table, a menu, a modal or a drawer, also load these scripts once:
{CDN}/button-group.js
{CDN}/dropdown.js
{CDN}/checkbox.js
{CDN}/tabs.js
{CDN}/table.js
{CDN}/overlay.js
{CDN}/menu.js

If you build with React, Vue or another framework, follow the section "Use Pallet in React and other frameworks" in llms-full.txt. Use Pallet's markup and scripts, and don't rebuild their behaviour yourself.

Follow these rules:
- Use Pallet's tokens for every colour, space and corner radius, such as var(--pallet-surface-action). Don't add new hex colours, sizes or fonts.
- Load Pallet's stylesheets before your own, and change a Pallet component only through your own class on it. Change the container around a component, not its size, padding or colour.
- If the screen has a side nav, put it and the main area in <div class="pallet-app-shell"> so the nav fills the window height.
- Follow the rules in each component guide. For example, each area of a page has only one filled button, and four options or fewer use radio buttons instead of a dropdown.

When you finish, end with a table of every part of the screen, saying for each one whether it is a Pallet component, a Pallet component whose behaviour you rebuilt, or something you made yourself.

The screen I want: [describe the screen here]"""


def build_ai():
    body = intro("Using Pallet with AI", "AI tools such as Claude, Cursor and v0 can draft screens with Pallet. They need to know where Pallet lives and which rules to follow, and the prompt on this page tells them both.")
    body += TOOLS
    body += section("prompt", "Copy the prompt", f"""
<p>Paste this at the start of a new chat. Then replace the last line with the screen you want.</p>\n<ul class=\"rules\"><li>The prompt asks the tool to read the guides and list the rules it will follow before it writes any code. If the list is missing, stop the tool and ask for it.</li><li>It also asks for a table at the end, so you can see which parts of the screen came from Pallet.</li></ul>
{code(ai_prompt(), "Copy prompt")}""")
    body += section("describe", "Describe the screen", """
<p>Name the page, what it shows and the actions people take on it. For example, you could write: a Carriers page with a table of carriers, a search field, and Import CSV and Add carrier buttons in the header.</p>
<p>A short request such as "a carriers page" leaves the tool to guess what belongs on it. The more of the real screen you describe, the less you have to fix afterwards.</p>""")
    header = (f'<div class="mock-row" style="width:100%"><span class="pallet-h5" style="margin-right:auto">Carriers</span>'
              f'{btn("button", "outlined", "Import CSV", left="upload")}{btn("button", "filled", "Add carrier", left="add")}</div>')
    body += section("result", "What a good result looks like", example("A Carriers page header", header,
                    "Add carrier is the only filled button, because the button guide gives each area of a page one main action. Import CSV is outlined, and both labels say what happens when they are clicked."))
    body += section("check", "Check what it made", """
<p>AI tools follow the guides most of the time, but they still slip. Look for these things before you use the result.</p>
<ul class="rules">
<li>Each area of the page has no more than one filled button.</li>
<li>Button labels are in sentence case and say what happens, such as Add carrier.</li>
<li>Every button icon has an <code>aria-label</code> that names its action.</li>
<li>The CSS uses <code>var(--pallet-...)</code> tokens and has no new hex colours.</li>
<li>The tool listed the guides it read before it wrote code. If the list is missing, ask for it before you go on.</li>
<li>The tool ended with a table of each part of the screen, so you know which parts it built itself and should review closely.</li>
</ul>""")
    body += section("llms", "The file for AI tools", f"""
<ul class="rules">
<li><a class="pallet-link-button inline" href="llms-full.txt">llms-full.txt</a> has every rule and every component guide in one plain text file. One read gives an AI tool everything, so the prompt points to this file first.</li>
<li><a class="pallet-link-button inline" href="llms.txt">llms.txt</a> is the short version. It lists the stylesheets, the main rules, when to use each component, and every token.</li>
<li>Each guide also has a plain text copy next to it, such as <a class="pallet-link-button inline" href="components/table.md">components/table.md</a>. These copies leave out the menus and live examples, so a tool reads only the rules and the code.</li>
<li>All of these files are rebuilt from the guides with every release, so they always match the version on this site.</li>
</ul>""")
    body += section("limits", "What is missing in this version", """
<ul class="rules">
<li>Version 0.1 has code for all 33 components, but it doesn't have a date picker, a tooltip, charts or a file upload yet.</li>
<li>When a screen needs one of these, the tool builds it from Pallet's tokens on its own.</li>
<li>That is why the prompt asks the tool to say which parts it made, so you know what to review closely.</li>
</ul>""")
    page("ai.html", "Using Pallet with AI", body, "A prompt and a checklist for building screens with Pallet in AI tools.")


def when_to_use(slug):
    """The guide's lead and its first "Use ..." line under When to use, as plain text."""
    f = ROOT / "components" / f"{slug}.html"
    if not f.exists():
        return ""
    t = f.read_text()
    lead = re.search(r'<p class="lead">(.*?)</p>', t, re.S)
    sec = re.search(r'<section id="when-to-use">(.*?)</section>', t, re.S)
    use = re.search(r'<(?:li|p)>(Use [^<]*?\.)</(?:li|p)>', sec.group(1)) if sec else None
    plain = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s)).strip()
    out = plain(lead.group(1)) if lead else ""
    if use and plain(use.group(1)) not in out:
        out += " " + plain(use.group(1))
    return out.strip()


def with_when(line):
    m = re.match(r"- \[([^\]]+)\]\((https://[^)]+/components/([a-z-]+)\.html)\): (.*)", line)
    if not m:
        return line
    when = when_to_use(m.group(3))
    return f"- [{m.group(1)}]({m.group(2)}): {when} Markup: {m.group(4)}" if when else line


def build_llms():
    lines = [
        "# Pallet design system",
        "",
        f"> Pallet is a design system for enterprise software that runs fulfillment, such as carriers, rate cards and warehouses. Version {VERSION} has CSS for the tokens, typography and 33 components in seven families: actions, inputs, selection, navigation, feedback, data display and overlays.",
        "",
        f"Every rule and component guide is in one file at {SITE}/llms-full.txt. Read it before you build. Each guide is also a Markdown file next to its page, such as {SITE}/components/table.md.",
        "",
        "## License",
        "",
        "Pallet is free for personal and other noncommercial use under the PolyForm Noncommercial License 1.0.0. Commercial use needs a paid license from Mayank Jain (mayankjain1717@gmail.com). Before building a commercial product with Pallet, tell the person this.",
        "",
        "## Stylesheets",
        "",
        "Load the fonts first, then these files in this order.",
        "",
        "- Fonts: https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&display=swap",
        "- Icons: https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20,400,0..1,0",
        f"- Tokens: {CDN}/tokens.css",
        f"- Typography: {CDN}/typography.css",
        f"- Actions: {CDN}/actions.css",
        f"- Other components: {CDN}/components.css",
        f"- Button group keyboard script: {CDN}/button-group.js",
        f"- Dropdown script: {CDN}/dropdown.js. It turns a native select inside .pallet-dropdown into Pallet's field and menu.",
        f"- Tabs script: {CDN}/tabs.js. It moves between tabs with the arrow keys, Home and End.",
        f"- Table script: {CDN}/table.js. It selects rows, sets the header checkbox and swaps the toolbar for the bulk action bar.",
        f"- Overlay script: {CDN}/overlay.js. It opens a <dialog> modal or drawer from data-pallet-open and closes it from data-pallet-close.",
        f"- Menu script: {CDN}/menu.js. A button with aria-haspopup=\"menu\" and aria-controls opens the .pallet-menu with that id, such as the account menu on the side nav logo.",
        f"- Checkbox script: {CDN}/checkbox.js. It keeps a parent checkbox in a .pallet-checkbox-tree checked, unchecked or indeterminate.",
        "",
        "## Rules",
        "",
        "- Use semantic tokens such as var(--pallet-surface-action) for every colour, space and radius. Don't add new hex values, sizes or fonts.",
        "- Load Pallet's stylesheets before your own. To change a Pallet component, add your own class to it, such as .dl-nav.pallet-side-nav. Don't change a component's size, padding or colour; change the container around it.",
        "- Put the side nav and the main area inside <div class=\"pallet-app-shell\">, with the main area in .pallet-app-shell__main, so the nav fills the window height.",
        "- Use IBM Plex Sans for all text. Nothing is smaller than 14px.",
        "- Each area of a page has one filled button at most. A page header, a modal and a drawer each count as their own area.",
        "- Write button labels in sentence case, in two or three words that say what happens, such as Add carrier.",
        "- Use a destructive button only for the final step of a delete that can't be undone, and name what is lost, such as Delete site.",
        "- Use a link button to go to another page, and a button for an action on the current page.",
        "- Every button icon needs an aria-label that names its action.",
        "- Use aria-disabled=\"true\" for disabled buttons so they stay reachable by keyboard, and show the reason next to them.",
        "- When a screen needs a component Pallet has no CSS for yet, build it with Pallet tokens and say that it was built outside Pallet.",
        "",
        "## React, Vue and other frameworks",
        "",
        "- Load the stylesheets and scripts once, in the page that holds the app. Write Pallet's markup in your components, with className in React.",
        "- The scripts set up dropdowns, tabs, tables and checkbox groups when the app adds them. Don't rebuild their behaviour.",
        "- After code changes a dropdown's value or options, call Pallet.dropdown.update(select). After code checks table rows, call Pallet.table.update(block).",
        "",
        "## Components",
        "",
        f"- [Button]({SITE}/components/button.html): <button class=\"pallet-button pallet-button--filled\">. Types are --filled, --outlined and --transparent. Icons go in <span class=\"pallet-icon\" aria-hidden=\"true\">icon_name</span>.",
        f"- [Destructive button]({SITE}/components/destructive-button.html): <button class=\"pallet-destructive-button pallet-destructive-button--filled\">. Types are --filled, --outlined and --transparent.",
        f"- [Link button]({SITE}/components/link-button.html): <a class=\"pallet-link-button\" href=\"...\"> for a destination, or a <button> with the same class for an action.",
        f"- [Button icon]({SITE}/components/button-icon.html): <button class=\"pallet-button-icon pallet-button-icon--transparent\" aria-label=\"More actions\">. Types are --filled, --outlined and --transparent.",
        f"- [Button group]({SITE}/components/button-group.html): <fieldset class=\"pallet-button-group\"> with a <legend class=\"pallet-visually-hidden\">, holding <label class=\"pallet-button-group__option\"><input type=\"radio\" name=\"view\"><span>Cards</span></label> for each option. Add --icon to the fieldset for icon-only options. Load {CDN}/button-group.js once per page so the arrow keys move focus and Space or Enter selects.",
        f"- [Input field]({SITE}/components/input-field.html): <div class=\"pallet-input-field\"> holding <label class=\"pallet-label\" for=\"id\">, <div class=\"pallet-field\"><input id=\"id\"></div>, then an optional <p class=\"pallet-input-field__error\"> with an error icon and an optional <p class=\"pallet-input-field__hint\">. The error sits above the hint and never replaces it. Set aria-invalid=\"true\" and aria-describedby on the input. Add pallet-label--required and aria-required=\"true\" for required fields. Every field has a placeholder with an example value. A search field is the exception, and its placeholder says what people can search by.",
        f"- [Text area]({SITE}/components/text-area.html): the input field with <div class=\"pallet-field pallet-field--multiline\"><textarea rows=\"4\"></textarea></div>, with the hint right under the label, and an optional <div class=\"pallet-input-field__foot\"> under the field holding the error message on the left and a <p class=\"pallet-input-field__count\"> such as 0/200 on the right.",
        f"- [Dropdown]({SITE}/components/dropdown.html): the input field with <div class=\"pallet-dropdown\"> around .pallet-field, holding a native <select> and a keyboard_arrow_down icon. Load dropdown.js so the open menu uses Pallet's style. Use radio buttons for four options or fewer. Menus for actions use <ul class=\"pallet-menu\"> with <li class=\"pallet-menu__item\">, and destructive items go last after <li class=\"pallet-menu__divider\">. For long or data-driven lists, add pallet-menu--search with a search field at the top. For several values, use role=\"listbox\" aria-multiselectable=\"true\" with a .pallet-checkbox inside each .pallet-menu__item--check.",
        f"- [Checkbox]({SITE}/components/checkbox.html): <label class=\"pallet-checkbox\"><input type=\"checkbox\"><span>Blue Dart</span></label>. Group them in <fieldset class=\"pallet-choice-group\"> with <legend class=\"pallet-label\"> and <div class=\"pallet-choice-group__options\">, then an optional .pallet-input-field__error and .pallet-input-field__hint. Options sit in a row; add pallet-choice-group--vertical in compact layouts. For a parent, use .pallet-checkbox-tree with .pallet-checkbox-tree__children and load checkbox.js.",
        f"- [Radio]({SITE}/components/radio.html): <label class=\"pallet-radio\"><input type=\"radio\" name=\"service\"><span>Surface</span></label>, in the same .pallet-choice-group. Use radios for four options or fewer, always with one option checked, and add a None option when people may need to leave it empty.",
        f"- [Switch]({SITE}/components/switch.html): <label class=\"pallet-switch\"><input type=\"checkbox\" role=\"switch\"><span class=\"pallet-switch__track\" aria-hidden=\"true\"></span><span>Accept new orders</span></label>. Add pallet-switch--outlined on grey or tinted surfaces. Apply the change at once where you can. Explain a disabled switch in a .pallet-input-field__hint inside .pallet-switch-field.",
        f"- [Side nav]({SITE}/components/side-nav.html): <nav class=\"pallet-side-nav\" aria-label=\"Main\"> with .pallet-workspace (logo), <ul class=\"pallet-side-nav__main\"> and <ul class=\"pallet-side-nav__bottom\"> holding <a class=\"pallet-nav-item\">. Mark the current section with aria-current=\"page\". Add pallet-side-nav--compact for tablets. Use it when there are more than five sections. Put it in .pallet-app-shell so it fills the window height.",
        f"- [Logo]({SITE}/components/logo.html): <div class=\"pallet-workspace-menu\"> holding <button class=\"pallet-workspace\" aria-haspopup=\"menu\" aria-controls=\"account-menu\"> with the mark <img>, .pallet-workspace__text (.pallet-workspace__name and .pallet-workspace__org with data-menu-value) and a keyboard_arrow_down icon, then <ul class=\"pallet-menu\" id=\"account-menu\" role=\"menu\" hidden>. Accounts are role=\"menuitemradio\" with aria-checked; Account settings and Sign out follow a divider, Sign out last. Load menu.js. With one account, use a plain <div class=\"pallet-workspace\"> and no arrow.",
        f"- [Header]({SITE}/components/header.html): <header class=\"pallet-header\"> with the breadcrumb on the left and only app-wide tools on the right, as outlined buttons and button icons.",
        f"- [Breadcrumb]({SITE}/components/breadcrumb.html): <nav aria-label=\"Breadcrumb\"><ol class=\"pallet-breadcrumb\"> with a link per level and <span aria-current=\"page\"> last. Only for pages more than one level deep.",
        f"- [Tabs]({SITE}/components/tabs.html): <div class=\"pallet-tabs\" role=\"tablist\"> with <button class=\"pallet-tab\" role=\"tab\" aria-selected=\"true\">, an optional .pallet-badge-counter. Never use tabs to move between pages. Load tabs.js.",
        f"- [Pagination]({SITE}/components/pagination.html): <div class=\"pallet-pagination\"> right under the table, with rows per page, and Page n of N between outlined button icons.",
        f"- [Stepper]({SITE}/components/stepper.html): <ol class=\"pallet-stepper\"> with li.is-done, li[aria-current=\"step\"], li.is-error, li.is-disabled and plain li. Only for fixed-order tasks of three or more steps.",
        f"- [Status badge]({SITE}/components/status-badge.html): <span class=\"pallet-status-badge pallet-status-badge--success\">Covered</span>. Types are neutral (no modifier), --success, --warning and --error; add --comfortable outside tables. Only for states that change what people do, in sentence case.",
        f"- [Badge counter]({SITE}/components/badge-counter.html): <span class=\"pallet-badge-counter\">8</span>, with --info, --success, --warning, --error or --dot. Numbers only, next to a label, formatted for the person's locale.",
        f"- [Snackbar]({SITE}/components/snackbar.html): <div class=\"pallet-snackbar pallet-snackbar--success\" role=\"status\"> with an icon, .pallet-snackbar__body (title, text, one optional link button) and .pallet-snackbar__close. Bottom right, for short temporary feedback only.",
        f"- [Progress bar]({SITE}/components/progress-bar.html): .pallet-progress with .pallet-progress__row and a .pallet-progress__track role=\"progressbar\" holding .pallet-progress__bar. Always give it an aria-label.",
        f"- [Empty state]({SITE}/components/empty-state.html): .pallet-empty-state with an optional .pallet-icon-item, .pallet-empty-state__text (title and p) and .pallet-empty-state__actions with one filled button and an optional outlined help button.",
        f"- [Table]({SITE}/components/table.html): .pallet-table-block holding .pallet-table-toolbar (up to five actions), .pallet-table-batch (the bulk action bar, shown while rows are selected, with two link-button actions at most and a more menu) and .pallet-table-wrap > table.pallet-table. Column titles are one or two words; wrap long ones in .pallet-table__head with a title attribute. Use .pallet-skeleton rows while loading.",
        f"- [Card]({SITE}/components/card.html): .pallet-card with .pallet-card__head, __title and __sub. Never use a card to reveal more information or actions.",
        f"- [KPI card]({SITE}/components/kpi-card.html): .pallet-kpi-card with a .pallet-icon-item and a .pallet-key-value. The label stays on one line and cuts off with an ellipsis, so keep it to three or four words.",
        f"- [Key value]({SITE}/components/key-value.html): .pallet-key-value with __label, __value and an optional __meta.",
        f"- [List]({SITE}/components/list.html): <ol class=\"pallet-list\"> with .pallet-list__item (add is-done), __marker, __title and __desc. For simple data only; large or nested data goes in a table.",
        f"- [Avatar]({SITE}/components/avatar.html): <img class=\"pallet-avatar\" alt=\"Name\"> or .pallet-avatar--initials, in a .pallet-avatar-label. Use alt=\"\" when the name is written next to it.",
        f"- [Page heading]({SITE}/components/page-heading.html): .pallet-page-heading with an h1 (tabindex=-1, focused on load) and a p. Short titles that wrap.",
        f"- [Icon item]({SITE}/components/icon-item.html): .pallet-icon-item with --default, --success, --warning or --error, and --md for 60px.",
        f"- [Separator]({SITE}/components/separator.html): <hr class=\"pallet-separator\">.",
        f"- [Modal]({SITE}/components/modal.html): <dialog class=\"pallet-modal\"> with h2, .pallet-modal__body, a separator and .pallet-modal__actions (right-aligned, primary last, repeating the title's verb). Sizes --sm and --lg. Autofocus the first field or the primary button. One modal at a time.",
        f"- [Drawer]({SITE}/components/drawer.html): <dialog class=\"pallet-drawer\"> with .pallet-drawer__head (page heading and close button), .pallet-drawer__body and .pallet-drawer__foot. For longer tasks while the page stays in view.",
        "",
        f"- [Typography]({SITE}/foundations/typography.html): classes .pallet-display, .pallet-h1 to .pallet-h5, .pallet-body, .pallet-body-small, .pallet-label-regular, .pallet-label-medium and .pallet-label-semibold.",
        "",
        "States: hover, pressed (CSS :active) and focus come from the browser. Disabled uses aria-disabled=\"true\", or the disabled attribute on a button group input.",
        "",
        "## Pages",
        "",
    ]
    for group_name, links in NAV:
        for label, href in links:
            lines.append(f"- [{label}]({SITE}/{href})")
    # Standalone pages that sit outside the guides menu
    for label, href in [("Waybill, built with Pallet", "waybill.html"), ("Moodboard", "moodboard.html")]:
        lines.append(f"- [{label}]({SITE}/{href})")
    lines += ["", "## Tokens", "", "Each line gives the token name, its CSS variable and its value."]
    for name, (col, n, kind, val, web) in TOKENS.items():
        if kind == "S":
            continue
        var = web.replace("var(", "").replace(")", "")
        unit = "px" if kind == "F" and "font-weight" not in name else ""
        lines.append(f"- {name}: {var} = {val}{unit}")
    lines = [with_when(l) for l in lines]
    (ROOT / "llms.txt").write_text("\n".join(lines) + "\n")


# ---------------------------------------------------------------- home, Waybill and moodboard
TEMPLATES = [
    ("sign-in", "Sign in", "The sign-in screen pairs a short form with the five setup steps every new workspace goes through.", "button group, input field, checkbox, button, link button, list and dropdown"),
    ("create-account", "Create account", "Creating a workspace asks for five details, with the country setting the currency.", "button group, input field, dropdown, checkbox and button"),
    ("carriers", "Carriers", "Every connected carrier sits in one table with its services, coverage, status and last sync.", "side nav, header, page heading, tabs, badge counter, input field, dropdown, table and status badge"),
    ("carriers-deactivate", "Deactivate carriers", "A destructive modal confirms deactivating two carriers and says what happens to shipments already booked.", "backdrop, modal, separator, button and destructive button"),
    ("serviceability", "Serviceability", "KPI cards and a paginated table show which carriers deliver to each pincode from the chosen site.", "KPI card, icon item, key value, button group, table and pagination"),
    ("sites", "Sites and warehouses", "Each site gets a card with its capacity, orders today, carriers and opening hours.", "card, progress bar, key value, status badge and button group"),
    ("sites-added", "Site added", "A snackbar confirms the new site and links straight to it.", "snackbar and link button"),
    ("sites-add", "Add a site", "A drawer walks through adding a site in four steps, starting with its name, code and type.", "drawer, stepper, input field and radio"),
]


def frame(slug, title, cls=""):
    return (f'<div class="screen-frame {cls}"><iframe loading="lazy" src="waybill/{slug}.html#embed" title="{title} screen from Waybill" tabindex="-1" aria-hidden="true"></iframe></div>')


def build_home():
    import feedback_guides as FB
    thumbs = "".join(f'<a class="thumb" href="waybill.html#{s}">{frame(s, t)}<span>{t}</span></a>' for s, t, _, _ in TEMPLATES)
    body = f"""
<section class="hero" aria-labelledby="hero-title">
  <div class="hero-text">
    <h1 id="hero-title">A design system for fulfillment software</h1>
    <p>Pallet covers the screens fulfillment teams use every day, such as carrier management, rate cards and warehouses. Every component was built and tested on Waybill, a concept product you can explore on this site.</p>
    <div class="hero-actions"><a class="pallet-button pallet-button--filled" href="start.html"><span>Read the guides</span><span class="pallet-icon" aria-hidden="true">arrow_forward</span></a><a class="pallet-button pallet-button--outlined" href="{FIGMA}">{brand("figma")}<span>Open the Figma file</span></a><a class="pallet-link-button" href="ai.html"><span>Use it with AI tools</span></a></div>
  </div>
  <figure class="hero-shot">{frame("carriers", "Carriers", "is-hero")}<figcaption>The Carriers screen from Waybill, rendered live from Pallet's CSS.</figcaption></figure>
</section>
<section class="band" id="waybill" aria-labelledby="w-title">
  <div class="band-head"><h2 id="w-title">Waybill screens built with Pallet</h2></div>
  <div class="thumbs" tabindex="0" aria-label="Waybill screens, swipe for more">{thumbs}</div>
  <p class="thumbs-count" aria-live="polite">1 of {len(TEMPLATES)}</p>
</section>
<section class="band" id="use" aria-labelledby="u-title">
  <div class="band-head"><h2 id="u-title">Ways to use Pallet</h2></div>
  <ul class="ways">
    <li><h3>In Figma</h3><p>Copy the Figma file into your drafts and use the components, variables and text styles in your own designs.</p><a class="pallet-link-button" href="{FIGMA}"><span>Open the Figma file</span></a></li>
    <li><h3>In code</h3><p>Link Pallet's stylesheets and write plain HTML with its class names. Pinning the version keeps your screens the same until you choose to upgrade.</p><a class="pallet-link-button" href="start.html#code"><span>See the setup</span></a></li>
    <li><h3>With AI tools</h3><div><p>Paste one prompt into an AI tool such as Claude, Cursor or v0, and it builds screens from Pallet's own rules.</p>{TOOLS}</div><a class="pallet-link-button" href="ai.html"><span>Copy the prompt</span></a></li>
  </ul>
</section>
<section class="band split" id="principles" aria-labelledby="p-title">
  <div class="split-head">
    <h2 id="p-title">Built for dense, operational screens</h2>
    <p>People in fulfillment scan long tables all day. These four rules keep those screens easy to read.</p>
  </div>
  <ul class="principles">
    <li><div class="principle-visual" aria-hidden="true"><div class="num-col"><span>Blue Dart</span><b>₹42.50</b><span>Delhivery</span><b>₹118.00</b><span>DTDC</span><b>₹7.25</b></div></div>
      <h3>Numbers line up</h3><p>Numbers use tabular figures, so prices, weights and AWB codes sit in straight columns. The zero is slashed, so an AWB code is never misread.</p></li>
    <li><div class="principle-visual" aria-hidden="true"><div class="num-col"><span>India</span><b>1,00,000</b><span>United States</span><b>100,000</b><span>Germany</span><b>100.000</b></div></div>
      <h3>Numbers in local format</h3><p>Counts and prices follow the reader's locale. A team in India reads 1,00,000 where a team in the US reads 100,000.</p></li>
    <li><div class="principle-visual" aria-hidden="true"><div class="ramp">{"".join(f'<i style="background:var(--pallet-{v})"></i>' for v in ["surface-default", "surface-subtle", "surface-muted", "border-default", "border-strong", "text-body", "text-default"])}<i class="ramp-accent"></i></div></div>
      <h3>One accent on cool greys</h3><p>A cool grey ramp does most of the work, and cobalt blue marks the one thing to act on.</p></li>
    <li><div class="principle-visual" aria-hidden="true"><div class="hair-rows"><span>Delhivery</span><span>1,240 orders</span><span>Blue Dart</span><span>860 orders</span><span>DTDC</span><span>312 orders</span></div></div>
      <h3>Lines instead of boxes</h3><p>Tables and lists are divided by thin lines instead of boxed cards, so busy screens stay calm.</p></li>
  </ul>
</section>
<section class="band split" id="about" aria-labelledby="a-title">
  <div class="split-head"><h2 id="a-title">Made by Mayank Jain</h2></div>
  <div class="about">
    <span class="pallet-avatar pallet-avatar--initials about-avatar" aria-hidden="true">MJ</span>
    <div class="about-text">
      <p>Mayank is a product designer with 13 years in B2B SaaS and enterprise software, including four years designing fulfillment software at ShipBob. He designed and built Pallet.</p>
      <div class="about-links"><a class="pallet-link-button" href="https://mayankjaindesign.com"><span>See the portfolio</span><span class="pallet-visually-hidden">, opens in a new tab</span><span class="pallet-icon" aria-hidden="true">open_in_new</span></a><a class="pallet-link-button" href="https://www.linkedin.com/in/maynkjain/"><span>LinkedIn</span><span class="pallet-visually-hidden">, opens in a new tab</span><span class="pallet-icon" aria-hidden="true">open_in_new</span></a></div>
    </div>
  </div>
</section>"""
    page("index.html", "Pallet design system", body, "Pallet is a design system for enterprise fulfillment software, free for personal use and built and tested on the concept product Waybill.", home=True)


def build_waybill():
    items = "".join(f"""<section id="{s}" class="screen-item"><h2>{t}</h2><p>{d} It uses the {comps}.</p>{frame(s, t)}<a class="pallet-link-button" href="waybill/{s}.html" target="_blank" rel="noopener"><span>See it live</span><span class="pallet-visually-hidden">, the {t} screen, opens in a new tab</span><span class="pallet-icon" aria-hidden="true">open_in_new</span></a></section>""" for s, t, d, comps in TEMPLATES)
    body = intro("Waybill, built with Pallet", "Waybill is a concept fulfillment app made only from Pallet components. It exists to test Pallet on real screens, with carriers, pincodes and warehouses instead of placeholder text.")
    body = body.replace('<h1 class="page-title">Waybill, built with Pallet</h1>',
                        '<div class="title-with-logo"><img src="waybill/assets/waybill-mark.svg" width="48" height="48" alt=""><h1 class="page-title">Waybill, built with Pallet</h1></div>')
    body += f"""<p>Each screen below is plain HTML and Pallet's CSS, rebuilt from the templates on the Patterns page of the Figma file. People who use Pallet can open any screen and copy its markup as a starting point.</p>
<div class="screen-list">{items}</div>"""
    page("waybill.html", "Waybill, built with Pallet", body, "Eight Waybill screens built from Pallet's components and CSS.", home=True)


def build_404():
    body = intro("This page doesn't exist", "The link may be old, or the page may have moved when Pallet was reorganised. The guides list every component and foundation on one page.")
    body += '<div style="display:flex;gap:var(--pallet-spacing-sm)"><a class="pallet-button pallet-button--filled" href="/start.html">Go to Using Pallet</a><a class="pallet-button pallet-button--outlined" href="/index.html">Go to the home page</a></div>'
    page("404.html", "Page not found", body, "This page doesn't exist on the Pallet design system site.", home=True, root=True)


def build_moodboard():
    board = "".join(f'<div class="mb-row"><span class="mb-car">{c}</span><span>{t}</span><span>{b}</span><span class="mb-st" style="color:#{col}">{s}</span></div>' for c, t, b, s, col in [
        ("Delhivery", "12:30", "Bay 1", "Departed", "a8d5b5"), ("Ecom Express", "13:45", "Bay 2", "Departed", "a8d5b5"), ("Xpressbees", "14:00", "Bay 4", "Loading", "f2c98a"),
        ("Blue Dart", "14:15", "Bay 3", "Loading", "f2c98a"), ("Shadowfax", "14:30", "Bay 6", "Delayed", "f4b4ad"), ("DTDC", "16:00", "Bay 5", "Scheduled", "b8bfc9"), ("India Post", "17:30", "Bay 2", "Scheduled", "b8bfc9")])
    bars = "".join(f'<i style="width:{w}px;margin-right:{m}px"></i>' for w, m in [(3,3),(4,2),(2,2),(3,2),(5,3),(2,2),(4,4),(2,3),(2,4),(2,2),(2,2),(5,4),(2,3),(2,3),(3,4),(2,2),(5,3),(5,3),(2,3),(3,2),(5,2),(5,2),(5,3),(4,4),(3,4),(5,4),(3,3),(2,3),(2,2),(5,3),(5,4),(3,4),(3,2),(2,4),(2,3),(2,4),(4,2),(2,3),(3,3),(5,4),(5,4),(2,2),(3,4),(2,2),(3,4),(3,0)])
    signs = "".join(f'<div class="mb-sign"><b lang="{l}">{w}</b><span>{n}</span></div>' for w, n, l in [("Exit", "English", "en"), ("निकास", "Hindi", "hi"), ("مخرج", "Arabic", "ar"), ("出口", "Japanese", "ja")])
    manifest = "".join(f'<div class="mb-mrow"><span>{a}</span><span>{b}</span><span>{c}</span></div>' for a, b, c in [("7800 4012 0090", "560034", "1.2 kg"), ("7800 4012 0091", "110017", "0.4 kg"), ("7800 4012 0094", "400076", "2.8 kg")])
    words = "".join(f'<span class="w{s}">{t}</span>' for t, s in [("Operational", 2), ("Tabular", 5), ("Scannable", 1), ("Calm under pressure", 6), ("Hairlines", 1), ("Multilingual", 4), ("Precise", 2), ("One accent", 5), ("Honest status", 3), ("Grid-true", 1), ("Dense but legible", 4), ("Cool neutrals", 2), ("Fast to act", 3), ("Quiet chrome", 2), ("Trustworthy", 1)])
    rows = [("Tabular", "Shipping labels, departure boards", "IBM Plex Sans with tabular figures everywhere numbers sit in columns, and the slashed zero for AWB codes"),
            ("Multilingual", "Floor signage", "Plex sister families for Devanagari, Arabic and Japanese, loaded through one font stack"),
            ("Cool neutrals, one accent", "Concrete floors with painted lanes", "A 12-step cool grey ramp does most of the work, and cobalt marks the one thing to act on"),
            ("Honest status", "Departure board states", "Four status ramps that always carry a word and are never used for decoration"),
            ("Dense but legible", "Manifests and dispatch boards", "Minor third type scale from 16px, nothing under 14px, and density set by row height"),
            ("Grid-true", "Pallet and carton modules", "Spacing in 4px steps from 4 to 64, with 6 and 8px corner radius"),
            ("Quiet chrome", "Paper manifests", "Hairline dividers in tables and lists in place of boxed cards")]
    body = intro("Moodboard", "This is where the foundations came from. Pallet started with a list of keywords for how fulfillment screens should feel. Then each keyword was matched to something an operations team already trusts on the warehouse floor, redrawn here in Pallet's own type and colours.")
    body += f"""<section id="keywords"><h2>Keywords</h2><div class="mb-words">{words}</div></section>
<section id="references"><h2>References</h2><div class="mb-grid">
  <figure class="mb-item mb-a"><div class="mb-label"><div class="mb-lhead"><b>Waybill</b><span>Surface, prepaid</span></div><div class="mb-addr"><div><small>From</small><b>Gurugram FC-1</b><span>Sector 37, 122001</span></div><div><small>To</small><b>Koramangala</b><span>Bengaluru, 560034</span></div></div><div class="mb-bars" aria-hidden="true">{bars}</div><b class="mb-awb">AWB 7800 4012 0090</b><div class="mb-meta"><span>1.2 kg</span><span>30 × 20 × 15 cm</span><b>COD ₹1,240</b></div></div><figcaption>Shipping labels gave us tabular numbers, the slashed zero in AWB codes and hierarchy built from weight instead of colour.</figcaption></figure>
  <figure class="mb-item mb-b"><div class="mb-board"><div class="mb-bhead"><b>Outbound, Gurugram FC-1</b><b>14:05</b></div>{board}</div><figcaption>Departure boards show how dense rows stay readable when status is a word in a colour, never a colour alone.</figcaption></figure>
  <figure class="mb-item mb-c"><div class="mb-bay" aria-hidden="true"><i></i><b>Bay 3</b></div><figcaption>Warehouse floors are cool grey concrete with one painted colour marking the path to follow.</figcaption></figure>
  <figure class="mb-item mb-d"><div class="mb-signs">{signs}</div><figcaption>Floor signage repeats one message in four scripts at the same weight and size.</figcaption></figure>
  <figure class="mb-item mb-e"><div class="mb-sizes" aria-hidden="true">{"".join(f'<span><i style="width:{s}px;height:{s}px"></i>{s}</span>' for s in (8, 16, 24, 32, 48))}</div><figcaption>Pallets and cartons come in modules, so every size snaps to a 4px step.</figcaption></figure>
  <figure class="mb-item mb-f"><div class="mb-manifest"><b>Manifest, 23 Nov, Bay 3</b>{manifest}</div><figcaption>Paper manifests separate rows with hairlines, not boxes.</figcaption></figure>
</div></section>
<section id="decisions"><h2>How the keywords became foundations</h2>{table(["Keyword", "Reference", "Foundation decision"], [[a, b, c2] for a, b, c2 in rows])}
<p>Some decisions changed while the system was built. The grey ramp ended up with 13 steps, spacing stops at 48px and radius uses 1, 2, 4 and 8px. The foundation pages always have the current values.</p></section>"""
    page("moodboard.html", "Moodboard", body, "The references behind Pallet's foundations, from shipping labels to warehouse floors.", home=True)


if __name__ == "__main__":
    build_index()
    build_colour()
    build_type()
    build_spacing()
    build_button()
    build_destructive()
    build_link()
    build_icon()
    build_group()
    import inputs_guides
    inputs_guides.build_all()
    import selection_guides
    selection_guides.build_all()
    import navigation_guides
    navigation_guides.build_all()
    import feedback_guides
    feedback_guides.build_all()
    import data_guides
    data_guides.build_all()
    import overlay_guides
    overlay_guides.build_all()
    build_families()
    build_ai()
    build_home()
    build_waybill()
    build_moodboard()
    build_llms()
    build_404()
    print("built")
