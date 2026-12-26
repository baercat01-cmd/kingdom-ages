"""Mizpah, 1 Sam 7, and the stone between Mizpah and Shen (bible/sets/mizpah-and-the-stone.md).
Episode 1, shots 01-077 to 01-085 (1056 BCE) and 01-163 to 01-166 (Day 2, 1038 BCE).

Run:  blender -b --factory-startup --python blender/sets/mizpah_and_the_stone.py -- [--previews]
Plan coords: north up, x east, y south (page down), metres. Origin = Mizpah's open summit (z 0).
The stone is 1.2 km north at (-4, -1200), on its own ridge patch.
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector, noise

random.seed(7)
C.PALETTE.update(phil=(0.55, 0.50, 0.42), grass=(0.45, 0.47, 0.30), sackcloth=(0.40, 0.34, 0.26),
                 fresh_earth=(0.40, 0.28, 0.18), lichen=(0.55, 0.60, 0.40))
sc = reset("Mizpah_Stone")
set_root("MIZPAH_root", 0)
ground = collection("SET_ground")
village = collection("SET_mizpah_village")
stone_c = collection("SET_the_stone")
m1056 = collection("MIZPAH_1056")
s1056 = collection("STONE_1056_new", hide=True)
s1038 = collection("STONE_1038_day2", hide=True)
cams = collection("CAMERAS")
C.ROOF, C.BEAM_UNDER, C.THRESH, C.SOCLE = 2.5, 1.95, 0.15, 1.2

ALTAR = (-42.0, 0.0)   # at the west brow, so Samuel stands between the crowd and the valley
STONE = (-4.0, -1200.0)
STONE_H, HOLLOW_H = 1.6, 1.20
H_SAM = 1.65
RAMAH_FROM_MIZPAH = (1440.0, 3420.0)  # atlas/places.json: al-Ram is 1.44 km east, 3.42 km south of Tell en-Nasbeh


def zm(x, y):
    """Mizpah hill: flat summit r<45, slopes falling 8 %, steeper (to 14 %) on the west; valley floor at -60."""
    r = math.hypot(x, y)
    if r < 45:
        return 0.0
    west = max(0.0, -x / r)
    return max(-60.0, -(r - 45) * (0.08 + 0.06 * west))


def zs(x, y):
    """The ridge at the stone: crest along the road (x 0) at -12, falling 3 % to each side."""
    return -12.0 - 0.03 * abs(x)


ZS = zs(*STONE)

# ---------------------------------------------------------------- ground
use(ground)
heightfield("Mizpah_hill", -700, 250, -300, 300, 95, 60, zm, "grass")
box("Summit_bedrock", -40, 40, -38, 38, -.05, .01, "bedrock")


def ridge_z(x, y):
    """zs() with the small relief of a grazed limestone ridge: level at the stone and on the road, ledges and hollows off it."""
    d = min(abs(x), math.hypot(x - STONE[0], y - STONE[1])); u = min(1.0, max(0.0, (d - 1.2) / 7)); far = max(0.0, math.hypot(x, y - STONE[1]) - 60)
    n = lambda s, k: noise.noise((x / s, y / s, k))
    return zs(x, y) + u * (0.45 * n(11, 1) + 0.12 * n(2.6, 2)) + min(1.0, far / 260) * (-16 + 26 * n(300, 3) + 9 * n(95, 5))


heightfield("Stone_ridge", -28, 28, -1230, -1170, 140, 150, ridge_z, "grass")
heightfield("Stone_land", -900, 900, -2100, -300, 150, 150, lambda x, y: ridge_z(x, y) - (0.7 if abs(x) < 26 and abs(y - STONE[1]) < 28 else 0.05 if abs(x) < 34 and abs(y - STONE[1]) < 36 else 0.0), "grass")
heightfield("RidgeRoad", -1.5, 1.5, -1300, -1100, 10, 600, lambda x, y: ridge_z(x, y) + 0.05 - 0.09 * (abs(x) / 1.5) ** 3 - 0.03 * math.exp(-((abs(x) - 0.55) / 0.2) ** 2) + 0.02 * noise.noise((x * 1.7, y * 1.7, 9)), "bedrock")

# ---------------------------------------------------------------- Mizpah village (no wall)
use(village)
n = 0
for i in range(14):
    a = math.radians(i * 360 / 14 + random.uniform(-8, 8))
    if 140 < math.degrees(a) % 360 < 220:  # keep the west brow open
        continue
    r = random.uniform(58, 105)
    hx, hy = r * math.cos(a), r * math.sin(a)
    z = zm(hx, hy)
    tag = f"House{n:02d}"
    house_walls(tag, hx - 4, hx + 4, hy - 3.5, hy + 3.5, .6, C.ROOF, door=(hx, .9, 1.7))
    roof_slab(tag, hx - 4, hx + 4, hy - 3.5, hy + 3.5)
    cyl(f"{tag}_silo", hx + 5.5, hy + 2, 0, .15, .6, "fieldstone")
    cyl(f"{tag}_cistern", hx - 5.5, hy + 4, 0, .1, .3, "limestone")
    for ob in bpy.data.objects:
        if ob.name.startswith(tag):
            ob.location.z += z
    n += 1
N_HOUSES = n
box("Altar", ALTAR[0] - .75, ALTAR[0] + .75, ALTAR[1] - .75, ALTAR[1] + .75, 0, .8, "fieldstone")
cyl("Altar_fire", ALTAR[0], ALTAR[1], .8, .4, .5, "charred", r_top=.2)

# ---------------------------------------------------------------- 1056: the assembly and the Philistine line
use(m1056)
mannequin("Samuel_1056", H_SAM, ALTAR[0] + 1.4, .2, 180, "samuel")
sphere("Lamb", ALTAR[0] + 1.0, .5, .9, .18, "fig_mannequin", scale=(1.6, .8, .8))
men = 0
while men < 80:
    x, y = random.uniform(-38, 36), random.uniform(-34, 34)
    if math.hypot(x, y) > 40 or math.hypot(x - ALTAR[0], y) < 3.5:
        continue
    mannequin(f"Israelite{men:02d}", random.uniform(1.5, 1.74), x, y, 180 + random.uniform(-25, 25),
              random.choice(["sackcloth", "avg"]))
    men += 1
mannequin("Ephraim_elder_young", 1.70, ALTAR[0] + 4.0, -1.2, 180, "kish")
LINE_X = -500.0
for i in range(40):
    y = -150 + i * 7.5
    mannequin(f"Philistine{i:02d}", 1.72, LINE_X + random.uniform(-4, 4), y, 0, "phil", z=zm(LINE_X, y))

# ---------------------------------------------------------------- the stone (one object, two states)
use(stone_c)
SX, SY = STONE


def standing_stone():
    """One rough unworked limestone, 0.55 wide, 0.35 thick, 1.6 m above ground; a natural hollow for a thumb on the east face at 1.20 m."""
    V, F, NX, NZ = [], [], 40, 64
    for k in range(NZ + 1):
        u = k / NZ; h = -0.3 + (STONE_H + 0.3) * u; taper = (1.06 - 0.20 * max(0.0, u - 0.25)) * (1 - 0.35 * max(0.0, (u - 0.9) / 0.1) ** 2)
        for j in range(NX):
            a = j / NX * 2 * math.pi; c, t = math.cos(a), math.sin(a); q = (abs(c) ** 5 + abs(t) ** 5) ** (-1 / 5)   # a squared-off slab, not a post
            p = Vector((c * q * 0.175, t * q * 0.275, h)); r = 1 + 0.10 * noise.noise(p * 3.1 + Vector((4, 0, 0))) + 0.035 * noise.noise(p * 11)
            x, y = p.x * taper * r, p.y * taper * r + 0.03 * math.sin(u * 3)
            east = max(0.0, c); d2 = ((-y - 0.05) ** 2 + (h - HOLLOW_H) ** 2)      # sheet y is -Blender y
            if east > 0.3: x += (0.175 - x) * math.exp(-d2 / 0.02) - 0.022 * math.exp(-d2 / 0.0009)
            V.append((x, y, h - 0.05 * max(0.0, (u - 0.93) / 0.07) * (1 + noise.noise((a, 0, 0)))))
    F = [(k * NX + j, k * NX + (j + 1) % NX, (k + 1) * NX + (j + 1) % NX, (k + 1) * NX + j) for k in range(NZ) for j in range(NX)] + [tuple(NZ * NX + j for j in range(NX))]
    me = bpy.data.meshes.new("The_stone"); me.from_pydata(V, [], F); me.materials.append(C.mat("limestone")); me.materials.append(C.mat("lichen")); me.shade_smooth()
    C._link(bpy.data.objects.new("The_stone", me)).location = (SX, -SY, ZS)
    return me


STONE_ME = standing_stone()
HOLLOW = (SX + .175, SY + .05, ZS + HOLLOW_H)  # east face, toward the road
sphere("The_stone_hollow_marker", HOLLOW[0], HOLLOW[1], HOLLOW[2], .03, "marker")
use(s1056)
cyl("Socket_fresh", SX, SY, ZS - .02, .12, .55, "fresh_earth")
mannequin("Samuel_raising", H_SAM, SX + .45, SY + .05, 180, "samuel", z=ZS)
for i, (dx, dy, f) in enumerate([(-.9, .7, 0), (-.9, -.8, 10), (.6, 1.0, 230), (.7, -1.0, 130)]):
    mannequin(f"Raiser{i}", 1.66, SX + dx, SY + dy, f, "avg", z=ZS)
use(s1038)
cyl("Socket_grassed", SX, SY, ZS - .02, .1, .6, "grass")
from mathutils.bvhtree import BVHTree
import random


def lichen():
    """Patches of lichen on the damp north face only, a hair proud of the stone (1038 only: this object is hidden in 1056)."""
    tree = BVHTree.FromPolygons([v.co for v in STONE_ME.vertices], [tuple(p.vertices) for p in STONE_ME.polygons]); q = random.Random(3)
    keep = [p for p in STONE_ME.polygons if p.normal.y > 0.35 and p.center.z > 0.12 and noise.noise(p.center * 5) > -0.1]; V, F = [], []
    for p in q.sample(keep, min(150, len(keep))):  # small crusts with ragged round edges, a few grown together
        r0, n, up = min(.055, .010 * q.paretovariate(1.5)), len(V), p.normal.normalized(); s = up.cross(Vector((0, 0, 1))).normalized(); w = s.cross(up); R = 18
        for ring in (0, .55, 1):
            for j in range(R if ring else 1):
                th = j / R * 2 * math.pi; r = r0 * ring * (1 + .45 * noise.noise((math.cos(th) * 1.6 + n, math.sin(th) * 1.6, 1))); loc, nn, *_ = tree.find_nearest(p.center + s * r * math.cos(th) + w * r * math.sin(th)); V.append(loc + nn * (.0035 if ring < 1 else .0004))
        F += [(n, n + 1 + j, n + 1 + (j + 1) % R) for j in range(R)] + [(n + 1 + j, n + 1 + R + j, n + 1 + R + (j + 1) % R, n + 1 + (j + 1) % R) for j in range(R)]
    me = bpy.data.meshes.new("Lichen_north_face"); me.from_pydata([tuple(v) for v in V], [], F); me.materials.append(C.mat("lichen")); me.shade_smooth()
    C._link(bpy.data.objects.new("Lichen_north_face", me)).location = (SX, -SY, ZS)


lichen()
mannequin("Samuel_day2", H_SAM, SX + .62, SY + .05, 180, "samuel", z=ZS, bow_deg=8)
walk163 = collection("DAY2_163_walk", hide=True)
use(walk163)
# 163 (4 s): Samuel walks north up the road toward the stone at an old man's pace; 164 cuts to him at the stone
W0, W1, F163 = (0.3, SY + 10.5), (-0.9, SY + 6.6), 4 * 24
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
walker = mannequin("Samuel_walking_163", H_SAM, W0[0], W0[1], 260, "samuel", z=zs(*W0), bow_deg=6)
for f, (wx, wy) in ((1, W0), (F163, W1)):
    walker.location = (wx, -wy, zs(wx, wy))
    walker.keyframe_insert("location", frame=f)
sc.frame_start, sc.frame_end, sc.render.fps = 1, F163, 24
sc.timeline_markers.new("01-163", frame=1)

# ---------------------------------------------------------------- cameras
use(cams)
hx, hy = 0.0, 75.0
camera("M1_077_lane_figurines", (8, 64, zm(8, 64) + 1.6), (0, 76, zm(0, 76) + 1.0), 35)
camera("M2_078_fasting_summit", (34, 26, 1.6), (-20, 0, 1.0), 35)
M3_EYE = (-20.0, 2.0, 6.0)  # raised: a rock or a roof behind the crowd
camera("M3_079_toward_samuel_and_line", M3_EYE, (-200, 0, -25), 135)  # aimed between the two angles
camera("M5_081_lamb", (ALTAR[0] + 1, 7, 1.6), (ALTAR[0], 0, 1.0), 35)
camera("M4_080_crying_out", (ALTAR[0] + 3.5, 1.0, 1.6), (-25, 0, 1.5), 35)  # CSV 01-080: into the faces, Samuel behind camera
camera("M6_082_thunder_west", (25, 0, .6), (-400, 0, 70), 24)
camera("M7_083_line_breaks", (-92, 10, zm(-92, 10) + 1.6), (LINE_X + 40, 0, zm(LINE_X + 40, 0) + 1), 135)
camera("M8_084_raising", (SX + 8, SY + 4, ZS + 1.6), (SX, SY, ZS + 1.0), 35)
camera("M9_085_D2_164_hand_on_stone", (SX + 1.3, SY - 1.2, ZS + 1.45), HOLLOW, 50)
FOLLOW = (1.8, 6.0)  # 163: 6 m behind him and 1.8 m to his right (east), eye level, looking past him up the road
d1 = camera("D1_163_ridge_road_first_light", (W0[0] + FOLLOW[0], W0[1] + FOLLOW[1], ZS + 1.6), (W0[0] - 1.5, W0[1] - 8, ZS + 1.2), 35)
for f, (wx, wy) in ((1, W0), (F163, W1)):
    d1.location = (wx + FOLLOW[0], -(wy + FOLLOW[1]), ZS + 1.6)
    d1.keyframe_insert("location", frame=f)
camera("D2_165_samuel_face", (SX - .2, SY + 1.6, ZS + 1.55), (SX + .62, SY + .05, ZS + 1.55), 85)  # CSV 01-165: his face past the stone
camera("D3_166_hand_ecu", (SX + .75, SY + .45, ZS + 1.3), HOLLOW, 100)
camera("TOP_mizpah", (-150, 0, 300), (-150, 0, 0), 50, ortho_scale=760)
camera("TOP_stone", (SX, SY, 30), (SX, SY, 0), 50, ortho_scale=12)
sun("Sun_grey_west", 250, 25)
sc.camera = bpy.data.objects["M3_079_toward_samuel_and_line"]

# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


d_ms = math.hypot(*STONE)
d_rs = math.hypot(RAMAH_FROM_MIZPAH[0] - SX, RAMAH_FROM_MIZPAH[1] - SY)
check("Stone between Mizpah and Shen, near Mizpah", 900 < d_ms < 1600, f"{d_ms:.0f} m north of the summit, west of the ridge road")
check("Day 2 dawn walk from Ramah", d_rs < 6000, f"Ramah to the stone about {d_rs/1000:.1f} km straight: about {d_rs/1000/4*60:.0f} min each way at 4 km/h")
elbow, shoulder = 0.63 * H_SAM, 0.818 * H_SAM
check("Hollow at a resting hand's height", elbow < HOLLOW_H < shoulder, f"{HOLLOW_H} m, between Samuel's elbow {elbow:.2f} and shoulder {shoulder:.2f}")
check("No town wall at Mizpah in 1056", not any(o.name.lower().startswith("wall") for o in bpy.data.objects), f"{N_HOUSES} houses, open village")
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
eye = Vector((-92, -10, zm(-92, 10) + 1.6)); tgt = Vector((LINE_X, 0, zm(LINE_X, 0) + 1.5))
d = tgt - eye
hit, loc, nrm, idx, ob, mtx = sc.ray_cast(dg, eye, d.normalized(), distance=d.length - 3)
check("The Philistine line is in sight from the west brow", not hit, "clear" if not hit else f"blocked by {ob.name}")
cam = bpy.data.objects["M3_079_toward_samuel_and_line"]
ce = cam.matrix_world.translation
res = []
for label, t in (("Samuel's head", Vector((ALTAR[0] + 1.4, -.2, H_SAM - .1))), ("the Philistine line", Vector((LINE_X, 0, zm(LINE_X, 0) + 1.4)))):
    d = t - ce
    hit, loc, nrm, idx, ob, mtx = sc.ray_cast(dg, ce, d.normalized(), distance=d.length - .3)
    res.append((label, hit and not (ob.name.startswith("Samuel") or ob.name.startswith("Philistine")), ob.name if hit else "-"))
check("079 sees Samuel and the line past the crowd", not any(r[1] for r in res), "; ".join(f"{l}: {'blocked by '+n if b else 'clear'}" for l, b, n in res))
vfov = math.degrees(2 * math.atan(36 * 9 / 16 / 2 / cam.data.lens))
a_sam = math.degrees(math.atan2(H_SAM - M3_EYE[2], M3_EYE[0] - ALTAR[0] - 1.4))
a_line = math.degrees(math.atan2(zm(LINE_X, 0) + 1 - M3_EYE[2], M3_EYE[0] - LINE_X))
check("079 holds both in one frame", abs(a_sam - a_line) < vfov * .9,
      f"Samuel {a_sam:.1f}°, the line {a_line:.1f}°, frame height {vfov:.1f}° at {cam.data.lens:.0f} mm (200 mm: {math.degrees(2*math.atan(10.125/200)):.1f}°)")

from bpy_extras.object_utils import world_to_camera_view
stone_top = bpy.data.objects["The_stone"].matrix_world @ Vector((SX, -SY, ZS + STONE_H - .1))
pos = {}
for f in (1, F163):
    sc.frame_set(f)
    pos[f] = world_to_camera_view(sc, d1, stone_top)
walk = math.dist(W0, W1)
check("163: the stone stays ahead in frame as he walks", all(0 < v.x < 1 and 0 < v.y < 1 and v.z > 0 for v in pos.values()),
      f"stone top at x {pos[1].x:.2f} then {pos[F163].x:.2f} of frame width; he walks {walk:.1f} m in 4 s ({walk / 4:.1f} m/s)")
sc.frame_set(1)
finish(sc, __file__, ["TOP_mizpah", "M2_078_fasting_summit", "M3_079_toward_samuel_and_line", "M6_082_thunder_west",
                      "M7_083_line_breaks", "M8_084_raising", "M9_085_D2_164_hand_on_stone", "D1_163_ridge_road_first_light",
                      "TOP_stone"], "mizpah",
       views={"TOP_mizpah": ["MIZPAH_1056"], "M2_078_fasting_summit": ["MIZPAH_1056"],
              "M3_079_toward_samuel_and_line": ["MIZPAH_1056"], "M6_082_thunder_west": ["MIZPAH_1056"],
              "M7_083_line_breaks": ["MIZPAH_1056"], "M8_084_raising": ["STONE_1056_new"],
              "M9_085_D2_164_hand_on_stone": ["STONE_1038_day2"], "D1_163_ridge_road_first_light": ["STONE_1038_day2"],
              "TOP_stone": ["STONE_1038_day2"]})  # D1 previews show only the old stone; the walk is in DAY2_163_walk
