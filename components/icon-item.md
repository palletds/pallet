# Icon item

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/icon-item.html

An icon item is an icon in a coloured circle. It marks what a KPI card or an empty state is about.

## Variants and properties

### Types and sizes

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be info, default, success, warning or error. | Add `pallet-icon-item--default`, `--success`, `--warning` or `--error`. Info needs no modifier. |
| Size | Size can be small (40px) or medium (60px). | Add `pallet-icon-item--md` for medium. |
| Swap icon | This changes the icon. | Change the icon name inside the span. |

## Tokens

| Type | Fill | Icon |
| --- | --- | --- |
| info | surface/selected-strong `--pallet-surface-selected-strong` | icons/action `--pallet-icons-action` |
| default | surface/hover-strong `--pallet-surface-hover-strong` | icons/default `--pallet-icons-default` |
| success | surface/success-subtle `--pallet-surface-success-subtle` | icons/success `--pallet-icons-success` |
| warning | surface/warning-subtle `--pallet-surface-warning-subtle` | icons/warning `--pallet-icons-warning` |
| error | surface/error-subtle `--pallet-surface-error-subtle` | icons/error `--pallet-icons-error` |

The small size is 40px with a 24px icon, and the medium size is 60px with a 40px icon. Both have radius/full.

## Use it in code

```html
<span class="pallet-icon-item pallet-icon-item--success"><span class="pallet-icon" aria-hidden="true">check_circle</span></span>
```

## Related

- 19,840 pincodes

  [KPI card](https://pallet.mayankjaindesign.com/components/kpi-card.html)

  Use an icon item in a KPI card.
