# Table

The full guide with live examples is at https://pallet.mayankjaindesign.com/components/table.html

A table lists records that share the same fields, such as pincodes or carriers, so people can scan, compare and act on them.

## When to use

### Many records with the same fields

- Use a table when there are many records and people compare them field by field.
- For a few simple items, such as setup steps, use a list instead.

## Cell types

| Cell | Use it for | Example |
| --- | --- | --- |
| Text | Words, left-aligned | Karnataka |
| Numeric | Numbers, right-aligned so they line up | 1,2408612,904 |
| Link | The value that opens the record | [560034](#) |
| Avatar | A name with a short code or picture | BLBengaluru |
| Badge | A state, with a status badge | Prepaid only |
| Checkbox | Selecting rows for batch actions |  |
| Icon | A yes or no value, with a label for screen readers |  |

- Pick the cell type by the kind of value in the column, and use the same type all the way down.

## Column titles

### Short titles, and long ones that wrap

- Write column titles in one or two words, in sentence case, such as Coverage.
- Every sortable column shows the sort arrows, so people can see which columns they can sort.
- When a title doesn't fit, it wraps to a second line. Past two lines, it cuts off, and the full title shows in a tooltip when people hover over it.

## Sorting

### Select a column title to sort

- Every sortable column shows both arrows in light grey, so people can see which columns they can sort.
- Selecting a title sorts the rows from lowest to highest, and the up arrow turns dark.
- Selecting it again reverses the order, and the down arrow turns dark.
- Only one column is sorted at a time. Sorting another column clears the first one.

## Toolbar

### Actions above the table

- Put the actions for the whole table in a toolbar right above it, with search and filters on the left.
- Show up to five actions. Put the rest in a more menu at the end.
- Use one filled button at most, for the main action.

## Selecting rows

### Bulk actions

- When people check one or more rows, the bulk action bar takes the toolbar's place.
- The bar says how many rows are selected, on the left.
- Show two actions at most, as link buttons, such as Mark prepaid and Export. Put the rest in the more menu at the end.
- Unchecking every row brings the toolbar back. Try it by checking a row.

| Property | What it does | In code |
| --- | --- | --- |
| Show more-actions | This shows or hides the more menu. Hide it when there are only one or two actions. | Leave out the more\_vert button icon. The bar keeps its height either way. |

## Loading

### Skeleton rows

- While a table loads, show grey skeleton rows in place of the data, not a spinner.
- Keep the real column titles, so people know what is coming.

## Empty table

### No rows yet

When a table has no rows, keep the column titles and put an empty state where the rows would be.

## Variants and properties

### Sort arrows

| Property | What it does | In code |
| --- | --- | --- |
| Column type | Type can be checkbox, icon, status, text, avatar, link or numbers. It sets the cells all the way down. | Use the cell markup from Cell types, with `is-number` on number columns and `is-check` on the checkbox column. |
| Header cell type and state | A header cell can hold text, a checkbox or nothing, with default and hover states. | Use `<th scope="col">`. Hover comes from the browser. |
| Show sort arrow | This shows the sort arrows after the title. | Wrap the title in `<button type="button" class="pallet-table__sort">`. Load `table.js` to sort the rows. |
| Sort arrow type | The arrows can be default, ascending or descending. | Set `aria-sort` on the header cell to none, ascending or descending. |
| Cell type and state | Each cell type has default, hover, selected and empty states. | Hover comes from the browser on the row. A checked row gets `is-selected` from `table.js`. Leave an empty cell blank. |

## Accessibility

Build it with
:   Use a real `<table>` with `<th scope="col">` for each column title.

Sorting
:   Each sortable title is a button, so people can sort with the keyboard. `table.js` sets `aria-sort` on the sorted column to ascending or descending, and to none on the others.

Checkboxes
:   Give each row's checkbox a label that names the row, such as Select 560034. The header checkbox is Select all rows.

Bulk action bar
:   The count in the bar is read out as it changes, because it has `aria-live="polite"`. Load `table.js` for the bar.

Loading
:   Mark the table `aria-busy="true"` while it loads, and hide the skeleton rows from screen readers.

## Tokens

| Part and state | Fill | Border | Text |
| --- | --- | --- | --- |
| header | surface/subtle `--pallet-surface-subtle` | border/default at the bottom | text/body, label-semibold |
| header hover | surface/subtle `--pallet-surface-subtle` | border/default at the bottom | text/default `--pallet-text-default` |
| row | surface/default `--pallet-surface-default` | border/default at the bottom | text/default, label-regular |
| row hover | surface/subtle `--pallet-surface-subtle` | border/default at the bottom | Same as the row |
| row selected | surface/selected-subtle `--pallet-surface-selected-subtle` | border/default at the bottom | Same as the row |
| bulk action bar | surface/default `--pallet-surface-default` | border/default, with radius/md corners | text/default, label-semibold |
| skeleton | surface/muted `--pallet-surface-muted` | None | None |

Header cells are 40px tall with spacing/sm padding above and below. Body rows are 52px tall with spacing/md padding. Cells sit spacing/md from the sides. The bulk action bar is at least size/row (52px) tall, so it keeps its height when the more menu is hidden. It has spacing/md padding at the sides and none above or below, with the count and the actions at either end and spacing/lg between the actions.

## Use it in code

Add `table.js` once per page for selecting rows and the batch actions bar.

```html
<script src="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.1/dist/table.js" defer></script>

<div class="pallet-table-block">
  <div class="pallet-table-toolbar">
    <div class="pallet-table-toolbar__group"><!-- search and filters --></div>
    <div class="pallet-table-toolbar__group"><!-- up to five actions --></div>
  </div>
  <div class="pallet-table-batch" role="region" aria-label="Bulk actions">
    <span data-count aria-live="polite"></span>
    <div class="pallet-table-batch__actions">
      <button type="button" class="pallet-link-button"><span>Mark prepaid</span></button>
      <button type="button" class="pallet-link-button"><span>Export</span></button>
      <button type="button" class="pallet-button-icon pallet-button-icon--transparent" aria-label="More bulk actions"><span class="pallet-icon" aria-hidden="true">more_vert</span></button>
    </div>
  </div>
  <div class="pallet-table-wrap">
    <table class="pallet-table">
      <thead><tr>
        <th scope="col" class="is-check"><label class="pallet-checkbox"><input type="checkbox" aria-label="Select all rows"></label></th>
        <th scope="col" aria-sort="none"><button type="button" class="pallet-table__sort">Pincode</button></th>
        <th scope="col" class="is-number">Carriers</th>
      </tr></thead>
      <tbody><tr>
        <td class="is-check"><label class="pallet-checkbox"><input type="checkbox" aria-label="Select 560034"></label></td>
        <td><a href="/pincodes/560034">560034</a></td>
        <td class="is-number">5 of 8</td>
      </tr></tbody>
    </table>
  </div>
</div>
```

## Related

- [Pagination](https://pallet.mayankjaindesign.com/components/pagination.html)

  Use pagination right under a long table.
- Covered

  [Status badge](https://pallet.mayankjaindesign.com/components/status-badge.html)

  Use a status badge for a state in a table cell.
- 1. Add a site

  [List](https://pallet.mayankjaindesign.com/components/list.html)

  Use a list for a few simple items.
