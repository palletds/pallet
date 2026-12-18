# KPI card

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/kpi-card.html

A KPI card shows one key number at the top of a page, such as how many pincodes a site delivers to.

## When to use

### Key numbers for a page

- Use KPI cards for the few numbers people check first on a page, such as coverage on Serviceability.
- Keep to four cards or fewer in a row, so each number stands out.

## Anatomy

1. The icon item shows what the number is about. Its colour can match the number's meaning, such as warning.
2. The label says what is counted.
3. The value is the number, in h5.
4. The description gives context, such as a change since last week.

## Variants and properties

### Icon types

| Property | What it does | In code |
| --- | --- | --- |
| Icon item type | The icon item can be info, default, success, warning or error. | Add `pallet-icon-item--default`, `--success`, `--warning` or `--error` to the icon item. Info needs no modifier. |
| Swap icon | This changes the icon in the icon item. | Change the icon name inside the icon item. |
| Show key | This shows the label above the number. | Use `.pallet-key-value__label`. |
| Show value | This shows the number. | Use `.pallet-key-value__value`. |
| Show description | This shows the line of context under the number. | Use `.pallet-key-value__meta`, or leave it out. |

## Content

### Label and description

- Write the label as what is counted, in sentence case.
- Format the number for the person's locale.
- Use the description for context that helps people act, such as the change since last week.

### Long labels

- A label never wraps onto a second line. When it is too long for the card, it cuts off with an ellipsis, and the full label shows in a tooltip.
- Avoid long labels, so they never need to cut off. Aim for three or four words, such as Prepaid orders only.

## Tokens

| Part | Fill | Border | Text |
| --- | --- | --- | --- |
| card | surface/default `--pallet-surface-default` | border/default `--pallet-border-default` | None |
| label | None | None | text/body, label-regular |
| value | None | None | text/default, h5 |
| description | None | None | text/placeholder, body-small |

The card has spacing/2xl padding, radius/lg corners and spacing/md between the icon and the text.

## Use it in code

```html
<div class="pallet-kpi-card">
  <span class="pallet-icon-item pallet-icon-item--warning"><span class="pallet-icon" aria-hidden="true">warning</span></span>
  <div class="pallet-key-value">
    <span class="pallet-key-value__label">Prepaid orders only</span>
    <span class="pallet-key-value__value">1,252</span>
    <span class="pallet-key-value__meta">42 more than last week</span>
  </div>
</div>
```

## Related

- Orders today1,240

  [Key value](https://pallet.mayankjaindesign.com/components/key-value.html)

  Use key value for a label and value without a card.
- [Icon item](https://pallet.mayankjaindesign.com/components/icon-item.html)

  Use an icon item for the icon in a KPI card.
