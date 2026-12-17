"""Guides for the Selection family: checkbox, radio and switch.

Content comes from the rows marked Include in the "Research by component" sheet, the user's comments there,
and the decisions made in chat on 15 Dec 2026:
- checkbox and radio groups sit in a row, and stack vertically only when the layout is compact
- a radio group always has one option chosen, with a None option when people may need to leave it empty
- a switch should apply at once where possible, but it may sit in a form with a Save button
- switch state text, clickable labels and a reason for a disabled switch are in; the small table switch is later
- checkbox parent and indeterminate, short wrapping labels, group label, error and hint are in; keyboard notes are later
- both switch versions are documented; filled is the default and outlined is for grey or tinted surfaces
"""
import build_site as S
import inputs_guides as IG

_n = [0]


def _name(prefix):
    _n[0] += 1
    return f"{prefix}-{_n[0]}"


# ---------------------------------------------------------------- building blocks
def checkbox(label, checked=False, indeterminate=False, disabled=False, state=None, name=None, extra=""):
    cls = "pallet-checkbox" + (f" is-{state}" if state else "")
    attrs = (" checked" if checked else "") + (" disabled" if disabled else "") + (" data-indeterminate" if indeterminate else "") + extra
    nm = f' name="{name}"' if name else ""
    return f'<label class="{cls}"><input type="checkbox"{nm}{attrs}><span>{label}</span></label>'


def radio(label, name, checked=False, disabled=False, state=None, desc=None):
    cls = "pallet-radio" + (f" is-{state}" if state else "")
    attrs = (" checked" if checked else "") + (" disabled" if disabled else "")
    text = (f'<span class="pallet-radio__text"><span class="pallet-radio__title">{label}</span><span class="pallet-radio__desc">{desc}</span></span>'
            if desc else f"<span>{label}</span>")
    return f'<label class="{cls}"><input type="radio" name="{name}"{attrs}>{text}</label>'


def switch(label, on=False, disabled=False, state=None, outlined=False, state_text=False, extra=""):
    cls = "pallet-switch" + (" pallet-switch--outlined" if outlined else "") + (f" is-{state}" if state else "")
    attrs = (" checked" if on else "") + (" disabled" if disabled else "") + extra
    tail = '<span class="pallet-switch__state" data-on="On" data-off="Off"></span>' if state_text else (f"<span>{label}</span>" if label else "")
    aria = f' aria-label="{label}"' if (not label or state_text) and label and "aria-" not in extra else ""
    return f'<label class="{cls}"><input type="checkbox" role="switch"{aria}{attrs}><span class="pallet-switch__track" aria-hidden="true"></span>{tail}</label>'


def group(legend, options, *, vertical=False, error=None, hint=None, kind="checkbox"):
    gid = _name("grp")
    desc = []
    err_html = hint_html = ""
    if error:
        desc.append(f"{gid}-err")
        err_html = f'<p class="pallet-input-field__error" id="{gid}-err">{S.icon("error")}<span>{error}</span></p>'
    if hint:
        desc.append(f"{gid}-hint")
        hint_html = f'<p class="pallet-input-field__hint" id="{gid}-hint">{hint}</p>'
    d = f' aria-describedby="{" ".join(desc)}"' if desc else ""
    role = ' role="radiogroup"' if kind == "radio" else ""
    cls = "pallet-choice-group" + (" pallet-choice-group--vertical" if vertical else "")
    return (f'<fieldset class="{cls}"{d}{role}><legend class="pallet-label">{legend}</legend>'
            f'<div class="pallet-choice-group__options">{"".join(options)}</div>{err_html}{hint_html}</fieldset>')


def checkbox_tree(parent, children, checked=()):
    kids = "".join(checkbox(c, checked=c in checked) for c in children)
    return (f'<div class="pallet-checkbox-tree">{checkbox(parent)}'
            f'<div class="pallet-checkbox-tree__children">{kids}</div></div>')


def surface(inner, tone="white", width=None):
    bg = {"white": "var(--pallet-surface-default)", "grey": "var(--pallet-surface-subtle)"}[tone]
    w = f"width:{width}px;max-width:100%;" if width else ""
    return (f'<div class="sel-surface" style="{w}background:{bg};border:var(--pallet-border-weight-sm) solid var(--pallet-border-default);'
            f'border-radius:var(--pallet-radius-md);padding:var(--pallet-spacing-lg)">{inner}</div>')


STATE_COLS = ["Default", "Hover", "Focus", "Disabled"]
STATE_KEYS = [None, "hover", "focus", "disabled"]


def _grid(rows):
    return S.states_grid(STATE_COLS, rows)


SCRIPT_INDET = ('<script>document.querySelectorAll("input[data-indeterminate]").forEach(function (b) { b.indeterminate = true; });</script>')


# ---------------------------------------------------------------- Checkbox
def build_checkbox():
    b = S.intro("Checkbox", "A checkbox lets people choose any number of options that don't rule each other out, such as the carriers that serve a site.")

    carriers = ["Blue Dart", "Delhivery", "DTDC", "Ecom Express"]
    when = S.example("Several options", group("Carriers", [checkbox(c, checked=c in ("Blue Dart", "DTDC")) for c in carriers]),
                     S.points("Use checkboxes when people can pick any number of options, including none.",
                              "Gurugram FC-1 can ship with several carriers at once, so each carrier is a checkbox."))
    when += S.example("A choice that waits for Save",
                      surface('<div class="alt-item">' + checkbox("Email the rate card to the carrier", checked=True)
                              + S.btn("button", "filled", "Save rate card") + "</div>", width=420),
                      S.points("Use a checkbox when the choice only takes effect after people confirm, such as with a Save button.",
                               "For a setting that applies the moment people change it, use a switch."))
    b += S.section("when-to-use", "When to use", when)

    b += S.section("anatomy", "Anatomy", S.anatomy(
        group("Carriers", [checkbox("Blue Dart", checked=True), checkbox("Delhivery")], hint="Orders go to the cheapest carrier you choose."),
        [{"n": 1, "sel": "legend", "side": "top", "frac": 0.5},
         {"n": 2, "sel": ".pallet-checkbox:nth-child(2) input", "side": "top", "frac": 0.5},
         {"n": 3, "sel": ".pallet-checkbox:nth-child(2) span", "side": "top", "frac": 0.6},
         {"n": 4, "sel": ".pallet-input-field__hint", "side": "bottom", "frac": 0.25}],
        ".pallet-choice-group",
        ["The group label names the set. It sits above the options in sentence case.",
         "The box is 14px square with radius/md corners. It shows a check when chosen.",
         "The option label sits to the right of the box, spacing/sm away. Clicking the label checks the box too.",
         "The hint sits under the group, as in an input field. An error message goes above it when there is one."]))

    def cell(kind):
        def make(i):
            st = STATE_KEYS[i]
            return checkbox("Label", checked=kind == "checked", indeterminate=kind == "indeterminate",
                            disabled=st == "disabled", state=st if st in ("hover", "focus") else None)
        return make
    states = S.example("Checkbox states", _grid([("Unchecked", cell("unchecked")), ("Checked", cell("checked")), ("Indeterminate", cell("indeterminate"))]),
                       S.points("Each checkbox can be unchecked, checked or indeterminate, with default, hover, focus and disabled states.",
                                "Indeterminate only appears on a parent checkbox when some of its children are checked."))
    b += S.section("states", "States", states + SCRIPT_INDET)

    b += S.section("variants", "Variants and properties", "" + S.props_table([
        ["Type", "Type can be checked, unchecked or indeterminate.", "Use <code>checked</code> on the input. Indeterminate is set from script with <code>input.indeterminate = true</code>, or by <code>checkbox.js</code> in a checkbox tree."],
        ["State", "State can be default, hover, focus or disabled.", "Hover and focus come from the browser. Add <code>disabled</code> to the input for the disabled state."],
        ["Label", "checkbox-label pairs the box with a label in label-regular.", "Wrap the input and a <code>&lt;span&gt;</code> in <code>&lt;label class=\"pallet-checkbox\"&gt;</code>."],
    ]))

    layout = S.example("In a row", group("Payment modes", [checkbox("Prepaid", checked=True), checkbox("Cash on delivery", checked=True), checkbox("Pay later")]),
                       S.points("Put a group's options in a row by default, spacing/2xl apart.",
                                "When a row runs out of space, the options wrap onto the next line."))
    layout += S.example("Stacked in a compact layout",
                        surface(group("Payment modes", [checkbox("Prepaid", checked=True), checkbox("Cash on delivery", checked=True), checkbox("Pay later")], vertical=True), width=280),
                        S.points("Stack the options vertically when the layout is compact, such as in a drawer, a narrow column or on a phone.",
                                 "Add <code>pallet-choice-group--vertical</code> to stack them, spacing/md apart."))
    layout += S.example("Parent and children",
                        checkbox_tree("All carriers", carriers, checked=("Blue Dart", "DTDC")),
                        S.points("Use a parent checkbox when people often want every option in a set, such as all carriers.",
                                 "Checking the parent checks every child, and unchecking it clears them all.",
                                 "When only some children are checked, the parent shows the indeterminate state.",
                                 "Indent the children under the parent so they line up with its label."))
    b += S.section("layout", "Layout", layout)

    content = S.example("Labels", group("Notify the customer", [checkbox("When shipped", checked=True), checkbox("When out for delivery", checked=True)]),
                        S.points("Keep option labels short, under three words where you can.",
                                 "Write the group label in sentence case. Leave it out only when the surrounding component already names the set, such as a column header in a table."))
    content += S.example("Long labels",
                         '<div style="width:300px;max-width:100%">' + checkbox("Hold orders when the carrier's pickup slot is already full for the day", checked=True) + "</div>",
                         S.points("Never cut a label off. When a label is too long for the space, it wraps under the first line.",
                                  "The box stays lined up with the first line of the label."))
    content += S.example("Errors and hints",
                         group("Carriers", [checkbox(c) for c in carriers[:3]], error="Choose at least one carrier.", hint="Orders go to the cheapest carrier you choose."),
                         S.points("A group can show an error and a hint, like an input field.",
                                  "The error appears under the options with the filled error icon, and the hint moves below it.",
                                  "Say what to do in the error, such as Choose at least one carrier."))
    b += S.section("content", "Content", content)

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "Put each input inside its <code>&lt;label&gt;</code>, so clicking the text checks the box. Wrap a group in <code>&lt;fieldset&gt;</code> with a <code>&lt;legend&gt;</code> for the group label."),
        ("Screen reader", "People hear the group label, then each option with its state, such as \"Carriers, group. Blue Dart, checkbox, checked\"."),
        ("Indeterminate", "A parent in the indeterminate state is read as \"mixed\". <code>checkbox.js</code> sets this state for you."),
        ("Errors and hints", "Link the error and the hint to the fieldset with <code>aria-describedby</code>, so they are read with the group label."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part and state", "Fill", "Border", "Check and text"], [
        ["box", "surface/default", "border/default", "None"],
        ["box hover", "surface/default", "border/strong", "None"],
        ["box checked or indeterminate", "surface/action", "border/action", "icons/on-action"],
        ["box checked hover", "surface/action-hover", "border/action-hover", "icons/on-action"],
        ["box focus", "Same as the state", "border/focus ring, at border-weight/md", "Same as the state"],
        ["box disabled", "surface/disabled", "border/default", "icons/disabled"],
        ["option label", "None", "None", "text/default, or text/disabled"],
        ["group label", "None", "None", "text/default"],
    ]) + "<p>Option labels use label-regular. The box has radius/md corners and sits spacing/sm from its label.</p>")

    b += S.section("code", "Use it in code", "<p>Add <code>checkbox.js</code> once per page if you use a parent checkbox. Plain checkboxes need only the CSS.</p>" + S.code(f'<script src="{S.CDN}/checkbox.js" defer></script>\n' + '''
<fieldset class="pallet-choice-group" aria-describedby="carriers-hint">
  <legend class="pallet-label">Carriers</legend>
  <div class="pallet-choice-group__options">
    <label class="pallet-checkbox"><input type="checkbox" name="carrier" value="bluedart" checked><span>Blue Dart</span></label>
    <label class="pallet-checkbox"><input type="checkbox" name="carrier" value="delhivery"><span>Delhivery</span></label>
  </div>
  <p class="pallet-input-field__hint" id="carriers-hint">Orders go to the cheapest carrier you choose.</p>
</fieldset>

<div class="pallet-checkbox-tree">
  <label class="pallet-checkbox"><input type="checkbox"><span>All carriers</span></label>
  <div class="pallet-checkbox-tree__children">
    <label class="pallet-checkbox"><input type="checkbox" checked><span>Blue Dart</span></label>
    <label class="pallet-checkbox"><input type="checkbox"><span>Delhivery</span></label>
  </div>
</div>
'''))

    svc = _name("rel")
    b += S.section("related", "Related", S.related_list([
        ("Radio", "radio.html", '<div class="related-radios">' + radio("Surface", svc, checked=True) + radio("Express", svc) + "</div>", "Use radio buttons when people pick exactly one option."),
        ("Switch", "switch.html", switch("Accept new orders", on=True), "Use a switch for a setting that applies straight away."),
        ("Dropdown", "dropdown.html", IG.dropdown_closed("Carriers", "Choose carriers", show_label=False, prompt=True, width=200, live=False), "Use a multiselect dropdown when the list of options is long."),
    ]))
    S.page("components/checkbox.html", "Checkbox", b, "How to use the Pallet checkbox.")


# ---------------------------------------------------------------- Radio
def build_radio():
    b = S.intro("Radio", "A radio button lets people pick exactly one option from a short list, such as the service type for an order.")

    svc = _name("svc")
    when = S.example("One choice from a few", group("Service type", [radio(t, svc, checked=i == 0) for i, t in enumerate(["Surface", "Express", "Same day"])], kind="radio"),
                     S.points("Use radio buttons when people pick one option from four or fewer.",
                              "For five or more options, use a dropdown."))
    ins = _name("ins")
    when += S.example("Always one chosen", group("Shipment insurance", [radio(t, ins, checked=i == 0) for i, t in enumerate(["None", "Up to ₹10,000", "Full order value"])], kind="radio"),
                      S.points("Always choose one option to start with, usually the one most people pick.",
                               "When people may need to leave the choice empty, add a None option and put it first.",
                               "Once a radio is chosen, people can't clear it. A None option gives them a way back."))
    b += S.section("when-to-use", "When to use", when)

    an = _name("an")
    b += S.section("anatomy", "Anatomy", S.anatomy(
        group("Service type", [radio("Surface", an, checked=True), radio("Express", an)], kind="radio", hint="Express costs more but arrives a day sooner."),
        [{"n": 1, "sel": "legend", "side": "top", "frac": 0.5},
         {"n": 2, "sel": ".pallet-radio:nth-child(2) input", "side": "top", "frac": 0.5},
         {"n": 3, "sel": ".pallet-radio:nth-child(2) span", "side": "top", "frac": 0.6},
         {"n": 4, "sel": ".pallet-input-field__hint", "side": "bottom", "frac": 0.25}],
        ".pallet-choice-group",
        ["The group label names the choice. It sits above the options in sentence case.",
         "The circle is 14px across. The chosen option has a blue ring and a 6px blue dot.",
         "The option label sits to the right of the circle, spacing/sm away. Clicking the label picks the option too.",
         "The hint sits under the group, as in an input field. An error message goes above it when there is one."]))

    def cell(kind):
        def make(i):
            st = STATE_KEYS[i]
            return radio("Label", _name("st"), checked=kind == "checked", disabled=st == "disabled", state=st if st in ("hover", "focus") else None)
        return make
    b += S.section("states", "States", S.example("Radio states", _grid([("Unchecked", cell("unchecked")), ("Checked", cell("checked"))]),
                                                 "Each radio can be checked or unchecked, with default, hover, focus and disabled states."))

    b += S.section("variants", "Variants and properties", "" + S.props_table([
        ["Type", "Type can be checked or unchecked.", "Use <code>checked</code> on one input in the group."],
        ["State", "State can be default, hover, focus or disabled.", "Hover and focus come from the browser. Add <code>disabled</code> to the input for the disabled state."],
        ["Label", "radio-label pairs the circle with a label in label-regular.", "Wrap the input and a <code>&lt;span&gt;</code> in <code>&lt;label class=\"pallet-radio\"&gt;</code>."],
        ["Description", "A second line under the label explains the option.", "Use <code>.pallet-radio__text</code> with <code>.pallet-radio__title</code> and <code>.pallet-radio__desc</code>."],
    ]))

    st = _name("st")
    layout = S.example("In a row", group("Pickup slot", [radio(t, st, checked=i == 0) for i, t in enumerate(["Morning", "Afternoon", "Evening"])], kind="radio"),
                       S.points("Put a group's options in a row by default, spacing/2xl apart.",
                                "When a row runs out of space, the options wrap onto the next line."))
    sv = _name("sv")
    layout += S.example("Stacked in a compact layout",
                        surface(group("Service type", [radio(t, sv, checked=i == 0) for i, t in enumerate(["Surface", "Express", "Same day"])], kind="radio", vertical=True), width=280),
                        S.points("Stack the options vertically when the layout is compact, such as in a drawer, a narrow column or on a phone.",
                                 "Add <code>pallet-choice-group--vertical</code> to stack them, spacing/md apart."))
    stype = _name("stype")
    layout += S.example("With a description",
                        surface(group("Site type", [radio("Own warehouse", stype, checked=True, desc="Your team packs and ships the orders."),
                                                    radio("3PL partner", stype, desc="A logistics partner packs and ships for you.")], kind="radio", vertical=True), width=360),
                        S.points("Add a description when the label alone doesn't explain the difference between options.",
                                 "Options with descriptions always stack vertically, so each description stays next to its label."))
    b += S.section("layout", "Layout", layout)

    od = _name("od")
    content = S.example("Labels", group("Weight rounding", [radio(t, od, checked=i == 1) for i, t in enumerate(["None", "Next 0.5 kg", "Next 1 kg"])], kind="radio"),
                        S.points("Keep option labels short and alike, so people can compare them at a glance.",
                                 "List options in an order that means something, such as smallest to largest. Otherwise use alphabetical order.",
                                 "Write the group label in sentence case."))
    b += S.section("content", "Content", content)

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Keyboard", "Press <kbd>Tab</kbd> to reach the group. Focus lands on the chosen option, and the arrow keys move to the next option and choose it."),
        ("Screen reader", "People hear the group label, the option, its state and its position, such as \"Service type, Surface, radio button, checked, 1 of 3\"."),
        ("Build it with", "Give every input in a group the same <code>name</code>, and wrap the group in <code>&lt;fieldset&gt;</code> with a <code>&lt;legend&gt;</code>. Put each input inside its <code>&lt;label&gt;</code>, so clicking the text picks the option."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part and state", "Fill", "Border", "Dot and text"], [
        ["circle", "surface/default", "border/default", "None"],
        ["circle hover", "surface/default", "border/strong", "None"],
        ["circle checked", "surface/default", "border/action", "surface/action dot"],
        ["circle checked hover", "surface/default", "border/action-hover", "surface/action-hover dot"],
        ["circle focus", "Same as the state", "border/focus ring, at border-weight/md", "Same as the state"],
        ["circle disabled", "surface/disabled", "border/default", "icons/disabled dot"],
        ["option label", "None", "None", "text/default, or text/disabled"],
        ["description", "None", "None", "text/body"],
    ]) + "<p>Option labels use label-regular, and the title above a description uses label-semibold. The circle sits spacing/sm from its label.</p>")

    b += S.section("code", "Use it in code", S.code('''
<fieldset class="pallet-choice-group" role="radiogroup">
  <legend class="pallet-label">Service type</legend>
  <div class="pallet-choice-group__options">
    <label class="pallet-radio"><input type="radio" name="service" value="surface" checked><span>Surface</span></label>
    <label class="pallet-radio"><input type="radio" name="service" value="express"><span>Express</span></label>
    <label class="pallet-radio"><input type="radio" name="service" value="same-day"><span>Same day</span></label>
  </div>
</fieldset>
'''))

    b += S.section("related", "Related", S.related_list([
        ("Checkbox", "checkbox.html", '<div class="related-radios">' + checkbox("Blue Dart", checked=True) + checkbox("Delhivery") + "</div>", "Use checkboxes when people can pick more than one option."),
        ("Dropdown", "dropdown.html", IG.dropdown_closed("Origin site", "Gurugram FC-1", show_label=False, width=200, live=False), "Use a dropdown when there are five or more options."),
        ("Button group", "button-group.html", S.group("View", [("Grid", "grid_view", True), ("Table", "table_rows", False)]), "Use a button group to switch between views of the same content."),
    ]))
    S.page("components/radio.html", "Radio", b, "How to use the Pallet radio button.")


# ---------------------------------------------------------------- Switch
def build_switch():
    b = S.intro("Switch", "A switch turns a single setting on or off, such as whether a site accepts new orders.")

    settings = surface('<div class="sel-stack">' + switch("Accept new orders", on=True) + switch("Send tracking SMS to customers", on=True) + switch("Allow cash on delivery") + "</div>", width=420)
    when = S.example("Settings that apply straight away", settings,
                     S.points("Use a switch for a setting that is either on or off.",
                              "Apply the change the moment people flip the switch, without a Save button, wherever you can.",
                              "A switch can also sit in a form with a Save button, such as Accept new orders in the Add site drawer. Then the change applies when people save."))
    b += S.section("when-to-use", "When to use", when)

    b += S.section("anatomy", "Anatomy", S.anatomy(
        '<div class="sel-anatomy">' + switch("Accept new orders", on=True) + "</div>",
        [{"n": 1, "sel": ".pallet-switch__track", "side": "top", "frac": 0.25},
         {"n": 2, "sel": ".pallet-switch__track", "side": "bottom", "frac": 0.78},
         {"n": 3, "sel": ".pallet-switch > span:last-child", "side": "top", "frac": 0.5}],
        ".pallet-switch",
        ["The track is 42 by 22 with fully rounded ends. It turns light blue when the switch is on.",
         "The knob is 14px across. It slides to the right and turns blue when the switch is on.",
         "The label sits to the right of the track, spacing/sm away. Clicking the label flips the switch too."]))

    def cell(on, outlined):
        def make(i):
            st = STATE_KEYS[i]
            return switch("", on=on, disabled=st == "disabled", state=st if st in ("hover", "focus") else None, outlined=outlined,
                          extra=f' aria-label="{"On" if on else "Off"}, {STATE_COLS[i].lower()}"')
        return make
    states = S.example("Filled switch states", _grid([("Off", cell(False, False)), ("On", cell(True, False))]),
                       "Each switch can be on or off, with default, hover, focus and disabled states.")
    states += S.example("Outlined switch states", _grid([("Off", cell(False, True)), ("On", cell(True, True))]),
                        "The outlined switch has the same states, with a white track and a border.")
    b += S.section("states", "States", states)

    b += S.section("variants", "Variants and properties", "" + S.props_table([
        ["Version", "Version can be filled or outlined. Filled is the default.", "Add <code>pallet-switch--outlined</code> for the outlined version."],
        ["Type", "Type can be selected (on) or unselected (off).", "Use <code>checked</code> on the input."],
        ["State", "State can be default, hover, focus or disabled.", "Hover and focus come from the browser. Add <code>disabled</code> to the input for the disabled state."],
        ["Label", "switch-label pairs the switch with a label in label-regular.", "Wrap the input, the track and a <code>&lt;span&gt;</code> in <code>&lt;label class=\"pallet-switch\"&gt;</code>."],
    ]))

    vers = ('<div class="mock-row" style="align-items:stretch;gap:var(--pallet-spacing-xl)">'
            + surface(switch("Accept new orders", on=True), "white", 260)
            + surface(switch("Accept new orders", on=True, outlined=True), "grey", 260) + "</div>")
    versions = S.example("Filled and outlined", vers,
                         S.points("Use the filled switch on white, such as a settings page or a form.",
                                  "Use the outlined switch on a grey or tinted surface, such as a table row or a grey panel. A filled track blends into those backgrounds.",
                                  "Use one version within a page section, so switches next to each other look the same."))
    b += S.section("versions", "Filled or outlined", versions)

    stt = _name("stt")
    content = S.example("Label", surface(switch("Accept new orders", on=True), width=300),
                        S.points("Write the label as the setting, such as Accept new orders.",
                                 "Keep the label the same whether the switch is on or off. The switch itself shows the state."))
    content += S.example("State text",
                         f'<div class="pallet-input-field"><span class="pallet-label" id="{stt}">Cash on delivery</span>'
                         + switch("", on=True, state_text=True, extra=f' aria-labelledby="{stt}"') + "</div>",
                         S.points("When the switch has its own label above it, as in a form, you can add On or Off beside it.",
                                  "Keep state text to three words at most, such as On and Off, or Shown and Hidden."))
    dis = _name("dis")
    content += S.example("Disabled",
                         f'<div class="pallet-switch-field">' + switch("Accept new orders", disabled=True, extra=f' aria-describedby="{dis}"')
                         + f'<p class="pallet-input-field__hint" id="{dis}">Add a carrier to this site before it can accept orders.</p></div>',
                         S.points("When a switch is disabled, say why in a line under it, so people know what to do.",
                                  "Leave the switch out instead when people can never turn it on."))
    b += S.section("content", "Content", content)

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "Use a checkbox input with <code>role=\"switch\"</code>, inside a <code>&lt;label&gt;</code>. The label and the switch can both be clicked."),
        ("Keyboard", "Press <kbd>Tab</kbd> to reach the switch and <kbd>Space</kbd> to flip it."),
        ("Screen reader", "People hear the label and the state, such as \"Accept new orders, switch, on\"."),
        ("Disabled", "Link the reason under a disabled switch with <code>aria-describedby</code>, so it is read with the label."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part and state", "Track fill", "Track border", "Knob"], [
        ["filled off", "surface/muted", "None", "surface/strong"],
        ["filled off hover", "surface/hover-strong", "None", "surface/strong"],
        ["filled on", "surface/selected-strong", "None", "surface/action"],
        ["filled on hover", "surface/selected-strong", "None", "surface/action-hover"],
        ["filled disabled", "surface/muted", "None", "surface/hover-strong"],
        ["outlined off", "surface/default", "border/default", "surface/strong"],
        ["outlined off hover", "surface/default", "border/strong", "surface/strong"],
        ["outlined on", "surface/default", "border/action", "surface/action"],
        ["outlined on hover", "surface/default", "border/action-hover", "surface/action-hover"],
        ["outlined disabled", "surface/disabled", "border/default", "surface/hover-strong"],
        ["focus", "Same as the state", "border/focus ring, at border-weight/md", "Same as the state"],
    ]) + "<p>The track has spacing/xs padding and radius/full corners. The label uses label-regular and sits spacing/sm from the track. State text uses text/body.</p>")

    b += S.section("code", "Use it in code", S.code('''
<label class="pallet-switch">
  <input type="checkbox" role="switch" checked>
  <span class="pallet-switch__track" aria-hidden="true"></span>
  <span>Accept new orders</span>
</label>

<label class="pallet-switch pallet-switch--outlined">
  <input type="checkbox" role="switch">
  <span class="pallet-switch__track" aria-hidden="true"></span>
  <span>Allow cash on delivery</span>
</label>

<div class="pallet-switch-field">
  <label class="pallet-switch">
    <input type="checkbox" role="switch" disabled aria-describedby="orders-reason">
    <span class="pallet-switch__track" aria-hidden="true"></span>
    <span>Accept new orders</span>
  </label>
  <p class="pallet-input-field__hint" id="orders-reason">Add a carrier to this site before it can accept orders.</p>
</div>
'''))

    b += S.section("related", "Related", S.related_list([
        ("Checkbox", "checkbox.html", checkbox("Email the rate card", checked=True), "Use a checkbox for a choice that waits for a Save button."),
        ("Radio", "radio.html", '<div class="related-radios">' + radio("Surface", "rel-sw", checked=True) + radio("Express", "rel-sw") + "</div>", "Use radio buttons when a setting has more than two options."),
        ("Button group", "button-group.html", S.group("View", [("Grid", "grid_view", True), ("Table", "table_rows", False)]), "Use a button group to switch between views of the same content."),
    ]))
    S.page("components/switch.html", "Switch", b, "How to use the Pallet switch.")


def build_all():
    build_checkbox()
    build_radio()
    build_switch()
