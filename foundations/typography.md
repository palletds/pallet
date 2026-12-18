# Typography

The full guide with live examples is at https://pallet.mayankjaindesign.com/foundations/typography.html

Pallet uses IBM Plex Sans for everything. It has clear numbers, which matters in tables full of pincodes and order counts, and it covers many scripts for teams that work across languages.

## Typeface

Pallet uses three weights of IBM Plex Sans. Regular is for reading text, Medium is for button and link labels, and SemiBold is for headings and short labels that need weight. Code examples on this site use IBM Plex Mono.

Regular 400

Carriers, rate cards and fulfillment sites

1,248 orders shipped at ₹42.50 each

Medium 500

Carriers, rate cards and fulfillment sites

1,248 orders shipped at ₹42.50 each

SemiBold 600

Carriers, rate cards and fulfillment sites

1,248 orders shipped at ₹42.50 each

## Text styles

The scale grows by a ratio of 1.2 from a 16px base, and every size and line height is rounded to a multiple of 4. No text in Pallet is smaller than 14px. Each style below is a text style in Figma and a class in `typography.css`, so use a style instead of setting a size by hand.

| Sample | Style and class | Size, line height and weight | Use it for |
| --- | --- | --- | --- |
| Bhiwandi FC-2 | display `.pallet-display` | 48px / 56px, weight 600 | Large numbers or a page hero, used rarely. |
| Bhiwandi FC-2 | h1 `.pallet-h1` | 40px / 48px, weight 600 | The title of a marketing or docs page. |
| Bhiwandi FC-2 | h2 `.pallet-h2` | 32px / 40px, weight 600 | The title of a page inside the app. |
| Bhiwandi FC-2 | h3 `.pallet-h3` | 28px / 32px, weight 600 | A large section title. |
| Bhiwandi FC-2 | h4 `.pallet-h4` | 24px / 28px, weight 600 | A section title inside a page. |
| Bhiwandi FC-2 | h5 `.pallet-h5` | 20px / 24px, weight 600 | A card, drawer or modal title. |
| Bhiwandi FC-2 | body `.pallet-body` | 16px / 24px, weight 400 | Most reading text, such as descriptions and help text. |
| Bhiwandi FC-2 | body-small `.pallet-body-small` | 14px / 20px, weight 500 | Small supporting text, such as table captions. This is the smallest text Pallet allows. |
| Bhiwandi FC-2 | label-regular `.pallet-label-regular` | 16px / 20px, weight 400 | Text in fields and table cells. |
| Bhiwandi FC-2 | label-medium `.pallet-label-medium` | 16px / 20px, weight 500 | Button and link labels. |
| Bhiwandi FC-2 | label-semibold `.pallet-label-semibold` | 16px / 20px, weight 600 | Button group labels and other short labels that need weight. |

## One family for every script

IBM Plex Sans covers Latin and Cyrillic, and it has sister families for Devanagari, Arabic and Japanese. A Hindi label next to an English one has the same weight and rhythm.

Set `lang` on every translated string, so the browser picks the matching Plex family. Arabic also needs `dir="rtl"`, which mirrors the side nav and the alignment of tables.

English: Rate card updated for 1,248 pincodes

Hindi: 1,248 पिनकोड के लिए रेट कार्ड अपडेट किया गया

Arabic: تم تحديث بطاقة الأسعار لـ 1,248 رمزًا بريديًا

Japanese: 1,248件の郵便番号の料金表を更新しました

Russian: Тарифы обновлены для 1 248 индексов

## Numbers that line up

IBM Plex Sans draws every figure at the same width, so amounts in a table line up digit for digit. Numeric cells still set `font-variant-numeric: tabular-nums`, so columns stay aligned if the font ever changes.

IDs such as AWB numbers also turn on the slashed zero with `font-variant-numeric: slashed-zero`, so 0 and O are never confused on a label.

Bhiwandi FC-2₹1,248.00

Gurugram FC-1₹42.50

Sriperumbudur FC₹11,090.75

AWB 7800 4012 0090
