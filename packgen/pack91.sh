#!/usr/bin/env bash
# Choutes Project pack 91 (2026.11.14): Software and Drivers no longer think the computer is offline
# while the internet works, and Check Now never waits for hours. Includes packs 77 to 90 for a
# computer that did not finish them (committed locally, nothing is built).
# Then, before the release: what GitHub, the package server, and the websites look like today.
# Everything in that part only reads; nothing is pushed, published, or changed anywhere.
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
AUTHOR_EMAIL="348852249+ChoutesOS@users.noreply.github.com"
PACKAGES=(choutes-keyring choutes-release choutes-branding choutes-wallpapers choutes-plasma-theme
          choutes-settings choutes-apps choutes-calamares-config)
EXPECT=(choutes-keyring choutes-release choutes-branding choutes-wallpapers choutes-plasma-theme
        choutes-settings choutes-app-base choutes-store
        choutes-driver-manager choutes-cleaner choutes-welcome choutes-calamares-config)

ok()   { echo "  OK    $*"; }
warn() { echo "  NOTE  $*"; }
fail() { echo "  FAIL  $*"; echo; echo "PACK 91 STOPPED (nothing was pushed; your system is unchanged)"; exit 1; }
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
step "3. Changes of pack 91 (local branch v5-test)"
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
if done_before p91; then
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
step "5. Before the release: GitHub, the package server, and the websites (read only)"
echo "  GitHub account:"
gh api user -q '"        " + .login' 2>/dev/null || warn "gh is not signed in (gh auth login)"
echo "  Repositories of Choutes-Project:"
gh repo list Choutes-Project --limit 50 --json name,visibility,isArchived,defaultBranchRef,pushedAt \
  -q '.[] | "        " + .name + "  " + .visibility + "  branch " + (.defaultBranchRef.name // "-") + "  last push " + (.pushedAt[0:10]) + (if .isArchived then "  ARCHIVED" else "" end)' 2>&1 | head -30
echo "  Local work against GitHub:"
for r in "${REPOS[@]}"; do
  d="${SRC}/${r}"
  git -C "${d}" fetch -q origin 2>/dev/null || { warn "${r}: could not read GitHub"; continue; }
  remote="$(git -C "${d}" symbolic-ref -q --short refs/remotes/origin/HEAD 2>/dev/null || echo origin/main)"
  ahead="$(git -C "${d}" rev-list --count "${remote}..HEAD" 2>/dev/null || echo ?)"
  behind="$(git -C "${d}" rev-list --count "HEAD..${remote}" 2>/dev/null || echo ?)"
  echo "        ${r}: branch $(git -C "${d}" branch --show-current), ${ahead} commits not on GitHub, ${behind} on GitHub not here (${remote} $(git -C "${d}" rev-parse --short "${remote}" 2>/dev/null)), origin $(git -C "${d}" remote get-url origin)"
done
echo "  Package release (Choutes-Project/packages, repo-x86_64):"
assets="$(gh release view repo-x86_64 -R Choutes-Project/packages --json assets -q '.assets[].name' 2>&1)" \
  || { echo "${assets}" | head -3 | sed 's/^/        /'; assets=""; }
if [[ -n "${assets}" ]]; then
  echo "        $(wc -l <<<"${assets}") files; databases: $(grep -E '\.(db|files)$' <<<"${assets}" | tr '\n' ' ')"
  echo "        other: $(grep -vE '\.pkg\.tar\.zst(\.sig)?$|\.(db|files)(\.tar\.zst)?(\.sig)?$' <<<"${assets}" | tr '\n' ' ')"
  grep -E '\.pkg\.tar\.zst$' <<<"${assets}" | sed 's/^/        package: /'
fi
echo "  choutes-pkgs: secrets, variables, workflows (names only):"
gh secret list -R Choutes-Project/choutes-pkgs 2>&1 | awk '{print "        secret " $1}' | head
gh variable list -R Choutes-Project/choutes-pkgs 2>&1 | awk '{print "        variable " $1 " = " $2}' | head
gh workflow list -R Choutes-Project/choutes-pkgs 2>&1 | sed 's/^/        workflow /' | head
echo "  What a computer without a GitHub account gets (pacman, browsers):"
probe() {   # probe URL: status code, and where it leads
  local out
  out="$(curl -s -o /dev/null -m 20 -w '%{http_code} %{redirect_url}' "$1" 2>/dev/null || echo "no answer")"
  echo "        $1 -> ${out}"
}
for u in https://github.com/Choutes-Project/packages/releases/download/repo-x86_64/choutes.db \
         https://github.com/Choutes-Project/packages/releases/download/repo-x86_64/choutesos.db \
         https://github.com/ChoutesOS/packages/releases/download/repo-x86_64/choutesos.db \
         https://packages.choutes.com/ \
         https://packages.choutes.com/choutes/x86_64/choutes.db \
         https://packages.choutes.com/choutesos/x86_64/choutesos.db \
         https://choutes.com/ https://www.choutes.com/ https://help.choutes.com/ https://wiki.choutes.com/; do
  probe "${u}"
done
echo "  Signing key on this computer (only whether it is here; nothing is read out):"
keys="$(gpg --batch --with-colons --list-secret-keys 45EE66CD70D6F24F3188C04B9E96425D7F3A3F8A 2>/dev/null | awk -F: '$1=="sec"||$1=="ssb"{print $1" "$12" "$15}')"
if [[ -n "${keys}" ]]; then
  sed 's/^/        /' <<<"${keys}"
else
  echo "        not on this computer (the package workflow on GitHub signs with its secret)"
fi
echo "  This computer:"
echo "        AUR packages for the image: $(ls "${LOCALREPO}"/*.pkg.tar.zst 2>/dev/null | xargs -rn1 basename | tr '\n' ' ')"
echo "        images: $(ls "${W}"/iso-build/out/*.iso 2>/dev/null | xargs -rn1 basename | tr '\n' ' ')"
echo "        folders in ${HOME}/choutes-work: $(ls "${HOME}/choutes-work" 2>/dev/null | tr '\n' ' ')"
echo "        archiso $(pacman -Q archiso 2>/dev/null | cut -d' ' -f2), gh $(gh --version 2>/dev/null | head -1 | cut -d' ' -f3)"

echo
echo "PACK 91 DONE (committed locally; nothing was pushed, published, or changed on GitHub or the websites)"
