"""Icons of the Choutes Project applications: one family (rounded square, soft gradient, white
symbol), each in its own colour. Software coral, Drivers blue, Cleaner green, Welcome purple, Reset System red."""
from pathlib import Path
BASE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<linearGradient id="gloss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".28"/><stop offset=".5" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="{shadow}" flood-opacity=".45"/></filter>
</defs>
<rect x="24" y="24" width="464" height="464" rx="108" fill="url(#bg)"/>
<rect x="24" y="24" width="464" height="464" rx="108" fill="url(#gloss)"/>
<rect x="25" y="25" width="462" height="462" rx="107" fill="none" stroke="#FFFFFF" stroke-opacity=".18" stroke-width="2"/>
<g filter="url(#sh)">{glyph}</g>
</svg>"""
W = 'fill="#FFFFFF"'
icons = {
 # Software: four app tiles; the fourth is a download arrow.
 "choutes-store": dict(c1="#FF8A5B", c2="#E8336D", shadow="#7A1238", glyph=f"""
<rect x="132" y="132" width="104" height="104" rx="28" {W}/>
<rect x="276" y="132" width="104" height="104" rx="28" {W} opacity=".92"/>
<rect x="132" y="276" width="104" height="104" rx="28" {W} opacity=".92"/>
<circle cx="328" cy="328" r="56" {W}/>
<path d="M328 296 V352 M304 330 L328 354 L352 330" fill="none" stroke="#EC4F67" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>"""),
 # Drivers: a chip with pins and a bolt.
 "choutes-drivers": dict(c1="#3FC8F0", c2="#2556E0", shadow="#0E2A7A", glyph=f"""
<g fill="none" stroke="#FFFFFF" stroke-width="18" stroke-linecap="round">
<path d="M206 118 V150 M256 118 V150 M306 118 V150 M206 362 V394 M256 362 V394 M306 362 V394"/>
<path d="M118 206 H150 M118 256 H150 M118 306 H150 M362 206 H394 M362 256 H394 M362 306 H394"/>
</g>
<rect x="150" y="150" width="212" height="212" rx="40" {W}/>
<path d="M268 186 L214 266 H252 L240 326 L298 240 H258 Z" fill="#2B6BE6"/>"""),
 # Cleaner: three sparkles.
 "choutes-cleaner": dict(c1="#4ADE9B", c2="#0E9A82", shadow="#0B5A48", glyph=f"""
<path d="M222 120 C232 196 250 214 326 224 C250 234 232 252 222 328 C212 252 194 234 118 224 C194 214 212 196 222 120 Z" {W}/>
<path d="M340 262 C346 304 356 314 398 320 C356 326 346 336 340 378 C334 336 324 326 282 320 C324 314 334 304 340 262 Z" {W} opacity=".95"/>
<path d="M346 120 C350 146 356 152 382 156 C356 160 350 166 346 192 C342 166 336 160 310 156 C336 152 342 146 346 120 Z" {W} opacity=".9"/>"""),
 # Welcome: the mascot waves hello.
 "choutes-welcome": dict(c1="#C084FC", c2="#6D28D9", shadow="#3B0F80", glyph="""
<g fill="none" stroke="#FFFFFF" stroke-width="26" stroke-linecap="round" stroke-linejoin="round">
<path d="M248 236 L248 330"/><path d="M248 258 L206 314"/><path d="M248 258 L300 226 L318 168"/>
<path d="M248 330 L222 404"/><path d="M248 330 L276 404"/>
</g>
<circle cx="248" cy="178" r="50" fill="#FFFFFF"/>"""),
 # Reset System: a circular arrow around a small sparkle (fresh start), in red and orange.
 "choutes-reset": dict(c1="#FF9A4D", c2="#E5334B", shadow="#7A1424", glyph=f"""
<path d="M366 196 A124 124 0 1 0 380 270" fill="none" stroke="#FFFFFF" stroke-width="34" stroke-linecap="round"/>
<path d="M392 120 L398 214 L304 200 Z" {W} stroke="#FFFFFF" stroke-width="10" stroke-linejoin="round"/>
<path d="M256 206 C262 238 272 248 304 254 C272 260 262 270 256 302 C250 270 240 260 208 254 C240 248 250 238 256 206 Z" {W}/>"""),
}
out = Path("out"); out.mkdir(exist_ok=True)
for name, v in icons.items():
    (out / f"{name}.svg").write_text(BASE.format(**v))
print("ok")
