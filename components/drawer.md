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
3. A stepper shows the steps, when the task has three or more.
4. The body holds the fields, and scrolls when it is long.
5. The buttons sit in a footer that stays in place while the body scrolls.

## Variants and properties

| Property | What it does | In code |
| --- | --- | --- |
| Header | The header holds a page heading and a transparent close button icon. | Use `.pallet-drawer__head`. |
| Stepper | A stepper sits under the header for a task with three or more steps. Leave it out for a single step. | Add a `.pallet-stepper` after the header. |
| Footer buttons | An outlined button and a filled button, on the right. | Use `.pallet-drawer__foot`. |

The drawer has no variants in Figma. Its parts are shown in the anatomy above.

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

- Pause 2 carriers?

  [Modal](https://pallet.mayankjaindesign.com/components/modal.html)

  Use a modal for a short question that needs an answer now.
- 1. Details
  2. Address

  [Stepper](https://pallet.mayankjaindesign.com/components/stepper.html)

  Use a stepper in a drawer for a task with three or more steps.
