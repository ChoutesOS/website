#!/bin/bash
set -e
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-71c
rm -rf "$P"; mkdir -p "$P"
cd /home/claude/v5
python3 packgen/mkoverlay.py pkgs p70e choutes-pkgs "$P"
python3 packgen/mkoverlay.py iso p70e choutesos-iso "$P"
python3 packgen/mkoverlay.py cal p70e choutesos-calamares-config "$P"
install -m755 packgen/pack71c.sh "$P/pack71c.sh"
! grep -q 'choutesos-calamares-config/PKGBUILD' "$P/changes/choutes-pkgs.list"
# The manifest has the XanMod version of this computer: edited in place, not replaced.
f="$P/changes/choutesos-iso.list"
sed -i -E 's#^M [0-9a-f]+ (profile/applications.yaml)$#E - \1#' "$f"
grep -q '^E - profile/applications.yaml$' "$f"
rm -f "$P/overlay/choutesos-iso/profile/applications.yaml"
