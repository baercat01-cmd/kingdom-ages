"""The opening with the well told without talking (E01-100): the girl and the open hand sit under "no king in Israel", then Samuel and his sons, then the story.
python tools/opening_well.py OUT.mp4 [talk]     "talk" keeps the three short lines at the well, in the voices of the kept clip (E01-103); everything else (clips, grade, score, voice) is opening_nolan.py; only the black after the card is replaced"""
import os, sys, warnings; warnings.simplefilter("ignore")
import av, cv2, numpy as np
import opening_nolan as O
from opening_cut import load, SR
K = O.B + "shots/"; OLD = 52.5; TALK = "talk" in sys.argv; AT, L = (49.25, 14.25) if TALK else (48.0, 10.5)     # the well starts, how long, where the old cut picked up again
# clip, from s, seconds, crop (left, top, width) at start and end, hold before the crop moves, exposure, warmth
WELL = [("O01-well-talk/v1", .25, 3.5, (290, 330, 690), (330, 352, 610), 0, .84, .93),       # stone, hand, jar
        ("O01-well-talk/v1", 7.3, 2.6, (20, 28, 600), (0, 165, 760), .08, .88, .93),        # her face, then down to the jar she holds tighter
        ("O01-well-home/v2", .2, 4.4, (0, 0, 1280), (0, 30, 1200), 0, .84, .93)]            # home with it empty, past his shoulder
if TALK: WELL = [(*WELL[0][:2], 85 / 24, *WELL[0][3:]), ("O01-well-talk/v1", 3.8, 146 / 24, (20, 8, 600), (0, 165, 760), .7, .88, .93), (*WELL[2][:2], 111 / 24, *WELL[2][3:])]
assert abs(sum(w[2] for w in WELL) - L) < 1e-6
old_clip, m0, w0 = O.clip, O.score(), O.world()

PLATE = cv2.imread(os.path.dirname(os.path.abspath(__file__)) + "/../concept-art/ep01/slice/well-empty-valley-plate-v1.png"); HM = np.zeros((720, 1280), "uint8"); HM[90:420, 430:880] = 255


EDGE = np.float32([(3.8, 478, 312), (4.2, 446, 314), (4.6, 440, 322), (5, 440, 330), (5.4, 440, 332), (5.8, 427, 334), (6.2, 413, 336), (6.6, 406, 340), (7, 402, 346), (7.4, 405, 352), (9.9, 432, 352)])


REF = [f.to_ndarray(format="bgr24") for _, f in zip(range(176), av.open(K + "O01-well-talk/v1/t1.mp4").decode(video=0))][175]


def valley(f, first, t):
    """The empty valley laid behind her, moved the way the houses in the shot move (tracked from the frame the plate was made of, 7.3 s); EDGE: time, just right of her face, foot of the houses."""
    a, b = (cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (first, f)); p = cv2.goodFeaturesToTrack(a, 300, .01, 7, mask=HM); q, ok, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(41, 41), maxLevel=4); ok = ok.ravel() == 1
    M, inl = cv2.estimateAffinePartial2D(p[ok], q[ok], ransacReprojThreshold=2); assert M is not None and inl.sum() > 40, "lost the background"
    s = np.zeros((720, 1280), "float32"); x, y = (np.interp(t, EDGE[:, 0], EDGE[:, i]) for i in (1, 2)); s[:int(y), int(x):] = 1; s = cv2.GaussianBlur(s, (0, 0), 5)[..., None]
    return (f * (1 - s) + cv2.warpAffine(PLATE, M, (1280, 720), borderMode=cv2.BORDER_REPLICATE) * s).astype("uint8")


def well(i):
    n, a, d, p, q, hold, ex, warm = WELL[i]; N = round(d * 24); F = []
    for k, f in enumerate(av.open(K + n + "/t1.mp4").decode(video=0)):
        if k < round(a * 24): continue
        if len(F) == N: break
        f = f.to_ndarray(format="bgr24"); u = max(0, len(F) / N - hold) / (1 - hold); u = u * u * (3 - 2 * u); x, y, w = (np.float32(p) * (1 - u) + np.float32(q) * u).tolist()
        if i == 1:                                                       # the kept clip stands in the village, which is wrong for this well: the houses behind her are covered with the empty valley
            f = valley(f, REF, k / 24)
        s = 1280 / w; g = cv2.warpAffine(f, np.float32([[s, 0, -x * s], [0, s, -y * s]]), (1280, 720), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        if s > 1.3: b = cv2.GaussianBlur(g, (0, 0), 2.2); g = cv2.addWeighted(g, 1.45, b, -.45, 0)
        g = O.grade(g, ex, warm); g[:O.BAR] = 0; g[O.H - O.BAR:] = 0; F.append(g)
    assert len(F) == N, (n, len(F), N); return F


def splice(x, mid): a, b = int(AT * SR), int(OLD * SR); return np.concatenate([x[:, :a], mid, x[:, b:]], 1)
def sound():
    n = int(L * SR); t = np.arange(n) / SR; ramp = lambda *k: np.interp(t, *zip(*k)); e = lambda x: x * np.minimum(1, np.minimum(t, L - t) / .03)
    mus = m0[:, int(6.5 * SR):int(6.5 * SR) + n] * (ramp((0, 0), (.6, .5), (7.4, .8), (7.95, .9), (8, 0), (L, 0)) if TALK else ramp((0, 0), (.6, 1.1), (5.6, 1.5), (6.05, 1.6), (6.1, 0), (L, 0)))      # the clock and low strings, dead still when she turns for home
    O.put(mus, O.room(np.stack([O.thump(56, 30, 2.4, 2.1)] * 2), 2.6, .5), .0, .34)
    wind = O.band(np.random.default_rng(8).normal(size=(2, n)), 120, 620); wind = wind / wind.std() * .012 * (1 + .4 * np.sin(2 * np.pi * .13 * t))
    a = load(K + "O01-well-home/v2/t1.mp4")[int(.2 * SR):int(4.6 * SR)].copy(); a *= .035 / (np.sqrt((a ** 2).mean()) + 1e-6); a[:900] *= np.linspace(0, 1, 900); O.put(wind, np.stack([a, a]), L - WELL[2][2])
    m, w = splice(m0, e(mus)) * .95, splice(w0, e(wind)); N = m.shape[1]; V = load(O.B + "voices/narration/clean/prologue-take1-clean.wav"); v = np.zeros(N); sh = L + AT - OLD
    VO = [p for p in O.VO if p[2] < 44] + ([(166.2, 169.05, 46.4), (169.1, 173.2, AT + 10.05)] if TALK else [(166.2, 169.05, 48.9), (169.1, 173.2, 52.7)]) + [(178.3, 187.2, 54.2 + sh)]
    assert all(p[2] + p[1] - p[0] <= q[2] for p, q in zip(VO, VO[1:])), "voice lines overlap"
    for a, b, s in VO: x = V[int(a * SR):int(b * SR)].copy(); k = int(.05 * SR); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); O.put(v, x, s)
    v *= 10 ** (-19 / 20) / np.sqrt((v[np.abs(v) > .02] ** 2).mean()) * 1.5
    if TALK:                                                             # the three lines as they were spoken in the kept clip, at the narrator's level
        a = load(K + "O01-well-talk/v1/t1.mp4")[int(.25 * SR):int(9.9 * SR)].copy(); a *= 10 ** (-19 / 20) / np.sqrt((a[np.abs(a) > .02] ** 2).mean()) * 1.35; k = int(.15 * SR); a[:k] *= np.linspace(0, 1, k); a[-k:] *= np.linspace(1, 0, k); O.put(v, a, AT)
    lev = np.sqrt(np.maximum(np.convolve(v[::480] ** 2, np.hanning(45) / np.hanning(45).sum(), "same"), 0)); duck = np.interp(np.arange(N), np.arange(len(lev)) * 480, 1 - .52 * np.clip(lev / .06, 0, 1))
    x = m * duck + w * (.55 + .45 * duck) + v; return (np.tanh(x * 1.15) * .86).astype("float32"), v, m


if __name__ == "__main__":
    sh = AT + L - OLD; i = next(k for k, c in enumerate(O.CUT) if c[1] == OLD); at = AT; mid = []
    for k, w in enumerate(WELL): mid.append((f"well-{k}", at, 0, 0, 0, 0)); at += w[2]
    O.CUT = O.CUT[:i] + mid + [(c[0], c[1] + sh, *c[2:]) for c in O.CUT[i:]]; O.END += sh; O.N_ = int(O.END * SR)
    O.clip = lambda k: well(int(O.CUT[k][0][5:])) if (O.CUT[k][0] or "").startswith("well-") else old_clip(k)
    O.sound = sound; src = open(O.__file__, encoding="utf8").read(); exec(compile(src[src.index('if __name__ == "__main__":'):], O.__file__, "exec"), {**O.__dict__, "__name__": "__main__", "sys": sys})
