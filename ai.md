# Using Pallet with AI

The full guide with live examples is at https://pallet.mayankjaindesign.com/ai.html

AI tools such as Claude, Cursor and v0 can draft screens with Pallet. They need to know where Pallet lives and which rules to follow, and the prompt on this page tells them both.

- Claude
- Cursor

## Copy the prompt

Paste this at the start of a new chat. Then replace the last line with the screen you want.

- The prompt asks the tool to read the guides and list the rules it will follow before it writes any code. If the list is missing, stop the tool and ask for it.
- It also asks for a table at the end, so you can see which parts of the screen came from Pallet.

```html
Use the Pallet design system to build this screen.

Before you write any code:
1. Read https://pallet.mayankjaindesign.com/llms-full.txt. It has every Pallet rule and every component guide in one file. If you can't open it, read the guide for each component you use, at https://pallet.mayankjaindesign.com/components/<name>.md, such as https://pallet.mayankjaindesign.com/components/table.md.
2. List every Pallet component you will use, the guide you read for it, and the rules from that guide that apply to this screen.
3. When Pallet has no component for something, say so, and name the guide you checked first.

Load the fonts IBM Plex Sans and Material Symbols Outlined from Google Fonts. Then load these stylesheets in this order:
https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.3/dist/tokens.css
https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.3/dist/typography.css
https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.3/dist/actions.css
https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.3/dist/components.css

If the screen has a button group, a dropdown, a parent checkbox, tabs, a selectable table, a menu, a modal or a drawer, also load these scripts once:
https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.3/dist/button-group.js
https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.3/dist/dropdown.js
https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.3/dist/checkbox.js
https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.3/dist/tabs.js
https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.3/dist/table.js
https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.3/dist/overlay.js
https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.3/dist/menu.js

If you build with React, Vue or another framework, follow the section "Use Pallet in React and other frameworks" in llms-full.txt. Use Pallet's markup and scripts, and don't rebuild their behaviour yourself.

Follow these rules:
- Use Pallet's tokens for every colour, space and corner radius, such as var(--pallet-surface-action). Don't add new hex colours, sizes or fonts.
- Load Pallet's stylesheets before your own, and change a Pallet component only through your own class on it. Change the container around a component, not its size, padding or colour.
- If the screen has a side nav, put it and the main area in <div class="pallet-app-shell"> so the nav fills the window height.
- Follow the rules in each component guide. For example, each area of a page has only one filled button, and four options or fewer use radio buttons instead of a dropdown.

When you finish, end with a table of every part of the screen, saying for each one whether it is a Pallet component, a Pallet component whose behaviour you rebuilt, or something you made yourself.

The screen I want: [describe the screen here]
```

## Describe the screen

Name the page, what it shows and the actions people take on it. For example, you could write: a Carriers page with a table of carriers, a search field, and Import CSV and Add carrier buttons in the header.

A short request such as "a carriers page" leaves the tool to guess what belongs on it. The more of the real screen you describe, the less you have to fix afterwards.

## What a good result looks like

### A Carriers page header

Add carrier is the only filled button, because the button guide gives each area of a page one main action. Import CSV is outlined, and both labels say what happens when they are clicked.

## Check what it made

AI tools follow the guides most of the time, but they still slip. Look for these things before you use the result.

- Each area of the page has no more than one filled button.
- Button labels are in sentence case and say what happens, such as Add carrier.
- Every button icon has an `aria-label` that names its action.
- The CSS uses `var(--pallet-...)` tokens and has no new hex colours.
- The tool listed the guides it read before it wrote code. If the list is missing, ask for it before you go on.
- The tool ended with a table of each part of the screen, so you know which parts it built itself and should review closely.

## The file for AI tools

- [llms-full.txt](https://pallet.mayankjaindesign.com/llms-full.txt) has every rule and every component guide in one plain text file. One read gives an AI tool everything, so the prompt points to this file first.
- [llms.txt](https://pallet.mayankjaindesign.com/llms.txt) is the short version. It lists the stylesheets, the main rules, when to use each component, and every token.
- Each guide also has a plain text copy next to it, such as [components/table.md](https://pallet.mayankjaindesign.com/components/table.md). These copies leave out the menus and live examples, so a tool reads only the rules and the code.
- All of these files are rebuilt from the guides with every release, so they always match the version on this site.

## What is missing in this version

- Version 0.1 has code for all 33 components, but it doesn't have a date picker, a tooltip, charts or a file upload yet.
- When a screen needs one of these, the tool builds it from Pallet's tokens on its own.
- That is why the prompt asks the tool to say which parts it made, so you know what to review closely.
