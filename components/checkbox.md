# Checkbox

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/checkbox.html

A checkbox lets people choose any number of options that don't rule each other out, such as the carriers that serve a site.

## When to use

### Several options

- Use checkboxes when people can pick any number of options, including none.
- Gurugram FC-1 can ship with several carriers at once, so each carrier is a checkbox.

### A choice that waits for Save

- Use a checkbox when the choice only takes effect after people confirm, such as with a Save button.
- For a setting that applies the moment people change it, use a switch.

## Anatomy

1. The group label names the set. It sits above the options in sentence case.
2. The box is 14px square with radius/md corners. It shows a check when chosen.
3. The option label sits to the right of the box, spacing/sm away. Clicking the label checks the box too.
4. The hint sits under the group, as in an input field. An error message goes above it when there is one.

## States

### Checkbox states

- Each checkbox can be unchecked, checked or indeterminate, with default, hover, focus and disabled states.
- Indeterminate only appears on a parent checkbox when some of its children are checked.

## Variants and properties

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be checked, unchecked or indeterminate. | Use `checked` on the input. Indeterminate is set from script with `input.indeterminate = true`, or by `checkbox.js` in a checkbox tree. |
| State | State can be default, hover, focus or disabled. | Hover and focus come from the browser. Add `disabled` to the input for the disabled state. |
| Label | checkbox-label pairs the box with a label in label-regular. | Wrap the input and a `<span>` in `<label class="pallet-checkbox">`. |

## Layout

### In a row

- Put a group's options in a row by default, spacing/2xl apart.
- When a row runs out of space, the options wrap onto the next line.

### Stacked in a compact layout

- Stack the options vertically when the layout is compact, such as in a drawer, a narrow column or on a phone.
- Add `pallet-choice-group--vertical` to stack them, spacing/md apart.

### Parent and children

- Use a parent checkbox when people often want every option in a set, such as all carriers.
- Checking the parent checks every child, and unchecking it clears them all.
- When only some children are checked, the parent shows the indeterminate state.
- Indent the children under the parent so they line up with its label.

## Content

### Labels

- Keep option labels short, under three words where you can.
- Write the group label in sentence case. Leave it out only when the surrounding component already names the set, such as a column header in a table.

### Long labels

- Never cut a label off. When a label is too long for the space, it wraps under the first line.
- The box stays lined up with the first line of the label.

### Errors and hints

- A group can show an error and a hint, like an input field.
- The error appears under the options with the filled error icon, and the hint moves below it.
- Say what to do in the error, such as Choose at least one carrier.

## Accessibility

Build it with
:   Put each input inside its `<label>`, so clicking the text checks the box. Wrap a group in `<fieldset>` with a `<legend>` for the group label.

Screen reader
:   People hear the group label, then each option with its state, such as "Carriers, group. Blue Dart, checkbox, checked".

Indeterminate
:   A parent in the indeterminate state is read as "mixed". `checkbox.js` sets this state for you.

Errors and hints
:   Link the error and the hint to the fieldset with `aria-describedby`, so they are read with the group label.

## Tokens

| Part and state | Fill | Border | Check and text |
| --- | --- | --- | --- |
| box | surface/default `--pallet-surface-default` | border/default `--pallet-border-default` | None |
| box hover | surface/default `--pallet-surface-default` | border/strong `--pallet-border-strong` | None |
| box checked or indeterminate | surface/action `--pallet-surface-action` | border/action `--pallet-border-action` | icons/on-action `--pallet-icons-on-action` |
| box checked hover | surface/action-hover `--pallet-surface-action-hover` | border/action-hover `--pallet-border-action-hover` | icons/on-action `--pallet-icons-on-action` |
| box focus | Same as the state | border/focus ring, at border-weight/md | Same as the state |
| box disabled | surface/disabled `--pallet-surface-disabled` | border/default `--pallet-border-default` | icons/disabled `--pallet-icons-disabled` |
| option label | None | None | text/default, or text/disabled |
| group label | None | None | text/default `--pallet-text-default` |

Option labels use label-regular. The box has radius/md corners and sits spacing/sm from its label.

## Use it in code

Add `checkbox.js` once per page if you use a parent checkbox. Plain checkboxes need only the CSS.

```html
<script src="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.1/dist/checkbox.js" defer></script>

<fieldset class="pallet-choice-group" aria-describedby="carriers-hint">
  <legend class="pallet-label">Carriers</legend>
  <div class="pallet-choice-group__options">
    <label class="pallet-checkbox"><input type="checkbox" name="carrier" value="bluedart" checked><span>Blue Dart</span></label>
    <label class="pallet-checkbox"><input type="checkbox" name="carrier" value="delhivery"><span>Delhivery</span></label>
  </div>
  <p class="pallet-input-field__hint" id="carriers-hint">Orders go to the cheapest carrier you choose.</p>
</fieldset>

<div class="pallet-checkbox-tree">
  <label class="pallet-checkbox"><input type="checkbox"><span>All carriers</span></label>
  <div class="pallet-checkbox-tree__children">
    <label class="pallet-checkbox"><input type="checkbox" checked><span>Blue Dart</span></label>
    <label class="pallet-checkbox"><input type="checkbox"><span>Delhivery</span></label>
  </div>
</div>
```

## Related

- SurfaceExpress

  [Radio](https://pallet.mayankjaindesign.com/components/radio.html)

  Use radio buttons when people pick exactly one option.
- Accept new orders

  [Switch](https://pallet.mayankjaindesign.com/components/switch.html)

  Use a switch for a setting that applies straight away.
- Choose carriersBhiwandi FC-2Gurugram FC-1Hosur FC-3Kolkata FC-4Sriperumbudur FC

  [Dropdown](https://pallet.mayankjaindesign.com/components/dropdown.html)

  Use a multiselect dropdown when the list of options is long.
