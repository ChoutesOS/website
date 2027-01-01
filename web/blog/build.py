# Builds worker.js from the sources next to this file: python3 build.py [output]
import json, pathlib, sys
d = pathlib.Path(__file__).parent
s = (d / "worker-src.js").read_text()
ZH = json.dumps(json.loads((d / "zh.json").read_text()), ensure_ascii=False, separators=(",", ":"))
assert "/*ZH*/{}" in s
s = s.replace("/*ZH*/{}", ZH)
for name, var in (("client.js.txt", "CLIENT_JS"), ("admin.js.txt", "ADMIN_JS"), ("blog.css.txt", "BLOG_CSS")):
    line = f'import {var} from "./{name}";'
    assert line in s, line
    s = s.replace(line, f"const {var} = {json.dumps((d / name).read_text().replace('/*ZH*/{}', ZH))};")
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else d / "worker.js"
out.write_text(s)
print(out, len(s))
