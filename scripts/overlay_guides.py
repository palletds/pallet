"""Guides for the Overlays family: modal and drawer. The backdrop is covered inside both.

Kept short on purpose. They cover the rows marked Include in the "Research by component" sheet (decided 15 Dec 2026):
- modal: short, infrequent tasks that need an answer now; never for complex tasks, large tables or several steps (use a
  drawer or a new page); title is a short verb phrase matching the button that opened it; the primary button repeats the
  title's verb; footer buttons on the right with the primary last; no vague labels; a destructive modal swaps in a
  destructive button; clicking the backdrop closes only a modal that just shows information; first focus goes to the
  first field, or the primary button when there are none; only the body scrolls; a few set sizes; one modal at a time.
  The close button in the header was removed, matching Figma. Sizes other than 520px are not in Figma yet.
- drawer: for a secondary task while the page stays in view; header holds a one-line title without a full stop, the
  close button and optional actions; actions in a fixed footer when the content scrolls; Escape and the close button
  close it, focus moves in on open and back to the trigger on close.
"""
import build_site as S
import navigation_guides as NG


def modal(title, body, primary, kind="filled", secondary="Cancel", tertiary=None, size=None, dialog_id=None, dismissible=False, autofocus=True, extra_body=""):
    sz = f" pallet-modal--{size}" if size else ""
    p_btn = S.btn("destructive-button" if kind == "destructive" else "button", "filled", primary,
                  attrs=(" autofocus" if autofocus else "") + (" data-pallet-close" if dialog_id else ""))
    sec = S.btn("button", "outlined", secondary, attrs=" data-pallet-close" if dialog_id else "") if secondary else ""
    ter = S.btn("button", "transparent", tertiary) if tertiary else ""
    tid = (dialog_id or "m") + "-title"
    inner = (f'<h2 id="{tid}">{title}</h2><div class="pallet-modal__body">{body}{extra_body}</div><hr class="pallet-separator">'
             f'<div class="pallet-modal__actions">{ter}{sec}{p_btn}</div>')
    if dialog_id:
        d = " data-dismissible" if dismissible else ""
        return f'<dialog class="pallet-modal{sz}" id="{dialog_id}" aria-labelledby="{tid}"{d}>{inner}</dialog>'
    return f'<div class="pallet-modal{sz}" role="dialog" aria-labelledby="{tid}">{inner}</div>'


def preview(inner):
    return f'<div class="overlay-preview">{inner}</div>'


_DRAWER_N = 0


def drawer(dialog_id=None, long=False, stepper=True, title="Add a site", desc="Step 1 of 4", primary="Next"):
    global _DRAWER_N
    _DRAWER_N += 1
    base = dialog_id or f"drawer-{_DRAWER_N}"
    steps = NG.stepper(["Details", "Address", "Capacity", "Carriers"], 0) if stepper else ""
    fields = ('<div class="pallet-input-field"><label class="pallet-label" for="{0}-name">Site name</label><div class="pallet-field"><input id="{0}-name" placeholder="Gurugram FC-1"{1}></div>'
              '<p class="pallet-input-field__hint">This shows in the side nav, reports and the carrier portal.</p></div>').format(base, " autofocus" if dialog_id else "")
    if long:
        fields += "".join(f'<div class="pallet-input-field"><label class="pallet-label" for="{base}-f{i}">{l}</label><div class="pallet-field"><input id="{base}-f{i}" placeholder="{p}"></div></div>'
                          for i, (l, p) in enumerate([("Site code", "GGN1"), ("Contact name", "Priya Sharma"), ("Contact phone", "98100 12345"), ("Daily capacity", "2,000 orders"), ("Pickup cut-off", "5:00 pm")]))
    close = (f'<button type="button" class="pallet-button-icon pallet-button-icon--transparent" aria-label="Close"{" data-pallet-close" if dialog_id else ""}>{S.icon("close")}</button>')
    tid = base + "-title"
    inner = (f'<div class="pallet-drawer__head"><div class="pallet-page-heading"><h2 id="{tid}">{title}</h2>{f"<p>{desc}</p>" if desc else ""}</div>{close}</div>'
             f'{steps}<hr class="pallet-separator"><div class="pallet-drawer__body">{fields}</div><hr class="pallet-separator">'
             f'<div class="pallet-drawer__foot">{S.btn("button", "outlined", "Cancel", attrs=" data-pallet-close" if dialog_id else "")}{S.btn("button", "filled", primary)}</div>')
    if dialog_id:
        return f'<dialog class="pallet-drawer" id="{dialog_id}" aria-labelledby="{tid}">{inner}</dialog>'
    return f'<div class="pallet-drawer" role="dialog" aria-labelledby="{tid}">{inner}</div>'


# ---------------------------------------------------------------- Modal
def build_modal():
    b = S.intro("Modal", "A modal asks people for an answer before they go on, such as confirming that two carriers should be paused. It sits on top of the page, over a dark backdrop.")
    pause = modal("Pause 2 carriers?", "<p>Blue Dart and DTDC won't get new orders until you turn them back on. Orders already booked still ship.</p>", "Pause carriers", dialog_id="demo-pause")
    trig = S.btn("button", "outlined", "Pause carriers", attrs=' data-pallet-open="demo-pause"')
    b += S.section("when-to-use", "When to use", S.example("A short task that needs an answer now",
        preview(modal("Pause 2 carriers?", "<p>Blue Dart and DTDC won't get new orders until you turn them back on. Orders already booked still ship.</p>", "Pause carriers", autofocus=False))
        + f'<div style="margin-top:var(--pallet-spacing-lg)">{trig}</div>{pause}',
        S.points("Use a modal for a short task that people don't do often and that needs an answer before they go on, such as confirming a change.",
                 "Keep tasks people repeat often on the page itself.",
                 "Never use a modal for a long task, a large table or several steps. Use a drawer or a new page for those.",
                 "Open one modal at a time. Never open a modal from another modal.",
                 "Try it with the Pause carriers button."), "column"))

    b += S.section("anatomy", "Anatomy", S.anatomy(
        preview(modal("Pause 2 carriers?", "<p>Blue Dart and DTDC won't get new orders until you turn them back on.</p>", "Pause carriers", autofocus=False)),
        [{"n": 1, "sel": "h2", "side": "top", "frac": 0.3},
         {"n": 2, "sel": ".pallet-modal__body", "side": "top", "frac": 0.8},
         {"n": 3, "sel": ".pallet-separator", "side": "bottom", "frac": 0.1},
         {"n": 4, "sel": ".pallet-button--outlined", "side": "bottom", "frac": 0.5},
         {"n": 5, "sel": ".pallet-button--filled", "side": "bottom", "frac": 0.5}],
        ".pallet-modal",
        ["The title is a short question or verb phrase, in h5.", "The body says what will happen. Only the body scrolls when it is long.",
         "A separator sits above the buttons.", "Cancel is an outlined button.", "The primary button repeats the verb in the title. It sits on the far right."], wide=True))

    types = ('<div class="mock-row" style="gap:var(--pallet-spacing-xl);align-items:flex-start">'
             + preview(modal("Save rate card?", "<p>The new rates apply to orders from 1 Jan.</p>", "Save rate card", autofocus=False, size="sm"))
             + preview(modal("Delete Gurugram FC-1?", "<p>Its 1,240 open orders move to Bhiwandi FC-2. You can't undo this.</p>", "Delete site", kind="destructive", autofocus=False, size="sm"))
             + "</div>")
    b += S.section("variants", "Variants and properties", S.variants("Info and destructive", [[("Info", preview(modal("Save rate card?", "<p>The new rates apply to orders from 1 Jan.</p>", "Save rate card", autofocus=False, size="sm"))),
        ("Destructive", preview(modal("Delete Gurugram FC-1?", "<p>Its 1,240 open orders move to Bhiwandi FC-2. You can't undo this.</p>", "Delete site", kind="destructive", autofocus=False, size="sm")))]])
        + S.props_table([
            ["Type", "Type can be info or destructive. Destructive uses a destructive button as the primary.", "Use <code>pallet-destructive-button--filled</code> for the primary button."],
            ["Show secondary button", "This shows Cancel, an outlined button.", "Add an outlined button before the primary."],
            ["Show tertiary button", "This shows a transparent button on the left of the others, for a third choice.", "Add a transparent button first."],
            ["Size", "Size can be small (400px), medium (520px) or large (720px). Pick it by how much the modal holds. Figma has the medium size so far.", "Add <code>pallet-modal--sm</code> or <code>pallet-modal--lg</code>. Medium needs no modifier."],
        ]))

    b += S.section("content", "Content", S.example("Title and buttons", preview(modal("Pause new orders?", "<p>Gurugram FC-1 stops taking new orders until you turn it back on.</p>", "Pause orders", secondary="Keep taking orders", autofocus=False)),
        S.points("Write the title as a short verb phrase that matches the button people clicked, such as Pause new orders.",
                 "Repeat the title's verb on the primary button, such as Pause orders.",
                 "Never use vague labels such as OK, Yes or Done.",
                 "Put the buttons on the right, with the primary button last.")))

    info = modal("What is a pickup slot?", "<p>A pickup slot is the time window when a carrier collects orders from your site. You set slots for each site under Warehouses.</p>", "Close", secondary=None, dialog_id="demo-info", dismissible=True)
    b += S.section("closing", "Closing", S.example("Backdrop and Escape",
        S.btn("button", "outlined", "What is a pickup slot?", attrs=' data-pallet-open="demo-info"') + info,
        S.points("Escape and Cancel always close a modal.",
                 "Clicking the backdrop closes a modal only when it just shows information. A modal that asks for an answer stays open, so people don't lose it by accident.",
                 "Try it: this one closes when you click outside it.")))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "Use a <code>&lt;dialog&gt;</code> and open it with <code>showModal()</code>, or load <code>overlay.js</code> and add <code>data-pallet-open</code> to the button. The browser keeps focus inside and closes it on <kbd>Escape</kbd>."),
        ("First focus", "Focus goes to the first field when there is one, or to the primary button when there isn't. Add <code>autofocus</code> to that element."),
        ("Closing", "When the modal closes, focus goes back to the button that opened it."),
        ("Title", "Link the title with <code>aria-labelledby</code>, so screen readers read it when the modal opens."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part", "Fill", "Border", "Text"], [
        ["modal", "surface/default", "border/default", "None"],
        ["title", "None", "None", "text/default, h5"],
        ["body", "None", "None", "text/body, body"],
        ["backdrop", "surface/overlay at 60%", "None", "None"],
    ]) + "<p>The modal has spacing/xl padding, radius/lg corners and spacing/md between the title, body and buttons. Buttons are spacing/md apart.</p>")

    b += S.section("code", "Use it in code", "<p>Add <code>overlay.js</code> once per page.</p>" + S.code(f'<script src="{S.CDN}/overlay.js" defer></script>\n' + '''
<button type="button" class="pallet-button pallet-button--outlined" data-pallet-open="pause-modal"><span>Pause carriers</span></button>

<dialog class="pallet-modal" id="pause-modal" aria-labelledby="pause-title">
  <h2 id="pause-title">Pause 2 carriers?</h2>
  <div class="pallet-modal__body">
    <p>Blue Dart and DTDC won't get new orders until you turn them back on.</p>
  </div>
  <hr class="pallet-separator">
  <div class="pallet-modal__actions">
    <button type="button" class="pallet-button pallet-button--outlined" data-pallet-close><span>Cancel</span></button>
    <button type="button" class="pallet-button pallet-button--filled" autofocus><span>Pause carriers</span></button>
  </div>
</dialog>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Drawer", "drawer.html", '<span class="mock-text">Add a site</span>', "Use a drawer for a longer task or several steps."),
        ("Destructive button", "destructive-button.html", S.btn("destructive-button", "filled", "Delete site"), "Use a destructive button as the primary in a destructive modal."),
    ]))
    S.page("components/modal.html", "Modal", b, "How to use the Pallet modal.")


# ---------------------------------------------------------------- Drawer
def build_drawer():
    b = S.intro("Drawer", "A drawer slides in from the right for a longer task, such as adding a site, while the page behind stays in view.")
    b += S.section("when-to-use", "When to use", S.example("A secondary task",
        S.btn("button", "filled", "Add a site", left="add", attrs=' data-pallet-open="demo-drawer"') + drawer("demo-drawer", long=True),
        S.points("Use a drawer for a task that takes a few steps or fields, while people keep the page in view, such as Add a site.",
                 "For a short question that needs an answer now, use a modal instead.",
                 "Try it with the Add a site button."), "column"))

    b += S.section("anatomy", "Anatomy", S.anatomy(
        preview(drawer()),
        [{"n": 1, "sel": ".pallet-page-heading h2", "side": "top", "frac": 0.3},
         {"n": 2, "sel": ".pallet-drawer__head .pallet-button-icon", "side": "top", "frac": 0.5},
         {"n": 3, "sel": ".pallet-stepper", "side": "top", "frac": 0.75},
         {"n": 4, "sel": ".pallet-drawer__body", "side": "bottom", "frac": 0.2},
         {"n": 5, "sel": ".pallet-drawer__foot", "side": "bottom", "frac": 0.8}],
        ".pallet-drawer",
        ["The title is one line with no full stop, with an optional line under it, such as the step.",
         "The close button sits in the header, with any other actions for the drawer.",
         "A stepper shows the steps, when the task has three or more. Turn it off for a task with one or two steps.",
         "The body holds the fields, and scrolls when it is long.",
         "The buttons sit in a footer that stays in place while the body scrolls."], wide=True))

    b += S.section("variants", "Variants and properties", S.example("With and without a stepper",
        '<div class="drawer-pair">' + preview(drawer()) + preview(drawer(stepper=False, title="Edit site", desc="Gurugram FC-1", primary="Save changes")) + '</div>',
        S.points("Add a site takes four steps, so it shows the stepper.",
                 "Edit site is a single form, so its stepper is off and the main button says Save changes."), "column") + S.props_table([
            ["Drawer Heading", "This sets the title of the drawer, such as Add a site. Write it in sentence case, with no full stop.", "The text of the <code>&lt;h2&gt;</code> in <code>.pallet-page-heading</code>."],
            ["Short Description", "This sets the line under the title, such as Step 1 of 4 or a short note about the task.", "The <code>&lt;p&gt;</code> under the <code>&lt;h2&gt;</code>."],
            ["Show Heading and Show Description", "These show or hide the title and the line under it. Keep the heading on in screens, because screen readers use it as the drawer's name. Turn the description off when there is nothing useful to add.", "Leave out the <code>&lt;p&gt;</code> for no description. Always keep the <code>&lt;h2&gt;</code>."],
            ["Show stepper", "This shows or hides the stepper under the header. It is on by default. Turn it on for a task with three or more steps, and off for a single form.", "Add a <code>.pallet-stepper</code> after the header, or leave it out."],
            ["Header", "The header holds the page heading and a transparent close button icon.", "Use <code>.pallet-drawer__head</code>."],
            ["Footer buttons", "An outlined button and a filled button, on the right.", "Use <code>.pallet-drawer__foot</code>."],
        ]) + "<p>The drawer has no variants in Figma. Change it with the properties above, and put the form fields in the body.</p>")

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "Use a <code>&lt;dialog class=\"pallet-drawer\"&gt;</code> opened with <code>showModal()</code>, or with <code>overlay.js</code>."),
        ("Opening", "When the drawer opens, focus moves into it, to the first field. Add <code>autofocus</code> to that field."),
        ("Closing", "<kbd>Escape</kbd> and the close button close the drawer, and focus goes back to the button that opened it."),
        ("Close button", "Give the close button an <code>aria-label</code>, such as Close."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part", "Fill", "Border", "Text"], [
        ["drawer", "surface/default", "border/default on the left", "None"],
        ["title", "None", "None", "text/default, h3"],
        ["backdrop", "surface/overlay at 60%", "None", "None"],
    ]) + "<p>The drawer is 595px wide and as tall as the screen, with spacing/2xl padding and spacing/xl between its parts. Footer buttons are spacing/lg apart.</p>")

    b += S.section("code", "Use it in code", S.code('''
<button type="button" class="pallet-button pallet-button--filled" data-pallet-open="add-site"><span>Add a site</span></button>

<dialog class="pallet-drawer" id="add-site" aria-labelledby="add-site-title">
  <div class="pallet-drawer__head">
    <div class="pallet-page-heading"><h2 id="add-site-title">Add a site</h2><p>Step 1 of 4</p></div>
    <button type="button" class="pallet-button-icon pallet-button-icon--transparent" aria-label="Close" data-pallet-close><span class="pallet-icon" aria-hidden="true">close</span></button>
  </div>
  <hr class="pallet-separator">
  <div class="pallet-drawer__body"><!-- fields, the first with autofocus --></div>
  <hr class="pallet-separator">
  <div class="pallet-drawer__foot">
    <button type="button" class="pallet-button pallet-button--outlined" data-pallet-close><span>Cancel</span></button>
    <button type="button" class="pallet-button pallet-button--filled"><span>Next</span></button>
  </div>
</dialog>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Modal", "modal.html", '<span class="mock-text">Pause 2 carriers?</span>', "Use a modal for a short question that needs an answer now."),
        ("Stepper", "stepper.html", '<ol class="pallet-stepper" aria-label="Steps" style="width:200px"><li aria-current="step">Details</li><li>Address</li></ol>', "Use a stepper in a drawer for a task with three or more steps."),
    ]))
    S.page("components/drawer.html", "Drawer", b, "How to use the Pallet drawer.")


def build_all():
    build_modal()
    build_drawer()
