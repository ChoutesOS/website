#!/bin/bash
set -e
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-78
rm -rf "$P" "$P.zip"; mkdir -p "$P"
cd /home/claude/v5
python3 packgen/mkoverlay2.py pkgs p76,p77 choutes-pkgs "$P"
python3 packgen/mkoverlay2.py iso p76,p77 choutesos-iso "$P"
python3 packgen/mkoverlay2.py cal p76,p77 choutesos-calamares-config "$P"
# applications.yaml is edited in place by edit-yaml.py (a computer may have another XanMod version).
sed -i -E 's#^M [^ ]+ profile/applications.yaml$#E - profile/applications.yaml#; s#^A - profile/applications.yaml$#E - profile/applications.yaml#' "$P/changes/choutesos-iso.list"
rm -f "$P/overlay/choutesos-iso/profile/applications.yaml"
grep -q '^E - profile/applications.yaml$' "$P/changes/choutesos-iso.list"
! grep -q 'choutesos-calamares-config/PKGBUILD' "$P"/changes/*.list
# Files that are new since pack 76: a computer that ran pack 77 has them in the version of pack 77.
python3 - "$P" <<'PY'
import hashlib, subprocess, sys
from pathlib import Path
P = Path(sys.argv[1])
for src, name in (("pkgs", "choutes-pkgs"), ("iso", "choutesos-iso"), ("cal", "choutesos-calamares-config")):
    lst = P / "changes" / f"{name}.list"
    out = []
    for line in lst.read_text().splitlines():
        st, h, path = line.split(" ", 2)
        if st == "A":
            r = subprocess.run(["git", "-C", f"/home/claude/v5/{src}", "show", f"p77:{path}"], capture_output=True)
            if r.returncode == 0:
                h = hashlib.sha256(r.stdout).hexdigest()
        out.append(f"{st} {h} {path}")
    lst.write_text("\n".join(out) + "\n")
PY
install -m755 packgen/pack78.sh "$P/pack78.sh"
install -m755 packgen/p78/edit-yaml.py "$P/edit-yaml.py"
install -m755 packgen/p78/edit-yaml-77.py "$P/edit-yaml-77.py"
cd "$(dirname "$P")" && zip -qr "$(basename "$P").zip" "$(basename "$P")"
wc -l "$P"/changes/*.list; du -sh "$P.zip"
