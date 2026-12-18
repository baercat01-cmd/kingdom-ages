"""Clip Copernicus GLO-30 for the Episode 1 sets, strip modern cuts, export 16-bit heightmaps.

python tools/terrain/dem.py            -> blender/terrain/<area>.png + .json, previews in blender/previews/
python tools/terrain/dem.py --sight    -> prints the sight-line table

Raw tiles live outside OneDrive: C:/Users/baerc/KingsData/dem/
"""
import json, math, sys
from pathlib import Path
import numpy as np
import tifffile
from numpy.lib.stride_tricks import sliding_window_view as swv

ROOT = Path(__file__).resolve().parents[2]
DEM_DIR = Path("C:/Users/baerc/KingsData/dem")
OUT = ROOT / "blender" / "terrain"
PREV = ROOT / "blender" / "previews"
ARC = 1 / 3600  # GLO-30 grid step in degrees (RasterPixelIsPoint)

# Extents from bible/land/benjamin-plateau-and-michmash.md (section 11)
AREAS = {
    "benjamin": dict(s=31.78, n=31.93, w=35.09, e=35.32),
    "michmash": dict(s=31.845, n=31.885, w=35.245, e=35.305),  # Geba-Michmash rims and the gorge east of them
}


def tile(lat, lon):
    name = f"Copernicus_DSM_COG_10_N{int(lat):02d}_00_E{int(lon):03d}_00_DEM"
    z = tifffile.imread(DEM_DIR / f"{name}.tif").astype(np.float32)
    return z, int(lat) + 1, int(lon)  # top-left pixel centre is (lat0+1, lon0)


def clip(a):
    z, lat_top, lon_left = tile(a["s"], a["w"])
    r0, r1 = round((lat_top - a["n"]) / ARC), round((lat_top - a["s"]) / ARC) + 1
    c0, c1 = round((a["w"] - lon_left) / ARC), round((a["e"] - lon_left) / ARC) + 1
    return z[r0:r1, c0:c1].copy()


def filt(z, w, fn):
    p = w // 2
    return fn(swv(np.pad(z, p, mode="edge"), (w, w)), axis=(2, 3))


def opening(z, w):
    return filt(filt(z, w, np.min), w, np.max)


def closing(z, w):
    return filt(filt(z, w, np.max), w, np.min)


def slope_deg(z, dx, dy):
    gy, gx = np.gradient(z, dy, dx)
    return np.degrees(np.arctan(np.hypot(gx, gy)))


OSM = DEM_DIR / "osm_benjamin.json"  # Overpass extract: landuse, quarries, main roads, walls (fetched 2026-12-18)
BUILT = {"residential", "industrial", "commercial", "retail", "military", "garages", "government"}
PITS = {"quarry", "landfill", "construction"}
ROAD_W = {"motorway": 3, "trunk": 3, "primary": 2, "secondary": 2, "motorway_link": 2, "trunk_link": 2}


def osm_masks(a, shape):
    """Rasterise OSM outlines onto the clip grid: (built-up, pits+roads+walls)."""
    from PIL import Image, ImageDraw
    H, W = shape
    px = lambda la, lo: ((lo - a["w"]) / ARC, (a["n"] - la) / ARC)
    built, cut = Image.new("1", (W, H)), Image.new("1", (W, H))
    db, dc = ImageDraw.Draw(built), ImageDraw.Draw(cut)
    for e in json.load(open(OSM, encoding="utf-8"))["elements"]:
        t = e.get("tags", {})
        rings = [e["geometry"]] if e["type"] == "way" else [m["geometry"] for m in e.get("members", []) if m.get("role") == "outer" and "geometry" in m]
        for g in rings:
            xy = [px(p["lat"], p["lon"]) for p in g]
            if len(xy) < 2:
                continue
            lu = t.get("landuse")
            if lu in BUILT and len(xy) > 2:
                db.polygon(xy, fill=1)
            elif (lu in PITS or "aeroway" in t) and len(xy) > 2:
                dc.polygon(xy, fill=1)
            elif t.get("highway") in ROAD_W:
                dc.line(xy, fill=1, width=ROAD_W[t["highway"]])
            elif t.get("barrier") == "wall":
                dc.line(xy, fill=1, width=2)
    return np.array(built, bool), np.array(cut, bool)


def clean(z, dx, dy, a):
    """Turn the GLO-30 surface model into bare ground for 1050 BCE.

    1. Built-up areas (OSM landuse): replace with a 330 m morphological opening, which drops
       to the streets and yards between buildings, then smooth.
    2. Main roads, the barrier wall, quarries, landfills, building sites, the airfield (OSM):
       blank and refill from the surrounding ground.
    3. Leftover building clusters OSM misses (villages are thinly mapped): bumps > 6 m above
       a 150 m opening on gentle ground (< 12 deg) are blanked and refilled. Gorge walls and
       crags are steep, so they are never touched.
    4. Ancient sites (atlas points, 250 m radius) are mounds, so 1-3 would shave them: there
       only single buildings go (90 m opening) and the tell's shape stays.
    ponytail: no building footprints. Upgrade path: burn OSM buildings, or use a DTM product.
    """
    built, cut = osm_masks(a, z.shape)
    built = filt(built.astype(np.uint8), 3, np.max).astype(bool)
    rr, cc = np.mgrid[0:z.shape[0], 0:z.shape[1]]
    tell = np.zeros(z.shape, bool)
    for pid, (la, lo) in places().items():
        if a["s"] <= la <= a["n"] and a["w"] <= lo <= a["e"] and pid not in ("zuph", "jerusalem"):
            tell |= ((rr - (a["n"] - la) / ARC) * dy) ** 2 + ((cc - (lo - a["w"]) / ARC) * dx) ** 2 < 250 ** 2
    z = np.where(built & ~tell, filt(opening(z, 7), 3, np.mean), z)
    z = np.where(built & tell, opening(z, 3), z)
    o = opening(z, 5)
    bumps = ((z - o) > 6) & (slope_deg(filt(o, 9, np.mean), dx, dy) < 12) & ~tell
    holes = filt(cut.astype(np.uint8), 5, np.max).astype(bool) | filt(bumps.astype(np.uint8), 3, np.max).astype(bool)  # road cuts run past the OSM centreline
    mask = built | holes
    ground = np.where(holes, np.nan, z)
    # fill holes: repeated 5x5 nan-mean until filled, then light smooth over the patched cells only
    for _ in range(60):
        if not np.isnan(ground).any():
            break
        win = swv(np.pad(ground, 2, mode="edge"), (5, 5))
        with np.errstate(all="ignore"):
            m = np.nanmean(win, axis=(2, 3))
        ground = np.where(np.isnan(ground), m, ground)
    ground = np.where(mask, filt(ground, 3, np.mean), ground)
    return ground.astype(np.float32), mask


def cellsize(a):
    lat = math.radians((a["s"] + a["n"]) / 2)
    return 111320 * ARC * math.cos(lat), 110574 * ARC


def hillshade(z, dx, dy, az=315, alt=40):
    gy, gx = np.gradient(z, dy, dx)
    sl, asp = np.arctan(np.hypot(gx, gy)), np.arctan2(-gx, gy)
    a, b = math.radians(az), math.radians(alt)
    return np.clip(np.sin(b) * np.cos(sl) + np.cos(b) * np.sin(sl) * np.cos(a - asp), 0, 1)


def places():
    P = json.load(open(ROOT / "atlas" / "places.json", encoding="utf-8-sig"))
    return {p["id"].split("/")[1]: (p["lat"], p["lon"]) for p in P}


def export(name, a):
    from PIL import Image
    dx, dy = cellsize(a)
    raw = clip(a)
    z, mask = clean(raw, dx, dy, a)
    lo, hi = float(np.floor(z.min())), float(np.ceil(z.max()))
    u16 = np.round((z - lo) / (hi - lo) * 65535).astype(np.uint16)
    OUT.mkdir(parents=True, exist_ok=True)
    Image.fromarray(u16).save(OUT / f"{name}.png")
    np.save(DEM_DIR / f"{name}_ground.npy", z)  # full-precision copy for the sight lines, kept off OneDrive
    meta = dict(
        area=name, source="Copernicus GLO-30 DSM tile N31 E035 (ESA, (c) DLR/Airbus, free licence)",
        bounds_deg=a, pixel_centres="first/last pixel centres sit on the bounds",
        size_px=[z.shape[1], z.shape[0]], pixel_deg=ARC, pixel_m=[round(dx, 2), round(dy, 2)],
        extent_m=[round(dx * (z.shape[1] - 1), 1), round(dy * (z.shape[0] - 1), 1)],
        elev_min_m=lo, elev_max_m=hi, png="16-bit grey, 0 = elev_min_m, 65535 = elev_max_m",
        masked_fraction=round(float(mask.mean()), 3),
        masking="OSM built-up areas opened to street level; OSM roads, barrier, quarries refilled; leftover bumps >6 m on gentle ground refilled (tools/terrain/dem.py)",
    )
    (OUT / f"{name}.json").write_text(json.dumps(meta, indent=1))
    return raw, z, mask, meta


def preview(name, a, raw, z, mask, meta):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    dx, dy = cellsize(a)
    ext = [a["w"], a["e"], a["s"], a["n"]]
    fig, ax = plt.subplots(1, 3, figsize=(15, 5.2), dpi=90)
    for k, (t, d) in enumerate((("GLO-30 as downloaded (modern surface)", raw), ("Cleaned ground (heightmap)", z))):
        ax[k].imshow(hillshade(d, dx, dy), cmap="gray", extent=ext)
        ax[k].imshow(d, cmap="terrain", alpha=0.35, extent=ext, vmin=meta["elev_min_m"], vmax=meta["elev_max_m"])
        ax[k].set_title(t, fontsize=10)
    ax[2].imshow(hillshade(z, dx, dy), cmap="gray", extent=ext)
    ax[2].imshow(np.ma.masked_where(~mask, mask), cmap="autumn", alpha=0.6, extent=ext)
    ax[2].set_title(f"Flattened modern features ({meta['masked_fraction']:.0%})", fontsize=10)
    for k in range(3):
        for pid, (la, lo) in places().items():
            if a["s"] < la < a["n"] and a["w"] < lo < a["e"] and pid != "zuph":
                ax[k].plot(lo, la, "o", ms=4, mfc="w", mec="k")
                ax[k].annotate(pid, (lo, la), xytext=(3, 3), textcoords="offset points", fontsize=7)
        ax[k].tick_params(labelsize=7)
    fig.suptitle(f"{name}: {meta['extent_m'][0]/1000:.1f} x {meta['extent_m'][1]/1000:.1f} km, "
                 f"{meta['elev_min_m']:.0f}-{meta['elev_max_m']:.0f} m", fontsize=11)
    fig.tight_layout()
    PREV.mkdir(parents=True, exist_ok=True)
    fig.savefig(PREV / f"heightmap_{name}.png")
    plt.close(fig)


def overview_map():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    z, _, _ = tile(31.5, 35.5)
    sub = z[::4, ::4]
    a = dict(s=31, n=32, w=35, e=36)
    dx, dy = cellsize(a)
    fig, ax = plt.subplots(figsize=(7, 7), dpi=90)
    ax.imshow(hillshade(sub, dx * 4, dy * 4), cmap="gray", extent=[35, 36, 31, 32])
    ax.imshow(sub, cmap="terrain", alpha=0.4, extent=[35, 36, 31, 32], vmin=-430, vmax=1000)
    for n, b in AREAS.items():
        ax.add_patch(plt.Rectangle((b["w"], b["s"]), b["e"] - b["w"], b["n"] - b["s"], fill=False, ec="red", lw=1.5))
        ax.annotate(n, (b["w"], b["n"]), xytext=(0, 3), textcoords="offset points", color="red", fontsize=8)
    for pid in ("jerusalem", "bethlehem", "bethel", "gibeah", "michmash", "jericho", "hebron"):
        if pid in places():
            la, lo = places()[pid]
            ax.plot(lo, la, "o", ms=3, color="k")
            ax.annotate(pid, (lo, la), xytext=(3, -8), textcoords="offset points", fontsize=7)
    ax.set_title("Downloaded: GLO-30 tile N31 E035 (31-32 N, 35-36 E). Red: the clipped sets", fontsize=9)
    fig.tight_layout()
    PREV.mkdir(parents=True, exist_ok=True)
    fig.savefig(PREV / "dem_download_area.png")
    plt.close(fig)


# ---------- sight lines ----------
def sight(z, a, p1, p2, h1=1.7, h2=1.7, step=10.0):
    """Line of sight over the cleaned ground. Returns (visible, worst clearance m, where km, dist km).
    Includes earth curvature + refraction (k=0.13)."""
    dx, dy = cellsize(a)
    lat0, lon0 = a["n"], a["w"]
    def rc(la, lo):
        return (lat0 - la) / ARC, (lo - lon0) / ARC
    def h(r, c):
        r0, c0 = int(np.floor(r)), int(np.floor(c))
        fr, fc = r - r0, c - c0
        q = z[r0:r0 + 2, c0:c0 + 2]
        return (q[0, 0] * (1 - fr) * (1 - fc) + q[0, 1] * (1 - fr) * fc + q[1, 0] * fr * (1 - fc) + q[1, 1] * fr * fc)
    (r1, c1), (r2, c2) = rc(*p1), rc(*p2)
    D = math.hypot((c2 - c1) * dx, (r2 - r1) * dy)
    n = max(int(D / step), 2)
    e1, e2 = h(r1, c1) + h1, h(r2, c2) + h2
    worst, at = 1e9, 0
    for i in range(1, n):
        t = i / n
        d = t * D
        ground = h(r1 + t * (r2 - r1), c1 + t * (c2 - c1)) - d * (D - d) * (1 - 0.13) / (2 * 6371000)
        clear = e1 + t * (e2 - e1) - ground
        if clear < worst:
            worst, at = clear, d
    return worst > 0, round(worst, 1), round(at / 1000, 2), round(D / 1000, 2), round(e1 - h1), round(e2 - h2)


def highest_near(z, a, p, radius_m=250):
    """Snap a site point to the highest ground within radius (a tell's summit, a lookout)."""
    dx, dy = cellsize(a)
    r, c = (a["n"] - p[0]) / ARC, (p[1] - a["w"]) / ARC
    R = int(radius_m / dx) + 1
    r0, c0 = int(round(r)), int(round(c))
    best = (-1e9, p)
    for i in range(-R, R + 1):
        for j in range(-R, R + 1):
            if (i * dy) ** 2 + (j * dx) ** 2 <= radius_m ** 2:
                v = z[r0 + i, c0 + j]
                if v > best[0]:
                    best = (v, (a["n"] - (r0 + i) * ARC, a["w"] + (c0 + j) * ARC))
    return best[1]


def run_sight():
    a = AREAS["benjamin"]
    z = np.load(DEM_DIR / "benjamin_ground.npy")
    P = places()
    snap = {k: highest_near(z, a, P[k]) for k in ("gibeah", "ramah", "geba", "michmash", "mizpah", "gibeon", "nob")}
    pairs = [("gibeah", "ramah", 1.7, 1.7), ("gibeah", "geba", 1.7, 1.7), ("geba", "michmash", 1.7, 1.7),
             ("gibeah", "michmash", 1.7, 1.7), ("gibeah", "michmash", 6.0, 1.7), ("mizpah", "gibeah", 1.7, 1.7),
             ("mizpah", "ramah", 1.7, 1.7), ("nob", "gibeah", 1.7, 1.7)]
    print("from | to | eye m | visible | worst clearance m | at km | dist km | ground from-to m")
    for f, t, h1, h2 in pairs:
        print(f, "|", t, "|", h1, "|", *sight(z, a, snap[f], snap[t], h1, h2), sep=" ")
    # 14:16: how much of the ground around Michmash the Gibeah/Geba watchmen see (600 m radius, eye 1.7 / 6 m, target 1.7 m)
    dx, dy = cellsize(a)
    m = P["michmash"]
    tg = [(m[0] + i * 100 / 110574, m[1] + j * 100 / (111320 * math.cos(math.radians(m[0]))))
          for i in range(-6, 7) for j in range(-6, 7) if i * i + j * j <= 36]
    for f in ("gibeah", "geba"):
        for h1 in (1.7, 6.0):
            v = sum(sight(z, a, snap[f], q, h1, 1.7)[0] for q in tg)
            print(f"{f} eye {h1} m sees {v}/{len(tg)} points of the Michmash camp area ({v / len(tg):.0%})")
    print("snapped:", {k: (round(v[0], 5), round(v[1], 5)) for k, v in snap.items()})


if __name__ == "__main__":
    if "--sight" in sys.argv:
        run_sight()
    else:
        overview_map()
        for name, a in AREAS.items():
            raw, z, mask, meta = export(name, a)
            preview(name, a, raw, z, mask, meta)
            print(name, meta["size_px"], meta["elev_min_m"], meta["elev_max_m"], "masked", meta["masked_fraction"])
