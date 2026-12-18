# Dropdown

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/dropdown.html

A dropdown lets people pick one value from a list, such as an origin site or a service type. When it opens, the options appear in a menu.

## When to use

### Five or more options

Use a dropdown when people pick one value from five or more options. Acme Retail has five sites, so Origin site is a dropdown.

### Four options or fewer

With four options or fewer, use radio buttons, so people can see every option without opening anything. Service type has three options, so it uses radios.

### Long lists and several values

For a very long list, or one that comes from data such as pincodes, use the search menu, which adds a search field at the top. To let people pick several values, such as the carriers for a site, use the multiselect menu, which puts a checkbox on each option.

## Anatomy

1. The label names the value, as in an input field.
2. The field shows the chosen value, or a prompt when nothing is chosen yet. While the menu is open, the field has the blue focus border and the arrow points up.
3. The menu lists the options. It opens under the field, or above it when there isn't room below, and scrolls when the list is long.
4. The chosen option has blue text in label-medium. It gets a light blue background only on hover.

## States

### Menu item states

Each menu item has default, hover, focus and disabled states, and can be selected or not. Focus shows a blue border on the item people reach with the arrow keys. The closed field has the same states as an input field.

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
| Type | Type can be close or open. When open, the field inside uses its focus state and the arrow changes from keyboard\_arrow\_down to keyboard\_arrow\_up. | `dropdown.js` opens and closes the menu, sets `aria-expanded` and swaps the arrow. |
| With label | This shows or hides the label. Hide it only for a dropdown on its own, such as a filter in a toolbar. | Leave out the `<label>` and add `aria-label` to the select. |
| Menu type | Type can be default, search or multiselect. Search adds a search field at the top, and multiselect adds a checkbox to each option. | Add `pallet-menu--search` with a field at the top, or a `.pallet-checkbox` inside each `.pallet-menu__item--check`. |
| Menu item right icon | Show icon right adds an icon after the label, such as a chevron for an item that opens more options. | Add a `.pallet-icon` span after the label. |
| Menu item type and state | Each item can be selected or unselected, with default, hover, focus or disabled states. | In a native select these come from the browser. For a custom menu, use `aria-selected` and `aria-disabled`. |

## Content

### Prompt

When nothing is chosen yet, the field shows a prompt that says what to do, such as Choose a service type.

### Order of options

List options in alphabetical order, unless another order means something, such as Surface, Express and Same day from slowest to fastest.

### Menus for actions

- Use the same menu for actions, such as the more button on a table row.
- Write each action as a verb, such as Edit site.
- Put destructive actions, such as Delete site, at the bottom with a divider above them.
- Show destructive actions in red with a delete icon, so people notice them before they click.
- Ask for confirmation before anything is deleted. The confirmation message names what will go, such as Delete Gurugram FC-1?, and has a red Delete button and a Cancel button.

## Accessibility

Keyboard
:   Press `Tab` to reach the dropdown. `Enter`, `Space` or the down arrow opens it, the arrow keys move through options and give the one in focus a blue border, and typing a letter jumps to a match. `Enter` picks the option, and `Escape` closes the menu and returns focus to the field.

Screen reader
:   People hear the label, the chosen value and how many options there are, such as "Origin site, Gurugram FC-1, 2 of 5".

Build it with
:   Put a native `<select>` inside `.pallet-dropdown` and load `dropdown.js`. The script draws Pallet's field and menu as a combobox with a listbox, and keeps the select in sync so forms still get the value. Without the script, the browser's own menu shows instead.

Disabled items
:   Disabled options are skipped by the arrow keys but still read out, so people know they exist.

Search menu
:   Typing in the search field filters the options. The down arrow moves from the search field into the options.

Multiselect
:   `Space` checks or unchecks the option in focus, and the menu stays open until `Escape`. Build it as a listbox with `aria-multiselectable="true"`, because a native select can't show checkboxes.

## Tokens

| Part and state | Fill | Border | Text and icon |
| --- | --- | --- | --- |
| field | Same as input field | Same as input field | text/default, or text/placeholder for the prompt |
| field while open | surface/default `--pallet-surface-default` | border/action, at border-weight/md | Same as the field |
| menu | surface/default `--pallet-surface-default` | border/default `--pallet-border-default` | None |
| item | surface/default `--pallet-surface-default` | None | text/default `--pallet-text-default` |
| item hover | surface/hover-subtle `--pallet-surface-hover-subtle` | None | text/default `--pallet-text-default` |
| item selected | surface/default `--pallet-surface-default` | None | text/action `--pallet-text-action` |
| item selected hover | surface/selected-strong `--pallet-surface-selected-strong` | None | text/action-hover `--pallet-text-action-hover` |
| item focus | Same as the item | border/action, at border-weight/md | Same as the item |
| item disabled | surface/default `--pallet-surface-default` | None | text/disabled `--pallet-text-disabled` |

The menu has spacing/xs padding and radius/md corners. Each item is size/control-md tall, with spacing/sm padding on every side, spacing/sm between its parts and radius/lg corners. Items use label-regular, and a selected item uses label-medium unless it is disabled.

## Use it in code

Add `dropdown.js` once per page. It turns every `.pallet-dropdown` into Pallet's field and menu.

```html
<script src="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.1/dist/dropdown.js" defer></script>

<div class="pallet-input-field">
  <label class="pallet-label" for="origin-site">Origin site</label>
  <div class="pallet-dropdown">
  <div class="pallet-field">
    <select id="origin-site">
      <option value="" disabled selected>Choose a site</option>
      <option>Bhiwandi FC-2</option>
      <option>Gurugram FC-1</option>
      <option>Hosur FC-3</option>
      <option>Kolkata FC-4</option>
      <option>Sriperumbudur FC</option>
    </select>
    <span class="pallet-icon" aria-hidden="true">keyboard_arrow_down</span>
  </div>
  </div>
</div>
```

## Related

- SurfaceExpressSame day

  [Radio](https://pallet.mayankjaindesign.com/components/radio.html)

  Use radio buttons for four options or fewer.
- [Button icon](https://pallet.mayankjaindesign.com/components/button-icon.html)

  Use button icon with a menu for actions on a table row.
