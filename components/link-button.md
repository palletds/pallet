# Link button

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/link-button.html

A link button is a low-emphasis action that reads like text. Use it for small actions beside other content, such as Forgot password or Clear filters.

## When to use

### Small actions beside other content

Clear filters is useful but not the point of the page, so it sits next to the filter summary as a link button.

### The main action is still a button

On sign in, Sign in is what most people came to do, so it is a filled button. Forgot password sits under it as a link button.

### Opening another screen

View rate card goes to a web address, so it is built as a real link. People can open it in a new tab, and the open icon tells them it leaves this screen.

## Anatomy

1. The left icon is optional.
2. The label is the text people click.
3. The right icon is optional. The open icon marks links that leave the current screen.
4. The focus ring appears when someone reaches the link with the keyboard.

## States

### All five states

Hover changes the colour to text/action-hover, and pressed changes it to text/action-pressed. Neither state adds an underline. Disabled uses text/disabled.

## Variants and properties

| Property | What it does | In code |
| --- | --- | --- |
| State | State can be default, hover, pressed, focus or disabled. | Hover, pressed and focus come from the browser. Use `aria-disabled="true"` on a button for disabled. |
| Label | Label sets the words on the link. | The text inside the link. |
| Left icon and right icon | These show or hide an icon on either side of the label. | Add or remove a `.pallet-icon` span. |

## Content

### Labels

Write a few words in sentence case that make sense on their own.

## Accessibility

### Real links for real destinations

This link button has the focus and opens in a new tab.

Keyboard
:   Press `Tab` to reach it, then `Enter` to follow it.

Build it with
:   Use `<a>` when it goes to another address. Use `<button>` with the same class when it runs an action on the page.

New tab
:   If it opens a new tab, add hidden text so people hear "View rate card, opens in a new tab".

## Tokens

| State | Text and icon | Focus ring |
| --- | --- | --- |
| default | text/action `--pallet-text-action` | None |
| hover | text/action-hover `--pallet-text-action-hover` | None |
| pressed | text/action-pressed `--pallet-text-action-pressed` | None |
| focus | text/action `--pallet-text-action` | border/focus `--pallet-border-focus` |
| disabled | text/disabled `--pallet-text-disabled` | None |

A link button has no fill, border or padding. It uses spacing/md between icon and label, and the label uses label-medium.

## Use it in code

```html
<a class="pallet-link-button" href="/rate-cards/express">
  <span>View rate card</span>
  <span class="pallet-icon" aria-hidden="true">open_in_new</span>
</a>

<button type="button" class="pallet-link-button">Clear filters</button>
```

## Related

- Add carrier

  [Button](https://pallet.mayankjaindesign.com/components/button.html)

  Use button when the action is the main one in its area.
