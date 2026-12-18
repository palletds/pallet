# Avatar

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/avatar.html

An avatar shows who someone is, with their photo or initials, such as the person signed in to Waybill.

## When to use

### A person with their role

- Use an avatar with a label to show a person and their role, such as in the side nav.
- Use initials when there is no photo.

## States

### Avatar states

An avatar that opens something, such as an account menu, has hover and focus states.

## Variants and properties

### Avatar label

| Property | What it does | In code |
| --- | --- | --- |
| Type | Type can be initials or image. | Use an `<img class="pallet-avatar">`, or a span with `pallet-avatar--initials`. |
| Avatar label | Show header, Show description and Show arrow add the name, the role and an arrow. | Use `.pallet-avatar-label` with `__name` and `__role`. |

## Accessibility

Alt text
:   Use the person's name as the alt text, such as alt="Mayank Jain".

Decorative
:   When the name is already written next to the avatar, use an empty alt (`alt=""`) so screen readers skip it.

## Tokens

| Part and state | Fill | Text |
| --- | --- | --- |
| avatar | surface/muted `--pallet-surface-muted` | text/default, label-semibold |
| avatar hover | surface/hover-strong `--pallet-surface-hover-strong` | Same as default |
| avatar focus | border/focus ring, at border-weight/md | Same as default |
| name | None | text/default, label-medium |
| role | None | text/body, label-regular |

The avatar is 40px with radius/full. In an avatar label it sits spacing/sm from the text, with spacing/sm padding around.

## Use it in code

```html
<div class="pallet-avatar-label">
  <img class="pallet-avatar" src="mayank.png" alt="">
  <div class="pallet-avatar-label__text">
    <span class="pallet-avatar-label__name">Mayank Jain</span>
    <span class="pallet-avatar-label__role">Admin</span>
  </div>
</div>

<span class="pallet-avatar pallet-avatar--initials" role="img" aria-label="Mayank Jain">MJ</span>
```

## Related

- Main sections

  [Side nav](https://pallet.mayankjaindesign.com/components/side-nav.html)

  Use the side nav, which shows the signed-in person at the bottom.
