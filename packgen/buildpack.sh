#!/bin/bash
# Builds the pack folder from the working clones.
set -e
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-70e
rm -rf "$P"; mkdir -p "$P"
cd /home/claude/v5
python3 packgen/mkoverlay.py pkgs ec51f8b choutes-pkgs "$P" >/dev/null
python3 packgen/mkoverlay.py iso HEAD~1 choutesos-iso "$P" >/dev/null
python3 packgen/mkoverlay.py cal HEAD~1 choutesos-calamares-config "$P" >/dev/null
install -m755 packgen/pack70e.sh "$P/pack70e.sh"
echo "$P"
# The PKGBUILD of the installer package differs on GitHub: it is edited in place, not replaced.
f="$P/changes/choutes-pkgs.list"
sed -i -E 's#^M [0-9a-f]+ (packages/choutesos-calamares-config/PKGBUILD)$#E - \1#' "$f"
grep -q '^E - packages/choutesos-calamares-config/PKGBUILD$' "$f"
rm -f "$P/overlay/choutes-pkgs/packages/choutesos-calamares-config/PKGBUILD"
