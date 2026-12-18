# Pallet

Pallet is a design system for enterprise software that runs fulfillment, such as carriers, rate cards and warehouses. This repository holds its documentation site and the CSS that other projects can link to.

The site lives at pallet.mayankjaindesign.com.

## Use Pallet in your project

Link the fonts and the stylesheets, pinned to a release:

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20,400,0..1,0">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.2/dist/tokens.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.2/dist/typography.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.2/dist/actions.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.2/dist/components.css">
```

Components that respond to clicks or keys need their script too. Add only the ones you use, such as:

```html
<script src="https://cdn.jsdelivr.net/gh/palletds/pallet@v0.1.2/dist/dropdown.js" defer></script>
```

The Using Pallet page on the site lists which component needs which script.

Don't edit these files in your own project. Override them in your own stylesheet instead.

## What is in this repository

- `dist/` holds what projects link to. The stylesheets are `tokens.css`, `typography.css`, `actions.css` and `components.css`. The scripts are `button-group.js`, `checkbox.js`, `dropdown.js`, `menu.js`, `overlay.js`, `table.js` and `tabs.js`.
- `tokens/figma-export.json` is the export of the Figma variables that `tokens.css` is built from.
- `scripts/build_tokens.py` turns that export into `tokens.css` and `typography.css`.
- `scripts/build_site.py` writes every page of the documentation site, including the guide text.
- `scripts/build_templates.py` writes the Waybill screens in `waybill/`.
- `index.html`, `foundations/`, `components/`, `waybill/` and `assets/` are the built site. `llms.txt` describes Pallet for AI tools.

## Change something

1. Change the variable or component in the Pallet Figma file first.
2. Update `tokens/figma-export.json` with the new values, or edit the guide text in `scripts/build_site.py`.
3. Run `python3 scripts/build_tokens.py`, then `cd scripts && python3 build_site.py`, then `cd .. && python3 scripts/build_templates.py && python3 scripts/subset_icons.py && python3 scripts/build_markdown.py && python3 scripts/stamp_assets.py`. The Markdown step writes a plain copy of each guide, such as `components/table.md`, and joins them into `llms-full.txt` for AI tools. The icon step limits the icon font to the icons the site uses, so pages load faster. The stamp step adds a version to each stylesheet and script link, so browsers always load the newest file.
4. Commit, then tag a release such as `v0.1.1` so projects can move to it when they are ready.

## Deploy

The site is static, so it needs no build step on Cloudflare Pages. Connect this repository, leave the build command empty and set the output directory to `/`. Then add the custom domain `pallet.mayankjaindesign.com` in the Pages project.

## License

Pallet is free for personal use and other noncommercial purposes under the PolyForm Noncommercial License 1.0.0. Any commercial use, such as in a product, in client work or in a company's own tools, needs a paid commercial license. To buy one, email mayankjain1717@gmail.com. The full terms are in `LICENSE`.
