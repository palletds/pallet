# Empty state

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/empty-state.html

An empty state fills the space where content would be, such as a table with no carriers yet, and tells people what to do next.

## When to use

There are four kinds of empty state. Each one needs different words.

### First use

Use it the first time people open a page, before they've added anything.

### No results

Use it when a search or filter finds nothing. Say what people searched for, and how to widen the search.

### Cleared by the person

Use it when people have finished everything in a list, such as clearing all alerts.

### Error

Use it when the content couldn't load. Say what to do, and offer a way to try again.

## Anatomy

1. The icon is optional and only decorative. Leave it out when space is tight.
2. The headline is short and positive.
3. The body says the next step and what people gain from it.
4. The primary action is the one thing to do next.
5. An optional outlined button links to help, such as a guide.

## Variants and properties

### Headline and body only

| Property | What it does | In code |
| --- | --- | --- |
| Show heading and Show description | These show the headline and the body. | Use `.pallet-empty-state__title` and a `<p>` inside `.pallet-empty-state__text`. |
| Show primary button | This shows the filled button for the next step. | Add a filled button in `.pallet-empty-state__actions`. |
| Show secondary button | This shows an outlined button. Use it only to link to help. | Add an outlined button before the filled one. |
| Icon | The icon in a grey circle. It is optional. | Add a `.pallet-icon-item` first, or leave it out. |

## Content

### Headline, body and action

- Write a short, positive headline, such as Add your first carrier.
- In the body, say the next step and what people gain from it.
- Use one primary action. Add a second, outlined button only to link to help.
- This example has no icon, as it would on a small card.

## Accessibility

Headline
:   Use a heading for the headline, at the right level for the page, so people can find it with headings.

Icon
:   The icon is decorative, so hide it with `aria-hidden="true"`.

## Tokens

| Part | Fill | Text and icon |
| --- | --- | --- |
| icon circle | surface/hover-strong `--pallet-surface-hover-strong` | icons/default `--pallet-icons-default` |
| headline | None | text/default, h5 |
| body | None | text/body, label-regular |

The empty state is up to 400px wide and centred, with spacing/xl between the icon, the text and the actions. The headline and body are spacing/sm apart, and the buttons spacing/lg apart. The icon circle is 60px with a 40px icon.

## Use it in code

```html
<div class="pallet-empty-state">
  <span class="pallet-icon-item"><span class="pallet-icon" aria-hidden="true">local_shipping</span></span>
  <div class="pallet-empty-state__text">
    <h3 class="pallet-empty-state__title">Add your first carrier</h3>
    <p>Connect a carrier to start booking pickups. You can compare their rates once two are added.</p>
  </div>
  <div class="pallet-empty-state__actions">
    <button type="button" class="pallet-button pallet-button--outlined"><span>View guide</span></button>
    <button type="button" class="pallet-button pallet-button--filled"><span>Add carrier</span></button>
  </div>
</div>
```

## Related

- Add carrier

  [Button](https://pallet.mayankjaindesign.com/components/button.html)

  Use one filled button for the next step.
