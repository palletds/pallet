# Button

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/button.html

A button runs an action on the current page, such as Add carrier or Import CSV.

## When to use

### Button or link button

Save changes updates this screen, so it is a button. View rate card opens a different screen, so it is a link button.

### One filled button per page

Add carrier is the one filled button on Carriers, and Import CSV uses outlined. The drawer is a separate area, so Save carrier gets its own filled button. Modals and the header work the same way.

### Up to three actions in a row

Export, Import CSV and Add carrier share the row. A fourth action, such as Archive carrier, moves into the More actions menu.

## Anatomy

1. The container changes its fill and border with the type and state.
2. The left icon is optional. Use it when it helps people scan, like the plus on Add carrier.
3. The label says what happens when the button is clicked.
4. The right icon is optional. Keep it for direction, such as an arrow or a chevron.
5. The focus ring appears when someone reaches the button with the keyboard.

## States

### Types and states

Every type has default, hover, pressed, focus and disabled states. Pressed shows while someone holds the mouse button or key down, and it is one step darker than hover.

### When a button has to be disabled

It is better to keep a button enabled and explain the problem when it is clicked. If it must be disabled, show the reason next to it and keep it reachable by keyboard.

## Variants and properties

| Property | What it does | In code |
| --- | --- | --- |
| Type | Filled is for the one main action on a page. Outlined and transparent are for everything else. | `.pallet-button--filled`, `--outlined` or `--transparent` |
| State | State can be default, hover, pressed, focus or disabled. | Hover, pressed and focus come from the browser. Use `aria-disabled="true"` for disabled. |
| Label | Label sets the words on the button. | The text inside the button. |
| Left icon and right icon | These show or hide an icon on either side of the label. | Add or remove a `.pallet-icon` span. |

## Content

### Labels

Write labels in sentence case, in two or three words that say what happens when the button is clicked.

## Right-to-left languages

### The row mirrors with the page

The second row has `dir="rtl"`, as it would for Arabic or Urdu. Icons swap sides and Add carrier moves to the left end, where reading finishes. The labels stay in English here only to show the layout.

## Accessibility

### Focus

This is a filled button with the keyboard focus on it.

Keyboard
:   Press `Tab` to reach the button, then `Enter` or `Space` to run it. A blue ring shows where you are.

Screen reader
:   People hear the label, such as "Add carrier, button".

Disabled
:   Use `aria-disabled="true"` instead of `disabled`. People can still reach the button and hear why it is off.

## Tokens

| Type and state | Fill | Border | Text and icon |
| --- | --- | --- | --- |
| filled | surface/action `--pallet-surface-action` | border/action `--pallet-border-action` | text/on-action `--pallet-text-on-action` |
| filled hover | surface/action-hover `--pallet-surface-action-hover` | border/action-hover `--pallet-border-action-hover` | text/on-action `--pallet-text-on-action` |
| filled pressed | surface/action-pressed `--pallet-surface-action-pressed` | border/action-pressed `--pallet-border-action-pressed` | text/on-action `--pallet-text-on-action` |
| outlined | surface/default `--pallet-surface-default` | border/default `--pallet-border-default` | text/default `--pallet-text-default` |
| outlined hover | surface/hover-subtle `--pallet-surface-hover-subtle` | border/default `--pallet-border-default` | text/default `--pallet-text-default` |
| outlined pressed | surface/hover-strong `--pallet-surface-hover-strong` | border/default `--pallet-border-default` | text/default `--pallet-text-default` |
| transparent | None | None | text/action `--pallet-text-action` |
| transparent hover | None | None | text/action-hover `--pallet-text-action-hover` |
| transparent pressed | None | None | text/action-pressed `--pallet-text-action-pressed` |
| disabled | surface/disabled `--pallet-surface-disabled` | border/disabled `--pallet-border-disabled` | text/disabled `--pallet-text-disabled` |
| focus ring | None | border/focus `--pallet-border-focus` | Same as the type |

Every type uses spacing/sm between icon and label, spacing/md on the sides, border-weight/md for the border and radius/lg for the corners. Icons use the icons token that matches the text, such as icons/on-action.

## Use it in code

```html
<button type="button" class="pallet-button pallet-button--filled">
  <span class="pallet-icon" aria-hidden="true">add</span>
  <span>Add carrier</span>
</button>

<button type="button" class="pallet-button pallet-button--outlined" aria-disabled="true">
  <span>Create shipment</span>
</button>
```

## Related

- [View rate card](#)

  [Link button](https://pallet.mayankjaindesign.com/components/link-button.html)

  Use link button to go to another page.
- Delete carrier

  [Destructive button](https://pallet.mayankjaindesign.com/components/destructive-button.html)

  Use destructive button for the last step of a delete.
- [Button icon](https://pallet.mayankjaindesign.com/components/button-icon.html)

  Use button icon where space is tight, such as in a table row.
- CardsTable

  [Button group](https://pallet.mayankjaindesign.com/components/button-group.html)

  Use button group to switch between views.
