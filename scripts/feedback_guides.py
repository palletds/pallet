"""Guides for the Feedback family: status badge, badge counter, snackbar, progress bar and empty state.

Kept short on purpose, like the navigation guides. They cover only the rows marked Include in the
"Research by component" sheet (decided 15 Dec 2026):
- status badge: for states that affect priority or action; one meaning per colour everywhere; sentence case; colour always with text
- badge counter: numbers only; always next to a label or item; numbers in the person's locale, such as 1,00,000 in India
- snackbar: short, temporary feedback, with lasting messages inline; bottom right; one short action at most; short title with no full stop, body of one or two sentences
- progress bar: always has a label, even if visually hidden
- empty state: four kinds (first use, no results, cleared by the person, error); short positive headline; body says the next step and the gain;
  one primary action with an optional docs link; the icon is optional and dropped when space is tight
"""
import build_site as S
import inputs_guides as IG


# ---------------------------------------------------------------- building blocks
def badge(text, kind=None, size="compact"):
    cls = "pallet-status-badge" + (f" pallet-status-badge--{kind}" if kind else "") + (" pallet-status-badge--comfortable" if size == "comfortable" else "")
    return f'<span class="{cls}">{text}</span>'


def counter(n, kind=None, dot=False, label=None):
    cls = "pallet-badge-counter" + (f" pallet-badge-counter--{kind}" if kind else "") + (" pallet-badge-counter--dot" if dot else "")
    aria = f' aria-label="{label}"' if label else ""
    return f'<span class="{cls}"{aria}>{"" if dot else n}</span>'


def snackbar(title, text, kind=None, icon="info", action=None, close=True):
    cls = "pallet-snackbar" + (f" pallet-snackbar--{kind}" if kind else "")
    act = S.link(action) if action else ""
    cl = f'<button type="button" class="pallet-snackbar__close" aria-label="Dismiss">{S.icon("close")}</button>' if close else ""
    return (f'<div class="{cls}" role="status">{S.icon(icon)}<div class="pallet-snackbar__body"><span class="pallet-snackbar__title">{title}</span>'
            f'<p class="pallet-snackbar__text">{text}</p>{act}</div>{cl}</div>')


def progress(label, pct, kind=None, show_label=True, show_pct=True, width=300):
    cls = "pallet-progress" + (f" pallet-progress--{kind}" if kind else "")
    row = (f'<div class="pallet-progress__row"><span>{label if show_label else ""}</span><b>{str(pct) + "%" if show_pct else ""}</b></div>'
           if (show_label or show_pct) else "")
    return (f'<div class="{cls}" style="width:{width}px;max-width:100%">{row}<div class="pallet-progress__track" role="progressbar" aria-valuenow="{pct}" '
            f'aria-valuemin="0" aria-valuemax="100" aria-label="{label}"><div class="pallet-progress__bar" style="width:{pct}%"></div></div></div>')


def empty(title, text, icon=None, primary=None, docs=None, title_tag="h3"):
    ic = f'<span class="pallet-icon-item">{S.icon(icon)}</span>' if icon else ""
    acts = ""
    if primary or docs:
        acts = '<div class="pallet-empty-state__actions">' + (S.btn("button", "outlined", docs) if docs else "") + (S.btn("button", "filled", primary) if primary else "") + "</div>"
    return (f'<div class="pallet-empty-state">{ic}<div class="pallet-empty-state__text"><{title_tag} class="pallet-empty-state__title">{title}</{title_tag}>'
            f"<p>{text}</p></div>{acts}</div>")


def panel(inner, width=None, tone="white"):
    w = f"width:{width}px;max-width:100%;" if width else ""
    bg = "var(--pallet-surface-default)" if tone == "white" else "var(--pallet-surface-subtle)"
    return f'<div class="fb-panel" style="{w}background:{bg};border:var(--pallet-border-weight-sm) solid var(--pallet-border-default);border-radius:var(--pallet-radius-md);padding:var(--pallet-spacing-2xl)">{inner}</div>'


def plain_example(title, body, caption):
    """An example with no grey box around it, for content that is already a table."""
    return f'<figure class="example"><h3 class="example-title">{title}</h3>{body}<figcaption>{caption}</figcaption></figure>'


ROW = '<div class="mock-row" style="gap:var(--pallet-spacing-md)">{}</div>'


# ---------------------------------------------------------------- Status badge
def build_status_badge():
    b = S.intro("Status badge", "A status badge shows the state of a record, such as whether a pincode is covered, in a word or two.")
    b += S.section("when-to-use", "When to use", S.example("States that need action",
        ROW.format(badge("Covered", "success") + badge("Prepaid only", "warning") + badge("Not covered", "error") + badge("Paused")),
        S.points("Use a status badge for a state that changes what people do next, or how soon they act.",
                 "For a label that only describes something, such as a city or a service type, use plain text instead."), "is-white"))

    b += S.section("colour", "Colour and meaning", plain_example("One meaning per colour",
        S.table(["Badge", "Meaning"], [
            [badge("Covered", "success"), "All good"],
            [badge("Prepaid only", "warning"), "Works, with a limit"],
            [badge("Not covered", "error"), "Blocked, needs action"],
            [badge("Paused"), "Inactive"],
        ]),
        S.points("Give each colour one meaning, and keep it the same everywhere in Waybill.",
                 "Always pair the colour with text that says the state, so colour is never the only signal.")))

    sizes = ROW.format(badge("Covered", "success", "comfortable") + badge("Covered", "success"))
    b += S.section("variants", "Variants and properties", S.variants("Sizes", [[("Comfortable", badge("Covered", "success", "comfortable")), ("Compact", badge("Covered", "success"))]], "is-white")
        + S.props_table([
            ["Type", "Type can be neutral, success, warning or error.", "Add <code>pallet-status-badge--success</code>, <code>--warning</code> or <code>--error</code>. Neutral needs no modifier."],
            ["Size", "Size can be comfortable or compact.", "Add <code>pallet-status-badge--comfortable</code> for the larger size. Compact is the default."],
            ["Badge text", "The text inside the badge.", "Put the text inside the span."],
        ]))

    b += S.section("content", "Content", S.example("Writing the text", ROW.format(badge("Prepaid only", "warning") + badge("Not covered", "error")),
        S.points("Write badge text in sentence case, never in capitals.", "Keep it to one to three words, such as Prepaid only."), "is-white"))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Colour", "Every badge has text, so people who can't tell the colours apart still read the state."),
        ("Screen reader", "A badge is plain text. In a table, its column header names what the state is about, such as Coverage."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Type", "Fill", "Text"], [
        ["neutral", "surface/hover-strong", "text/default"],
        ["success", "surface/success-subtle", "text/success-strong"],
        ["warning", "surface/warning-subtle", "text/warning-strong"],
        ["error", "surface/error-subtle", "text/error-strong"],
    ]) + "<p>Compact badges use body-small, spacing/xs padding at the sides and radius/md corners. Comfortable badges use label-medium, spacing/xs padding above and below, spacing/sm at the sides and radius/lg corners.</p>")

    b += S.section("code", "Use it in code", S.code('''
<span class="pallet-status-badge pallet-status-badge--success">Covered</span>
<span class="pallet-status-badge pallet-status-badge--warning pallet-status-badge--comfortable">Prepaid only</span>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Badge counter", "badge-counter.html", f'<span class="mock-text">Active</span>{counter(5)}', "Use a badge counter to show how many items there are."),
    ]))
    S.page("components/status-badge.html", "Status badge", b, "How to use the Pallet status badge.")


# ---------------------------------------------------------------- Badge counter
def build_badge_counter():
    b = S.intro("Badge counter", "A badge counter shows how many items there are, such as the carriers in a tab.")
    tabs = ('<div class="pallet-tabs" role="tablist" aria-label="Carrier views"><button type="button" class="pallet-tab" role="tab" aria-selected="true"><span>All</span>'
            + counter(8) + '</button><button type="button" class="pallet-tab" role="tab" aria-selected="false" tabindex="-1"><span>Need attention</span>' + counter(3, "error") + "</button></div>")
    b += S.section("when-to-use", "When to use", S.example("Counts next to a label", tabs,
        S.points("Use a badge counter for a number only, never for a state. For a state, use a status badge.",
                 "Always put it next to the label or item it counts, such as a tab.",
                 "When counters sit side by side without a label, add a tooltip that says what each one counts.")))

    states = ROW.format(counter(12) + counter(12, "info") + counter(12, "success") + counter(12, "warning") + counter(12, "error")
                        + counter(0, "info", dot=True, label="New") + counter(0, "error", dot=True, label="Needs attention"))
    b += S.section("variants", "Variants and properties", S.variants("Types and states", [[("Muted", counter(12)), ("Info", counter(12, "info")), ("Success", counter(12, "success")), ("Warning", counter(12, "warning")), ("Error", counter(12, "error"))],
        [("Dot, info", counter(0, "info", dot=True, label="New")), ("Dot, error", counter(0, "error", dot=True, label="Needs attention"))]])
        + S.props_table([
            ["Type", "Type can be number or dot.", "Add <code>pallet-badge-counter--dot</code> and an <code>aria-label</code> for a dot."],
            ["State", "State can be muted, info, success, warning or error.", "Add <code>pallet-badge-counter--info</code>, <code>--success</code>, <code>--warning</code> or <code>--error</code>. Muted needs no modifier."],
            ["Number", "The number inside the counter.", "Put the number inside the span."],
        ]))

    b += S.section("content", "Content", S.example("Numbers in the person's locale", ROW.format('<span class="mock-text">Pincodes</span>' + counter("1,00,000")),
        S.points("Format numbers for the person's locale, such as 1,00,000 for people in India and 100,000 elsewhere.",
                 "In code, <code>Intl.NumberFormat</code> or <code>toLocaleString()</code> does this for you.")))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Screen reader", "A counter is read with its label, such as \"Need attention, 3\". Add a word to the label when the number alone isn't clear."),
        ("Dot", "A dot has no text, so give it an <code>aria-label</code> such as New."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["State", "Fill", "Text"], [
        ["muted", "surface/muted", "text/default"],
        ["info", "surface/action", "text/on-action"],
        ["success", "surface/success", "text/on-action"],
        ["warning", "surface/warning", "text/on-action"],
        ["error", "surface/error", "text/on-action"],
    ]) + "<p>The counter is 20px tall in body-small, at least 20px wide. Muted counters have radius/md corners and the coloured ones radius/lg. The dot is 12px across with radius/full.</p>")

    b += S.section("code", "Use it in code", S.code('''
<span class="pallet-badge-counter">8</span>
<span class="pallet-badge-counter pallet-badge-counter--error">3</span>
<span class="pallet-badge-counter pallet-badge-counter--info pallet-badge-counter--dot" aria-label="New"></span>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Status badge", "status-badge.html", badge("Covered", "success"), "Use a status badge to show a state."),
        ("Tabs", "tabs.html", f'<span class="mock-text">All</span>{counter(8)}', "Use a badge counter in a tab to show how many items it holds."),
    ]))
    S.page("components/badge-counter.html", "Badge counter", b, "How to use the Pallet badge counter.")


# ---------------------------------------------------------------- Snackbar
def build_snackbar():
    b = S.intro("Snackbar", "A snackbar confirms what just happened, such as a site being added. It shows for a short time at the bottom right of the screen.")
    b += S.section("when-to-use", "When to use", S.example("Short, temporary feedback",
        snackbar("Sriperumbudur FC added", "Carriers can book pickups from tomorrow, 3 Dec.", "success", "check_circle", "View site"),
        S.points("Use a snackbar for short feedback that people don't need to keep, such as confirming a save.",
                 "When people need the message to stay on screen, such as an error in a form, show it inline next to the problem instead.",
                 "Show the snackbar at the bottom right of the screen.")))

    b += S.section("anatomy", "Anatomy", S.anatomy(
        snackbar("Sriperumbudur FC added", "Carriers can book pickups from tomorrow, 3 Dec.", "success", "check_circle", "View site"),
        [{"n": 1, "sel": ".pallet-snackbar > .pallet-icon", "side": "top", "frac": 0.5},
         {"n": 2, "sel": ".pallet-snackbar__title", "side": "top", "frac": 0.5},
         {"n": 3, "sel": ".pallet-snackbar__close", "side": "top", "frac": 0.5},
         {"n": 4, "sel": ".pallet-snackbar__text", "side": "bottom", "frac": 0.8},
         {"n": 5, "sel": ".pallet-link-button", "side": "bottom", "frac": 0.3}],
        ".pallet-snackbar",
        ["The icon matches the type.", "The title says what happened.", "The close button dismisses the snackbar.",
         "The body says what happens next, in one or two sentences.", "One optional action, such as View site, sits at the end."], wide=True))

    types = ('<div class="fb-stack">' + snackbar("Rate card saved", "The new rates apply to orders from 1 Jan.", None, "info")
             + snackbar("Sriperumbudur FC added", "Carriers can book pickups from tomorrow, 3 Dec.", "success", "check_circle")
             + snackbar("Pickup slot almost full", "Only 12 slots are left at Gurugram FC-1 today.", "warning", "warning")
             + snackbar("Rate card not uploaded", "The file has no Weight column. Add it and upload again.", "error", "error") + "</div>")
    b += S.section("variants", "Variants and properties", S.variants("Types", [[("Info", snackbar("Rate card saved", "The new rates apply to orders from 1 Jan.", None, "info")), ("Success", snackbar("Sriperumbudur FC added", "Carriers can book pickups from tomorrow, 3 Dec.", "success", "check_circle"))],
        [("Warning", snackbar("Pickup slot almost full", "Only 12 slots are left at Gurugram FC-1 today.", "warning", "warning")), ("Error", snackbar("Rate card not uploaded", "The file has no Weight column. Add it and upload again.", "error", "error"))]])
        + S.props_table([
            ["Type", "Type can be info, success, warning or error.", "Add <code>pallet-snackbar--success</code>, <code>--warning</code> or <code>--error</code>. Info needs no modifier."],
            ["Show icon and Swap icon", "These show the icon and change it.", "Put a <code>.pallet-icon</code> span first."],
            ["Show close", "This shows the close button.", "Add a <code>.pallet-snackbar__close</code> button last."],
            ["Title and Description", "The title and the body text.", "Use <code>.pallet-snackbar__title</code> and <code>.pallet-snackbar__text</code>."],
        ]))

    b += S.section("content", "Content", S.example("Title, body and action",
        snackbar("Delhivery paused", "New orders will go to your other carriers. Turn Delhivery back on any time from Carriers.", None, "info", "Undo"),
        S.points("Keep the title short, and leave out the full stop.",
                 "Write the body in one or two sentences that say what to do next.",
                 "Add one short action at most, at the end of the message, such as Undo or View site.")))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Screen reader", "Use <code>role=\"status\"</code> so the message is read out without moving focus. Use <code>role=\"alert\"</code> only for errors."),
        ("Close button", "Give the close button an <code>aria-label</code>, such as Dismiss."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Type", "Fill", "Border", "Title and icon"], [
        ["info", "surface/default", "border/strong", "text/default and icons/default"],
        ["success", "surface/success-subtle", "border/success", "text/success and icons/success"],
        ["warning", "surface/warning-subtle", "border/warning", "text/warning and icons/warning"],
        ["error", "surface/error-subtle", "border/error", "text/error and icons/error"],
    ]) + "<p>The snackbar is 400px wide with spacing/lg padding and radius/xl corners. The title uses label-semibold, and the body uses body in text/body. The close icon is always icons/default.</p>")

    b += S.section("code", "Use it in code", S.code('''
<div class="pallet-snackbar pallet-snackbar--success" role="status">
  <span class="pallet-icon" aria-hidden="true">check_circle</span>
  <div class="pallet-snackbar__body">
    <span class="pallet-snackbar__title">Sriperumbudur FC added</span>
    <p class="pallet-snackbar__text">Carriers can book pickups from tomorrow, 3 Dec.</p>
    <a class="pallet-link-button" href="/sites/sriperumbudur"><span>View site</span></a>
  </div>
  <button type="button" class="pallet-snackbar__close" aria-label="Dismiss"><span class="pallet-icon" aria-hidden="true">close</span></button>
</div>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Input field", "input-field.html", IG.input_field("Site code", value="GG1", error="Enter 4 characters.", width=220), "Use an inline error in a form for a message that must stay visible."),
        ("Link button", "link-button.html", S.link("View site"), "Use a link button for the one action in a snackbar."),
    ]))
    S.page("components/snackbar.html", "Snackbar", b, "How to use the Pallet snackbar.")


# ---------------------------------------------------------------- Progress bar
def build_progress_bar():
    b = S.intro("Progress bar", "A progress bar shows how much of something is used or done, such as a site's capacity for the day.")
    b += S.section("when-to-use", "When to use", S.example("How much is used", panel(progress("Capacity used", 64), 360),
        S.points("Use a progress bar to show an amount against a limit, such as orders against a site's daily capacity.",
                 "Always give it a label. When the label isn't shown, add it with <code>aria-label</code>.")))

    types = ('<div class="fb-stack">' + progress("Capacity used", 64) + progress("Capacity used", 88, "warning")
             + progress("Capacity used", 100, "error") + progress("Pincodes uploaded", 100, "success") + "</div>")
    b += S.section("variants", "Variants and properties", S.variants("Types", [[("Default", progress("Capacity used", 64, width=280)), ("Warning", progress("Capacity used", 88, "warning", width=280))],
        [("Error", progress("Capacity used", 100, "error", width=280)), ("Success", progress("Pincodes uploaded", 100, "success", width=280))]], "is-white")
        + S.props_table([
            ["Type", "Type can be default, warning, success or error.", "Add <code>pallet-progress--warning</code>, <code>--success</code> or <code>--error</code>."],
            ["Show label and Label", "These show the label above the bar and set its text.", "Put the label in the first span of <code>.pallet-progress__row</code>."],
            ["Show % and Percent indicator", "These show the percentage on the right.", "Put the number in the <code>&lt;b&gt;</code> of <code>.pallet-progress__row</code>."],
            ["Progress", "Progress sets how full the bar is, in steps of 10% in Figma.", "Set the width of <code>.pallet-progress__bar</code> and <code>aria-valuenow</code>."],
        ]))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Build it with", "Give the track <code>role=\"progressbar\"</code> with <code>aria-valuenow</code>, <code>aria-valuemin</code> and <code>aria-valuemax</code>."),
        ("Label", "Every bar has an <code>aria-label</code>, even when the label isn't shown, so screen readers say what it measures."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part and type", "Fill", "Text"], [
        ["track", "surface/selected-strong", "None"],
        ["bar default", "surface/action", "None"],
        ["bar warning", "surface/warning", "None"],
        ["bar success", "surface/success", "None"],
        ["bar error", "surface/error", "None"],
        ["label", "None", "text/body, label-medium"],
        ["percentage", "None", "text/default, label-semibold"],
    ]) + "<p>The bar is 8px tall with radius/full ends, spacing/sm below the label.</p>")

    b += S.section("code", "Use it in code", S.code('''
<div class="pallet-progress pallet-progress--warning">
  <div class="pallet-progress__row"><span>Capacity used</span><b>88%</b></div>
  <div class="pallet-progress__track" role="progressbar" aria-valuenow="88" aria-valuemin="0" aria-valuemax="100" aria-label="Capacity used">
    <div class="pallet-progress__bar" style="width: 88%"></div>
  </div>
</div>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Stepper", "stepper.html", '<ol class="pallet-stepper" aria-label="Steps" style="width:200px"><li class="is-done">Details</li><li aria-current="step">Address</li></ol>', "Use a stepper to show progress through the steps of a task."),
    ]))
    S.page("components/progress-bar.html", "Progress bar", b, "How to use the Pallet progress bar.")


# ---------------------------------------------------------------- Empty state
def build_empty_state():
    b = S.intro("Empty state", "An empty state fills the space where content would be, such as a table with no carriers yet, and tells people what to do next.")
    kinds = [
        ("First use", empty("Add your first carrier", "Connect a carrier to start booking pickups. You can compare their rates once two are added.", "local_shipping", "Add carrier", "View guide", "h4"),
         "Use it the first time people open a page, before they've added anything."),
        ("No results", empty("No pincodes match 5600", "Check the pincode, or search by city instead.", "search", title_tag="h4"),
         "Use it when a search or filter finds nothing. Say what people searched for, and how to widen the search."),
        ("Cleared by the person", empty("You're all caught up", "There are no pickups that need attention. New ones will show up here.", "task_alt", title_tag="h4"),
         "Use it when people have finished everything in a list, such as clearing all alerts."),
        ("Error", empty("Couldn't load carriers", "Check your connection and try again. Your carriers are safe.", "cloud_off", "Try again", title_tag="h4"),
         "Use it when the content couldn't load. Say what to do, and offer a way to try again."),
    ]
    when = "".join(S.example(t, panel(e), cap) for t, e, cap in kinds)
    b += S.section("when-to-use", "When to use", "<p>There are four kinds of empty state. Each one needs different words.</p>" + when)

    b += S.section("anatomy", "Anatomy", S.anatomy(
        empty("Add your first carrier", "Connect a carrier to start booking pickups.", "local_shipping", "Add carrier", "View guide", "h4"),
        [{"n": 1, "sel": ".pallet-icon-item", "side": "top", "frac": 0.5},
         {"n": 2, "sel": ".pallet-empty-state__title", "side": "top", "frac": 0.85},
         {"n": 3, "sel": ".pallet-empty-state__text p", "side": "bottom", "frac": 0.15},
         {"n": 4, "sel": ".pallet-button--filled", "side": "bottom", "frac": 0.5},
         {"n": 5, "sel": ".pallet-button--outlined", "side": "bottom", "frac": 0.5}],
        ".pallet-empty-state",
        ["The icon is optional and only decorative. Leave it out when space is tight.", "The headline is short and positive.",
         "The body says the next step and what people gain from it.", "The primary action is the one thing to do next.",
         "An optional outlined button links to help, such as a guide."], wide=True))

    b += S.section("variants", "Variants and properties", S.variants("Headline and body only", [[("Headline and body only", panel(empty("No pincodes match 5600", "Check the pincode, or search by city instead.", title_tag="h4"), 360))]]) + S.props_table([
        ["Show heading and Show description", "These show the headline and the body.", "Use <code>.pallet-empty-state__title</code> and a <code>&lt;p&gt;</code> inside <code>.pallet-empty-state__text</code>."],
        ["Show primary button", "This shows the filled button for the next step.", "Add a filled button in <code>.pallet-empty-state__actions</code>."],
        ["Show secondary button", "This shows an outlined button. Use it only to link to help.", "Add an outlined button before the filled one."],
        ["Icon", "The icon in a grey circle. It is optional.", "Add a <code>.pallet-icon-item</code> first, or leave it out."],
    ]))

    b += S.section("content", "Content", S.example("Headline, body and action", panel(empty("Add your first carrier", "Connect a carrier to start booking pickups. You can compare their rates once two are added.", None, "Add carrier", title_tag="h4"), 520),
        S.points("Write a short, positive headline, such as Add your first carrier.",
                 "In the body, say the next step and what people gain from it.",
                 "Use one primary action. Add a second, outlined button only to link to help.",
                 "This example has no icon, as it would on a small card.")))

    b += S.section("accessibility", "Accessibility", S.a11y([
        ("Headline", "Use a heading for the headline, at the right level for the page, so people can find it with headings."),
        ("Icon", "The icon is decorative, so hide it with <code>aria-hidden=\"true\"</code>."),
    ]))

    b += S.section("tokens", "Tokens", S.tokens_table(["Part", "Fill", "Text and icon"], [
        ["icon circle", "surface/hover-strong", "icons/default"],
        ["headline", "None", "text/default, h5"],
        ["body", "None", "text/body, label-regular"],
    ]) + "<p>The empty state is up to 400px wide and centred, with spacing/xl between the icon, the text and the actions. The headline and body are spacing/sm apart, and the buttons spacing/lg apart. The icon circle is 60px with a 40px icon.</p>")

    b += S.section("code", "Use it in code", S.code('''
<div class="pallet-empty-state">
  <span class="pallet-icon-item"><span class="pallet-icon" aria-hidden="true">local_shipping</span></span>
  <div class="pallet-empty-state__text">
    <h3 class="pallet-empty-state__title">Add your first carrier</h3>
    <p>Connect a carrier to start booking pickups. You can compare their rates once two are added.</p>
  </div>
  <div class="pallet-empty-state__actions">
    <button type="button" class="pallet-button pallet-button--outlined"><span>View guide</span></button>
    <button type="button" class="pallet-button pallet-button--filled"><span>Add carrier</span></button>
  </div>
</div>
'''))
    b += S.section("related", "Related", S.related_list([
        ("Button", "button.html", S.btn("button", "filled", "Add carrier"), "Use one filled button for the next step."),
    ]))
    S.page("components/empty-state.html", "Empty state", b, "How to use the Pallet empty state.")


def build_all():
    build_status_badge()
    build_badge_counter()
    build_snackbar()
    build_progress_bar()
    build_empty_state()
