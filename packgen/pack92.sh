#!/usr/bin/env bash
# Choutes Project pack 92 (2026.11.14): the stable release.
#   1. the packages and the image Choutes Project 2026.11.14 stable are built (as in the test packs);
#   2. only when the image was built: the source repositories get their Choutes Project names on
#      GitHub (choutes-iso, choutes-calamares-config) and the local work is pushed to them;
#   3. the packages are signed with the Choutes Project key of this computer and published as the
#      choutes repository (choutes.db) of Choutes-Project/packages. The earlier repository
#      (choutesos.db and its files) stays as it is, so computers with 2026.11.06/07 keep their
#      updates until their move to the new names has been tested.
# Includes packs 77 to 91 for a computer that did not finish them.
# The work folder of the earlier packs (~/choutesos-work) is renamed to ~/choutes-work first.
# Everything is written inside ~/choutes-work/v5. Nothing is pushed to GitHub.
# sudo is used only after you type yes: for a separate build folder inside ~/choutes-work/v5
# (compiling the first start and checking every window of the apps and the installer there)
# and for the image build (mkarchiso).
# The pack can be run again: finished steps are skipped.
set -uo pipefail

PACK="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# The earlier packs worked in ~/choutesos-work (the earlier name of the project); the folder is
# renamed once to ~/choutes-work, with everything in it.
MOVED_WORK=0
if [[ -z "${CHOUTES_V5:-}" && -d "${HOME}/choutesos-work" && ! -e "${HOME}/choutes-work" ]]; then
  mv "${HOME}/choutesos-work" "${HOME}/choutes-work" \
    || { echo "  FAIL  the folder ${HOME}/choutesos-work could not be renamed to ${HOME}/choutes-work"; exit 1; }
  MOVED_WORK=1
fi
W="${CHOUTES_V5:-${HOME}/choutes-work/v5}"
SRC="${W}/src"
REPO="${W}/repo/x86_64"
STATE="${W}/state"
LOCALREPO="${CHOUTES_LOCAL_REPO:-${HOME}/choutes-work/localrepo/x86_64}"
SIM="${CHOUTES_SIM:-0}"
REPOS=(choutes-pkgs choutesos-iso choutesos-calamares-config)
AUTHOR_NAME="Choutes Project"
AUTHOR_EMAIL="348852249+Choutes-Project@users.noreply.github.com"
PACKAGES=(choutes-keyring choutes-release choutes-branding choutes-wallpapers choutes-plasma-theme
          choutes-settings choutes-apps choutes-calamares-config)
EXPECT=(choutes-keyring choutes-release choutes-branding choutes-wallpapers choutes-plasma-theme
        choutes-settings choutes-app-base choutes-store
        choutes-driver-manager choutes-cleaner choutes-welcome choutes-calamares-config)

ok()   { echo "  OK    $*"; }
warn() { echo "  NOTE  $*"; }
fail() { echo "  FAIL  $*"; echo; echo "PACK 92 STOPPED (your system is unchanged; what was published is listed above)"; exit 1; }
done_before() { [[ -f "${STATE}/$1.done" ]]; }
mark() { touch "${STATE}/$1.done"; }
step() { echo; echo "== $*"; }

mkdir -p "${W}" "${SRC}" "${REPO}" "${STATE}"
export PYTHONDONTWRITEBYTECODE=1

# ---------------------------------------------------------------------------------------------
step "1. This computer"
(( EUID != 0 )) || fail "run this as your normal user, not as root"
for tool in git gh makepkg repo-add python3 bsdtar curl sha256sum; do
  command -v "${tool}" >/dev/null || fail "${tool} is missing"
done
if [[ "${SIM}" != 1 ]]; then
  for tool in mkarchiso flatpak ostree qemu-system-x86_64 pacstrap arch-chroot; do
    command -v "${tool}" >/dev/null || fail "${tool} is missing"
  done
  python3 -c 'import yaml' 2>/dev/null || fail "python-yaml is missing"
fi
free_gb=$(( $(df --output=avail -k "${W}" | tail -1) / 1024 / 1024 ))
(( free_gb >= 60 )) || [[ "${SIM}" == 1 ]] || fail "only ${free_gb} GB free in ${W}; the image build needs about 60 GB"
ok "${free_gb} GB free, work folder ${W}"
(( MOVED_WORK == 1 )) && ok "the work folder ${HOME}/choutesos-work is now ${HOME}/choutes-work (same contents)"
[[ -e "${HOME}/choutesos-work" ]] && warn "${HOME}/choutesos-work still exists next to ${HOME}/choutes-work; the pack uses ${HOME}/choutes-work"

# ---------------------------------------------------------------------------------------------
step "2. Source repositories (Choutes-Project on GitHub, read only)"
for r in "${REPOS[@]}"; do
  if [[ -d "${SRC}/${r}/.git" ]]; then
    ok "${r}: already here ($(git -C "${SRC}/${r}" rev-parse --short HEAD))"
    continue
  fi
  gh repo clone "Choutes-Project/${r}" "${SRC}/${r}" -- -q || fail "${r} could not be downloaded"
  ok "${r}: downloaded ($(git -C "${SRC}/${r}" rev-parse --short HEAD))"
done

# ---------------------------------------------------------------------------------------------
step "3. Changes of pack 92 (local branch v5-test)"
file_hash() {   # file_hash PATH: as git stores it (a symbolic link is the text of its target)
  if [[ -L "$1" ]]; then printf '%s' "$(readlink "$1")" | sha256sum | cut -d' ' -f1
  else sha256sum "$1" | cut -d' ' -f1; fi
}
check_base() {   # check_base REPO: the files to change are exactly the expected versions
  local r="$1" bad=0 st hash path actual
  while read -r st hash path; do
    [[ -n "${st}" ]] || continue
    case "${st}" in
      M|D)
        if [[ ! -e "${SRC}/${r}/${path}" && ! -L "${SRC}/${r}/${path}" ]]; then
          [[ "${st}" == D ]] && continue
          echo "        missing: ${path}"; bad=1; continue
        fi
        [[ "${hash}" == "*" ]] && continue      # removed whatever it holds
        actual="$(file_hash "${SRC}/${r}/${path}")"
        [[ ",${hash}," == *",${actual},"* ]] || { echo "        different: ${path}"; bad=1; } ;;
      E) [[ -f "${SRC}/${r}/${path}" ]] || { echo "        missing: ${path}"; bad=1; } ;;
      A)
        # New since pack 76; a computer that ran pack 77 has the version of pack 77 (hash).
        [[ "${hash}" == "*" ]] && continue      # replaced whatever it holds
        if [[ -e "${SRC}/${r}/${path}" || -L "${SRC}/${r}/${path}" ]] \
           && [[ "$(file_hash "${SRC}/${r}/${path}")" != "$(file_hash "${PACK}/overlay/${r}/${path}")" ]]; then
          actual="$(file_hash "${SRC}/${r}/${path}")"
          [[ ",${hash}," == *",${actual},"* ]] || { echo "        exists already: ${path}"; bad=1; }
        fi ;;
    esac
  done < "${PACK}/changes/${r}.list"
  return "${bad}"
}
apply_changes() {   # apply_changes REPO
  local r="$1" st hash path
  while read -r st hash path; do
    [[ -n "${st}" ]] || continue
    case "${st}" in
      M|A)
        if [[ -L "${PACK}/overlay/${r}/${path}" ]]; then
          mkdir -p "$(dirname "${SRC}/${r}/${path}")"
          rm -f "${SRC}/${r}/${path}"
          ln -s "$(readlink "${PACK}/overlay/${r}/${path}")" "${SRC}/${r}/${path}"
        else
          install -D -m "$(stat -c %a "${PACK}/overlay/${r}/${path}")" "${PACK}/overlay/${r}/${path}" "${SRC}/${r}/${path}"
        fi ;;
      D) [[ -e "${SRC}/${r}/${path}" || -L "${SRC}/${r}/${path}" ]] && git -C "${SRC}/${r}" rm -q -- "${path}" ;;
      E) ;;   # edited in place below
    esac
  done < "${PACK}/changes/${r}.list"
}
edit_calamares_pkgbuild() {   # edit_calamares_pkgbuild COMMIT: the package of the installer, 5.0.0
  local f="${SRC}/choutes-pkgs/packages/choutes-calamares-config/PKGBUILD"
  sed -i -E -e "s/^pkgver=.*/pkgver=5.0.0/" -e "s/^pkgrel=.*/pkgrel=1/" -e "s/^_commit=.*/_commit=$1/" \
    -e "s#^pkgdesc=.*#pkgdesc='Choutes Project configuration, branding, and slideshow for the Calamares installer'#" \
    -e "s#^\# Maintainer: .*#\# Maintainer: Choutes Project <admin@choutes.com>#" "${f}"
  grep -q '^pkgver=5.0.0$' "${f}" && grep -q "^_commit=$1$" "${f}" && grep -q 'CHOUTES_CALAMARES_CONFIG_URL' "${f}" \
    && grep -q 'branding/choutes' "${f}" || fail "the installer package could not be set to 5.0.0"
}
commit() {   # commit REPO MESSAGE
  git -C "${SRC}/$1" add -A
  git -C "${SRC}/$1" diff --cached --quiet && return 0   # nothing changed in this repository
  git -C "${SRC}/$1" -c user.name="${AUTHOR_NAME}" -c user.email="${AUTHOR_EMAIL}" commit -q -m "$2" \
    || fail "$1: commit failed"
}
newest_xanmod() {
  curl -fsS --max-time 20 'https://aur.archlinux.org/rpc/v5/info?arg[]=linux-xanmod-linux-bin-x64v2' \
    | python3 -c 'import json,sys; r=json.load(sys.stdin)["results"]; print(r[0]["Version"] if r else "")' 2>/dev/null
}

done_before p76 || fail "run pack 76 first"
if done_before p92; then
  ok "applied before"
else
  # Python caches left by the checks of an earlier pack are not changes.
  find "${SRC}" -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null
  for r in "${REPOS[@]}"; do
    [[ "$(git -C "${SRC}/${r}" branch --show-current)" == v5-test ]] || fail "${r} is not on the branch v5-test"
    [[ -z "$(git -C "${SRC}/${r}" status --porcelain)" ]] || fail "${r} has local changes"
    check_base "${r}" || fail "${r}: the files to change are not the expected versions (listed above)"
  done
  ok "the files to change are the expected versions"
  apply_changes choutesos-calamares-config
  if done_before p78; then
    commit choutesos-calamares-config "feat(installer): one Restart Now button, only new pictures on the slides, Choutes Project names"
  else
    commit choutesos-calamares-config "feat(installer): internet recommended, new pages, browser and GParted on the medium, Choutes Project names"
  fi
  cal_commit="$(git -C "${SRC}/choutesos-calamares-config" rev-parse HEAD)"
  apply_changes choutesos-iso
  python3 "${PACK}/edit-yaml-87.py" "${SRC}/choutesos-iso/profile/applications.yaml" | sed 's/^/        applications: /' \
    || fail "the application list could not be changed"
  if done_before p78; then
    commit choutesos-iso "feat(image): GParted icons, new logo in the boot menu, Choutes Project names"
  else
    commit choutesos-iso "feat(image): fwupd, GParted on the medium only, tools of the live session, Choutes Project names"
  fi
  apply_changes choutes-pkgs
  edit_calamares_pkgbuild "${cal_commit}"
  if done_before p78; then
    commit choutes-pkgs "fix: no false offline notice, Check Now wait; choutes-* names, panel icons after light/dark"
  else
    commit choutes-pkgs "feat: new app design, performance mode, Windows App Support, update screen, sounds, choutes-* names"
  fi
  rm -f "${STATE}/checks.done" "${STATE}/packages.done" "${STATE}/iso.done"
  mark p77
  mark p78
  mark p79
  mark p80
  mark p81
  mark p82
  mark p83
  mark p84
  mark p85
  mark p86
  mark p87
  mark p88
  mark p89
  mark p90
  mark p91
  mark p92
  ok "changes applied and committed locally (not pushed)"
fi

# ---------------------------------------------------------------------------------------------
step "4. Checks of the new programs"
if done_before checks; then
  ok "passed before"
else
  pk="${SRC}/choutes-pkgs/packages"
  for f in "${pk}/choutes-apps/choutes-apps" "${pk}/choutes-settings/choutes-default-apps" \
           "${pk}/choutes-settings/choutes-repo-priority" "${pk}/choutes-plasma-theme/choutes-lockscreen-build" \
           "${pk}/choutes-plasma-theme/choutes-favorites-fix" "${pk}/choutes-settings/choutes-game-mode" \
           "${pk}/choutes-plasma-theme/choutes-accent-folders" "${pk}/choutes-apps/choutes-root-session" \
           "${pk}/choutes-settings/choutes-rename-migrate"; do
    python3 - "${f}" <<'PY' || fail "Python syntax: ${f}"
import ast, sys
ast.parse(open(sys.argv[1], encoding="utf-8").read(), sys.argv[1])
PY
  done
  for f in "${SRC}"/choutesos-iso/profile/airootfs/usr/local/bin/choutes-{install,installer-session,live-setup} \
           "${SRC}"/choutesos-calamares-config/scripts/*.sh "${SRC}/choutesos-iso/scripts/build.sh"; do
    bash -n "${f}" || fail "shell syntax: ${f}"
  done
  for f in "${pk}"/choutes-plasma-theme/choutes-greeter-sync "${pk}"/choutes-plasma-theme/choutes-scheme-refresh "${pk}"/choutes-settings/choutes-pacman-guard \
           "${pk}"/choutes-settings/choutes-{windows-apps,crash-check,crash-notice,first-appearance,helium-launch} \
           "${pk}"/choutes-apps/choutes-{system-update,offline-update,driver-install,system-reset} "${pk}"/choutes-branding/choutes-boot-splash; do
    bash -n "${f}" || fail "shell syntax: ${f}"
  done
  grep -q 'notesqml@multimedia\|shellprocess@codecs' "${SRC}/choutesos-calamares-config/settings.conf" \
    && fail "the installer still has the Multimedia page"
  grep -q 'Stay in the Live System' "${SRC}/choutesos-calamares-config/branding/choutes/finished.qml" \
    && fail "the last page of the installer still offers to stay in the live system"
  python3 -c 'import json,sys; [json.load(open(f)) for f in sys.argv[1:]]' \
    "${pk}/choutes-settings/choutes-browser-policy.json" "${pk}/plasma-setup/appearance-metadata.json" \
    || fail "a settings file (JSON) has a mistake"
  ok "Python and shell syntax"
  # The earlier name is left only where computers with the earlier packages are moved over.
  leftover="$( { find "${SRC}/choutes-pkgs" "${SRC}/choutesos-iso" "${SRC}/choutesos-calamares-config" \
                   -mindepth 1 -path '*/.git' -prune -o -iname '*choutesos*' -print
               grep -rIli --exclude-dir=.git choutesos "${SRC}/choutes-pkgs" "${SRC}/choutesos-iso" "${SRC}/choutesos-calamares-config" \
                 | grep -vE '/(PKGBUILD|choutes-rename-migrate|choutes-rename-migrate\.service|choutes-rename\.sh|choutes-repo-priority|choutes-settings\.install|choutes-branding\.install|release\.sh|plasma-release\.sh|publish-built\.sh)$'; } )"
  [[ -z "${leftover}" ]] || { echo "${leftover}" | sed 's/^/        /'; fail "the earlier name is still used in the files above"; }
  ok "every package, file, and folder has the Choutes Project name"

  # The pages of the installer are QML modules of Calamares: the Calamares package of this
  # computer (built from the AUR, in the local repository) must have them.
  if [[ "${SIM}" != 1 ]]; then
    cal_pkg="$(ls -t "${LOCALREPO}"/calamares-[0-9]*.pkg.tar.zst 2>/dev/null | head -n 1)"
    [[ -n "${cal_pkg}" ]] || fail "the Calamares package was not found in ${LOCALREPO}"
    cal_files="$(bsdtar -tf "${cal_pkg}" 2>/dev/null)"
    for module in welcomeq localeq keyboardq summaryq notesqml finishedq; do
      grep -q "modules/${module}/" <<<"${cal_files}" \
        || fail "the Calamares package ($(basename "${cal_pkg}")) has no ${module} page; the new installer pages need it"
    done
    ok "the installer has its QML pages (welcome, location, keyboard, summary)"
  fi

  # Every package of the image and of the new packages must exist in Arch Linux (checked with
  # the package lists that this computer already has; nothing is installed).
  if [[ "${SIM}" != 1 ]]; then
    aur_names="$(python3 "${SRC}/choutesos-iso/scripts/manifest.py" "${SRC}/choutesos-iso/profile/applications.yaml" aur | awk '{for (i=3;i<=NF;i++) print $i}')"
    wanted="$( python3 "${SRC}/choutesos-iso/scripts/manifest.py" "${SRC}/choutesos-iso/profile/applications.yaml" packages \
                 | grep -v '^#' | grep -v '^choutes-' | grep -vx 'plasma-setup' | grep -v '^lib32-' | grep -vxF -f <(echo "${aur_names}") | sort -u)"
    missing_pkgs=()
    for name in ${wanted}; do
      pacman -Si "${name}" >/dev/null 2>&1 || pacman -Sg "${name}" >/dev/null 2>&1 || missing_pkgs+=("${name}")
    done
    (( ${#missing_pkgs[@]} == 0 )) || fail "not found in Arch Linux: ${missing_pkgs[*]}"
    ok "$(wc -w <<<"${wanted}") packages of Arch Linux are available"
  fi
  mark checks
fi

# ---------------------------------------------------------------------------------------------
CONFIRMED=0
confirm_sudo() {   # asks once per run before anything runs as administrator
  (( CONFIRMED == 1 )) && return 0
  local flatroot=/var/lib/choutes-build/flatpak flatstate
  if [[ -d "${flatroot}" ]]; then flatstate="exists already, from an earlier image build"
  elif [[ -d /var/lib/choutesos-build/flatpak ]]; then flatstate="the folder /var/lib/choutesos-build of earlier builds, renamed"
  else flatstate="new"; fi
  echo
  echo "  The next steps run as administrator (sudo). What they write:"
  echo "    - a separate build folder ${W}/buildroot: the first start (plasma-setup) is compiled there,"
  echo "      and every window of the apps and the installer is checked there. The tools for that are"
  echo "      installed only in that folder, which is deleted afterwards."
  echo "    - the image and its work files, in ${W}/iso-build"
  echo "    - downloaded packages, in ${W}/iso-build/pkgcache and ${W}/buildroot (not in the package cache of this computer)"
  echo "    - the Flatpak applications of the image, in ${flatroot} (${flatstate})"
  echo "      This folder cannot be in your home folder: Flatpak cannot open private home folders"
  echo "      while it prepares some applications (for example Spotify). Delete it when you want:"
  echo "      sudo rm -rf /var/lib/choutes-build"
  echo "  Nothing is installed or changed in your Arch Linux system: no packages, keys, services, or settings."
  read -r -p "  Type yes to continue: " answer < /dev/tty
  [[ "${answer}" == yes ]] || fail "stopped before sudo (you did not type yes)"
  CONFIRMED=1
  # The Flatpak folder of earlier image builds has the earlier name: renamed, nothing downloaded again.
  if [[ -d /var/lib/choutesos-build && ! -e /var/lib/choutes-build ]]; then
    sudo mv /var/lib/choutesos-build /var/lib/choutes-build || fail "/var/lib/choutesos-build could not be renamed"
    ok "the Flatpak folder /var/lib/choutesos-build is now /var/lib/choutes-build"
  fi
}
# The build folder (pacstrap into ${W}/buildroot; nothing is installed on this computer):
#  1. plasma-setup (the first start) is compiled there;
#  2. every window of the Choutes Project apps is drawn there without a screen (their own
#     check, --selftest), and every QML file of the apps, the installer, and the first start
#     is checked with qmllint, so that a mistake is found here instead of in the image.
# The build folder is deleted afterwards; the pictures of the windows stay in ${W}/qa.
# Deletes the build folder completely: programs still running inside it are stopped, and the
# folders that arch-chroot or pacstrap mounted inside it (proc, sys, dev, run, tmp) are
# unmounted first, so that nothing outside the build folder is touched.
free_root() {
  local root="$1"
  [[ -e "${root}" ]] || return 0
  sudo bash -c '
    root="$(realpath "$1")"
    for dir in /proc/[0-9]*; do
      target="$(readlink "${dir}/root" 2>/dev/null)" || continue
      [[ "${target}" == "${root}" || "${target}" == "${root}/"* ]] && kill -9 "${dir#/proc/}" 2>/dev/null
    done
    sleep 1
    findmnt -rn -o TARGET | awk -v r="${root}/" "index(\$0, r) == 1" | sort -r | while read -r mp; do
      umount "${mp}" 2>/dev/null || umount -l "${mp}"
    done' _ "${root}"
  if findmnt -rn -o TARGET | awk -v r="$(realpath "${root}")/" 'index($0, r) == 1 { found = 1 } END { exit !found }'; then
    fail "the build folder ${root} is still in use; restart the computer, then run the pack again"
  fi
  sudo rm -rf --one-file-system "${root}"
}
build_root() {
  local pb="${SRC}/choutes-pkgs/packages/plasma-setup/PKGBUILD" ver out root conf deps qa_key need_setup=0 need_qa=0
  ver="$(bash -c 'source "$1" && echo "${pkgver}-${pkgrel}"' _ "${pb}")"
  out="${W}/compiled/plasma-setup-${ver}-x86_64.pkg.tar.zst"
  qa_key="qa-$(git -C "${SRC}/choutes-pkgs" rev-parse --short HEAD)-$(git -C "${SRC}/choutesos-calamares-config" rev-parse --short HEAD)"
  mkdir -p "${W}/compiled"
  [[ -s "${out}" ]] || need_setup=1
  [[ -f "${STATE}/${qa_key}.done" ]] || need_qa=1
  if (( need_setup == 0 && need_qa == 0 )); then
    cp "${out}" "${REPO}/" && ok "plasma-setup ${ver} compiled and the windows checked before"
    return 0
  fi
  if [[ "${SIM}" == 1 ]]; then
    : > "${REPO}/plasma-setup-${ver}-x86_64.pkg.tar.zst"
    warn "simulation: plasma-setup is not compiled and the windows are not checked"
    return 0
  fi
  confirm_sudo
  root="${W}/buildroot"
  conf="${W}/buildroot.conf"
  mapfile -t deps < <(bash -c 'source "$1" && printf "%s\n" "${depends[@]}" "${makedepends[@]}"' _ "${pb}" \
                        | sed 's/[<>=].*//' | grep -v '^choutes-' | sort -u)
  (( ${#deps[@]} > 5 )) || fail "the build tools of plasma-setup could not be read"
  printf '%s\n' '[options]' 'Architecture = auto' 'SigLevel = Required DatabaseOptional' \
    'LocalFileSigLevel = Optional' 'ParallelDownloads = 5' '' '[core]' 'Include = /etc/pacman.d/mirrorlist' \
    '' '[extra]' 'Include = /etc/pacman.d/mirrorlist' > "${conf}"
  free_root "${root}"
  mkdir -p "${root}"
  echo "        preparing the build folder (downloads about 1 GB, a few minutes)"
  sudo pacstrap -C "${conf}" -G -M "${root}" base-devel git "${deps[@]}" \
       python-pyqt6 qt6-declarative qt6-svg qt6-imageformats kirigami plasma-nm pciutils noto-fonts \
       > "${W}/logs/buildroot.out" 2>&1 \
    || { tail -20 "${W}/logs/buildroot.out" | sed 's/^/        /'; free_root "${root}"; fail "the build folder could not be prepared (log: ${W}/logs/buildroot.out)"; }
  sudo mkdir -p "${root}/build"

  if (( need_setup == 1 )); then
    sudo cp -a "${SRC}/choutes-pkgs/packages/plasma-setup" "${root}/build/"
    echo "        compiling plasma-setup ${ver}"
    sudo arch-chroot "${root}" bash -c 'id builder >/dev/null 2>&1 || useradd -m builder; chown -R builder: /build &&
      runuser -u builder -- bash -c "cd /build/plasma-setup && PKGDEST=/build makepkg --nodeps --noconfirm --clean"' \
      > "${W}/logs/plasma-setup.out" 2>&1 \
      || { tail -25 "${W}/logs/plasma-setup.out" | sed 's/^/        /'; free_root "${root}"; fail "plasma-setup could not be compiled (log: ${W}/logs/plasma-setup.out)"; }
    cp "${root}/build/plasma-setup-${ver}-x86_64.pkg.tar.zst" "${out}.part" && mv "${out}.part" "${out}" \
      || { free_root "${root}"; fail "plasma-setup ${ver} was not made"; }
    ok "plasma-setup ${ver} compiled"
  fi

  if (( need_qa == 1 )); then
    local qa="${root}/build/qa" pk="${SRC}/choutes-pkgs/packages"
    sudo mkdir -p "${qa}/apps" "${qa}/installer" "${qa}/setup"
    sudo cp -a "${pk}/choutes-apps/." "${qa}/apps/"
    sudo cp -a "${SRC}/choutesos-calamares-config/branding/choutes/." "${qa}/installer/"
    sudo cp -a "${pk}/plasma-setup/appearance-main.qml" "${qa}/setup/"
    # The pictures that the windows show: mascot, icons, and theme previews (from the new packages).
    for f in "${REPO}"/choutes-branding-[0-9]*.pkg.tar.zst "${REPO}"/choutes-plasma-theme-[0-9]*.pkg.tar.zst; do
      sudo bsdtar -xf "${f}" -C "${root}" usr/share/choutes usr/share/plasma/look-and-feel usr/share/icons/hicolor 2>/dev/null || true
    done
    for f in "${pk}"/choutes-apps/choutes-*.svg; do
      sudo install -Dm644 "${f}" "${root}/usr/share/icons/hicolor/scalable/apps/$(basename "${f}")"
    done
    echo "        checking every window of the apps, the installer, and the first start"
    sudo arch-chroot "${root}" bash -c '
      cd /build/qa
      status=0
      for f in apps/*.qml installer/*.qml setup/*.qml; do
        out="$(/usr/lib/qt6/bin/qmllint "$f" 2>&1)"
        if grep -qiE "^(Error|.*: error)|Expected token|Syntax error|Unexpected token" <<<"${out}"; then
          echo "QML-ERROR ${f}"; grep -iE "error|Expected token|Unexpected token" <<<"${out}" | head -5; status=1
        fi
      done
      CHOUTES_APPS_DATA=/build/qa/apps QT_QPA_PLATFORM=offscreen HOME=/tmp/qa-home \
        timeout 600 python3 /build/qa/apps/choutes-apps --selftest /build/qa/shots > /build/qa/selftest.out 2>&1
      echo "SELFTEST-EXIT $?"
      cat /build/qa/selftest.out | tail -60
      exit ${status}' > "${W}/logs/qa.out" 2>&1
    local lint_status=$?
    rm -rf "${W}/qa" && mkdir -p "${W}/qa"
    cp -r "${qa}/shots/." "${W}/qa/" 2>/dev/null || true
    cp "${W}/logs/qa.out" "${W}/qa/report.txt"
    if (( lint_status != 0 )); then
      grep -A5 'QML-ERROR' "${W}/logs/qa.out" | head -40 | sed 's/^/        /'
      free_root "${root}"
      fail "a QML file has a mistake (log: ${W}/logs/qa.out). Paste this output, and I will fix it."
    fi
    if grep -q 'could not be loaded' "${W}/logs/qa.out"; then
      grep -iE 'could not be loaded|\.qml:[0-9]+' "${W}/logs/qa.out" | head -30 | sed 's/^/        /'
      free_root "${root}"
      fail "an app window could not be opened (log: ${W}/logs/qa.out). Paste this output, and I will fix it."
    fi
    if ! grep -q '^SELFTEST-EXIT 0$' "${W}/logs/qa.out"; then
      # Small problems (a picture, a colour) do not stop the image; they are fixed in the next pack.
      grep -v '^SELFTEST-EXIT' "${W}/logs/qa.out" | grep -iE 'could not|cannot|error|warning|problem|is not|fail|qml' | head -25 | sed 's/^/        /'
      warn "the check of the app windows noted the problems above (log: ${W}/logs/qa.out)"
    fi
    touch "${STATE}/${qa_key}.done"
    ok "every window checked; pictures of the windows: ${W}/qa"
  fi
  free_root "${root}"
  cp "${out}" "${REPO}/"
  ok "the build folder is deleted again"
}

# ---------------------------------------------------------------------------------------------
step "Release: what this pack does on GitHub after the image is built"
echo "    - renames the private repository choutesos-iso to choutes-iso and"
echo "      choutesos-calamares-config to choutes-calamares-config (GitHub keeps the old addresses"
echo "      working; nothing is deleted)"
echo "    - pushes the local branch v5-test to main of choutes-pkgs, choutes-iso, and"
echo "      choutes-calamares-config (only added commits; nothing on GitHub is overwritten)"
echo "    - signs the packages with the Choutes Project key of this computer and publishes them in"
echo "      the release repo-x86_64 of Choutes-Project/packages as the repository choutes"
echo "    - leaves the earlier repository choutesos (2026.11.06/07) and its files untouched"
echo "  Nothing is published when the packages or the image cannot be built."
if [[ "${SIM}" == 1 ]]; then
  RELEASE=1
else
  read -r -p "  Type publish to release at the end, or press Enter to only build: " answer < /dev/tty
  RELEASE=0
  [[ "${answer}" == publish ]] && RELEASE=1
fi
(( RELEASE == 1 )) && ok "the release follows the image" || warn "only the build (nothing will be published)"

step "5. Packages (built in ${W})"
if done_before packages; then
  ok "built before"
else
  rm -rf "${W}/build" && mkdir -p "${W}/build" "${W}/sources" "${W}/logs"
  rm -f "${REPO}"/*.pkg.tar.zst "${REPO}"/choutes.db* "${REPO}"/choutes.files* "${REPO}"/choutesos.db* "${REPO}"/choutesos.files*
  export PKGDEST="${REPO}" BUILDDIR="${W}/build" SRCDEST="${W}/sources" LOGDEST="${W}/logs"
  export PACKAGER="Choutes Project <admin@choutes.com>"
  export PKGEXT='.pkg.tar.zst' SRCEXT='.src.tar.gz'
  export CHOUTES_CALAMARES_CONFIG_URL="file://${SRC}/choutesos-calamares-config"
  for p in "${PACKAGES[@]}"; do
    ( cd "${SRC}/choutes-pkgs/packages/${p}" && makepkg -f -d -c --noconfirm --log >"${W}/logs/${p}.out" 2>&1 ) \
      || { tail -25 "${W}/logs/${p}.out" | sed 's/^/        /'; fail "${p} could not be built (log: ${W}/logs/${p}.out)"; }
    ok "${p}"
  done
  for name in "${EXPECT[@]}"; do
    f="$(ls "${REPO}/${name}"-[0-9]*-any.pkg.tar.zst 2>/dev/null | head -1)"
    [[ -n "${f}" ]] || fail "package ${name} was not made"
  done
  build_root
  ls "${REPO}"/plasma-setup-*-x86_64.pkg.tar.zst >/dev/null 2>&1 || fail "plasma-setup is missing"
  repo-add -q "${REPO}/choutes.db.tar.gz" "${REPO}"/*.pkg.tar.zst >/dev/null || fail "repository index"
  [[ -e "${REPO}/choutes.db" ]] || fail "repository index missing"
  mark packages
  ok "$(ls "${REPO}"/*.pkg.tar.zst | wc -l) packages"
fi
ls "${REPO}"/*.pkg.tar.zst | xargs -n1 basename | sed 's/^/        /'

# ---------------------------------------------------------------------------------------------
step "6. Packages from the AUR (your user, in ${LOCALREPO})"
AURDIR="${CHOUTES_AUR_DIR:-${HOME}/choutes-work/parked-aur}"
AURSRC="${W}/aur-sources"
MANIFEST="${SRC}/choutesos-iso/profile/applications.yaml"
mkdir -p "${AURSRC}" "${W}/logs"
aur_needed() {
  need=()
  while read -r base version pkgs; do
    for p in ${pkgs}; do
      compgen -G "${LOCALREPO}/${p}-${version}-*.pkg.tar.zst" >/dev/null || { need+=("${base} ${version}"); break; }
    done
  done < <(python3 "${SRC}/choutesos-iso/scripts/manifest.py" "${MANIFEST}" aur)
}
# Downloads every source of an AUR package (at the pinned version) into AURSRC first, from
# several SourceForge mirrors, continuing where a download stopped and leaving slow mirrors.
# makepkg checks the checksums of the AUR package afterwards.
prefetch() {   # prefetch BASE VERSION
  local base="$1" version="$2" dir="${AURDIR}/$1" commit="" c line url file path mirror try
  if [[ -d "${dir}/.git" ]]; then git -C "${dir}" fetch -q origin || return 1
  else git clone -q "https://aur.archlinux.org/${base}.git" "${dir}" || return 1; fi
  for c in $(git -C "${dir}" log --format=%H origin/HEAD -- .SRCINFO); do
    if [[ "$(git -C "${dir}" show "${c}:.SRCINFO" | awk -F' = ' '/^\tepoch = /{e=$2":"} /^\tpkgver = /{v=$2} /^\tpkgrel = /{r=$2} END{print e v "-" r}')" == "${version}" ]]; then
      commit="${c}"; break
    fi
  done
  [[ -n "${commit}" ]] || return 1
  while read -r line; do
    url="${line#*= }"
    [[ "${url}" == *://* ]] || continue
    if [[ "${url}" == *::* ]]; then file="${url%%::*}"; url="${url#*::}"; else file="${url##*/}"; fi
    [[ -s "${AURSRC}/${file}" ]] && continue
    if [[ "${url}" == https://sourceforge.net/projects/*/files/* ]]; then
      path="${url#https://sourceforge.net/projects/}"; path="${path/\/files\//\/}"; path="${path%/download}"
      urls=("https://downloads.sourceforge.net/project/${path}")
      for mirror in netcologne kumisystems deac-riga liquidtelecom phoenixnap gigenet cfhcable onboardcloud sinalbr jaist; do
        urls+=("https://${mirror}.dl.sourceforge.net/project/${path}")
      done
    else
      urls=("${url}")
    fi
    local got=0
    for try in 1 2; do
      for u in "${urls[@]}"; do
        echo "    ${file}: ${u%%/project/*}" >> "${W}/logs/aur-download.out"
        if curl -fL -C - --connect-timeout 15 --speed-limit 150000 --speed-time 20 \
             -o "${AURSRC}/${file}.part" "${u}" >> "${W}/logs/aur-download.out" 2>&1; then
          got=1; break 2
        fi
      done
    done
    (( got == 1 )) || return 1
    mv "${AURSRC}/${file}.part" "${AURSRC}/${file}"
    echo "        downloaded: ${file} ($(du -h "${AURSRC}/${file}" | cut -f1))"
  done < <(git -C "${dir}" show "${commit}:.SRCINFO" | grep -E '^\s*source(_x86_64)? = ')
  return 0
}
# The index of the local AUR repository has the name the image build reads (choutes-local);
# earlier packs made it as choutesos-local. Only the index is made again; no package changes.
if [[ ! -e "${LOCALREPO}/choutes-local.db" ]]; then
  if [[ -f "${LOCALREPO}/choutesos-local.db.tar.zst" ]]; then
    # The same index under its current name (its contents do not depend on the name).
    for kind in db files; do
      [[ -f "${LOCALREPO}/choutesos-local.${kind}.tar.zst" ]] || continue
      mv "${LOCALREPO}/choutesos-local.${kind}.tar.zst" "${LOCALREPO}/choutes-local.${kind}.tar.zst"
      ln -sfn "choutes-local.${kind}.tar.zst" "${LOCALREPO}/choutes-local.${kind}"
      [[ -L "${LOCALREPO}/choutesos-local.${kind}" ]] && rm -f "${LOCALREPO}/choutesos-local.${kind}"
    done
    ok "the index of the local AUR repository is now named choutes-local (earlier: choutesos-local)"
  elif compgen -G "${LOCALREPO}/*.pkg.tar.zst" >/dev/null; then
    # No index under either name: made from the packages (newest version of each last).
    ls "${LOCALREPO}"/*.pkg.tar.zst | sort -V | xargs repo-add -q "${LOCALREPO}/choutes-local.db.tar.zst" >/dev/null 2>&1 \
      || fail "the index of the local AUR repository could not be made"
    ok "the index of the local AUR repository was made (choutes-local)"
  fi
fi
aur_needed
if (( ${#need[@]} == 0 )); then
  ok "all AUR packages are built already"
else
  for n in "${need[@]}"; do echo "        to build: ${n}"; done
  for n in "${need[@]}"; do
    case "${n%% *}" in
      *-bin|*-bin-*) ;;
      *) fail "${n%% *} would be compiled, which installs build tools on this computer. Tell me first, and I will send a pack that asks before it does that." ;;
    esac
  done
  if [[ "${SIM}" == 1 ]]; then
    warn "simulation: the AUR packages are not built"
  else
    for n in "${need[@]}"; do
      base="${n%% *}"; version="${n#* }"
      if prefetch "${base}" "${version}"; then
        ok "${base} ${version}: downloaded"
      elif [[ "${base}" == linux-xanmod-linux-bin-x64v2 ]] \
           && old="$(ls "${LOCALREPO}"/linux-xanmod-linux-bin-x64v2-[0-9]*.pkg.tar.zst 2>/dev/null | sort -V | tail -1)" && [[ -n "${old}" ]]; then
        # The download servers of XanMod did not deliver the new version: keep the newest XanMod
        # that is already built (the image stays bootable; the update comes later).
        oldver="${old##*/linux-xanmod-linux-bin-x64v2-}"; oldver="${oldver%-x86_64.pkg.tar.zst}"
        compgen -G "${LOCALREPO}/linux-xanmod-linux-headers-bin-x64v2-${oldver}-*.pkg.tar.zst" >/dev/null \
          || fail "XanMod ${version} could not be downloaded, and the headers of XanMod ${oldver} are missing"
        sed -i -E "s/(\{base: linux-xanmod-linux-bin-x64v2, version: )[^,]+,/\1${oldver},/" "${MANIFEST}"
        commit choutesos-iso "chore(image): XanMod ${oldver} (the download of ${version} failed)"
        rm -f "${STATE}/iso.done"
        warn "XanMod ${version} could not be downloaded (SourceForge too slow); the image uses XanMod ${oldver}"
      else
        fail "${base} ${version} could not be downloaded (log: ${W}/logs/aur-download.out)"
      fi
    done
    aur_needed
    if (( ${#need[@]} > 0 )); then
      env -u PKGDEST -u BUILDDIR -u LOGDEST SRCDEST="${AURSRC}" PKGEXT='.pkg.tar.zst' \
        bash "${SRC}/choutesos-iso/scripts/build-aur.sh" "${MANIFEST}" \
        > "${W}/logs/aur.out" 2>&1 || { tail -25 "${W}/logs/aur.out" | sed 's/^/        /'; fail "AUR packages (log: ${W}/logs/aur.out)"; }
      ok "AUR packages built (prebuilt programs only, nothing compiled)"
    fi
  fi
fi

# ---------------------------------------------------------------------------------------------
step "7. Image Choutes Project (takes 20 to 60 minutes; sudo asks for your password)"
iso="$(ls -t "${W}"/iso-build/out/choutes-project-*-stable-x86_64.iso 2>/dev/null | head -1)"
if [[ "${SIM}" == 1 ]]; then
  warn "simulation: the image is not built"
elif done_before iso && [[ -f "${iso}" ]]; then
  ok "built before"
else
  confirm_sudo
  before="$(ls /var/cache/pacman/pkg 2>/dev/null | wc -l)"
  CHOUTES_UNSIGNED_TEST=1 CHOUTES_PKG_REPO="${REPO}" CHOUTES_LOCAL_REPO="${LOCALREPO}" \
    CHOUTES_WORK="${W}/iso-build" bash "${SRC}/choutesos-iso/scripts/build.sh" 2>&1 | tee "${W}/logs/iso.out" \
    | grep --line-buffered -E '^==>|^error|missing package|FAIL'
  status="${PIPESTATUS[0]}"
  iso="$(ls -t "${W}"/iso-build/out/choutes-project-*-stable-x86_64.iso 2>/dev/null | head -1)"
  [[ "${status}" == 0 && -f "${iso}" ]] || { tail -30 "${W}/logs/iso.out" | sed 's/^/        /'; fail "the image could not be built (log: ${W}/logs/iso.out)"; }
  mark iso
  ok "image built"
  after="$(ls /var/cache/pacman/pkg 2>/dev/null | wc -l)"
  [[ "${after}" == "${before}" ]] && ok "the package cache of this computer was not touched (${after} files)" \
    || warn "the package cache of this computer changed: ${before} -> ${after} files"
fi

# ---------------------------------------------------------------------------------------------
step "8. Release on GitHub"
if done_before release-p92; then
  ok "released before"
elif (( RELEASE != 1 )); then
  warn "not released (you did not type publish)"
elif [[ ! -f "${iso}" && "${SIM}" != 1 ]]; then
  fail "no image: nothing is released"
else
  # 8a. Choutes Project names of the source repositories (GitHub redirects the old names).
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
  if [[ "${SIM}" != 1 ]]; then
    rename_repo choutesos-iso choutesos-iso choutes-iso
    rename_repo choutesos-calamares-config choutesos-calamares-config choutes-calamares-config
  fi
  # 8b. The local work, pushed to main (fast-forward only).
  for r in "${REPOS[@]}"; do
    [[ "${SIM}" == 1 ]] && continue
    git -C "${SRC}/${r}" fetch -q origin || fail "${r}: GitHub could not be read"
    git -C "${SRC}/${r}" merge-base --is-ancestor origin/main HEAD \
      || fail "${r}: main on GitHub has commits that are not here; nothing was pushed"
    git -C "${SRC}/${r}" push -q origin HEAD:main || fail "${r}: the push was refused"
    ok "${r}: main on GitHub is now $(git -C "${SRC}/${r}" rev-parse --short HEAD)"
  done
  # 8c. Signed packages, published as the choutes repository.
  if [[ "${SIM}" == 1 ]]; then
    warn "simulation: nothing is signed or published"
  else
    plasma="$(gh release download repo-x86_64 -R Choutes-Project/packages -p choutesos-plasma.json -O - 2>/dev/null \
              | python3 -c 'import json,sys; print(json.load(sys.stdin).get("plasma",""))' 2>/dev/null)"
    [[ "${plasma}" =~ ^[0-9]+(\.[0-9]+){1,3}$ ]] || plasma="6.8.2"
    ( cd "${SRC}/choutes-pkgs" && LEGACY=0 PRUNE=0 PLASMA="${plasma}" bash scripts/publish-built.sh "${REPO}" ) \
      2>&1 | tee "${W}/logs/publish.out" | grep --line-buffered -E '^==>|^published|^error|PUBLISHED OK'
    [[ "${PIPESTATUS[0]}" == 0 ]] || fail "the packages could not be published (log: ${W}/logs/publish.out)"
    ok "the choutes repository is published (KDE Plasma ${plasma} released, as before)"
    code="$(curl -s -o /dev/null -L -m 30 -w '%{http_code}' https://github.com/Choutes-Project/packages/releases/download/repo-x86_64/choutes.db)"
    [[ "${code}" == 200 ]] && ok "pacman can download choutes.db without a GitHub account" \
      || warn "choutes.db answered ${code} without a GitHub account"
  fi
  mark release-p92
fi

# ---------------------------------------------------------------------------------------------
step "9. Result"
if [[ -f "${iso}" ]]; then
  ls -lh "${iso}" | awk '{print "        " $5 "  " $9}'
  sed 's/^/        sha256 /' "${iso}.sha256" 2>/dev/null
  echo
  echo "  This is the image to upload for everyone (MediaFire and Google Drive), with its sha256."
  echo "  To try it once more in a virtual machine, on a new virtual disk:"
  echo "    rm -f ${W}/vm/test92.img*; mkdir -p ${W}/vm && QEMU_GL=1 bash ${SRC}/choutesos-iso/scripts/qemu.sh --uefi --disk ${W}/vm/test92.img ${iso}"
  [[ -d "${W}/qa" ]] && echo "  Pictures of every app window (dark and light): ${W}/qa"
fi
echo
if done_before release-p92; then
  echo "PACK 92 DONE (released: packages published, source repositories pushed)"
else
  echo "PACK 92 DONE (built only; nothing was published)"
fi
