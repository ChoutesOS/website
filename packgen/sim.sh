#!/bin/bash
# Simulation of pack 70 as a normal user under /var/tmp/sim70.
set -e
R=/var/tmp/sim70; rm -rf "$R"; mkdir -p "$R/remote" "$R/home"
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-70e
for pair in "pkgs:choutes-pkgs:ec51f8b" "iso:choutesos-iso:p70e~1" "cal:choutesos-calamares-config:p70e~1"; do
  IFS=: read -r src name base <<<"$pair"
  git clone -q /home/claude/v5/$src "$R/remote/$name"; git -C "$R/remote/$name" checkout -q -B main "$(git -C /home/claude/v5/$src rev-parse $base)"
done
# GitHub has a newer installer PKGBUILD than the mirror.
f="$R/remote/choutes-pkgs/packages/choutesos-calamares-config/PKGBUILD"
sed -i 's/^pkgrel=.*/pkgrel=23/; s/^_commit=.*/_commit=76dcdbf0000000000000000000000000000000000/' "$f"
git -C "$R/remote/choutes-pkgs" -c user.name=x -c user.email=x@x commit -qam "newer installer package"
lr="$R/home/choutesos-work/localrepo/x86_64"; mkdir -p "$lr"
python3 /home/claude/v5/iso/scripts/manifest.py /home/claude/v5/iso/profile/applications.yaml aur | while read -r b v pkgs; do
  [[ "$b" == linux-xanmod* ]] && continue
  for p in $pkgs; do touch "$lr/$p-$v-x86_64.pkg.tar.zst"; done
done
cp -r "$P" "$R/pack"
id simuser >/dev/null 2>&1 || useradd -m simuser
chown -R simuser "$R"
su simuser -c "export HOME=$R/home PATH=/home/claude/v5/packgen/simbin:\$PATH SIMREMOTE=$R/remote CHOUTES_SIM=1; cd \$HOME && bash $R/pack/pack70e.sh" 2>&1
