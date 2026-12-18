# Snackbar

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/snackbar.html

A snackbar confirms what just happened, such as a site being added. It shows for a short time at the bottom right of the screen.

## When to use

### Short, temporary feedback

- Use a snackbar for short feedback that people don't need to keep, such as confirming a save.
- When people need the message to stay on screen, such as an error in a form, show it inline next to the problem instead.
- Show the snackbar at the bottom right of the screen.

## Anatomy

1. The icon matches the type.
2. The title says what happened.
3. The close button dismisses the snackbar.
4. The body says what happens next, in one or two sentences.
5. One optional action, such as View site, sits at the end.

## Variants and properties

### Types

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be info, success, warning or error. | Add `pallet-snackbar--success`, `--warning` or `--error`. Info needs no modifier. |
| Show icon and Swap icon | These show the icon and change it. | Put a `.pallet-icon` span first. |
| Show close | This shows the close button. | Add a `.pallet-snackbar__close` button last. |
| Title and Description | The title and the body text. | Use `.pallet-snackbar__title` and `.pallet-snackbar__text`. |

## Content

### Title, body and action

- Keep the title short, and leave out the full stop.
- Write the body in one or two sentences that say what to do next.
- Add one short action at most, at the end of the message, such as Undo or View site.

## Accessibility

Screen reader
:   Use `role="status"` so the message is read out without moving focus. Use `role="alert"` only for errors.

Close button
:   Give the close button an `aria-label`, such as Dismiss.

## Tokens

| Type | Fill | Border | Title and icon |
| --- | --- | --- | --- |
| info | surface/default `--pallet-surface-default` | border/strong `--pallet-border-strong` | text/default and icons/default |
| success | surface/success-subtle `--pallet-surface-success-subtle` | border/success `--pallet-border-success` | text/success and icons/success |
| warning | surface/warning-subtle `--pallet-surface-warning-subtle` | border/warning `--pallet-border-warning` | text/warning and icons/warning |
| error | surface/error-subtle `--pallet-surface-error-subtle` | border/error `--pallet-border-error` | text/error and icons/error |

The snackbar is 400px wide with spacing/lg padding and radius/xl corners. The title uses label-semibold, and the body uses body in text/body. The close icon is always icons/default.

## Use it in code

```html
<div class="pallet-snackbar pallet-snackbar--success" role="status">
  <span class="pallet-icon" aria-hidden="true">check_circle</span>
  <div class="pallet-snackbar__body">
    <span class="pallet-snackbar__title">Sriperumbudur FC added</span>
    <p class="pallet-snackbar__text">Carriers can book pickups from tomorrow, 3 Dec.</p>
    <a class="pallet-link-button" href="/sites/sriperumbudur"><span>View site</span></a>
  </div>
  <button type="button" class="pallet-snackbar__close" aria-label="Dismiss"><span class="pallet-icon" aria-hidden="true">close</span></button>
</div>
```

## Related

- Site code

  Enter 4 characters.

  [Input field](https://pallet.mayankjaindesign.com/components/input-field.html)

  Use an inline error in a form for a message that must stay visible.
- [View site](#)

  [Link button](https://pallet.mayankjaindesign.com/components/link-button.html)

  Use a link button for the one action in a snackbar.
