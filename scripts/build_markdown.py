"""Run after build_site.py.

Writes a plain Markdown copy of every guide next to its page, such as
components/table.md, and joins them all into llms-full.txt. The copies keep
the written rules and the code, and leave out menus, live examples and icons,
so AI tools read only what they need.
"""
import os, re, sys
from bs4 import BeautifulSoup
from markdownify import markdownify

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
os.chdir(os.path.join(ROOT, "scripts"))
import build_site as B  # noqa: E402
os.chdir(ROOT)

SITE = B.SITE
DROP = [".stage", ".anatomy-figure", ".pallet-icon", ".code-head", ".site-footer", "script", "style", "img", "svg",
        ".guide-bar", ".related-demo", ".pallet-visually-hidden", ".use-result", ".use-ai__result", ".mock-row", ".thumbs"]


def to_markdown(path):
    soup = BeautifulSoup(open(path).read(), "lxml")
    main = soup.select_one("#main")
    for sel in DROP:
        for el in main.select(sel):
            el.decompose()
    # Each related guide becomes one line: its link, then the sentence on when to use it.
    for item in main.select(".related-item"):
        link, text = item.select_one("a"), item.select_one("p")
        if link:
            item.clear()
            item.append(link)
            if text:
                item.append(": " + text.get_text(" ", strip=True))
    # Script samples read as "English: text".
    for name in main.select(".script-row__name"):
        name.string = name.get_text() + ": "
    # Links point at the live site, so they still work when the text is read elsewhere.
    base = os.path.dirname(path)
    for a in main.select("a[href]"):
        h = a["href"]
        if not re.match(r"^(https?:|mailto:|#)", h):
            h = os.path.normpath(os.path.join(base, h)).replace(os.sep, "/")
            a["href"] = f"{SITE}/{h}"
    md = markdownify(str(main), heading_style="ATX", bullets="-", code_language="html")
    md = re.sub(r"\n{3,}", "\n\n", md).strip()
    url = f"{SITE}/{path}"
    first, _, rest = md.partition("\n")
    return f"{first}\n\nThe full guide with live examples is at {url}\n{rest}\n"


def main():
    pages = [href for _, links in B.NAV for _, href in links]
    parts = []
    for href in pages:
        if not os.path.exists(href):
            continue
        md = to_markdown(href)
        with open(href[:-5] + ".md", "w") as f:
            f.write(md)
        # In the joined file every guide sits one level down, under its own ## heading.
        parts.append(re.sub(r"^(#+) ", lambda m: "#" + m.group(1) + " ", md, flags=re.M))
    short = open("llms.txt").read()
    tokens_at = short.find("\n## Tokens")
    head, tokens = (short[:tokens_at], short[tokens_at:]) if tokens_at >= 0 else (short, "")
    intro = ("\n## How to use this file\n\nThis file holds every Pallet rule and component guide. Read the guide for each "
             "component before you use it. Before you write code, list the components you will use and the rules from "
             "their guides that apply to your screen.\n")
    full = head.rstrip() + "\n" + intro + "\n# Guides\n\n" + "\n---\n\n".join(parts) + tokens
    with open("llms-full.txt", "w") as f:
        f.write(full)
    print(f"markdown: {len(parts)} guides, llms-full.txt {len(full) // 1024} KB")


if __name__ == "__main__":
    main()
