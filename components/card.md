# Card

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/card.html

A card groups a few facts about one thing, such as a site, inside a bordered box.

## When to use

### Facts about one thing

- Use a card to group a few facts about one thing, such as a site's orders and carriers.
- Never use a card to reveal more information or actions when people open or hover it. Use a modal or a menu for that.

## Variants and properties

### Heading and description

| Property | What it does | In code |
| --- | --- | --- |
| Show heading | This shows the heading in label-medium. | Use `.pallet-card__title`. |
| Show description | This shows the line under the heading in label-regular. | Use `.pallet-card__sub`. |

## Tokens

| Part | Fill | Border | Text |
| --- | --- | --- | --- |
| card | surface/default `--pallet-surface-default` | border/default `--pallet-border-default` | None |
| heading | None | None | text/default `--pallet-text-default` |
| description | None | None | text/body `--pallet-text-body` |

The card has spacing/lg padding and radius/lg corners. The heading and description are spacing/2xs apart.

## Use it in code

```html
<div class="pallet-card">
  <div class="pallet-card__head">
    <div>
      <div class="pallet-card__title">Gurugram FC-1</div>
      <div class="pallet-card__sub">Own warehouse, Haryana</div>
    </div>
  </div>
</div>
```

## Related

- 19,840 pincodes

  [KPI card](https://pallet.mayankjaindesign.com/components/kpi-card.html)

  Use a KPI card for one key number.
