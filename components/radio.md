# Radio

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/radio.html

A radio button lets people pick exactly one option from a short list, such as the service type for an order.

## When to use

### One choice from a few

- Use radio buttons when people pick one option from four or fewer.
- For five or more options, use a dropdown.

### Always one chosen

- Always choose one option to start with, usually the one most people pick.
- When people may need to leave the choice empty, add a None option and put it first.
- Once a radio is chosen, people can't clear it. A None option gives them a way back.

## Anatomy

1. The group label names the choice. It sits above the options in sentence case.
2. The circle is 14px across. The chosen option has a blue ring and a 6px blue dot.
3. The option label sits to the right of the circle, spacing/sm away. Clicking the label picks the option too.
4. The hint sits under the group, as in an input field. An error message goes above it when there is one.

## States

### Radio states

Each radio can be checked or unchecked, with default, hover, focus and disabled states.

## Variants and properties

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be checked or unchecked. | Use `checked` on one input in the group. |
| State | State can be default, hover, focus or disabled. | Hover and focus come from the browser. Add `disabled` to the input for the disabled state. |
| Label | radio-label pairs the circle with a label in label-regular. | Wrap the input and a `<span>` in `<label class="pallet-radio">`. |
| Description | A second line under the label explains the option. | Use `.pallet-radio__text` with `.pallet-radio__title` and `.pallet-radio__desc`. |

## Layout

### In a row

- Put a group's options in a row by default, spacing/2xl apart.
- When a row runs out of space, the options wrap onto the next line.

### Stacked in a compact layout

- Stack the options vertically when the layout is compact, such as in a drawer, a narrow column or on a phone.
- Add `pallet-choice-group--vertical` to stack them, spacing/md apart.

### With a description

- Add a description when the label alone doesn't explain the difference between options.
- Options with descriptions always stack vertically, so each description stays next to its label.

## Content

### Labels

- Keep option labels short and alike, so people can compare them at a glance.
- List options in an order that means something, such as smallest to largest. Otherwise use alphabetical order.
- Write the group label in sentence case.

## Accessibility

Keyboard
:   Press `Tab` to reach the group. Focus lands on the chosen option, and the arrow keys move to the next option and choose it.

Screen reader
:   People hear the group label, the option, its state and its position, such as "Service type, Surface, radio button, checked, 1 of 3".

Build it with
:   Give every input in a group the same `name`, and wrap the group in `<fieldset>` with a `<legend>`. Put each input inside its `<label>`, so clicking the text picks the option.

## Tokens

| Part and state | Fill | Border | Dot and text |
| --- | --- | --- | --- |
| circle | surface/default `--pallet-surface-default` | border/default `--pallet-border-default` | None |
| circle hover | surface/default `--pallet-surface-default` | border/strong `--pallet-border-strong` | None |
| circle checked | surface/default `--pallet-surface-default` | border/action `--pallet-border-action` | surface/action dot |
| circle checked hover | surface/default `--pallet-surface-default` | border/action-hover `--pallet-border-action-hover` | surface/action-hover dot |
| circle focus | Same as the state | border/focus ring, at border-weight/md | Same as the state |
| circle disabled | surface/disabled `--pallet-surface-disabled` | border/default `--pallet-border-default` | icons/disabled dot |
| option label | None | None | text/default, or text/disabled |
| description | None | None | text/body `--pallet-text-body` |

Option labels use label-regular, and the title above a description uses label-semibold. The circle sits spacing/sm from its label.

## Use it in code

```html
<fieldset class="pallet-choice-group" role="radiogroup">
  <legend class="pallet-label">Service type</legend>
  <div class="pallet-choice-group__options">
    <label class="pallet-radio"><input type="radio" name="service" value="surface" checked><span>Surface</span></label>
    <label class="pallet-radio"><input type="radio" name="service" value="express"><span>Express</span></label>
    <label class="pallet-radio"><input type="radio" name="service" value="same-day"><span>Same day</span></label>
  </div>
</fieldset>
```

## Related

- Blue DartDelhivery

  [Checkbox](https://pallet.mayankjaindesign.com/components/checkbox.html)

  Use checkboxes when people can pick more than one option.
- Bhiwandi FC-2Gurugram FC-1Hosur FC-3Kolkata FC-4Sriperumbudur FC

  [Dropdown](https://pallet.mayankjaindesign.com/components/dropdown.html)

  Use a dropdown when there are five or more options.
- GridTable

  [Button group](https://pallet.mayankjaindesign.com/components/button-group.html)

  Use a button group to switch between views of the same content.
