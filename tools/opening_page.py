"""The verse page of the opening (E01-86): the camera drifts over the page, the ink of the words drains out of the last one and runs off as a line.
Made by hand from a still, so every printed word stays right. python tools/opening_page.py PAGE.png OUT.mp4 [seconds to sample, comma separated -> OUT.jpg]"""
import sys, av, cv2, numpy as np
W, H, FPS, T, INK = 1280, 720, 24, 9.4, 6.3      # INK: second when the ink starts to run ("shew thee")
F = W * 50 / 36; Z = 2; PAD = 700                # 50 mm lens; canvas scale; extra paper around the picture
src, out = sys.argv[1:3]
rng = np.random.default_rng(7)
ease = lambda x: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(np.clip(x, 0, 1))


def noise(h, w, cell):
    return cv2.resize(rng.normal(size=(h // cell + 3, w // cell + 3)).astype("float32"), (w, h), interpolation=cv2.INTER_CUBIC)


im = cv2.imread(src).astype("float32"); h, w = im.shape[:2]
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
text = np.zeros((h, w), "uint8"); text[165:535, 80:1160] = 1
text &= (g < cv2.GaussianBlur(g, (0, 0), 25) - 14).astype("uint8")
text = cv2.dilate(text, np.ones((7, 7), "uint8"))
low = cv2.inpaint(im.astype("uint8"), text, 5, cv2.INPAINT_TELEA).astype("float32")
low = cv2.GaussianBlur(low, (0, 0), 6); fine = im - cv2.GaussianBlur(im, (0, 0), 6)
paper = np.where(text[..., None] > 0, low + np.roll(fine, 380, 0) * (np.roll(text, 380, 0)[..., None] == 0), im)
def big(a): return cv2.resize(cv2.copyMakeBorder(a, PAD, PAD, PAD, PAD, cv2.BORDER_REFLECT_101), None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC)
canvas = big(paper); drain = np.zeros((h, w), "float32"); drain = im - paper                     # what the ink takes away from the paper
hole = np.zeros_like(canvas); hole[PAD * Z:(PAD + h) * Z, PAD * Z:(PAD + w) * Z] = cv2.resize(drain, (w * Z, h * Z), interpolation=cv2.INTER_CUBIC)
CH, CW = canvas.shape[:2]; WHOLE = np.clip(canvas + hole, 0, 255).astype("uint8")
yy, xx = np.mgrid[0:CH, 0:CW].astype("float32"); px, py = xx / Z - PAD, yy / Z - PAD
far = np.hypot((px - 945) * .75, (py - 487) * 1.6) / 900 + .05 * noise(CH, CW, 24)               # the last word empties first


def key(t, *k):                                                                                   # eased values between (second, value) keys
    for (a, x), (b, y) in zip(k, k[1:]):
        if t <= b: return np.asarray(x, "float64") + (np.asarray(y, "float64") - np.asarray(x, "float64")) * ease((t - a) / (b - a))
    return np.asarray(k[-1][1], "float64")


def camera(t):                                                                                    # page picture -> screen
    f = .5 - .5 * np.cos(np.pi * np.clip((t - 5.1) / (T - 5.1), 0, 1))                              # one long, even move (E01-87)
    L = np.array([612 + 9 * t, 352 + 2 * t]) * (1 - f) + np.array([1235, 300]) * f
    span, pitch, yaw = key(t, (0, 1290), (5.1, 1190), (T + .4, 560)), np.radians(key(t, (0, 16), (5.1, 20), (T + .4, 66))), np.radians(key(t, (0, -2.5), (5.1, 0), (T, 1)))
    L += [2.2 * np.sin(t * 1.3), 1.6 * np.sin(t * 1.9 + 1)]; d = F * span / W
    right = np.array([np.cos(yaw), np.sin(yaw), 0]); up = np.array([np.sin(yaw), -np.cos(yaw), 0]); n = np.array([0, 0, 1.])
    D = np.cos(pitch) * -n + np.sin(pitch) * up; down = -(np.cos(pitch) * up + np.sin(pitch) * n); C = np.r_[L, 0] - d * D
    R = np.stack([right, down, D])
    return np.array([[F, 0, W / 2], [0, F, H / 2], [0, 0, 1]]) @ np.c_[R[:, 0], R[:, 1], -R @ C], span, pitch


# the line: from the colon out over the empty margin, then exactly along the road of the paper picture (x, y, width on screen), so the two shots join
ROAD = np.float64([(775, 716, 150), (836, 640, 92), (815, 580, 84), (760, 546, 58), (690, 516, 42), (600, 493, 34), (525, 475, 32), (472, 450, 30), (500, 428, 24), (570, 412, 20), (640, 402, 17),
                   (685, 391, 15), (650, 377, 12), (580, 369, 10), (510, 361, 9), (468, 352, 8), (490, 340, 7), (518, 330, 6), (480, 316, 5), (455, 304, 4)])
Mi = np.linalg.inv(camera(T - .3)[0]); q = lambda x, y: (lambda v: v[:2] / v[2])(Mi @ [x, y, 1])
road = [(*q(x, y), np.linalg.norm(q(x + v / 2, y) - q(x - v / 2, y)) / 2) for x, y, v in ROAD]
x0, y0 = road[0][:2]
K = np.float64([(860, 470, 3.2), (941, 489, 3.2), (1020, 508, 3.3), (1100, 545, 3.8), ((1100 + x0) / 2 + 8, max(560, y0 + 26), 7), *road, (2 * np.array(road[-1]) - road[-2])])
pts = []
for a, b, c, d in zip(K, K[1:], K[2:], K[3:]):
    for s in np.linspace(0, 1, 160, endpoint=False):
        pts.append(.5 * ((2 * b) + (c - a) * s + (2 * a - 5 * b + 4 * c - d) * s * s + (3 * b - a - 3 * c + d) * s ** 3))
pts = np.array(pts); arc = np.r_[0, np.cumsum(np.hypot(*np.diff(pts[:, :2], axis=0).T))]
wid = pts[:, 2].clip(1.2) * (1 + .10 * np.interp(np.arange(len(pts)), np.linspace(0, len(pts), 60), rng.normal(size=60)))
c = np.round((pts[:, :2] + PAD) * Z).astype(int); BX, BY = c[:, 0].min() - 260, c[:, 1].min() - 200; BW, BH = c[:, 0].max() + 260 - BX, min(CH, c[:, 1].max() + 260) - BY
free = np.full((BH, BW), 255, "uint8")                                                           # everything about the line is kept only in this box
for a, b in zip(c, c[1:]): cv2.line(free, tuple(int(v) for v in a - (BX, BY)), tuple(int(v) for v in b - (BX, BY)), 0, 1)
dist, lab = cv2.distanceTransformWithLabels(free, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
oy, ox = np.where(free == 0); order = np.zeros(lab.max() + 1, "int64"); step = np.zeros((len(oy)), "int64")
for i in range(0, len(oy), 4000): step[i:i + 4000] = np.argmin((ox[i:i + 4000, None] + BX - c[::2, 0]) ** 2 + (oy[i:i + 4000, None] + BY - c[::2, 1]) ** 2, 1) * 2
order[lab[oy, ox]] = step; near = arc[order[lab]].astype("float32"); full = wid[order[lab]].astype("float32") * Z
dist = dist + noise(BH, BW, 7) * .7 + noise(BH, BW, 26) * 1.6
ink = np.float32([20, 27, 40]); tooth = np.clip(.93 + .05 * noise(BH, BW, 4), 0, 1)
shade = cv2.GaussianBlur(noise(H * 3, W * 4, 330), (0, 0), 60); shade = (shade - shade.min()) / np.ptp(shade)


def frame(t):
    s = arc[-1] * ease((t - INK) / (T - INK + 1.1)) ** 1.1                                          # how far the ink has run
    M, span, pitch = camera(t)
    if t <= INK - .15: a = WHOLE
    else: a = canvas
    left = 1 - .86 * np.clip((ease((t - INK + .15) / 3.4) * 1.9 - far) / .35, 0, 1) if t > INK - .15 else 1.
    if t > INK - .15: a = a + hole * left[..., None]
    if s > 0:                                                                                      # runs thin, then spreads to its full width behind the tip
        since = s - near; thin = np.minimum(3.3 * Z, full); now = thin + (full - thin) * ease(since / 420).astype("float32"); tip = np.clip(since / 26, 0, 1)
        m = (np.clip((now - dist) / 3.2 + .5, 0, 1) * tip * tooth)[..., None]; b = (np.exp(-np.clip(dist - now, 0, None) / 9) * tip * .16)[..., None]
        if a is WHOLE or a is canvas: a = a.astype("float32")
        z = a[BY:BY + BH, BX:BX + BW]; z = z * (1 - b) + z * np.float32([.55, .66, .78]) * b; a[BY:BY + BH, BX:BX + BW] = z * (1 - m) + ink * m
    src8 = a if a is WHOLE else np.clip(a, 0, 255).astype("uint8"); back = np.array([[1 / Z, 0, -PAD], [0, 1 / Z, -PAD], [0, 0, 1]]); n = 9 if t > 5.3 else 1
    v = sum(cv2.warpPerspective(src8, camera(t + o / FPS)[0] @ back, (W, H), flags=cv2.INTER_AREA if span > 1000 else cv2.INTER_LINEAR if n > 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101).astype("float32")
            for o in (np.linspace(-.25, .25, n) if n > 1 else [0])) / n                                 # half-frame shutter: natural motion blur
    r = (np.arange(H) - H / 2) / F; depth = 1 / np.clip(np.cos(pitch) * 1 - np.sin(pitch) * -r * 1, .05, None); depth *= np.cos(pitch)      # distance of each row, 1 = in focus
    coc = np.clip(np.abs(1 - 1 / np.clip(depth, .2, 9)) * 24 - .6, 0, 14)[:, None, None]
    lv = [v, *(cv2.GaussianBlur(v, (0, 0), q) for q in (2, 5, 10))]; at = [0, 2, 5, 10]
    o = np.zeros_like(v)
    for i, q in enumerate(at): o += lv[i] * np.interp(coc, at, np.eye(4)[i]).astype("float32")
    y0, x0 = int(500 + 26 * t + 14 * np.sin(t * .9)), int(700 + 60 * t)                            # leaf and curtain shadow drifting over the page
    sh = shade[y0:y0 + H, x0:x0 + W, None]; o = o * (.80 + .34 * sh)
    l = o.mean(2, keepdims=True); o = (l + (o - l) * .72) * 1.09                                    # paler, closer to the book in the shot before
    e = 1 - .16 * (((np.arange(W) / W - .5) * 2) ** 2)[None, :, None]; return np.clip(o * e, 0, 255).astype("uint8")


if len(sys.argv) > 3:
    ts = [float(x) for x in sys.argv[3].split(",")]; fs = [cv2.resize(frame(t), (800, 450), interpolation=cv2.INTER_AREA) for t in ts]
    fs += [np.zeros_like(fs[0])] * (len(fs) % 2); cv2.imwrite(out + ".jpg", np.vstack([np.hstack(fs[i:i + 2]) for i in range(0, len(fs), 2)]))
else:
    from concurrent.futures import ThreadPoolExecutor
    c = av.open(out, "w"); st = c.add_stream("libx264", rate=FPS); q = st.codec_context; q.width, q.height, q.pix_fmt = W, H, "yuv420p"; q.options = {"crf": "12"}
    with ThreadPoolExecutor(3) as ex:
        for f in ex.map(lambda k: frame(k / FPS), range(int(T * FPS))):
            for p in st.encode(av.VideoFrame.from_ndarray(f, format="bgr24")): c.mux(p)
    for p in st.encode(): c.mux(p)
    c.close()
