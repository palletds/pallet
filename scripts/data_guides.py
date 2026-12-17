"""Guides for the Data display family: table, card, KPI card, key value, list, avatar, page heading, icon item and separator.

Kept short on purpose. They cover the rows marked Include in the "Research by component" sheet (decided 15 Dec 2026),
and keep the Pallet draft for KPI card, key value and separator, which no researched system documents:
- table: column titles of one or two words in sentence case; long titles wrap to two lines, then cut off with a tooltip;
  a toolbar above with up to five actions; a bulk action bar when rows are selected (two actions at most, the rest in a more menu, as in Figma's bulk-action); skeleton rows while loading.
  Sort arrows always show (Carbon's hover-only arrows were removed), and table.js sorts the rows. The toolbar, batch bar and skeleton rows are not
  in Figma yet: the user asked for them on the site first.
- card: never used to reveal secondary information or actions
- list: for simple read-only or single-choice data; nested or large data goes in a table
- avatar: the person's name is the alt text; decorative avatars are skipped by screen readers
- page heading: short titles that say what to expect, wrapping rather than cutting off; focus moves to the title on load
"""
import build_site as S
import feedback_guides as FB

UP = "../waybill/assets"


def entity(code, name):
    return f'<span class="pallet-table__entity"><span class="pallet-badge-counter">{code}</span>{name}</span>'


def sort_th(label, cls="", title=None, wrap=False):
    t = f' title="{title}"' if title else ""
    inner = f'<span class="pallet-table__head">{label}</span>' if wrap else label
    return f'<th scope="col" class="{cls}"{t} aria-sort="none"><button type="button" class="pallet-table__sort">{inner}</button></th>'


ROWS = [("110017", ("ND", "New Delhi"), "Delhi", "6 of 8", ("Covered", "success")),
        ("560034", ("BL", "Bengaluru"), "Karnataka", "5 of 8", ("Prepaid only", "warning")),
        ("791110", ("IN", "Itanagar"), "Arunachal Pradesh", "0 of 8", ("Not covered", "error")),
        ("251002", ("LH", "Leh"), "Ladakh", "6 of 8", ("Covered", "success"))]


def table(select=False, rows=ROWS, wrap_head=False, cols=None):
    chk = lambda lab: f'<td class="is-check"><label class="pallet-checkbox"><input type="checkbox" aria-label="{lab}"></label></td>'
    head = ('<th scope="col" class="is-check"><label class="pallet-checkbox"><input type="checkbox" aria-label="Select all rows"></label></th>' if select else "")
    head += sort_th("Pincode") + sort_th("City") + sort_th("State")
    head += (sort_th("Carriers delivering to this pincode today", "is-number", "Carriers delivering to this pincode today", wrap=True) if wrap_head else '<th scope="col" class="is-number">Carriers</th>')
    head += sort_th("Coverage")
    body = ""
    for p, e, st, n, cov in rows:
        body += "<tr>" + (chk(f"Select {p}") if select else "") + f'<td><a href="#">{p}</a></td><td>{entity(*e)}</td><td>{st}</td><td class="is-number">{n}</td><td>{FB.badge(*cov)}</td></tr>'
    colgroup = "<colgroup>" + ('<col style="width:38px">' if select else "") + '<col><col style="width:22%"><col style="width:22%"><col style="width:' + ("120px" if wrap_head else "16%") + '"><col></colgroup>'
    return f'<div class="pallet-table-wrap"><table class="pallet-table">{colgroup}<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def skeleton_table():
    head = "".join(f'<th scope="col">{h}</th>' for h in ["Pincode", "City", "State", "Coverage"])
    row = '<tr aria-hidden="true">' + "".join(f'<td><span class="pallet-skeleton{" pallet-skeleton--short" if i % 2 else ""}"></span></td>' for i in range(4)) + "</tr>"
    return (f'<div class="pallet-table-wrap" aria-busy="true"><table class="pallet-table" aria-label="Pincodes, loading"><thead><tr>{head}</tr></thead>'
            f"<tbody>{row * 4}</tbody></table></div>")


def toolbar():
    search = ('<div class="pallet-input-field" style="width:280px;max-width:100%"><div class="pallet-field">' + S.icon("search")
              + '<input type="search" aria-label="Search pincode or city" placeholder="Search pincode or city"></div></div>')
    left = f'<div class="pallet-table-toolbar__group">{search}</div>'
    right = ('<div class="pallet-table-toolbar__group">' + S.btn("button", "outlined", "Download CSV", left="download")
             + S.btn("button", "filled", "Upload pincodes", left="upload") + S.ibtn("outlined", "more_vert", "More actions") + "</div>")
    return f'<div class="pallet-table-toolbar">{left}{right}</div>'


def batch_bar():
    lb = lambda t: f'<button type="button" class="pallet-link-button"><span>{t}</span></button>'
    return ('<div class="pallet-table-batch" role="region" aria-label="Bulk actions"><span data-count aria-live="polite">0 rows selected</span>'
            '<div class="pallet-table-batch__actions">' + lb("Mark prepaid") + lb("Export") + S.ibtn("transparent", "more_vert", "More bulk actions") + "</div></div>")


def table_block():
    return f'<div class="pallet-table-block" style="width:100%">{toolbar()}{batch_bar()}{table(select=True)}</div>'


def empty_table():
    head = "".join(f'<th scope="col">{h}</th>' for h in ["Carrier", "Service", "Pincodes", "Status"])
    es = FB.empty("Add your first carrier", "Connect a carrier to start booking pickups.", "local_shipping", "Add carrier", title_tag="h4")
    return (f'<div class="pallet-table-wrap"><table class="pallet-table"><thead><tr>{head}</tr></thead>'
            f'<tbody><tr><td colspan="4" style="height:auto;padding:var(--pallet-spacing-3xl) var(--pallet-spacing-lg)"><div style="display:flex;justify-content:center">{es}</div></td></tr></tbody></table></div>')


def kpi(ic, kind, label, value, meta):
    return (f'<div class="pallet-kpi-card"><span class="pallet-icon-item{" pallet-icon-item--" + kind if kind else ""}">{S.icon(ic)}</span>'
            f'<div class="pallet-key-value"><span class="pallet-key-value__label">{label}</span><span class="pallet-key-value__value">{value}</span>'
            f'<span class="pallet-key-value__meta">{meta}</span></div></div>')


def kv(label, value, meta=None):
    m = f'<span class="pallet-key-value__meta">{meta}</span>' if meta else ""
    return f'<div class="pallet-key-value"><span class="pallet-key-value__label">{label}</span><span class="pallet-key-value__value">{value}</span>{m}</div>'


def avatar(initials=None, img=None, state=None, label="Mayank Jain"):
    st = f" is-{state}" if state else ""
    if img:
        return f'<img class="pallet-avatar{st}" src="{img}" alt="{label}">'
    return f'<span class="pallet-avatar pallet-avatar--initials{st}" role="img" aria-label="{label}">{initials}</span>'


def avatar_label(name="Mayank Jain", role="Admin", img=f"{UP}/avatar.png"):
    pic = f'<img class="pallet-avatar" src="{img}" alt="">' if img else avatar("MJ", label="")
    return (f'<div class="pallet-avatar-label">{pic}<div class="pallet-avatar-label__text">'
            f'<span class="pallet-avatar-label__name">{name}</span><span class="pallet-avatar-label__role">{role}</span></div></div>')


def list_steps(steps, done=1):
    items = ""
    for i, (t, d) in enumerate(steps):
        is_done = i < done
        marker = S.icon("done") if is_done else str(i + 1)
        items += (f'<li class="pallet-list__item{" is-done" if is_done else ""}"><span class="pallet-list__marker" aria-hidden="true">{marker}</span>'
                  f'<div><div class="pallet-list__title">{t}{"<span class=\"pallet-visually-hidden\">, done</span>" if is_done else ""}</div><div class="pallet-list__desc">{d}</div></div></li>')
    return f'<ol class="pallet-list">{items}</ol>'


def card(title, sub, body=""):
    return (f'<div class="pallet-card" style="width:300px;max-width:100%"><div class="pallet-card__head"><div><div class="pallet-card__title">{title}</div>'
            f'<div class="pallet-card__sub">{sub}</div></div></div>{body}</div>')


def white(inner, width=None):
    w = f"width:{width}px;max-width:100%;" if width else ""
    return f'<div style="{w}background:var(--pallet-surface-default);border:var(--pallet-border-weight-sm) solid var(--pallet-border-default);border-radius:var(--pallet-radius-md);padding:var(--pallet-spacing-xl)">{inner}</div>'


ROW = '<div class="mock-row" style="gap:var(--pallet-spacing-xl);align-items:flex-start">{}</div>'


# ---------------------------------------------------------------- Table
def build_table():
    b = S.intro("Table", "A table lists records that share the same fields, such as pincodes or carriers, so people can scan, compare and act on them.")
    b += S.section("when-to-use", "When to use", S.example("Many records with the same fields", table(),
        S.points("Use a table when there are many records and people compare them field by field.",
                 "For a few simple items, such as setup steps, use a list instead."), "top is-white"))

    cols = S.table(["Cell", "Use it for", "Example"], [
        ["Text", "Words, left-aligned", "Karnataka"],
        ["Numeric", "Numbers, right-aligned so they line up", '<span style="display:inline-flex;flex-direction:column;align-items:flex-end;min-width:72px;font-variant-numeric:tabular-nums">' + "".join(f"<span>{n}</span>" for n in ["1,240", "86", "12,904"]) + "</span>"],
        ["Link", "The value that opens the record", '<a class="pallet-link-button" href="#"><span>560034</span></a>'],
        ["Avatar", "A name with a short code or picture", entity("BL", "Bengaluru")],
        ["Badge", "A state, with a status badge", FB.badge("Prepaid only", "warning")],
        ["Checkbox", "Selecting rows for batch actions", '<label class="pallet-checkbox"><input type="checkbox" aria-label="Select row"></label>'],
        ["Icon", "A yes or no value, with a label for screen readers", S.icon("event_available")],
    ])
    b += S.section("cell-types", "Cell types", cols + S.points(
        "Pick the cell type by the kind of value in the column, and use the same type all the way down."))

    b += S.section("column-titles", "Column titles", S.example("Short titles, and long ones that wrap", table(wrap_head=True, rows=ROWS[:2]),
        S.points("Write column titles in one or two words, in sentence case, such as Coverage.",
                 "Every sortable column shows the sort arrows, so people can see which columns they can sort.",
                 "When a title doesn't fit, it wraps to a second line. Past two lines, it cuts off, and the full title shows in a tooltip when people hover over it."), "top is-white"))

    b += S.section("sorting", "Sorting", S.example("Select a column title to sort", table(rows=ROWS),
        S.points("Every sortable column shows both arrows in light grey, so people can see which columns they can sort.",
                 "Selecting a title sorts the rows from lowest to highest, and the up arrow turns dark.",
                 "Selecting it again reverses the order, and the down arrow turns dark.",
                 "Only one column is sorted at a time. Sorting another column clears the first one."), "top is-white"))

    b += S.section("toolbar", "Toolbar", S.example("Actions above the table", f'<div style="width:100%">{toolbar()}</div>',
        S.points("Put the actions for the whole table in a toolbar right above it, with search and filters on the left.",
                 "Show up to five actions. Put the rest in a more menu at the end.",
                 "Use one filled button at most, for the main action."), "top is-white"))

    b += S.section("selecting", "Selecting rows", S.example("Bulk actions", table_block(),
        S.points("When people check one or more rows, the bulk action bar takes the toolbar's place.",
                 "The bar says how many rows are selected, on the left.",
                 "Show two actions at most, as link buttons, such as Mark prepaid and Export. Put the rest in the more menu at the end.",
                 "Unchecking every row brings the toolbar back. Try it by checking a row."), "top is-white")
        + S.props_table([
            ["Show more-actions", "This shows or hides the more menu. Hide it when there are only one or two actions.", "Leave out the more_vert button icon. The bar keeps its height either way."],
        ]))

    b += S.section("loading", "Loading", S.example("Skeleton rows", skeleton_table(),
        S.points("While a table loads, show grey skeleton rows in place of the data, not a spinner.",
                 "Keep the real column titles, so people know what is coming."), "top is-white"))

    b += S.section("empty", "Empty table", S.example("No rows yet", empty_table(),
        "When a table has no rows, keep the column titles and put an empty state where the rows would be.", "top is-white"))

    sorts = ('<div class="pallet-table-wrap" style="width:520px;max-width:100%"><table class="pallet-table"><thead><tr>'
             '<th scope="col" aria-sort="none"><span class="pallet-table__sort">Default</span></th>'
             '<th scope="col" aria-sort="ascending"><span class="pallet-table__sort">Ascending</span></th>'
             '<th scope="col" aria-sort="descending"><span class="pallet-table__sort">Descending</span></th></tr></thead></table></div>')
    b += S.section("variants", "Variants and properties", S.variants("Sort arrows", [[("Default, ascending and descending", sorts)]], "is-white")
        + S.props_table([
            ["Column type", "Type can be checkbox, icon, status, text, avatar, link or numbers. It sets the cells all the way down.", "Use the cell markup from Cell types, with <code>is-number</code> on number columns and <code>is-check</code> on the checkbox column."],
            ["Header cell type and state", "A header cell can hold text, a checkbox or nothing, with default and hover states.", "Use <code>&lt;th scope=\"col\"&gt;</code>. Hover comes from the browser."],
            ["Show sort arrow", "This shows the sort arrows after the title.", "Wrap the title in <code>&lt;button type=\"button\" class=\"pallet-table__sort\"&gt;</code>. Load <code>table.js</code> to sort the rows."],
            ["Sort arrow type", "The arrows can be default, ascending or descending.", "Set <code>aria-sort</code> on the header cell to none, ascending or descending."],
            ["Cell type and state", "Each cell type has default, hover, selected and empty states.", "Hover comes from the browser on the row. A checked row gets <code>is-selected</code> from <code>table.js</code>. Leave an empty cell blank."],
        ]))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "Use a real <code>&lt;table&gt;</code> with <code>&lt;th scope=\"col\"&gt;</code> for each column title."),
        ("Sorting", "Each sortable title is a button, so people can sort with the keyboard. <code>table.js</code> sets <code>aria-sort</code> on the sorted column to ascending or descending, and to none on the others."),
        ("Checkboxes", "Give each row's checkbox a label that names the row, such as Select 560034. The header checkbox is Select all rows."),
        ("Bulk action bar", "The count in the bar is read out as it changes, because it has <code>aria-live=\"polite\"</code>. Load <code>table.js</code> for the bar."),
        ("Loading", "Mark the table <code>aria-busy=\"true\"</code> while it loads, and hide the skeleton rows from screen readers."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part and state", "Fill", "Border", "Text"], [
        ["header", "surface/subtle", "border/default at the bottom", "text/body, label-semibold"],
        ["header hover", "surface/subtle", "border/default at the bottom", "text/default"],
        ["row", "surface/default", "border/default at the bottom", "text/default, label-regular"],
        ["row hover", "surface/subtle", "border/default at the bottom", "Same as the row"],
        ["row selected", "surface/selected-subtle", "border/default at the bottom", "Same as the row"],
        ["bulk action bar", "surface/default", "border/default, with radius/md corners", "text/default, label-semibold"],
        ["skeleton", "surface/muted", "None", "None"],
    ]) + "<p>Header cells are 40px tall with spacing/sm padding above and below. Body rows are 52px tall with spacing/md padding. Cells sit spacing/md from the sides. The bulk action bar is at least size/row (52px) tall, so it keeps its height when the more menu is hidden. It has spacing/md padding at the sides and none above or below, with the count and the actions at either end and spacing/lg between the actions.</p>")

    b += S.section("code", "Use it in code", "<p>Add <code>table.js</code> once per page for selecting rows and the batch actions bar.</p>" + S.code(f'<script src="{S.CDN}/table.js" defer></script>\n' + '''
<div class="pallet-table-block">
  <div class="pallet-table-toolbar">
    <div class="pallet-table-toolbar__group"><!-- search and filters --></div>
    <div class="pallet-table-toolbar__group"><!-- up to five actions --></div>
  </div>
  <div class="pallet-table-batch" role="region" aria-label="Bulk actions">
    <span data-count aria-live="polite"></span>
    <div class="pallet-table-batch__actions">
      <button type="button" class="pallet-link-button"><span>Mark prepaid</span></button>
      <button type="button" class="pallet-link-button"><span>Export</span></button>
      <button type="button" class="pallet-button-icon pallet-button-icon--transparent" aria-label="More bulk actions"><span class="pallet-icon" aria-hidden="true">more_vert</span></button>
    </div>
  </div>
  <div class="pallet-table-wrap">
    <table class="pallet-table">
      <thead><tr>
        <th scope="col" class="is-check"><label class="pallet-checkbox"><input type="checkbox" aria-label="Select all rows"></label></th>
        <th scope="col" aria-sort="none"><button type="button" class="pallet-table__sort">Pincode</button></th>
        <th scope="col" class="is-number">Carriers</th>
      </tr></thead>
      <tbody><tr>
        <td class="is-check"><label class="pallet-checkbox"><input type="checkbox" aria-label="Select 560034"></label></td>
        <td><a href="/pincodes/560034">560034</a></td>
        <td class="is-number">5 of 8</td>
      </tr></tbody>
    </table>
  </div>
</div>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Pagination", "pagination.html", S.ibtn("outlined", "chevron_right", "Next page"), "Use pagination right under a long table."),
        ("Status badge", "status-badge.html", FB.badge("Covered", "success"), "Use a status badge for a state in a table cell."),
        ("List", "list.html", '<span class="mock-text">1. Add a site</span>', "Use a list for a few simple items."),
    ]))
    S.page("components/table.html", "Table", b, "How to use the Pallet table.")


# ---------------------------------------------------------------- Card
def build_card():
    b = S.intro("Card", "A card groups a few facts about one thing, such as a site, inside a bordered box.")
    body = '<hr class="pallet-separator">' + '<div class="mock-row" style="gap:var(--pallet-spacing-2xl)">' + kv("Orders today", "1,240") + kv("Carriers", "6") + "</div>"
    b += S.section("when-to-use", "When to use", S.example("Facts about one thing", card("Gurugram FC-1", "Own warehouse, Haryana", body),
        S.points("Use a card to group a few facts about one thing, such as a site's orders and carriers.",
                 "Never use a card to reveal more information or actions when people open or hover it. Use a modal or a menu for that."), "is-white"))
    b += S.section("variants", "Variants and properties", S.variants("Heading and description", [[("Heading and description", card("Gurugram FC-1", "Own warehouse, Haryana")), ("Heading only", card("Bhiwandi FC-2", "").replace('<div class="pallet-card__sub"></div>', ""))]], "is-white")
        + S.props_table([
            ["Show heading", "This shows the heading in label-medium.", "Use <code>.pallet-card__title</code>."],
            ["Show description", "This shows the line under the heading in label-regular.", "Use <code>.pallet-card__sub</code>."],
        ]))
    b += S.section("tokens", "Tokens", S.tokens_table(["Part", "Fill", "Border", "Text"], [
        ["card", "surface/default", "border/default", "None"],
        ["heading", "None", "None", "text/default"],
        ["description", "None", "None", "text/body"],
    ]) + "<p>The card has spacing/lg padding and radius/lg corners. The heading and description are spacing/2xs apart.</p>")
    b += S.section("code", "Use it in code", S.code('''
<div class="pallet-card">
  <div class="pallet-card__head">
    <div>
      <div class="pallet-card__title">Gurugram FC-1</div>
      <div class="pallet-card__sub">Own warehouse, Haryana</div>
    </div>
  </div>
</div>
'''))
    b += S.section("related", "Related", S.related_list([
        ("KPI card", "kpi-card.html", '<span class="mock-text">19,840 pincodes</span>', "Use a KPI card for one key number."),
    ]))
    S.page("components/card.html", "Card", b, "How to use the Pallet card.")


# ---------------------------------------------------------------- KPI card
def build_kpi_card():
    b = S.intro("KPI card", "A KPI card shows one key number at the top of a page, such as how many pincodes a site delivers to.")
    row = ('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:var(--pallet-spacing-xl);width:100%">'
           + kpi("map", "", "Pincodes you deliver to", "19,840", "Shipped from FC-1") + kpi("check_circle", "success", "Covered by a carrier", "19,212", "96.8% coverage")
           + kpi("warning", "warning", "Prepaid orders only", "1,252", "42 more than last week") + "</div>")
    b += S.section("when-to-use", "When to use", S.example("Key numbers for a page", row,
        S.points("Use KPI cards for the few numbers people check first on a page, such as coverage on Serviceability.",
                 "Keep to four cards or fewer in a row, so each number stands out."), "top"))
    b += S.section("anatomy", "Anatomy", S.anatomy(
        kpi("map", "", "Pincodes you deliver to", "1,19,840", "From FC-1"),
        [{"n": 1, "sel": ".pallet-icon-item", "side": "top", "frac": 0.5},
         {"n": 2, "sel": ".pallet-key-value__label", "side": "top", "frac": 0.6},
         {"n": 3, "sel": ".pallet-key-value__value", "side": "bottom", "frac": 0.86},
         {"n": 4, "sel": ".pallet-key-value__meta", "side": "bottom", "frac": 0.3}],
        ".pallet-kpi-card",
        ["The icon item shows what the number is about. Its colour can match the number's meaning, such as warning.",
         "The label says what is counted.", "The value is the number, in h5.", "The description gives context, such as a change since last week."]))
    types = ('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:var(--pallet-spacing-xl);width:100%">'
             + kpi("map", "", "Pincodes you deliver to", "19,840", "Shipped from FC-1")
             + kpi("check_circle", "success", "Covered by a carrier", "19,212", "96.8% coverage")
             + kpi("warning", "warning", "Prepaid orders only", "1,252", "42 more than last week")
             + kpi("block", "error", "No carrier delivers", "628", "North East and Ladakh") + "</div>")
    b += S.section("variants", "Variants and properties", S.variants("Icon types", [[("Info", kpi("map", "", "Pincodes you deliver to", "19,840", "Shipped from FC-1")), ("Success", kpi("check_circle", "success", "Covered by a carrier", "19,212", "96.8% coverage"))],
        [("Warning", kpi("warning", "warning", "Prepaid orders only", "1,252", "42 more than last week")), ("Error", kpi("block", "error", "No carrier delivers", "628", "North East and Ladakh"))]])
        + S.props_table([
            ["Icon item type", "The icon item can be info, default, success, warning or error.", "Add <code>pallet-icon-item--default</code>, <code>--success</code>, <code>--warning</code> or <code>--error</code> to the icon item. Info needs no modifier."],
            ["Swap icon", "This changes the icon in the icon item.", "Change the icon name inside the icon item."],
            ["Show key", "This shows the label above the number.", "Use <code>.pallet-key-value__label</code>."],
            ["Show value", "This shows the number.", "Use <code>.pallet-key-value__value</code>."],
            ["Show description", "This shows the line of context under the number.", "Use <code>.pallet-key-value__meta</code>, or leave it out."],
        ]))
    long_label = ('<div style="width:270px;max-width:100%">' + kpi("map", "", "Pincodes you deliver to from every site", "19,840", "Shipped from FC-1").replace(
        'class="pallet-key-value__label"', 'class="pallet-key-value__label" title="Pincodes you deliver to from every site"') + "</div>")
    b += S.section("content", "Content", S.example("Label and description", kpi("warning", "warning", "Prepaid orders only", "1,252", "42 more than last week"),
        S.points("Write the label as what is counted, in sentence case.", "Format the number for the person's locale.",
                 "Use the description for context that helps people act, such as the change since last week."))
        + S.example("Long labels", long_label,
        S.points("A label never wraps onto a second line. When it is too long for the card, it cuts off with an ellipsis, and the full label shows in a tooltip.",
                 "Avoid long labels, so they never need to cut off. Aim for three or four words, such as Prepaid orders only.")))
    b += S.section("tokens", "Tokens", S.tokens_table(["Part", "Fill", "Border", "Text"], [
        ["card", "surface/default", "border/default", "None"],
        ["label", "None", "None", "text/body, label-regular"],
        ["value", "None", "None", "text/default, h5"],
        ["description", "None", "None", "text/placeholder, body-small"],
    ]) + "<p>The card has spacing/2xl padding, radius/lg corners and spacing/md between the icon and the text.</p>")
    b += S.section("code", "Use it in code", S.code('''
<div class="pallet-kpi-card">
  <span class="pallet-icon-item pallet-icon-item--warning"><span class="pallet-icon" aria-hidden="true">warning</span></span>
  <div class="pallet-key-value">
    <span class="pallet-key-value__label">Prepaid orders only</span>
    <span class="pallet-key-value__value">1,252</span>
    <span class="pallet-key-value__meta">42 more than last week</span>
  </div>
</div>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Key value", "key-value.html", kv("Orders today", "1,240"), "Use key value for a label and value without a card."),
        ("Icon item", "icon-item.html", f'<span class="pallet-icon-item">{S.icon("map")}</span>', "Use an icon item for the icon in a KPI card."),
    ]))
    S.page("components/kpi-card.html", "KPI card", b, "How to use the Pallet KPI card.")


# ---------------------------------------------------------------- Key value
def build_key_value():
    b = S.intro("Key value", "Key value shows a label with its value, such as orders today, with an optional line of context.")
    b += S.section("when-to-use", "When to use", S.example("Facts with a label", ROW.format(kv("Orders today", "1,240", "Up 8% on Monday") + kv("Carriers", "6") + kv("Capacity", "64%", "Resets at midnight")),
        S.points("Use key value for single facts that people read at a glance, such as on a site card.", "For many values in rows, use a table."), "is-white"))
    b += S.section("variants", "Variants and properties", S.variants("With and without description", [[("Key, value and description", kv("Orders today", "1,240", "Up 8% on Monday")), ("Key and value", kv("Carriers", "6"))]], "is-white") + S.props_table([
        ["Show key", "This shows the label above the value.", "Use <code>.pallet-key-value__label</code>."],
        ["Show value", "This shows the value.", "Use <code>.pallet-key-value__value</code>."],
        ["Show description", "This shows a line of context under the value.", "Use <code>.pallet-key-value__meta</code>."],
    ]))
    b += S.section("tokens", "Tokens", S.tokens_table(["Part", "Text"], [
        ["key", "text/body, label-regular"], ["value", "text/default, h5"], ["description", "text/placeholder, body-small"],
    ]) + "<p>The parts are spacing/xs apart.</p>")
    b += S.section("code", "Use it in code", S.code('''
<div class="pallet-key-value">
  <span class="pallet-key-value__label">Orders today</span>
  <span class="pallet-key-value__value">1,240</span>
  <span class="pallet-key-value__meta">Up 8% on Monday</span>
</div>
'''))
    b += S.section("related", "Related", S.related_list([("KPI card", "kpi-card.html", '<span class="mock-text">19,840 pincodes</span>', "Use a KPI card to give a key number more weight.")]))
    S.page("components/key-value.html", "Key value", b, "How to use Pallet key value.")


# ---------------------------------------------------------------- List
def build_list():
    b = S.intro("List", "A list shows a few simple items in order, such as the steps to set up an account.")
    steps = [("Create your account", "Your work email and a password."), ("Add your first site", "Where your orders ship from."), ("Connect a carrier", "Who picks up and delivers your orders.")]
    b += S.section("when-to-use", "When to use", S.example("A few simple items", white(list_steps(steps), 420),
        S.points("Use a list for simple data that people only read, or pick one item from.",
                 "When the data is large, or items have items inside them, use a table instead.")))
    b += S.section("variants", "Variants and properties", S.variants("Marker types", [[("Filled, for a step that is done", list_steps([("Create your account", "Your work email and a password.")], done=1)), ("Unfilled, with the step number", list_steps([("Add your first site", "Where your orders ship from.")], done=0))]], "is-white") + S.props_table([
        ["Marker type", "The marker can be unfilled, with the step number, or filled, with a check for a step that is done.", "Add <code>is-done</code> to the <code>.pallet-list__item</code>."],
        ["Show header and Show description", "These show the item's title and the line under it.", "Use <code>.pallet-list__title</code> and <code>.pallet-list__desc</code>."],
    ]))
    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "Use an ordered list when the order matters, such as steps."),
        ("Done steps", "Say that a step is done in text too, such as a hidden \", done\" after the title, because the check is only an icon."),
    ]))
    b += S.section("tokens", "Tokens", S.tokens_table(["Part", "Fill", "Border", "Text"], [
        ["marker", "surface/default", "border/default", "text/default, label-semibold"],
        ["marker done", "surface/action", "border/action", "icons/on-action"],
        ["title", "None", "None", "text/default, label-semibold"],
        ["description", "None", "None", "text/body, label-regular"],
    ]) + "<p>Each item has spacing/sm padding and spacing/sm between the 40px marker and the text.</p>")
    b += S.section("code", "Use it in code", S.code('''
<ol class="pallet-list">
  <li class="pallet-list__item is-done">
    <span class="pallet-list__marker" aria-hidden="true"><span class="pallet-icon">done</span></span>
    <div><div class="pallet-list__title">Create your account<span class="pallet-visually-hidden">, done</span></div><div class="pallet-list__desc">Your work email and a password.</div></div>
  </li>
  <li class="pallet-list__item">
    <span class="pallet-list__marker" aria-hidden="true">2</span>
    <div><div class="pallet-list__title">Add your first site</div><div class="pallet-list__desc">Where your orders ship from.</div></div>
  </li>
</ol>
'''))
    b += S.section("related", "Related", S.related_list([("Table", "table.html", '<span class="mock-text">Many records</span>', "Use a table for large or nested data.")]))
    S.page("components/list.html", "List", b, "How to use the Pallet list.")


# ---------------------------------------------------------------- Avatar
def build_avatar():
    b = S.intro("Avatar", "An avatar shows who someone is, with their photo or initials, such as the person signed in to Waybill.")
    b += S.section("when-to-use", "When to use", S.example("A person with their role", white(avatar_label(), 280),
        S.points("Use an avatar with a label to show a person and their role, such as in the side nav.",
                 "Use initials when there is no photo.")))
    states = S.states_grid(["Default", "Hover", "Focus"], [
        ("Initials", lambda i: avatar("MJ", state=[None, "hover", "focus"][i])),
        ("Photo", lambda i: avatar(img=f"{UP}/avatar.png", state=[None, "hover", "focus"][i])),
    ])
    b += S.section("states", "States", S.example("Avatar states", states, "An avatar that opens something, such as an account menu, has hover and focus states."))
    b += S.section("variants", "Variants and properties", S.variants("Avatar label", [[("Avatar label", avatar_label())]], "is-white") + S.props_table([
        ["Type", "Type can be initials or image.", "Use an <code>&lt;img class=\"pallet-avatar\"&gt;</code>, or a span with <code>pallet-avatar--initials</code>."],
        ["Avatar label", "Show header, Show description and Show arrow add the name, the role and an arrow.", "Use <code>.pallet-avatar-label</code> with <code>__name</code> and <code>__role</code>."],
    ]))
    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Alt text", "Use the person's name as the alt text, such as alt=\"Mayank Jain\"."),
        ("Decorative", "When the name is already written next to the avatar, use an empty alt (<code>alt=\"\"</code>) so screen readers skip it."),
    ]))
    b += S.section("tokens", "Tokens", S.tokens_table(["Part and state", "Fill", "Text"], [
        ["avatar", "surface/muted", "text/default, label-semibold"],
        ["avatar hover", "surface/hover-strong", "Same as default"],
        ["avatar focus", "border/focus ring, at border-weight/md", "Same as default"],
        ["name", "None", "text/default, label-medium"],
        ["role", "None", "text/body, label-regular"],
    ]) + "<p>The avatar is 40px with radius/full. In an avatar label it sits spacing/sm from the text, with spacing/sm padding around.</p>")
    b += S.section("code", "Use it in code", S.code('''
<div class="pallet-avatar-label">
  <img class="pallet-avatar" src="mayank.png" alt="">
  <div class="pallet-avatar-label__text">
    <span class="pallet-avatar-label__name">Mayank Jain</span>
    <span class="pallet-avatar-label__role">Admin</span>
  </div>
</div>

<span class="pallet-avatar pallet-avatar--initials" role="img" aria-label="Mayank Jain">MJ</span>
'''))
    b += S.section("related", "Related", S.related_list([("Side nav", "side-nav.html", '<span class="mock-text">Main sections</span>', "Use the side nav, which shows the signed-in person at the bottom.")]))
    S.page("components/avatar.html", "Avatar", b, "How to use the Pallet avatar.")


# ---------------------------------------------------------------- Page heading
def build_page_heading():
    b = S.intro("Page heading", "The page heading is the title at the top of a page, with a short line under it that says what the page is for.")
    ph = lambda t, d, w=None: f'<div class="pallet-page-heading"{" style=\"width:" + str(w) + "px\"" if w else ""}><h2>{t}</h2><p>{d}</p></div>'
    b += S.section("when-to-use", "When to use", S.example("Every page", white(ph("Serviceability", "Which carriers deliver to each pincode, and how fast, from the site you pick.")),
        S.points("Start every page with a page heading.", "Write a short title that says what people will find, such as Serviceability.",
                 "Use the line under it to say what the page helps people do.")))
    b += S.section("content", "Content", S.example("Long titles wrap", white(ph("Carrier rate cards for Gurugram FC-1 and Bhiwandi FC-2", "Compare what each carrier charges by weight and zone.", 360), 420),
        "When a title is too long for the space, it wraps onto the next line. It never cuts off."))
    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Heading level", "Use the page's only <code>&lt;h1&gt;</code> for the title."),
        ("Focus on load", "When a page loads, move focus to the title, so screen reader users start there. Give the h1 <code>tabindex=\"-1\"</code> and call <code>focus()</code> on it."),
    ]))
    b += S.section("tokens", "Tokens", S.tokens_table(["Part", "Text"], [["title", "text/default, h3"], ["description", "text/body, body"]]) + "<p>The title and description are spacing/xs apart.</p>")
    b += S.section("code", "Use it in code", S.code('''
<div class="pallet-page-heading">
  <h1 tabindex="-1">Serviceability</h1>
  <p>Which carriers deliver to each pincode, and how fast, from the site you pick.</p>
</div>
<script>document.querySelector(".pallet-page-heading h1").focus();</script>
'''))
    b += S.section("related", "Related", S.related_list([("Breadcrumb", "breadcrumb.html", '<span class="mock-text">Warehouses / Sites</span>', "Use the breadcrumb in the header to show where the page sits.")]))
    S.page("components/page-heading.html", "Page heading", b, "How to use the Pallet page heading.")


# ---------------------------------------------------------------- Icon item
def build_icon_item():
    b = S.intro("Icon item", "An icon item is an icon in a coloured circle. It marks what a KPI card or an empty state is about.")
    kinds = [("", "Info", "map"), ("default", "Default", "inventory_2"), ("success", "Success", "check_circle"), ("warning", "Warning", "warning"), ("error", "Error", "error")]
    grid = S.states_grid([k[1] for k in kinds], [
        ("Small", lambda i: f'<span class="pallet-icon-item{" pallet-icon-item--" + kinds[i][0] if kinds[i][0] else ""}">{S.icon(kinds[i][2])}</span>'),
        ("Medium", lambda i: f'<span class="pallet-icon-item pallet-icon-item--md{" pallet-icon-item--" + kinds[i][0] if kinds[i][0] else ""}">{S.icon(kinds[i][2])}</span>'),
    ])
    b += S.section("variants", "Variants and properties", S.example("Types and sizes", grid, "")
        + S.props_table([
            ["Type", "Type can be info, default, success, warning or error.", "Add <code>pallet-icon-item--default</code>, <code>--success</code>, <code>--warning</code> or <code>--error</code>. Info needs no modifier."],
            ["Size", "Size can be small (40px) or medium (60px).", "Add <code>pallet-icon-item--md</code> for medium."],
            ["Swap icon", "This changes the icon.", "Change the icon name inside the span."],
        ]))
    b += S.section("tokens", "Tokens", S.tokens_table(["Type", "Fill", "Icon"], [
        ["info", "surface/selected-strong", "icons/action"], ["default", "surface/hover-strong", "icons/default"],
        ["success", "surface/success-subtle", "icons/success"], ["warning", "surface/warning-subtle", "icons/warning"], ["error", "surface/error-subtle", "icons/error"],
    ]) + "<p>The small size is 40px with a 24px icon, and the medium size is 60px with a 40px icon. Both have radius/full.</p>")
    b += S.section("code", "Use it in code", S.code('''
<span class="pallet-icon-item pallet-icon-item--success"><span class="pallet-icon" aria-hidden="true">check_circle</span></span>
'''))
    b += S.section("related", "Related", S.related_list([("KPI card", "kpi-card.html", '<span class="mock-text">19,840 pincodes</span>', "Use an icon item in a KPI card.")]))
    S.page("components/icon-item.html", "Icon item", b, "How to use the Pallet icon item.")


# ---------------------------------------------------------------- Separator
def build_separator():
    b = S.intro("Separator", "A separator is a thin line that divides groups of content, such as the actions in a menu.")
    demo = white(kv("Orders today", "1,240") + '<hr class="pallet-separator">' + kv("Carriers", "6"), 280)
    b += S.section("when-to-use", "When to use", S.example("Between groups", demo,
        S.points("Use a separator between groups that belong to different things, such as a menu's destructive action.",
                 "Don't use one between every item. Space alone often does the job.")))
    b += S.section("tokens", "Tokens", S.tokens_table(["Part", "Line"], [["separator", "border/default, at border-weight/sm"]]) + "<p>The separator is 24px tall, with the 1px line in the middle and spacing/md above and below it.</p>")
    b += S.section("code", "Use it in code", S.code('<hr class="pallet-separator">'))
    S.page("components/separator.html", "Separator", b, "How to use the Pallet separator.")


def build_all():
    build_table()
    build_card()
    build_kpi_card()
    build_key_value()
    build_list()
    build_avatar()
    build_page_heading()
    build_icon_item()
    build_separator()
