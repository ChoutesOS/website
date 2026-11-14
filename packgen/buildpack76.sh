#!/bin/bash
set -e
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-76
rm -rf "$P"; mkdir -p "$P"
cd /home/claude/v5
python3 packgen/mkoverlay2.py pkgs p74,p75 choutes-pkgs "$P"
python3 packgen/mkoverlay2.py iso p74,p75 choutesos-iso "$P"
python3 packgen/mkoverlay2.py cal p74,p75 choutesos-calamares-config "$P"
install -m755 packgen/pack76.sh "$P/pack76.sh"
! grep -q 'choutesos-calamares-config/PKGBUILD' "$P"/changes/*.list
