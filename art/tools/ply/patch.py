"""Choutes Project boot splash 5.0.3: English comments; the update screen (title, note, progress
bar with percentage, the last lines of the update) and the restart and shutdown texts; dark and
light."""
import sys, re
from pathlib import Path
from PIL import Image

ROOT = Path(sys.argv[1])           # .../assets
COMMENTS = {
 "// Choutes Project - Plymouth boot splash (Choutes Project)": "// Choutes Project boot splash (Plymouth), dark.",
 "// Choutes Project - Plymouth boot splash, light": "// Choutes Project boot splash (Plymouth), light.",
 "// Warna latar (pejal). Ubah di sini jika perlu.": "// Background colour.",
 "// ---------- pilih saiz aset: ikon ~20% daripada sisi pendek skrin ----------": "// ---------- size of the pictures: the logo is about 20% of the short side of the screen ----------",
 "// ikon: pusat tepat di tengah skrin": "// The logo, in the middle of the screen.",
 "// ---------- nama \"Choutes Project\" (statik) + animasi titik pada \"j\" ----------": "// ---------- the name \"Choutes Project\" and the animation of the dot of the \"j\" ----------",
 "// Sekali sahaja, kemudian berhenti: titik jatuh ke bawah teks, melantun, bertukar jadi orang lidi,": "// Once, then it stops: the dot drops below the text, bounces, becomes the stick figure,",
 "// memanjat batang \"j\" sampai ke atas, kembali menjadi titik, lalu berkilauan.": "// climbs the \"j\" to the top, becomes the dot again, and sparkles.",
 "// Tetapkan DOT_ANIM = 0 untuk titik statik. ANIM_START = bila bermula (bingkai @50Hz), ANIM_SPEED = kelajuan.": "// DOT_ANIM = 0: a still dot. ANIM_START: the first frame (50 frames a second). ANIM_SPEED: the speed.",
 "// titik asal pada \"j\" (keadaan akhir / sebelum animasi mula)": "// The dot of the \"j\" (before and after the animation).",
 "// sprite animasi (titik / orang lidi)": "// The animated dot and stick figure.",
 "// ---------- kilauan: halo cahaya pada titik + bintang berkelip (sekali, selepas titik kembali) ----------": "// ---------- sparkle: a halo on the dot and twinkling stars (once, after the dot is back) ----------",
 "// ---------- logo firmware / motherboard (BGRT), kanan paling bawah ----------": "// ---------- the logo of the computer maker (BGRT), at the bottom right ----------",
 "// firmware-logo.png dijana oleh choutes-firmware-logo. Jika tiada logo, fail itu 1x1 lutsinar": "// firmware-logo.png is made by /usr/lib/choutes/firmware-logo. Without a logo it is a",
 "// dan tiada apa-apa dipaparkan. Saiz asal dikekalkan; hanya dikecilkan jika terlalu besar, dengan": "// transparent 1x1 picture and nothing is shown. The logo keeps its size; it is only made",
 "// had kotak yang sama untuk logo lebar (banner/teks) dan logo segi empat (ikon sahaja).": "// smaller when it is too large, within the same box for wide and square logos.",
 "// ---------- titik (0 = paling bawah, 26 = paling atas) ----------": "// ---------- the dots of the C (0 = bottom, 26 = top) ----------",
 "// ---------- animasi ----------": "// ---------- animation ----------",
 "// 2 bingkai setiap langkah: ke atas, rehat, patah balik, rehat.": "// 2 frames a step: up, pause, back, pause.",
 "// ---------- kata laluan (LUKS) ----------": "// ---------- password of an encrypted disk (LUKS) ----------",
}

UPDATE = r'''
// ---------- restart, shut down, and updates ----------
// Restart and shut down: a short text below the name. Updates that are installed at a restart
// (/usr/lib/choutes/offline-update): "Updating Choutes Project", a note, a progress bar with
// its percentage, and the last lines of the update. Plymouth reports them with
// "plymouth system-update --progress" (or the status "choutes-progress-N") and
// "plymouth display-message".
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
if (ui_mode == "shutdown") ui_status_text = "Shutting down…";
if (ui_mode == "reboot") ui_status_text = "Restarting…";
if (ui_status_text != "") {
    ui_status_image = Image.Text(ui_status_text, @NOTE@, 1, ui_font);
    ui_status.SetImage(ui_status_image);
    ui_status.SetPosition(Math.Int(cx - ui_status_image.GetWidth() / 2), ui_y, 20);
}

up_title = Sprite();
up_note = Sprite();
up_percent = Sprite();
up_track = Sprite();
up_fill = Sprite();
UP_LINES = 3;
for (i = 0; i < UP_LINES; i++) {
    up_line[i] = Sprite();
    up_text[i] = "";
}
updating = 0;
up_last = -1;
up_bar_w = Math.Int(short_side * 0.30);
up_bar_h = Math.Int(5 * ui_unit);
if (up_bar_h < 4) up_bar_h = 4;
up_fill_image = Image("bar-fill.png");

fun update_start() {
    if (updating == 1) return;
    updating = 1;
    ui_status.SetOpacity(0);
    choutes_message_sprite.SetOpacity(0);
    title_image = Image.Text("Updating Choutes Project", @TITLE@, 1, ui_title_font);
    up_title.SetImage(title_image);
    up_title.SetPosition(Math.Int(cx - title_image.GetWidth() / 2), ui_y, 20);
    note_image = Image.Text("Do not turn off your computer. It restarts by itself when the update is done.", @NOTE@, 1, ui_font);
    up_note.SetImage(note_image);
    up_note_y = ui_y + title_image.GetHeight() + Math.Int(6 * ui_unit);
    up_note.SetPosition(Math.Int(cx - note_image.GetWidth() / 2), up_note_y, 20);
    global.up_bar_x = Math.Int(cx - up_bar_w / 2);
    global.up_bar_y = up_note_y + note_image.GetHeight() + Math.Int(18 * ui_unit);
    up_track.SetImage(Image("bar-track.png").Scale(up_bar_w, up_bar_h));
    up_track.SetPosition(up_bar_x, up_bar_y, 20);
    up_fill.SetPosition(up_bar_x, up_bar_y, 21);
    global.up_lines_y = up_bar_y + up_bar_h + Math.Int(20 * ui_unit);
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
    fill_w = Math.Int(up_bar_w * percent / 100);
    if (fill_w < up_bar_h) fill_w = up_bar_h;
    up_fill.SetImage(up_fill_image.Scale(fill_w, up_bar_h));
    percent_image = Image.Text(percent + "%", @NOTE@, 1, ui_small_font);
    up_percent.SetImage(percent_image);
    up_percent.SetPosition(up_bar_x + up_bar_w + Math.Int(12 * ui_unit), up_bar_y + Math.Int(up_bar_h / 2) - Math.Int(percent_image.GetHeight() / 2), 20);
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

MESSAGES_OLD = '''fun choutes_message_callback(text) {
    image = Image.Text(text, @MSG@, 1, "Sans 14");'''
MESSAGES_NEW = '''fun choutes_message_callback(text) {
    if (updating == 1) {
        // During an update: the newest line at the bottom of the list.
        for (i = 0; i < UP_LINES - 1; i++) up_text[i] = up_text[i + 1];
        up_text[UP_LINES - 1] = text;
        update_lines();
        return;
    }
    image = Image.Text(text, @MSG@, 1, "Sans 14");'''

THEMES = {
    "plymouth/choutes.script": {"TITLE": "0.96, 0.95, 0.98", "NOTE": "0.74, 0.72, 0.82", "LINE": "0.64, 0.62, 0.72",
                                  "MSG": "0.86, 0.87, 0.92", "TRACK": (255, 255, 255, 46)},
    "plymouth-light/choutes-light.script": {"TITLE": "0.118, 0.106, 0.165", "NOTE": "0.32, 0.30, 0.42",
                                              "LINE": "0.38, 0.36, 0.48", "MSG": "0.235, 0.216, 0.318",
                                              "TRACK": (91, 24, 229, 40)},
}
for rel, c in THEMES.items():
    p = ROOT / rel
    s = p.read_text(encoding="utf-8")
    if "Updating Choutes Project" in s:
        print(rel, "already done"); continue
    first = s.splitlines()[1]
    if first.startswith("// Latar pejal"):
        s = s.replace(first + "\n", "// A plain background, the logo in the middle, the name below it with a short animation, and the\n")
        s = s.replace("// bergerak dari titik bawah ke titik atas, kemudian patah balik, berulang.\n",
                      "// logo of the computer maker (if any) at the bottom right.\n")
    for a, b in COMMENTS.items():
        s = s.replace(a, b)
    old = MESSAGES_OLD.replace("@MSG@", c["MSG"])
    assert s.count(old) == 1, (rel, "message callback")
    s = s.replace(old, MESSAGES_NEW.replace("@MSG@", c["MSG"]))
    anchor = "// ---------- password of an encrypted disk (LUKS) ----------"
    assert s.count(anchor) == 1
    block = UPDATE.replace("@TITLE@", c["TITLE"]).replace("@NOTE@", c["NOTE"]).replace("@LINE@", c["LINE"])
    # The update block needs the message sprite, so it goes after the messages (end of the file).
    s = s.rstrip("\n") + "\n" + block
    left = [l for l in s.splitlines() if l.strip().startswith("//") and re.search(r"\b(titik|dan|untuk|yang|ikon|kanan|bawah)\b", l)]
    assert not left, left
    p.write_text(s, encoding="utf-8")
    d = p.parent
    w = 64
    fill = Image.new("RGBA", (w, 4))
    for x in range(w):
        t = x / (w - 1)
        col = tuple(int(a + (b - a) * t) for a, b in zip((124, 70, 243), (176, 90, 234))) + (255,)
        for y in range(4):
            fill.putpixel((x, y), col)
    fill.save(d / "bar-fill.png")
    Image.new("RGBA", (8, 4), c["TRACK"]).save(d / "bar-track.png")
    print(rel, "ok")
