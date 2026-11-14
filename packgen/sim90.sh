#!/bin/bash
# Simulation of pack 90 on a computer at the state after an earlier pack (BASE), with another XanMod pin
# and the work folder and local AUR index under their earlier names.
set -e
R=/var/tmp/sim90; rm -rf "$R"; mkdir -p "$R/home"
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-90
W="$R/home/choutesos-work/v5"; mkdir -p "$W/src" "$W/state"
for pair in "pkgs:choutes-pkgs" "iso:choutesos-iso" "cal:choutesos-calamares-config"; do
  IFS=: read -r src name <<<"$pair"
  git clone -q /home/claude/v5/$src "$W/src/$name"
  git -C "$W/src/$name" checkout -q -B v5-test "${BASE:-p89}"
done
# This computer kept an older XanMod after a failed download.
y="$W/src/choutesos-iso/profile/applications.yaml"
sed -i -E 's/(\{base: linux-xanmod-linux-bin-x64v2, version: )[^,]+,/\17.2.14-1,/' "$y"
git -C "$W/src/choutesos-iso" -c user.name=x -c user.email=x@x commit -qam "chore(image): XanMod 7.2.14-1"
marks="apply p70e p71 p72 p73 p74 p75 p76 checks packages iso"
case "${BASE:-p89}" in p77) marks="${marks} p77" ;; p78) marks="${marks} p77 p78" ;; p79) marks="${marks} p77 p78 p79" ;; p80) marks="${marks} p77 p78 p79 p80" ;; p81) marks="${marks} p77 p78 p79 p80 p81" ;; p82) marks="${marks} p77 p78 p79 p80 p81 p82" ;; p83) marks="${marks} p77 p78 p79 p80 p81 p82 p83" ;; p84) marks="${marks} p77 p78 p79 p80 p81 p82 p83 p84" ;; p85) marks="${marks} p77 p78 p79 p80 p81 p82 p83 p84 p85" ;; p86) marks="${marks} p77 p78 p79 p80 p81 p82 p83 p84 p85 p86" ;; p87) marks="${marks} p77 p78 p79 p80 p81 p82 p83 p84 p85 p86 p87" ;; p88) marks="${marks} p77 p78 p79 p80 p81 p82 p83 p84 p85 p86 p87 p88" ;; p89) marks="${marks} p77 p78 p79 p80 p81 p82 p83 p84 p85 p86 p87 p88 p89" ;; esac
for m in ${marks}; do touch "$W/state/$m.done"; done
lr="$R/home/choutesos-work/localrepo/x86_64"; mkdir -p "$lr"
# The index of the local AUR repository under its earlier name, as earlier packs made it.
: > "$lr/choutesos-local.db.tar.zst"; ln -s choutesos-local.db.tar.zst "$lr/choutesos-local.db"
: > "$lr/choutesos-local.files.tar.zst"; ln -s choutesos-local.files.tar.zst "$lr/choutesos-local.files"
python3 "$(git -C "$W/src/choutesos-iso" rev-parse --show-toplevel)/scripts/manifest.py" "$y" aur | while read -r b v pkgs; do
  for p in $pkgs; do touch "$lr/$p-$v-x86_64.pkg.tar.zst"; done
done
(cd "$R" && unzip -q "$P.zip" && mv choutes-pack-90 pack)
id simuser >/dev/null 2>&1 || useradd -m simuser
chown -R simuser "$R"
run() { su simuser -c "export HOME=$R/home PATH=/home/claude/v5/packgen/simbin:\$PATH CHOUTES_SIM=1; cd \$HOME && bash $R/pack/pack90.sh" 2>&1; }
run; echo "=== second run"; run | tail -8
