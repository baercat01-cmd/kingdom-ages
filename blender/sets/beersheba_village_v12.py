"""Beersheba v12: the whole Stratum VIII village around the v11 hearing set, on the real ground (Cody, 2026-12-20).

Plan of record: bible/sets/beersheba-open-place.md, "The whole village (v12)". The hearing set (v11) is not moved or
changed; everything new keeps 9.5 m off the bench and out of every 01- camera-to-head line (checked below).
Coordinates here are compass metres from the bench: x east, n north (Blender +Y = north, as the v11 sun at 158 deg).
Terrain: blender/terrain/beersheba_dem.npy (tools/terrain/beersheba_dem.py), flat under the set, blended to the DEM.

  blender -b blender/sets/beersheba_hearing_v11.blend --python blender/sets/beersheba_village_v12.py -- --previews
Writes beersheba_village_v12.blend next to this script (refuses to overwrite) and Workbench previews (GPU rule).
"""
import bpy, json, math, os, random, sys
from pathlib import Path
import numpy as np
from mathutils import Vector

here = Path(__file__).resolve()
sys.path.insert(0, str(here.parent)); sys.dont_write_bytecode = True
import _common as c

assert Path(bpy.data.filepath).stem == "beersheba_hearing_v11", "open beersheba_hearing_v11.blend"
out = here.with_name("beersheba_village_v12.blend")
assert not out.exists(), "version the study before rebuilding"
sc = bpy.context.scene
rnd = random.Random(12)
c.PALETTE.update({"track": (0.70, 0.62, 0.50), "flock": (0.64, 0.57, 0.45), "barley": (0.66, 0.58, 0.30),
                  "stubble": (0.74, 0.66, 0.46), "ash": (0.38, 0.36, 0.34), "steppe": (0.55, 0.45, 0.33)})
COLL = c.collection("v12 • the whole village (Stratum VIII)")
c.use(COLL)
NEW = []

# ------------------------------------------------------------------ ground: real DEM, flat under the hearing set
meta = json.loads((here.parents[1] / "terrain" / "beersheba_dem.json").read_text())
dem = np.load(here.parents[1] / "terrain" / "beersheba_dem.npy")
DX, DN, S = meta["px_east_m"], meta["px_north_m"], dem.shape[0]
TELL_E, TELL_N = 40.0, 40.0  # the bench sits on the tell's SE slope: tell top ~57 m to the north-west


def dem_at(x, n):
    fx, fy = (x - TELL_E) / DX + S // 2, (TELL_N - n) / DN + S // 2  # rows run north -> south
    fx, fy = min(max(fx, 0), S - 1.001), min(max(fy, 0), S - 1.001)
    i, j = int(fy), int(fx); u, v = fy - i, fx - j
    return float((dem[i, j] * (1 - u) + dem[i + 1, j] * u) * (1 - v) + (dem[i, j + 1] * (1 - u) + dem[i + 1, j + 1] * u) * v)


Z0 = dem_at(0, 0)


def H(x, n):
    """Ground height: 0 under the set (r < 70 m), easing to the real DEM by 260 m."""
    r = math.hypot(x, n)
    t = min(max((r - 70) / 190, 0), 1)
    t = t * t * (3 - 2 * t)
    return t * (dem_at(x, n) - Z0) - 0.06 * (1 - t)  # just under the v11 loess plane


def G(x, n):
    """Placement height: on top of the v11 loess plane (120 m square, top at z=0) where it lies, else the ground."""
    return 0.0 if abs(x) < 60 and abs(n) < 60 else H(x, n)


def put(ob):
    NEW.append(ob); return ob


ground = put(c.heightfield("Ground • DEM", -2600, 2600, -2600, 2600, 260, 260, lambda x, y: H(x, -y), "steppe"))

# ------------------------------------------------------------------ helpers in compass coords
def at(x, n, rot_deg, name):
    """A rotated local frame (an empty) standing on the ground; c.* calls then build in its local coords."""
    e = bpy.data.objects.new(name, None); COLL.objects.link(e)
    e.location = (x, n, G(x, n)); e.rotation_euler = (0, 0, math.radians(rot_deg))
    c.ROOT = e; NEW.append(e); return e


def done():
    c.ROOT = None


def ribbon(name, pts, width, m, lift=0.04, step=4.0):
    """A worn strip following the ground along a polyline (compass coords)."""
    import bmesh
    dense = []
    for (x0, n0), (x1, n1) in zip(pts, pts[1:]):
        k = max(1, int(math.hypot(x1 - x0, n1 - n0) / step))
        dense += [(x0 + (x1 - x0) * i / k, n0 + (n1 - n0) * i / k) for i in range(k)]
    dense.append(pts[-1])
    bm = bmesh.new(); rows = []
    for i, (x, n) in enumerate(dense):
        a, b = dense[max(i - 1, 0)], dense[min(i + 1, len(dense) - 1)]
        tx, tn = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, tn) or 1
        w = width * (0.8 + 0.4 * rnd.random()) / 2
        px, pn = -tn / L * w, tx / L * w
        rows.append([bm.verts.new((x + s * px, n + s * pn, G(x + s * px, n + s * pn) + lift)) for s in (-1, 1)])
    for r0, r1 in zip(rows, rows[1:]):
        bm.faces.new((r0[0], r0[1], r1[1], r1[0]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(c.mat(m))
    ob = bpy.data.objects.new(name, me); COLL.objects.link(ob); return put(ob)


def house(tag, x, n, rot, w, d, door="front", h=2.3):
    """One mudbrick room on a fieldstone socle, flat beam-brush-clay roof (kit/pillared-house, Stratum VIII)."""
    at(x, n, rot, tag)
    t = 0.45
    for side, args in {"front": (-w / 2, w / 2, d / 2 - t, d / 2, "x"), "back": (-w / 2, w / 2, -d / 2, -d / 2 + t, "x"),
                       "l": (-d / 2, d / 2, -w / 2, -w / 2 + t, "y"), "r": (-d / 2, d / 2, w / 2 - t, w / 2, "y")}.items():
        r0, r1, t0, t1, ax = args
        op = [(-0.45, 0.45)] if side == door else []
        c.wall(f"{tag} {side} socle", r0, r1, t0, t1, 0, 0.45, ax, "fieldstone")
        c.wall(f"{tag} {side} brick", r0, r1, t0, t1, 0.45, h, ax, "mud_plaster",
               openings=[(a, b, 0.45, 1.8) for a, b in op])
    c.box(f"{tag} roof", -w / 2 - 0.2, w / 2 + 0.2, -d / 2 - 0.2, d / 2 + 0.2, h, h + 0.25, "clay_roof")
    done()


def yard(tag, x, n, rot, w, d, gap=2.5):
    """A low fieldstone yard wall (house-front court shared by a family), open on the front."""
    at(x, n, rot, tag)
    for nm, (r0, r1, t0, t1, ax) in {"b": (-w / 2, w / 2, -d / 2, -d / 2 + 0.5, "x"), "l": (-d / 2, d / 2, -w / 2, -w / 2 + 0.5, "y"),
                                    "r": (-d / 2, d / 2, w / 2 - 0.5, w / 2, "y")}.items():
        c.wall(f"{tag} {nm}", r0, r1, t0, t1, 0, 1.0, ax, "fieldstone")
    for s in (-1, 1):
        c.box(f"{tag} f{s}", s * gap / 2, s * w / 2, d / 2 - 0.5, d / 2, 0, 1.0, "fieldstone")
    done()


def oven(tag, x, n):
    at(x, n, 0, tag); c.cyl(f"{tag} tabun", 0, 0, 0, 0.8, 0.6, "mud_plaster_fresh", r_top=0.25); done()


def heap(tag, x, n, r, m, sz=0.35):
    at(x, n, 0, tag); c.sphere(tag, 0, 0, 0, r, m, scale=(1, 1, sz)); done()


def fold(tag, x, n, r, gap_deg=30):
    at(x, n, 0, tag)
    k = int(2 * math.pi * r / 0.9)
    for i in range(k):
        a = 360 * i / k
        if a < gap_deg:
            continue
        c.sphere(f"{tag} s{i}", r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), 0.35, 0.5, "fieldstone",
                 scale=(1, 1, 0.9))
    done()


def disc(tag, x, n, r, m, lift=0.03):
    at(x, n, 0, tag); c.cyl(tag, 0, 0, lift - 0.03, 0.03, r, m, segs=32); done()


def people(tag, pts, H_=1.65, col="avg"):
    for i, (x, n, face) in enumerate(pts):
        at(x, n, 0, f"{tag}{i} spot"); c.mannequin(f"{tag}{i}", H_ * (0.85 + 0.2 * rnd.random()), 0, 0, face, col); done()


# ------------------------------------------------------------------ households: ~20 in family clusters (plan of record)
# The two v11 rooms become rooms beside family yards (Codex review 2026-12-20): each gains a yard wall and a second room.
yard("W family yard", -10.0, 12.0, 180, 8, 5); house("W family room 2", -11.5, 6.0, 90, 4.2, 3.4)
yard("E family yard", 12.5, -7.5, 90, 7, 6); house("E family room 2", 7.0, -13.2, 0, 4.4, 3.2)
# The courtyard house (Herzog Str. VIII: ~13.7 x 7.7 m, big front court, one transverse rear room)
house("Courtyard house rear room", 22.4, 17.7, 8, 13.7, 3.2)
yard("Courtyard house court", 21.7, 12.6, 8, 13.7, 4.6, gap=2.0)
# Grown, not planned: the old core (pits, the courtyard house, the open place) sits highest; families built on down the
# south-east slope toward the wadi and the fields, adding rooms onto rooms (chains sharing walls), so groups are uneven
# in size and spacing, thicker to the south and east, thin on the windy north-west where the older pit dwellings are.
CLUSTERS = [  # (name, x, n, rot, rooms as (dx, dn, w, d)): rooms in a chain share walls
    ("Family N", -3, 46, 6, [(0, 0, 5.0, 3.6), (4.9, 0.2, 4.4, 3.4)]),
    ("Family NW", -30, 31, -14, [(0, 0, 5, 3.6), (5.0, 0.3, 4.2, 3.4), (-0.6, 3.5, 4.5, 3.2)]),
    ("Family W", -45, -3, 22, [(0, 0, 4.8, 3.4)]),
    ("Family SW", -20, -38, 30, [(0, 0, 4.6, 3.4), (4.6, 0.4, 4.0, 3.2), (9.0, 0.9, 4.4, 3.4)]),
    ("Family S", 6, -57, -8, [(0, 0, 5.2, 3.6), (5.2, 0, 4.4, 3.4), (5.4, -3.4, 4.6, 3.2), (10, 0.3, 4.0, 3.2)]),
    ("Family SE", 33, -43, -28, [(0, 0, 4.6, 3.4), (4.6, -0.5, 4.2, 3.2), (0.4, 3.4, 4.4, 3.0)]),
    ("Family SE2", 53, -27, -40, [(0, 0, 4.8, 3.4), (4.7, 0.2, 4.0, 3.2)]),
    ("Family E", 39, -9, -4, [(0, 0, 5.2, 3.6), (5.2, -0.3, 4.4, 3.4)]),
    ("Family NE", 50, 36, -18, [(0, 0, 4.8, 3.4)]),
    ("Family far S", -6, -88, 12, [(0, 0, 4.6, 3.4), (4.5, 0.6, 4.2, 3.2)]),
]
for name, x, n, rot, rooms in CLUSTERS:
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for i, (dx, dn, w, d) in enumerate(rooms):
        house(f"{name} room {i}", x + dx * ca - dn * sa, n + dx * sa + dn * ca, rot + rnd.uniform(-3, 3), w, d)
    yw = 6 + 4.5 * min(len(rooms), 3)
    yard(f"{name} yard", x + (yw / 2 - 3) * ca + 4.6 * sa, n + (yw / 2 - 3) * sa - 4.6 * ca, rot, yw, 6)
    oven(f"{name} oven", x + 1.5 * ca + 4.0 * sa, n + 1.5 * sa - 4.0 * ca)
    heap(f"{name} dung-cakes", x - 3.5 * ca - 1 * sa, n - 3.5 * sa + 1 * ca, 0.8, "dung", 0.9)
# Older pit dwellings still lived in (Str. IX-VIII), roofed with beams and brush, on the windy north-west edge
for i, (x, n) in enumerate([(-60, 38), (-52, 47), (-66, 24)]):
    disc(f"Pit dwelling {i} cut", x, n, 3.2, "charred"); heap(f"Pit dwelling {i} roof", x, n, 3.0, "brush", 0.22)
# Old pits, filled in, among the houses; more silos by the yards
for i, (x, n) in enumerate([(-38, 14), (30, 30), (-10, 31), (20, -28), (-34, -20), (16, 40), (46, -56), (-8, -70)]):
    disc(f"Old pit {i}", x, n, rnd.uniform(2.0, 3.8), "dung")
for i, (x, n) in enumerate([(-24, 22), (-22, 24.5), (31, -3), (33, -5.5), (-27, -30), (12, -48), (14, -50.5), (44, 30)]):
    at(x, n, 0, f"Silo v12 {i}"); c.cyl(f"Silo v12 {i}", 0, 0, 0, 0.14, 0.8, "fieldstone"); c.cyl(f"Silo v12 {i} lid", 0, 0, 0.14, 0.08, 0.55, "limestone"); done()
# Folds next to the families that own the flocks, rubbish heaps downwind (east and south edges), two threshing floors
# on the windy western rise by the road
fold("Fold W", -62, -22, 6); fold("Fold SE", 66, -44, 5.5, 200); fold("Fold NE", 68, 22, 7, 120); fold("Fold S", -22, -62, 5, 60)
for i, (x, n) in enumerate([(80, -10), (60, -70), (28, -84)]):
    heap(f"Rubbish heap {i}", x, n, rnd.uniform(3.5, 5.5), "ash", 0.3)
for i, (x, n) in enumerate([(-92, -16), (-98, 14)]):
    disc(f"Threshing floor {i}", x, n, 6.5, "stubble"); heap(f"Threshing floor {i} sheaves", x + 5, n + 5, 2.2, "straw", 0.6)


def curvy(pts, wob=3.0, step=8.0):
    """Desire line: subdivide and push sideways a little, smoothly, so no path is ruler-straight."""
    outp = []
    for (x0, n0), (x1, n1) in zip(pts, pts[1:]):
        L_ = math.hypot(x1 - x0, n1 - n0); k = max(1, int(L_ / step)); ph = rnd.uniform(0, 6.3)
        for i in range(k):
            t = i / k; s = math.sin(math.pi * t) * math.sin(ph + 2.2 * t) * wob * min(1, L_ / 40)
            outp.append((x0 + (x1 - x0) * t - (n1 - n0) / L_ * s, n0 + (n1 - n0) * t + (x1 - x0) / L_ * s))
    return outp + [pts[-1]]


# ------------------------------------------------------------------ tracks (no streets): worn earth, braided where flocks pass
ROAD_N = [(-14, -18), (-30, -14), (-46, 4), (-62, 40), (-80, 140), (-90, 400), (-80, 900), (-60, 2400)]
ribbon("Road north (Hebron valley): arrival and leaving", curvy(ROAD_N, 6, 12), 3.5, "track")
ribbon("Road north, older line", curvy([(-30, -14), (-56, 10), (-66, 60), (-82, 150)], 5), 2.0, "flock")
ribbon("Track down to the wells in the wadi", curvy([(8, -20), (4, -40), (10, -64), (-2, -96), (-6, -150), (-18, -230), (-30, -300)], 5), 3.0, "track")
ribbon("Track east to the fields", curvy([(18, -16), (40, -18), (56, -32), (90, -50), (150, -60), (250, -80), (420, -110)], 5), 2.6, "track")
ribbon("Track to the threshing floors", curvy([(-30, -14), (-60, -12), (-92, -10)], 3), 2.2, "track")
for k, off in enumerate((0, 8, -6)):  # flock band: three braided strands from the NE fold, out each morning, back each evening
    ribbon(f"Flock band {k}", curvy([(68 + off * .3, 22 + off), (120, 40 + off), (230, 80 + off * 1.5), (420, 150 + off * 2), (800, 260 + off * 3)], 7, 14),
           9 - 2 * k, "flock", lift=0.035 + 0.003 * k)
ribbon("Flock band south", curvy([(-62, -26), (-80, -90), (-120, -260), (-200, -500)], 8, 14), 10, "flock")
ribbon("Flock band SE", curvy([(66, -48), (90, -120), (130, -240)], 6), 8, "flock")
DESIRE = [  # paths worn between doors, ovens, folds and neighbours, not spokes from the centre
    [(-14, 12), (-22, 22), (-28, 27)], [(-28, 28), (-3, 42)], [(-3, 42), (16, 22)], [(16, 20), (44, 32), (66, 24)],
    [(-30, 28), (-44, 2)], [(-44, -2), (-30, -14)], [(-20, -16), (-18, -34)], [(-14, -36), (4, -52)],
    [(4, -52), (30, -40)], [(30, -40), (50, -26)], [(50, -26), (38, -12)], [(38, -12), (18, -12)],
    [(4, -60), (-4, -84)], [(-18, -40), (-22, -58)], [(34, -46), (64, -46)], [(18, 22), (22, 8)],
]
for i, pts in enumerate(DESIRE):
    ribbon(f"House path {i}", curvy(pts, 2.5, 5), rnd.uniform(1.1, 1.8), "track", lift=0.05)
# ------------------------------------------------------------------ fields: irregular barley strips on the lower ground, south and east
for i in range(14):
    x0, n0 = 120 + 26 * (i % 7) + rnd.uniform(-6, 6), -90 - 70 * (i // 7) + rnd.uniform(-10, 10)
    L, a = rnd.uniform(50, 90), math.radians(rnd.uniform(-25, -5))
    ribbon(f"Barley strip {i}", [(x0, n0), (x0 + L * math.cos(a), n0 + L * math.sin(a))], rnd.uniform(9, 15),
           "barley" if i % 4 else "stubble", lift=0.03, step=6)
# The wadi and its wells: the reason the place exists (Gen 21:25-33, 26:18-33). Dug wells in the wadi bed ~300 m south of the
# open place, each a shaft with a low rough fieldstone rim and a stone trough beside it; NOT the Iron II stone well by the
# later gate. Tamarisks along the bed (Gen 21:33). The DEM's low ground lies south of the tell here.
ribbon("Wadi bed (Nahal Beersheba)", curvy([(420, -350), (250, -320), (100, -300), (-40, -298), (-180, -280), (-420, -250)], 10, 20), 26, "bedrock",
       lift=0.02, step=8)
for i, (x, n) in enumerate([(-28, -296), (-6, -302), (-46, -292)]):
    at(x, n, 0, f"Well {i}")
    c.cyl(f"Well {i} shaft", 0, 0, 0.0, 0.05, 0.75, "water", segs=20)
    for k in range(10):
        q = 2 * math.pi * k / 10
        c.sphere(f"Well {i} rim {k}", 1.05 * math.cos(q), 1.05 * math.sin(q), 0.2, 0.32, "fieldstone", scale=(1, 1, 0.8))
    c.box(f"Well {i} trough", 1.8, 3.4, -0.35, 0.35, 0, 0.45, "limestone")
    done()
for i, (x, n, s_) in enumerate([(-70, -286, 1.1), (20, -312, 1.3), (60, -306, 1.0), (-120, -280, 1.2), (130, -318, 1.1)]):
    at(x, n, 0, f"Wadi tamarisk {i}"); c.cyl(f"Wadi tamarisk {i} trunk", 0, 0, 0, 2.2 * s_, 0.16 * s_, "wood")
    c.sphere(f"Wadi tamarisk {i} crown", 0, 0, 3.2 * s_, 2.4 * s_, "leaf", scale=(1, 1, 0.7)); done()
# outlying farmsteads on rises 1-2.5 km out: the populated valley around Beersheba
for i, (b, r) in enumerate([(20, 1500), (75, 2100), (140, 1800), (230, 1300), (300, 2300)]):
    x, n = r * math.sin(math.radians(b)), r * math.cos(math.radians(b))
    for k in range(3):
        house(f"Farmstead {i} room {k}", x + 6 * k, n + rnd.uniform(-3, 3), rnd.uniform(-20, 20), 5, 3.6)

# ------------------------------------------------------------------ life: who is where at midday on the hearing day (scene 15)
people("Arrival party ", [(-42 + 1.6 * i, 0 - 2.6 * i + rnd.uniform(-0.6, .6), 120) for i in range(6)])  # O15: farmer, 3 elders, 2 neighbours
people("Women with jars ", [(6, -70, 90), (-3, -120, 90), (-14, -200, -90), (-26, -293, 0), (-23, -295, 180), (-8, -298, 60)])
people("Watering the flock ", [(-4, -305, 200), (-44, -296, 90)])
people("Threshers ", [(-92, -16, 0), (-98, -13, 120), (-98, 14, 200)])
people("Shepherd ", [(160, 62, 20), (-110, -200, -110)])
people("At the oven ", [(-29, 26, 90), (35, -47, 180), (9, -61, 30)])
people("Builder on roof ", [(64, -24, 0)], H_=1.6)
people("Children ", [(-4, 36, 30), (-2, 38, 200), (28, -38, 90)], H_=1.1)

# ------------------------------------------------------------------ cameras: P12 aerial, O15 arrival, the village wide, plans
c.ROOT = None
CAMS = bpy.data.collections.new("v12 • cameras"); sc.collection.children.link(CAMS)


def cam(name, eye, target, lens, ortho=None):
    ob = c.camera(name, (eye[0], -eye[1], eye[2]), (target[0], -target[1], target[2]), lens, coll=CAMS, ortho_scale=ortho)
    return ob


cam("P12-aerial-a", (-150, -330, 260), (0, 10, 0), 35)
cam("P12-aerial-b", (-40, -95, 55), (0, 5, 0), 35)
cam("O15-arrival", (-60, 22, 1.7), (-20, -14, 1.4), 32)
cam("V-wide-from-fields", (110, -230, 9), (-5, 5, 3), 35)
cam("O15-establishing", (-170, -170, 28), (0, 0, 2), 32)  # the whole village, then cut in to each scene
cam("Wells-in-the-wadi", (-60, -335, 1.7), (-10, -40, 6), 32)
cam("Plan-village", (0, 0, 600), (0, 0, 0), 50, ortho=260)
cam("Plan-district", (0, 0, 3000), (0, 0, 0), 50, ortho=5200)
for cm in CAMS.objects:
    cm.data.clip_end = 8000


# ------------------------------------------------------------------ checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}"); assert ok, label


bpy.context.view_layer.update()
near, who = min((min(math.hypot(*(o.matrix_world @ Vector(v)).xy) for v in o.bound_box), o.name)
                for o in COLL.all_objects if o.type == "MESH" and o.name != "Ground • DEM")
check("Village keeps clear of the bench", near >= 9.5, f"nearest new object {near:.1f} m ({who})")
heads = [o for o in bpy.data.objects if o.type == "MESH" and (o.name.endswith("_head") or o.name.endswith(" head"))
         and COLL not in o.users_collection]
cams = [o for o in bpy.data.objects if o.type == "CAMERA" and o.name.startswith("01-")]
newnames = {o.name for o in COLL.all_objects}
blocked = 0
for f in (1, 300, 450, 700, 900, 1150, 1300, sc.frame_end):
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
    for cm in cams:
        for hd in heads:
            a = cm.matrix_world.translation
            b = hd.matrix_world @ (sum((Vector(v) for v in hd.bound_box), Vector()) / 8)
            d = b - a
            hit, loc, nn, i, ob, m = sc.ray_cast(dg, a, d.normalized(), distance=d.length)
            blocked += bool(hit and ob.name in newnames)
check("No v12 object between any 01- camera and any head", blocked == 0, f"{len(cams)} cams x {len(heads)} heads x 8 frames")
print(f"COUNT: {sum(len(r) for *_, r in CLUSTERS)} rooms in {len(CLUSTERS)} family groups, + the courtyard house, "
      "+ 2 v11 families (2 rooms each), + 3 pit dwellings; 5 farmsteads out on the rises")
sc.frame_set(1)
sc.name = "Beersheba • v12 • the whole village"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True)
print("saved:", out)

if "--previews" in sys.argv:
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1600, 900, 100
    sh = sc.display.shading
    sh.light = "STUDIO"; sh.color_type = "MATERIAL"; sh.show_shadows = True; sh.show_cavity = True; sh.show_object_outline = False
    sc.render.image_settings.file_format = "JPEG"
    if sc.world is None:
        sc.world = bpy.data.worlds.new("sky")
    sc.world.color = (0.66, 0.70, 0.74)
    sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = 0.75
    for m in sc.timeline_markers:
        m.camera = None
    prev = here.parent.parent / "previews"
    for cm in CAMS.objects:
        sc.camera = cm
        sc.render.filepath = str(prev / f"beersheba_v12_{cm.name}.jpg")
        bpy.ops.render.render(write_still=True)
        assert sc.camera == cm
        print("preview:", sc.render.filepath)
