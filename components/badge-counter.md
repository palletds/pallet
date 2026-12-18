# Badge counter

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/badge-counter.html

A badge counter shows how many items there are, such as the carriers in a tab.

## When to use

### Counts next to a label

- Use a badge counter for a number only, never for a state. For a state, use a status badge.
- Always put it next to the label or item it counts, such as a tab.
- When counters sit side by side without a label, add a tooltip that says what each one counts.

## Variants and properties

### Types and states

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be number or dot. | Add `pallet-badge-counter--dot` and an `aria-label` for a dot. |
| State | State can be muted, info, success, warning or error. | Add `pallet-badge-counter--info`, `--success`, `--warning` or `--error`. Muted needs no modifier. |
| Number | The number inside the counter. | Put the number inside the span. |

## Content

### Numbers in the person's locale

- Format numbers for the person's locale, such as 1,00,000 for people in India and 100,000 elsewhere.
- In code, `Intl.NumberFormat` or `toLocaleString()` does this for you.

## Accessibility

Screen reader
:   A counter is read with its label, such as "Need attention, 3". Add a word to the label when the number alone isn't clear.

Dot
:   A dot has no text, so give it an `aria-label` such as New.

## Tokens

| State | Fill | Text |
| --- | --- | --- |
| muted | surface/muted `--pallet-surface-muted` | text/default `--pallet-text-default` |
| info | surface/action `--pallet-surface-action` | text/on-action `--pallet-text-on-action` |
| success | surface/success `--pallet-surface-success` | text/on-action `--pallet-text-on-action` |
| warning | surface/warning `--pallet-surface-warning` | text/on-action `--pallet-text-on-action` |
| error | surface/error `--pallet-surface-error` | text/on-action `--pallet-text-on-action` |

The counter is 20px tall in body-small, at least 20px wide. Muted counters have radius/md corners and the coloured ones radius/lg. The dot is 12px across with radius/full.

## Use it in code

```html
<span class="pallet-badge-counter">8</span>
<span class="pallet-badge-counter pallet-badge-counter--error">3</span>
<span class="pallet-badge-counter pallet-badge-counter--info pallet-badge-counter--dot" aria-label="New"></span>
```

## Related

- Covered

  [Status badge](https://pallet.mayankjaindesign.com/components/status-badge.html)

  Use a status badge to show a state.
- All8

  [Tabs](https://pallet.mayankjaindesign.com/components/tabs.html)

  Use a badge counter in a tab to show how many items it holds.
