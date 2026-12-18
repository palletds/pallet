# Button group

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/button-group.html

A button group is a row of two to four options that changes how a page shows its data. On Sites and warehouses, people pick Cards or Table. Both show the same sites, just laid out differently.

## When to use

### Showing the same data in a different way

People can see sites as cards or as a table. The page changes as soon as they click, so there is no Save button.

### Icon version

Use the icon version when space is tight and the icons are easy to recognise, such as grid, list and table. Each option still needs a tooltip, so people know what the icon means.

### When to use something else

Use a button group only when the options show the same data in a different way. If the choice does anything else, use one of these instead.

## Anatomy

1. The track is the grey background that holds all the options.
2. The selected option is white with a thin border, so it looks raised above the track.
3. The unselected option has no background of its own and a softer text colour.
4. The icon is optional.
5. The label is the word on the option.

## States

### Option states

Each option can be selected or unselected, and both can show hover, focus and disabled states. Hover gives the selected option a darker border. Focus shows a blue ring when someone moves through the options with the keyboard.

## Variants and properties

### Icons only

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type sets whether an option is selected or unselected. | The `checked` attribute on the radio input. |
| State | State can be default, hover, focus or disabled. | Hover and focus come from the browser. Use `disabled` on the input for disabled. |
| Label | Label sets the word on the option. | The text inside the option. |
| Icon | This shows or hides the icon, and picks which one. | Add or remove a `.pallet-icon` span. |

In Figma you change these properties on each option, not on the group. The text version holds two options and the icon version holds three.

## Content

### Labels

Use short names of one to three words, such as Cards and Table. Keep every option the same kind of word, so the choice is easy to read.

## Accessibility

### One choice from a set

The selected option has the focus ring.

Keyboard
:   Press `Tab` to reach the selected option. Use the arrow keys to move between options, then `Space` or `Enter` to pick one. Moving alone doesn't change the view.

Screen reader
:   People hear the option, where it sits and whether it is chosen, such as "Table, 2 of 2, selected".

Build it with
:   Use radio buttons inside a `<fieldset>` with a hidden group name, and load `button-group.js`.

## Tokens

| Part and state | Fill | Border | Text and icon |
| --- | --- | --- | --- |
| track | surface/muted `--pallet-surface-muted` | None | None |
| selected | surface/default `--pallet-surface-default` | border/default `--pallet-border-default` | text/default `--pallet-text-default` |
| selected hover | surface/default `--pallet-surface-default` | border/strong `--pallet-border-strong` | text/default `--pallet-text-default` |
| unselected | surface/muted `--pallet-surface-muted` | None | text/body `--pallet-text-body` |
| unselected hover | surface/hover-strong `--pallet-surface-hover-strong` | None | text/body `--pallet-text-body` |
| disabled | surface/disabled `--pallet-surface-disabled` | border/disabled `--pallet-border-disabled` | text/disabled `--pallet-text-disabled` |
| focus ring | None | border/focus `--pallet-border-focus` | Same as the option |

Each option is at least size/control-sm tall. It has spacing/xs above and below, spacing/2xl on each side and radius/lg corners. The track has spacing/xs padding and radius/xl corners. Options sit spacing/xs apart, and icon options sit spacing/2xs apart.

## Use it in code

Add `button-group.js` once per page, so the arrow keys move the focus without selecting.

```html
<script src="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.1/dist/button-group.js" defer></script>

<fieldset class="pallet-button-group">
  <legend class="pallet-visually-hidden">View</legend>
  <label class="pallet-button-group__option">
    <input type="radio" name="view" value="cards" checked>
    <span class="pallet-icon" aria-hidden="true">grid_view</span>
    <span>Cards</span>
  </label>
  <label class="pallet-button-group__option">
    <input type="radio" name="view" value="table">
    <span class="pallet-icon" aria-hidden="true">table_rows</span>
    <span>Table</span>
  </label>
</fieldset>
```

## Related

- All8Active5

  [Tabs](https://pallet.mayankjaindesign.com/components/tabs.html)

  Use tabs when each option shows different content.
- Own warehouse3PL partner

  [Radio](https://pallet.mayankjaindesign.com/components/radio.html)

  Use radio buttons for a choice that is saved with a form.
- Accept new orders

  [Switch](https://pallet.mayankjaindesign.com/components/switch.html)

  Use a switch to turn a setting on or off straight away.
- [Button icon](https://pallet.mayankjaindesign.com/components/button-icon.html)

  Use button icon for a single action.
