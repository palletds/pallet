# Header

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/header.html

The header runs across the top of every page. It shows where people are and holds the tools they can use from anywhere in Waybill.

## When to use

### App-wide tools

- Put only app-wide tools in the header, such as search, notifications, help and the account menu.
- Keep actions for the page, such as Add carrier, in the page heading instead.
- In Pallet, the breadcrumb sits in the header, on the left.

## Anatomy

1. The breadcrumb shows where people are. It fills the space on the left.
2. Ask assistant is an outlined button that opens the assistant from any page.
3. Notifications is an outlined button icon. More app-wide tools sit next to it.

## Variants and properties

### Desktop and mobile

| Property | What it does | In code |
| --- | --- | --- |
| Device | Device can be desktop, tablet or mobile. Tablet adds the avatar on the right, and mobile shortens the breadcrumb and uses button icons only. | Change what sits in `.pallet-header` at each breakpoint. |

## Accessibility

Build it with
:   Use a `<header>` element, with the breadcrumb in its own `<nav aria-label="Breadcrumb">`.

Icon buttons
:   Give every button icon in the header an `aria-label`, such as Notifications.

## Tokens

| Part | Fill | Border | Text and icon |
| --- | --- | --- | --- |
| header | surface/default `--pallet-surface-default` | border/default at the bottom | None |

The header has spacing/md padding above and below and spacing/2xl at the sides, with spacing/lg between its parts. Buttons inside it are outlined.

## Use it in code

```html
<header class="pallet-header">
  <nav aria-label="Breadcrumb">
    <ol class="pallet-breadcrumb">
      <li><a href="/warehouses">Warehouses</a></li>
      <li><span aria-current="page">Gurugram FC-1</span></li>
    </ol>
  </nav>
  <button type="button" class="pallet-button pallet-button--outlined"><span class="pallet-icon" aria-hidden="true">try</span><span>Ask assistant</span></button>
  <button type="button" class="pallet-button-icon pallet-button-icon--outlined" aria-label="Notifications"><span class="pallet-icon" aria-hidden="true">notifications</span></button>
</header>
```

## Related

- 1. [Warehouses](#)
  2. Sites

  [Breadcrumb](https://pallet.mayankjaindesign.com/components/breadcrumb.html)

  Use the breadcrumb inside the header to show where people are.
- [Carriers](#)

  [Side nav](https://pallet.mayankjaindesign.com/components/side-nav.html)

  Use the side nav to move between the main sections.
