"""Choutes Project system sounds: one family of soft glass-and-mallet tones in D major. The
startup motif climbs like the dots of the C; the shutdown motif comes back down."""
import numpy as np, subprocess, os, sys
SR = 48000
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(1307)

def hz(note):
    names = {"C": -9, "C#": -8, "D": -7, "D#": -6, "E": -5, "F": -4, "F#": -3, "G": -2, "G#": -1, "A": 0, "A#": 1, "B": 2}
    n, o = note[:-1], int(note[-1])
    return 440.0 * 2 ** ((names[n] + 12 * (o - 4)) / 12)

def env(n, attack=0.004, decay=1.0):
    t = np.arange(n) / SR
    a = np.clip(t / attack, 0, 1)
    # a soft end instead of a click: the last 60 ms fade out
    tail = np.clip((n / SR - t) / 0.06, 0, 1)
    return a * np.exp(-t / decay) * (0.5 - 0.5 * np.cos(np.pi * tail))

def bell(freq, dur, amp=0.5, decay=0.5, index=2.2, ratio=3.5, bright=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    idx = index * bright * np.exp(-t / (decay * 0.35))
    mod = np.sin(2 * np.pi * freq * ratio * t) * idx
    car = np.sin(2 * np.pi * freq * t + mod)
    body = 0.35 * np.sin(2 * np.pi * freq * 2.0 * t) * np.exp(-t / (decay * 0.5))
    return amp * (car + body) * env(n, 0.003, decay)

def mallet(freq, dur, amp=0.5, decay=0.35):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(2 * np.pi * freq * 3.99 * t) * np.exp(-t / 0.05)
    s += 0.1 * np.sin(2 * np.pi * freq * 10.1 * t) * np.exp(-t / 0.015)
    return amp * s * env(n, 0.002, decay)

def pad(freqs, dur, amp=0.2, attack=0.5, release=0.8):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.12):
            s += np.sin(2 * np.pi * f * (1 + det / 100) * t + rng.uniform(0, 6.28))
    e = np.clip(t / attack, 0, 1) * np.clip((dur - t) / release, 0, 1)
    return amp * s / (2 * len(freqs)) * e

def glide(f0, f1, dur, amp=0.4, decay=0.3):
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** np.clip(t / (dur * 0.6), 0, 1)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return amp * (np.sin(ph) + 0.2 * np.sin(2 * ph)) * env(n, 0.006, decay)

def noise_sweep(dur, f0, f1, amp=0.2):
    n = int(dur * SR)
    x = rng.standard_normal(n)
    out = np.zeros(n); y = 0.0
    fc = np.geomspace(f0, f1, n)
    a = np.exp(-2 * np.pi * fc / SR)
    for i in range(n):
        y = a[i] * y + (1 - a[i]) * x[i]
        out[i] = y
    out = out - np.convolve(out, np.ones(8) / 8, "same")
    t = np.arange(n) / SR
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return amp * out / (np.abs(out).max() + 1e-9) * e

def place(total, parts):
    n = int(total * SR); mix = np.zeros(n)
    for start, sig in parts:
        s = int(start * SR); e = min(n, s + len(sig))
        mix[s:e] += sig[: e - s]
    k = int(0.04 * SR)
    mix[-k:] *= np.linspace(1, 0, k)
    return mix

def reverb(x, size=1.2, wet=0.22, width=0.5):
    n = int(size * SR); t = np.arange(n) / SR
    ir_l = rng.standard_normal(n) * np.exp(-t / (size / 5)); ir_r = rng.standard_normal(n) * np.exp(-t / (size / 5))
    for ir in (ir_l, ir_r):
        ir[: int(0.012 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
    pad_n = len(x) + n
    L = np.fft.irfft(np.fft.rfft(x, pad_n) * np.fft.rfft(ir_l, pad_n), pad_n)
    R = np.fft.irfft(np.fft.rfft(x, pad_n) * np.fft.rfft(ir_r, pad_n), pad_n)
    dry = np.concatenate([x, np.zeros(n)])
    l = dry + wet * (L * (1 - width) + R * width)
    r = dry + wet * (R * (1 - width) + L * width)
    st = np.stack([l, r], 1)
    # trim the silent tail
    level = np.abs(st).max(1)
    last = np.nonzero(level > 1e-4 * level.max())[0]
    st = st[: last[-1] + 1] if len(last) else st
    fade = min(len(st), int(0.05 * SR))
    st[-fade:] *= np.linspace(1, 0, fade)[:, None]
    return st

def write(name, mono, peak=0.7, verb=(1.2, 0.22)):
    st = reverb(mono, *verb)
    st = st / (np.abs(st).max() + 1e-9) * peak
    pcm = (st * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "libvorbis", "-q:a", "5", f"{OUT}/{name}.oga"], input=pcm, check=True)

D = {k: hz(k) for k in ["D4", "F#4", "A4", "B4", "C#5", "D5", "E5", "F#5", "G5", "A5", "B5", "C#6", "D6", "E6", "F#6", "A6", "D7", "C5", "F5", "A#4", "G4", "E4", "B3", "A3", "D3", "F#3"]}

# Startup: the motif climbs (D5 A5 D6 F#6 A6) over a soft D major pad.
startup = place(3.2, [(0.0, pad([D["D4"], D["A4"], D["F#5"]], 3.0, 0.35, 0.6, 1.6)),
                      (0.05, bell(D["D5"], 1.6, 0.45, 0.7)), (0.22, bell(D["A5"], 1.6, 0.42, 0.7)),
                      (0.39, bell(D["D6"], 1.8, 0.40, 0.8)), (0.56, bell(D["F#6"], 2.0, 0.36, 0.9)),
                      (0.73, bell(D["A6"], 2.4, 0.30, 1.1, bright=0.7))])
write("desktop-login", startup, 0.72, (1.8, 0.3))
write("theme-demo", startup, 0.72, (1.8, 0.3))
shutdown = place(2.4, [(0.0, pad([D["D4"], D["A4"], D["D5"]], 2.2, 0.3, 0.2, 1.4)),
                       (0.0, bell(D["A6"], 1.2, 0.30, 0.6, bright=0.7)), (0.16, bell(D["F#6"], 1.2, 0.34, 0.6)),
                       (0.32, bell(D["D6"], 1.3, 0.36, 0.7)), (0.48, bell(D["A5"], 1.6, 0.38, 0.9))])
write("desktop-logout", shutdown, 0.68, (1.6, 0.3))
write("service-logout", place(1.2, [(0, bell(D["F#6"], 0.9, 0.4, 0.4)), (0.12, bell(D["D6"], 1.0, 0.4, 0.5))]))
write("service-login", place(1.2, [(0, bell(D["D6"], 0.9, 0.4, 0.4)), (0.12, bell(D["F#6"], 1.0, 0.4, 0.5))]))

# Short sounds.
write("bell", bell(D["A5"], 0.9, 0.5, 0.35), 0.6, (0.8, 0.18))
write("bell-window-system", mallet(D["E5"], 0.6, 0.5, 0.18), 0.55, (0.6, 0.15))
write("audio-volume-change", mallet(D["D6"], 0.18, 0.5, 0.05), 0.5, (0.3, 0.08))
write("button-pressed", mallet(D["A5"], 0.12, 0.5, 0.03), 0.4, (0.2, 0.05))
write("button-pressed-modifier", mallet(D["E5"], 0.12, 0.5, 0.03), 0.4, (0.2, 0.05))
write("dialog-information", place(1.1, [(0, bell(D["A5"], 0.8, 0.45, 0.4)), (0.1, bell(D["D6"], 0.9, 0.42, 0.45))]), 0.6)
write("dialog-question", place(1.1, [(0, bell(D["F#5"], 0.8, 0.45, 0.35)), (0.12, glide(D["A5"], D["B5"], 0.7, 0.35, 0.35))]), 0.6)
write("dialog-warning", place(1.1, [(0, mallet(D["E5"], 0.6, 0.5, 0.25)), (0.16, mallet(D["E5"], 0.7, 0.45, 0.3))]), 0.62)
write("dialog-warning-auth", place(1.1, [(0, mallet(D["B4"], 0.6, 0.5, 0.25)), (0.16, mallet(D["E5"], 0.7, 0.45, 0.3))]), 0.62)
write("dialog-error", place(1.2, [(0, mallet(D["F5"], 0.6, 0.5, 0.25)), (0.14, mallet(D["E5"], 0.8, 0.5, 0.35))]), 0.65)
write("dialog-error-serious", place(1.3, [(0, mallet(D["C5"], 0.6, 0.5, 0.25)), (0.14, mallet(D["B4"], 0.9, 0.5, 0.4))]), 0.66)
write("dialog-error-critical", place(1.6, [(0, mallet(D["F5"], 0.5, 0.5, 0.2)), (0.14, mallet(D["E5"], 0.5, 0.5, 0.2)),
                                            (0.28, mallet(D["A#4"], 1.0, 0.55, 0.5))]), 0.68)
write("message-new-instant", place(1.0, [(0, bell(D["D6"], 0.7, 0.42, 0.3)), (0.09, bell(D["A6"], 0.8, 0.36, 0.35, bright=0.8))]), 0.58)
write("message-highlight", place(1.0, [(0, bell(D["F#6"], 0.7, 0.42, 0.3)), (0.09, bell(D["A6"], 0.8, 0.36, 0.35, bright=0.8))]), 0.58)
write("message-attention", place(1.2, [(0, bell(D["A5"], 0.6, 0.4, 0.25)), (0.12, bell(D["A5"], 0.6, 0.4, 0.25)), (0.24, bell(D["D6"], 0.8, 0.4, 0.35))]), 0.6)
write("message-contact-in", place(1.0, [(0, bell(D["A5"], 0.7, 0.4, 0.3)), (0.09, bell(D["E6"], 0.8, 0.36, 0.35))]), 0.55)
write("message-contact-out", place(1.0, [(0, bell(D["E6"], 0.7, 0.4, 0.3)), (0.09, bell(D["A5"], 0.8, 0.36, 0.35))]), 0.55)
write("message-new-email", place(1.3, [(0, bell(D["D6"], 0.6, 0.38, 0.28)), (0.1, bell(D["F#6"], 0.6, 0.36, 0.28)), (0.2, bell(D["A6"], 0.9, 0.32, 0.4, bright=0.8))]), 0.58)
write("message-sent-instant", place(0.6, [(0, noise_sweep(0.35, 600, 6000, 0.35)), (0.12, glide(D["A5"], D["D6"], 0.35, 0.22, 0.15))]), 0.5, (0.4, 0.12))
write("device-added", place(0.9, [(0, glide(D["D5"], D["A5"], 0.5, 0.45, 0.25)), (0.14, bell(D["D6"], 0.6, 0.3, 0.3))]), 0.6)
write("device-removed", place(0.9, [(0, glide(D["A5"], D["D5"], 0.5, 0.45, 0.25)), (0.14, bell(D["A4"], 0.6, 0.3, 0.3))]), 0.6)
write("power-plug", place(0.9, [(0, mallet(D["D4"], 0.4, 0.6, 0.12)), (0.08, bell(D["A5"], 0.7, 0.35, 0.3))]), 0.6)
write("power-unplug", place(0.9, [(0, bell(D["A5"], 0.5, 0.35, 0.2)), (0.08, mallet(D["D4"], 0.5, 0.6, 0.15))]), 0.6)
write("battery-low", place(1.4, [(0, mallet(D["A4"], 0.5, 0.5, 0.2)), (0.22, mallet(D["F#4"], 0.8, 0.5, 0.35))]), 0.64)
write("battery-caution", place(1.8, [(0, mallet(D["A4"], 0.4, 0.5, 0.15)), (0.18, mallet(D["F#4"], 0.4, 0.5, 0.15)),
                                     (0.5, mallet(D["A4"], 0.4, 0.5, 0.15)), (0.68, mallet(D["F#4"], 0.8, 0.5, 0.35))]), 0.66)
write("battery-full", place(1.4, [(0, bell(D["D5"], 0.8, 0.4, 0.35)), (0.1, bell(D["F#5"], 0.8, 0.38, 0.35)), (0.2, bell(D["A5"], 1.0, 0.36, 0.45))]), 0.58)
success = place(1.5, [(0, bell(D["A5"], 0.9, 0.4, 0.35)), (0.09, bell(D["D6"], 0.9, 0.4, 0.35)), (0.18, bell(D["F#6"], 1.2, 0.36, 0.5))])
for n in ("complete", "outcome-success", "completion-success", "complete-media-burn"):
    write(n, success, 0.6)
failure = place(1.4, [(0, mallet(D["E5"], 0.6, 0.5, 0.25)), (0.14, mallet(D["C5"], 0.6, 0.5, 0.25)), (0.28, mallet(D["A4"], 0.9, 0.5, 0.4))])
for n in ("outcome-failure", "completion-fail", "complete-media-error"):
    write(n, failure, 0.62)
write("completion-partial", place(1.0, [(0, bell(D["A5"], 0.7, 0.4, 0.3)), (0.12, bell(D["B5"], 0.8, 0.38, 0.35))]), 0.58)
write("completion-rotation", mallet(D["F#5"], 0.25, 0.45, 0.06), 0.45, (0.3, 0.1))
write("trash-empty", place(0.9, [(0, noise_sweep(0.5, 4000, 300, 0.5)), (0.25, mallet(D["D4"], 0.4, 0.4, 0.12))]), 0.55, (0.5, 0.15))
write("media-insert-request", place(1.2, [(0, bell(D["D6"], 0.7, 0.4, 0.3)), (0.14, glide(D["A5"], D["B5"], 0.8, 0.35, 0.35))]), 0.58)
alarm = [(i * 0.9 + j * 0.12, bell(f, 0.6, 0.4, 0.25)) for i in range(4) for j, f in enumerate((D["A5"], D["D6"], D["F#6"]))]
write("alarm-clock-elapsed", place(4.0, alarm), 0.62)
ring = [(i * 1.4 + j * 0.15, bell(f, 0.9, 0.38, 0.35)) for i in range(3) for j, f in enumerate((D["D6"], D["A5"], D["D6"], D["F#6"]))]
write("phone-incoming-call", place(4.6, ring), 0.62)
write("phone-outgoing-calling", place(2.6, [(i * 1.2, bell(D["A5"], 0.8, 0.35, 0.3)) for i in range(2)]), 0.55)
write("phone-outgoing-busy", place(2.0, [(i * 0.5, mallet(D["E5"], 0.3, 0.45, 0.1)) for i in range(4)]), 0.55)
write("phone-hangup", place(0.8, [(0, mallet(D["A5"], 0.3, 0.45, 0.1)), (0.12, mallet(D["D5"], 0.5, 0.45, 0.2))]), 0.55)
write("phone-failure", failure, 0.6)
write("network-connectivity-established", place(1.0, [(0, glide(D["D5"], D["A5"], 0.5, 0.4, 0.25)), (0.12, bell(D["D6"], 0.7, 0.32, 0.3))]), 0.58)
write("network-connectivity-lost", place(1.0, [(0, glide(D["A5"], D["D5"], 0.5, 0.4, 0.25))]), 0.58)
write("game-over-winner", place(2.0, [(0, bell(D["D5"], 1, .4, .4)), (.12, bell(D["F#5"], 1, .4, .4)), (.24, bell(D["A5"], 1, .4, .4)), (.4, bell(D["D6"], 1.5, .4, .7))]), 0.62)
write("game-over-loser", place(1.8, [(0, mallet(D["A4"], .5, .5, .2)), (.18, mallet(D["G4"], .5, .5, .2)), (.36, mallet(D["E4"], .9, .5, .45))]), 0.62)
write("camera-shutter", place(0.4, [(0, noise_sweep(0.08, 3000, 8000, 0.6)), (0.1, noise_sweep(0.08, 3000, 8000, 0.5))]), 0.5, (0.2, 0.05))
write("screen-capture", place(0.4, [(0, noise_sweep(0.08, 3000, 8000, 0.6)), (0.1, noise_sweep(0.08, 3000, 8000, 0.5))]), 0.5, (0.2, 0.05))
print(len(os.listdir(OUT)), "sounds")
