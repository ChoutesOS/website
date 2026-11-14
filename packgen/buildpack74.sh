#!/bin/bash
set -e
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-74
rm -rf "$P"; mkdir -p "$P"
cd /home/claude/v5
python3 packgen/mkoverlay.py pkgs p73 choutes-pkgs "$P"
python3 packgen/mkoverlay.py iso p73 choutesos-iso "$P"
python3 packgen/mkoverlay.py cal p73 choutesos-calamares-config "$P"
install -m755 packgen/pack74.sh "$P/pack74.sh"
! grep -q 'choutesos-calamares-config/PKGBUILD' "$P"/changes/*.list
# The manifest keeps the XanMod version of this computer (edited in place by the pack).
sed -i -E 's#^M [0-9a-f]+ (profile/applications.yaml)$#E - \1#' "$P/changes/choutesos-iso.list"
grep -q '^E - profile/applications.yaml$' "$P/changes/choutesos-iso.list"
test -f "$P/overlay/choutesos-iso/profile/applications.yaml"
