"""Boot splash: the update screen uses the dots of the C as its progress (no second bar); below
the name: a title, a short note, and the percentage; new wording."""
import sys, re
from pathlib import Path
ROOT = Path(sys.argv[1])
NEW = r'''
// ---------- restart, shut down, and updates ----------
// Restart and shut down: a short text below the name. An update that is installed while the
// computer starts (/usr/lib/choutes/offline-update): the dots of the C fill up with the
// progress, and below the name a title, a note, the percentage, and the newest lines of the
// update. Plymouth reports them with "plymouth system-update --progress" (or the status
// "choutes-progress-N") and "plymouth display-message".
ui_unit = short_side / 1080;
if (ui_unit < 0.7) ui_unit = 0.7;
ui_title_font = "Sans Bold " + Math.Int(20 * ui_unit);
ui_font = "Sans " + Math.Int(13 * ui_unit);
ui_small_font = "Sans " + Math.Int(11 * ui_unit);
ui_y = Math.Int(text_y + tier_th[tier] + short_side * 0.045);

ui_mode = Plymouth.GetMode();
ui_status = Sprite();
ui_status.SetZ(20);
ui_status_text = "";
if (ui_mode == "shutdown") ui_status_text = "See you soon";
if (ui_mode == "reboot") ui_status_text = "Back in a moment";
if (ui_status_text != "") {
    ui_status_image = Image.Text(ui_status_text, @NOTE@, 1, ui_font);
    ui_status.SetImage(ui_status_image);
    ui_status.SetPosition(Math.Int(cx - ui_status_image.GetWidth() / 2), ui_y, 20);
}

up_title = Sprite();
up_note = Sprite();
up_percent = Sprite();
UP_LINES = 3;
for (i = 0; i < UP_LINES; i++) {
    up_line[i] = Sprite();
    up_text[i] = "";
}
updating = 0;
up_last = -1;
up_pos = 1;
up_percent_y = 0;
up_lines_y = 0;

fun update_start() {
    if (updating == 1) return;
    updating = 1;
    ui_status.SetOpacity(0);
    choutes_message_sprite.SetOpacity(0);
    title_image = Image.Text("Choutes Project is getting new features", @TITLE@, 1, ui_title_font);
    up_title.SetImage(title_image);
    up_title.SetPosition(Math.Int(cx - title_image.GetWidth() / 2), ui_y, 20);
    note_image = Image.Text("Keep the power on. Your desktop opens again when this is finished.", @NOTE@, 1, ui_font);
    up_note.SetImage(note_image);
    note_y = ui_y + title_image.GetHeight() + Math.Int(6 * ui_unit);
    up_note.SetPosition(Math.Int(cx - note_image.GetWidth() / 2), note_y, 20);
    global.up_percent_y = note_y + note_image.GetHeight() + Math.Int(14 * ui_unit);
    global.up_lines_y = up_percent_y + Math.Int(34 * ui_unit);
    system_update_callback(0);
}

fun update_lines() {
    for (i = 0; i < UP_LINES; i++) {
        if (up_text[i] != "") {
            line_image = Image.Text(up_text[i], @LINE@, 1, ui_small_font);
            up_line[i].SetImage(line_image);
            up_line[i].SetPosition(Math.Int(cx - line_image.GetWidth() / 2), up_lines_y + i * Math.Int(20 * ui_unit), 20);
            // The newest line is the clearest.
            up_line[i].SetOpacity(0.45 + 0.55 * (i + 1) / UP_LINES);
        }
    }
}

fun system_update_callback(progress) {
    update_start();
    if (progress > 100) progress = 100;
    if (progress < 0) progress = 0;
    percent = Math.Int(progress);
    if (percent == up_last) return;
    up_last = percent;
    // The dots of the C are the progress bar: one more dot lights up every few percent.
    pos = Math.Int(DOT_COUNT * percent / 100 + 0.5);
    if (pos < 1) pos = 1;
    up_pos = pos;
    percent_image = Image.Text(percent + "%", @TITLE@, 1, ui_title_font);
    up_percent.SetImage(percent_image);
    up_percent.SetPosition(Math.Int(cx - percent_image.GetWidth() / 2), up_percent_y, 20);
}
Plymouth.SetSystemUpdateFunction(system_update_callback);

// The same progress as a status ("choutes-progress-37"), for versions of Plymouth whose
// script themes are not given the progress of "plymouth system-update".
fun update_status_callback(text) {
    for (n = 0; n <= 100; n++) {
        if (text == "choutes-progress-" + n) {
            system_update_callback(n);
            return;
        }
    }
}
Plymouth.SetUpdateStatusFunction(update_status_callback);
if (ui_mode == "updates" || ui_mode == "system-upgrade") update_start();
'''
COLORS = {
    "plymouth/choutes.script": {"TITLE": "0.96, 0.95, 0.98", "NOTE": "0.74, 0.72, 0.82", "LINE": "0.64, 0.62, 0.72"},
    "plymouth-light/choutes-light.script": {"TITLE": "0.118, 0.106, 0.165", "NOTE": "0.32, 0.30, 0.42", "LINE": "0.38, 0.36, 0.48"},
}
for rel, c in COLORS.items():
    p = ROOT / rel
    s = p.read_text(encoding="utf-8")
    a = s.index("\n// ---------- restart, shut down, and updates ----------")
    block = NEW
    for k, v in c.items():
        block = block.replace("@" + k + "@", v)
    s = s[:a] + block
    # During an update the dots follow the progress, with a blinking head.
    old = "    pos = anim_pos(frame);\n    if (pos != last_pos) {"
    assert s.count(old) == 1
    s = s.replace(old, """    if (updating == 1) {
        pos = up_pos;
        // The newest dot blinks while the update works (every half second).
        if (Math.Int(frame / 25) - Math.Int(frame / 50) * 2 == 1) pos = up_pos - 1;
        if (pos < 0) pos = 0;
    } else pos = anim_pos(frame);
    if (pos != last_pos) {""")
    p.write_text(s, encoding="utf-8")
    for f in ("bar-fill.png", "bar-track.png"):
        (p.parent / f).unlink(missing_ok=True)
    print(rel, "ok")
