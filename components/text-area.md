# Text area

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/text-area.html

A text area lets people write a value that runs to several lines, such as pickup instructions or a full address.

## When to use

### Notes and addresses

Use a text area for notes and addresses. It starts at four lines and people can drag it taller.

### When to use an input field instead

If the value always fits on one line, such as a pincode or a site name, use an input field.

## Anatomy

1. The label names the value, as in an input field.
2. The hint text sits under the label, not under the field, so it never clashes with the counter or an error message. Show Hint copy turns it on.
3. The field holds several lines of text and can be dragged taller.
4. The counter sits under the field on the right. It shows the characters used against the limit, and Show Character Limit turns it on.

## States

### Field states

A text area has the same states as the field in an input field: unfilled, filled and error, each with default, hover, active, focus and disabled.

## Variants and properties

| Property | What it does | In code |
| --- | --- | --- |
| Show hint and Hint copy | These show the helper text and set its words. | Add or remove the `.pallet-input-field__hint` paragraph. |
| Show character limit | This shows the counter, such as 0/100. | Add `maxlength` to the textarea and a `.pallet-input-field__count` paragraph. |
| Type and state | The field inside can be unfilled, filled or error, with the same five states as the input field. | These come from the textarea, and error follows `aria-invalid`. |

## Content

### Character limits

- Show a counter only when there is a limit. It shows the characters used against the limit, such as 57/200.
- At the limit, the text area stops taking new characters and the counter turns red.
- An error message under the field says the limit is reached, so people know why typing stopped.
- The hint stays under the label, so it never clashes with the counter or the error.

### Placeholders

As with input fields, show an example in the placeholder, and keep rules in the helper text.

## Accessibility

Label
:   Connect the label to the textarea with `for` and `id`.

Counter
:   Link the counter with `aria-describedby`. Announce it when people get close to the limit, not on every key.

Keyboard
:   `Tab` moves into the text area. `Enter` starts a new line, so it never sends the form.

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
| counter | None | None | text/body, or text/error at the limit |

The text area uses the same padding, corners and gaps as the input field, and starts four lines tall. Its text uses body, the helper text uses label-regular and the counter uses body-small.

## Use it in code

```html
<div class="pallet-input-field">
  <label class="pallet-label" for="pickup-note">Pickup note</label>
  <p class="pallet-input-field__hint" id="pickup-note-hint">Drivers see this note on their app.</p>
  <div class="pallet-field pallet-field--multiline">
    <textarea id="pickup-note" rows="4" maxlength="200" placeholder="Gate 2, next to the weighbridge"
              aria-describedby="pickup-note-hint pickup-note-count"></textarea>
  </div>
  <div class="pallet-input-field__foot">
    <!-- An error message goes here, before the counter, when there is one -->
    <p class="pallet-input-field__count" id="pickup-note-count">0/200</p>
  </div>
</div>
```

## Related

- [Input field](https://pallet.mayankjaindesign.com/components/input-field.html)

  Use input field for values that fit on one line.
