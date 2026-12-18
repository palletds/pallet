# Progress bar

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/progress-bar.html

A progress bar shows how much of something is used or done, such as a site's capacity for the day.

## When to use

### How much is used

- Use a progress bar to show an amount against a limit, such as orders against a site's daily capacity.
- Always give it a label. When the label isn't shown, add it with `aria-label`.

## Variants and properties

### Types

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be default, warning, success or error. | Add `pallet-progress--warning`, `--success` or `--error`. |
| Show label and Label | These show the label above the bar and set its text. | Put the label in the first span of `.pallet-progress__row`. |
| Show % and Percent indicator | These show the percentage on the right. | Put the number in the `<b>` of `.pallet-progress__row`. |
| Progress | Progress sets how full the bar is, in steps of 10% in Figma. | Set the width of `.pallet-progress__bar` and `aria-valuenow`. |

## Accessibility

Build it with
:   Give the track `role="progressbar"` with `aria-valuenow`, `aria-valuemin` and `aria-valuemax`.

Label
:   Every bar has an `aria-label`, even when the label isn't shown, so screen readers say what it measures.

## Tokens

| Part and type | Fill | Text |
| --- | --- | --- |
| track | surface/selected-strong `--pallet-surface-selected-strong` | None |
| bar default | surface/action `--pallet-surface-action` | None |
| bar warning | surface/warning `--pallet-surface-warning` | None |
| bar success | surface/success `--pallet-surface-success` | None |
| bar error | surface/error `--pallet-surface-error` | None |
| label | None | text/body, label-medium |
| percentage | None | text/default, label-semibold |

The bar is 8px tall with radius/full ends, spacing/sm below the label.

## Use it in code

```html
<div class="pallet-progress pallet-progress--warning">
  <div class="pallet-progress__row"><span>Capacity used</span><b>88%</b></div>
  <div class="pallet-progress__track" role="progressbar" aria-valuenow="88" aria-valuemin="0" aria-valuemax="100" aria-label="Capacity used">
    <div class="pallet-progress__bar" style="width: 88%"></div>
  </div>
</div>
```

## Related

- 1. Details
  2. Address

  [Stepper](https://pallet.mayankjaindesign.com/components/stepper.html)

  Use a stepper to show progress through the steps of a task.
