#!/usr/bin/env bash
# Choutes Project pack 94 (2026.11.14): the public release.
#   1. the source repositories: the update notes of the new versions and the Help Center
#      addresses (help.choutes.com) are committed and pushed to main;
#   2. the packages of pack 92 are published again as the only content of the release
#      repo-x86_64 (choutes.db): the files of the earlier name and older versions are removed,
#      and the test release repo-x86_64-test is deleted;
#   3. the public repositories get the Choutes Project content: the profile repository
#      Choutes-Project (renamed from choutes), .github, and packages, with their descriptions;
#      the earlier releases and tags of the profile repository are deleted, and the release
#      2026.11.14 is made with the notes of this version.
# Nothing is built again. Everything that is deleted is listed before you type publish.
set -uo pipefail

W="${CHOUTES_V5:-${HOME}/choutes-work/v5}"
SRC="${W}/src"
REPO="${W}/repo/x86_64"
STATE="${W}/state"
PUB="${W}/pub"
SIM="${CHOUTES_SIM:-0}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TREE="${HERE}/tree"
REPOS=(choutes-pkgs choutesos-iso choutesos-calamares-config)
OWNER=Choutes-Project
VERSION=2026.11.14
NAME="Choutes Project"
EMAIL="348852249+Choutes-Project@users.noreply.github.com"

ok()   { echo "  OK    $*"; }
warn() { echo "  NOTE  $*"; }
fail() { echo "  FAIL  $*"; echo; echo "PACK 94 STOPPED (what was done before this line stays done; run the pack again to go on)"; exit 1; }
done_before() { [[ -f "${STATE}/$1.done" ]]; }
mark() { touch "${STATE}/$1.done"; }
step() { echo; echo "== $*"; }
commit() {   # commit DIR MESSAGE: commits everything in DIR as Choutes Project (nothing when unchanged)
  git -C "$1" add -A
  git -C "$1" diff --cached --quiet && return 1
  git -C "$1" -c user.name="${NAME}" -c user.email="${EMAIL}" commit -q -m "$2"
}

# ---------------------------------------------------------------------------------------------
step "1. What is released"
(( EUID != 0 )) || fail "run this as your normal user, not as root"
for tool in git gh gpg repo-add bsdtar curl python3; do
  command -v "${tool}" >/dev/null || fail "${tool} is missing"
done
[[ -d "${TREE}/hub" && -d "${TREE}/dotgithub" && -d "${TREE}/packages" ]] || fail "the pack is incomplete (tree)"
done_before p92 || fail "run pack 92 first (it builds the packages and the image)"
gh auth status >/dev/null 2>&1 || fail "GitHub is not signed in (gh auth login)"
iso="$(ls -t "${W}"/iso-build/out/choutes-project-${VERSION}-stable-x86_64.iso 2>/dev/null | head -1)"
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
list="${W}/iso-build/work/iso/arch/pkglist.x86_64.txt"
ver() { sed -n "s/^$1 \([^ ]*\)$/\1/p" "${list}" 2>/dev/null | head -1 | sed -E 's/^[0-9]+://; s/-[0-9.]+$//'; }
plasma="$(ver plasma-workspace)"; xanmod="$(ver 'linux-xanmod[^ ]*')"; lts="$(ver linux-lts)"; mesa="$(ver mesa)"
[[ "${plasma}" =~ ^[0-9]+(\.[0-9]+){1,3}$ ]] || fail "the KDE Plasma version of the image could not be read (${list})"
if [[ -f "${iso}" ]]; then
  sha="$(cut -d' ' -f1 "${iso}.sha256" 2>/dev/null)"
  [[ "${sha}" =~ ^[0-9a-f]{64}$ ]] || sha="$(sha256sum "${iso}" | cut -d' ' -f1)"
  size="$(python3 -c 'import os,sys; print(f"{os.path.getsize(sys.argv[1])/2**30:.1f} GB")' "${iso}")"
else
  sha=0000000000000000000000000000000000000000000000000000000000000000; size="6.0 GB"
fi
gpg --batch --with-colons --list-secret-keys 45EE66CD70D6F24F3188C04B9E96425D7F3A3F8A >/dev/null 2>&1 \
  || [[ "${SIM}" == 1 ]] || fail "the Choutes Project signing key is not on this computer"
ok "${#pkgs[@]} packages; image $(basename "${iso:-none}") (${size})"
ok "KDE Plasma ${plasma}, XanMod ${xanmod:-?}, Linux LTS ${lts:-?}, Mesa ${mesa:-?}"

# What exists on GitHub now (nothing is changed yet).
if gh repo view "${OWNER}/Choutes-Project" --json name >/dev/null 2>&1; then hub_old=""
elif gh repo view "${OWNER}/choutes" --json name >/dev/null 2>&1; then hub_old=choutes
else fail "neither ${OWNER}/choutes nor ${OWNER}/Choutes-Project was found on GitHub"; fi
hub_now="${hub_old:-Choutes-Project}"
mapfile -t hub_releases < <(gh release list -R "${OWNER}/${hub_now}" --limit 200 --json tagName --jq '.[].tagName' 2>/dev/null | grep -vx "${VERSION}")
mapfile -t hub_tags < <(git ls-remote --tags "${GIT_BASE:-https://github.com}/${OWNER}/${hub_now}.git" 2>/dev/null \
  | sed -n 's#.*refs/tags/\([^^]*\)$#\1#p' | sort -u | grep -vx "${VERSION}")
mapfile -t pkg_releases < <(gh release list -R "${OWNER}/packages" --limit 200 --json tagName --jq '.[].tagName' 2>/dev/null | grep -vx repo-x86_64)
mapfile -t old_assets < <(gh release view repo-x86_64 -R "${OWNER}/packages" --json assets --jq '.assets[].name' 2>/dev/null \
  | grep -E '^choutesos|^choutes-(about|desktop|backgrounds|system-settings|first-start)-' )

# ---------------------------------------------------------------------------------------------
step "2. What this pack does on GitHub"
echo "    - choutes-pkgs: the update notes of the new versions, and help.choutes.com in three"
echo "      service files (for the next package update); pushed to main with the other two sources"
echo "    - packages, release repo-x86_64: the 13 signed packages of pack 92 become its only"
echo "      packages (choutes.db, KDE Plasma ${plasma} released); every other file is removed,"
echo "      among them $(( ${#old_assets[@]} )) files of the earlier name (choutesos)"
(( ${#pkg_releases[@]} )) && echo "    - packages: DELETES the releases ${pkg_releases[*]} (and their tags)"
[[ -n "${hub_old}" ]] && echo "    - renames the public repository choutes to Choutes-Project (your profile page shows its README)"
echo "    - Choutes-Project, .github, packages: new README, issue forms, community files, banner,"
echo "      and screenshots, as ONE new commit each: their earlier files and commit history"
echo "      (with the earlier name) are REPLACED"
(( ${#hub_releases[@]} )) && echo "    - Choutes-Project: DELETES the earlier releases ${hub_releases[*]}"
(( ${#hub_tags[@]} )) && echo "    - Choutes-Project: DELETES the earlier tags ${hub_tags[*]}"
echo "    - Choutes-Project: makes the release ${VERSION} with the notes of this version (latest)"
echo "    - descriptions, websites, and topics of all six repositories"
echo "  Computers with 2026.11.06/07 no longer find their repository (choutesos) afterwards."
if [[ "${SIM}" == 1 ]]; then answer=publish
else read -r -p "  Type publish to continue: " answer < /dev/tty; fi
[[ "${answer}" == publish ]] || fail "stopped (you did not type publish); nothing was changed"

# ---------------------------------------------------------------------------------------------
step "3. Sources"
pk="${SRC}/choutes-pkgs"
python3 - "${pk}/notes.json" "${REPO}" <<'PY' || fail "notes.json could not be updated"
import json, pathlib, re, sys
path, repo = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
notes = json.loads(path.read_text(encoding="utf-8"))
text = {
    "choutes-release": "Choutes Project 2026.11.14: the first version under the name Choutes Project.",
    "choutes-branding": "The Choutes Project logo, icons, and boot splash.",
    "choutes-plasma-theme": "Choutes Dark and Choutes Light, with the accent colour you choose, on the desktop, the login screen, and the boot screen.",
    "choutes-settings": "The settings of Choutes Project: gaming tuning, zram, the default applications, Fastfetch, and choutes-diag.",
    "choutes-wallpapers": "The Choutes Project wallpapers, each in a light and a dark version.",
    "choutes-keyring": "The key that signs the Choutes Project packages.",
    "choutes-app-base": "The shared parts of Software, Drivers, Cleaner, Welcome, and Reset System.",
    "choutes-store": "Software: applications, games, and the updates of Choutes Project in one place.",
    "choutes-driver-manager": "Drivers: finds and installs the drivers your computer needs.",
    "choutes-cleaner": "Cleaner: frees space, also by itself once a week.",
    "choutes-welcome": "Welcome: the first steps after the installation.",
    "choutes-calamares-config": "The Choutes Project installer.",
    "plasma-setup": "The first start with the Choutes Project look: your account, then light or dark and your accent colour.",
}
added = 0
for f in sorted(repo.glob("*.pkg.tar.zst")):
    m = re.match(r"^(.+)-([^-]+-[^-]+)-(any|x86_64)\.pkg\.tar\.zst$", f.name)
    if not m or m.group(1) not in text:
        continue
    entry = notes.setdefault(m.group(1), {})
    if m.group(2) not in entry:
        entry[m.group(2)] = text[m.group(1)]
        added += 1
path.write_text(json.dumps(notes, indent=4, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"        {added} notes added")
PY
for f in packages/choutes-apps/choutes-cleaner.service packages/choutes-apps/choutes-offline-update.service \
         packages/choutes-settings/choutes-default-apps.service; do
  [[ -f "${pk}/${f}" ]] && sed -i 's#https://wiki\.choutes\.com/#https://help.choutes.com/#g' "${pk}/${f}"
done
grep -rq "wiki\.choutes\.com" "${pk}/packages" && fail "choutes-pkgs still has wiki.choutes.com"
python3 -c 'import json,sys; json.load(open(sys.argv[1]))' "${pk}/notes.json" || fail "notes.json is not valid"
if commit "${pk}" "docs: update notes of 2026.11.14 and the Help Center addresses"; then
  ok "choutes-pkgs: committed $(git -C "${pk}" rev-parse --short HEAD)"
else
  ok "choutes-pkgs: nothing to change (done before)"
fi
for r in "${REPOS[@]}"; do
  git -C "${SRC}/${r}" fetch -q origin || fail "${r}: GitHub could not be read"
  git -C "${SRC}/${r}" merge-base --is-ancestor origin/main HEAD \
    || fail "${r}: main on GitHub has commits that are not here; nothing was pushed"
  git -C "${SRC}/${r}" push -q origin HEAD:main || fail "${r}: the push was refused"
  ok "${r}: main on GitHub is $(git -C "${SRC}/${r}" rev-parse --short HEAD)"
done

# ---------------------------------------------------------------------------------------------
step "4. The package repository"
mkdir -p "${W}/logs"
if [[ "${SIM}" == 1 ]]; then
  warn "simulation: nothing is signed or published"
elif done_before release-p94; then
  ok "the repository was published by this pack before"
else
  ( cd "${pk}" && TAG=repo-x86_64 LEGACY=0 PRUNE=1 PLASMA="${plasma}" bash scripts/publish-built.sh "${REPO}" ) \
    2>&1 | tee "${W}/logs/publish-94.out" | grep --line-buffered -E '^==>|^error|^removing|PUBLISHED OK' | sed 's/^/        /'
  (( PIPESTATUS[0] == 0 )) || fail "the packages could not be published (log: ${W}/logs/publish-94.out)"
  mark release-p94
  ok "repo-x86_64 holds only the Choutes Project packages"
fi
gh release edit repo-x86_64 -R "${OWNER}/packages" --title "Choutes Project package repository" --latest=false \
  --notes "Signed pacman repository of Choutes Project, listed at https://packages.choutes.com. Choutes Project downloads these files itself; they are not meant to be downloaded by hand." \
  >/dev/null 2>&1 || warn "the title of repo-x86_64 could not be changed"
for t in "${pkg_releases[@]}"; do
  gh release delete "${t}" -R "${OWNER}/packages" --yes --cleanup-tag >/dev/null 2>&1 \
    && ok "packages: release ${t} deleted" || warn "packages: release ${t} could not be deleted"
done

# ---------------------------------------------------------------------------------------------
step "5. The public repositories"
if [[ -n "${hub_old}" ]]; then
  gh repo rename Choutes-Project -R "${OWNER}/choutes" --yes >/dev/null 2>&1 || fail "choutes could not be renamed to Choutes-Project"
  ok "choutes is now Choutes-Project"
fi
mkdir -p "${PUB}"
publish_tree() {   # publish_tree REPOSITORY TREE MESSAGE: one fresh commit with only the new content
  local dir="${PUB}/$1" branch tree
  rm -rf "${dir}"
  gh repo clone "${OWNER}/$1" "${dir}" -- -q >/dev/null 2>&1 || fail "$1 could not be downloaded"
  branch="$(git -C "${dir}" symbolic-ref --short HEAD)"
  git -C "${dir}" checkout -q --orphan fresh
  git -C "${dir}" rm -rqf --cached . >/dev/null 2>&1 || true
  find "${dir}" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
  cp -a "${TREE}/$2/." "${dir}/"
  git -C "${dir}" add -A
  tree="$(git -C "${dir}" write-tree)"
  if [[ "$(git -C "${dir}" rev-list --count "origin/${branch}")" == 1 \
        && "$(git -C "${dir}" rev-parse "origin/${branch}^{tree}")" == "${tree}" ]]; then
    ok "$1: already up to date"; return
  fi
  git -C "${dir}" -c user.name="${NAME}" -c user.email="${EMAIL}" commit -q -m "$3"
  git -C "${dir}" push -qf origin "fresh:${branch}" || fail "$1: the push was refused"
  git -C "${dir}" checkout -q -B "${branch}" fresh
  ok "$1: published $(git -C "${dir}" rev-parse --short HEAD) (the earlier history is replaced)"
}
publish_tree Choutes-Project hub "docs: Choutes Project 2026.11.14"
publish_tree .github dotgithub "docs: Choutes Project community files and brand assets"
publish_tree packages packages "docs: the choutes repository of Choutes Project"

H="${OWNER}/Choutes-Project"
gh label create bug --color d73a4a --description "Something does not work" -R "${H}" --force >/dev/null 2>&1 || true
gh label create suggestion --color 6d3beb --description "An idea for Choutes Project" -R "${H}" --force >/dev/null 2>&1 || true
for t in "${hub_releases[@]}"; do
  gh release delete "${t}" -R "${H}" --yes --cleanup-tag >/dev/null 2>&1 \
    && ok "Choutes-Project: release ${t} deleted" || warn "Choutes-Project: release ${t} could not be deleted"
done
for t in "${hub_tags[@]}"; do
  if git ls-remote --exit-code --tags "${GIT_BASE:-https://github.com}/${H}.git" "refs/tags/${t}" >/dev/null 2>&1; then
    git -C "${PUB}/Choutes-Project" push -q origin ":refs/tags/${t}" 2>/dev/null \
      && ok "Choutes-Project: tag ${t} deleted" || warn "Choutes-Project: tag ${t} could not be deleted"
  fi
done
notes="${W}/logs/release-notes-${VERSION}.md"
sed -e "s#@ISO@#$(basename "${iso:-choutes-project-${VERSION}-stable-x86_64.iso}")#" -e "s#@SIZE@#${size}#" -e "s#@SHA@#${sha}#" \
    -e "s#@PLASMA@#${plasma}#" -e "s#@XANMOD@#${xanmod:-}#" -e "s#@LTS@#${lts:-}#" -e "s#@MESA@#${mesa:-}#" \
    "${HERE}/tree/release-notes.md" > "${notes}"
if gh release view "${VERSION}" -R "${H}" >/dev/null 2>&1; then
  gh release edit "${VERSION}" -R "${H}" --title "Choutes Project ${VERSION}" --notes-file "${notes}" --latest \
    >/dev/null 2>&1 || fail "the release ${VERSION} could not be changed"
  ok "Choutes-Project: release ${VERSION} updated"
else
  gh release create "${VERSION}" -R "${H}" --target main --title "Choutes Project ${VERSION}" --notes-file "${notes}" --latest \
    >/dev/null 2>&1 || fail "the release ${VERSION} could not be made"
  ok "Choutes-Project: release ${VERSION} made"
fi

about() {   # about REPOSITORY DESCRIPTION WEBSITE TOPICS
  local old t
  gh repo edit "${OWNER}/$1" --description "$2" --homepage "$3" >/dev/null 2>&1 || { warn "$1: description not changed"; return; }
  mapfile -t old < <(gh repo view "${OWNER}/$1" --json repositoryTopics --jq '.repositoryTopics[]?.name' 2>/dev/null | grep -i choutesos)
  for t in "${old[@]}"; do gh repo edit "${OWNER}/$1" --remove-topic "${t}" >/dev/null 2>&1 || true; done
  [[ -n "$4" ]] && { gh repo edit "${OWNER}/$1" --add-topic "$4" >/dev/null 2>&1 || true; }
  ok "$1: description and website"
}
about Choutes-Project "Choutes Project: a Linux distribution for gaming and everyday computing, built on Arch Linux with its own KDE Plasma desktop." \
  https://choutes.com "linux,linux-distribution,archlinux,arch-linux,kde-plasma,gaming,linux-gaming,desktop"
about .github "Brand assets and default community files of the Choutes Project repositories." https://choutes.com ""
about packages "Signed pacman repository of Choutes Project" https://packages.choutes.com "pacman,archlinux,repository"
about choutes-pkgs "Source of the Choutes Project packages" https://packages.choutes.com ""
about choutes-iso "The archiso profile of the Choutes Project installation image" https://choutes.com ""
about choutes-calamares-config "Configuration and artwork of the Choutes Project installer" https://choutes.com ""

# ---------------------------------------------------------------------------------------------
step "6. Check"
if [[ "${SIM}" != 1 ]]; then
  chk() { printf '        %s %s  %s\n' "$(curl -s -o /dev/null -L -m 30 -w '%{http_code}' "$2")" "$1" "$2"; }
  chk "(200)" "https://github.com/${OWNER}/packages/releases/download/repo-x86_64/choutes.db"
  chk "(200)" "https://github.com/${OWNER}/packages/releases/download/repo-x86_64/choutes-plasma.json"
  chk "(404)" "https://github.com/${OWNER}/packages/releases/download/repo-x86_64/choutesos.db"
  chk "(404)" "https://github.com/${OWNER}/packages/releases/download/repo-x86_64-test/choutes.db"
  chk "(200)" "https://github.com/${H}/releases/tag/${VERSION}"
  chk "(200)" "https://raw.githubusercontent.com/${H}/main/assets/banner.png"
  chk "(200)" "https://raw.githubusercontent.com/${OWNER}/.github/main/assets/banner.png"
fi
echo
echo "  Your profile: https://github.com/${OWNER}"
echo "  The release:  https://github.com/${H}/releases/tag/${VERSION}"
[[ -f "${iso}" ]] && echo "  The image to upload: ${iso}" && echo "        sha256 ${sha}"
echo
echo "PACK 94 DONE"
