#!/usr/bin/env bash
# Choutes Project pack 93 (2026.11.14): the release of what pack 92 built.
#   1. the source repositories get their Choutes Project names on GitHub (choutes-iso,
#      choutes-calamares-config; GitHub keeps the old addresses working) and the local work
#      is pushed to main (only added commits);
#   2. the packages of pack 92 are signed with the Choutes Project key of this computer and
#      published as the choutes repository (choutes.db) of Choutes-Project/packages, with the
#      KDE Plasma version of the image as the released one;
#   3. the same packages, also under the earlier name (choutesos.db), in a separate test
#      release (repo-x86_64-test): a virtual machine with Choutes 2026.11.07 can try the
#      update from there. Computers of users keep reading the earlier repository until that
#      test has passed (next pack).
# Nothing is built again; the image of pack 92 is the release image.
set -uo pipefail

W="${CHOUTES_V5:-${HOME}/choutes-work/v5}"
SRC="${W}/src"
REPO="${W}/repo/x86_64"
STATE="${W}/state"
SIM="${CHOUTES_SIM:-0}"
REPOS=(choutes-pkgs choutesos-iso choutesos-calamares-config)
GH_REPO=Choutes-Project/packages

ok()   { echo "  OK    $*"; }
warn() { echo "  NOTE  $*"; }
fail() { echo "  FAIL  $*"; echo; echo "PACK 93 STOPPED (what was done before this line stays done; run the pack again to go on)"; exit 1; }
done_before() { [[ -f "${STATE}/$1.done" ]]; }
mark() { touch "${STATE}/$1.done"; }
step() { echo; echo "== $*"; }

# ---------------------------------------------------------------------------------------------
step "1. What pack 92 built"
(( EUID != 0 )) || fail "run this as your normal user, not as root"
for tool in git gh gpg repo-add bsdtar curl python3; do
  command -v "${tool}" >/dev/null || fail "${tool} is missing"
done
done_before p92 || fail "run pack 92 first (it builds the packages and the image)"
iso="$(ls -t "${W}"/iso-build/out/choutes-project-*-stable-x86_64.iso 2>/dev/null | head -1)"
[[ -f "${iso}" || "${SIM}" == 1 ]] || fail "the image of pack 92 is missing"
shopt -s nullglob
pkgs=("${REPO}"/*.pkg.tar.zst)
(( ${#pkgs[@]} >= 13 )) || fail "the packages of pack 92 are missing in ${REPO}"
for p in "${pkgs[@]}"; do [[ "$(basename "${p}")" == choutes-* || "$(basename "${p}")" == plasma-setup-* ]] \
  || fail "unexpected file in ${REPO}: $(basename "${p}")"; done
for r in "${REPOS[@]}"; do
  [[ "$(git -C "${SRC}/${r}" branch --show-current)" == v5-test ]] || fail "${r} is not on the branch v5-test"
  [[ -z "$(git -C "${SRC}/${r}" status --porcelain)" ]] || fail "${r} has local changes"
done
ok "${#pkgs[@]} packages and the image $(basename "${iso:-none}")"
# The KDE Plasma version inside the image: the version that is released for everyone.
plasma="$(sed -n 's/^plasma-workspace \([0-9.]*\)-.*/\1/p' "${W}/iso-build/work/iso/arch/pkglist.x86_64.txt" 2>/dev/null | head -1)"
[[ "${plasma}" =~ ^[0-9]+(\.[0-9]+){1,3}$ ]] || plasma="$(gh release download repo-x86_64 -R "${GH_REPO}" -p choutesos-plasma.json -O - 2>/dev/null \
  | python3 -c 'import json,sys; print(json.load(sys.stdin).get("plasma",""))' 2>/dev/null)"
[[ "${plasma}" =~ ^[0-9]+(\.[0-9]+){1,3}$ ]] || fail "the KDE Plasma version of the image could not be read"
ok "KDE Plasma in the image: ${plasma}"
gpg --batch --with-colons --list-secret-keys 45EE66CD70D6F24F3188C04B9E96425D7F3A3F8A >/dev/null 2>&1 \
  || [[ "${SIM}" == 1 ]] || fail "the Choutes Project signing key is not on this computer"
ok "the signing key is here"

# ---------------------------------------------------------------------------------------------
step "2. Release on GitHub"
echo "    - renames the private repositories choutesos-iso -> choutes-iso and"
echo "      choutesos-calamares-config -> choutes-calamares-config (old addresses keep working)"
echo "    - pushes the local work to main of choutes-pkgs, choutes-iso, choutes-calamares-config"
echo "    - publishes the signed packages as the choutes repository (new installations)"
echo "    - publishes the same packages in the test release repo-x86_64-test, also under the"
echo "      earlier name, for the update test of 2026.11.07 in a virtual machine"
echo "    - does not change the earlier repository choutesos that 2026.11.06/07 computers read"
if [[ "${SIM}" == 1 ]]; then answer=publish
else read -r -p "  Type publish to continue: " answer < /dev/tty; fi
[[ "${answer}" == publish ]] || fail "stopped (you did not type publish); nothing was changed"

if [[ "${SIM}" != 1 ]]; then
  rename_repo() {   # rename_repo LOCALDIR OLD NEW
    local dir="$1" old="$2" new="$3"
    if gh repo view "Choutes-Project/${new}" --json name >/dev/null 2>&1; then
      ok "${new}: has its name already"
    else
      gh repo rename "${new}" -R "Choutes-Project/${old}" --yes >/dev/null 2>&1 || fail "${old} could not be renamed to ${new}"
      ok "${old} is now ${new} on GitHub"
    fi
    git -C "${SRC}/${dir}" remote set-url origin "https://github.com/Choutes-Project/${new}.git"
  }
  rename_repo choutesos-iso choutesos-iso choutes-iso
  rename_repo choutesos-calamares-config choutesos-calamares-config choutes-calamares-config
  for r in "${REPOS[@]}"; do
    git -C "${SRC}/${r}" fetch -q origin || fail "${r}: GitHub could not be read"
    git -C "${SRC}/${r}" merge-base --is-ancestor origin/main HEAD \
      || fail "${r}: main on GitHub has commits that are not here; nothing was pushed"
    git -C "${SRC}/${r}" push -q origin HEAD:main || fail "${r}: the push was refused"
    ok "${r}: main on GitHub is $(git -C "${SRC}/${r}" rev-parse --short HEAD)"
  done
fi

publish() {   # publish TAG LEGACY PRUNE LOG
  ( cd "${SRC}/choutes-pkgs" && TAG="$1" LEGACY="$2" PRUNE="$3" PLASMA="${plasma}" bash scripts/publish-built.sh "${REPO}" ) \
    2>&1 | tee "${W}/logs/$4" | grep --line-buffered -E '^==>|^error|PUBLISHED OK' | sed 's/^/        /'
  return "${PIPESTATUS[0]}"
}
mkdir -p "${W}/logs"
if [[ "${SIM}" == 1 ]]; then
  warn "simulation: nothing is signed or published"
else
  if done_before release-p93; then
    ok "the choutes repository was published before"
  else
    publish repo-x86_64 0 0 publish.out || fail "the packages could not be published (log: ${W}/logs/publish.out)"
    mark release-p93
    ok "the choutes repository is published (new installations update from it)"
  fi
  publish repo-x86_64-test 1 1 publish-test.out || fail "the test release could not be published (log: ${W}/logs/publish-test.out)"
  gh release edit repo-x86_64-test -R "${GH_REPO}" --prerelease --latest=false \
    --notes "Test copy of the Choutes Project package repository, for update tests only. Not for use." >/dev/null 2>&1 || true
  ok "the test release repo-x86_64-test is ready (also as choutesos.db)"
  for u in "https://github.com/${GH_REPO}/releases/download/repo-x86_64/choutes.db" \
           "https://github.com/${GH_REPO}/releases/download/repo-x86_64/choutesos.db" \
           "https://github.com/${GH_REPO}/releases/download/repo-x86_64-test/choutesos.db"; do
    echo "        $(curl -s -o /dev/null -L -m 30 -w '%{http_code}' "${u}")  ${u}"
  done
fi

# ---------------------------------------------------------------------------------------------
step "3. The update test of 2026.11.07 (virtual machine)"
old="$(find "${HOME}/choutes-work" "${HOME}/Downloads" -maxdepth 5 -name 'choutesos-2026.11.07*.iso' 2>/dev/null | head -1)"
[[ -n "${old}" ]] || old="$(find "${HOME}/choutes-work" "${HOME}/Downloads" -maxdepth 5 -name 'choutesos-2026.11.0[67]*.iso' 2>/dev/null | head -1)"
if [[ -n "${old}" ]]; then
  ok "image of 2026.11.07 found: ${old}"
else
  warn "no image of 2026.11.07 on this computer: download it from your MediaFire or Google Drive"
  warn "folder into ${HOME}/Downloads, then use its name in the command below"
  old="${HOME}/Downloads/choutesos-2026.11.07-stable-x86_64.iso"
fi
qemu="$(ls "${SRC}"/choutesos-iso/scripts/qemu.sh 2>/dev/null)"
echo
echo "  A. Start a new virtual machine with 2026.11.07 (a new terminal window on this computer):"
echo "       rm -f ${W}/vm/legacy.img*; mkdir -p ${W}/vm && QEMU_GL=1 bash ${qemu} --uefi --disk ${W}/vm/legacy.img ${old}"
echo "  B. Install it, restart, and create your account as a normal user would."
echo "  C. In the installed system, open Konsole and type this one line (it points the system to"
echo "     the test release; your computers are not affected):"
echo "       sudo sed -i 's#repo-\$arch\$#repo-\$arch-test#' /etc/pacman.d/choutesos-mirrorlist && grep Server /etc/pacman.d/choutesos-mirrorlist"
echo "  D. Open the ChoutesOS Store, check for updates, and install all of them (restart when asked)."
echo "  E. After the restart, take screenshots of the desktop, Software, and fastfetch, and send"
echo "     them with what you saw. When it is right, the next pack gives the update to everyone."

# ---------------------------------------------------------------------------------------------
step "4. The image for everyone"
if [[ -f "${iso}" ]]; then
  ls -lh "${iso}" | awk '{print "        " $5 "  " $9}'
  sed 's/^/        sha256 /' "${iso}.sha256" 2>/dev/null
  echo "  Upload this file to MediaFire and Google Drive now, and send me both links."
fi
echo
echo "PACK 93 DONE"
