#!/usr/bin/env python3
"""Like mkoverlay.py, for computers that may be at one of several earlier states: every M/D line
lists the hashes of all of them (comma separated); a D path may already be gone."""
import hashlib, os, shutil, subprocess, sys
repo, bases, name, out = sys.argv[1], sys.argv[2].split(","), sys.argv[3], sys.argv[4]
def git(*a, binary=False):
    return subprocess.run(["git", "-C", repo, *a], capture_output=True, text=not binary).stdout
def h(base, path):
    data = git("show", f"{base}:{path}", binary=True)
    return hashlib.sha256(data).hexdigest() if data or git("cat-file", "-e", f"{base}:{path}") == "" else None
lines = []
for row in git("diff", "--name-status", "--no-renames", bases[0], "HEAD").splitlines():
    st, path = row.split("\t", 1)
    hs = []
    for b in bases:
        r = subprocess.run(["git", "-C", repo, "cat-file", "-e", f"{b}:{path}"], capture_output=True)
        if r.returncode == 0:
            hs.append(hashlib.sha256(git("show", f"{b}:{path}", binary=True)).hexdigest())
    hs = sorted(set(hs))
    if st in ("M", "D"):
        lines.append(f"{st} {','.join(hs)} {path}")
    elif st == "A":
        lines.append(f"A - {path}")
    if st in ("M", "A"):
        dst = os.path.join(out, "overlay", name, path)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.lexists(dst):
            os.remove(dst)
        shutil.copy2(os.path.join(repo, path), dst, follow_symlinks=False)
# Files that a later state has (added after the first base) but HEAD no longer has: deleted too.
seen = {line.split(" ", 2)[2] for line in lines}
head = set(git("ls-tree", "-r", "--name-only", "HEAD").splitlines())
later = set()
for b in bases[1:]:
    later |= set(git("ls-tree", "-r", "--name-only", b).splitlines())
for path in sorted(later - head - seen):
    hs = sorted({hashlib.sha256(git("show", f"{b}:{path}", binary=True)).hexdigest() for b in bases
                 if subprocess.run(["git", "-C", repo, "cat-file", "-e", f"{b}:{path}"], capture_output=True).returncode == 0})
    lines.append(f"D {','.join(hs)} {path}")
os.makedirs(os.path.join(out, "changes"), exist_ok=True)
open(os.path.join(out, "changes", f"{name}.list"), "w").write("\n".join(lines) + "\n")
print(name, len(lines), "changes")
