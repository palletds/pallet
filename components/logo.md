# Logo

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/logo.html

The logo shows the product mark, the product name and the account people are working in. It sits at the top of the side nav and on sign-in pages.

## When to use

### At the top of the side nav

- Use the logo at the top of the side nav, with the account under the product name.
- When people belong to more than one account, make the logo a button that opens the account menu. Try it here.
- When people have only one account, show the logo without the arrow, because there is nothing to switch to.

### On sign-in pages

- Use the logo with the product name only on sign-in and create account pages, before anyone has picked an account.

## Anatomy

1. The mark is the product's symbol. It is 36px and always shows.
2. The product name says which product people are in.
3. The account says which business people are working for, such as Acme Retail.
4. The arrow shows that the logo opens the account menu.

## States

### Closed and open

- Closed is the default.
- Open shows the account menu 4px under the logo, at the same width.
- The logo also has hover and focus states from the browser, like any button.

## Variants and properties

### What the logo shows

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type is close or open. Open shows the account menu under the logo. | Set `aria-expanded` on the button. `menu.js` does this when people click it. |
| Show Waybill text | This shows or hides the product name. | Add or remove `.pallet-workspace__name`. |
| Show sub account and Sub account name | These show the account and set its name. | Add `.pallet-workspace__org` with the account name. |
| Show chevron | This shows the arrow when the logo opens a menu. | Add a `keyboard_arrow_down` icon after the text. |
| Swap icon | This swaps the mark for your product's own. | Change the `img` inside `.pallet-workspace`. |

- Use the mark only where space is tight, such as the compact side nav on tablets.
- Keep the mark the same size in every variant, so the logo doesn't jump when the text is hidden.

## Content

### The account menu

- List the accounts first. The account people are in shows in blue.
- Put Account settings and Sign out after a divider, with Sign out last.
- Show each account by the name people know it by, such as Acme Wholesale, not by an ID.

## Accessibility

Build it with
:   When the logo opens a menu, make it a `<button>` with `aria-haspopup="menu"` and `aria-controls` set to the menu's id. Otherwise use a `<div>`.

Accounts
:   Give each account `role="menuitemradio"` and mark the current one with `aria-checked="true"`, so screen readers say which account is chosen.

Keyboard
:   Press `Enter` or `Space` to open the menu, the arrow keys to move through it, and Escape to close it. `menu.js` handles this.

Mark
:   Give the mark `alt=""` when the product name is shown next to it. When the mark is alone, set its `alt` to the product name.

## Tokens

| Part | Text and icon | Font |
| --- | --- | --- |
| product name | text/default `--pallet-text-default` | label-semibold |
| account | text/body `--pallet-text-body` | label-regular |
| arrow | icons/default `--pallet-icons-default` | None |
| focus ring | border/focus at border-weight/md | None |

The mark is 36px, with spacing/md between the mark, the text and the arrow. The menu opens spacing/xs under the logo.

## Use it in code

Add `menu.js` once per page when the logo opens a menu.

```html
<script src="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.3/dist/menu.js" defer></script>

<div class="pallet-workspace-menu">
  <button type="button" class="pallet-workspace" aria-haspopup="menu" aria-expanded="false" aria-controls="account-menu">
    <img src="logo-mark.svg" alt="">
    <span class="pallet-workspace__text">
      <span class="pallet-workspace__name">Waybill</span>
      <span class="pallet-workspace__org" data-menu-value>Acme Retail</span>
    </span>
    <span class="pallet-icon" aria-hidden="true">keyboard_arrow_down</span>
  </button>
  <ul class="pallet-menu" id="account-menu" role="menu" aria-label="Accounts" hidden>
    <li class="pallet-menu__item" role="menuitemradio" aria-checked="true" tabindex="-1">Acme Retail</li>
    <li class="pallet-menu__item" role="menuitemradio" aria-checked="false" tabindex="-1">Acme Wholesale</li>
    <li class="pallet-menu__divider" role="separator"></li>
    <li class="pallet-menu__item" role="menuitem" tabindex="-1">Account settings</li>
    <li class="pallet-menu__item" role="menuitem" tabindex="-1">Sign out</li>
  </ul>
</div>
```

When people pick an account, `menu.js` marks it as the chosen account and copies its name into the element marked `data-menu-value`.

## Related

- [Side nav](https://pallet.mayankjaindesign.com/components/side-nav.html): Use the side nav, which holds the logo at the top.
- [Dropdown](https://pallet.mayankjaindesign.com/components/dropdown.html): Use the dropdown guide for the rules every Pallet menu follows.
- [Avatar](https://pallet.mayankjaindesign.com/components/avatar.html): Use an avatar to show the person who is signed in, at the bottom of the side nav.
