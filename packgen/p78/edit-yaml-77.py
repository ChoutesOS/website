#!/usr/bin/env python3
"""Pack 77: the new applications of Choutes Project in profile/applications.yaml (edited in
place, so a computer with another XanMod version keeps it). Running it twice changes nothing."""
import sys
path = sys.argv[1]
text = open(path, encoding="utf-8").read()
lines = text.splitlines(keepends=True)
def has(token):
    return any(token in l for l in lines)
def insert_after(anchor, new):
    for i, l in enumerate(lines):
        if anchor in l:
            indent = l[:len(l) - len(l.lstrip())]
            lines.insert(i + 1, indent + new + "\n")
            return
    sys.exit(f"anchor not found: {anchor}")
added = []
for app_id, line in [
    ("org.kde.haruna", "- {name: Haruna, id: org.kde.haruna, remote: flathub, branch: stable, mandatory: true, purpose: Video player}"),
    ("org.qbittorrent.qBittorrent", "- {name: qBittorrent, id: org.qbittorrent.qBittorrent, remote: flathub, branch: stable, mandatory: true, purpose: Torrent client}"),
    ("org.onlyoffice.desktopeditors", "- {name: ONLYOFFICE, id: org.onlyoffice.desktopeditors, remote: flathub, branch: stable, mandatory: true, purpose: Office suite}"),
]:
    if not has(f"id: {app_id},"):
        insert_after("id: org.kde.gwenview,", line); added.append(app_id)
if not has("package: gparted,"):
    insert_after("package: gnome-disk-utility,", "- {name: GParted, package: gparted, source: arch, mandatory: true, reason: Partition editor (maintainer list)}")
    added.append("gparted")
if not any(l.strip() == "- gparted" for l in lines):
    for i, l in enumerate(lines):
        if l.strip() == "- gnome-disk-utility" and not l.lstrip().startswith("- {"):
            lines.insert(i + 1, l.replace("gnome-disk-utility", "gparted"))
            break
    else:
        sys.exit("the group of gnome-disk-utility was not found")
out = "".join(lines)
out = out.replace("# ChoutesOS application and package manifest.", "# Choutes Project application and package manifest.")
assert "partitionmanager" not in out, "KDE Partition Manager must not be in the image"
open(path, "w", encoding="utf-8").write(out)
print("added: " + (", ".join(added) if added else "nothing (already there)"))
