# Breadcrumb

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/breadcrumb.html

A breadcrumb shows where a page sits in Waybill, from the section down to the page people are on.

## When to use

### A page inside a section

- Use a breadcrumb when a page sits more than one level below a main section, such as a single site inside Warehouses.
- Leave it out on the main section pages, where the side nav already shows where people are.
- A breadcrumb never replaces the side nav. It sits alongside it.

## Anatomy

1. Each level above the page is a link.
2. A slash separates the levels, spacing/md on each side.
3. The current page comes last, in label-semibold. It isn't a link.

## States

### Breadcrumb states

- Links have default, hover and focus states. On hover the link turns from text/body to text/default.
- The current page always uses text/default in label-semibold.

## Variants and properties

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be unselected (a link) or selected (the current page). | Use a link for each level, and a `<span aria-current="page">` for the last one. |
| Show separator | This shows or hides the slash after an item. | The slash is added by CSS before every item but the first. |

## Accessibility

Build it with
:   Wrap the list in `<nav aria-label="Breadcrumb">` and use an ordered list. The slashes come from CSS, so screen readers skip them.

Current page
:   Mark the last item with `aria-current="page"`.

## Tokens

| Part and state | Text | Font |
| --- | --- | --- |
| link | text/body `--pallet-text-body` | label-regular |
| link hover | text/default `--pallet-text-default` | label-regular |
| link focus | border/focus ring, at border-weight/md | label-regular |
| current page | text/default `--pallet-text-default` | label-semibold |
| separator | text/body `--pallet-text-body` | label-regular |

## Use it in code

```html
<nav aria-label="Breadcrumb">
  <ol class="pallet-breadcrumb">
    <li><a href="/warehouses">Warehouses</a></li>
    <li><a href="/warehouses/sites">Sites</a></li>
    <li><span aria-current="page">Gurugram FC-1</span></li>
  </ol>
</nav>
```

## Related

- [Header](https://pallet.mayankjaindesign.com/components/header.html)

  Use the header to hold the breadcrumb and app-wide tools.
- [View rate card](#)

  [Link button](https://pallet.mayankjaindesign.com/components/link-button.html)

  Use link button for a single link to another page.
