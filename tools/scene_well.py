"""The well scene (E01-91): the kept clips in story order, one colour, one bed of wind, words at one level.
python tools/scene_well.py OUT.mp4 [frames.jpg]      a before/after colour sheet if a second name is given"""
import sys
import av, cv2, numpy as np
from opening_cut import load, SR
K = "C:/Users/baerc/KingsData/shots/"
# clip, from, to, exposure, (blue, green, red), colour strength, contrast, speech from-to in the clip, sound to put in place of that speech
CUT = [("O01-well-walk/v1", .35, 7.0, 1.0, (1, 1, 1), 1.0, .15, None, None),
       ("O01-well-talk/v1", 0, 9.4, 1.0, (1, 1, 1), 1.0, 0, (.1, 7.3), None),
       ("O01-well-home/v2", 0, 4.2, 1.04, (1, 1, 1), 1.0, 0, None, None),
       ("O01b-father/v2", .2, 3.7, 1.10, (1.0, 1, 1.0), .88, .15, None, None),
       ("O01b-girl/v1", .55, 4.6, .98, (.95, 1, 1.03), 1.0, 0, (.9, 3.6), K + "O01b-girl/v1/line-matched.wav"),
       ("O01b-barley/v1", 0, 4.0, 1.08, (1, 1, 1), .95, 0, None, None),
       ("O02-pay/v2", .2, 4.4, 1.0, (1.03, .99, .98), .78, .55, (1.2, 3.7), None),
       ("O02-askhim/v1", .95, 3.45, .98, (.95, 1, 1.03), 1.0, 0, (1.8, 2.7), None),
       ("O02-draw/v1", 0, 1.75, 1.04, (.95, 1, 1.03), 1.0, 0, None, None)]
PULL = 1.0                                                                                   # the last clip: its first second of pulling runs at 0.55 speed, then the heave at full speed
TAIL = 1.4                                                                                   # black, the wind dies


def grade(f, ex, gain, sat, con):
    y = np.float32([.114, .587, .299]); M = (sat * np.eye(3, dtype="float32") + (1 - sat) * np.tile(y, (3, 1))) @ np.diag(np.float32(gain) * ex)
    x = np.arange(256, dtype="float32") / 255; x = x * (1 - con) + x * x * (3 - 2 * x) * con; x = np.where(x > .86, .86 + (x - .86) * .8, x)
    return cv2.LUT(cv2.transform(f, M), (x * 255).clip(0, 255).astype("uint8")[None])


def frames(c):
    a, b = round(c[1] * 24), round(c[2] * 24)
    F = [f.to_ndarray(format="bgr24") for k, f in enumerate(av.open(K + c[0] + "/t1.mp4").decode(video=0)) if a <= k < b]
    assert len(F) == b - a, (c[0], len(F), b - a)
    return F


def slow(F):
    """Real in-between frames (optical flow) for the first PULL seconds; the hands move only a few pixels a frame there."""
    n = round(PULL * 24); at = [0.]
    while at[-1] < len(F) - 1: at.append(at[-1] + .55 + .45 * float(np.clip((at[-1] - n * .7) / (n * .5), 0, 1)))
    D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); g = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in F]; Y, X = np.mgrid[:720, :1280].astype("float32"); O = []
    for s in at[:-1]:
        i, w = int(s), s - int(s)
        if w < .02: O.append(F[i]); continue
        f, b = D.calc(g[i], g[i + 1], None), D.calc(g[i + 1], g[i], None)
        O.append(cv2.addWeighted(cv2.remap(F[i], X - f[..., 0] * w, Y - f[..., 1] * w, 1, borderMode=1), 1 - w, cv2.remap(F[i + 1], X - b[..., 0] * (1 - w), Y - b[..., 1] * (1 - w), 1, borderMode=1), w, 0))
    return O


def fade(x, e=.05):
    e = int(e * SR); x = x.copy(); x[:e] *= np.linspace(0, 1, e); x[-e:] *= np.linspace(1, 0, e); return x


def sound(total, L):
    n = int(total * SR); out = np.zeros(n); at = 0.
    for (name, a, b, *_, sp, new), m in zip(CUT, L):
        x = load(K + name + "/t1.mp4"); words = np.zeros_like(x)
        if sp:                                                                               # lift the words out, bring every line to the same loudness
            i, j = int(sp[0] * SR), int(sp[1] * SR); w = load(new)[:j - i] if new else x[i:j]; w = fade(w, .03); x[i:j] = 0
            words[i:i + len(w)] = w * 10 ** (-20 / 20) / np.sqrt((w[np.abs(w) > .02] ** 2).mean())
        r = np.sqrt((x ** 2).mean()) + 1e-6; x = x * min(10 ** (-37 / 20) / r, 4); x = np.tanh(x / .09) * .09            # no knock louder than a word
        last = m is L[-1] and name == CUT[-1][0]; i = int(at * SR); at += m / 24
        if last: i, b = int((at - b) * SR), b + 1.1                                            # its sound ends with the heave and runs on over black
        seg = fade((x + words)[int(a * SR):int(b * SR)], .9 if last else .05); out[i:i + len(seg)] += seg
    rng = np.random.default_rng(7); t = np.arange(n) / SR
    X = np.fft.rfft(rng.normal(size=n)); f = np.fft.rfftfreq(n, 1 / SR); wind = np.fft.irfft(X / np.sqrt(1 + (f / 420) ** 4) / np.sqrt(1 + (110 / np.maximum(f, 1)) ** 4), n)
    wind *= .0085 / wind.std() * (1 + .35 * np.sin(2 * np.pi * .09 * t) + .2 * np.sin(2 * np.pi * .23 * t + 1)) * np.interp(t, [0, 1, total - 1.6, total - .05], [0, 1, 1, 0])
    return np.tanh((out + wind) * 1.2) / 1.2


if __name__ == "__main__":
    end = slow(frames(CUT[-1])); L = [round(c[2] * 24) - round(c[1] * 24) for c in CUT[:-1]] + [len(end)]
    if len(sys.argv) > 2:
        P = []
        for c in CUT: f = frames(c); f = f[len(f) // 2]; P.append(np.vstack([cv2.resize(f, (640, 360)), cv2.resize(grade(f, *c[3:7]), (640, 360))]))
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(P[i:i + 3]) for i in (0, 3, 6)]))
    o = av.open(sys.argv[1], "w", options={"movflags": "faststart"}); v = o.add_stream("libx264", rate=24); q = v.codec_context
    q.width, q.height, q.pix_fmt, q.bit_rate, q.options = 1280, 720, "yuv420p", 4_500_000, {"preset": "medium", "maxrate": "9000k", "bufsize": "14000k"}
    s = o.add_stream("aac", rate=SR, layout="mono"); k = 0
    def put(f):
        for p in v.encode(av.VideoFrame.from_ndarray(f, format="bgr24")): o.mux(p)
    for c in CUT:
        for f in (end if c is CUT[-1] else frames(c)): put(grade(f, *c[3:7])); k += 1
    for _ in range(round(TAIL * 24)): put(np.zeros((720, 1280, 3), "uint8")); k += 1
    for p in v.encode(): o.mux(p)
    A = sound(k / 24, L).astype("float32")
    for i in range(0, len(A), 1024):
        f = av.AudioFrame.from_ndarray(A[None, i:i + 1024].copy(), format="fltp", layout="mono"); f.sample_rate, f.pts = SR, i
        for p in s.encode(f): o.mux(p)
    for p in s.encode(): o.mux(p)
    o.close(); at = np.cumsum([0] + L) / 24
    print(round(k / 24, 2), "s; peak", round(float(np.abs(A).max()), 2), "; biggest jump", round(float(np.abs(np.diff(A)).max()), 2)); print(*[f"{t:.1f} {c[0]}" for t, c in zip(at, CUT)], sep=" | ")
