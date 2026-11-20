#!/usr/bin/env python3
"""Renders the artwork of the installer slides (1920x1080 JPG): a clean picture of the topic on
the right; the left side stays dark for the text of the slide."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1])
import base64
LOGO = "data:image/png;base64," + base64.b64encode(Path(sys.argv[2]).read_bytes()).decode()

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;overflow:hidden;font-family:Inter,'Noto Sans',sans-serif;color:#EEECF6;background:#14121D}
.stage{position:absolute;left:880px;top:0;width:1040px;height:1080px;display:flex;align-items:center;justify-content:center}
.win{background:#1C1929;border:1px solid #2E2843;border-radius:16px;box-shadow:0 12px 30px rgba(0,0,0,.35)}
.bar{height:40px;border-bottom:1px solid #2A2440;display:flex;align-items:center;gap:8px;padding:0 16px;color:#B4AFC8;font-size:15px}
.dots i{display:inline-block;width:10px;height:10px;border-radius:5px;background:#3A3354;margin-right:6px}
.btn{display:inline-flex;align-items:center;justify-content:center;height:36px;padding:0 18px;border-radius:8px;
 border:1px solid #3E3954;background:#232030;font-size:15px;color:#EEECF6}
.btn.p{border-color:#9660F8;background:#2B2342;font-weight:600}
.muted{color:#8C86A3}.dim{color:#B4AFC8}
.tile{width:56px;height:56px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px;color:#fff}
.row{display:flex;align-items:center;gap:16px}
.chip{font-size:13px;padding:4px 10px;border-radius:20px;background:#2B2342;color:#CDB8FF;border:1px solid #3A2A66}
"""

def page(body):
    return f"<html><head><style>{CSS}</style></head><body><div class=stage>{body}</div></body></html>"

def app_tiles(items):
    return "".join(f'<div class=tile style="background:{c}">{t}</div>' for t, c in items)

SCENES = {
"welcome": f"""
<div style="text-align:center">
 <img src="{LOGO}" style="width:560px">
 <div style="margin-top:36px;display:flex;gap:14px;justify-content:center">
  <span class=chip>Version 5.0</span><span class=chip>Gaming</span><span class=chip>Everyday</span></div>
</div>""",

"desktop": """
<div class=win style="width:900px;height:560px;position:relative;overflow:hidden;
 background:linear-gradient(135deg,#2A1760,#141026 60%,#0E1A35)">
 <div class=win style="position:absolute;left:70px;top:60px;width:470px;height:300px">
  <div class=bar><span class=dots><i></i><i></i><i></i></span>Files</div>
  <div style="padding:22px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px">
   """ + "".join('<div style="height:62px;border-radius:10px;background:#262238"></div>' for _ in range(8)) + """</div></div>
 <div class=win style="position:absolute;left:400px;top:150px;width:420px;height:260px">
  <div class=bar><span class=dots><i></i><i></i><i></i></span>Settings</div>
  <div style="padding:22px" class=dim>
   <div style="height:14px;width:60%;background:#2E2A3D;border-radius:7px;margin-bottom:16px"></div>
   <div style="height:14px;width:80%;background:#2E2A3D;border-radius:7px;margin-bottom:16px"></div>
   <div style="height:14px;width:45%;background:#2E2A3D;border-radius:7px"></div></div></div>
 <div style="position:absolute;left:50%;transform:translateX(-50%);bottom:16px;height:62px;padding:0 14px;border-radius:16px;
  background:rgba(14,12,21,.9);border:1px solid #2E2843;display:flex;gap:12px;align-items:center">
  """ + app_tiles([("C", "#6A2DEB"), ("F", "#2F7DE1"), ("S", "#E8792B"), ("G", "#2FA35A"), ("T", "#3A3F4B"), ("⚙", "#5B6577")]).replace("width:56px;height:56px", "width:44px;height:44px") + """
 </div></div>""",

"themes": """
<div style="position:relative;width:900px;height:600px">
 <div class=win style="position:absolute;left:0;top:40px;width:560px;height:380px;background:#F3F4F6;border-color:#D6D9DF">
  <div class=bar style="color:#5F6672;border-color:#E2E4E8">Light</div>
  <div style="padding:26px">""" + "".join(f'<div style="height:44px;border-radius:10px;background:#FFFFFF;border:1px solid #E2E4E8;margin-bottom:14px;display:flex;align-items:center;padding:0 16px;color:#1B1D22;font-size:15px">{t}</div>' for t in ("Appearance", "Wallpaper", "Display", "Devices")) + """</div></div>
 <div class=win style="position:absolute;left:320px;top:190px;width:560px;height:380px">
  <div class=bar>Dark</div>
  <div style="padding:26px">""" + "".join(f'<div style="height:44px;border-radius:10px;background:#232030;border:1px solid #2E2843;margin-bottom:14px;display:flex;align-items:center;padding:0 16px;font-size:15px">{t}</div>' for t in ("Appearance", "Wallpaper", "Display", "Devices")) + """
   <div style="display:flex;gap:12px;margin-top:6px">""" + "".join(f'<i style="width:30px;height:30px;border-radius:15px;background:{c};display:inline-block"></i>' for c in ("#3D7EFF", "#14A6A0", "#2FA35A", "#E8792B", "#D9468F", "#7C5CF0")) + """</div></div></div>
</div>""",

"software": """
<div class=win style="width:860px">
 <div class=bar><span class=dots><i></i><i></i><i></i></span>Software</div>
 <div style="padding:26px">
  <div style="height:46px;border-radius:10px;background:#15131F;border:1px solid #3A3354;display:flex;align-items:center;padding:0 16px" class=muted>Search applications and games</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:22px">""" + "".join(f'''
   <div style="border:1px solid #2E2843;border-radius:12px;padding:16px;background:#201C2E" class=row>
    <div class=tile style="background:{c}">{t[0]}</div>
    <div style="flex:1"><div style="font-weight:600;font-size:17px">{t}</div><div class=muted style="font-size:13px;margin-top:4px">{d}</div></div>
    <span class="btn {'p' if i == 0 else ''}" style="height:32px;font-size:13px">{b}</span></div>''' for i, (t, c, d, b) in enumerate([
        ("Steam", "#1B3A6B", "Games · 12 MB", "Install"), ("OBS Studio", "#3A3F4B", "Video · 140 MB", "Install"),
        ("Krita", "#D9468F", "Drawing · 210 MB", "Open"), ("Spotify", "#1F9D55", "Music · 180 MB", "Open"),
        ("Discord", "#5865F2", "Chat · 95 MB", "Install"), ("Blender", "#E8792B", "3D · 380 MB", "Install")])) + """
  </div></div></div>""",

"gaming": """
<div style="width:880px">
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:18px">""" + "".join(f'''
  <div style="height:250px;border-radius:14px;background:linear-gradient(160deg,{a},{b});position:relative;overflow:hidden">
   <div style="position:absolute;left:16px;bottom:16px;font-weight:700;font-size:18px">{t}</div></div>''' for t, a, b in [
        ("Racing", "#E8792B", "#5A1E0E"), ("Adventure", "#2FA35A", "#0E3A22"), ("Shooter", "#3D7EFF", "#0E1E4A"),
        ("Strategy", "#9660F8", "#22104A"), ("Puzzle", "#D9468F", "#4A0E2A"), ("Sports", "#14A6A0", "#0A3434")]) + """
 </div>
 <div class=row style="margin-top:26px;gap:12px"><span class=chip>Steam</span><span class=chip>Proton</span><span class=chip>GameMode</span><span class=chip>MangoHud</span><span class=chip>Gamescope</span></div>
</div>""",

"performance": """
<div class=win style="width:820px;padding:30px">
 <div class=row style="justify-content:space-between"><div style="font-size:22px;font-weight:700">System</div><span class=chip>Choutes Project kernel</span></div>
 <svg viewBox="0 0 760 260" style="width:100%;margin-top:22px">
  <defs><linearGradient id=g x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#9660F8" stop-opacity=".55"/><stop offset=1 stop-color="#9660F8" stop-opacity="0"/></linearGradient></defs>
  <g stroke="#2A2440">""" + "".join(f'<line x1=0 x2=760 y1={y} y2={y}/>' for y in (40, 100, 160, 220)) + """</g>
  <path d="M0 200 C60 180 90 120 150 130 S260 60 320 90 S430 160 480 110 S600 50 660 70 S730 100 760 80 L760 260 L0 260Z" fill="url(#g)"/>
  <path d="M0 200 C60 180 90 120 150 130 S260 60 320 90 S430 160 480 110 S600 50 660 70 S730 100 760 80" fill="none" stroke="#B08CFF" stroke-width="4"/>
 </svg>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:20px">""" + "".join(f'''
  <div style="border:1px solid #2E2843;border-radius:12px;padding:16px;background:#201C2E"><div class=muted style="font-size:13px">{k}</div><div style="font-size:26px;font-weight:700;margin-top:6px">{v}</div></div>''' for k, v in [("Memory in use", "1.1 GB"), ("Minimum", "4 GB"), ("Compressed swap", "On")]) + """
 </div></div>""",

"updates": """
<div class=win style="width:760px">
 <div class=bar><span class=dots><i></i><i></i><i></i></span>System Update</div>
 <div style="padding:28px">
  <div style="font-size:24px;font-weight:700">Updates are ready</div>
  <div class=dim style="margin-top:8px;font-size:15px">Tested before release. The kernel installs at a restart.</div>
  <div style="margin-top:22px">""" + "".join(f'''
   <div class=row style="justify-content:space-between;padding:14px 0;border-bottom:1px solid #2A2440">
    <div class=row style="gap:14px"><i style="width:10px;height:10px;border-radius:5px;background:{c};display:inline-block"></i><span style="font-size:16px">{t}</span></div>
    <span class=muted style="font-size:14px">{s}</span></div>''' for t, c, s in [("Kernel", "#9660F8", "at restart"), ("Graphics drivers", "#3D7EFF", "now"), ("Applications", "#2FA35A", "now"), ("Security fixes", "#E8792B", "now")]) + """
  </div>
  <div class=row style="justify-content:flex-end;margin-top:24px;gap:12px"><span class=btn>Restart later</span><span class="btn p">Restart now</span></div>
 </div></div>""",

"drivers": """
<div class=win style="width:760px">
 <div class=bar><span class=dots><i></i><i></i><i></i></span>Drivers</div>
 <div style="padding:28px">""" + "".join(f'''
  <div class=row style="border:1px solid #2E2843;border-radius:12px;padding:16px;margin-bottom:14px;background:#201C2E">
   <div class=tile style="background:{c};width:48px;height:48px;font-size:18px">{i}</div>
   <div style="flex:1"><div style="font-weight:600;font-size:17px">{t}</div><div class=muted style="font-size:13px;margin-top:4px">{d}</div></div>
   <span class="btn {'p' if b == 'Install' else ''}" style="height:32px;font-size:13px">{b}</span></div>''' for t, d, c, i, b in [
        ("Graphics card", "Recommended driver installed", "#2FA35A", "G", "Installed"),
        ("Wi-Fi adapter", "Driver available · 4 MB", "#3D7EFF", "W", "Install"),
        ("Printer", "Generic driver in use", "#E8792B", "P", "Installed"),
        ("Firmware", "Up to date", "#5B6577", "F", "Installed")]) + """
 </div></div>""",

"security": """
<div style="display:flex;align-items:center;gap:60px">
 <svg width="300" height="360" viewBox="0 0 300 360"><defs><linearGradient id=s x1=0 y1=0 x2=1 y2=1><stop offset=0 stop-color="#9660F8"/><stop offset=1 stop-color="#5B18E5"/></linearGradient></defs>
  <path d="M150 10 L280 60 V170 C280 260 220 320 150 350 C80 320 20 260 20 170 V60 Z" fill="url(#s)" opacity=".95"/>
  <path d="M95 180 L135 220 L210 140" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div style="width:440px">""" + "".join(f'''
  <div class=row style="border:1px solid #2E2843;border-radius:12px;padding:18px;margin-bottom:14px;background:#1C1929">
   <i style="width:12px;height:12px;border-radius:6px;background:#58D68D;display:inline-block"></i>
   <div><div style="font-weight:600;font-size:17px">{t}</div><div class=muted style="font-size:13px;margin-top:4px">{d}</div></div></div>''' for t, d in [
        ("Firewall", "On from the first start"), ("Signed updates", "Every package is checked"), ("Sandboxed apps", "Flatpak applications run apart")]) + """
 </div></div>""",

"help": """
<div class=win style="width:860px">
 <div class=bar><span class=dots><i></i><i></i><i></i></span><span style="flex:1;margin-left:10px;height:26px;border-radius:13px;background:#15131F;display:flex;align-items:center;padding:0 14px;font-size:13px" class=muted>help.choutes.com</span></div>
 <div style="padding:34px">
  <div style="font-size:30px;font-weight:700">How can we help?</div>
  <div style="margin-top:18px;height:50px;border-radius:12px;background:#15131F;border:1px solid #3A3354;display:flex;align-items:center;padding:0 18px" class=muted>Search guides and answers</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:24px">""" + "".join(f'''
   <div style="border:1px solid #2E2843;border-radius:12px;padding:18px;background:#201C2E"><div style="font-weight:600;font-size:17px">{t}</div><div class=muted style="font-size:13px;margin-top:6px">{d}</div></div>''' for t, d in [
        ("Getting started", "First steps after installing"), ("Games", "Steam, Proton, and launchers"),
        ("Drivers", "Graphics, Wi-Fi, and printers"), ("Repair", "When something does not start")]) + """
  </div></div></div>""",
}

with sync_playwright() as p:
    browser = p.chromium.launch()
    pg = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    for name, body in SCENES.items():
        pg.set_content(page(body))
        pg.wait_for_timeout(150)
        pg.screenshot(path=str(OUT / f"slide-{name}.jpg"), type="jpeg", quality=88)
        print(name)
    browser.close()
