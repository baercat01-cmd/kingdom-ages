"""Composer pitch reel: Episode 1 scenes that need music (and one that must stay dry), finished-look stills with slow
moves cut to the guide voices, demo music underneath, title cards between.

  python tools/animatic/build_animatic.py --clean --only 01-116 01-121 pitch-farewell   (and the other SCENES segments)
  python tools/pitch/make_music.py journey lamp golden stone_theme
  python tools/pitch/build_pitch.py [seed]
Writes KingsData/pitch/ep01-music-pitch-v1.mp4 (1280x720, 24 fps). Cues follow seasons/season-1/ep01-music-spotting-v1.md.
ponytail: the animatic's grey-box pictures are swapped for the nearest finished-look stills by hand; not shot-accurate.
"""
import os, sys
import numpy as np, av
from PIL import Image, ImageDraw, ImageFilter, ImageFont

KD = "C:/Users/baerc/KingsData"
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SEG, MUS, OUT = KD + "/animatic", KD + "/pitch/music", KD + "/pitch"
W, H, FPS, SR = 1280, 720, 24, 48000
SEED = sys.argv[1] if len(sys.argv) > 1 else "11"
F_BIG = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 54)
F_SMALL = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 28)

SAUL, SERV, KISH = KD + "/codex/saul-chosen/finished-v2/", KD + "/codex/saul-servant/", KD + "/codex/kish-elder/"
SAM, EPH, STONE = KD + "/look/samuel-v8-1250-scenes-v1/", KD + "/codex/ep01-sets/ephraim-elder/", KD + "/slice/partA/send/"
ART = REPO + "/concept-art/ep01/"

# (title, line, sound: animatic segments or one finished clip, pictures [(file, from s, to s)] or None for the clip's own,
#  music [(cue, from s, to s, gain)], tail s)
SCENES = [
    ("Setting out", "Saul and the servant leave to find the lost donkeys.\nA warm walking theme: it comes back every time these two are on the road.",
     ["pitch-farewell", "pitch-hills"],
     [(KISH + "13-medium-speaking.png", 0, 5), (SERV + "13-medium-speaking.png", 5, 9.5), (SAUL + "19-speaking.png", 9.5, 16),
      (SAUL + "14-medium-doorway.png", 16, 20), (SAUL + "12-full-walking.png", 20, 23.3),
      (KD + "/renders/maps/ep01_map_05_saul_search.mp4", 23.3, 32), (SERV + "10-full-walking.png", 32, 39), (SAUL + "20-back-34.png", 39, 99)],
     [("journey", 15.5, 49.0, 0.6)], 3.0),
    ("The elders at Samuel's door", "No music here. The old man hears that his sons are corrupt.\n\"My sons.\" needs silence around it.",
     [KD + "/renders/acting-test-01/acting-test-01.mp4"], None, [], 1.5),
    ("Samuel's night", "One high note, as if it came from the lamp.\nIt is gone before God speaks, and God speaks on silence.",
     ["pitch-lamp"],
     [(ART + "codex-samuel-lamp-v2.png", 0, 6), (SAM + "02.png", 6, 12), (ART + "gemini-samuel-lamp-v2.png", 12, 20),
      (SAM + "04.png", 20, 32), (SAM + "01.png", 32, 99)],
     [("lamp", 0.0, 16.7, 0.5)], 2.0),
    ("Go home", "The episode's one golden hour. Samuel sends the elders away with no answer.\nWarm, but it doesn't resolve.",
     ["pitch-gate"],
     [(SAM + "09.png", 0, 5), (SAM + "10.png", 5, 12), (EPH + "05-closeup-worried.png", 12, 17), (SAM + "11.png", 17, 21),
      (EPH + "08-back-34.png", 21, 25), (SAM + "12.png", 25, 99)],
     [("golden", 0.0, 33.0, 0.55)], 3.0),
    ("The stone, years later", "The Mizpah stone: \"Hitherto hath the LORD helped us.\"\nThe episode's theme comes back, alone, on one instrument.",
     ["pitch-stone"],
     [(STONE + "01-163_walk_to_the_stone_codex.jpg", 0, 9), (STONE + "01-164_payoff_hand_and_face_codex.jpg", 9, 16),
      (STONE + "01-001_opening_hand_codex.jpg", 16, 99)],
     [("stone_theme", 0.0, 27.0, 0.55)], 4.0),
]
OPEN = [("Kings of Israel", "Episode 1 · scenes that need music\nearly pictures, demo music", 5),
        ("", "Music is rare in this show.\nWhen it comes, it should mean something.", 5)]
CLOSE = [("", "The pictures are early stills and tests.\nThe music is an AI sketch, made to talk over.\nThe themes aren't written yet.", 7)]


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
dst = os.path.join(OUT, "ep01-music-pitch-v1.mp4")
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
