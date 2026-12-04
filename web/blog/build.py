import json, pathlib, sys
d = pathlib.Path(__file__).parent / "src"
s = (d / "worker.js").read_text()
ZH = (d / "zh.json").read_text().strip() if (d / "zh.json").exists() else "{}"
ZH = json.dumps(json.loads(ZH), ensure_ascii=False, separators=(",", ":"))
s = s.replace("/*ZH*/{}", ZH)
for name, var in (("client.js.txt", "CLIENT_JS"), ("admin.js.txt", "ADMIN_JS"), ("blog.css.txt", "BLOG_CSS")):
    line = f'import {var} from "./{name}";'
    assert line in s, line
    s = s.replace(line, f"const {var} = {json.dumps((d / name).read_text().replace('/*ZH*/{}', ZH))};")
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else d.parent / "dist/worker.js")
out.parent.mkdir(exist_ok=True)
out.write_text(s)
print(out, len(s))
