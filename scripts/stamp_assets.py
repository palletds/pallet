"""Run last, after build_site.py, build_templates.py and subset_icons.py.

Adds a short version stamp, such as site.css?v=3f9a1c2b, to every local
stylesheet and script a page loads. The stamp changes whenever the file
changes, so browsers fetch the new file instead of using an old copy.
"""
import glob, hashlib, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
ref = re.compile(r'((?:href|src)=")([^"?#]+\.(?:css|js))(?:\?v=[0-9a-f]+)?(")')
pages = glob.glob("*.html") + glob.glob("*/*.html")
count = 0
for page in pages:
    base = os.path.dirname(page)
    text = open(page).read()
    def stamp(m):
        global count
        url = m.group(2)
        if url.startswith(("http:", "https:", "//")):
            return m.group(0)
        path = url.lstrip("/") if url.startswith("/") else os.path.normpath(os.path.join(base, url))
        if not os.path.isfile(path):
            return m.group(0)
        count += 1
        h = hashlib.sha256(open(path, "rb").read()).hexdigest()[:8]
        return f"{m.group(1)}{url}?v={h}{m.group(3)}"
    new = ref.sub(stamp, text)
    if new != text:
        open(page, "w").write(new)
print(f"stamped {count} links")
