# Input field

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/input-field.html

An input field lets people type a short value, such as a site name, a work email or a pincode. It is a label, a field and the text under it, built to be used together.

## When to use

### Single-line values

Use an input field for values that fit on one line, such as a site name, a work email, a pincode or a site code.

### A field on its own

In a toolbar, a search box or a filter can be a field without a label, like the search on the Waybill Carriers screen. It still needs a name for screen readers, so set one with `aria-label`, such as Search carriers. Everywhere else, use the full input field.

### When to use something else

Use a text area for values longer than one line, and a dropdown when people pick from a list you already know.

## Anatomy

1. The label names the value. Its words come from Label text, and the required type adds a red asterisk before it.
2. The help icon is optional and sits after the label. Show icon turns it on.
3. The field is the box people type in. It is at least 40px tall and can have an icon on either side.
4. The placeholder text shows an example while the field is empty. It comes from Placeholder text on the field.
5. The error message sits right under the field, with the filled error icon. Show error turns it on, and Error message sets its words.
6. The hint text sits under the error message, or right under the field when there is no error. Show Hint text turns it on.

## States

### Field states

A field can be unfilled, filled or in error, and each of these has default, hover, active, focus and disabled states. Active has a darker border than hover. In a browser, pressing on a field gives it focus at the same moment, so people see the blue focus border and not the active one.

## Where the menu opens

### A dropdown near the bottom edge

- The menu opens under the field when there is room for all of it.
- When the menu would run past the bottom of the window, or of a box that clips its content such as a table, it opens above the field instead.
- Either way, the menu sits 4px from the field and keeps the same width.
- Try it by opening the dropdown in this example, which sits at the bottom of a short box.

## Variants and properties

### Without a label

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be default, email or password. Email brings up the email keyboard on phones. Password hides the characters and adds a show and hide toggle. | The `type` attribute on the input. |
| Show label | This shows or hides the label. Hide it only for a field on its own, such as a toolbar search. | Leave out the `<label>` and add `aria-label` to the input. |
| Label text | This sets the words of the label. It sits on the label inside the input field, and shows on the input field in Figma. | The text inside the `<label>`. |
| Placeholder text | This sets the example shown in the empty field. It sits on the field inside the input field. When the field type is filled, the same text shows as the typed value. | The `placeholder` attribute on the input, or `value` for a filled field. |
| Show error and Error message | These show the error message and set its text. | Add the `.pallet-input-field__error` paragraph and `aria-invalid="true"` on the input. |
| Show Hint text and Hint text | These show the helper text and set its words. | Add or remove the `.pallet-input-field__hint` paragraph. |
| Field type and state | On the field inside, Type can be unfilled, filled or error, and State can be default, hover, active, focus or disabled. | These come from the input itself. Unfilled and filled follow the value, and error follows `aria-invalid`. |
| Label type | On the label inside, Type can be default or required. Show icon adds the help icon. | Add `pallet-label--required` to the label for the red asterisk. |

Label and Field are parts of the input field in Figma. Use the input field in screens, and use the field on its own only for a toolbar search or filter.

## Content

### Labels

Write labels in sentence case, in two or three words, with no colon at the end. Keep the label visible above the field at all times.

### Required fields

Mark each required field with the red asterisk before its label. In code, also add `aria-required="true"`, so screen readers say the field is required.

### Placeholders

- Every field shows a placeholder with an example value, such as 560034 or name@company.com.
- A search field is the exception. Its placeholder says what people can search by, such as Search by carrier or account ID.
- The placeholder never repeats the label, and it never holds a rule people need, because it disappears as soon as they type. Put rules in the helper text.

### Helper text and errors

- Use helper text to say the rule up front, such as Must be 4 characters.
- Use error text to say what to fix, such as Enter 4 characters, such as GGN1.
- Show the error right under the field, with the error icon and a red border, and move the helper text below it.
- Keep both, because neither one replaces the other. Never show the error only in a tooltip.

### When to show an error

Show an error only after someone has used the field. In a short form of two or three fields, check each field when the person leaves it. In a longer form, check everything when the person clicks the main button, then move focus to the first error. Always keep what they typed.

### Passwords

A password field hides the characters and has a show and hide toggle. Its helper text lists every rule before people start typing.

## Accessibility

### Error with helper text

This field has an error, so its border is red and the error message sits above the helper text.

Label
:   Connect the label to the input with `for` and `id`. Clicking the label then moves focus to the field, and screen readers read the label.

Errors
:   Set `aria-invalid="true"` on the input, and link the error and helper text with `aria-describedby`. People then hear the label, the value, the error and the hint.

Required
:   Add `aria-required="true"`. The red asterisk is only for people who can see it.

Keyboard
:   Press `Tab` to move into the field. In a password field, the show and hide toggle is the next stop.

## Tokens

| Part and state | Fill | Border | Text and icon |
| --- | --- | --- | --- |
| field | surface/default `--pallet-surface-default` | border/default `--pallet-border-default` | text/default, or text/placeholder when empty |
| field hover | surface/default `--pallet-surface-default` | border/strong `--pallet-border-strong` | Same as default |
| field active | surface/default `--pallet-surface-default` | border/inverse `--pallet-border-inverse` | Same as default |
| field focus | surface/default `--pallet-surface-default` | border/action, at border-weight/md | Same as default |
| field error | surface/default `--pallet-surface-default` | border/error `--pallet-border-error` | text/error `--pallet-text-error` |
| field error hover | surface/default `--pallet-surface-default` | border/error-strong `--pallet-border-error-strong` | text/error-strong `--pallet-text-error-strong` |
| field error active | surface/default `--pallet-surface-default` | border/error-stronger `--pallet-border-error-stronger` | text/error-strong `--pallet-text-error-strong` |
| field disabled | surface/disabled `--pallet-surface-disabled` | border/disabled `--pallet-border-disabled` | text/placeholder `--pallet-text-placeholder` |
| label | None | None | text/default, with the required marker in icons/error |
| error message | None | None | text/error and icons/error |
| helper text | None | None | text/body `--pallet-text-body` |

The field is at least size/control-md tall, with spacing/sm padding and radius/md corners. The label, field, error message and helper text sit spacing/md apart. The label uses label-medium, and the value, error message and helper text use label-regular.

## Use it in code

```html
<div class="pallet-input-field">
  <label class="pallet-label pallet-label--required" for="pincode">Pincode</label>
  <div class="pallet-field">
    <input type="text" id="pincode" inputmode="numeric" placeholder="560034"
           aria-required="true" aria-invalid="true" aria-describedby="pincode-error pincode-hint">
  </div>
  <p class="pallet-input-field__error" id="pincode-error">
    <span class="pallet-icon" aria-hidden="true">error</span>
    <span>Enter a 6-digit pincode.</span>
  </p>
  <p class="pallet-input-field__hint" id="pincode-hint">Pickup site</p>
</div>

<!-- A field on its own, such as a toolbar search -->
<div class="pallet-field">
  <span class="pallet-icon" aria-hidden="true">search</span>
  <input type="search" aria-label="Search carriers" placeholder="Search by carrier or account ID">
</div>
```

## Related

- [Text area](https://pallet.mayankjaindesign.com/components/text-area.html)

  Use text area for values that run to more than one line.
- Bhiwandi FC-2Gurugram FC-1Hosur FC-3Kolkata FC-4Sriperumbudur FC

  [Dropdown](https://pallet.mayankjaindesign.com/components/dropdown.html)

  Use dropdown when people pick one value from five or more options.
