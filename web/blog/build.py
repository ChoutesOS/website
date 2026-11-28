import json, pathlib, sys
d = pathlib.Path(__file__).parent / "src"
s = (d / "worker.js").read_text()
for name, var in (("client.js.txt", "CLIENT_JS"), ("admin.js.txt", "ADMIN_JS"), ("blog.css.txt", "BLOG_CSS")):
    line = f'import {var} from "./{name}";'
    assert line in s, line
    s = s.replace(line, f"const {var} = {json.dumps((d / name).read_text())};")
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else d.parent / "dist/worker.js")
out.parent.mkdir(exist_ok=True)
out.write_text(s)
print(out, len(s))
