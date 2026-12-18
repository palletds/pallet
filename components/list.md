# List

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/list.html

A list shows a few simple items in order, such as the steps to set up an account.

## When to use

### A few simple items

- Use a list for simple data that people only read, or pick one item from.
- When the data is large, or items have items inside them, use a table instead.

## Variants and properties

### Marker types

| Property | What it does | In code |
| --- | --- | --- |
| Marker type | The marker can be unfilled, with the step number, or filled, with a check for a step that is done. | Add `is-done` to the `.pallet-list__item`. |
| Show header and Show description | These show the item's title and the line under it. | Use `.pallet-list__title` and `.pallet-list__desc`. |

## Accessibility

Build it with
:   Use an ordered list when the order matters, such as steps.

Done steps
:   Say that a step is done in text too, such as a hidden ", done" after the title, because the check is only an icon.

## Tokens

| Part | Fill | Border | Text |
| --- | --- | --- | --- |
| marker | surface/default `--pallet-surface-default` | border/default `--pallet-border-default` | text/default, label-semibold |
| marker done | surface/action `--pallet-surface-action` | border/action `--pallet-border-action` | icons/on-action `--pallet-icons-on-action` |
| title | None | None | text/default, label-semibold |
| description | None | None | text/body, label-regular |

Each item has spacing/sm padding and spacing/sm between the 40px marker and the text.

## Use it in code

```html
<ol class="pallet-list">
  <li class="pallet-list__item is-done">
    <span class="pallet-list__marker" aria-hidden="true"><span class="pallet-icon">done</span></span>
    <div><div class="pallet-list__title">Create your account<span class="pallet-visually-hidden">, done</span></div><div class="pallet-list__desc">Your work email and a password.</div></div>
  </li>
  <li class="pallet-list__item">
    <span class="pallet-list__marker" aria-hidden="true">2</span>
    <div><div class="pallet-list__title">Add your first site</div><div class="pallet-list__desc">Where your orders ship from.</div></div>
  </li>
</ol>
```

## Related

- Many records

  [Table](https://pallet.mayankjaindesign.com/components/table.html)

  Use a table for large or nested data.
