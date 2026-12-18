# Key value

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/key-value.html

Key value shows a label with its value, such as orders today, with an optional line of context.

## When to use

### Facts with a label

- Use key value for single facts that people read at a glance, such as on a site card.
- For many values in rows, use a table.

## Variants and properties

### With and without description

| Property | What it does | In code |
| --- | --- | --- |
| Show key | This shows the label above the value. | Use `.pallet-key-value__label`. |
| Show value | This shows the value. | Use `.pallet-key-value__value`. |
| Show description | This shows a line of context under the value. | Use `.pallet-key-value__meta`. |

## Tokens

| Part | Text |
| --- | --- |
| key | text/body, label-regular |
| value | text/default, h5 |
| description | text/placeholder, body-small |

The parts are spacing/xs apart.

## Use it in code

```html
<div class="pallet-key-value">
  <span class="pallet-key-value__label">Orders today</span>
  <span class="pallet-key-value__value">1,240</span>
  <span class="pallet-key-value__meta">Up 8% on Monday</span>
</div>
```

## Related

- 19,840 pincodes

  [KPI card](https://pallet.mayankjaindesign.com/components/kpi-card.html)

  Use a KPI card to give a key number more weight.
