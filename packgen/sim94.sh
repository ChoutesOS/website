#!/bin/bash
# Simulation of pack 94 on a computer after pack 92/93 (GitHub replaced by local bare repositories).
set -e
R=/var/tmp/sim94; rm -rf "$R"; mkdir -p "$R/home"
P=/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/choutes-pack-94
REM="$R/remote/Choutes-Project"; mkdir -p "$REM"
W="$R/home/choutes-work/v5"; mkdir -p "$W/src" "$W/state" "$W/repo/x86_64" "$W/iso-build/work/iso/arch" "$W/iso-build/out"
for pair in "pkgs:choutes-pkgs" "iso:choutesos-iso" "cal:choutesos-calamares-config"; do
  IFS=: read -r src name <<<"$pair"
  remote="${name/choutesos-/choutes-}"
  git clone -q --bare /home/claude/v5/$src "$REM/$remote.git"
  git -C "$REM/$remote.git" branch -f main p91
  git clone -q "$REM/$remote.git" "$W/src/$name"
  git -C "$W/src/$name" checkout -q -B v5-test p92
done
# The public repositories as they are now.
for n in choutes .github packages; do
  git clone -q --bare "/home/claude/choutes-project/$n" "$REM/$n.git"
done
touch "$W/state/p92.done" "$W/state/release-p93.done"
for p in choutes-app-base-5.2.0-8-any choutes-branding-5.0.3-2-any choutes-calamares-config-5.0.0-1-any choutes-cleaner-5.2.0-8-any \
         choutes-driver-manager-5.2.0-8-any choutes-keyring-20261101-2-any choutes-plasma-theme-0.13.0-7-any choutes-release-2026.11.14-1-any \
         choutes-settings-0.19.0-6-any choutes-store-5.2.0-8-any choutes-wallpapers-5.0.0-1-any choutes-welcome-5.2.0-8-any plasma-setup-6.8.2-9-x86_64; do
  echo x > "$W/repo/x86_64/$p.pkg.tar.zst"
done
printf 'linux-lts 6.18.63-2\nlinux-xanmod-linux-bin-x64v2 7.2.15-1\nmesa 1:26.0.2-1\nplasma-workspace 6.6.3-1\n' > "$W/iso-build/work/iso/arch/pkglist.x86_64.txt"
head -c 2000000 /dev/urandom > "$W/iso-build/out/choutes-project-2026.11.14-stable-x86_64.iso"
(cd "$W/iso-build/out" && sha256sum choutes-project-2026.11.14-stable-x86_64.iso > choutes-project-2026.11.14-stable-x86_64.iso.sha256)
(cd "$R" && unzip -q "$P.zip" && mv choutes-pack-94 pack)
id simuser >/dev/null 2>&1 || useradd -m simuser
chown -R simuser "$R"
run() { su simuser -c "export HOME=$R/home PATH=/home/claude/v5/packgen/sim94bin:/home/claude/v5/packgen/simbin:\$PATH CHOUTES_SIM=1 SIMREMOTE=$REM SIMLOG=$R/gh.log GIT_BASE=$R/remote; cd \$HOME && bash $R/pack/pack94.sh" 2>&1; }
run; echo "=== second run"; run | tail -12
echo "=== gh calls"; sort "$R/gh.log" | uniq -c | sort -rn | head -40
