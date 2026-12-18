# Switch

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/switch.html

A switch turns a single setting on or off, such as whether a site accepts new orders.

## When to use

### Settings that apply straight away

- Use a switch for a setting that is either on or off.
- Apply the change the moment people flip the switch, without a Save button, wherever you can.
- A switch can also sit in a form with a Save button, such as Accept new orders in the Add site drawer. Then the change applies when people save.

## Anatomy

1. The track is 42 by 22 with fully rounded ends. It turns light blue when the switch is on.
2. The knob is 14px across. It slides to the right and turns blue when the switch is on.
3. The label sits to the right of the track, spacing/sm away. Clicking the label flips the switch too.

## States

### Filled switch states

Each switch can be on or off, with default, hover, focus and disabled states.

### Outlined switch states

The outlined switch has the same states, with a white track and a border.

## Variants and properties

| Property | What it does | In code |
| --- | --- | --- |
| Version | Version can be filled or outlined. Filled is the default. | Add `pallet-switch--outlined` for the outlined version. |
| Type | Type can be selected (on) or unselected (off). | Use `checked` on the input. |
| State | State can be default, hover, focus or disabled. | Hover and focus come from the browser. Add `disabled` to the input for the disabled state. |
| Label | switch-label pairs the switch with a label in label-regular. | Wrap the input, the track and a `<span>` in `<label class="pallet-switch">`. |

## Filled or outlined

### Filled and outlined

- Use the filled switch on white, such as a settings page or a form.
- Use the outlined switch on a grey or tinted surface, such as a table row or a grey panel. A filled track blends into those backgrounds.
- Use one version within a page section, so switches next to each other look the same.

## Content

### Label

- Write the label as the setting, such as Accept new orders.
- Keep the label the same whether the switch is on or off. The switch itself shows the state.

### State text

- When the switch has its own label above it, as in a form, you can add On or Off beside it.
- Keep state text to three words at most, such as On and Off, or Shown and Hidden.

### Disabled

- When a switch is disabled, say why in a line under it, so people know what to do.
- Leave the switch out instead when people can never turn it on.

## Accessibility

Build it with
:   Use a checkbox input with `role="switch"`, inside a `<label>`. The label and the switch can both be clicked.

Keyboard
:   Press `Tab` to reach the switch and `Space` to flip it.

Screen reader
:   People hear the label and the state, such as "Accept new orders, switch, on".

Disabled
:   Link the reason under a disabled switch with `aria-describedby`, so it is read with the label.

## Tokens

| Part and state | Track fill | Track border | Knob |
| --- | --- | --- | --- |
| filled off | surface/muted `--pallet-surface-muted` | None | surface/strong `--pallet-surface-strong` |
| filled off hover | surface/hover-strong `--pallet-surface-hover-strong` | None | surface/strong `--pallet-surface-strong` |
| filled on | surface/selected-strong `--pallet-surface-selected-strong` | None | surface/action `--pallet-surface-action` |
| filled on hover | surface/selected-strong `--pallet-surface-selected-strong` | None | surface/action-hover `--pallet-surface-action-hover` |
| filled disabled | surface/muted `--pallet-surface-muted` | None | surface/hover-strong `--pallet-surface-hover-strong` |
| outlined off | surface/default `--pallet-surface-default` | border/default `--pallet-border-default` | surface/strong `--pallet-surface-strong` |
| outlined off hover | surface/default `--pallet-surface-default` | border/strong `--pallet-border-strong` | surface/strong `--pallet-surface-strong` |
| outlined on | surface/default `--pallet-surface-default` | border/action `--pallet-border-action` | surface/action `--pallet-surface-action` |
| outlined on hover | surface/default `--pallet-surface-default` | border/action-hover `--pallet-border-action-hover` | surface/action-hover `--pallet-surface-action-hover` |
| outlined disabled | surface/disabled `--pallet-surface-disabled` | border/default `--pallet-border-default` | surface/hover-strong `--pallet-surface-hover-strong` |
| focus | Same as the state | border/focus ring, at border-weight/md | Same as the state |

The track has spacing/xs padding and radius/full corners. The label uses label-regular and sits spacing/sm from the track. State text uses text/body.

## Use it in code

```html
<label class="pallet-switch">
  <input type="checkbox" role="switch" checked>
  <span class="pallet-switch__track" aria-hidden="true"></span>
  <span>Accept new orders</span>
</label>

<label class="pallet-switch pallet-switch--outlined">
  <input type="checkbox" role="switch">
  <span class="pallet-switch__track" aria-hidden="true"></span>
  <span>Allow cash on delivery</span>
</label>

<div class="pallet-switch-field">
  <label class="pallet-switch">
    <input type="checkbox" role="switch" disabled aria-describedby="orders-reason">
    <span class="pallet-switch__track" aria-hidden="true"></span>
    <span>Accept new orders</span>
  </label>
  <p class="pallet-input-field__hint" id="orders-reason">Add a carrier to this site before it can accept orders.</p>
</div>
```

## Related

- Email the rate card

  [Checkbox](https://pallet.mayankjaindesign.com/components/checkbox.html)

  Use a checkbox for a choice that waits for a Save button.
- SurfaceExpress

  [Radio](https://pallet.mayankjaindesign.com/components/radio.html)

  Use radio buttons when a setting has more than two options.
- GridTable

  [Button group](https://pallet.mayankjaindesign.com/components/button-group.html)

  Use a button group to switch between views of the same content.
