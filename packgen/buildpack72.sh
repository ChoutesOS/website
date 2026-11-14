#!/bin/bash
set -e
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-72
rm -rf "$P"; mkdir -p "$P"
cd /home/claude/v5
python3 packgen/mkoverlay.py pkgs p71b choutes-pkgs "$P"
python3 packgen/mkoverlay.py iso p71b choutesos-iso "$P"
python3 packgen/mkoverlay.py cal p71b choutesos-calamares-config "$P"
install -m755 packgen/pack72.sh "$P/pack72.sh"
! grep -q 'choutesos-calamares-config/PKGBUILD\|applications.yaml' "$P"/changes/*.list
