#!/bin/bash
set -e
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-73
rm -rf "$P"; mkdir -p "$P"
cd /home/claude/v5
python3 packgen/mkoverlay.py pkgs p72 choutes-pkgs "$P"
python3 packgen/mkoverlay.py iso p72 choutesos-iso "$P"
python3 packgen/mkoverlay.py cal p72 choutesos-calamares-config "$P"
install -m755 packgen/pack73.sh "$P/pack73.sh"
! grep -q 'choutesos-calamares-config/PKGBUILD' "$P"/changes/*.list
# The manifest keeps the XanMod version of this computer (edited in place by the pack).
sed -i -E 's#^M [0-9a-f]+ (profile/applications.yaml)$#E - \1#' "$P/changes/choutesos-iso.list"
grep -q '^E - profile/applications.yaml$' "$P/changes/choutesos-iso.list"
test -f "$P/overlay/choutesos-iso/profile/applications.yaml"
