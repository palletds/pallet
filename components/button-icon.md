# Button icon

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/button-icon.html

A button icon has an icon and no visible text. Use it for actions that repeat on every row or sit where space is tight, such as Edit and More actions in the Carriers table.

## When to use

### Actions repeated on every row

Edit carrier and More actions appear on every row, so icons keep the table calm. Each one shows its name in a tooltip on hover and focus.

### When the icon could be misread, add words

An upload arrow could mean import or attach. Import CSV says exactly what happens, so it gets a text button.

### Switching between views uses a button group

Grid, list and table are views of the same page. The icon version of button group keeps the chosen view visible, which a single button icon can't do.

## Anatomy

1. The container is square, with the same padding on every side.
2. The icon is 20px. Pick one people already know, such as edit or more.
3. The focus ring appears when someone reaches the button with the keyboard.

## States

### Types and states

Every type has default, hover, pressed, focus and disabled states. Hover darkens filled and adds a light grey background behind outlined and transparent. Pressed darkens filled again and makes that grey background darker.

## Variants and properties

| Property | What it does | In code |
| --- | --- | --- |
| Type | Filled is rare and suits a single main action in a tight space. Use outlined in toolbars and transparent in table rows and headers. | `.pallet-button-icon--filled`, `--outlined` or `--transparent` |
| State | State can be default, hover, pressed, focus or disabled. | Hover, pressed and focus come from the browser. Use `aria-disabled="true"` for disabled. |
| Swap icon | This picks the icon. | The icon name inside the `.pallet-icon` span. |

## Content

### The tooltip carries the words

There is no visible label, so the tooltip names the action, such as Edit carrier or More actions. The same words become its accessible name.

## Accessibility

### Name and size

This button icon has the focus and a hidden name, Edit carrier.

Screen reader
:   There is no visible label, so add one with `aria-label`. People then hear "Edit carrier, button".

Keyboard
:   Press `Tab` to reach it, then `Enter` or `Space` to run it.

Size
:   The icon is 20px, but the area you can click or tap is 36px.

## Tokens

| Type and state | Fill | Border | Icon |
| --- | --- | --- | --- |
| filled | surface/action `--pallet-surface-action` | border/action `--pallet-border-action` | icons/on-action `--pallet-icons-on-action` |
| filled hover | surface/action-hover `--pallet-surface-action-hover` | border/action-hover `--pallet-border-action-hover` | icons/on-action `--pallet-icons-on-action` |
| filled pressed | surface/action-pressed `--pallet-surface-action-pressed` | border/action-pressed `--pallet-border-action-pressed` | icons/on-action `--pallet-icons-on-action` |
| outlined | surface/default `--pallet-surface-default` | border/default `--pallet-border-default` | icons/default `--pallet-icons-default` |
| outlined hover | surface/hover-subtle `--pallet-surface-hover-subtle` | border/default `--pallet-border-default` | icons/default `--pallet-icons-default` |
| outlined pressed | surface/hover-strong `--pallet-surface-hover-strong` | border/default `--pallet-border-default` | icons/default `--pallet-icons-default` |
| transparent | None | None | icons/default `--pallet-icons-default` |
| transparent hover | surface/hover-subtle `--pallet-surface-hover-subtle` | None | icons/default `--pallet-icons-default` |
| transparent pressed | surface/hover-strong `--pallet-surface-hover-strong` | None | icons/default `--pallet-icons-default` |
| disabled | surface/disabled `--pallet-surface-disabled` | border/disabled `--pallet-border-disabled` | icons/disabled `--pallet-icons-disabled` |
| focus ring | None | border/focus `--pallet-border-focus` | Same as the type |

Padding is spacing/sm on every side, corners are radius/lg and the border is border-weight/md.

## Use it in code

```html
<button type="button" class="pallet-button-icon pallet-button-icon--transparent"
        aria-label="Edit carrier" title="Edit carrier">
  <span class="pallet-icon" aria-hidden="true">edit</span>
</button>
```

## Related

- Download CSV

  [Button](https://pallet.mayankjaindesign.com/components/button.html)

  Use button when a text label is clearer than an icon.
- CardsTable

  [Button group](https://pallet.mayankjaindesign.com/components/button-group.html)

  Use button group to switch between two or more views.
