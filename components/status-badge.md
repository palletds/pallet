# Status badge

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/status-badge.html

A status badge shows the state of a record, such as whether a pincode is covered, in a word or two.

## When to use

### States that need action

- Use a status badge for a state that changes what people do next, or how soon they act.
- For a label that only describes something, such as a city or a service type, use plain text instead.

## Colour and meaning

### One meaning per colour

| Badge | Meaning |
| --- | --- |
| Covered | All good |
| Prepaid only | Works, with a limit |
| Not covered | Blocked, needs action |
| Paused | Inactive |

- Give each colour one meaning, and keep it the same everywhere in Waybill.
- Always pair the colour with text that says the state, so colour is never the only signal.

## Variants and properties

### Sizes

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be neutral, success, warning or error. | Add `pallet-status-badge--success`, `--warning` or `--error`. Neutral needs no modifier. |
| Size | Size can be comfortable or compact. | Add `pallet-status-badge--comfortable` for the larger size. Compact is the default. |
| Badge text | The text inside the badge. | Put the text inside the span. |

## Content

### Writing the text

- Write badge text in sentence case, never in capitals.
- Keep it to one to three words, such as Prepaid only.

## Accessibility

Colour
:   Every badge has text, so people who can't tell the colours apart still read the state.

Screen reader
:   A badge is plain text. In a table, its column header names what the state is about, such as Coverage.

## Tokens

| Type | Fill | Text |
| --- | --- | --- |
| neutral | surface/hover-strong `--pallet-surface-hover-strong` | text/default `--pallet-text-default` |
| success | surface/success-subtle `--pallet-surface-success-subtle` | text/success-strong `--pallet-text-success-strong` |
| warning | surface/warning-subtle `--pallet-surface-warning-subtle` | text/warning-strong `--pallet-text-warning-strong` |
| error | surface/error-subtle `--pallet-surface-error-subtle` | text/error-strong `--pallet-text-error-strong` |

Compact badges use body-small, spacing/xs padding at the sides and radius/md corners. Comfortable badges use label-medium, spacing/xs padding above and below, spacing/sm at the sides and radius/lg corners.

## Use it in code

```html
<span class="pallet-status-badge pallet-status-badge--success">Covered</span>
<span class="pallet-status-badge pallet-status-badge--warning pallet-status-badge--comfortable">Prepaid only</span>
```

## Related

- Active5

  [Badge counter](https://pallet.mayankjaindesign.com/components/badge-counter.html)

  Use a badge counter to show how many items there are.
