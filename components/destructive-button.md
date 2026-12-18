# Destructive button

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/destructive-button.html

A destructive button is the last step of an action that deletes or removes data, such as Delete site. It uses the error colours, so the risk is clear before the click.

## When to use

### Confirming something that can't be undone

Delete site is the final step, inside a modal that says exactly what goes. Focus starts on Cancel, the safe choice.

### Reversible removals use a normal button

Archiving a carrier can be undone, so it uses an outlined button and a snackbar with Undo. Keep the red for things that are gone for good.

### Keep it away from Save

In an edit drawer footer, Delete site sits alone on the far left, with Cancel and Save changes on the right. A hurried click on Save can't land on Delete.

## Anatomy

1. The container uses the error colours, with the same padding and corners as button.
2. The left icon is optional. A bin icon helps people spot the action in a busy footer.
3. The label names the thing being removed.
4. The right icon is optional and rarely needed here.
5. The focus ring appears when someone reaches the button with the keyboard.

## States

### Types and states

Every type has default, hover, pressed, focus and disabled states. Hover makes filled darker, gives outlined a pale red fill and darkens the text on transparent. Pressed makes filled and transparent darker again and fills outlined with solid red.

## Variants and properties

| Property | What it does | In code |
| --- | --- | --- |
| Type | Filled is for the confirming step in a modal. Outlined and transparent are for a delete that sits beside other actions and shouldn't be the loudest thing on screen. | `.pallet-destructive-button--filled`, `--outlined` or `--transparent` |
| State | State can be default, hover, pressed, focus or disabled. | Hover, pressed and focus come from the browser. Use `aria-disabled="true"` for disabled. |
| Label | Label sets the words on the button, which name what is removed. | The text inside the button. |
| Left icon and right icon | These show or hide an icon on either side of the label. | Add or remove a `.pallet-icon` span. |

## Content

### Labels

Name what gets removed. Delete or OK on their own don't tell people what they are about to lose. The modal title and body repeat the name.

## Accessibility

### More than colour

Cancel has the focus when the delete modal opens.

Keyboard
:   When the modal opens, focus goes to Cancel. Pressing `Enter` by mistake closes the modal and deletes nothing.

Colour
:   Red alone is not enough. The label and the modal text both say what will be deleted.

Screen reader
:   People hear the full label, such as "Delete site, button".

## Tokens

| Type and state | Fill | Border | Text and icon |
| --- | --- | --- | --- |
| filled | surface/error `--pallet-surface-error` | border/error `--pallet-border-error` | text/on-action `--pallet-text-on-action` |
| filled hover | surface/error-strong `--pallet-surface-error-strong` | border/error-strong `--pallet-border-error-strong` | text/on-action `--pallet-text-on-action` |
| filled pressed | surface/error-stronger `--pallet-surface-error-stronger` | border/error-stronger `--pallet-border-error-stronger` | text/on-action `--pallet-text-on-action` |
| outlined | surface/default `--pallet-surface-default` | border/error `--pallet-border-error` | text/error `--pallet-text-error` |
| outlined hover | surface/error-subtle `--pallet-surface-error-subtle` | border/error `--pallet-border-error` | text/error `--pallet-text-error` |
| outlined pressed | surface/error `--pallet-surface-error` | border/error `--pallet-border-error` | text/on-action `--pallet-text-on-action` |
| transparent | None | None | text/error `--pallet-text-error` |
| transparent hover | None | None | text/error-strong `--pallet-text-error-strong` |
| transparent pressed | None | None | text/error-stronger `--pallet-text-error-stronger` |
| disabled, filled and outlined | surface/disabled `--pallet-surface-disabled` | border/disabled `--pallet-border-disabled` | text/disabled `--pallet-text-disabled` |
| focus ring | None | border/focus `--pallet-border-focus` | Same as the type |

Spacing, radius and border weight match button.

## Use it in code

```html
<button type="button" class="pallet-destructive-button pallet-destructive-button--filled">
  <span>Delete site</span>
</button>
```

## Related

- Remove carrier

  [Button](https://pallet.mayankjaindesign.com/components/button.html)

  Use button for anything that can be undone, and show a snackbar with Undo after a reversible removal.
