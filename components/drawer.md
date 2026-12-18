# Drawer

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/drawer.html

A drawer slides in from the right for a longer task, such as adding a site, while the page behind stays in view.

## When to use

### A secondary task

- Use a drawer for a task that takes a few steps or fields, while people keep the page in view, such as Add a site.
- For a short question that needs an answer now, use a modal instead.
- Try it with the Add a site button.

## Anatomy

1. The title is one line with no full stop, with an optional line under it, such as the step.
2. The close button sits in the header, with any other actions for the drawer.
3. A stepper shows the steps, when the task has three or more. Turn it off for a task with one or two steps.
4. The body holds the fields, and scrolls when it is long.
5. The buttons sit in a footer that stays in place while the body scrolls.

## Variants and properties

### With and without a stepper

- Add a site takes four steps, so it shows the stepper.
- Edit site is a single form, so its stepper is off and the main button says Save changes.

| Property | What it does | In code |
| --- | --- | --- |
| Drawer Heading | This sets the title of the drawer, such as Add a site. Write it in sentence case, with no full stop. | The text of the `<h2>` in `.pallet-page-heading`. |
| Short Description | This sets the line under the title, such as Step 1 of 4 or a short note about the task. | The `<p>` under the `<h2>`. |
| Show Heading and Show Description | These show or hide the title and the line under it. Keep the heading on in screens, because screen readers use it as the drawer's name. Turn the description off when there is nothing useful to add. | Leave out the `<p>` for no description. Always keep the `<h2>`. |
| Show stepper | This shows or hides the stepper under the header. It is on by default. Turn it on for a task with three or more steps, and off for a single form. | Add a `.pallet-stepper` after the header, or leave it out. |
| Header | The header holds the page heading and a transparent close button icon. | Use `.pallet-drawer__head`. |
| Footer buttons | An outlined button and a filled button, on the right. | Use `.pallet-drawer__foot`. |

The drawer has no variants in Figma. Change it with the properties above, and put the form fields in the body.

## Accessibility

Build it with
:   Use a `<dialog class="pallet-drawer">` opened with `showModal()`, or with `overlay.js`.

Opening
:   When the drawer opens, focus moves into it, to the first field. Add `autofocus` to that field.

Closing
:   `Escape` and the close button close the drawer, and focus goes back to the button that opened it.

Close button
:   Give the close button an `aria-label`, such as Close.

## Tokens

| Part | Fill | Border | Text |
| --- | --- | --- | --- |
| drawer | surface/default `--pallet-surface-default` | border/default on the left | None |
| title | None | None | text/default, h3 |
| backdrop | surface/overlay at 60% | None | None |

The drawer is 595px wide and as tall as the screen, with spacing/2xl padding and spacing/xl between its parts. Footer buttons are spacing/lg apart.

## Use it in code

```html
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
```

## Related

- [Modal](https://pallet.mayankjaindesign.com/components/modal.html): Use a modal for a short question that needs an answer now.
- [Stepper](https://pallet.mayankjaindesign.com/components/stepper.html): Use a stepper in a drawer for a task with three or more steps.
