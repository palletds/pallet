# Stepper

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/stepper.html

A stepper shows the steps of a longer task and where people are in it, such as adding a new site.

## When to use

### A task in a fixed order

- Use a stepper for a task of three or more steps that always run in the same order.
- Leave it out when the steps change based on people's answers, because the count would be wrong.

## States

### Step states

- A step can be done, current, not started, in error or disabled.
- Done and current steps have a blue bar. The current step's label is in label-semibold.
- An error step has a red bar and red label. Use it when a step people already passed has a problem to fix.
- A disabled step has a grey bar and label. Use it for a step that doesn't apply, such as Carriers for a site that isn't live yet.

## Variants and properties

### With and without headings

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be default (not started), active (current), filled (done), error or disabled. | Add `aria-current="step"` to the current step, and `is-done`, `is-error` or `is-disabled` to the others. |
| Show heading | This shows or hides the step label under the bar. | Leave out the text only when the step names are shown elsewhere. |

## Accessibility

Build it with
:   Use an ordered list with an `aria-label` that names the task, such as Add a site.

Current step
:   Mark the current step with `aria-current="step"`, and say which step people are on in text too, such as Step 2 of 4.

Errors
:   Colour alone doesn't explain an error. Say what went wrong in the step's form, and add it to the step label for screen readers, such as Address, has an error.

## Tokens

| Part and state | Bar | Label |
| --- | --- | --- |
| not started | border/default `--pallet-border-default` | text/body, label-regular |
| current | surface/action `--pallet-surface-action` | text/default, label-semibold |
| done | surface/action `--pallet-surface-action` | text/default, label-regular |
| error | surface/error `--pallet-surface-error` | text/error, label-regular |
| disabled | surface/disabled `--pallet-surface-disabled` | text/disabled, label-regular |

Each bar is 8px tall with radius/full ends. Steps are spacing/md apart, with spacing/sm between the bar and the label.

## Use it in code

```html
<ol class="pallet-stepper" aria-label="Add a site">
  <li class="is-done">Details</li>
  <li aria-current="step">Address</li>
  <li>Hours and capacity</li>
  <li>Carriers</li>
</ol>
```

## Related

- DetailsActivity

  [Tabs](https://pallet.mayankjaindesign.com/components/tabs.html)

  Use tabs when people can move between views in any order.
