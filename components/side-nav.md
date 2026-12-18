# Side nav

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/side-nav.html

The side nav lists the main sections of Waybill and shows which one people are in. It runs down the left of every page.

## When to use

### Main sections

- Use a side nav when a product has more than five sections, or when people switch between sections often.
- Waybill has six sections, and people move between Carriers and Serviceability many times a day, so it uses a side nav.
- Show the side nav on every page, so people always know where they are.

## Anatomy

1. The logo shows the Waybill mark, the product name and the account. The arrow opens a menu to switch accounts. The logo has its own guide.
2. Nav items link to the main sections. The section people are in has a light blue background and blue text.
3. Settings and help sit at the bottom, apart from the main sections.
4. The avatar shows who is signed in and their role.

## States

### Nav item states

Each nav item has default, hover and focus states, and can be selected or not.

## Variants and properties

### Expanded and compact

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be expanded or compact. Compact shows only icons, with a menu button at the top that opens the full nav. Use it on tablets. | Add `pallet-side-nav--compact`. Each label stays in the page for screen readers. |
| Nav item type and state | Each nav item can be selected or unselected, with default, hover and focus states. | Add `aria-current="page"` to the link for the section people are in. |
| Nav item icon | Swap icon changes the icon. Show icon hides it. | Put a `.pallet-icon` span before the label. |
| Logo | Show Waybill text, Show sub account and Show chevron turn the parts of the logo on or off. | Use `.pallet-workspace` with the mark, name and account. The logo guide has the full markup, with the account menu. |

## Accessibility

Build it with
:   Wrap the side nav in `<nav aria-label="Main">`, with each section as a link in a list.

Current section
:   Add `aria-current="page"` to the link for the section people are in, so screen readers say "current page".

Keyboard
:   Press `Tab` to move through the nav items and `Enter` to open one.

Compact
:   Icons in the compact nav keep their labels for screen readers, and show them as tooltips.

## Tokens

| Part and state | Fill | Border | Text and icon |
| --- | --- | --- | --- |
| side nav | surface/default `--pallet-surface-default` | border/default on the right | None |
| nav item | surface/default `--pallet-surface-default` | None | text/default and icons/default |
| nav item hover | surface/hover-subtle `--pallet-surface-hover-subtle` | None | text/default and icons/default |
| nav item selected | surface/selected-strong `--pallet-surface-selected-strong` | None | text/action and icons/action |
| nav item selected hover | surface/selected-strong `--pallet-surface-selected-strong` | None | text/action-hover and icons/action-hover |
| nav item focus | Same as the state | border/focus ring, at border-weight/md | Same as the state |
| logo name and account | None | None | text/default and text/body |

The side nav is 250px wide, or 60px when compact, with spacing/xl padding above and below and spacing/md at the sides. Nav items are 36px tall, with spacing/sm padding, radius/lg corners and label-semibold text, spacing/xs apart.

## Fill the page height

- Put the side nav and the main area inside a div with the class `pallet-app-shell`, with the main area in `pallet-app-shell__main`.
- The shell fills the window, and the side nav stays at full window height while the main area scrolls.
- The bottom links, such as Settings, stay at the bottom of the window.
- Don't set a height on the side nav yourself. Change the container around it instead.

```html
<div class="pallet-app-shell">
  <nav class="pallet-side-nav" aria-label="Main">...</nav>
  <div class="pallet-app-shell__main">
    <header class="pallet-header">...</header>
    <main>...</main>
  </div>
</div>
```

## Use it in code

```html
<nav class="pallet-side-nav" aria-label="Main">
  <div class="pallet-workspace">
    <img src="waybill-mark.svg" alt="">
    <div class="pallet-workspace__text">
      <span class="pallet-workspace__name">Waybill</span>
      <span class="pallet-workspace__org">Acme Retail</span>
    </div>
    <span class="pallet-icon" aria-hidden="true">keyboard_arrow_down</span>
  </div>
  <ul class="pallet-side-nav__main">
    <li><a class="pallet-nav-item" href="/home"><span class="pallet-icon" aria-hidden="true">home</span><span>Home</span></a></li>
    <li><a class="pallet-nav-item" href="/carriers" aria-current="page"><span class="pallet-icon" aria-hidden="true">local_shipping</span><span>Carriers</span></a></li>
  </ul>
  <ul class="pallet-side-nav__bottom">
    <li><a class="pallet-nav-item" href="/settings"><span class="pallet-icon" aria-hidden="true">settings</span><span>Settings</span></a></li>
  </ul>
</nav>
```

## Related

- [Logo](https://pallet.mayankjaindesign.com/components/logo.html): Use the logo at the top of the side nav, and to switch accounts.
- [Header](https://pallet.mayankjaindesign.com/components/header.html): Use the header for the breadcrumb and app-wide tools.
- [Tabs](https://pallet.mayankjaindesign.com/components/tabs.html): Use tabs to switch between views inside a page.
