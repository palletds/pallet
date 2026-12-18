# Using Pallet

The full guide with live examples is at https://pallet.mayankjaindesign.com/start.html

Pallet is a design system for enterprise software that runs fulfillment, such as carriers, rate cards and warehouses. This page shows what is in it, and how to use it in Figma, in code and with AI tools.

## What is in this version

- Version 0.1 has the foundations, which are colour, typography, and spacing and size.
- It has 33 components in seven families: actions, inputs, selection, navigation, feedback, data display and overlays.
- Every component has a guide with live examples, and CSS you can use in your own pages today.
- The Waybill screens on this site are built only from these components, so they show how the parts fit together.

## Use Pallet in Figma

- Open the [Pallet Figma file](https://www.figma.com/design/ME7OKQgKS7rRMrIN3tU7XL/Pallet-Design-System) to see every component, its variants and its guide.
- Read the Start here page in the file first. It shows where everything is and how the component pages are laid out.
- Duplicate the whole file into your drafts, or turn it on as a library for your team.
- Change components through their properties, such as Type, State and Label, and avoid detaching them, so your screens keep getting updates.
- Anything you change in your copy stays in your copy. The original file only changes when a new version of Pallet is released.

## Use Pallet in code

1. ### Link the stylesheets

   You don't need to install anything. Add the fonts and Pallet's stylesheets to the `<head>` of your page, starting with the tokens.

   ```html
   <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&display=swap">
   <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20,400,0..1,0">
   <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.2/dist/tokens.css">
   <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.2/dist/typography.css">
   <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.2/dist/actions.css">
   <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.2/dist/components.css">
   ```
2. ### Write HTML with Pallet's classes

   Every Waybill screen on this site is built this way, so you can open one and copy its markup.

   ```html
   <button type="button" class="pallet-button pallet-button--filled">
     <span class="pallet-icon" aria-hidden="true">add</span>
     <span>Add carrier</span>
   </button>
   ```
3. ### Add scripts for the parts that move

   Some components need a small script for keyboard and selection behaviour. Add the ones you use at the end of the `<body>`, from the same address as the stylesheets.

   ```html
   <script src="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.2/dist/tabs.js" defer></script>
   ```

   | Component | Script | What it does |
   | --- | --- | --- |
   | Button group | `button-group.js` | Moves between options with the arrow keys. |
   | Dropdown | `dropdown.js` | Turns a native select into Pallet's field and menu. |
   | Checkbox | `checkbox.js` | Keeps a parent checkbox in step with the options under it. |
   | Tabs | `tabs.js` | Moves between tabs with the arrow keys, Home and End. |
   | Table | `table.js` | Selects rows and shows the bulk action bar. |
   | Modal and drawer | `overlay.js` | Opens and closes the overlay, and moves focus into it. |
   | Menu button | `menu.js` | Opens a menu from a button, such as the account menu on the logo in the side nav. |

The version number in the address, such as `@v0.1.2`, keeps your screens on that release. Updates only reach your project when you change the number yourself.

## Use Pallet in React and other frameworks

- Pallet is CSS and a few small scripts, so it works in React, Vue, Svelte and Angular without a separate package.
- Load the stylesheets and scripts once, in the page that holds your app, such as `index.html`.
- Write Pallet's markup in your components. In React, use `className` instead of `class`.
- The scripts set up dropdowns, tabs, tables and checkbox groups on their own when your app adds them, so you don't need to call anything when a component appears.
- When your code changes a dropdown's value or options, call `Pallet.dropdown.update(select)` so the field shows the change. Pallet does this for you when someone picks an option.
- When your code checks table rows, call `Pallet.table.update(block)` so the header checkbox and the bulk action bar follow.
- Don't rebuild these components yourself. The scripts already handle the keyboard and screen readers.

```html
function ServiceField({ value, onChange }) {
  const select = useRef(null);
  // Show a value that was set in code, not picked from the menu.
  useEffect(() => { window.Pallet?.dropdown.update(select.current); }, [value]);
  return (
    <div className="pallet-input-field">
      <label className="pallet-label" htmlFor="service">Service type</label>
      <div className="pallet-dropdown">
        <div className="pallet-field">
          <select id="service" ref={select} value={value} onChange={(e) => onChange(e.target.value)}>
            <option value="surface">Surface</option>
            <option value="air">Air</option>
            <option value="express">Express</option>
            <option value="same-day">Same day</option>
            <option value="next-day">Next day</option>
          </select>
          <span className="pallet-icon" aria-hidden="true">keyboard_arrow_down</span>
        </div>
      </div>
    </div>
  );
}
```

## Use Pallet with an AI tool

You paste the prompt

Use the Pallet design system to build this screen.

Read https://pallet.mayankjaindesign.com/llms-full.txt first. Before you write code, list each Pallet component you'll use and the rules from its guide.

The screen I want: a Carriers page with a table of carriers, and Import CSV and Add carrier buttons in the header.

The tool builds it with Pallet

Claude, Cursor and v0 can all draft screens this way. [Using Pallet with AI](https://pallet.mayankjaindesign.com/ai.html) has the full prompt and a checklist for reviewing what the tool makes.

## Rules for using Pallet

- Use the semantic tokens in your own CSS, such as `var(--pallet-surface-action)`, instead of copying hex values. If a colour changes in a future version, your screens follow it.
- Don't edit Pallet's files. Load Pallet's stylesheets first and your own after them.
- To change a Pallet component, add your own class to it and style that, such as `.dl-nav.pallet-side-nav`, instead of relying on the order of the files.
- Don't change a component's size, padding or colour. Change the container around it.
- Keep one filled button per page, for the main action.
- Pair every status colour with a word, so the meaning never depends on colour alone.
- Write labels, titles and buttons in sentence case.
- Follow the guide for each component before you add your own variations.

## How Pallet changes

- Figma is the source for every value in Pallet. A change starts as an edit to a Figma variable or component.
- The change is then exported to the CSS files in the GitHub repository and released as a new version.
- Each release has a note on what was added, changed and fixed. The notes are on the Changelog page in the Figma file.

Only the Pallet team can change the Figma file or the repository.

## License

- Pallet is free for personal use and other noncommercial purposes, such as study, research, nonprofits and government work. This covers the Figma file, the CSS and the guides.
- Any commercial use needs a paid license. That includes using Pallet in a product you sell, in client work, or in a company's own tools.
- To buy a commercial license, email [mayankjain1717@gmail.com](mailto:mayankjain1717@gmail.com) with your company name and what you plan to build.
- The full terms are the [PolyForm Noncommercial License 1.0.0](https://github.com/palletds/pallet/blob/main/LICENSE), in the LICENSE file on GitHub.
