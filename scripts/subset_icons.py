"""Run after build_site.py and build_templates.py.

The site loads only the Material Symbols icons its pages use, which keeps the
icon font small. This script finds every icon name in the built pages and
scripts, then adds them to the font link in each page. Code examples keep the
full font link, because people copy those into their own projects.
"""
import glob, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
pages = glob.glob("*.html") + glob.glob("*/*.html")
names = set()
for f in pages:
    t = re.sub(r"<pre.*?</pre>", "", open(f).read(), flags=re.S)
    names.update(m.group(1).strip() for m in re.finditer(r'class="[^"]*\bpallet-icon\b[^"]*"[^>]*>([a-z_0-9]+)<', t))
for f in glob.glob("dist/*.js") + glob.glob("assets/*.js") + glob.glob("waybill/assets/*.js"):
    t = open(f).read()
    names.update(re.findall(r'pallet-icon[^>]*>([a-z_0-9]+)<', t))
    names.update(re.findall(r'textContent\s*=[^;]*?"([a-z_0-9]+)"', t))
    # Helpers in waybill/assets/viewer.js, such as icon("arrow_back") and device("tablet", "tablet", ...).
    names.update(re.findall(r'\bicon\("([a-z_0-9]+)"\)', t))
    names.update(re.findall(r'\bdevice\("[^"]+",\s*"([a-z_0-9]+)"', t))
# Icons that scripts swap in, such as the open and closed menu icon.
names.update({"menu", "close", "keyboard_arrow_up", "keyboard_arrow_down"})
names.discard("")
names.discard("Copied")
icon_list = ",".join(sorted(names))
link = re.compile(r'(<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2\?family=Material\+Symbols\+Outlined:opsz,wght,FILL,GRAD@20,400,0\.\.1,0)(?:&amp;|&)?(?:icon_names=[a-z_0-9,]*)?(?:&amp;|&)?(display=block)?(">)')
for f in pages:
    t = open(f).read()
    n = link.sub(lambda m: f'{m.group(1)}&icon_names={icon_list}&display=block{m.group(3)}', t, count=1)
    if n != t:
        open(f, "w").write(n)
print(f"icons subset: {len(names)} icons")
