#!/usr/bin/env python3
"""The mouse pointer of the websites: the Choutes cursors (Choutes, the dark look), the cursor theme
of Choutes Project.

make-cursors.py CURSOR_THEME   (the folder Choutes-Cursors of choutes-cursors, with cursors_scalable)

The SVG cursors of the theme (24 px, the size used by Choutes Project) are put into site7.css between
the cursor markers as data URIs, with the hotspots of their metadata.json. Busy cursors use their
first frame. Choutes Project cursors: CC-BY-SA-4.0.
"""
import json, pathlib, re, sys, urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
SRC = pathlib.Path(sys.argv[1]) / "cursors_scalable"
NAMES = ["default", "pointer", "grab", "grabbing", "text", "help", "progress", "move", "not-allowed"]
BEGIN, END = "/* ---- cursors (begin) */", "/* ---- cursors (end) */"

out = HERE / "cursors"
out.mkdir(exist_ok=True)
for old in out.glob("*.svg"):
    old.unlink()
lines = []
for name in NAMES:
    meta = json.loads((SRC / name / "metadata.json").read_text(encoding="utf-8"))[0]
    svg = (SRC / name / meta["filename"]).read_text(encoding="utf-8")
    if 'width="24" height="24"' not in svg:
        sys.exit(f"make-cursors: {name} is not a 24 px cursor")
    svg = re.sub(r">\s+<", "><", svg.strip())
    (out / f"{name}.svg").write_text(svg + "\n", encoding="utf-8")
    uri = "data:image/svg+xml," + urllib.parse.quote(svg.replace('"', "'"), safe=" /:=';,.-")
    x, y = round(meta["hotspot_x"]), round(meta["hotspot_y"])
    lines.append(f'  --cur-{name}: url("{uri}") {x} {y}, {name};')
(out / "README.txt").write_text(
    "The Choutes cursors (Choutes, the dark look) of Choutes Project, from the package choutes-cursors.\n"
    "Licensed under CC-BY-SA-4.0.\n", encoding="utf-8")

block = (BEGIN + "\n/* The mouse pointer of Choutes Project: the Choutes cursors, CC-BY-SA-4.0 (made by make-cursors.py). */\n:root {\n" + "\n".join(lines) + "\n}\n"
         "html { cursor: var(--cur-default); }\n"
         ":where(p, li, h1, h2, h3, h4, h5, h6, td, th, dd, dt, blockquote, figcaption, pre, code, kbd) { cursor: var(--cur-text); }\n"
         ":where(input:not([type]), input[type=text], input[type=search], input[type=email], input[type=url], input[type=number], textarea, [contenteditable=true]) { cursor: var(--cur-text); }\n"
         ":where(a[href], button, summary, select, label[for], [role=button], input[type=checkbox], input[type=radio], input[type=submit], input[type=button], input[type=range]) { cursor: var(--cur-pointer); }\n"
         ":where(a[href], button, summary, label[for], [role=button]) :where(*) { cursor: inherit; }\n"
         ":where(button:disabled, input:disabled, select:disabled) { cursor: var(--cur-default); }\n"
         + END)
css_path = HERE / "site7.css"
css = css_path.read_text(encoding="utf-8")
if BEGIN not in css:
    sys.exit("make-cursors: site7.css has no cursor markers")
css = css[:css.index(BEGIN)] + block + css[css.index(END) + len(END):]
css_path.write_text(css, encoding="utf-8")
print("cursors:", ", ".join(NAMES))
