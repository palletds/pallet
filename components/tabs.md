# Tabs

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/tabs.html

Tabs switch between views inside one page, such as all carriers and the ones that need attention.

## When to use

### Views inside a page

- Use tabs to switch between views of related content on the same page.
- Never use tabs to move to another page. Use the side nav or a link for that.

## Anatomy

1. The label says what people will see, in label-medium.
2. The optional badge counter shows how many items are in that view.
3. The selected tab has a 2px blue line under it.
4. A 1px line runs under all the tabs.

## States

### Tab states

Each tab has default, hover, focus and disabled states, and can be selected or not.

## Variants and properties

### Label, badge and icon

| Property | What it does | In code |
| --- | --- | --- |
| Type and state | Type can be selected or unselected, with default, hover, focus and disabled states. | Use `aria-selected` on each `role="tab"` button. Add `disabled` for the disabled state. |
| Show badge | This shows a badge counter after the label. | Add a `.pallet-badge-counter` span. |
| Show icon and Swap icon | These add an icon before the label and change it. | Add a `.pallet-icon` span before the label. |

## Content

### Labels

- Write each label in one or two words.
- Say what view people will see, such as Rate cards, not a vague word such as More.

## Accessibility

Keyboard
:   Press `Tab` to reach the selected tab. The arrow keys move to the next tab and show its view, and `Home` and `End` jump to the first and last tab. Load `tabs.js` for this.

Screen reader
:   People hear the tab, whether it is selected and its position, such as "Active, tab, 2 of 3".

Build it with
:   Use `role="tablist"` with an `aria-label`, and `role="tab"` buttons with `aria-selected`. Link each tab to its panel with `aria-controls`.

## Tokens

| Part and state | Line | Text |
| --- | --- | --- |
| tab | None | text/body `--pallet-text-body` |
| tab hover | None | text/default `--pallet-text-default` |
| tab selected | border/action, at border-weight/md | text/default `--pallet-text-default` |
| tab focus | border/focus ring, at border-weight/md | Same as the state |
| tab disabled | None | text/disabled `--pallet-text-disabled` |
| tab list | border/default, at border-weight/sm | None |

Each tab has spacing/md padding above and below, spacing/lg at the sides and spacing/sm between its parts. Labels use label-medium.

## Use it in code

Add `tabs.js` once per page for the arrow keys.

```html
<script src="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.1/dist/tabs.js" defer></script>

<div class="pallet-tabs" role="tablist" aria-label="Carrier views">
  <button type="button" class="pallet-tab" role="tab" aria-selected="true" aria-controls="all-panel">
    <span>All</span><span class="pallet-badge-counter">8</span>
  </button>
  <button type="button" class="pallet-tab" role="tab" aria-selected="false" aria-controls="active-panel" tabindex="-1">
    <span>Active</span><span class="pallet-badge-counter">5</span>
  </button>
</div>
```

## Related

- GridTable

  [Button group](https://pallet.mayankjaindesign.com/components/button-group.html)

  Use a button group to switch how the same content is shown.
- [Carriers](#)

  [Side nav](https://pallet.mayankjaindesign.com/components/side-nav.html)

  Use the side nav to move to another section.
