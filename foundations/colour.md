# Colour

The full guide with live examples is at https://pallet.mayankjaindesign.com/foundations/colour.html

Pallet names each colour by what it is for, such as surface/action for a filled button or text/error for an error message. Pick a colour by its purpose, so it stays right when the palette changes.

The raw palette behind these names isn't published. That keeps designs from picking a colour the system doesn't use.

## Surface

Surface colours fill backgrounds, from the page itself to a filled button.

|  | Token | CSS variable | Value |
| --- | --- | --- | --- |
|  | surface/default | `--pallet-surface-default` | `#ffffff` |
|  | surface/disabled | `--pallet-surface-disabled` | `#ebebed` |
|  | surface/hover-strong | `--pallet-surface-hover-strong` | `#d7d8da` |
|  | surface/hover-subtle | `--pallet-surface-hover-subtle` | `#ebebed` |
|  | surface/muted | `--pallet-surface-muted` | `#ebebed` |
|  | surface/strong | `--pallet-surface-strong` | `#868a91` |
|  | surface/subtle | `--pallet-surface-subtle` | `#f5f5f6` |
|  | surface/inverse | `--pallet-surface-inverse` | `#353c47` |
|  | surface/overlay | `--pallet-surface-overlay` | `#353c47` |
|  | surface/action | `--pallet-surface-action` | `#2e5bda` |
|  | surface/action-hover | `--pallet-surface-action-hover` | `#2549ae` |
|  | surface/action-pressed | `--pallet-surface-action-pressed` | `#1c3783` |
|  | surface/selected-subtle | `--pallet-surface-selected-subtle` | `#eaeffb` |
|  | surface/selected-strong | `--pallet-surface-selected-strong` | `#d5def8` |
|  | surface/error-subtle | `--pallet-surface-error-subtle` | `#fbeae9` |
|  | surface/error | `--pallet-surface-error` | `#d92d20` |
|  | surface/error-strong | `--pallet-surface-error-strong` | `#ae241a` |
|  | surface/error-stronger | `--pallet-surface-error-stronger` | `#821b13` |
|  | surface/success-subtle | `--pallet-surface-success-subtle` | `#eaf5ee` |
|  | surface/success | `--pallet-surface-success` | `#2e9a51` |
|  | surface/warning-subtle | `--pallet-surface-warning-subtle` | `#f9f1e5` |
|  | surface/warning | `--pallet-surface-warning` | `#c77700` |

## Text

Text colours set the colour of words. Use text/default for most text and text/body for supporting text.

|  | Token | CSS variable | Value |
| --- | --- | --- | --- |
|  | text/body | `--pallet-text-body` | `#5d636c` |
|  | text/default | `--pallet-text-default` | `#353c47` |
|  | text/disabled | `--pallet-text-disabled` | `#aeb1b5` |
|  | text/on-action | `--pallet-text-on-action` | `#ffffff` |
|  | text/placeholder | `--pallet-text-placeholder` | `#868a91` |
|  | text/action | `--pallet-text-action` | `#2e5bda` |
|  | text/action-hover | `--pallet-text-action-hover` | `#2549ae` |
|  | text/action-pressed | `--pallet-text-action-pressed` | `#1c3783` |
|  | text/error | `--pallet-text-error` | `#d92d20` |
|  | text/error-strong | `--pallet-text-error-strong` | `#ae241a` |
|  | text/error-stronger | `--pallet-text-error-stronger` | `#821b13` |
|  | text/success | `--pallet-text-success` | `#2e9a51` |
|  | text/success-strong | `--pallet-text-success-strong` | `#257b41` |
|  | text/warning | `--pallet-text-warning` | `#c77700` |
|  | text/warning-strong | `--pallet-text-warning-strong` | `#9f5f00` |

## Border

Border colours outline fields, cards and outlined buttons, and draw the focus ring.

|  | Token | CSS variable | Value |
| --- | --- | --- | --- |
|  | border/default | `--pallet-border-default` | `#d7d8da` |
|  | border/disabled | `--pallet-border-disabled` | `#ebebed` |
|  | border/strong | `--pallet-border-strong` | `#868a91` |
|  | border/inverse | `--pallet-border-inverse` | `#353c47` |
|  | border/action | `--pallet-border-action` | `#2e5bda` |
|  | border/focus | `--pallet-border-focus` | `#2e5bda` |
|  | border/action-hover | `--pallet-border-action-hover` | `#2549ae` |
|  | border/action-pressed | `--pallet-border-action-pressed` | `#1c3783` |
|  | border/error-subtle | `--pallet-border-error-subtle` | `#fbeae9` |
|  | border/error | `--pallet-border-error` | `#d92d20` |
|  | border/error-strong | `--pallet-border-error-strong` | `#ae241a` |
|  | border/error-stronger | `--pallet-border-error-stronger` | `#821b13` |
|  | border/success-subtle | `--pallet-border-success-subtle` | `#eaf5ee` |
|  | border/success | `--pallet-border-success` | `#2e9a51` |
|  | border/success-strong | `--pallet-border-success-strong` | `#257b41` |
|  | border/warning-subtle | `--pallet-border-warning-subtle` | `#f9f1e5` |
|  | border/warning | `--pallet-border-warning` | `#c77700` |
|  | border/warning-strong | `--pallet-border-warning-strong` | `#9f5f00` |

## Icons

Icon colours match the text colour they sit next to, so an icon and its label always look like a pair.

|  | Token | CSS variable | Value |
| --- | --- | --- | --- |
|  | icons/body | `--pallet-icons-body` | `#5d636c` |
|  | icons/default | `--pallet-icons-default` | `#353c47` |
|  | icons/disabled | `--pallet-icons-disabled` | `#aeb1b5` |
|  | icons/on-action | `--pallet-icons-on-action` | `#ffffff` |
|  | icons/action | `--pallet-icons-action` | `#2e5bda` |
|  | icons/action-hover | `--pallet-icons-action-hover` | `#2549ae` |
|  | icons/action-pressed | `--pallet-icons-action-pressed` | `#1c3783` |
|  | icons/error | `--pallet-icons-error` | `#d92d20` |
|  | icons/error-strong | `--pallet-icons-error-strong` | `#ae241a` |
|  | icons/error-stronger | `--pallet-icons-error-stronger` | `#821b13` |
|  | icons/success | `--pallet-icons-success` | `#2e9a51` |
|  | icons/success-strong | `--pallet-icons-success-strong` | `#257b41` |
|  | icons/warning | `--pallet-icons-warning` | `#c77700` |
|  | icons/warning-strong | `--pallet-icons-warning-strong` | `#9f5f00` |
