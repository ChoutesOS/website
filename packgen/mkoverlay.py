#!/usr/bin/env python3
"""Writes overlay/<repo>/ and changes/<repo>.list for a pack: M/A/D lines with base hashes."""
import hashlib, os, shutil, subprocess, sys
repo, base, name, out = sys.argv[1:5]
def git(*a, binary=False):
    return subprocess.run(["git", "-C", repo, *a], capture_output=True, check=True, text=not binary).stdout
lines = []
for row in git("diff", "--name-status", "--no-renames", base, "HEAD").splitlines():
    st, path = row.split("\t", 1)
    if st in ("M", "D"):
        h = hashlib.sha256(git("show", f"{base}:{path}", binary=True)).hexdigest()
        lines.append(f"{st} {h} {path}")
    elif st == "A":
        lines.append(f"A - {path}")
    else:
        raise SystemExit(f"unexpected status {st} {path}")
    if st in ("M", "A"):
        dst = os.path.join(out, "overlay", name, path)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        src = os.path.join(repo, path)
        shutil.copy2(src, dst)
        os.chmod(dst, os.stat(src).st_mode & 0o777)
os.makedirs(os.path.join(out, "changes"), exist_ok=True)
open(os.path.join(out, "changes", f"{name}.list"), "w").write("\n".join(lines) + "\n")
print(name, len(lines), "changes")
