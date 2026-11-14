#!/usr/bin/env bash
# Choutes Project pack 70e: the first test image of Choutes Project 5.0 (new desktop, no KDE Plasma).
# Everything is written inside ~/choutesos-work/v5. Nothing is pushed to GitHub.
# The image build itself uses sudo (mkarchiso), like every earlier image build.
# The pack can be run again: finished steps are skipped.
set -uo pipefail

PACK="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
W="${CHOUTES_V5:-${HOME}/choutesos-work/v5}"
SRC="${W}/src"
REPO="${W}/repo/x86_64"
STATE="${W}/state"
LOCALREPO="${CHOUTESOS_LOCAL_REPO:-${HOME}/choutesos-work/localrepo/x86_64}"
SIM="${CHOUTES_SIM:-0}"
REPOS=(choutes-pkgs choutesos-iso choutesos-calamares-config)
AUTHOR_NAME="ChoutesOS"
AUTHOR_EMAIL="348852249+ChoutesOS@users.noreply.github.com"
PACKAGES=(choutesos-keyring choutesos-release choutesos-branding choutesos-backgrounds choutesos-desktop
          choutesos-system-settings choutesos-first-start choutesos-apps choutesos-calamares-config)
EXPECT=(choutesos-keyring choutesos-release choutesos-branding choutesos-backgrounds choutesos-desktop
        choutesos-system-settings choutesos-first-start choutesos-app-base choutesos-store
        choutesos-driver-manager choutesos-cleaner choutesos-welcome choutesos-calamares-config)

ok()   { echo "  OK    $*"; }
warn() { echo "  NOTE  $*"; }
fail() { echo "  FAIL  $*"; echo; echo "PACK 70E STOPPED (nothing was pushed; your system is unchanged)"; exit 1; }
done_before() { [[ -f "${STATE}/$1.done" ]]; }
mark() { touch "${STATE}/$1.done"; }
step() { echo; echo "== $*"; }

mkdir -p "${W}" "${SRC}" "${REPO}" "${STATE}"

# ---------------------------------------------------------------------------------------------
step "1. This computer"
(( EUID != 0 )) || fail "run this as your normal user, not as root"
for tool in git gh makepkg repo-add python3 bsdtar curl sha256sum; do
  command -v "${tool}" >/dev/null || fail "${tool} is missing"
done
if [[ "${SIM}" != 1 ]]; then
  for tool in mkarchiso flatpak ostree qemu-system-x86_64; do
    command -v "${tool}" >/dev/null || fail "${tool} is missing"
  done
  python3 -c 'import yaml' 2>/dev/null || fail "python-yaml is missing"
fi
free_gb=$(( $(df --output=avail -k "${W}" | tail -1) / 1024 / 1024 ))
(( free_gb >= 60 )) || [[ "${SIM}" == 1 ]] || fail "only ${free_gb} GB free in ${W}; the image build needs about 60 GB"
ok "${free_gb} GB free, work folder ${W}"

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
step "3. Choutes Project 5.0 changes (local branch v5-test)"
check_base() {   # check_base REPO: the files to change are exactly the expected versions
  local r="$1" bad=0 st hash path actual
  while read -r st hash path; do
    [[ -n "${st}" ]] || continue
    case "${st}" in
      M|D)
        if [[ ! -f "${SRC}/${r}/${path}" ]]; then echo "        missing: ${path}"; bad=1; continue; fi
        actual="$(sha256sum "${SRC}/${r}/${path}" | cut -d' ' -f1)"
        [[ "${actual}" == "${hash}" ]] || { echo "        different: ${path}"; bad=1; } ;;
      E) [[ -f "${SRC}/${r}/${path}" ]] || { echo "        missing: ${path}"; bad=1; } ;;
      A)
        if [[ -e "${SRC}/${r}/${path}" ]] && ! cmp -s "${SRC}/${r}/${path}" "${PACK}/overlay/${r}/${path}"; then
          echo "        exists already: ${path}"; bad=1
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
      M|A) install -D -m "$(stat -c %a "${PACK}/overlay/${r}/${path}")" "${PACK}/overlay/${r}/${path}" "${SRC}/${r}/${path}" ;;
      D) git -C "${SRC}/${r}" rm -q -- "${path}" ;;
      E) ;;   # edited in place below
    esac
  done < "${PACK}/changes/${r}.list"
}
edit_calamares_pkgbuild() {   # edit_calamares_pkgbuild COMMIT: the package of the installer, 5.0.0
  local f="${SRC}/choutes-pkgs/packages/choutesos-calamares-config/PKGBUILD"
  sed -i -E -e "s/^pkgver=.*/pkgver=5.0.0/" -e "s/^pkgrel=.*/pkgrel=1/" -e "s/^_commit=.*/_commit=$1/" \
    -e "s#github.com/ChoutesOS/choutesos-calamares-config#github.com/Choutes-Project/choutesos-calamares-config#g" \
    -e "s#^pkgdesc=.*#pkgdesc='Choutes Project configuration, branding, and slideshow for the Calamares installer'#" \
    -e "s#^\# Maintainer: .*#\# Maintainer: Choutes Project <admin@choutes.com>#" "${f}"
  grep -q '^pkgver=5.0.0$' "${f}" && grep -q "^_commit=$1$" "${f}" && grep -q 'CHOUTESOS_CALAMARES_CONFIG_URL' "${f}" \
    && grep -q 'branding/choutesos' "${f}" || fail "the installer package could not be set to 5.0.0"
}
commit() {   # commit REPO MESSAGE
  git -C "${SRC}/$1" add -A
  git -C "${SRC}/$1" -c user.name="${AUTHOR_NAME}" -c user.email="${AUTHOR_EMAIL}" commit -q -m "$2" \
    || fail "$1: commit failed"
}
newest_xanmod() {
  curl -fsS --max-time 20 'https://aur.archlinux.org/rpc/v5/info?arg[]=linux-xanmod-linux-bin-x64v2' \
    | python3 -c 'import json,sys; r=json.load(sys.stdin)["results"]; print(r[0]["Version"] if r else "")' 2>/dev/null
}

if done_before apply; then
  ok "applied before (branch v5-test)"
else
  for r in "${REPOS[@]}"; do
    if [[ "$(git -C "${SRC}/${r}" branch --show-current)" == v5-test ]]; then
      fail "${r} is on v5-test but the pack did not finish this step; remove ${SRC} and run again"
    fi
    [[ -z "$(git -C "${SRC}/${r}" status --porcelain)" ]] || fail "${r} has local changes"
    check_base "${r}" || fail "${r}: the files on GitHub are not the expected versions (listed above)"
    ok "${r}: the files to change are the expected versions"
  done
  # Installer configuration first: its commit goes into the package of it.
  for r in "${REPOS[@]}"; do git -C "${SRC}/${r}" checkout -q -b v5-test || fail "${r}: no branch"; done
  apply_changes choutesos-calamares-config
  commit choutesos-calamares-config "feat: Choutes Project 5.0 installer: the new desktop, a first start of its own, and the internet connection before the installer"
  cal_commit="$(git -C "${SRC}/choutesos-calamares-config" rev-parse HEAD)"
  apply_changes choutesos-iso
  xanmod="$(newest_xanmod)"
  if [[ "${xanmod}" =~ ^[0-9][0-9.]*-[0-9]+$ ]]; then
    sed -i -E "s/(\{base: linux-xanmod-linux-bin-x64v2, version: )[^,]+,/\1${xanmod},/" "${SRC}/choutesos-iso/profile/applications.yaml"
    grep -q "linux-xanmod-linux-bin-x64v2, version: ${xanmod}," "${SRC}/choutesos-iso/profile/applications.yaml" \
      || fail "the XanMod version could not be set"
    ok "XanMod kernel: newest version ${xanmod}"
  else
    warn "the AUR did not answer; XanMod stays at the version of the manifest"
  fi
  commit choutesos-iso "feat: Choutes Project 5.0 image: the new desktop without KDE Plasma, version 5.0, newest XanMod"
  apply_changes choutes-pkgs
  edit_calamares_pkgbuild "${cal_commit}"
  commit choutes-pkgs "feat: Choutes Project 5.0: the new desktop, Settings, first start, new names and icons, new logo and wallpapers"
  mark apply
  ok "changes applied and committed locally (not pushed)"
fi

# Fixes after pack 70b, for a branch v5-test made by an earlier pack: FILE OLD-SHA REPO.
FIXES=("profile/airootfs/usr/local/bin/choutesos-network c825874c73bbb7b2ecb6527cde71395f6036bb87880601c8d70e3d394b67d069 choutesos-iso"
       "scripts/build.sh 5cec23e346ad42a067f92007cc05f49826dcaf00d46212ccae94b2ae0a49c1a3 choutesos-iso")
for fix in "${FIXES[@]}"; do
  read -r path old r <<<"${fix}"
  cur="$(sha256sum "${SRC}/${r}/${path}" | cut -d' ' -f1)"
  new="$(sha256sum "${PACK}/overlay/${r}/${path}" | cut -d' ' -f1)"
  if [[ "${cur}" == "${new}" ]]; then
    continue
  elif [[ "${cur}" == "${old}" ]]; then
    install -m755 "${PACK}/overlay/${r}/${path}" "${SRC}/${r}/${path}"
    commit "${r}" "fix: ${path##*/} (pack 70e)"
    [[ "${path}" == scripts/build.sh ]] || rm -f "${STATE}/checks.done" "${STATE}/packages.done"
    rm -f "${STATE}/iso.done"
    ok "updated: ${path##*/}"
  else
    fail "${r}: ${path} is not the expected version"
  fi
done

# ---------------------------------------------------------------------------------------------
step "4. Checks of the new programs"
if done_before checks; then
  ok "passed before"
else
  pk="${SRC}/choutes-pkgs/packages"
  for f in "${pk}/choutesos-desktop/choutes-desktop" "${pk}/choutesos-system-settings/choutes-settings" \
           "${pk}/choutesos-first-start/first-start" "${SRC}/choutesos-iso/profile/airootfs/usr/local/bin/choutesos-network" \
           "${pk}/choutesos-apps/choutesos-apps"; do
    python3 - "${f}" <<'PY' || fail "Python syntax: ${f}"
import ast, sys
ast.parse(open(sys.argv[1], encoding="utf-8").read(), sys.argv[1])
PY
  done
  for f in "${pk}"/choutesos-desktop/choutes-{session,wm,lock} "${pk}"/choutesos-first-start/{session,check-system,autologin-once} \
           "${SRC}"/choutesos-iso/profile/airootfs/usr/local/bin/choutesos-{install,installer-session,live-setup} \
           "${SRC}"/choutesos-calamares-config/scripts/*.sh "${SRC}/choutesos-iso/scripts/build.sh"; do
    bash -n "${f}" || fail "shell syntax: ${f}"
  done
  ok "Python and shell syntax"
  # The desktop settings, written into a test folder (not your own settings).
  t="${W}/test-home"; rm -rf "${t}"; mkdir -p "${t}"
  for layout in windows11 windows10 macos cosmic; do
    HOME="${t}" XDG_CONFIG_HOME="${t}/.config" XDG_RUNTIME_DIR="${t}/run" python3 - "${pk}/choutesos-desktop" "${layout}" <<'PY' || fail "desktop settings (${layout})"
import configparser, importlib.machinery, importlib.util, sys, xml.dom.minidom
from pathlib import Path
d, layout = sys.argv[1], sys.argv[2]
loader = importlib.machinery.SourceFileLoader("cd", f"{d}/choutes-desktop")
spec = importlib.util.spec_from_loader("cd", loader); m = importlib.util.module_from_spec(spec); loader.exec_module(m)
m.SHARE = Path(d)
for theme in ("dark", "light"):
    v = dict(m.DEFAULTS, layout=layout, theme=theme)
    c = configparser.ConfigParser(strict=True, interpolation=None); c.read_string(m.panel_conf(v))
    for p in c["General"]["panels"].split(", "):
        for plugin in c[p]["plugins"].split(", "):
            assert plugin in c, f"{layout}: no section for {plugin}"
    configparser.ConfigParser(strict=True, interpolation=None).read_string(m.lxqt_conf(v))
    xml.dom.minidom.parseString(m.openbox_xml(v))
    m.kdeglobals(v)
print(f"    {layout}: panel, colours, window manager")
PY
  done
  ok "desktop settings for all four layouts"
  if [[ "${SIM}" == 1 ]]; then
    warn "simulation: the windows are not opened"
  else
    python3 -c 'import PySide6' 2>/dev/null || fail "PySide6 is missing on this computer (needed only for this check)"
    qml_check() {   # qml_check NAME COMMAND...: opens a window off screen for a moment
      local name="$1" out; shift
      out="$(QT_QPA_PLATFORM=offscreen timeout 60 "$@" 2>&1)"; local rc=$?
      if (( rc != 0 )) || grep -Eq 'is not a type|is not installed|Cannot assign to non-existent|Expected token|Syntax error|failed to load component' <<<"${out}"; then
        echo "${out}" | tail -20 | sed 's/^/        /'
        fail "${name} does not open"
      fi
      local warnings; warnings="$(grep -c 'qml: \|\.qml:' <<<"${out}")"
      ok "${name} opens (${warnings} QML messages)"
    }
    qml_check "Settings" env CHOUTES_SETTINGS_SMOKE=1 CHOUTES_SETTINGS_QML="${pk}/choutesos-system-settings" \
      python3 "${pk}/choutesos-system-settings/choutes-settings"
    qml_check "First start" env CHOUTES_FIRST_START_TEST=1 CHOUTES_FIRST_START_SMOKE=1 \
      CHOUTES_FIRST_START_QML="${pk}/choutesos-first-start/FirstStart.qml" python3 "${pk}/choutesos-first-start/first-start"
    qml_check "Internet connection of the installer" env CHOUTES_NETWORK_SMOKE=1 \
      CHOUTES_NETWORK_QML="${SRC}/choutesos-iso/profile/airootfs/usr/local/share/choutes/Network.qml" \
      python3 "${SRC}/choutesos-iso/profile/airootfs/usr/local/bin/choutesos-network"
    lint="$(command -v qmllint || command -v qmllint6 || ls /usr/lib/qt6/bin/qmllint 2>/dev/null || true)"
    if [[ -n "${lint}" ]]; then
      "${lint}" "${pk}/choutesos-desktop/sddm-Main.qml" >"${W}/qmllint.txt" 2>&1
      if ! grep -Eq 'Error:|Expected token|Syntax error' "${W}/qmllint.txt"; then
        ok "login screen (QML check)"
      else
        sed 's/^/        /' "${W}/qmllint.txt" | head -12; fail "login screen QML"
      fi
    else
      warn "qmllint is not installed; the login screen is checked in the virtual machine"
    fi
  fi

  # Every package of the image and of the new packages must exist in Arch Linux (checked with
  # the package lists that this computer already has; nothing is installed).
  if [[ "${SIM}" != 1 ]]; then
    aur_names="$(python3 "${SRC}/choutesos-iso/scripts/manifest.py" "${SRC}/choutesos-iso/profile/applications.yaml" aur | awk '{for (i=3;i<=NF;i++) print $i}')"
    wanted="$( { python3 "${SRC}/choutesos-iso/scripts/manifest.py" "${SRC}/choutesos-iso/profile/applications.yaml" packages
                 for d in choutesos-desktop choutesos-system-settings choutesos-first-start; do
                   ( source "${pk}/${d}/PKGBUILD"; printf '%s\n' "${depends[@]}" )
                 done; } | grep -v '^#' | grep -v '^choutesos-' | grep -v '^lib32-' | grep -vxF -f <(echo "${aur_names}") | sort -u)"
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
step "5. Packages (built in ${W}, not signed: for this test image only)"
if done_before packages; then
  ok "built before"
else
  rm -rf "${W}/build" && mkdir -p "${W}/build" "${W}/sources" "${W}/logs"
  rm -f "${REPO}"/*.pkg.tar.zst "${REPO}"/choutesos.db* "${REPO}"/choutesos.files*
  export PKGDEST="${REPO}" BUILDDIR="${W}/build" SRCDEST="${W}/sources" LOGDEST="${W}/logs"
  export PACKAGER="Choutes Project <admin@choutes.com>"
  export PKGEXT='.pkg.tar.zst' SRCEXT='.src.tar.gz'
  export CHOUTESOS_CALAMARES_CONFIG_URL="file://${SRC}/choutesos-calamares-config"
  for p in "${PACKAGES[@]}"; do
    ( cd "${SRC}/choutes-pkgs/packages/${p}" && makepkg -f -d -c --noconfirm --log >"${W}/logs/${p}.out" 2>&1 ) \
      || { tail -25 "${W}/logs/${p}.out" | sed 's/^/        /'; fail "${p} could not be built (log: ${W}/logs/${p}.out)"; }
    ok "${p}"
  done
  for name in "${EXPECT[@]}"; do
    f="$(ls "${REPO}/${name}"-[0-9]*-any.pkg.tar.zst 2>/dev/null | head -1)"
    [[ -n "${f}" ]] || fail "package ${name} was not made"
    if bsdtar -xOf "${f}" .PKGINFO | grep -E '^depend = ' | grep -Eiq 'plasma|kwin|systemsettings'; then
      fail "${name} depends on KDE Plasma"
    fi
  done
  repo-add -q "${REPO}/choutesos.db.tar.gz" "${REPO}"/*.pkg.tar.zst >/dev/null || fail "repository index"
  [[ -e "${REPO}/choutesos.db" ]] || fail "repository index missing"
  mark packages
  ok "$(ls "${REPO}"/*.pkg.tar.zst | wc -l) packages, none needs KDE Plasma"
fi
ls "${REPO}"/*.pkg.tar.zst | xargs -n1 basename | sed 's/^/        /'

# ---------------------------------------------------------------------------------------------
step "6. Packages from the AUR (your user, in ${LOCALREPO})"
AURDIR="${CHOUTESOS_AUR_DIR:-${HOME}/choutesos-work/parked-aur}"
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
step "7. Image Choutes Project 5.0 (takes 20 to 60 minutes; sudo asks for your password)"
iso="${W}/iso-build/out/choutes-project-5.0-x86_64.iso"
if [[ "${SIM}" == 1 ]]; then
  warn "simulation: the image is not built"
elif done_before iso && [[ -f "${iso}" ]]; then
  ok "built before"
else
  flatroot=/var/lib/choutesos-build/flatpak
  [[ -d "${flatroot}" ]] && flatstate="exists already, from an earlier image build" || flatstate="new"
  echo
  echo "  The image build runs as administrator (sudo). What it writes:"
  echo "    - the image and its work files, in ${W}/iso-build"
  echo "    - downloaded packages, in ${W}/iso-build/pkgcache (not in the package cache of this computer)"
  echo "    - the Flatpak applications of the image, in ${flatroot} (${flatstate})"
  echo "      This folder cannot be in your home folder: Flatpak cannot open private home folders"
  echo "      while it prepares some applications (for example Spotify). Delete it when you want:"
  echo "      sudo rm -rf /var/lib/choutesos-build"
  echo "  Nothing is installed or changed in your Arch Linux system: no packages, keys, services, or settings."
  read -r -p "  Type yes to build the image: " answer < /dev/tty
  [[ "${answer}" == yes ]] || fail "the image was not built (you did not type yes)"
  before="$(ls /var/cache/pacman/pkg 2>/dev/null | wc -l)"
  CHOUTESOS_UNSIGNED_TEST=1 CHOUTESOS_PKG_REPO="${REPO}" CHOUTESOS_LOCAL_REPO="${LOCALREPO}" \
    CHOUTESOS_WORK="${W}/iso-build" bash "${SRC}/choutesos-iso/scripts/build.sh" 2>&1 | tee "${W}/logs/iso.out" \
    | grep -E '^==>|^error|missing package|FAIL'
  [[ "${PIPESTATUS[0]}" == 0 && -f "${iso}" ]] || { tail -30 "${W}/logs/iso.out" | sed 's/^/        /'; fail "the image could not be built (log: ${W}/logs/iso.out)"; }
  mark iso
  ok "image built"
  after="$(ls /var/cache/pacman/pkg 2>/dev/null | wc -l)"
  [[ "${after}" == "${before}" ]] && ok "the package cache of this computer was not touched (${after} files)" \
    || warn "the package cache of this computer changed: ${before} -> ${after} files"
fi

# ---------------------------------------------------------------------------------------------
step "8. Result"
if [[ -f "${iso}" ]]; then
  ls -lh "${iso}" | awk '{print "        " $5 "  " $9}'
  sed 's/^/        sha256 /' "${iso}.sha256" 2>/dev/null
  echo
  echo "  Test it in a virtual machine (a new virtual disk in ${W}/vm):"
  echo "    mkdir -p ${W}/vm && bash ${SRC}/choutesos-iso/scripts/qemu.sh --uefi --disk ${W}/vm/test.img ${iso}"
fi
echo
echo "PACK 70E DONE (nothing was pushed to GitHub)"
