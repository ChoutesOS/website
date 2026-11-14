#!/bin/bash
set -e
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-77
rm -rf "$P" "$P.zip"; mkdir -p "$P"
cd /home/claude/v5
python3 packgen/mkoverlay2.py pkgs p75,p76 choutes-pkgs "$P"
python3 packgen/mkoverlay2.py iso p75,p76 choutesos-iso "$P"
python3 packgen/mkoverlay2.py cal p75,p76 choutesos-calamares-config "$P"
# applications.yaml is edited in place by edit-yaml.py (a computer may have another XanMod version).
sed -i -E 's#^M [^ ]+ profile/applications.yaml$#E - profile/applications.yaml#' "$P/changes/choutesos-iso.list"
rm -f "$P/overlay/choutesos-iso/profile/applications.yaml"
grep -q '^E - profile/applications.yaml$' "$P/changes/choutesos-iso.list"
! grep -q 'choutesos-calamares-config/PKGBUILD' "$P"/changes/*.list
install -m755 packgen/pack77.sh "$P/pack77.sh"
install -m755 packgen/p77/edit-yaml.py "$P/edit-yaml.py"
cd "$(dirname "$P")" && zip -qr "$(basename "$P").zip" "$(basename "$P")"
wc -l "$P"/changes/*.list; du -sh "$P.zip"
