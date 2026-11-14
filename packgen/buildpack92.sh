#!/bin/bash
set -e
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-92
rm -rf "$P" "$P.zip"; mkdir -p "$P"
cd /home/claude/v5
python3 packgen/mkoverlay2.py pkgs p76,p77,p78,p79,p80,p81,p82,p83,p84,p85,p86,p87,p88,p89,p90,p91 choutes-pkgs "$P"
python3 packgen/mkoverlay2.py iso p76,p77,p78,p79,p80,p81,p82,p83,p84,p85,p86,p87,p88,p89,p90,p91 choutesos-iso "$P"
python3 packgen/mkoverlay2.py cal p76,p77,p78,p79,p80,p81,p82,p83,p84,p85,p86,p87,p88,p89,p90,p91 choutesos-calamares-config "$P"
# applications.yaml is edited in place by edit-yaml.py (a computer may have another XanMod version).
sed -i -E 's#^M [^ ]+ profile/applications.yaml$#E - profile/applications.yaml#; s#^A - profile/applications.yaml$#E - profile/applications.yaml#' "$P/changes/choutesos-iso.list"
rm -f "$P/overlay/choutesos-iso/profile/applications.yaml"
grep -q '^E - profile/applications.yaml$' "$P/changes/choutesos-iso.list"
# The package of the installer pins the local commit of each computer (edit_calamares_pkgbuild):
# its earlier file is removed whatever it holds (*), the renamed one is set by the pack.
sed -i -E 's#^D [^ ]+ packages/choutesos-calamares-config/PKGBUILD$#D * packages/choutesos-calamares-config/PKGBUILD#' "$P/changes/choutes-pkgs.list"
grep -q '^D \* packages/choutesos-calamares-config/PKGBUILD$' "$P/changes/choutes-pkgs.list"
sed -i -E 's#^A [^ ]+ packages/choutes-calamares-config/PKGBUILD$#A * packages/choutes-calamares-config/PKGBUILD#' "$P/changes/choutes-pkgs.list"
grep -q '^A \* packages/choutes-calamares-config/PKGBUILD$' "$P/changes/choutes-pkgs.list"
# Files that are new since pack 76: a computer that ran pack 77, 78, or 79 has them in that version.
python3 - "$P" <<'PY'
import hashlib, subprocess, sys
from pathlib import Path
P = Path(sys.argv[1])
for src, name in (("pkgs", "choutes-pkgs"), ("iso", "choutesos-iso"), ("cal", "choutesos-calamares-config")):
    lst = P / "changes" / f"{name}.list"
    out = []
    for line in lst.read_text().splitlines():
        st, h, path = line.split(" ", 2)
        if st == "A" and h != "*":
            hs = set()
            for tag in ("p77", "p78", "p79", "p80", "p81", "p82", "p83", "p84", "p85", "p86", "p87", "p88", "p89", "p90", "p91"):
                r = subprocess.run(["git", "-C", f"/home/claude/v5/{src}", "show", f"{tag}:{path}"], capture_output=True)
                if r.returncode == 0:
                    hs.add(hashlib.sha256(r.stdout).hexdigest())
            if hs:
                h = ",".join(sorted(hs))
        out.append(f"{st} {h} {path}")
    lst.write_text("\n".join(out) + "\n")
PY
install -m755 packgen/pack92.sh "$P/pack92.sh"
install -m755 packgen/p78/edit-yaml.py "$P/edit-yaml.py"
install -m755 packgen/p78/edit-yaml-77.py "$P/edit-yaml-77.py"
install -m755 packgen/p87/edit-yaml-87.py "$P/edit-yaml-87.py"
install -m644 packgen/rename.py "$P/rename.py"
cd "$(dirname "$P")" && zip -qry "$(basename "$P").zip" "$(basename "$P")"
wc -l "$P"/changes/*.list; du -sh "$P.zip"
