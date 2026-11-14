#!/usr/bin/env python3
"""Pack 87: profile/applications.yaml, edited in place (a computer may have another XanMod
version): the changes of pack 78 (and 77), then the Choutes Project names (choutesos -> choutes)
with the same rules as the rest of the repositories. Running it twice changes nothing."""
import importlib.util, subprocess, sys
from pathlib import Path
path = Path(sys.argv[1])
here = Path(__file__).resolve().parent
out = subprocess.run([sys.executable, str(here / "edit-yaml.py"), str(path)], check=True,
                     capture_output=True, text=True).stdout.strip()
spec = importlib.util.spec_from_file_location("rename", here / "rename.py")
rename = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rename)
text = path.read_text(encoding="utf-8")
new = rename.convert(text)
if new != text:
    path.write_text(new, encoding="utf-8")
    out = out.replace("changed: nothing (already done)", "changed:")
    out += " Choutes Project names" if out.endswith(":") else ", Choutes Project names"
print(out)
