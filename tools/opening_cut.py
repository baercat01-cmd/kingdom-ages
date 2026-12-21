"""Clean a narration take and cut stills to it (local only: PyAV + numpy + PIL).

  python tools/opening_cut.py clean IN.m4a OUT.wav [--trim START] [--cut A B ...]
  python tools/opening_cut.py cut CUES.txt VOICE.wav OUT.mp4

CUES.txt: one cue per line, "seconds  path-or-CARD:text" (seconds in the cleaned wav's time).
The originals are only read, never written.
"""
import sys, av, numpy as np
from PIL import Image, ImageDraw, ImageFont

SR, W, H, FPS = 48000, 1280, 720, 24


def load(p):
    c = av.open(p)
    r = av.AudioResampler(format="flt", layout="mono", rate=SR)
    a = np.concatenate([f.to_ndarray().ravel() for fr in c.decode(audio=0) for f in r.resample(fr)])
    return a.astype(np.float64)


def quiet_point(a, t, span=0.25):
    """Lowest-energy 10 ms spot within +-span s of t, so cuts land in a breath, not a word."""
    i0, i1 = int((t - span) * SR), int((t + span) * SR)
    w = int(0.01 * SR)
    e = np.convolve(a[i0:i1] ** 2, np.ones(w), "valid")
    return i0 + int(np.argmin(e)) + w // 2


def clean(a, trim=0.0, cuts=()):
    for t0, t1 in sorted(cuts, reverse=True):  # remove stumbles, latest first so times stay valid
        i0, i1 = quiet_point(a, t0), quiet_point(a, t1)
        f = int(0.01 * SR)  # 10 ms crossfade
        x = a[i0 - f:i0] * np.linspace(1, 0, f) + a[i1:i1 + f] * np.linspace(0, 1, f)
        a = np.concatenate([a[:i0 - f], x, a[i1 + f:]])
    a = a[int(trim * SR):]
    s = np.fft.rfft(a)  # high-pass ~70 Hz (rumble, handling), smooth ramp 40-70 Hz
    hz = np.fft.rfftfreq(len(a), 1 / SR)
    s *= np.clip((hz - 40) / 30, 0, 1)
    a = np.fft.irfft(s, len(a))
    blk = a[: len(a) // 4800 * 4800].reshape(-1, 4800)  # 100 ms blocks
    rms = np.sqrt((blk ** 2).mean(1))
    voiced = rms[rms > rms.max() * 0.05]
    a *= 10 ** (-18 / 20) / np.sqrt((voiced ** 2).mean())  # speech at about -18 dBFS
    return np.tanh(a / 0.89) * 0.89  # soft ceiling at -1 dBFS


def write_wav(a, p):
    c = av.open(p, "w")
    st = c.add_stream("pcm_s16le", rate=SR, layout="mono")
    fr = av.AudioFrame.from_ndarray((a * 32767).astype(np.int16)[None], format="s16", layout="mono")
    fr.sample_rate = SR
    for pk in st.encode(fr):
        c.mux(pk)
    for pk in st.encode(None):
        c.mux(pk)
    c.close()


def card(text):
    im = Image.new("RGB", (int(W * 1.06), int(H * 1.06)), (12, 11, 10))
    d = ImageDraw.Draw(im)
    try:
        f = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 34)
    except OSError:
        f = ImageFont.load_default()
    d.multiline_text((im.width / 2, im.height / 2), text.replace("|", "\n"), fill=(200, 192, 178), font=f, anchor="mm", align="center")
    return im


def plate(src):
    if src.startswith("CARD:"):
        return card(src[5:])
    im = Image.open(src).convert("RGB")
    s = max(W * 1.06 / im.width, H * 1.06 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - int(W * 1.06)) // 2, (im.height - int(H * 1.06)) // 2
    return im.crop((l, t, l + int(W * 1.06), t + int(H * 1.06)))


def cut(cues_path, voice, out):
    cues = []
    for ln in open(cues_path, encoding="utf-8"):
        ln = ln.split("#", 1)[0].strip()
        if ln:
            t, src = ln.split(None, 1)
            cues.append((float(t), src.strip()))
    a = load(voice)
    dur = len(a) / SR
    c = av.open(out, "w")
    vs = c.add_stream("libx264", rate=FPS)
    vs.width, vs.height, vs.pix_fmt = W, H, "yuv420p"
    vs.options = {"crf": "18", "preset": "medium"}
    as_ = c.add_stream("aac", rate=SR, layout="mono")
    n = 0
    for k, (t0, src) in enumerate(cues):
        t1 = cues[k + 1][0] if k + 1 < len(cues) else dur
        im, frames = plate(src), max(1, round(t1 * FPS) - n)
        dx, dy = im.width - W, im.height - H
        for j in range(frames):  # slow drift across the 6% margin, alternating direction
            u = j / max(1, frames - 1)
            u = u if k % 2 == 0 else 1 - u
            x, y = round(dx * u), round(dy * (0.3 + 0.4 * u))
            vf = av.VideoFrame.from_image(im.crop((x, y, x + W, y + H)))
            for pk in vs.encode(vf):
                c.mux(pk)
        n += frames
    for pk in vs.encode(None):
        c.mux(pk)
    pcm = a.astype(np.float32)
    for i in range(0, len(pcm), 1024):
        fr = av.AudioFrame.from_ndarray(pcm[None, i:i + 1024], format="fltp", layout="mono")
        fr.sample_rate, fr.pts = SR, i
        for pk in as_.encode(fr):
            c.mux(pk)
    for pk in as_.encode(None):
        c.mux(pk)
    c.close()
    print(f"{out}: {n / FPS:.1f}s video, {dur:.1f}s voice, {len(cues)} cues")


if __name__ == "__main__":
    cmd, *r = sys.argv[1:]
    if cmd == "clean":
        trim = float(r[r.index("--trim") + 1]) if "--trim" in r else 0.0
        cuts = []
        if "--cut" in r:
            v = [float(x) for x in r[r.index("--cut") + 1:] if not x.startswith("--")]
            cuts = list(zip(v[::2], v[1::2]))
        write_wav(clean(load(r[0]), trim, cuts), r[1])
    else:
        cut(*r)
