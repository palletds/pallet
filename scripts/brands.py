"""Brand icons for links to other products. The files in assets/brands are the brands' own marks."""
import re
from pathlib import Path

BRANDS = Path(__file__).resolve().parent.parent / "assets" / "brands"
# Figma's file is its full-colour icon; the rest are single-colour marks that take the text colour.
VIEWBOX = {"figma": "312 340 400 600"}
COLOUR = {"claude": "#D97757"}


def brand(name, size=20):
    svg = (BRANDS / f"{name}.svg").read_text().strip()
    svg = re.sub(r"<svg[^>]*?>", "", svg, count=1)
    vb = VIEWBOX.get(name) or re.search(r'viewBox="([^"]+)"', (BRANDS / f"{name}.svg").read_text()).group(1)
    fill = COLOUR.get(name, "currentColor")
    w = round(size * float(vb.split()[2]) / float(vb.split()[3]), 2)
    return (f'<svg class="brand-icon" xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{size}" '
            f'fill="{fill}" aria-hidden="true" focusable="false">{svg}')
