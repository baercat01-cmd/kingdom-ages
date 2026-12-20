"""Voice comparison reel: each cold-open line as free Qwen, free Chatterbox, then ElevenLabs (when el_ takes exist).

Picks come from takes/compare-picks.json (best word-exact take per line per tool, by voice match).
Usage: python tools/voices/compare.py   -> KingsData/voices/compare/voice-compare.mp4 (phone size)
"""
import json, os, wave
import av, numpy as np
from PIL import Image, ImageDraw, ImageFont

T = "C:/Users/baerc/KingsData/voices/takes"
OUT = "C:/Users/baerc/KingsData/voices/compare"
W, H, FPS, SR = 960, 540, 12, 48000
LINES = [("m1_not_without", "Landowner's man", "Not without something for it."),
         ("g1_always", "Daughter", "We've always drawn here."),
         ("m2_not_any_more", "Landowner's man", "Not any more."),
         ("g2_something", "Daughter", "They want something for the water."),
         ("f0_who_told", "Farmer", "Who told you to do this?"),
         ("m3_ask_him", "Landowner's man", "Ask him.")]
TOOLS = [("qd", "A · free tool 1 (Qwen, voice from a description)"),
         ("cb", "B · free tool 2 (Chatterbox, copies a sample voice)"),
         ("el", "C · ElevenLabs (library voice)")]
FONT = lambda s: ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", s)


def load(path):
    with wave.open(path) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        a = a.reshape(-1, w.getnchannels()).mean(1)
        sr = w.getframerate()
    a = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a)  # ponytail: linear resample, fine for a listening reel
    return a / max(1e-4, np.abs(a).max()) * 0.7


def card(lines):
    im = Image.new("RGB", (W, H), (18, 16, 14)); d = ImageDraw.Draw(im); y = 150
    for text, size, col in lines:
        d.text((W // 2, y), text, font=FONT(size), fill=col, anchor="mm"); y += size + 30
    return np.asarray(im)


def el_pick(lid):
    f = sorted(x for x in os.listdir(T) if x.startswith(f"el_{lid}_"))
    return f[0] if f else None  # ponytail: first ElevenLabs take; screen them once they exist


picks = json.load(open(f"{T}/compare-picks.json"))
segs = [(card([("Voice test · the cold open", 40, (235, 225, 205)),
               ("each line three ways", 28, (180, 170, 150)),
               ("A, B free on this laptop · C ElevenLabs", 24, (150, 140, 125))]), np.zeros(SR * 3))]
for lid, who, text in LINES:
    for tool, label in TOOLS:
        f = el_pick(lid) if tool == "el" else picks.get(f"{lid}/{tool}")
        if not f:
            continue
        a = load(f"{T}/{f}")
        segs.append((card([(who, 26, (180, 170, 150)), (f'"{text}"', 38, (235, 225, 205)), (label, 24, (200, 160, 90))]),
                     np.concatenate([np.zeros(SR // 2), a, np.zeros(SR)])))

os.makedirs(OUT, exist_ok=True)
c = av.open(f"{OUT}/voice-compare.mp4", "w")
v = c.add_stream("libx264", FPS); v.width, v.height, v.pix_fmt, v.bit_rate = W, H, "yuv420p", 600_000
s = c.add_stream("aac", SR); s.bit_rate = 128_000; s.layout = "mono"
for img, a in segs:
    for _ in range(int(np.ceil(len(a) / SR * FPS))):
        for p in v.encode(av.VideoFrame.from_ndarray(img, "rgb24")): c.mux(p)
    pcm = (np.pad(a, (0, int(np.ceil(len(a) / SR * FPS)) * SR // FPS - len(a))) * 32767).astype(np.int16)
    for i in range(0, len(pcm), 1024):
        fr = av.AudioFrame.from_ndarray(pcm[None, i:i + 1024], "s16", "mono"); fr.sample_rate = SR
        for p in s.encode(fr): c.mux(p)
for st in (v, s):
    for p in st.encode(): c.mux(p)
c.close()
print(f"{OUT}/voice-compare.mp4", len(segs) - 1, "takes")
