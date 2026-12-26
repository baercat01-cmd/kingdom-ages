"""The second style of the opening (E01-87): hard cuts on a half-second pulse, wide frame, restrained colour, sound that drives and then stops dead.
python tools/opening_nolan.py OUT.mp4        the temporary score is synthesised here; nothing is downloaded"""
import sys, warnings; warnings.simplefilter("ignore")
import av, cv2, numpy as np
from concurrent.futures import ThreadPoolExecutor
from opening_cut import load, SR
B = "C:/Users/baerc/KingsData/"; K = B + "shots/for-cody/"; W, H, BAR = 1280, 720, 69; END = 67.5
# clip, starts at s, from s in the clip, frame shift down px, exposure, warmth (<1 cooler)
CUT = [("P01-book-v1", 4.5, .5, 0, .80, .96), ("P01-page-v6", 7.5, 2.9, 0, .86, .95), ("P01-inkroad-v1", 13.4, 0, 0, .86, .95), ("P03-abraham-walk-v2", 17.5, 2.2, 0, .96, .95),
       ("P03-wide-v1", 20.0, 2.4, 0, .90, .95), ("P03-stars-v1", 23.5, .3, 0, 1.45, 1.), ("P04-well-drive-v2", 28.0, 0, -46, .84, .97), ("P04-lambs-v1", 34.0, .2, -69, .88, .95),
       ("P04-king-v1", 38.5, .3, -66, .95, .93), (None, 44.0, 0, 0, 0, 0), ("P11-samuel-v2", 52.5, 0, -40, 1.0, .97), ("P12-beersheba-v1", 58.5, 0, 0, .86, .93),
       ("P04-lambs-v1", 60.5, 4.2, -69, .88, .95), ("P12-beersheba-v1", 62.0, 2.0, 0, .86, .93), (None, 66.5, 0, 0, 0, 0)]
CARD = (45.0, 47.5, "A thousand years later")
VO = ((2.15, 15.1, 1.45), (15.3, 16.78, 15.9), (16.8, 19.8, 18.2), (19.86, 23.15, 24.0), (50.7, 56.3, 28.7), (56.55, 65.0, 34.5), (166.2, 173.2, 46.6), (178.3, 187.2, 54.2))   # recording from, to, starts at


CURVE = {}
def grade(f, ex, warm, sat=.74):
    if (ex, warm) not in CURVE:                                                                             # firmer contrast, cool deep shadows, no blown skies
        x = np.arange(256, dtype="float32") / 255; x = x * x * (3 - 2 * x) * .42 + x * .58; s = np.clip(1 - x * 2.4, 0, 1)
        c = x[:, None] + s[:, None] * np.float32([.010, .002, -.006]) - .012; c = np.where(c > .8, .8 + (c - .8) * .72, c); CURVE[ex, warm] = np.clip(c * 255, 0, 255).astype("uint8")[None]
    y = np.float32([.114, .587, .299]); M = np.diag(np.float32([2 - warm, .98, warm + .015]) * ex); M = (sat * np.eye(3, dtype="float32") + (1 - sat) * np.tile(y, (3, 1))) @ M
    return cv2.LUT(cv2.transform(f, M), CURVE[ex, warm])


def clip(i):
    n, at, frm, dy, ex, warm = CUT[i]; end = CUT[i + 1][1] if i + 1 < len(CUT) else END; N = round((end - at) * 24)
    if n is None: return [np.zeros((H, W, 3), "uint8")] * N
    N += 14 if n == "P01-page-v6" else 0; F = []                                                          # its tail dissolves into the road
    for k, f in enumerate(av.open(K + n + ".mp4").decode(video=0)):
        if k >= round(frm * 24): F.append(f.to_ndarray(format="bgr24"))
        if len(F) == N: break
    assert len(F) >= N - 1, (n, len(F), N)
    F += [F[-1]] * (N - len(F))
    for k, f in enumerate(F): g = grade(np.roll(f, -dy, 0) if dy else f, ex, warm); g[:BAR] = 0; g[H - BAR:] = 0; F[k] = g
    return F


def picture():
    """Every frame in order, clip by clip, so the film never sits in memory whole."""
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (W, H)); ImageDraw.Draw(im).text((W / 2, H / 2), CARD[2].upper(), font=ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 36), fill=(214, 210, 202), anchor="mm"); card = np.asarray(im)[..., ::-1].copy()
    yield from [np.zeros((H, W, 3), "uint8")] * round(CUT[0][1] * 24)
    no, tail = round(CUT[0][1] * 24), []
    with ThreadPoolExecutor(4) as ex:
        J = {}
        for i in range(len(CUT)):
            for k in range(i, min(i + 4, len(CUT))): J.setdefault(k, ex.submit(clip, k))
            F = J.pop(i).result(); N = round(((CUT[i + 1][1] if i + 1 < len(CUT) else END) - CUT[i][1]) * 24)
            for k, f in enumerate(F[:N]):
                if k < len(tail): w = (k + 1) / (len(tail) + 1); f = (tail[k] * (1 - w) + f * w).astype("uint8")
                yield card if CARD[0] * 24 <= no < CARD[1] * 24 else f
                no += 1
            tail = F[N:]


# ---------- sound ----------
N_ = int(END * SR); T = np.arange(N_) / SR; rng = np.random.default_rng(5)
def band(x, lo, hi):                                                                                       # soft band-pass
    X = np.fft.rfft(x, axis=-1); f = np.fft.rfftfreq(x.shape[-1], 1 / SR); return np.fft.irfft(X / np.sqrt(1 + (f / hi) ** 6) * (1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** 6)), x.shape[-1], axis=-1)
def env(*k): a = np.array(k, float); return np.interp(T, a[:, 0], a[:, 1])
def put(buf, x, t, g=1.):
    i = int(t * SR); x = x[..., :max(0, buf.shape[-1] - i)]; buf[..., i:i + x.shape[-1]] += x * g
def thump(f0=58, f1=34, d=.55, k=9): t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * (f1 * t + (f0 - f1) / 22 * (1 - np.exp(-22 * t)))) * np.exp(-k * t) * np.minimum(1, t / .004)
def tick(): t = np.arange(int(.09 * SR)) / SR; return band(rng.normal(size=len(t)) * np.exp(-t * 95), 1500, 4200) + .35 * np.sin(2 * np.pi * 1850 * t) * np.exp(-t * 120)
def room(x, d=2.6, wet=.35):
    n = int(d * SR); ir = rng.normal(size=(2, n)) * np.exp(-np.arange(n) / SR * 6.9 / d); ir = band(ir, 90, 3200); ir /= np.sqrt((ir ** 2).sum(-1, keepdims=True)); m = x.shape[-1] + n
    return x + wet * np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)[..., :x.shape[-1]]
def bowed(f, det=(-.0035, 0, .0041)):                                                                       # a low string section
    o = np.zeros((2, N_))
    for v, dd in enumerate(det * 2):
        ph = 2 * np.pi * np.cumsum(f * (1 + dd + .0016 * np.sin(2 * np.pi * (4.6 + .3 * v) * T + v))) / SR; s = sum(np.sin(h * ph + v * h) / h ** 1.25 for h in range(1, 9)); p = v / 5
        o += s * np.array([[np.sqrt(1 - p)], [np.sqrt(p)]])
    return o / 6


def score():
    beat = np.zeros((2, N_)); ti = tick()
    for k in np.arange(0, 66.5, .5):                                                                       # the clock: half-second ticks, a deep pulse each second
        on = np.interp(k, [0, 4.4, 4.5, 13, 17.4, 17.5, 23.4, 23.5, 27.9, 28, 38, 43.9, 44, 52.4, 52.5, 58, 61.9, 62], [.12, .2, .3, .42, .5, .75, .8, .35, .5, .9, 1, 1.15, 0, 0, .35, .7, 1, 0])
        if on: put(beat, np.stack([ti * (.9 if (k * 2) % 2 else .6), ti * (.6 if (k * 2) % 2 else .9)]), k, on * .10 * (1 if k % 1 == 0 else .6))
        if on and k % 1 == 0 and k >= 4.5: put(beat, np.stack([thump()] * 2), k, on * .42)
        if on > .7 and k % 1 == .5: put(beat, np.stack([thump(52, 36, .35, 13)] * 2), k, on * .2)
    D = 36.708; low = bowed(np.full(N_, D * 2)) + .8 * bowed(np.full(N_, D))
    steps = lambda *k: np.exp(np.interp(T, *zip(*[(t + e, np.log(v)) for (t, v), nx in zip(k, list(k[1:]) + [(END + 9, 1)]) for e in ((0,) if t == 0 else (0,)) + ((nx[0] - t - .25,))])))
    up = bowed(steps((0, D * 3), (13.4, D * 3.1748), (17.5, D * 3.5636), (23.5, D * 3), (28, D * 3.1748), (34, D * 3.5636), (38.5, D * 4), (52.5, D * 3), (58.5, D * 3.5636), (60.5, D * 4)))
    hi = bowed(steps((0, D * 8), (28, D * 8), (34, D * 9.5137), (38.5, D * 10.679), (52.5, D * 8), (58.5, D * 9.5137), (60.5, D * 10.679)))
    st = band(low, 30, 420) * env((0, 0), (3, .5), (13, .75), (17.5, 1), (23.4, 1.1), (24, .7), (28, 1.1), (43.98, 1.5), (44, 0), (52.4, 0), (54, .6), (61.98, 1.25), (62, 0), (END, 0)) * .15
    st = st + band(up, 60, 900) * env((0, 0), (7, .15), (14, .5), (17.5, .75), (23.5, .55), (28, .8), (43.98, 1.35), (44, 0), (53, 0), (56, .5), (61.98, 1.2), (62, 0), (END, 0)) * .12
    st = st + band(hi, 200, 1700) * env((0, 0), (17.5, 0), (24, .35), (28, .3), (36, .6), (43.98, 1.3), (44, 0), (56, 0), (61.98, 1), (62, 0), (END, 0)) * .055
    st = st * (.86 + .14 * np.abs(np.sin(np.pi * T)) ** .6)                                                 # the strings lean on the pulse
    for t, g in ((4.5, .35), (17.5, .55), (28, 1.), (34, .4), (38.5, .45)): put(beat, np.stack([thump(74, 27, 2.2, 2.4) + .25 * band(rng.normal(size=int(2.2 * SR)), 40, 240) * np.exp(-np.arange(int(2.2 * SR)) / SR * 5)] * 2), t, g * .6)
    x = room(beat + st); cut = env((0, 1), (43.99, 1), (44.0, 0), (52.49, 0), (52.5, 1), (61.99, 1), (62.0, 0), (END, 0)); x = x * cut            # the silences are real silences
    put(x, room(np.stack([thump(48, 30, 3, 1.6)] * 2), 3, .5), 45.0, .22)
    return x


def world():
    """The clips' own wind, feet and animals, very low, plus an even wind so the cuts don't drop out."""
    x = np.zeros((2, N_)); lv = {"P01-book-v1": -31, "P03-abraham-walk-v2": -28, "P03-wide-v1": -31, "P04-well-drive-v2": -26, "P04-lambs-v1": -29, "P04-king-v1": -31, "P11-samuel-v2": -36, "P12-beersheba-v1": -29}
    for i, (n, at, frm, *_) in enumerate(CUT):
        if n not in lv: continue
        a = load(K + n + ".mp4")[int(frm * SR):]; d = (CUT[i + 1][1] - at if i + 1 < len(CUT) else 1); a = a[:int(d * SR)].copy(); r = np.sqrt((a ** 2).mean()) + 1e-6; a *= min(10 ** (lv[n] / 20) / r, 12); a = np.tanh(a * 2.5) / 2.5
        e = min(len(a) // 2, int(.03 * SR)); a[:e] *= np.linspace(0, 1, e); a[-e:] *= np.linspace(1, 0, e); put(x, np.stack([a, a]), at)
    w = band(rng.normal(size=(2, N_)), 120, 620); w = w / w.std() * (1 + .45 * np.sin(2 * np.pi * .11 * T) + .25 * np.sin(2 * np.pi * .27 * T + 1))
    return x + w * env((0, .004), (4.5, .003), (13.4, .006), (17.5, .012), (43.99, .012), (44, 0), (52.4, 0), (52.5, .006), (62, .013), (66.4, .016), (66.5, 0), (END, 0))


def sound():
    V = load(B + "voices/narration/clean/prologue-take1-clean.wav"); v = np.zeros(N_)
    assert all(p[2] + p[1] - p[0] <= n[2] for p, n in zip(VO, VO[1:])) and VO[-1][2] + VO[-1][1] - VO[-1][0] < END, "voice lines overlap or run past the end"
    for a, b, t in VO: s = V[int(a * SR):int(b * SR)].copy(); e = int(.05 * SR); s[:e] *= np.linspace(0, 1, e); s[-e:] *= np.linspace(1, 0, e); put(v, s, t)
    v *= 10 ** (-19 / 20) / np.sqrt((v[np.abs(v) > .02] ** 2).mean()) * 1.5
    lev = np.sqrt(np.maximum(np.convolve(v[::480] ** 2, np.hanning(45) / np.hanning(45).sum(), "same"), 0)); duck = np.interp(np.arange(N_), np.arange(len(lev)) * 480, 1 - .52 * np.clip(lev / .06, 0, 1))
    m = score() * .95; x = m * duck + world() * (.55 + .45 * duck) + v
    return (np.tanh(x * 1.15) * .86).astype("float32"), v, m


if __name__ == "__main__":
    cv2.setNumThreads(2); bg = ThreadPoolExecutor(1); snd = bg.submit(sound)
    c = av.open(sys.argv[1], "w", options={"movflags": "faststart"}); st = c.add_stream("libx264", rate=24); q = st.codec_context; q.width, q.height, q.pix_fmt = W, H, "yuv420p"; q.bit_rate = 3_100_000; q.options = {"preset": "medium", "maxrate": "7500k", "bufsize": "12000k"}
    au = c.add_stream("aac", rate=SR, layout="stereo")
    n = 0
    for f in picture():
        n += 1
        for k in st.encode(av.VideoFrame.from_ndarray(f, format="bgr24")): c.mux(k)
    for k in st.encode(): c.mux(k)
    assert n == round(END * 24), n; A, v, m = snd.result()
    for i in range(0, N_, 1024):
        f = av.AudioFrame.from_ndarray(np.ascontiguousarray(A[:, i:i + 1024]), format="fltp", layout="stereo"); f.sample_rate, f.pts = SR, i
        for k in au.encode(f): c.mux(k)
    for k in au.encode(): c.mux(k)
    c.close(); db = lambda a: 20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-9)
    print(sys.argv[1], round(n / 24, 1), "s; peak", round(float(np.abs(A).max()), 2)); print("sec voice music mix"); print(*[f"{i}:{db(v[i*SR:(i+1)*SR]):.0f}/{db(m[:, i*SR:(i+1)*SR]):.0f}/{db(A[:, i*SR:(i+1)*SR]):.0f}" for i in range(int(END))])
