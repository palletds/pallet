# Spacing and size

The full guide with live examples is at https://pallet.mayankjaindesign.com/foundations/spacing.html

Every gap, padding, corner and border in Pallet comes from these scales. Using the same steps everywhere is what makes screens built by different people line up.

## Spacing

Use spacing for padding inside components and gaps between them. Most screens only need sm, md and lg.

|  | Token | CSS variable | Value |
| --- | --- | --- | --- |
|  | spacing/none | `--pallet-spacing-none` | 0px |
|  | spacing/2xs | `--pallet-spacing-2xs` | 2px |
|  | spacing/xs | `--pallet-spacing-xs` | 4px |
|  | spacing/sm | `--pallet-spacing-sm` | 8px |
|  | spacing/md | `--pallet-spacing-md` | 12px |
|  | spacing/lg | `--pallet-spacing-lg` | 16px |
|  | spacing/xl | `--pallet-spacing-xl` | 20px |
|  | spacing/2xl | `--pallet-spacing-2xl` | 24px |
|  | spacing/3xl | `--pallet-spacing-3xl` | 32px |
|  | spacing/4xl | `--pallet-spacing-4xl` | 40px |
|  | spacing/5xl | `--pallet-spacing-5xl` | 48px |

## Size

Size tokens set the minimum height of controls and table rows, so a field and a button placed side by side are the same height.

| Token | CSS variable | Value |
| --- | --- | --- |
| size/control-sm | `--pallet-size-control-sm` | 32px |
| size/control-md | `--pallet-size-control-md` | 40px |
| size/control-lg | `--pallet-size-control-lg` | 48px |
| size/row | `--pallet-size-row` | 52px |

## Radius

Buttons and fields use radius/lg. Larger containers, such as cards and the button group track, use radius/xl.

|  | Token | CSS variable | Value |
| --- | --- | --- | --- |
|  | radius/none | `--pallet-radius-none` | 0px |
|  | radius/sm | `--pallet-radius-sm` | 1px |
|  | radius/md | `--pallet-radius-md` | 2px |
|  | radius/lg | `--pallet-radius-lg` | 4px |
|  | radius/xl | `--pallet-radius-xl` | 8px |
|  | radius/full | `--pallet-radius-full` | Fully round |

## Border weight

Buttons use border-weight/md. Fields, cards and dividers use border-weight/sm.

|  | Token | CSS variable | Value |
| --- | --- | --- | --- |
|  | border-weight/none | `--pallet-border-weight-none` | 0px |
|  | border-weight/sm | `--pallet-border-weight-sm` | 1px |
|  | border-weight/md | `--pallet-border-weight-md` | 2px |
|  | border-weight/lg | `--pallet-border-weight-lg` | 4px |
