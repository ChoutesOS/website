#!/usr/bin/env python3
"""Renames the old project name (choutesos / ChoutesOS / CHOUTESOS) to Choutes Project names in a
git working tree: file and folder names, the text of every text file, and the files inside the
bundled .tar.gz archives (which get new names too).

Identifiers become "choutes" / "Choutes" / "CHOUTES"; the name in sentences becomes
"Choutes Project". A few strings keep the old name on purpose (see KEEP).
usage: rename.py REPO_DIR [--dry-run]"""
import io, os, re, subprocess, sys, tarfile, tempfile
from pathlib import Path

KEEP = [
    "348852249+ChoutesOS@users.noreply.github.com",   # the GitHub account of the project
    "choutesos-work",                                  # build folder on the developer's computer
    "choutesos-build",                                 # (renamed by the pack itself)
]

SPECIAL = [
    (re.compile(r"choutesoslts"), "choutes-lts"),
    (re.compile(r"choutesossafe"), "choutes-safe"),
    (re.compile(r"github\.com/ChoutesOS/choutesos-calamares-config"), "github.com/Choutes-Project/choutes-calamares-config"),
    (re.compile(r"sociabuzz\.com/choutesos/donate"), "sociabuzz.com/choutesproject/tribe"),
]

RULES = [
    (re.compile(r"CHOUTESOS"), "CHOUTES"),
    (re.compile(r"choutesos"), "choutes"),
    # Identifiers: ChoutesOS-purple, ChoutesOSLight, ChoutesOS.profile, Theme=ChoutesOS, icons/ChoutesOS ...
    (re.compile(r"ChoutesOS(?=[A-Za-z0-9_-])"), "Choutes"),
    (re.compile(r"ChoutesOS(?=\.(?:profile|colorscheme|colors)\b)"), "Choutes"),
    (re.compile(r"(?<=[=/_-])ChoutesOS\b"), "Choutes"),
    (re.compile(r"ChoutesOS(?=/)"), "Choutes"),
    (re.compile(r"(?<=-n )ChoutesOS\b"), "Choutes"),
    # Everything else is the name in a sentence.
    (re.compile(r"ChoutesOS"), "Choutes Project"),
]


def convert(text):
    masks = {}
    for i, k in enumerate(KEEP):
        token = f"\x00KEEP{i}\x00"
        masks[token] = k
        text = text.replace(k, token)
    for rx, rep in SPECIAL + RULES:
        text = rx.sub(rep, text)
    for token, k in masks.items():
        text = text.replace(token, k)
    return text


def convert_name(name):
    for k in KEEP:
        if k in name:
            return name
    name = re.sub("choutesos", "choutes", name)
    name = re.sub("ChoutesOS", "Choutes", name)
    return re.sub("CHOUTESOS", "CHOUTES", name)


def is_text(data):
    if b"\x00" in data[:65536]:
        return False
    try:
        data.decode("utf-8")
        return True
    except UnicodeDecodeError:
        return False


def convert_tarball(src, dst):
    with tarfile.open(src) as tin, tarfile.open(dst, "w:gz", compresslevel=9) as tout:
        for m in tin.getmembers():
            n = tarfile.TarInfo(convert_name(m.name))
            n.mode, n.mtime, n.type, n.uid, n.gid, n.uname, n.gname = m.mode, m.mtime, m.type, 0, 0, "", ""
            if m.issym() or m.islnk():
                n.linkname = convert_name(m.linkname)
                tout.addfile(n)
            elif m.isfile():
                data = tin.extractfile(m).read()
                if is_text(data):
                    data = convert(data.decode("utf-8")).encode("utf-8")
                n.size = len(data)
                tout.addfile(n, io.BytesIO(data))
            else:
                tout.addfile(n)


def main():
    repo = Path(sys.argv[1]).resolve()
    dry = "--dry-run" in sys.argv
    files = subprocess.run(["git", "-C", str(repo), "ls-files"], capture_output=True, text=True,
                           check=True).stdout.splitlines()
    changed = renamed = 0
    for rel in files:
        path = repo / rel
        newrel = "/".join(convert_name(p) for p in rel.split("/"))
        newpath = repo / newrel
        if newrel != rel and (newpath.exists() or newpath.is_symlink()):
            sys.exit(f"name clash: {rel} -> {newrel}")
        if path.is_symlink():
            target = os.readlink(path)
            newtarget = "/".join(convert_name(p) for p in target.split("/"))
            if dry:
                if (newrel, newtarget) != (rel, target):
                    print("L " + rel + " -> " + newrel + " (" + newtarget + ")")
                continue
            if (newrel, newtarget) != (rel, target):
                path.unlink()
                newpath.parent.mkdir(parents=True, exist_ok=True)
                os.symlink(newtarget, newpath)
                renamed += 1
            continue
        if not path.is_file():
            continue
        data = path.read_bytes()
        if rel.endswith(".tar.gz"):
            if dry:
                print("archive", rel, "->", newrel)
                continue
            tmp = Path(tempfile.mkstemp(suffix=".tar.gz")[1])
            convert_tarball(path, tmp)
            path.unlink()
            newpath.parent.mkdir(parents=True, exist_ok=True)
            os.replace(tmp, newpath)
            os.chmod(newpath, 0o644)
            renamed += 1
            continue
        new = data
        if is_text(data):
            new = convert(data.decode("utf-8")).encode("utf-8")
        if dry:
            if new != data or newrel != rel:
                print(("M " if new != data else "  ") + rel + (" -> " + newrel if newrel != rel else ""))
            continue
        if new != data:
            changed += 1
        mode = path.stat().st_mode
        if newrel != rel:
            renamed += 1
            newpath.parent.mkdir(parents=True, exist_ok=True)
            path.unlink()
            newpath.write_bytes(new)
            os.chmod(newpath, mode)
        elif new != data:
            path.write_bytes(new)
    # Remove folders left empty by the renames.
    if not dry:
        for d in sorted((p for p in repo.rglob("*") if p.is_dir() and ".git" not in p.parts),
                        key=lambda p: len(p.parts), reverse=True):
            if not any(d.iterdir()):
                d.rmdir()
    print(f"{repo.name}: {changed} files changed, {renamed} renamed")


if __name__ == "__main__":
    main()
