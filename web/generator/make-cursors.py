#!/usr/bin/env python3
"""The mouse pointer of the websites: Bibata Modern Classic, the cursor theme of Choutes Project.

make-cursors.py BIBATA_SOURCE   (a clone of https://github.com/ful1e5/Bibata_Cursor)

Bibata Cursor (c) Abdulkaiz Khatri, GNU General Public License version 3. The SVG files of the
theme use placeholder colours that its build replaces; this script makes the same replacement as
render.json does for Bibata-Modern-Classic, writes the pointers to cursors/ (24 px, the size used
by Choutes Project), and puts them into site7.css between the cursor markers as data URIs.
"""
import pathlib, re, sys, urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
SRC = pathlib.Path(sys.argv[1])
SIZE = 24
COLOURS = {"#00FF00": "#000000", "#0000FF": "#FFFFFF", "#FF0000": "#000000"}   # Bibata-Modern-Classic
# CSS name: (SVG of the theme, hotspot on the 256 px canvas, from configs/normal/x.build.toml)
CURSORS = {
    "default":  ("svg/modern/left_ptr.svg", 55, 17),
    "pointer":  ("svg/modern/hand2.svg", 114, 18),
    "grab":     ("svg/modern/hand1.svg", 144, 79),
    "grabbing": ("svg/modern/grabbing.svg", 128, 66),
    "text":     ("svg/modern/xterm.svg", 128, 128),
    "help":     ("svg/modern/question_arrow.svg", 42, 86),
    "progress": ("svg/modern/left_ptr_watch/left_ptr_watch-01.svg", 55, 17),
    "move":     ("svg/modern/move.svg", 128, 128),
    "not-allowed": ("svg/modern/crossed_circle.svg", 128, 128),
}
BEGIN, END = "/* ---- cursors (begin) */", "/* ---- cursors (end) */"

out = HERE / "cursors"
out.mkdir(exist_ok=True)
lines = []
for name, (rel, hx, hy) in CURSORS.items():
    svg = (SRC / rel).read_text(encoding="utf-8")
    for a, b in COLOURS.items():
        svg = svg.replace(a, b)
    svg = re.sub(r'width="256" height="256"', f'width="{SIZE}" height="{SIZE}"', svg, count=1)
    svg = re.sub(r">\s+<", "><", svg.strip())
    (out / f"{name}.svg").write_text(svg + "\n", encoding="utf-8")
    uri = "data:image/svg+xml," + urllib.parse.quote(svg.replace('"', "'"), safe=" /:=';,.-")
    x, y = round(hx * SIZE / 256), round(hy * SIZE / 256)
    lines.append(f'  --cur-{name}: url("{uri}") {x} {y}, {name};')
(out / "README.txt").write_text(
    "Bibata Modern Classic, by Abdulkaiz Khatri: https://github.com/ful1e5/Bibata_Cursor\n"
    "Licensed under the GNU General Public License, version 3. Recoloured as the theme's own build does.\n",
    encoding="utf-8")

block = (BEGIN + "\n/* The mouse pointer of Choutes Project: Bibata Modern Classic by Abdulkaiz Khatri, GPL-3.0,\n"
         "   https://github.com/ful1e5/Bibata_Cursor (made by make-cursors.py). */\n:root {\n" + "\n".join(lines) + "\n}\n"
         "html { cursor: var(--cur-default); }\n"
         ":where(p, li, h1, h2, h3, h4, h5, h6, td, th, dd, dt, blockquote, figcaption, pre, code, kbd) { cursor: var(--cur-text); }\n"
         ":where(input:not([type]), input[type=text], input[type=search], input[type=email], input[type=url], input[type=number], textarea, [contenteditable=true]) { cursor: var(--cur-text); }\n"
         ":where(a[href], button, summary, select, label[for], [role=button], input[type=checkbox], input[type=radio], input[type=submit], input[type=button], input[type=range]) { cursor: var(--cur-pointer); }\n"
         ":where(a[href], button, summary, label[for], [role=button]) :where(*) { cursor: inherit; }\n"
         ":where(button:disabled, input:disabled, select:disabled) { cursor: var(--cur-default); }\n"
         + END)
css_path = HERE / "site7.css"
css = css_path.read_text(encoding="utf-8")
if BEGIN in css:
    css = css[:css.index(BEGIN)] + block + css[css.index(END) + len(END):]
else:
    anchor = "/* ---- tokens ---- */"
    css = css.replace(anchor, block + "\n\n" + anchor, 1)
css_path.write_text(css, encoding="utf-8")
print("cursors:", ", ".join(CURSORS))
