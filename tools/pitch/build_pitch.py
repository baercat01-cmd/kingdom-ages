"""Composer pitch reel, v2: the new Episode 1 cold open (reading copy 7, O1-O2) at the village well, then the
turn to the night road south where the narration and the score begin.

  python tools/pitch/make_music.py night_road
  python tools/pitch/build_pitch.py [seed] [A|B]     (A = bible-plan accent, B = light Levantine; neither is cast yet)
Pictures: concept-art/ep01/slice/01-O0*-codex-v1.png. Voices: the A/B test reads in KingsData/voices/ab (tools/voices).
Writes KingsData/pitch/ep01-coldopen-pitch-v2.mp4 (1280x720, 24 fps).
v1 (old script and opening) is retired: KingsData/pitch/superseded-old-script (Cody, 2026-12-20).
ponytail: O01b (the house) and O02 (the farmer at the well) have no stills yet; their lines play over the nearest still.
"""
import os, sys, wave
import numpy as np, av
from PIL import Image, ImageDraw, ImageFilter, ImageFont

KD = "C:/Users/baerc/KingsData"
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SEG, MUS, OUT = KD + "/pitch/build", KD + "/pitch/music", KD + "/pitch"
W, H, FPS, SR = 1280, 720, 24, 48000
SEED = sys.argv[1] if len(sys.argv) > 1 else "11"
VER = sys.argv[2] if len(sys.argv) > 2 else "A"
F_BIG = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 54)
F_SMALL = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 28)
CO = REPO + "/concept-art/ep01/slice/01-"
ROAD_CARD = SEG + "/card-road.png"
VOICES = SEG + "/coldopen-voices-%s.wav" % VER

# (role, line number in the role's A/B file, at s) -- the lines of 01-O01-1 .. 01-O02-2 in script order
LINES = [("landowner_man", 0, 6.0), ("daughter", 0, 8.6), ("landowner_man", 1, 11.6),
         ("daughter", 1, 18.2), ("southern", 0, 22.2), ("landowner_man", 2, 24.8)]
LENGTH = 49.0

# (title, line, sound: segments, pictures [(file, from s, to s)], music [(cue, from s, to s, gain)], tail s)
SCENES = [
    ("The well", "A farming village a day north of Beersheba. First light.\nNo music here: the cold open plays dry.\nThe score comes in when the road south begins.",
     [VOICES],
     [(CO + "O01-codex-v1.png", 0, 5.5), (CO + "O01-1-codex-v1.png", 5.5, 8.2), (CO + "O01-2-codex-v1.png", 8.2, 11.0),
      (CO + "O01-1-codex-v1.png", 11.0, 13.6), (CO + "O01-4-codex-v1.png", 13.6, 21.2), (CO + "O02-3-codex-v1.png", 21.2, 33.0),
      (ROAD_CARD, 33.0, 99)],
     [("night_road", 26.0, LENGTH, 0.6)], 1.0),
]
OPEN = [("Give Us a King", "Episode 1 · the cold open\nearly stills, test voices, demo music", 5)]
CLOSE = [("", "The pictures are early stills. The voices are tests, not cast.\nThe music is an AI sketch, made to talk over.\nNothing is written yet.", 7)]


def ab_lines(role):
    """The role's A/B test file split at its 0.8 s gaps -> [float32 line at SR]."""
    with wave.open(KD + "/voices/ab/%s_%s.wav" % (role, VER)) as w:
        sr, y = w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    on = np.convolve(np.abs(y) / np.abs(y).max(), np.ones(sr // 50) / (sr // 50), "same") > 0.02
    idx = np.flatnonzero(on)
    cuts = np.flatnonzero(np.diff(idx) > 0.45 * sr)
    out = []
    for s, e in zip(np.r_[idx[0], idx[cuts + 1]], np.r_[idx[cuts], idx[-1]]):
        seg = y[max(0, s - sr // 20):e + sr // 10]
        out.append(np.interp(np.arange(0, len(seg), sr / SR), np.arange(len(seg)), seg).astype(np.float32))
    return out


def card(title, line):
    im = Image.new("RGB", (W, H), (12, 11, 10))
    d = ImageDraw.Draw(im)
    if title:
        d.text((W // 2, H // 2 - 70), title, font=F_BIG, fill=(240, 228, 200), anchor="mm")
        d.multiline_text((W // 2, H // 2), line, font=F_SMALL, fill=(200, 195, 185), anchor="ma", align="center", spacing=12)
    else:
        d.multiline_text((W // 2, H // 2), line, font=F_SMALL, fill=(200, 195, 185), anchor="mm", align="center", spacing=12)
    return im


def plate(path):
    """A still at 1.12x frame size: landscape is cropped to fill; portrait or square sits on a dimmed, blurred copy of itself."""
    im = Image.open(path).convert("RGB")
    w, h = round(W * 1.12), round(H * 1.12)
    if im.width / im.height >= 1.5:
        sc = max(w / im.width, h / im.height)
        im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
        return im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))
    bg = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
    bg = bg.crop((0, (bg.height - h) // 2, w, (bg.height - h) // 2 + h))
    bg = Image.fromarray((np.asarray(bg) * 0.45).astype(np.uint8))
    fg = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    bg.paste(fg, ((w - fg.width) // 2, 0))
    return bg


def kb(img, u, k):
    """Slow push in (even shots) or out (odd shots); u runs 0..1 over the shot."""
    z = 1 + 0.10 * (u if k % 2 == 0 else 1 - u)
    cw, ch = img.width / z, img.height / z
    x0, y0 = (img.width - cw) / 2, (img.height - ch) / 2
    return img.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BILINEAR)


def video_frames(path):
    with av.open(path) as c:
        return [f.to_image().resize((W, H), Image.LANCZOS) for f in c.decode(video=0)]


def read_audio(path):
    with av.open(path) as c:
        if not c.streams.audio:
            return np.zeros(0, np.float32)
        rs = av.AudioResampler(format="flt", layout="mono", rate=SR)
        parts = [f.to_ndarray().ravel() for fr in c.decode(audio=0) for f in rs.resample(fr)]
    return np.concatenate(parts) if parts else np.zeros(0, np.float32)


def dur(path):
    with av.open(path) as c:
        return float(c.duration / 1e6)


def smooth(x, k):
    c = np.concatenate([[0], np.cumsum(x, dtype=np.float64)])
    i = np.arange(len(x))
    return ((c[np.clip(i + k // 2, 0, len(x))] - c[np.clip(i - k // 2, 0, len(x))]) / k).astype(np.float32)


def seg_path(s):
    return s if ":" in s else os.path.join(SEG, s + ".mp4")


# the cold open's voice track and the road card
os.makedirs(SEG, exist_ok=True)
vt = np.zeros(int(LENGTH * SR), np.float32)
for role, k, at in LINES:
    ln = ab_lines(role)[k]
    vt[int(at * SR):int(at * SR) + len(ln)] += ln
with wave.open(VOICES, "w") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((vt * 32767).astype(np.int16).tobytes())
card("Before Israel had a king", "Night. The farmer and three old men set out on the road south.\n\n"
     "\"About three thousand years ago, in the days of Samuel,\nIsrael had no king.\"").save(ROAD_CARD)

# pass 1: sound, so both streams exist before the first packet is written
plan, audio = [], []
for t, l, s in OPEN:
    plan.append(("card", t, l, s)); audio.append(np.zeros(int(s * FPS) * SR // FPS, np.float32))
for title, line, segs, pics, cues, tail in SCENES:
    plan.append(("card", title, line, 5)); audio.append(np.zeros(5 * SR, np.float32))
    paths = [seg_path(s) for s in segs]
    length = sum(int(dur(p) * FPS) for p in paths) / FPS
    plan.append(("scene", paths, pics, length, tail))
    n = (int(length * FPS) + int(tail * FPS)) * SR // FPS
    voice = np.concatenate([np.pad(read_audio(p), (0, SR))[:int(dur(p) * FPS) * SR // FPS] for p in paths] + [np.zeros(n, np.float32)])[:n]
    duck = smooth(np.where(smooth(np.abs(voice), SR // 5) > 0.01, 0.55, 1.0), SR // 2)
    music = np.zeros(n, np.float32)
    for cue, a, b, g in cues:
        mf = os.path.join(MUS, "%s_%s.flac" % (cue, SEED))
        if not os.path.exists(mf):
            print("no music yet:", mf)
            continue
        m = read_audio(mf)
        s0, s1 = int(a * SR), min(n, int(b * SR))
        m = m[:s1 - s0] / (np.abs(m).max() + 1e-6)
        fi, fo = min(len(m), int(1.5 * SR)), min(len(m), int(3 * SR))
        m[:fi] *= np.linspace(0, 1, fi)
        m[len(m) - fo:] *= np.linspace(1, 0, fo)
        music[s0:s0 + len(m)] += m * g
    audio.append(voice / (np.abs(voice).max() + 1e-6) * 0.9 + music * duck)
for t, l, s in CLOSE:
    plan.append(("card", t, l, s)); audio.append(np.zeros(int(s * FPS) * SR // FPS, np.float32))
mix = np.concatenate(audio)
mix = (mix / (np.abs(mix).max() + 1e-6) * 0.95).astype(np.float32)

# pass 2: picture
os.makedirs(OUT, exist_ok=True)
dst = os.path.join(OUT, "ep01-coldopen-pitch-v2.mp4")
cont = av.open(dst, "w")
vs = cont.add_stream("libx264", rate=FPS)
vs.width, vs.height, vs.pix_fmt, vs.options = W, H, "yuv420p", {"crf": "19", "preset": "medium"}
aout = cont.add_stream("aac", rate=SR)
aout.layout = "stereo"
BLACK = Image.new("RGB", (W, H))
nframes = 0


def put(img):
    global nframes
    nframes += 1
    for pk in vs.encode(av.VideoFrame.from_image(img)):
        cont.mux(pk)


XF = int(0.5 * FPS)  # crossfade between stills
for item in plan:
    if item[0] == "card":
        im = card(item[1], item[2])
        for _ in range(int(item[3] * FPS)):
            put(im)
        continue
    _, paths, pics, length, tail = item
    nf, nt = int(length * FPS), int(tail * FPS)
    if pics is None:  # a finished clip: its own picture
        frames = [f for p in paths for f in video_frames(p)][:nf]
        for f in frames:
            put(f)
        for _ in range(nf - len(frames) + nt):
            put(BLACK)
        continue
    shots = [(p, int(a * FPS), min(nf, int(b * FPS))) for p, a, b in pics if a * FPS < nf]
    srcs = [video_frames(p) if p.endswith(".mp4") else plate(p) for p, _, _ in shots]

    def shot_frame(k, fi):
        src, (_, a, b) = srcs[k], shots[k]
        if isinstance(src, list):
            return src[min(len(src) - 1, max(0, fi - a))]
        return kb(src, min(1, max(0, (fi - a) / max(1, b - a + XF))), k)

    for fi in range(nf):
        k = max(i for i, (_, a, _) in enumerate(shots) if a <= fi)
        f = shot_frame(k, fi)
        if k + 1 < len(shots) and fi >= shots[k][2] - XF:  # fade into the next shot just before the cut
            f = Image.blend(f, shot_frame(k + 1, shots[k + 1][1]), (fi - (shots[k][2] - XF)) / XF)
        if fi >= nf - FPS:  # the last second fades to black
            f = Image.blend(f, BLACK, (fi - (nf - FPS)) / FPS)
        put(f)
    for _ in range(nt):
        put(BLACK)
for pk in vs.encode():
    cont.mux(pk)
n = nframes * SR // FPS
mix = np.concatenate([mix, np.zeros(max(0, n - len(mix)), np.float32)])[:n]
st = np.stack([mix, mix])
for i in range(0, st.shape[1], 1024):
    af = av.AudioFrame.from_ndarray(np.ascontiguousarray(st[:, i:i + 1024]), format="fltp", layout="stereo")
    af.sample_rate = SR
    for pk in aout.encode(af):
        cont.mux(pk)
for pk in aout.encode():
    cont.mux(pk)
cont.close()
print("wrote", dst, "%.1f s, sound %.1f s" % (nframes / FPS, len(np.concatenate(audio)) / SR))
