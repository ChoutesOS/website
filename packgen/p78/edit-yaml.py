#!/usr/bin/env python3
"""Pack 78: changes of profile/applications.yaml, edited in place (a computer may have another
XanMod version). Running it twice changes nothing.
- fwupd: firmware updates and the Firmware Security page of Info Center;
- GParted stays on the installation medium only (the installer removes it from the new system);
- includes the changes of pack 77 for a computer that did not run it."""
import subprocess, sys
from pathlib import Path
path = sys.argv[1]
here = Path(__file__).resolve().parent
subprocess.run([sys.executable, str(here / "edit-yaml-77.py"), path], check=True, stdout=subprocess.DEVNULL)
lines = open(path, encoding="utf-8").read().splitlines(keepends=True)
changed = []
if not any(l.strip() == "- fwupd" for l in lines):
    for i, l in enumerate(lines):
        if l.strip() == "- power-profiles-daemon":
            lines.insert(i + 1, l.replace("power-profiles-daemon", "fwupd"))
            changed.append("fwupd")
            break
    else:
        sys.exit("the group of power-profiles-daemon was not found")
old = "reason: Partition editor (maintainer list)}"
new = "reason: Partition editor of the installation medium (removed from the installed system)}"
for i, l in enumerate(lines):
    if old in l:
        lines[i] = l.replace(old, new)
        changed.append("GParted on the installation medium only")
open(path, "w", encoding="utf-8").write("".join(lines))
print("changed: " + (", ".join(changed) if changed else "nothing (already done)"))
