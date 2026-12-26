"""The ink road becomes the dry land (E01-86): the paper picture is carried along by the real clip's own camera move, then turns to earth from near to far.
python tools/opening_road.py PAPER.png LAND_CLIP.mp4 OUT.mp4 [sheet.jpg]"""
import sys, av, cv2, numpy as np
paper, clip, out = sys.argv[1:4]
HOLD, TURN = 14, 62                                                       # frames all paper, frames the change takes
F = [f.to_ndarray(format="bgr24") for f in av.open(clip).decode(video=0)]
H, W = F[0].shape[:2]; P = cv2.resize(cv2.imread(paper), (W, H), interpolation=cv2.INTER_AREA).astype("float32")
l = P.mean(2, keepdims=True); P = (l + (P - l) * .62) * .98                # paler, like the page before it
line = np.clip((138 - cv2.GaussianBlur(l[..., 0], (0, 0), 1.6)) / 34, 0, 1)[..., None]      # the ink itself, not the faint print showing through
line[:int(H * .38)] = 0; P = P * (1 - line) + (P * .3 + np.float32([12, 15, 21])) * line
rng = np.random.default_rng(3)
n = sum(cv2.resize(rng.normal(size=(H // c + 2, W // c + 2)).astype("float32"), (W, H), interpolation=cv2.INTER_CUBIC) * a for c, a in ((90, .06), (24, .035), (6, .02)))
yy, xx = np.mgrid[0:H, 0:W].astype("float32")
near = np.clip((yy / H - .36) / .64, 0, 1) ** .45                          # 1 at the camera, 0 at the skyline and above it
sky = np.clip((.40 - yy / H) / .05, 0, 1)
order = (1 - near) + (n + .12 * np.minimum(np.abs(xx / W - .55), .5)) * (1 - sky) + .03 * sky        # small = changes first
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); gray = [cv2.cvtColor(f, 6) for f in F[:HOLD + TURN + 1]]
mx, my = xx.copy(), yy.copy(); O = []
for k, f in enumerate(F):
    if k > HOLD + TURN: O.append(f); continue
    if k:                                                                  # where each pixel of this frame was in frame 0
        v = cv2.GaussianBlur(dis.calc(gray[k], gray[k - 1], None), (0, 0), 7); a, c = xx + v[..., 0], yy + v[..., 1]
        mx, my = cv2.remap(mx, a, c, 1, borderMode=cv2.BORDER_REPLICATE), cv2.remap(my, a, c, 1, borderMode=cv2.BORDER_REPLICATE)
    p = cv2.remap(P, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101); o = cv2.remap(order, mx, my, 1, borderMode=cv2.BORDER_REFLECT_101)
    x = np.clip((k - HOLD) / TURN, 0, 1); m = np.clip((x * 1.65 - o - .02) / .24 + .0, 0, 1); m = (m * m * (3 - 2 * m))[..., None]
    if x >= 1: m[:] = 1
    O.append(np.clip(p * (1 - m) + f.astype("float32") * m, 0, 255).astype("uint8"))
if len(sys.argv) > 4:
    s = [cv2.resize(O[min(i, len(O) - 1)], (640, 360), interpolation=cv2.INTER_AREA) for i in (0, 14, 24, 34, 44, 54, 64, 76, 120, 190)]
    cv2.imwrite(sys.argv[4], np.vstack([np.hstack(s[i:i + 2]) for i in range(0, 10, 2)]))
c = av.open(out, "w"); st = c.add_stream("libx264", rate=24); q = st.codec_context; q.width, q.height, q.pix_fmt = W, H, "yuv420p"; q.options = {"crf": "12"}
for f in O:
    for p in st.encode(av.VideoFrame.from_ndarray(f, format="bgr24")): c.mux(p)
for p in st.encode(): c.mux(p)
c.close(); print(out, len(O), "frames")
