"""Guides for the Inputs family: input field, text area and dropdown (with menu).

Content comes from the rows marked Include in the "Research by component" sheet,
the earlier Pallet draft, and the decisions made in chat on 14 Dec 2026:
- every field shows a placeholder with an example value
- an error shows a red border, an error icon and the message, and the helper text moves below it
- radio for up to four options, dropdown for five or more
- menu is a part of dropdown, not a guide of its own; destructive items go last with a divider above, in red with a delete icon, and always ask for confirmation
"""
import build_site as S

_uid = [0]


def _id(prefix):
    _uid[0] += 1
    return f"{prefix}-{_uid[0]}"


def field_box(*, value="", placeholder="", state=None, error=False, disabled=False, readonly=False,
              left=None, right=None, toggle=False, itype="text", aria_label=None, fid=None, describedby=None,
              required=False, multiline=False, count_limit=None):
    """The bare field: a box with an input (or textarea) inside."""
    cls = "pallet-field" + (" pallet-field--multiline" if multiline else "") + (f" is-{state}" if state else "")
    attrs = ""
    if fid:
        attrs += f' id="{fid}"'
    if aria_label:
        attrs += f' aria-label="{aria_label}"'
    if error:
        attrs += ' aria-invalid="true"'
    if describedby:
        attrs += f' aria-describedby="{describedby}"'
    if required:
        attrs += ' aria-required="true"'
    if disabled:
        attrs += " disabled"
    if readonly:
        attrs += " readonly"
    if count_limit:
        attrs += f' maxlength="{count_limit}"'
    if placeholder:
        attrs += f' placeholder="{placeholder}"'
    inner = S.icon(left) if left else ""
    if multiline:
        inner += f"<textarea{attrs} rows=\"4\">{value}</textarea>"
    else:
        inner += f'<input type="{itype}"{attrs} value="{value}">'
    if toggle:
        inner += '<button type="button" class="pallet-field__toggle" aria-label="Show password">' + S.icon("visibility") + "</button>"
    elif right:
        inner += S.icon(right)
    return f'<div class="{cls}">{inner}</div>'


def input_field(label, *, hint=None, error=None, required=False, label_icon=False, width=None, count=None, **kw):
    """Label, field, error message and helper text, in that order."""
    fid = _id("f")
    ids = []
    err_html = hint_html = ""
    if error:
        eid = _id("e")
        ids.append(eid)
        err_html = f'<p class="pallet-input-field__error" id="{eid}">{S.icon("error")}<span>{error}</span></p>'
    multiline = kw.get("multiline", False)
    cnt = ""
    if count:
        used, limit = count
        cid = _id("c")
        ids.append(cid)
        cnt = f'<p class="pallet-input-field__count{" is-limit" if used >= limit else ""}" id="{cid}">{used}/{limit}</p>'
    if hint:
        hid = _id("h")
        ids.append(hid)
        hint_html = f'<p class="pallet-input-field__hint" id="{hid}">{hint}</p>'
    if multiline:
        # Text area: the hint sits under the label, and the error and counter share the row under the field.
        foot = f'<div class="pallet-input-field__foot">{err_html}{cnt}</div>' if (err_html or cnt) else ""
    help_icon = (' <span class="pallet-icon" aria-hidden="true" title="More about this field">help_outline</span>') if label_icon else ""
    lab = f'<label class="pallet-label{" pallet-label--required" if required else ""}" for="{fid}">{label}{help_icon}</label>'
    box = field_box(fid=fid, describedby=" ".join(ids) or None, required=required, error=bool(error), **kw)
    style = f' style="width:{width}px"' if width else ""
    if multiline:
        return f'<div class="pallet-input-field"{style}>{lab}{hint_html}{box}{foot}</div>'
    return f'<div class="pallet-input-field"{style}>{lab}{box}{err_html}{hint_html}</div>'


FIELD_STATES = ["default", "hover", "active", "focus", "disabled"]
FIELD_LABELS = ["Default", "Hover", "Active", "Focus", "Disabled"]


def field_states_grid(multiline=False):
    def make(kind):
        def cell(i):
            st = FIELD_STATES[i]
            if multiline:
                value = "" if kind == "unfilled" else "Gate 3, behind the cold store"
            else:
                value = {"unfilled": "", "filled": "GGN1", "error": "GG1"}[kind]
            return field_box(value=value,
                             placeholder="GGN1" if not multiline else "Gate 2, next to the weighbridge",
                             state=st if st in ("hover", "active", "focus") else None,
                             disabled=st == "disabled", error=kind == "error", multiline=multiline,
                             aria_label="Site code" if not multiline else "Pickup note")
        return cell
    return S.states_grid(FIELD_LABELS, [("Unfilled", make("unfilled")), ("Filled", make("filled")), ("Error", make("error"))])


FIELD_TOKENS = [
    ["field", "surface/default", "border/default", "text/default, or text/placeholder when empty"],
    ["field hover", "surface/default", "border/strong", "Same as default"],
    ["field active", "surface/default", "border/inverse", "Same as default"],
    ["field focus", "surface/default", "border/action, at border-weight/md", "Same as default"],
    ["field error", "surface/default", "border/error", "text/error"],
    ["field error hover", "surface/default", "border/error-strong", "text/error-strong"],
    ["field error active", "surface/default", "border/error-stronger", "text/error-strong"],
    ["field disabled", "surface/disabled", "border/disabled", "text/placeholder"],
    ["label", "None", "None", "text/default, with the required marker in icons/error"],
    ["error message", "None", "None", "text/error and icons/error"],
    ["helper text", "None", "None", "text/body"],
]


# ---------------------------------------------------------------- Input field
def build_input_field():
    b = S.intro("Input field", "An input field lets people type a short value, such as a site name, a work email or a pincode. It is a label, a field and the text under it, built to be used together.")

    when = S.example("Single-line values",
                     input_field("Site name", value="Gurugram FC-1", placeholder="Bhiwandi FC-2", width=320)
                     + input_field("Site code", hint="Must be 4 characters.", placeholder="GGN1", width=320),
                     "Use an input field for values that fit on one line, such as a site name, a work email, a pincode or a site code.", "column")
    when += S.example("A field on its own",
                      '<div class="mock-row">' + field_box(placeholder="Search by carrier or account ID", left="search", aria_label="Search carriers").replace('<div class="pallet-field">', '<div class="pallet-field" style="width:360px;max-width:100%">', 1) + "</div>",
                      "In a toolbar, a search box or a filter can be a field without a label, like the search on the Waybill Carriers screen. "
                      "It still needs a name for screen readers, so set one with <code>aria-label</code>, such as Search carriers. Everywhere else, use the full input field.")
    when += S.example("When to use something else",
                      '<div class="alt-item">' + input_field("Pickup note", placeholder="Gate 2, next to the weighbridge", multiline=True, width=320)
                      + '<p class="mock-text">Pickup notes run to several lines, so they use a text area.</p></div>'
                      '<div class="alt-item"><div class="pallet-dropdown" style="width:320px"><div class="pallet-field"><select aria-label="Origin site"><option>Bhiwandi FC-2</option><option selected>Gurugram FC-1</option><option>Hosur FC-3</option><option>Kolkata FC-4</option><option>Sriperumbudur FC</option></select>'
                      + S.icon("keyboard_arrow_down") + '</div></div><p class="mock-text">Origin site is picked from a fixed list, so it uses a dropdown.</p></div>',
                      "Use a text area for values longer than one line, and a dropdown when people pick from a list you already know.", "column")
    b += S.section("when-to-use", "When to use", when)

    b += S.section("anatomy", "Anatomy", S.anatomy(
        input_field("Label text", placeholder="Placeholder text", required=True, label_icon=True, error="Error message", hint="Hint text", width=340),
        [{"n": 1, "sel": "label", "side": "top", "frac": 0.3},
         {"n": 2, "sel": "label .pallet-icon", "side": "top", "frac": 0.5},
         {"n": 3, "sel": ".pallet-field", "side": "top", "frac": 0.92},
         {"n": 4, "sel": ".pallet-field input", "side": "top", "frac": 0.6},
         {"n": 5, "sel": ".pallet-input-field__error", "side": "bottom", "frac": 0.9},
         {"n": 6, "sel": ".pallet-input-field__hint", "side": "bottom", "frac": 0.4}],
        ".pallet-input-field",
        ["The label names the value. Its words come from Label text, and the required type adds a red asterisk before it.",
         "The help icon is optional and sits after the label. Show icon turns it on.",
         "The field is the box people type in. It is at least 40px tall and can have an icon on either side.",
         "The placeholder text shows an example while the field is empty. It comes from Placeholder text on the field.",
         "The error message sits right under the field, with the filled error icon. Show error turns it on, and Error message sets its words.",
         "The hint text sits under the error message, or right under the field when there is no error. Show Hint text turns it on."]))

    states = S.example("Field states", field_states_grid(),
                       "A field can be unfilled, filled or in error, and each of these has default, hover, active, focus and disabled states. "
                       "Active has a darker border than hover. In a browser, pressing on a field gives it focus at the same moment, so people see the blue focus border and not the active one.", "column")
    b += S.section("states", "States", states)

    near = ('<div class="dd-edge">' + dropdown_closed("Origin site", "Gurugram FC-1", width=240) + '</div>')
    b += S.section("placement", "Where the menu opens", S.example("A dropdown near the bottom edge", near,
        S.points("The menu opens under the field when there is room for all of it.",
                 "When the menu would run past the bottom of the window, or of a box that clips its content such as a table, it opens above the field instead.",
                 "Either way, the menu sits 4px from the field and keeps the same width.",
                 "Try it by opening the dropdown in this example, which sits at the bottom of a short box."), "top is-white"))

    b += S.section("variants", "Variants and properties", S.variants("Without a label", [[("No label, left icon", '<div class="pallet-input-field" style="width:280px"><div class="pallet-field">' + S.icon("search") + '<input type="search" aria-label="Search pincode or city" placeholder="Search pincode or city"></div></div>')]]) + S.props_table([
        ["Type", "Type can be default, email or password. Email brings up the email keyboard on phones. Password hides the characters and adds a show and hide toggle.", "The <code>type</code> attribute on the input."],
        ["Show label", "This shows or hides the label. Hide it only for a field on its own, such as a toolbar search.", "Leave out the <code>&lt;label&gt;</code> and add <code>aria-label</code> to the input."],
        ["Label text", "This sets the words of the label. It sits on the label inside the input field, and shows on the input field in Figma.", "The text inside the <code>&lt;label&gt;</code>."],
        ["Placeholder text", "This sets the example shown in the empty field. It sits on the field inside the input field. When the field type is filled, the same text shows as the typed value.", "The <code>placeholder</code> attribute on the input, or <code>value</code> for a filled field."],
        ["Show error and Error message", "These show the error message and set its text.", "Add the <code>.pallet-input-field__error</code> paragraph and <code>aria-invalid=\"true\"</code> on the input."],
        ["Show Hint text and Hint text", "These show the helper text and set its words.", "Add or remove the <code>.pallet-input-field__hint</code> paragraph."],
        ["Field type and state", "On the field inside, Type can be unfilled, filled or error, and State can be default, hover, active, focus or disabled.", "These come from the input itself. Unfilled and filled follow the value, and error follows <code>aria-invalid</code>."],
        ["Label type", "On the label inside, Type can be default or required. Show icon adds the help icon.", "Add <code>pallet-label--required</code> to the label for the red asterisk."],
    ]) + "<p>Label and Field are parts of the input field in Figma. Use the input field in screens, and use the field on its own only for a toolbar search or filter.</p>")

    content = S.example("Labels", input_field("Work email", placeholder="name@company.com", itype="email", width=320)
                        + input_field("Site code", placeholder="GGN1", width=320),
                        "Write labels in sentence case, in two or three words, with no colon at the end. Keep the label visible above the field at all times.", "column")
    content += S.example("Required fields", input_field("Site name", required=True, placeholder="Bhiwandi FC-2", width=320),
                         "Mark each required field with the red asterisk before its label. In code, also add <code>aria-required=\"true\"</code>, so screen readers say the field is required.")
    content += S.example("Placeholders", input_field("Pincode", placeholder="560034", width=320),
                         S.points("Every field shows a placeholder with an example value, such as 560034 or name@company.com.", "A search field is the exception. Its placeholder says what people can search by, such as Search by carrier or account ID.", "The placeholder never repeats the label, and it never holds a rule people need, because it disappears as soon as they type. Put rules in the helper text."))
    content += S.example("Helper text and errors",
                         input_field("Site code", value="GG1", error="Enter 4 characters, such as GGN1.", hint="Must be 4 characters.", width=320),
                         S.points("Use helper text to say the rule up front, such as Must be 4 characters.",
                                  "Use error text to say what to fix, such as Enter 4 characters, such as GGN1.",
                                  "Show the error right under the field, with the error icon and a red border, and move the helper text below it.",
                                  "Keep both, because neither one replaces the other. Never show the error only in a tooltip."))
    content += S.example("When to show an error", input_field("Work email", value="mayank@acme", error="Enter a full email address, such as name@company.com.", itype="email", width=320),
                         "Show an error only after someone has used the field. In a short form of two or three fields, check each field when the person leaves it. "
                         "In a longer form, check everything when the person clicks the main button, then move focus to the first error. Always keep what they typed.")
    content += S.example("Passwords", input_field("Password", value="pallet2026", itype="password", toggle=True, hint="Use at least 8 characters, with one number.", width=320),
                         "A password field hides the characters and has a show and hide toggle. Its helper text lists every rule before people start typing.")
    b += S.section("content", "Content", content)

    b += S.section("accessibility", "Accessibility", S.example("Error with helper text",
                   input_field("Pincode", value="12200", required=True, error="Enter a 6-digit pincode.", hint="Pickup site", width=320),
                   "This field has an error, so its border is red and the error message sits above the helper text.") + S.a11y([
        ("Label", "Connect the label to the input with <code>for</code> and <code>id</code>. Clicking the label then moves focus to the field, and screen readers read the label."),
        ("Errors", "Set <code>aria-invalid=\"true\"</code> on the input, and link the error and helper text with <code>aria-describedby</code>. People then hear the label, the value, the error and the hint."),
        ("Required", "Add <code>aria-required=\"true\"</code>. The red asterisk is only for people who can see it."),
        ("Keyboard", "Press <kbd>Tab</kbd> to move into the field. In a password field, the show and hide toggle is the next stop."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part and state", "Fill", "Border", "Text and icon"], FIELD_TOKENS)
                   + "<p>The field is at least size/control-md tall, with spacing/sm padding and radius/md corners. The label, field, error message and helper text sit spacing/md apart. The label uses label-medium, and the value, error message and helper text use label-regular.</p>")

    b += S.section("code", "Use it in code", S.code('''
<div class="pallet-input-field">
  <label class="pallet-label pallet-label--required" for="pincode">Pincode</label>
  <div class="pallet-field">
    <input type="text" id="pincode" inputmode="numeric" placeholder="560034"
           aria-required="true" aria-invalid="true" aria-describedby="pincode-error pincode-hint">
  </div>
  <p class="pallet-input-field__error" id="pincode-error">
    <span class="pallet-icon" aria-hidden="true">error</span>
    <span>Enter a 6-digit pincode.</span>
  </p>
  <p class="pallet-input-field__hint" id="pincode-hint">Pickup site</p>
</div>

<!-- A field on its own, such as a toolbar search -->
<div class="pallet-field">
  <span class="pallet-icon" aria-hidden="true">search</span>
  <input type="search" aria-label="Search carriers" placeholder="Search by carrier or account ID">
</div>
'''))

    b += S.section("related", "Related", S.related_list([
        ("Text area", "text-area.html", field_box(placeholder="Gate 2, next to the weighbridge", multiline=True, aria_label="Pickup note"), "Use text area for values that run to more than one line."),
        ("Dropdown", "dropdown.html", dropdown_closed("Origin site", "Gurugram FC-1", show_label=False, live=False), "Use dropdown when people pick one value from five or more options."),
    ]))
    S.page("components/input-field.html", "Input field", b, "How to use the Pallet input field, with its label and field.")


# ---------------------------------------------------------------- Text area
def build_text_area():
    b = S.intro("Text area", "A text area lets people write a value that runs to several lines, such as pickup instructions or a full address.")
    when = S.example("Notes and addresses",
                     input_field("Pickup note", placeholder="Gate 2, next to the weighbridge", hint="Drivers see this note on their app.", multiline=True, count=(0, 200), width=360),
                     "Use a text area for notes and addresses. It starts at four lines and people can drag it taller.")
    when += S.example("When to use an input field instead", input_field("Pincode", placeholder="560034", width=360),
                      "If the value always fits on one line, such as a pincode or a site name, use an input field.")
    b += S.section("when-to-use", "When to use", when)

    b += S.section("anatomy", "Anatomy", S.anatomy(
        input_field("Label text", placeholder="Placeholder text", hint="Hint text about this field", multiline=True, count=(0, 200), width=360),
        [{"n": 1, "sel": "label", "side": "top", "frac": 0.3},
         {"n": 2, "sel": ".pallet-input-field__hint", "side": "top", "frac": 0.9},
         {"n": 3, "sel": ".pallet-field", "side": "top", "frac": 0.85},
         {"n": 4, "sel": ".pallet-input-field__count", "side": "bottom", "frac": 0.5}],
        ".pallet-input-field",
        ["The label names the value, as in an input field.",
         "The hint text sits under the label, not under the field, so it never clashes with the counter or an error message. Show Hint copy turns it on.",
         "The field holds several lines of text and can be dragged taller.",
         "The counter sits under the field on the right. It shows the characters used against the limit, and Show Character Limit turns it on."]))

    b += S.section("states", "States", S.example("Field states", field_states_grid(multiline=True),
                   "A text area has the same states as the field in an input field: unfilled, filled and error, each with default, hover, active, focus and disabled.", "column"))

    b += S.section("variants", "Variants and properties", "" + S.props_table([
        ["Show hint and Hint copy", "These show the helper text and set its words.", "Add or remove the <code>.pallet-input-field__hint</code> paragraph."],
        ["Show character limit", "This shows the counter, such as 0/100.", "Add <code>maxlength</code> to the textarea and a <code>.pallet-input-field__count</code> paragraph."],
        ["Type and state", "The field inside can be unfilled, filled or error, with the same five states as the input field.", "These come from the textarea, and error follows <code>aria-invalid</code>."],
    ]))

    content = S.example("Character limits", input_field("Pickup note", value="Gate 3, behind the cold store. Ask for the dock supervisor at the loading bay.", multiline=True, count=(200, 200),
                                                         hint="Drivers see this note on their app.", error="You've reached the 200 character limit.", width=360),
                        S.points("Show a counter only when there is a limit. It shows the characters used against the limit, such as 57/200.",
                                 "At the limit, the text area stops taking new characters and the counter turns red.",
                                 "An error message under the field says the limit is reached, so people know why typing stopped.",
                                 "The hint stays under the label, so it never clashes with the counter or the error."))
    content += S.example("Placeholders", input_field("Delivery address", placeholder="Plot 14, Sector 37, Gurugram", multiline=True, width=360),
                         "As with input fields, show an example in the placeholder, and keep rules in the helper text.")
    b += S.section("content", "Content", content)

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Label", "Connect the label to the textarea with <code>for</code> and <code>id</code>."),
        ("Counter", "Link the counter with <code>aria-describedby</code>. Announce it when people get close to the limit, not on every key."),
        ("Keyboard", "<kbd>Tab</kbd> moves into the text area. <kbd>Enter</kbd> starts a new line, so it never sends the form."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part and state", "Fill", "Border", "Text and icon"], FIELD_TOKENS[:8] + [["counter", "None", "None", "text/body, or text/error at the limit"]])
                   + "<p>The text area uses the same padding, corners and gaps as the input field, and starts four lines tall. Its text uses body, the helper text uses label-regular and the counter uses body-small.</p>")

    b += S.section("code", "Use it in code", S.code('''
<div class="pallet-input-field">
  <label class="pallet-label" for="pickup-note">Pickup note</label>
  <p class="pallet-input-field__hint" id="pickup-note-hint">Drivers see this note on their app.</p>
  <div class="pallet-field pallet-field--multiline">
    <textarea id="pickup-note" rows="4" maxlength="200" placeholder="Gate 2, next to the weighbridge"
              aria-describedby="pickup-note-hint pickup-note-count"></textarea>
  </div>
  <div class="pallet-input-field__foot">
    <!-- An error message goes here, before the counter, when there is one -->
    <p class="pallet-input-field__count" id="pickup-note-count">0/200</p>
  </div>
</div>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Input field", "input-field.html", field_box(placeholder="560034", aria_label="Pincode"), "Use input field for values that fit on one line."),
    ]))
    S.page("components/text-area.html", "Text area", b, "How to use the Pallet text area.")


# ---------------------------------------------------------------- Dropdown and menu
def dropdown_closed(label, value, show_label=True, prompt=False, width=320, open_=False, live=True):
    fid = _id("d")
    opts = ["Bhiwandi FC-2", "Gurugram FC-1", "Hosur FC-3", "Kolkata FC-4", "Sriperumbudur FC"]
    options = (f'<option value="" selected disabled>{value}</option>' if prompt else "") + "".join(
        f'<option{" selected" if (o == value and not prompt) else ""}>{o}</option>' for o in opts)
    sel_attrs = f' id="{fid}"' + ("" if show_label else f' aria-label="{label}"')
    box = f'<div class="pallet-field{" is-prompt" if prompt else ""}{" is-focus" if open_ else ""}"><select{sel_attrs}>{options}</select>{S.icon("keyboard_arrow_up" if open_ else "keyboard_arrow_down")}</div>'
    lab = f'<label class="pallet-label" for="{fid}">{label}</label>' if show_label else ""
    if live and not open_:
        box = f'<div class="pallet-dropdown">{box}</div>'
    return f'<div class="pallet-input-field" style="width:{width}px">{lab}{box}</div>'


def menu(items, selected=None, width=280, label="Options"):
    rows = []
    for it in items:
        if it == "---":
            rows.append('<li class="pallet-menu__divider" role="separator"></li>')
            continue
        name, *rest = it if isinstance(it, tuple) else (it,)
        state = rest[0] if rest else None
        sel = name == selected or (isinstance(selected, (list, tuple)) and name in selected)
        cls = "pallet-menu__item" + (f" is-{state}" if state and state != "disabled" else "")
        attrs = ' aria-selected="true"' if sel else ""
        if state == "disabled":
            attrs += ' aria-disabled="true"'
        rows.append(f'<li class="{cls}" role="option"{attrs}><span>{name}</span></li>')
    return f'<ul class="pallet-menu" role="listbox" aria-label="{label}" style="width:{width}px">{"".join(rows)}</ul>'


def search_menu(width=260):
    results = ["122001", "122002", "122003", "122004", "122005"]
    items = "".join(f'<li class="pallet-menu__item" role="option"{" aria-selected=\"true\"" if r == "122002" else ""}><span>{r}</span></li>' for r in results)
    field = ('<div class="pallet-field">' + S.icon("search") + '<input type="search" aria-label="Search pincodes" placeholder="Search pincodes" value="1220"></div>')
    return f'<div class="pallet-menu pallet-menu--search" style="width:{width}px">{field}<ul role="listbox" aria-label="Pincodes">{items}</ul></div>'


def multi_menu(width=260):
    carriers = [("Blue Dart", True), ("Delhivery", True), ("DTDC", False), ("Ecom Express", False), ("Xpressbees", False)]
    items = "".join(f'<li class="pallet-menu__item pallet-menu__item--check" role="option" aria-selected="{"true" if on else "false"}"><label class="pallet-checkbox"><input type="checkbox"{" checked" if on else ""}><span>{n}</span></label></li>' for n, on in carriers)
    return f'<ul class="pallet-menu" role="listbox" aria-multiselectable="true" aria-label="Carriers" style="width:{width}px">{items}</ul>'


def action_menu(width=260):
    items = ["Edit site", "Duplicate site", "Pause new orders", "Download rate card", "---", "Delete site"]
    rows = "".join('<li class="pallet-menu__divider" role="separator"></li>' if i == "---" else (f'<li class="pallet-menu__item pallet-menu__item--destructive" role="menuitem">{S.icon("delete")}<span>{i}</span></li>' if i.startswith("Delete") else f'<li class="pallet-menu__item" role="menuitem">{i}</li>') for i in items)
    return f'<ul class="pallet-menu" role="menu" aria-label="Site actions" style="width:{width}px">{rows}</ul>'


def build_dropdown():
    b = S.intro("Dropdown", "A dropdown lets people pick one value from a list, such as an origin site or a service type. When it opens, the options appear in a menu.")
    radios = '<div class="alt-radios" role="radiogroup" aria-label="Service type">' + "".join(
        f'<label class="pallet-radio"><input type="radio" name="dd-svc"{" checked" if i == 0 else ""}><span>{t}</span></label>' for i, t in enumerate(["Surface", "Express", "Same day"])) + "</div>"
    when = S.example("Five or more options", dropdown_closed("Origin site", "Gurugram FC-1"),
                     "Use a dropdown when people pick one value from five or more options. Acme Retail has five sites, so Origin site is a dropdown.")
    when += S.example("Four options or fewer", radios,
                      "With four options or fewer, use radio buttons, so people can see every option without opening anything. Service type has three options, so it uses radios.")
    when += S.example("Long lists and several values",
                      '<div class="mock-row" style="align-items:flex-start">' + search_menu() + multi_menu() + "</div>",
                      "For a very long list, or one that comes from data such as pincodes, use the search menu, which adds a search field at the top. "
                      "To let people pick several values, such as the carriers for a site, use the multiselect menu, which puts a checkbox on each option.", "column")
    b += S.section("when-to-use", "When to use", when)

    b += S.section("anatomy", "Anatomy", S.anatomy(
        '<div class="dd-stack">' + dropdown_closed("Origin site", "Gurugram FC-1", open_=True) + menu([("Bhiwandi FC-2", "hover"), "Gurugram FC-1", "Hosur FC-3", "Kolkata FC-4", "Sriperumbudur FC"], selected="Gurugram FC-1", width=320, label="Origin site") + "</div>",
        [{"n": 1, "sel": "label", "side": "top", "frac": 0.4},
         {"n": 2, "sel": ".pallet-field", "side": "top", "frac": 0.85},
         {"n": 3, "sel": ".pallet-menu", "side": "bottom", "frac": 0.92},
         {"n": 4, "sel": ".pallet-menu__item[aria-selected]", "side": "bottom", "frac": 0.8}],
        ".dd-stack",
        ["The label names the value, as in an input field.", "The field shows the chosen value, or a prompt when nothing is chosen yet. While the menu is open, the field has the blue focus border and the arrow points up.",
         "The menu lists the options. It opens under the field, or above it when there isn't room below, and scrolls when the list is long.", "The chosen option has blue text in label-medium. It gets a light blue background only on hover."]))

    states = S.example("Menu item states", '<div class="mock-row" style="align-items:flex-start">'
                       + menu(["Default", ("Hover", "hover"), ("Focus", "focus"), ("Disabled", "disabled")], width=200, label="Item states")
                       + menu(["Selected", ("Selected hover", "hover"), ("Selected focus", "focus")], selected=["Selected", "Selected hover", "Selected focus"], width=200, label="Selected states") + "</div>",
                       "Each menu item has default, hover, focus and disabled states, and can be selected or not. Focus shows a blue border on the item people reach with the arrow keys. The closed field has the same states as an input field.", "column")
    b += S.section("states", "States", states)

    near = ('<div class="dd-edge">' + dropdown_closed("Origin site", "Gurugram FC-1", width=240) + '</div>')
    b += S.section("placement", "Where the menu opens", S.example("A dropdown near the bottom edge", near,
        S.points("The menu opens under the field when there is room for all of it.",
                 "When the menu would run past the bottom of the window, or of a box that clips its content such as a table, it opens above the field instead.",
                 "Either way, the menu sits 4px from the field and keeps the same width.",
                 "Try it by opening the dropdown in this example, which sits at the bottom of a short box."), "top is-white"))

    b += S.section("variants", "Variants and properties", S.variants("Without a label", [[("Without a label", dropdown_closed("Origin site", "Gurugram FC-1", show_label=False, width=200))]]) + S.props_table([
        ["Type", "Type can be close or open. When open, the field inside uses its focus state and the arrow changes from keyboard_arrow_down to keyboard_arrow_up.", "<code>dropdown.js</code> opens and closes the menu, sets <code>aria-expanded</code> and swaps the arrow."],
        ["With label", "This shows or hides the label. Hide it only for a dropdown on its own, such as a filter in a toolbar.", "Leave out the <code>&lt;label&gt;</code> and add <code>aria-label</code> to the select."],
        ["Menu type", "Type can be default, search or multiselect. Search adds a search field at the top, and multiselect adds a checkbox to each option.", "Add <code>pallet-menu--search</code> with a field at the top, or a <code>.pallet-checkbox</code> inside each <code>.pallet-menu__item--check</code>."],
        ["Menu item right icon", "Show icon right adds an icon after the label, such as a chevron for an item that opens more options.", "Add a <code>.pallet-icon</code> span after the label."],
        ["Menu item type and state", "Each item can be selected or unselected, with default, hover, focus or disabled states.", "In a native select these come from the browser. For a custom menu, use <code>aria-selected</code> and <code>aria-disabled</code>."],
    ]))

    content = S.example("Prompt", dropdown_closed("Service type", "Choose a service type", prompt=True),
                        "When nothing is chosen yet, the field shows a prompt that says what to do, such as Choose a service type.")
    content += S.example("Order of options", menu(["Bhiwandi FC-2", "Gurugram FC-1", "Hosur FC-3", "Kolkata FC-4", "Sriperumbudur FC"], width=260, label="Sites in order"),
                         "List options in alphabetical order, unless another order means something, such as Surface, Express and Same day from slowest to fastest.")
    content += S.example("Menus for actions", action_menu(),
                         S.points("Use the same menu for actions, such as the more button on a table row.",
                                  "Write each action as a verb, such as Edit site.",
                                  "Put destructive actions, such as Delete site, at the bottom with a divider above them.",
                                  "Show destructive actions in red with a delete icon, so people notice them before they click.",
                                  "Ask for confirmation before anything is deleted. The confirmation message names what will go, such as Delete Gurugram FC-1?, and has a red Delete button and a Cancel button."))
    b += S.section("content", "Content", content)

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Keyboard", "Press <kbd>Tab</kbd> to reach the dropdown. <kbd>Enter</kbd>, <kbd>Space</kbd> or the down arrow opens it, the arrow keys move through options and give the one in focus a blue border, and typing a letter jumps to a match. <kbd>Enter</kbd> picks the option, and <kbd>Escape</kbd> closes the menu and returns focus to the field."),
        ("Screen reader", "People hear the label, the chosen value and how many options there are, such as \"Origin site, Gurugram FC-1, 2 of 5\"."),
        ("Build it with", "Put a native <code>&lt;select&gt;</code> inside <code>.pallet-dropdown</code> and load <code>dropdown.js</code>. The script draws Pallet's field and menu as a combobox with a listbox, and keeps the select in sync so forms still get the value. Without the script, the browser's own menu shows instead."),
        ("Disabled items", "Disabled options are skipped by the arrow keys but still read out, so people know they exist."),
        ("Search menu", "Typing in the search field filters the options. The down arrow moves from the search field into the options."),
        ("Multiselect", "<kbd>Space</kbd> checks or unchecks the option in focus, and the menu stays open until <kbd>Escape</kbd>. Build it as a listbox with <code>aria-multiselectable=\"true\"</code>, because a native select can't show checkboxes."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part and state", "Fill", "Border", "Text and icon"], [
        ["field", "Same as input field", "Same as input field", "text/default, or text/placeholder for the prompt"],
        ["field while open", "surface/default", "border/action, at border-weight/md", "Same as the field"],
        ["menu", "surface/default", "border/default", "None"],
        ["item", "surface/default", "None", "text/default"],
        ["item hover", "surface/hover-subtle", "None", "text/default"],
        ["item selected", "surface/default", "None", "text/action"],
        ["item selected hover", "surface/selected-strong", "None", "text/action-hover"],
        ["item focus", "Same as the item", "border/action, at border-weight/md", "Same as the item"],
        ["item disabled", "surface/default", "None", "text/disabled"],
    ]) + "<p>The menu has spacing/xs padding and radius/md corners. Each item is size/control-md tall, with spacing/sm padding on every side, spacing/sm between its parts and radius/lg corners. Items use label-regular, and a selected item uses label-medium unless it is disabled.</p>")

    b += S.section("code", "Use it in code", "<p>Add <code>dropdown.js</code> once per page. It turns every <code>.pallet-dropdown</code> into Pallet's field and menu.</p>" + S.code(f'<script src="{S.CDN}/dropdown.js" defer></script>\n' + '''
<div class="pallet-input-field">
  <label class="pallet-label" for="origin-site">Origin site</label>
  <div class="pallet-dropdown">
  <div class="pallet-field">
    <select id="origin-site">
      <option value="" disabled selected>Choose a site</option>
      <option>Bhiwandi FC-2</option>
      <option>Gurugram FC-1</option>
      <option>Hosur FC-3</option>
      <option>Kolkata FC-4</option>
      <option>Sriperumbudur FC</option>
    </select>
    <span class="pallet-icon" aria-hidden="true">keyboard_arrow_down</span>
  </div>
  </div>
</div>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Radio", "radio.html", radios.replace('name="dd-svc"', 'name="dd-svc-rel"'), "Use radio buttons for four options or fewer."),
        ("Button icon", "button-icon.html", S.ibtn("transparent", "more_vert", "More actions"), "Use button icon with a menu for actions on a table row."),
    ]))
    S.page("components/dropdown.html", "Dropdown", b, "How to use the Pallet dropdown and its menu.")


def build_all():
    build_input_field()
    build_text_area()
    build_dropdown()
