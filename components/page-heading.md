# Page heading

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/page-heading.html

The page heading is the title at the top of a page, with a short line under it that says what the page is for.

## When to use

### Every page

- Start every page with a page heading.
- Write a short title that says what people will find, such as Serviceability.
- Use the line under it to say what the page helps people do.

## Content

### Long titles wrap

When a title is too long for the space, it wraps onto the next line. It never cuts off.

## Accessibility

Heading level
:   Use the page's only `<h1>` for the title.

Focus on load
:   When a page loads, move focus to the title, so screen reader users start there. Give the h1 `tabindex="-1"` and call `focus()` on it.

## Tokens

| Part | Text |
| --- | --- |
| title | text/default, h3 |
| description | text/body, body |

The title and description are spacing/xs apart.

## Use it in code

```html
<div class="pallet-page-heading">
  <h1 tabindex="-1">Serviceability</h1>
  <p>Which carriers deliver to each pincode, and how fast, from the site you pick.</p>
</div>
<script>document.querySelector(".pallet-page-heading h1").focus();</script>
```

## Related

- Warehouses / Sites

  [Breadcrumb](https://pallet.mayankjaindesign.com/components/breadcrumb.html)

  Use the breadcrumb in the header to show where the page sits.
