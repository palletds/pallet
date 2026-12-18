# Modal

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/modal.html

A modal asks people for an answer before they go on, such as confirming that two carriers should be paused. It sits on top of the page, over a dark backdrop.

## When to use

### A short task that needs an answer now

- Use a modal for a short task that people don't do often and that needs an answer before they go on, such as confirming a change.
- Keep tasks people repeat often on the page itself.
- Never use a modal for a long task, a large table or several steps. Use a drawer or a new page for those.
- Open one modal at a time. Never open a modal from another modal.
- Try it with the Pause carriers button.

## Anatomy

1. The title is a short question or verb phrase, in h5.
2. The body says what will happen. Only the body scrolls when it is long.
3. A separator sits above the buttons.
4. Cancel is an outlined button.
5. The primary button repeats the verb in the title. It sits on the far right.

## Variants and properties

### Info and destructive

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be info or destructive. Destructive uses a destructive button as the primary. | Use `pallet-destructive-button--filled` for the primary button. |
| Show secondary button | This shows Cancel, an outlined button. | Add an outlined button before the primary. |
| Show tertiary button | This shows a transparent button on the left of the others, for a third choice. | Add a transparent button first. |
| Size | Size can be small (400px), medium (520px) or large (720px). Pick it by how much the modal holds. Figma has the medium size so far. | Add `pallet-modal--sm` or `pallet-modal--lg`. Medium needs no modifier. |

## Content

### Title and buttons

- Write the title as a short verb phrase that matches the button people clicked, such as Pause new orders.
- Repeat the title's verb on the primary button, such as Pause orders.
- Never use vague labels such as OK, Yes or Done.
- Put the buttons on the right, with the primary button last.

## Closing

### Backdrop and Escape

- Escape and Cancel always close a modal.
- Clicking the backdrop closes a modal only when it just shows information. A modal that asks for an answer stays open, so people don't lose it by accident.
- Try it: this one closes when you click outside it.

## Accessibility

Build it with
:   Use a `<dialog>` and open it with `showModal()`, or load `overlay.js` and add `data-pallet-open` to the button. The browser keeps focus inside and closes it on `Escape`.

First focus
:   Focus goes to the first field when there is one, or to the primary button when there isn't. Add `autofocus` to that element.

Closing
:   When the modal closes, focus goes back to the button that opened it.

Title
:   Link the title with `aria-labelledby`, so screen readers read it when the modal opens.

## Tokens

| Part | Fill | Border | Text |
| --- | --- | --- | --- |
| modal | surface/default `--pallet-surface-default` | border/default `--pallet-border-default` | None |
| title | None | None | text/default, h5 |
| body | None | None | text/body, body |
| backdrop | surface/overlay at 60% | None | None |

The modal has spacing/xl padding, radius/lg corners and spacing/md between the title, body and buttons. Buttons are spacing/md apart.

## Use it in code

Add `overlay.js` once per page.

```html
<script src="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.1/dist/overlay.js" defer></script>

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
```

## Related

- Add a site

  [Drawer](https://pallet.mayankjaindesign.com/components/drawer.html)

  Use a drawer for a longer task or several steps.
- Delete site

  [Destructive button](https://pallet.mayankjaindesign.com/components/destructive-button.html)

  Use a destructive button as the primary in a destructive modal.
