"""Episode 1 map sequences: shaded-relief base from Copernicus DEM, animated overlays, CPU only.

Run:  python -W ignore maps/build_maps.py [map ...] [--poster]   (no names = all maps)
Frames are drawn with PIL and encoded to H.264 (CRF 23) by Blender's built-in ffmpeg (maps/encode.py).
ponytail: plain PIL instead of HyperFrames (no ffmpeg/Chromium on this machine, disk tight); the map
specs below are data, so a HyperFrames port can reuse them and the base images unchanged.
"""
import heapq, json, math, shutil, subprocess, sys
from pathlib import Path

import numpy as np
import tifffile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
DEM = Path("C:/Users/baerc/KingsData/dem")
RENDERS = Path("C:/Users/baerc/KingsData/renders/maps")
BLENDER = Path("C:/Users/baerc/Blender/blender-5.3.1-windows-x64/blender.exe")
FONTS = ROOT / "maps" / "fonts"
W, H, FPS = 1920, 1080, 30
DEAD_SEA = -408.0  # working reconstruction, early Iron Age (bible/land/jordan-valley-gilgal-jericho.md)
INK, PAPER, RED = (28, 26, 23), (237, 230, 216), (142, 47, 34)

# ---------------------------------------------------------------- terrain
def _mosaic(step, tiles, tag):
    n = round(1 / step)
    lats, lons = sorted({t[0] for t in tiles}), sorted({t[1] for t in tiles})
    z = np.full((n * len(lats), n * len(lons)), np.nan, np.float32)
    for la, lo in tiles:
        f = DEM / f"Copernicus_DSM_COG_{tag}_N{la:02d}_00_E{lo:03d}_00_DEM.tif"
        r, c = (lats[-1] - la) * n, (lo - lons[0]) * n
        z[r:r + n, c:c + n] = tifffile.imread(f)[:n, :n]
    return z, lats[-1] + 1, lons[0], step  # top-left pixel centre (lat, lon)

def _sample(m, lat, lon):
    z, lat0, lon0, st = m
    r, c = (lat0 - lat) / st, (lon - lon0) / st
    ok = (r >= 0) & (c >= 0) & (r < z.shape[0] - 1) & (c < z.shape[1] - 1)
    r, c = np.clip(r, 0, z.shape[0] - 1.001), np.clip(c, 0, z.shape[1] - 1.001)
    r0, c0 = r.astype(int), c.astype(int)
    fr, fc = r - r0, c - c0
    v = (z[r0, c0] * (1 - fr) * (1 - fc) + z[r0, c0 + 1] * (1 - fr) * fc
         + z[r0 + 1, c0] * fr * (1 - fc) + z[r0 + 1, c0 + 1] * fr * fc)
    return np.where(ok, v, np.nan)

def elevation(lat, lon, fine):
    z = _sample(_mosaic(1 / 1200, [(a, b) for a in (31, 32) for b in (34, 35, 36)], "30"), lat, lon)
    if fine:  # GLO-30 where we have it (N31-N32, E035)
        z30 = _sample(_mosaic(1 / 3600, [(31, 35), (32, 35)], "10"), lat, lon)
        z = np.where(np.isnan(z30), z, z30)
    return np.nan_to_num(z, nan=0.0)

def boxmean(a, k):
    p = np.pad(a, k, mode="edge").cumsum(0).cumsum(1)
    p = np.pad(p, ((1, 0), (1, 0)))
    n = 2 * k + 1
    return (p[n:, n:] - p[:-n, n:] - p[n:, :-n] + p[:-n, :-n]) / n / n

def lerp_stops(z, stops):
    xs = [s[0] for s in stops]
    return np.stack([np.interp(z, xs, [s[1][i] for s in stops]) for i in range(3)], -1)

class Frame:
    """Equirectangular-in-km frame around a centre (lon, lat)."""
    def __init__(self, lon, lat):
        self.lon, self.lat, self.k = lon, lat, math.cos(math.radians(lat)) * 111.32
    def km(self, lon, lat):
        return (lon - self.lon) * self.k, (lat - self.lat) * 110.574
    def ll(self, x, y):
        return self.lon + x / self.k, self.lat + y / 110.574

def build_base(fr, ext, res_m):
    x0, x1, y0, y1 = ext
    r = res_m / 1000
    nx, ny = int((x1 - x0) / r), int((y1 - y0) / r)
    xs, ys = x0 + (np.arange(nx) + .5) * r, y1 - (np.arange(ny) + .5) * r
    X, Y = np.meshgrid(xs.astype(np.float32), ys.astype(np.float32))
    lon, lat = fr.ll(X, Y)
    z = elevation(lat, lon, fine=res_m < 60)
    sea = (z <= 0.3) & (lon < 35.0)
    dead = (z < DEAD_SEA) & (lon > 35.28) & (lon < 35.66) & (lat < 31.80) & (lat > 30.9)
    water = sea | dead
    z = np.where(dead, DEAD_SEA, z)
    zs = boxmean(z, 1)
    gy, gx = np.gradient(zs * 1.8, -res_m, res_m)
    sl, asp = np.arctan(np.hypot(gx, gy)), np.arctan2(-gx, gy)
    def hs(az, alt):
        a, b = math.radians(az), math.radians(alt)
        return np.sin(b) * np.cos(sl) + np.cos(b) * np.sin(sl) * np.cos(a - asp)
    shade = 0.7 * hs(315, 45) + 0.3 * hs(255, 55)
    shade = np.clip(0.9 + 0.75 * (shade - math.sin(math.radians(48))), 0.45, 1.15)
    col = lerp_stops(z, [(-420, (.84, .78, .63)), (0, (.86, .81, .67)), (120, (.80, .79, .65)),
                         (380, (.83, .81, .71)), (750, (.89, .87, .80)), (1100, (.92, .90, .84))])
    rel = z - boxmean(z, max(1, int(1500 / res_m)))  # valley floors a touch greener
    g = np.clip(-rel / 70, 0, 1)[..., None] * (z > 50)[..., None]
    col = col * (1 - .35 * g) + np.array([.72, .75, .60]) * .35 * g
    # aridity: east of the watershed (rain shadow) and the south; the Transjordan plateau is steppe again
    arid = np.clip((lon - 35.27) / 0.12, 0, 1) * np.clip((32.35 - lat) / 0.35, 0, 1)
    arid *= 1 - np.clip((lon - 35.62) / 0.08, 0, 1) * np.clip((z - 350) / 350, 0, 1)
    arid = np.maximum(arid, np.clip((31.42 - lat) / 0.25, 0, 1))
    col = col * (1 - .6 * arid[..., None]) + np.array([.87, .78, .60]) * .6 * arid[..., None]
    rgb = np.clip(col * shade[..., None], 0, 1)
    wc = np.where(dead[..., None], np.array([.62, .69, .70]), np.array([.67, .73, .73]))
    rgb = np.where(water[..., None], wc, rgb)
    img = Image.fromarray((rgb * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
    return img, z, water, (lat, lon)

# ---------------------------------------------------------------- least-cost routes (Tobler hiking time)
def route(fr, ext, z, water, res_m, pts, cell_m=220):
    k = max(1, round(cell_m / res_m))
    ny, nx = z.shape[0] // k, z.shape[1] // k
    zc = z[:ny * k, :nx * k].reshape(ny, k, nx, k).mean((1, 3))
    wc = water[:ny * k, :nx * k].reshape(ny, k, nx, k).mean((1, 3)) > .3
    d = res_m * k / 1000
    x0, _, _, y1 = ext
    def cell(p):
        x, y = fr.km(p[1], p[0])
        return int((y1 - y) / d), int((x - x0) / d)
    out = []
    for a, b in zip(pts, pts[1:]):
        s, t = cell(a), cell(b)
        dist = {s: 0.0}; prev = {}; q = [(0.0, s)]
        while q:
            c0, u = heapq.heappop(q)
            if u == t: break
            if c0 > dist[u]: continue
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    v = (u[0] + dr, u[1] + dc)
                    if (dr or dc) and 0 <= v[0] < ny and 0 <= v[1] < nx and not wc[v]:
                        h = d * math.hypot(dr, dc)
                        slope = (zc[v] - zc[u]) / (h * 1000)
                        c1 = c0 + h / (6 * math.exp(-3.5 * abs(slope + .05)))
                        if c1 < dist.get(v, 1e18):
                            dist[v] = c1; prev[v] = u; heapq.heappush(q, (c1, v))
        path, u = [], t
        while u != s: path.append(u); u = prev[u]
        path = path[::-1]
        xy = [(x0 + (c + .5) * d, y1 - (r + .5) * d) for r, c in path]
        xy = [fr.km(a[1], a[0])] + xy[1:-1] + [fr.km(b[1], b[0])]
        xy = np.array(xy)
        if len(xy) > 6:  # hand-paced line: smooth the cell staircase, keep the ends
            sm = np.array([np.convolve(np.pad(xy[:, i], 4, mode="edge"), np.ones(9) / 9, "valid") for i in (0, 1)]).T
            sm[0], sm[-1] = xy[0], xy[-1]
            xy = sm
        out.append(xy)
    return out

# ---------------------------------------------------------------- drawing helpers
_fc = {}
def font(size, w=600, italic=False, serif=False):
    key = (size, w, italic, serif)
    if key not in _fc:
        f = ImageFont.truetype(str(FONTS / ("CormorantGaramond.ttf" if serif else "Inter-Italic.ttf" if italic else "Inter.ttf")), size)
        vals = []
        for ax in f.get_variation_axes():
            n = ax["name"].lower() if isinstance(ax["name"], str) else ax["name"].decode().lower()
            vals.append(w if "weight" in n else min(max(size, ax["minimum"]), ax["maximum"]) if "optical" in n else ax["default"])
        f.set_variation_by_axes(vals)
        _fc[key] = f
    return _fc[key]

def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)

def text(d, xy, s, f, a, fill=INK, anchor="lm", halo=3):
    if a <= 0.01: return
    d.text(xy, s, font=f, fill=fill + (int(255 * a),), anchor=anchor,
           stroke_width=halo, stroke_fill=PAPER + (int(190 * a),))

def spaced(s): return "\u2009".join(s)

def polyline_part(pts, f):
    """First fraction f (by length) of a polyline; returns points and the tip."""
    seg = np.hypot(*np.diff(pts, axis=0).T)
    cum = np.concatenate([[0], np.cumsum(seg)])
    L = cum[-1] * f
    i = int(np.searchsorted(cum, L, side="right"))
    if i >= len(pts): return pts, pts[-1]
    t = (L - cum[i - 1]) / max(seg[i - 1], 1e-9)
    tip = pts[i - 1] + (pts[i] - pts[i - 1]) * t
    return np.vstack([pts[:i], tip]), tip

def dashed(d, pts, fill, width, on=14, off=10):
    seg = np.hypot(*np.diff(pts, axis=0).T)
    cum = np.concatenate([[0], np.cumsum(seg)])
    s = 0.0
    while s < cum[-1]:
        e = min(s + on, cum[-1])
        a, _ = polyline_part(pts, e / cum[-1]); b0 = np.searchsorted(cum, s)
        part = [tuple(polyline_part(pts, s / cum[-1])[1])] + [tuple(p) for p in pts[b0:len(a) - 1]] + [tuple(a[-1])]
        d.line(part, fill=fill, width=width, joint="curve")
        s += on + off

def glow_sprite(r=60):
    g = np.linspace(-1, 1, 2 * r)
    a = np.exp(-(g[None] ** 2 + g[:, None] ** 2) * 4.5)
    im = np.zeros((2 * r, 2 * r, 4), np.uint8); im[..., :3] = RED; im[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(im)
GLOW = None

# ---------------------------------------------------------------- map specs
PL = {p["id"].split("/")[1]: p for p in json.load(open(ROOT / "atlas" / "places.json", encoding="utf-8-sig"))}
def P(pid): return (PL[pid]["lat"], PL[pid]["lon"])
# Unidentified districts of 1 Sam 9:4-5 (our reconstruction; see maps/README.md)
SHALISHA = (32.16, 35.045)   # around Kafr Thulth (Baal-shalishah, 2 Kgs 4:42)
SHALIM = (31.955, 35.30)     # toward Ophrah / "the land of Shual" (13:17), a common proposal
MT_EPHRAIM = (32.08, 35.25)
WEST_SLOPES = (31.99, 35.07)  # unlabelled turning point: back south along the western slopes
BENJAMITES = (31.885, 35.285)

# place labels: (key, KJV name, side, t_in, extra)
MAPS = {
    "01_land_1050bc": dict(
        title="THE LAND", sub="about 1050 BC", dur=15,
        cam=[(0, 34.66, 31.63, 140), (15, 35.16, 31.74, 178)],
        places=[("gaza", "Gaza", "r", 0.8, "city"), ("ashkelon", "Ashkelon", "r", 1.1, "city"),
                ("ashdod", "Ashdod", "r", 1.4, "city"), ("ekron", "Ekron", "r", 1.7, "city"),
                ("gath", "Gath", "r", 2.0, "city"), ("shiloh", "Shiloh", "r", 6.5, "")],
        regions=[("PHILISTINES", (31.52, 34.66), 2.6, 1), ("ISRAEL", (32.00, 35.08), 5.5, 1),
                 ("AMMON", (31.98, 35.93), 9.0, 1), ("MOAB", (31.42, 35.74), 9.6, 1),
                 ("THE GREAT SEA", (31.95, 34.35), 1.0, 2), ("SALT SEA", (31.50, 35.48), 8.0, 2)],
        villages=(3.0, 7.5), egypt=10.5,
        key=[("gaza", 1, 3), ("ekron", 1, 3)],
    ),
    "02_ark_journey": dict(
        title="THE ARK", sub="1 Samuel 4\u20137", dur=15,
        cam=[(0, 35.08, 32.02, 100), (3.4, 35.02, 31.98, 104), (6.2, 34.80, 31.86, 108),
             (10.5, 34.86, 31.78, 102), (15, 34.98, 31.80, 96)],
        places=[("shiloh", "Shiloh", "r", 0.4, ""), ("ebenezer", "Ebenezer", "t", 1.0, "battle"),
                ("aphek", "Aphek", "l", 1.2, "battle"), ("ashdod", "Ashdod", "l", 5.6, "city"),
                ("gath", "Gath", "l", 7.9, "city"), ("ekron", "Ekron", "l", 9.4, "city"),
                ("beth-shemesh", "Beth-shemesh", "b", 11.4, ""), ("kiriath-jearim", "Kirjath-jearim", "r", 13.5, "")],
        regions=[("THE GREAT SEA", (31.92, 34.52), 0.5, 2)],
        routes=[(["shiloh", "ebenezer"], 1.6, 3.3, "faint"), (["aphek", "ashdod"], 3.6, 5.8, ""),
                (["ashdod", "gath"], 6.0, 8.1, ""), (["gath", "ekron"], 8.2, 9.6, ""),
                (["ekron", "beth-shemesh"], 9.8, 11.6, ""), (["beth-shemesh", "kiriath-jearim"], 11.8, 13.7, "")],
        key=[("aphek", 1, 4), ("ashdod", 5.5, 7), ("gath", 7.8, 9), ("ekron", 9.3, 10.5),
             ("beth-shemesh", 11, 12), ("kiriath-jearim", 13.4, 15)],
    ),
    "03_samuel_circuit": dict(
        title="SAMUEL\u2019S CIRCUIT", sub="1 Samuel 7:16\u201317", dur=13,
        cam=[(0, 35.34, 31.885, 96), (13, 35.34, 31.885, 80)],
        places=[("ramah", "Ramah", "r", 0.4, "home"), ("bethel", "Bethel", "l", 1.6, ""),
                ("gilgal", "Gilgal", "r", 3.2, ""), ("mizpah", "Mizpeh", "l", 5.0, "")],
        regions=[("SALT SEA", (31.70, 35.50), 0.5, 2)],
        routes=[(["ramah", "bethel", "gilgal", "mizpah", "ramah"], 1.0, 6.8, "loop")],
        key=[("ramah", 0, 13), ("gilgal", 3, 13), ("mizpah", 5, 13)],
    ),
    "04_beersheba": dict(
        title="BEERSHEBA", sub="1 Samuel 8:2", dur=10,
        cam=[(0, 35.17, 31.80, 120), (2.0, 35.17, 31.78, 120), (8.0, 34.92, 31.33, 112), (10, 34.91, 31.31, 110)],
        places=[("ramah", "Ramah", "r", 0.3, ""), ("hebron", "Hebron", "r", 4.2, "faint"),
                ("beersheba", "Beersheba", "r", 7.0, "emph")],
        regions=[("SALT SEA", (31.50, 35.47), 3.0, 2), ("THE SOUTH", (31.12, 34.95), 8.0, 1)],
        routes=[(["ramah", "hebron", "beersheba"], 1.6, 7.6, "faint")],
        key=[("ramah", 0, 2), ("beersheba", 7, 10)],
    ),
    "05_saul_search": dict(
        title="THE LOST ASSES", sub="1 Samuel 9:4\u20135", dur=15,
        cam=[(0, 35.17, 31.99, 100), (15, 35.17, 31.99, 88)],
        places=[("gibeah", "Gibeah", "l", 0.4, "")],
        unknown=[("Shalisha", SHALISHA, 4.4, "l", 5), ("Shalim", SHALIM, 8.6, "r", 4), ("Zuph", P("zuph"), 12.6, "r", 2.5)],
        regions=[("MOUNT EPHRAIM", (32.11, 35.36), 2.4, 1), ("BENJAMIN", (31.87, 35.37), 10.6, 1)],
        routes=[(["gibeah", MT_EPHRAIM, SHALISHA, WEST_SLOPES, SHALIM, BENJAMITES, P("zuph")], 1.0, 12.8, "dashed")],
        caption=("Shalisha, Shalim and Zuph: places unidentified", "this loop is our reconstruction"),
        key=[("gibeah", 0, 2), (SHALISHA, 4.5, 7), (SHALIM, 8, 10), (P("zuph"), 12.5, 15)],
    ),
}

# ---------------------------------------------------------------- render
def cam_at(cam, t):
    for (t0, *a), (t1, *b) in zip(cam, cam[1:]):
        if t <= t1:
            u = ease((t - t0) / (t1 - t0))
            return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * u)
    return tuple(cam[-1][1:])

def latlon(p): return P(p) if isinstance(p, str) else p

def conf(pid):
    s = PL[pid]["score"]
    return "solid" if s >= 800 else "hollow" if s >= 500 else "query"

def villages(fr, ext, z, res_m):
    """Schematic Iron I hill-country villages: ridge-top highs, denser in Ephraim than Judah (Finkelstein 1988)."""
    k = max(1, int(1500 / res_m))
    zc = z[::k, ::k]
    rng = np.random.default_rng(7)
    out = []
    x0, _, _, y1 = ext
    for i in range(1, zc.shape[0] - 1):
        for j in range(1, zc.shape[1] - 1):
            v = zc[i, j]
            if v < 480 or v < zc[i - 1:i + 2, j - 1:j + 2].max(): continue
            x, y = x0 + (j * k + .5) * res_m / 1000, y1 - (i * k + .5) * res_m / 1000
            lon, lat = fr.ll(x, y)
            if not (34.95 < lon < 35.36 and 31.40 < lat < 32.45): continue
            if rng.random() < 0.45 + 0.4 * min(max((lat - 31.6) / 0.6, 0), 1):
                out.append((x + rng.normal(0, .4), y + rng.normal(0, .4), rng.random()))
    return out

def render(name, poster_only=False):
    m = MAPS[name]
    lons = [c[1] for c in m["cam"]]; lats = [c[2] for c in m["cam"]]
    fr = Frame(sum(lons) / len(lons), sum(lats) / len(lats))
    xs, ys = [], []
    for _, lo, la, wk in m["cam"]:
        x, y = fr.km(lo, la); hk = wk * H / W
        xs += [x - wk / 2, x + wk / 2]; ys += [y - hk / 2, y + hk / 2]
    pad = 4
    ext = (min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad)
    res_m = max(min(c[3] for c in m["cam"]) * 1000 / W, (ext[1] - ext[0]) * 1000 / 5200)
    print(f"[{name}] base {ext[1]-ext[0]:.0f}x{ext[3]-ext[2]:.0f} km at {res_m:.0f} m/px", flush=True)
    base, z, water, _ = build_base(fr, ext, res_m)
    routes = []
    for pts, t0, t1, style in m.get("routes", []):
        legs = route(fr, ext, z, water, res_m, [latlon(p) for p in pts])
        routes.append((np.vstack(legs), t0, t1, style))
    vill = villages(fr, ext, z, res_m) if "villages" in m else []
    global GLOW
    GLOW = GLOW or glow_sprite()
    # 9:16 check: key points inside the centre third while they matter
    bad = []
    for p, t0, t1 in m["key"]:
        for t in np.arange(t0, t1 + 1e-6, .5):
            cx, cy, wk = cam_at(m["cam"], t); s = W / wk
            x = (fr.km(*latlon(p)[::-1])[0] - fr.km(cx, cy)[0]) * s + W / 2
            if not W / 3 - 4 <= x <= 2 * W / 3 + 4: bad.append((p if isinstance(p, str) else "pt", round(t, 1), int(x)))
    print(f"[{name}] 9:16 centre-third check: {'OK' if not bad else bad[:6]}", flush=True)

    frames = RENDERS / "_frames" / name
    if frames.exists(): shutil.rmtree(frames)
    frames.mkdir(parents=True)
    n = int(m["dur"] * FPS)
    poster_t = m["dur"] - 0.6
    todo = [int(poster_t * FPS)] if poster_only else range(n)
    for f in todo:
        img = draw(m, fr, ext, res_m, base, routes, vill, f / FPS)
        if poster_only or f == int(poster_t * FPS):
            img.save(ROOT / "maps" / "posters" / f"{name}.jpg", quality=88)
            v = img.crop((W // 2 - 304, 0, W // 2 + 304, H))
            v.save(ROOT / "maps" / "posters" / f"{name}_9x16.jpg", quality=85)
        if not poster_only:
            img.save(frames / f"{f:04d}.jpg", quality=93)
    if poster_only: return
    out = RENDERS / f"ep01_map_{name}.mp4"
    subprocess.run([str(BLENDER), "-b", "--factory-startup", "--python", str(ROOT / "maps" / "encode.py"), "--",
                    str(frames), str(out), str(FPS)], check=True, capture_output=True)
    shutil.rmtree(frames)
    print(f"[{name}] {out} {out.stat().st_size / 1e6:.1f} MB", flush=True)

def draw(m, fr, ext, res_m, base, routes, vill, t):
    cx, cy, wk = cam_at(m["cam"], t)
    s = W / wk  # px per km
    ccx, ccy = fr.km(cx, cy)
    hk = wk * H / W
    x0, _, _, y1 = ext
    r = res_m / 1000
    box = ((ccx - wk / 2 - x0) / r, (y1 - (ccy + hk / 2)) / r, (ccx + wk / 2 - x0) / r, (y1 - (ccy - hk / 2)) / r)
    img = base.transform((W, H), Image.EXTENT, box, Image.BICUBIC).convert("RGBA")
    def scr(p):
        x, y = fr.km(p[1], p[0]) if not hasattr(p, "shape") else p
        return (x - ccx) * s + W / 2, H / 2 - (y - ccy) * s
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    # villages
    if vill:
        v0, v1 = m["villages"]
        for x, y, ph in vill:
            a = ease((t - v0 - ph * (v1 - v0)) / .8)
            if a > 0:
                X, Y = scr(np.array([x, y]))
                d.ellipse((X - 4, Y - 4, X + 4, Y + 4), fill=PAPER + (int(200 * a),)); d.ellipse((X - 3, Y - 3, X + 3, Y + 3), fill=(60, 48, 36, int(220 * a)))
    # regions
    for label, p, t0, kind in m.get("regions", []):
        a = ease((t - t0) / 1.2) * (.55 if kind == 1 else .6)
        X, Y = scr(p)
        if kind == 1: text(d, (X, Y), spaced(label), font(30, 500), a, anchor="mm", halo=2)
        else: text(d, (X, Y), label, font(26, 450, italic=True), a, fill=(52, 72, 78), anchor="mm", halo=0)
    # routes
    for pts, t0, t1, style in routes:
        f = ease((t - t0) / (t1 - t0)) if style != "loop" else min(max((t - t0) / (t1 - t0), 0), 1)
        if f <= 0: continue
        sp = np.array([scr(p) for p in pts])
        part, tip = polyline_part(sp, f)
        col = RED + (int(255 * (.55 if style == "faint" else .95)),)
        pts_t = [tuple(p) for p in part]
        if len(pts_t) > 1:
            d.line(pts_t, fill=PAPER + (150,), width=9, joint="curve")
            if style == "dashed": dashed(d, part, col, 5)
            else: d.line(pts_t, fill=col, width=5, joint="curve")
        if f < 1: d.ellipse((tip[0] - 6, tip[1] - 6, tip[0] + 6, tip[1] + 6), fill=RED + (255,))
        if style == "loop" and f >= 1:  # the yearly circuit keeps going round
            u = ((t - t1) / 3.2) % 1
            _, tip = polyline_part(sp, u)
            ov.alpha_composite(GLOW.resize((44, 44)), (int(tip[0]) - 22, int(tip[1]) - 22))
            d.ellipse((tip[0] - 6, tip[1] - 6, tip[0] + 6, tip[1] + 6), fill=RED + (255,))
    # unidentified districts: dashed rings
    for label, p, t0, side, rad in m.get("unknown", []):
        a = ease((t - t0) / .8)
        if a <= 0: continue
        X, Y = scr(p); R = rad * s
        for k in range(0, 360, 20):
            d.arc((X - R, Y - R, X + R, Y + R), k, k + 11, fill=INK + (int(150 * a),), width=2)
        ox = R + 10 if side == "r" else -R - 10
        text(d, (X + ox, Y), label + " ?", font(30, 600), a, anchor="lm" if side == "r" else "rm")
        text(d, (X + ox, Y + 26), "location unknown", font(19, 450, italic=True), a * .85, anchor="lm" if side == "r" else "rm")
    # places
    for pid, label, side, t0, extra in m.get("places", []):
        a = ease((t - t0) / .7)
        if a <= 0: continue
        X, Y = scr(P(pid))
        if extra == "city":
            g = .55 + .25 * math.sin(t * 2.2 + t0 * 3)
            sp = GLOW.copy(); sp.putalpha(sp.getchannel("A").point(lambda v: int(v * g * a)))
            ov.alpha_composite(sp, (int(X) - 60, int(Y) - 60))
        c = conf(pid); rr = 8 if extra == "emph" else 6.5
        if c == "solid":
            d.ellipse((X - rr - 2, Y - rr - 2, X + rr + 2, Y + rr + 2), fill=PAPER + (int(230 * a),))
            d.ellipse((X - rr, Y - rr, X + rr, Y + rr), fill=INK + (int(255 * a),))
        else:
            d.ellipse((X - rr, Y - rr, X + rr, Y + rr), fill=PAPER + (int(200 * a),), outline=INK + (int(255 * a),), width=3)
        name = label + (" ?" if c == "query" else "")
        sz = 36 if extra == "emph" else 30 if extra != "faint" else 26
        aa = a * (.7 if extra == "faint" else 1)
        dx, dy, anc = {"r": (16, 0, "l"), "l": (-16, 0, "r"), "t": (0, -40, "m"), "b": (0, 30, "m")}[side]
        text(d, (X + dx, Y + dy), name, font(sz, 600), aa, anchor=anc + "m")
        text(d, (X + dx, Y + dy + sz * .85), PL[pid]["site"], font(19, 450, italic=True), aa * .85, anchor=anc + "m")
    # Egypt, off-map to the south-west
    if "egypt" in m:
        a = ease((t - m["egypt"]) / 1.2)
        if a > 0:
            X, Y = scr((31.22, 34.40))
            d.line((X, Y, X - 70, Y + 70), fill=INK + (int(200 * a),), width=4)
            d.polygon([(X - 86, Y + 86), (X - 58, Y + 76), (X - 76, Y + 58)], fill=INK + (int(200 * a),))
            text(d, (X + 6, Y - 8), spaced("EGYPT"), font(28, 500), a * .8, anchor="ld")
            text(d, (X + 6, Y + 22), "off map, south-west", font(19, 450, italic=True), a * .8, anchor="ld")
    # chrome: title, date, scale, north, credit, caption
    ca = ease(t / .8)
    text(d, (60, 62), spaced(m["title"]), font(30, 600), ca, anchor="lm")
    text(d, (60, 98), m["sub"], font(22, 450, italic=True), ca * .85, anchor="lm")
    text(d, (W - 60, 62), "c. 1050 BC", font(26, 500), ca, anchor="rm")
    L = next(v for v in (2, 5, 10, 20, 25, 50, 100) if v * s >= 110)
    bx, by = W - 60 - L * s, H - 70
    d.rectangle((bx - 2, by - 5, bx + L * s + 2, by + 5), fill=PAPER + (int(170 * ca),))
    d.rectangle((bx, by - 3, bx + L * s, by + 3), fill=INK + (int(230 * ca),))
    d.rectangle((bx + L * s / 2, by - 1, bx + L * s - 2, by + 1), fill=PAPER + (int(230 * ca),))
    text(d, (W - 60, by - 22), f"{L} km", font(20, 500), ca, anchor="rm")
    nx, ny = bx - 50, by
    d.polygon([(nx, ny - 26), (nx - 9, ny + 4), (nx, ny - 3), (nx + 9, ny + 4)], fill=INK + (int(230 * ca),))
    text(d, (nx, ny - 40), "N", font(20, 600), ca, anchor="mm")
    text(d, (60, H - 40), "Terrain: Copernicus DEM \u00a9 DLR e.V. 2010\u20132014, \u00a9 Airbus DS 2014\u20132018, provided under COPERNICUS by the EU and ESA",
         font(14, 450), ca * .7, anchor="lm", halo=2)
    if "caption" in m:
        a = ease((t - 1.5) / 1.0)
        for i, line in enumerate(m["caption"]):
            text(d, (W / 2, 58 + 32 * i), line, font(24, 500, italic=True), a, anchor="mm")
    img.alpha_composite(ov)
    return img.convert("RGB")

if __name__ == "__main__":
    names = [a for a in sys.argv[1:] if not a.startswith("--")] or list(MAPS)
    (ROOT / "maps" / "posters").mkdir(exist_ok=True)
    for nme in names:
        render(nme, poster_only="--poster" in sys.argv)
