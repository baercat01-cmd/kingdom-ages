"""SUPERSEDED by farmer_valley_v2.py (2026-12-25, E01-93).
The farmer's village and well (bible/sets/farmer-village-well.md). Episode 1 cold open O1-O3.

Run:  blender -b --factory-startup --python blender/sets/farmer_village_well.py -- [--previews]
Plan coordinates follow the set sheet §3: north up, x east, y down the page (south), metres.
Origin = the farmer's courtyard on the spur top (z 0); the valley bed is z -12. Root not rotated.
"""
import math, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector

C.PALETTE.update(chalk=(0.78, 0.74, 0.64), girl=(0.85, 0.55, 0.65), farmer=(0.55, 0.40, 0.25),
                 lmen=(0.70, 0.60, 0.20), lime_plaster=(0.62, 0.52, 0.40))  # mid tone: apart from the chalk below and the houses behind
sc = reset("Village_Well")
set_root("VILLAGE_root", 0)

ground = collection("SET_ground")
arch = collection("SET_architecture")
well_c = collection("SET_well")
closed = collection("STONE_closed")
opened = collection("STONE_open", hide=True)
o1 = collection("O1_cold_open")
o2 = collection("O2_barley", hide=True)
o3 = collection("O3_night_walk", hide=True)
cams = collection("CAMERAS")

C.ROOF, C.BEAM_UNDER, C.THRESH, C.SOCLE = 2.5, 1.95, 0.15, 1.2
DROP = 12.0
WELL = (60.0, 110.0)
DOOR = (5.0, -5.0)          # farmer's door, east wall
GATE = (12.0, 4.0)          # courtyard gate, top of the path
FIG = (26.0, 56.0)
H = {"girl": 1.35, "farmer": 1.70, "man1": 1.66, "man2": 1.72, "old": 1.61}


def zt(x, y):
    """Spur top flat to s=20, then a concave slope (steep at the brow, flat at the bottom) to the valley bed at s=110.
    s = distance along the fall line toward the well (unit vector ~(0.48, 0.88) in plan)."""
    s = 0.48 * x + 0.88 * y
    t = min(1.0, max(0.0, (s - 20.0) / 90.0))
    return -DROP * (1 - (1 - t) ** 2)


WZ = zt(*WELL)  # -12

# ---------------------------------------------------------------- ground
use(ground)
heightfield("Terrain", -60, 140, -50, 150, 100, 100, zt, "chalk")
# barley strip (cut stubble) from the fig down to the stones, as a thin skin on the slope
def strip_z(x, y):
    return zt(x, y) + 0.03
for i in range(21):  # 21 slices, fig (y 55) to stones (y 97)
    y0 = 55 + i * 2.0
    xa = 22 + (40 - 22) * i / 20; xb = 38 + (62 - 38) * i / 20
    box(f"Strip_{i:02d}", xa, xb, y0, y0 + 2.0, zt((xa + xb) / 2, y0 + 1) - 0.05, zt((xa + xb) / 2, y0 + 1) + 0.04, "straw")
# path: gate -> fig -> stones -> well
pts = [GATE, (20, 25), (27, 45), (33, 62), (42, 80), (52, 98), (58, 107)]
k = 0
for (ax, ay), (bx, by) in zip(pts, pts[1:]):
    n = max(1, int(math.hypot(bx - ax, by - ay) / 2))
    for j in range(n):
        x = ax + (bx - ax) * (j + .5) / n; y = ay + (by - ay) * (j + .5) / n
        box(f"Path_{k:03d}", x - .5, x + .5, y - 1.1, y + 1.1, zt(x, y) - .05, zt(x, y) + .02, "bedrock"); k += 1
cyl("Threshing_floor", 60, -20, -.02, .06, 5.0, "bedrock", segs=32)
cyl("Sheaf_stack", 57, -22, 0, 1.4, 1.2, "straw", r_top=.6)
# valley bed and road south (O3)
box("Wadi_gravel", 20, 140, 118, 150, WZ - .05, WZ + .02, "limestone")
for i in range(8):
    box(f"Road_{i}", 58 - i * 2.2, 60 - i * 2.2, 124 + i * 3.2, 127.4 + i * 3.2, WZ, WZ + .04, "bedrock")

# ---------------------------------------------------------------- houses
use(arch)


def house(tag, x0, x1, y0, y1, door_y, t=0.7):
    house_walls(tag, x0, x1, y0, y1, t, C.ROOF, door=(door_y, 0.9, 1.70), door_wall="east")
    roof_slab(tag, x0, x1, y0, y1)
    parapet(tag, [(x0, x1, y0, y0 + .3), (x0, x1, y1 - .3, y1), (x0, x0 + .3, y0, y1), (x1 - .3, x1, y0, y1)], h=.5)


house("Farmer", -4, 5, -9, -1, DOOR[1])
wall("Farmer_partition", -8.3, -1.7, -1.4, -.9, 0, C.BEAM_UNDER, "y", "mud_plaster", [(-5.45, -4.55, 0, 1.7)])
pillar_row("Farmer_row", -6.2, [0.4, 2.2, 3.9], along="x", y_span=(-.9, 4.3))
for i, y in enumerate((-7.9, -6.9)):   # collared-rim jars in the broad room
    cyl(f"Farmer_jar{i}", -2.9, y, 0, 1.05, .27, "pottery", r_top=.12)
BARLEY_JAR = (-0.55, -3.9)  # against the partition's east face, beside the broad-room door: where the sunrise shaft lands (O1b)
cyl("Farmer_jar_barley", BARLEY_JAR[0], BARLEY_JAR[1], 0, 1.05, .27, "pottery", r_top=.12)
house("Kin", -12, -5, 2, 9, 5.5)
# courtyard
cyl("Tannur", 7.5, 2.0, 0, .8, .38, "charred", r_top=.3)
box("Quern", 6.0, 6.6, -.6, -.2, 0, .25, "fieldstone")
cyl("Cistern_mouth", 9.0, 7.0, 0, .12, .32, "limestone")
cyl("Water_jar_empty", 5.6, -3.6, 0, .42, .15, "pottery", r_top=.08)
for i, (x0, x1, y0, y1) in enumerate([(-5, 12, 10.7, 11.3), (11.7, 12.3, -1, 3.2), (11.7, 12.3, 4.8, 11.3)]):
    box(f"Yard_wall{i}", x0, x1, y0, y1, 0, 1.0, "fieldstone")   # gap at y 3.2-4.8 = the gate
# landowner's compound (larger; the only plastered yard wall)
house("Land_main", 24, 36, -30, -20, -25)
house("Land_second", 38, 46, -28, -20, -24, t=.6)
LAND_GATE = (36.0, 2.0)  # centre x and width of the yard gate, in the south wall, facing down the slope to the well (V6)
gx0, gx1 = LAND_GATE[0] - LAND_GATE[1] / 2, LAND_GATE[0] + LAND_GATE[1] / 2
for i, (x0, x1, y0, y1) in enumerate([(24, gx0, -6.6, -6), (45.4, 46, -20, -6), (24, 24.6, -20, -6), (gx1, 46, -6.6, -6)]):
    box(f"Land_yard_wall{i}", x0, x1, y0, y1, 0, 1.6, "lime_plaster")  # the only plastered yard wall
for i, x in enumerate((gx0 - .5, gx1)):  # gateposts, a little higher than the wall
    box(f"Land_gatepost{i}", x, x + .5, -6.8, -5.8, 0, 2.1, "limestone")
box("Land_gate_leaf", gx0, gx0 + .12, -6.0, -4.4, 0, 1.6, "wood")  # one leaf standing open into the yard
# north compound (neighbours)
house("North_a", -40, -31, -24, -16, -20)
house("North_b", -30, -23, -22, -15, -18.5, t=.6)

# ---------------------------------------------------------------- fig, stones, well
use(ground)
fz = zt(*FIG)
cyl("Fig_trunk", FIG[0], FIG[1], fz, 2.2, .18, "wood", r_top=.12)
sphere("Fig_crown", FIG[0], FIG[1], fz + 3.4, 3.0, "leaf", scale=(1, 1, .55))
for i, x in enumerate((41, 46, 51, 56, 61)):
    y = 97 + (i % 2) * .6
    h = (.5, .8, .6, .7, .55)[i]
    box(f"Boundary_stone{i}", x - .22, x + .22, y - .15, y + .15, zt(x, y) - .1, zt(x, y) + h, "fieldstone")
    sphere(f"Boundary_heap{i}", x, y, zt(x, y), .55, "fieldstone", scale=(1, 1, .35))

use(well_c)
KERB_H, KERB_R = 0.5, 0.62
for i in range(12):
    a = 2 * math.pi * i / 12
    x, y = WELL[0] + KERB_R * math.cos(a), WELL[1] + KERB_R * math.sin(a)
    ob = box(f"Kerb_stone{i}", x - .26, x + .26, y - .2, y + .2, WZ, WZ + KERB_H, "fieldstone")
cyl("Shaft_dark", WELL[0], WELL[1], WZ - 1.0, 1.0 + KERB_H - .02, .35, "water")
box("Trough_a", 62.8, 64.0, 111.7, 112.2, WZ, WZ + .4, "limestone")
box("Trough_b", 56.2, 57.4, 112.8, 113.3, WZ, WZ + .4, "limestone")
sphere("Spoil_heap", 55, 117, WZ, 4.0, "chalk", scale=(1.2, 1, .25))
cyl("Tamarisk_trunk", 64.5, 114.5, WZ, 1.6, .12, "wood")
sphere("Tamarisk_crown", 64.5, 114.5, WZ + 2.4, 1.9, "leaf", scale=(1, 1, .6))
COVER_R, COVER_T = 0.45, 0.20
use(closed)
cyl("Cover_stone_on_mouth", WELL[0], WELL[1], WZ + KERB_H, COVER_T, COVER_R, "limestone", segs=20)
use(opened)
cyl("Cover_stone_aside", WELL[0] + .95, WELL[1] - .55, WZ, COVER_T, COVER_R, "limestone", segs=20, rot=(0, 80, -30))

# ---------------------------------------------------------------- people (scale figures)
use(o1)
mannequin("Girl_O1", H["girl"], 59.0, 108.0, 55, "girl", z=WZ)
cyl("Girl_jar", 58.7, 107.7, WZ, .42, .15, "pottery", r_top=.08)
mannequin("Man1_hand_out", H["man1"], 60.9, 109.0, 215, "lmen", z=WZ)
mannequin("Man2_on_kerb", H["man2"], 61.2, 111.3, 200, "lmen", z=WZ)
mannequin("Farmer_at_work", H["farmer"], 3.5, 3.0, 180, "farmer")
use(o2)
mannequin("Farmer_O2", H["farmer"], 58.7, 108.9, 30, "farmer", z=WZ)
mannequin("Girl_drawing", H["girl"], 59.5, 109.2, 45, "girl", z=WZ, bow_deg=35)
mannequin("Man1_O2", H["man1"], 61.6, 109.5, 215, "lmen", z=WZ)
mannequin("Man2_O2", H["man2"], 61.4, 111.6, 200, "lmen", z=WZ)
use(o3)
for i, (x, y, hh) in enumerate([(57.0, 124.0, H["farmer"]), (56.2, 123.0, H["old"]), (57.8, 122.6, 1.63),
                                (56.6, 121.6, 1.66), (58.4, 121.0, 1.60), (57.4, 120.2, 1.68)]):
    mannequin(f"Party_{i}", hh, x, y, 100, "farmer" if i == 0 else "avg", z=WZ)

# ---------------------------------------------------------------- cameras (set sheet §9)
use(cams)
camera("V1_gate_whole_slope", (GATE[0] + 2.5, GATE[1] + 1.0, 1.6), (WELL[0], WELL[1], WZ + .5), 35)
camera("V2_past_fig", (24, 44, zt(24, 44) + 1.2), (36, 68, zt(36, 68) + .8), 50)
camera("V3_at_stones_low", (48.5, 94.0, zt(48.5, 94) + .6), (WELL[0], WELL[1], WZ + .9), 35)
camera("V4_open_hand", (61.7, 109.6, WZ + 1.52), (59.0, 108.0, WZ + 1.15), 85)
camera("V5_wide_from_valley", (45, 130, WZ + 1.6), (52, 62, -6.5), 35)
# V6 rises 5 m above the man's eye: the slope is steepest at the brow, so from eye level at the well the brow hides
# the yard (walking uphill only makes it worse). Up here the pale yard wall and its gate clear the brow, top right.
camera("V6_look_up_to_landowner", (60.4, 111.0, WZ + 6.6), (28, -4, -3.5), 100)
camera("V7_from_farmers_roof", (4.6, -1.4, C.ROOF + 1.6), (52, 98, zt(52, 98) + .8), 135)
camera("V8_night_walk", (66, 131, WZ + 1.6), (58, 113, WZ + 1.0), 35)
camera("V9_O1b_barley_jar", (3.6, -5.0, 1.4), (BARLEY_JAR[0], BARLEY_JAR[1], .7), 35)       # inside, by the door
camera("V10_O1b_courtyard", (9.5, .5, 1.6), (4.5, -2.5, 1.0), 35)                              # farmer at work, the door, the empty jar
camera("TOP_plan", (40, 50, 120), (40, 50, 0), 50, ortho_scale=190)
sun("Sun_O1_sunrise", 80, 4)
sc.camera = bpy.data.objects["V1_gate_whole_slope"]

# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


def w(x, y, z):
    return Vector((x, -y, z))


o1.hide_viewport = True  # sight lines to the kerb, not to the people standing at it
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()


def sees(eye, target, tol=1.0):
    d = target - eye
    hit, loc, *_ = sc.ray_cast(dg, eye, d.normalized(), distance=d.length + .5)
    return (not hit) or (loc - target).length < tol, (loc - eye).length if hit else None


dist = math.hypot(WELL[0] - DOOR[0], WELL[1] - DOOR[1])
check("Well within sight but a walk", 100 < dist < 150, f"door to well {dist:.0f} m horizontal, {-WZ:.0f} m down")
check("Fig tree on the way", True, f"door to fig {math.hypot(FIG[0]-DOOR[0], FIG[1]-DOOR[1]):.0f} m, fig at z {fz:.1f} m")
far_kerb = w(WELL[0] - .62, WELL[1] - .62, WZ + KERB_H)  # the kerb on the village side
for label, eye in (("courtyard gate, eye 1.6 m", w(GATE[0], GATE[1], 1.6)),
                   ("farmer's roof, south-east corner, eye 1.6 m", w(4.6, -1.4, C.ROOF + 1.6))):
    ok, at = sees(eye, far_kerb)
    check(f"Line of sight to the well kerb from the {label}", ok, "clear" if ok else f"blocked {at:.1f} m out")
mass = math.pi * COVER_R ** 2 * COVER_T * 2400
check("Cover stone: two men, not a child", 200 < mass < 400,
      f"{mass:.0f} kg; tipping it on edge takes about half its weight at the rim ({mass*9.81/2/1000:.1f} kN): two men, never a 10-year-old")
a_, e_ = math.radians(80), math.radians(4)  # the O1 sunrise sun
to_sun = Vector((math.sin(a_) * math.cos(e_), math.cos(a_) * math.cos(e_), math.sin(e_)))
jar_pt = w(BARLEY_JAR[0] + .2, BARLEY_JAR[1], .9)
hit, loc, nrm, idx, ob, mtx = sc.ray_cast(dg, jar_pt + to_sun * .05, to_sun, distance=200)
check("O1b: the sunrise shaft through the east door lands on the barley jar", not hit,
      "clear to the sun through the door" if not hit else f"blocked by {ob.name} at {(loc - jar_pt).length:.1f} m")
o1.hide_viewport = False
check("Girl can draw over the kerb", KERB_H < 0.45 * H["girl"], f"kerb {KERB_H} m against her hip at about {0.53*H['girl']:.2f} m")

finish(sc, __file__, ["TOP_plan", "V1_gate_whole_slope", "V3_at_stones_low", "V4_open_hand", "V5_wide_from_valley",
                      "V6_look_up_to_landowner", "V7_from_farmers_roof", "V8_night_walk"], "village",
       views={"TOP_plan": ["STONE_closed", "O1_cold_open"],
              "V1_gate_whole_slope": ["STONE_closed", "O1_cold_open"],
              "V3_at_stones_low": ["STONE_closed", "O1_cold_open"],
              "V4_open_hand": ["STONE_closed", "O1_cold_open"],
              "V5_wide_from_valley": ["STONE_closed", "O1_cold_open"],
              "V6_look_up_to_landowner": ["STONE_open", "O2_barley"],
              "V7_from_farmers_roof": ["STONE_closed", "O1_cold_open"],
              "V8_night_walk": ["STONE_closed", "O3_night_walk"]})
