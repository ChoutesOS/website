#!/bin/bash
set -e
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-75
rm -rf "$P"; mkdir -p "$P"
cd /home/claude/v5
python3 packgen/mkoverlay.py pkgs p74 choutes-pkgs "$P"
python3 packgen/mkoverlay.py iso p74 choutesos-iso "$P"
python3 packgen/mkoverlay.py cal p74 choutesos-calamares-config "$P"
install -m755 packgen/pack75.sh "$P/pack75.sh"
! grep -q 'choutesos-calamares-config/PKGBUILD' "$P"/changes/*.list
