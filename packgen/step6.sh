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

