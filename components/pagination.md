# Pagination

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/pagination.html

Pagination splits a long table into pages and lets people move between them.

## When to use

### Under a table

- Use pagination when a table has more rows than fit on one page.
- Put it right under the table, with no gap, so it reads as part of the table.

## Anatomy

1. Rows per page sets how many rows the table shows.
2. Button icons move to the first, previous, next and last page. They are disabled when there is nowhere to go.
3. The page field shows the current page with the page count, and people can type a page number to jump to it.

## Content

### Page count

- Show the current page with the page count, such as Page 3 of 145.
- Keep the rows per page label short and clear about what it does.

## Variants and properties

### First page and a later page

| Property | What it does | In code |
| --- | --- | --- |
| Rows per page | The rows per page part holds the label and a dropdown without a label. | Use a `.pallet-pagination__group` with a span and a dropdown. |
| Paginator | The paginator part holds the four button icons, the page field and the page count. | Use a second `.pallet-pagination__group`. Add `aria-disabled="true"` to buttons with nowhere to go. |

## Accessibility

Build it with
:   Give each button icon an `aria-label`, such as Next page, and label the page field and the rows per page dropdown.

Disabled buttons
:   Use `aria-disabled="true"` on the first and previous buttons on page 1, so they stay reachable but do nothing.

## Tokens

| Part | Fill | Border | Text |
| --- | --- | --- | --- |
| pagination | surface/default `--pallet-surface-default` | border/default at the bottom | text/body `--pallet-text-body` |

Pagination has spacing/md padding above and below and spacing/lg at the sides, with spacing/md between its parts. Text uses label-medium. The buttons are outlined button icons.

## Use it in code

```html
<div class="pallet-pagination">
  <div class="pallet-pagination__group">
    <span>Rows per page</span>
    <div class="pallet-input-field" style="width:80px"><div class="pallet-dropdown"><div class="pallet-field"><select aria-label="Rows per page"><option>10</option><option>25</option><option>50</option></select><span class="pallet-icon" aria-hidden="true">keyboard_arrow_down</span></div></div></div>
  </div>
  <div class="pallet-pagination__group">
    <button type="button" class="pallet-button-icon pallet-button-icon--outlined" aria-label="Previous page" aria-disabled="true"><span class="pallet-icon" aria-hidden="true">chevron_left</span></button>
    <span>Page</span>
    <div class="pallet-input-field"><div class="pallet-field"><input aria-label="Page" value="1"></div></div>
    <span>of 145</span>
    <button type="button" class="pallet-button-icon pallet-button-icon--outlined" aria-label="Next page"><span class="pallet-icon" aria-hidden="true">chevron_right</span></button>
  </div>
</div>
```

## Related

- [Button icon](https://pallet.mayankjaindesign.com/components/button-icon.html)

  Use outlined button icons to move between pages.
- Bhiwandi FC-2Gurugram FC-1Hosur FC-3Kolkata FC-4Sriperumbudur FC

  [Dropdown](https://pallet.mayankjaindesign.com/components/dropdown.html)

  Use a dropdown for rows per page.
