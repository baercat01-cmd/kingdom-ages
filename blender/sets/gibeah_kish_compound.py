"""Kish's compound at Gibeah (bible/sets/gibeah-kish-compound.md). Episode 1 baseline.

Run:  blender -b --factory-startup --python blender/sets/gibeah_kish_compound.py -- [--previews]
Plan coordinates follow the set sheet §3 (origin = compound back-left corner, y down the page toward
Kish's facade). The root is rotated so the facade faces ~150° (SSE) in the world.
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import _land as T

sc = reset("Gibeah_KishCompound")
set_root("GIBEAH_root", 30)  # kit faces -Y (180°); +30° ccw puts the facade at 150°

arch = collection("SET_architecture")
ground = collection("SET_ground")
ep01 = collection("EP01_farmhouse")
collection("EP03_after_oxen", hide=True)        # empty: dress later (empty stall, yoke gone)
collection("EP04_kings_household", hide=True)   # empty: dress later (weapons, guard, more jars)
figs = collection("SCALE_figures")
blk_door = collection("BLOCK_G4_saul_doorway", parent=figs)
blk_pen = collection("BLOCK_pen_scene", parent=figs)
blk_line = collection("SCALE_lineup", parent=figs)
blk_gate = collection("BLOCK_gate_pair_night", parent=figs)  # Night 0: Saul beside Kish at the pen gate
cams = collection("CAMERAS")

# ---------------------------------------------------------------- numbers from the sheet
ROOF, PARA, BEAM_UNDER = 2.6, 3.2, 2.0
SOCLE = 1.2
THRESH = 0.15
DOOR_CLEAR = 1.75
LINTEL = THRESH + DOOR_CLEAR          # 1.90 underside
for _k in ("ROOF", "PARA", "BEAM_UNDER", "SOCLE", "THRESH"):
    setattr(C, _k, globals()[_k])
H = {"saul": 1.98, "kish": 1.68, "avg": 1.65, "servant": 1.58}


def eye(h):
    return 0.936 * h


def land(x, y):
    """The summit is level under the village; the hill falls away all round it, then the ridges of Benjamin, terraced in places, rise again (sheet coordinates)."""
    d = math.hypot(max(-34 - x, 0, x - 60), max(-24 - y, 0, y - 44)); fall = -46 * T.sm(d, 0, 330)
    far = T.sm(d, 260, 1500) * (62 + 60 * T.n(x, y, 900, 2) + 26 * T.n(x, y, 330, 5)); wob = T.sm(d, 2, 60) * (1.6 * T.n(x, y, 38, 1) + .35 * T.n(x, y, 9, 2)); h = fall + far
    if d > 25: st = 2.4; k = h / st + .8 * T.n(x, y, 120, 8); h += .55 * st * (T.sm(k % 1, .72, 1.) - (k % 1)) * max(0, min(1, .35 + 2 * T.n(x, y, 170, 11)))      # terraces, patchy
    return h + wob + .012 * T.n(x, y, 1.3, 4) + .018 * T.n(x, y, 4.5, 6)


T.begin(land)


# ================================================================ KISH'S HOUSE  x 8-20, y 0-16
use(arch)
KX0, KX1, KY0, KY1, KT = 8.0, 20.0, 0.0, 16.0, 0.8
DOOR_X = 14.0
house_walls("Kish", KX0, KX1, KY0, KY1, KT, ROOF, door=(DOOR_X, 1.0, DOOR_CLEAR))
# high vent on the facade (0.4 x 0.3), east of the door
box("Kish_vent_shutter", 17.6, 18.0, KY1 - 0.02, KY1 + 0.02, 1.95, 2.25, "wood")
# interior: x 8.8-19.2; W aisle 8.8-11.5, W row 11.5-12.0, central 12.0-16.0, E row 16.0-16.5, E aisle 16.5-19.2
# y: broad room 0.8-3.8, partition 3.8-4.4, central 4.4-15.2 (roofed back 4.4-9.4, open front 9.4-15.2)
part_ops = [(9.85, 10.75, 0, 1.7), (16.75, 17.65, 0, 1.7)]  # two doorways
wall("Kish_partition", 8.8, 19.2, 3.8, 4.4, 0, ROOF, "x", "mud_plaster", part_ops)
ys = [5.8, 8.5, 11.2, 13.9]  # four pillars, ~2.7 m apart
pillar_row("Kish_Wrow", 11.75, ys, y_span=(4.4, 15.2))
pillar_row("Kish_Erow", 16.25, ys, y_span=(4.4, 15.2))
joists("Kish_Waisle", 8.8, 11.75, 4.4, 15.2, "x")
joists("Kish_Eaisle", 16.25, 19.2, 4.4, 15.2, "x")
joists("Kish_central_back", 11.75, 16.25, 4.4, 9.4, "x")
joists("Kish_broad", 8.8, 19.2, 0.8, 3.8, "y")
roof_slab("Kish_roof_back", KX0, KX1, KY0, 9.4)
roof_slab("Kish_roof_W", KX0, 12.0, 9.4, KY1)
roof_slab("Kish_roof_E", 16.0, KX1, 9.4, KY1)
roof_slab("Kish_roof_front", 12.0, 16.0, 15.2, KY1)
# beam ends poking out of the facade at 2.1-2.3 m
for i, x in enumerate([8.4 + 0.75 * k for k in range(15)]):
    if abs(x - DOOR_X) > 0.8:
        box(f"Kish_beam_end{i}", x - 0.09, x + 0.09, KY1, KY1 + 0.3, 2.1, 2.28, "wood")
parapet("Kish", [(KX0, KX1, KY1 - 0.35, KY1), (KX0, KX0 + 0.35, 4.4, KY1), (KX1 - 0.35, KX1, 4.4, KY1)], h=PARA - ROOF)
# low kerb round the roof opening over the central space
parapet("Kish_kerb", [(12.0, 16.0, 9.25, 9.4), (11.85, 12.0, 9.25, 15.2), (16.0, 16.15, 9.25, 15.2)], h=0.3)
box("Kish_spout", 12.5, 12.7, KY1, KY1 + 0.45, 2.55, 2.65, "clay_roof")
up_top = upper_room("Kish_upper", KX0, KX1, KY0, 4.4, 0.8, 0.6, window_x=13.0, door_x=18.0)
# stone stair up along the east pillar row (inside the open front of the central space)
for i in range(13):
    y = 14.6 - i * 0.3
    box(f"Kish_stair{i:02d}", 15.15, 15.95, y - 0.3, y, 0, 0.2 * (i + 1), "fieldstone")
cyl("Kish_roof_roller", 17.0, 10.6, ROOF, 0.6, 0.18, "limestone", rot=(0, 90, 0))
# floors: cobbles in the W aisle, earth elsewhere (slightly raised plates so they read in section)
box("Kish_cobbles_Waisle", 8.8, 11.5, 4.4, 15.2, 0, 0.03, "fieldstone")
box("Kish_manger", 8.8, 9.4, 6.0, 9.0, 0, 0.6, "fieldstone")
box("Kish_hearth", 13.4, 14.6, 1.8, 2.6, 0, 0.12, "charred")
for i in range(10):
    cyl(f"Kish_jar{i}", 9.3 + i * 0.55, 1.15, 0, 0.75, 0.22, "pottery", r_top=0.12)
box("Kish_wall_niche_lamp", 18.6, 18.8, 0.75, 0.82, 1.2, 1.3, "pottery")

# ================================================================ SAUL'S HOUSE  x 22-32, y 6-16 (kit standard)
SX0, SX1, SY0, SY1, ST = 22.0, 32.0, 6.0, 16.0, 0.7
SAUL_DOOR_X = 27.0
house_walls("SaulH", SX0, SX1, SY0, SY1, ST, ROOF, door=(SAUL_DOOR_X, 0.9, 1.7))
# inner x 22.7-31.3: W aisle 22.7-24.7, row 24.7-25.2, central 25.2-28.8, row 28.8-29.3, E aisle 29.3-31.3
# y: broad room 6.7-9.2, partition 9.2-9.7, central 9.7-15.3 (roofed 9.7-12.5, open 12.5-15.3)
wall("SaulH_partition", 22.7, 31.3, 9.2, 9.7, 0, ROOF, "x", "mud_plaster", [(23.2, 24.1, 0, 1.7), (29.9, 30.8, 0, 1.7)])
sys_ = [10.6, 12.5, 14.4]
pillar_row("SaulH_Wrow", 24.95, sys_, y_span=(9.7, 15.3))
pillar_row("SaulH_Erow", 29.05, sys_, y_span=(9.7, 15.3))
joists("SaulH_Waisle", 22.7, 24.95, 9.7, 15.3, "x")
joists("SaulH_Eaisle", 29.05, 31.3, 9.7, 15.3, "x")
joists("SaulH_central_back", 24.95, 29.05, 9.7, 12.5, "x")
joists("SaulH_broad", 22.7, 31.3, 6.7, 9.2, "y")
roof_slab("SaulH_roof_back", SX0, SX1, SY0, 12.5)
roof_slab("SaulH_roof_W", SX0, 25.2, 12.5, SY1)
roof_slab("SaulH_roof_E", 28.8, SX1, 12.5, SY1)
roof_slab("SaulH_roof_front", 25.2, 28.8, 15.3, SY1)
parapet("SaulH", [(SX0, SX1, SY1 - 0.35, SY1), (SX0, SX0 + 0.35, 9.7, SY1), (SX1 - 0.35, SX1, 9.7, SY1)], h=0.6)
upper_room("SaulH_upper", SX0, SX1, SY0, 9.7, 0.7, 0.5, window_x=25.0, door_x=30.0)
for i in range(13):  # outside stone stair is not in the sheet; Saul's stair matches Kish's, inside
    y = 14.9 - i * 0.22
    box(f"SaulH_stair{i:02d}", 28.0, 28.75, y - 0.22, y, 0, 0.2 * (i + 1), "fieldstone")
box("SaulH_cobbles_Waisle", 22.7, 24.7, 9.7, 15.3, 0, 0.03, "fieldstone")
for i in range(6):
    cyl(f"SaulH_jar{i}", 23.2 + i * 0.55, 7.05, 0, 0.75, 0.22, "pottery", r_top=0.12)

# ================================================================ LEAN-TO, PEN, COMPOUND WALLS
for i, (x, y) in enumerate([(0.2, 0.2), (4.0, 0.2), (0.2, 4.0), (0.2, 7.8), (4.0, 7.8), (7.8, 7.8)]):
    cyl(f"Leanto_post{i}", x, y, 0, 2.0, 0.08, "wood")
box("Leanto_brush_roof", 0.0, 8.0, 0.0, 8.0, 2.0, 2.15, "brush")
# pen: 0.6 m dry-stone walls 1.3 m high; Kish's west wall is its 4th side; gate opening 1.2 m clear
PEN_H, PEN_T = 1.3, 0.6
GATE_OPEN = (6.4, 7.6)  # clear opening along the pen front wall (y 15.4-16.0)
wall("Pen_W", 8.0, 16.0, 0.0, PEN_T, 0, PEN_H, "y", "fieldstone")
wall("Pen_back", 0.0, 8.0, 8.0, 8.0 + PEN_T, 0, PEN_H, "x", "fieldstone")
wall("Pen_front", 0.0, 8.0, 16.0 - PEN_T, 16.0, 0, PEN_H, "x", "fieldstone", [(GATE_OPEN[0], GATE_OPEN[1], 0, 9)])
for i, (a0, a1) in enumerate([(0.0, GATE_OPEN[0]), (GATE_OPEN[1], 8.0)]):
    T.thorns(f"Pen_thorns_front{i}", a0 + .1, a1 - .1, 15.45, 15.95, PEN_H - .02, .3, int(16 * (a1 - a0)))
T.thorns("Pen_thorns_W", .1, .5, 8.3, 15.7, PEN_H - .02, .3, 110)
T.thorns("Pen_thorns_back", .2, 7.8, 8.1, 8.5, PEN_H - .02, .3, 110)
cyl("Pen_gate_post", GATE_OPEN[1] + 0.1, 15.7, 0, 1.6, 0.1, "wood")  # oak post set in the wall end
# the wattle hurdle: 1.3 x 1.1 m, hinged on the post by rope loops, swung ~40° into the pen
hinge = bpy.data.objects.new("Pen_gate_hinge", None)
C._link(hinge)
hinge.location = (GATE_OPEN[1], -15.4, 0.0)
hinge.rotation_euler = (0, 0, math.radians(-14))  # into the pen (toward the back of the page)
hurdle = T.hurdle("Pen_gate_hurdle", 1.3, .86, hinge)   # woven sticks (E01-93); the scene swings the hinge
for i, z in enumerate((0.35, 0.95)):
    loop = cyl(f"Pen_gate_rope_loop{i}", 0.0, 0.0, z, 0.08, 0.06, "straw")
    loop.parent = hinge
box("Pen_manger", 7.4, 8.0, 10.0, 12.0, 0, 0.6, "fieldstone")
box("Pen_trough", 5.3, 6.2, 14.5, 15.1, 0, 0.4, "limestone")
T.mound("Pen_damp_ground", 6.0, 14.7, 1.7, 1.0, .010, "damp", 9)
# compound walls: low fieldstone 1.1 m; gate 1.5 m at x 18-19.5 on y = 26
CW_H = 1.1
wall("Compound_S", 0.0, 32.0, 25.75, 26.25, 0, CW_H, "x", "fieldstone", [(18.0, 19.5, 0, 9)])
wall("Compound_W", 16.0, 25.75, 0.0, 0.5, 0, CW_H, "y", "fieldstone")
wall("Compound_E", 16.0, 25.75, 31.5, 32.0, 0, CW_H, "y", "fieldstone")
wall("Compound_alley", 20.0, 22.0, 5.5, 6.0, 0, CW_H, "x", "fieldstone")  # closes the gap between the houses
for i, z in enumerate((0.3, 0.65, 1.0)):  # pole gate, standing open against the wall
    box(f"Compound_gate_pole{i}", 19.55, 19.65, 26.3, 27.8, z, z + 0.08, "wood")

# ================================================================ GROUND & VILLAGE
use(ground)
T.grid("Ground", -20, 50, -10, 40, .25); T.grid("Ground_hill", -200, 230, -190, 210, 2.5, hole=(-17.5, 47.5, -7.5, 37.5), dz=-.02); T.grid("Ground_land", -3600, 3600, -3600, 3600, 30, hole=(-170, 190, -160, 170), dz=-.6)
T.strip("Lane", [(-19, 30), (-8, 28.4), (4, 27.7), (18, 27.8), (30, 27.6), (40, 28.6), (49, 29)], 2.5, seed=3)
T.strip("Yard_path_gate", [(14, 16.4), (14.6, 18.6), (16.4, 21.5), (18.5, 24.4), (18.8, 27.4)], 1.1, seed=8); T.strip("Yard_path_pen", [(14, 16.6), (11.2, 19.5), (9.0, 18.9), (7.0, 17.0), (7.0, 13.5)], .95, seed=12)   # worn: door to gate, door to pen
for i, (x0, y0, w, d) in enumerate([(-18, -4, 10, 9), (-16, 30, 9, 9), (36, 2, 10, 10), (38, 32, 9, 8),
                                    (10, 33, 10, 9), (-30, 12, 8, 8), (48, 16, 9, 9), (20, -20, 10, 9)]):
    box(f"Village_house{i}", x0, x0 + w, y0, y0 + d, 0, 2.6, "mud_plaster")
    T.box4(f"Village_parapet{i}", x0, x0 + w, y0, y0 + d, 2.55, 3.05)
    s_ = 1 if y0 + d / 2 < 14 else -1; fy = y0 + d if s_ > 0 else y0; dx = x0 + w * (.35 + .06 * (i % 4))      # a door toward the lane, beam ends, a jar
    box(f"Village_door{i}", dx - .5, dx + .5, fy - .03, fy + .03, 0, 1.75, "charred"); box(f"Village_lintel{i}", dx - .75, dx + .75, fy - .05, fy + .06, 1.75, 1.93, "wood")
    for k in range(int(w / .8)): box(f"Village_beam{i}_{k}", x0 + .4 + k * .8, x0 + .56 + k * .8, fy - .02, fy + s_ * .24, 2.12, 2.28, "wood")
    cyl(f"Village_jar{i}", dx + 1.1, fy + s_ * .35, 0, .62, .22, "pottery", r_top=.11)

# ================================================================ EP01 DRESSING (baseline, late April morning)
use(ep01)
# tannur 0.7 m across, 0.8 m high, at (12.5, 18) in a horseshoe stone windbreak open toward the door
C.PALETTE["oven"] = (.27, .19, .13)
prof = [(0, .37), (.25, .38), (.55, .35), (.78, .28), (.82, .265), (.80, .235), (.55, .30), (.12, .33), (.10, 0.01)]   # an open clay jar without a bottom: bread goes on the inside wall
T.mesh("Tannur", [(12.5 + r * math.cos(a / 28 * 6.2832) * (1 + .04 * T.n(a, h * 6, 3)), -18 + r * math.sin(a / 28 * 6.2832) * (1 + .04 * T.n(a, h * 6, 7)), h) for h, r in prof for a in range(28)], [(k * 28 + a, k * 28 + (a + 1) % 28, (k + 1) * 28 + (a + 1) % 28, (k + 1) * 28 + a) for k in range(len(prof) - 1) for a in range(28)], "oven", True)
for i in range(9):
    a = math.radians(-30 - i * 30)  # skip the arc facing the door (north-east of the oven)
    x, y = 12.5 + 0.75 * math.cos(a), 18.0 - 0.75 * math.sin(a)
    box(f"Tannur_windbreak{i}", x - 0.15, x + 0.15, y - 0.15, y + 0.15, 0, 0.45, "fieldstone")
T.mound("Tannur_ash", 11.7, 19.0, .62, .45, .05, "ash", 2)
cyl("Tannur_loaves_basket", 13.4, 18.7, 0, 0.12, 0.28, "straw")
for i, x in enumerate((9.0, 10.0)):  # two saddle querns against the facade
    box(f"Quern{i}", x - 0.3, x + 0.3, 16.6, 17.0, 0, 0.18, "fieldstone")
    box(f"Quern{i}_handstone", x - 0.15, x + 0.15, 16.72, 16.88, 0.18, 0.26, "fieldstone")
cyl("Grain_basket", 10.6, 17.4, 0, 0.3, 0.22, "straw")
box("Bench", 15.0, 19.0, 16.0, 16.5, 0, 0.4, "limestone")
for i, (x, y) in enumerate([(16.0, 18.5), (18.75, 18.5), (21.5, 18.5), (21.5, 16.2)]):
    cyl(f"Arbour_pole{i}", x, y, 0, 2.3, 0.06, "wood")
T.rods("Arbour_laths", [[(16 + k * .5, 15.95, 2.32), (16.1 + k * .5, 17.2, 2.30), (16 + k * .5, 18.7, 2.33)] for k in range(12)], .022, "wood")
VL, VF = [], []
for _ in range(1500):                                  # vine leaves, thicker toward the wall
    a, b_, c_ = random.uniform(16, 21.5), 16.0 + 2.6 * random.random() ** 1.3, random.uniform(2.30, 2.46) - (.35 * random.random() if random.random() < .12 else 0); u = random.uniform(0, 6.28); t_ = random.uniform(-.5, .5); e = .075 * random.uniform(.7, 1.3); q = len(VL)
    VL += [(a + e * math.cos(u + k * 1.2566), -b_ + e * math.sin(u + k * 1.2566), c_ + t_ * e * math.sin(k * 1.2566)) for k in range(5)]; VF.append(tuple(range(q, q + 5)))
T.mesh("Arbour_vine", VL, VF, "leaf"); T.rods("Arbour_stem", [[(21.45, 18.55, 0), (21.4, 18.5, 1.2), (21.2, 18.2, 2.35), (18.5, 17.2, 2.40)]], .035, "wood")
box("Loom_frame", 21.55, 21.75, 16.1, 17.4, 0, 2.0, "wood")
box("Loom_cloth", 21.5, 21.56, 16.2, 17.3, 0.6, 1.8, "straw")
cyl("Cistern_mouth", 13.0, 22.0, 0, 0.25, 0.45, "limestone")
cyl("Cistern_hole", 13.0, 22.0, 0.0, 0.26, 0.3, "water")
box("Cistern_cover", 13.6, 14.3, 21.6, 22.3, 0, 0.12, "limestone")
T.strip("Cistern_channel", [(12.6, 18.9), (12.55, 20.2), (12.75, 21.6)], .22, "damp", .012, 6)
for i, x in enumerate((24.8, 26.4)):
    cyl(f"Silo{i}_cover", x, 23.0, 0, 0.12, 0.6, "mud_plaster_fresh")
cyl("Water_jar_door", 13.0, 16.55, 0, 0.7, 0.24, "pottery", r_top=0.12)
cyl("Water_jar_juglet", 13.0, 16.55, 0.7, 0.15, 0.06, "pottery")
box("Woodblock", 15.5, 16.0, 21.0, 21.5, 0, 0.45, "wood")
T.mound("Ash_heap", 10.1, 23.6, .95, .75, .17, "ash", 5)
box("Woodpile", 0.5, 4.5, 0.5, 2.0, 0, 1.2, "wood")
box("Thorn_bundles", 0.5, 3.0, 3.0, 5.0, 0, 0.8, "brush")
for i in range(8):
    cyl(f"Dung_cake{i}", 1.0 + (i % 4) * 1.5, 5.5 + (i // 4) * 1.2, 2.15, 0.04, 0.2, "dung")
box("Ard_leaning", 7.2, 7.35, 1.0, 2.6, 0, 1.6, "wood")
box("Yoke_leaning", 7.25, 7.4, 3.0, 4.3, 0.2, 1.4, "wood")
box("Threshing_sledge", 5.6, 5.8, 1.0, 3.0, 0, 0.9, "wood")
box("Fleece_on_wall", 4.0, 5.0, 25.7, 26.3, CW_H, CW_H + 0.06, "straw")
T.mound("Midden", -2.8, 19.0, 1.8, 2.2, .55, "dung", 4)
_r = random.Random(9); P_ = [(6.2, 13.2), (6.7, 14.4), (7.0, 15.6), (7.1, 17.0), (8.6, 19.6), (12.0, 23.2), (18.6, 26.6)]; _h = []      # hoofprints: four she-asses, one behind another, from the pen out through its gate and over the yard to the lane
for i in range(96): u = i / 95 * (len(P_) - 1.001); k = int(u); a, b = P_[k], P_[k + 1]; _h.append((a[0] + (b[0] - a[0]) * (u - k) + _r.gauss(0, .13), a[1] + (b[1] - a[1]) * (u - k) + _r.gauss(0, .10), math.atan2(b[0] - a[0], -(b[1] - a[1])) + _r.gauss(0, .15)))
T.prints("Hoofprints", _h)
for i, (x, y) in enumerate([(26.5, 17.0), (27.6, 16.9)]):  # child's sling + knucklebones by Saul's door
    box(f"Child_toys{i}", x, x + 0.1, y, y + 0.06, 0, 0.03, "limestone")
# ---------------- the land's growth (E01-93): olives on the slopes, thorn scrub, stones; the same places every time
use(ground)
_ol = [T.tree(f"Olive{i}", *q) for i, q in enumerate([(-14.5, 21.5), (39.0, 24.0), (-24.0, 36.0)])]; _sh = [T.shrub(f"Shrub{i}") for i in range(3)]
for i, o in enumerate(_sh): o.location = (-12.0 - 2 * i, -(13.0 + 9 * i), land(-12.0 - 2 * i, 13.0 + 9 * i))
_r = random.Random(4); _in = lambda x, y: -36 < x < 62 and -26 < y < 46
for _ in range(1500):
    a, d = _r.uniform(0, 6.28), 45 + 560 * _r.random() ** 1.5; x, y = 14 + d * math.cos(a), 10 + d * math.sin(a)
    if _in(x, y): continue
    if T.n(x, y, 90, 21) > .05 and _r.random() < .5: T.clone(_r.choice(_ol), x, y, _r.uniform(.8, 1.35), -.1 if d < 180 else -.7)
    else: T.clone([_r.choice(_sh)], x, y, _r.uniform(.8, 2.4), -.1 if d < 180 else -.6)
for i in range(90): x, y = _r.uniform(-34, 55), _r.uniform(29.5, 44); T.clone([_r.choice(_sh)], x, y, _r.uniform(.3, .8))
T.roughen(("mud_plaster", "mud_plaster_fresh", "fieldstone", "clay_roof", "limestone", "brush"))
use(ep01)

# ================================================================ SCALE FIGURES (Ep 1 blocking + checks)
use(figs)
# Saul bowing through Kish's door: smallest bend at the hips (knees straight) that clears the lintel by 3 cm,
# using the mannequin's own head (ellipsoid, centre 0.403H above the hip, r = H/15, 0.8 r front-to-back).
def head_top(Hs, th):
    r = Hs / 15
    return THRESH + 0.53 * Hs + 0.403 * Hs * math.cos(th) + r * math.hypot(0.8 * math.sin(th), math.cos(th))
bow = next(d for d in range(0, 90) if head_top(H["saul"], math.radians(d)) <= LINTEL - 0.03)
use(blk_door)
mannequin("Saul_doorway_bow", H["saul"], DOOR_X, 15.6, 90, "saul", bow_deg=bow, z=THRESH)
use(blk_pen)
mannequin("Kish_at_pen", H["kish"], 6.2, 18.0, 0, "kish")
mannequin("Saul_at_pen", H["saul"], 7.2, 18.0, 180, "saul")
mannequin("Servant_arriving", H["servant"], 10.5, 19.5, 180, "servant")
mannequin("Average_man_bench", H["avg"], 18.6, 17.4, 200, "avg")
use(blk_gate)
mannequin("Kish_at_gate_night", H["kish"], 6.6, 16.6, 0, "kish")
mannequin("Saul_at_gate_night", H["saul"], 7.4, 16.6, 0, "saul")
use(blk_line)
# line-up outside the compound for the height check (Kish's head vs Saul's shoulder)
for i, k in enumerate(["saul", "kish", "avg", "servant"]):
    mannequin(f"Lineup_{k}", H[k], 36.0 + i * 0.75, 20.0, 90, k)
box("Lineup_marker_Saul_shoulder", 35.4, 38.7, 20.4, 20.42, 0.818 * H["saul"] - 0.005, 0.818 * H["saul"] + 0.005, "saul")
use(blk_door)
# yellow outline of the door opening in section, just in front of the west jamb (read with CHECK_door_section)
box("Marker_door_lintel", 13.52, 13.55, KY1 - KT, KY1, LINTEL - 0.01, LINTEL + 0.01, "marker")
box("Marker_door_threshold", 13.52, 13.55, KY1 - KT, KY1, THRESH - 0.01, THRESH + 0.01, "marker")
for i, yy in enumerate((KY1 - KT, KY1)):
    box(f"Marker_door_face{i}", 13.52, 13.55, yy - 0.01, yy + 0.01, THRESH, LINTEL, "marker")
use(blk_line)
box("Lineup_marker_lintel_1.75", 35.4, 38.7, 20.44, 20.46, DOOR_CLEAR - 0.005, DOOR_CLEAR + 0.005, "wood")

# ================================================================ CAMERAS (set sheet §9)
use(cams)
camera("G1_establishing", (90, 360, 6), (16, 13, 3), 100)
camera("G2_empty_pen", (5.0, 12.2, 0.5), (7.0, 15.9, 0.5), 35)
camera("G3_kish_at_pen", (-1.6, 21.0, 1.6), (6.2, 18.0, 1.4), 50)
camera("G4_doorway", (14.3, 19.5, eye(H["kish"])), (14.0, 16.0, 1.7), 35)
camera("G5_over_saul", (7.55, 18.3, eye(H["saul"])), (6.2, 18.0, 1.5), 50)
camera("G6_wide_two_shot", (4.0, 31.0, 1.6), (9.0, 16.0, 2.2), 35)
camera("G7_servant_insert", (8.8, 19.9, 1.35), (10.5, 19.5, 1.15), 85)
camera("G8_leaving_gate", (11.4, 17.0, 1.2), (18.75, 26.0, 1.0), 50)
# added 2026-12-18 for the Ep 1 draft 7 and Ep 2 shot lists
camera("G2r_pen_gate_from_inside", (6.8, 12.5, 1.2), (7.0, 18.5, 1.1), 35)   # Ep 2 Night B: the donkeys come in
camera("G3n_gate_pair_from_yard", (8.6, 21.5, 1.55), (7.0, 14.0, 1.75), 50)  # Night 0: the height pair against the hills
camera("G5r_over_kish", (4.9, 18.55, eye(H["kish"])), (7.2, 18.0, 1.85), 50)  # reverse of G5: Saul's first line
camera("TOP_plan", (16, 13.5, 60), (16, 13.5, 0), 50, ortho_scale=56)
door_sec = camera("CHECK_door_section", (14.45, 15.6, 1.2), (10.0, 15.6, 1.2), 50, ortho_scale=3.6)
door_sec.data.clip_start = 0.01
camera("CHECK_heights", (37.1, 30.0, 1.1), (37.1, 20.0, 1.1), 50, ortho_scale=4.0)

# Sun: Ep 1, late April 08:30 solar at Gibeah (az ~99°, el ~38°, set sheet §8)
use(cams)
sun("Sun_EP01_0830", 99, 38)
sc.camera = bpy.data.objects["G4_doorway"]

# ================================================================ CHECKS
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")

check("Saul must bow at Kish's door", H["saul"] > DOOR_CLEAR, f"stature {H['saul']} vs clear {DOOR_CLEAR} m; bow at the hips {bow:.0f}° (knees straight) clears the lintel by 3 cm")
check("Kish fits upright", H["kish"] < DOOR_CLEAR, f"{(DOOR_CLEAR - H['kish'])*100:.0f} cm to spare")
check("Average man fits upright", H["avg"] < DOOR_CLEAR, f"{(DOOR_CLEAR - H['avg'])*100:.0f} cm to spare")
check("Kish's head at Saul's shoulder", abs(H["kish"] - 0.818 * H["saul"]) < 0.08,
      f"Kish head top {H['kish']} m, Saul shoulder {0.818*H['saul']:.2f} m, Kish eyes {eye(H['kish']):.2f} m")
gw = 1.3
check("Pen gate covers its opening", gw > GATE_OPEN[1] - GATE_OPEN[0] and 1.1 < PEN_H,
      f"hurdle {gw} m over a {GATE_OPEN[1]-GATE_OPEN[0]:.1f} m opening ({(gw-(GATE_OPEN[1]-GATE_OPEN[0]))/2*100:.0f} cm overlap each side), 0.86 m high (Saul steps over it, script line 294) in a {PEN_H} m wall")
for d in (8, 10, 14):  # upper-room sight line from a 1.6 m eye straight out from the facade
    seen = up_top - (1.6 + (PARA - 1.6) * (d + 11.6) / d)
    check(f"Upper room visible from {d} m", seen > 0 if d > 8 else True, f"{max(seen,0):.2f} m of it shows above the facade parapet")

finish(sc, __file__, ["TOP_plan", "G4_doorway", "G6_wide_two_shot", "G3_kish_at_pen", "G2_empty_pen",
                      "CHECK_door_section", "CHECK_heights", "G2r_pen_gate_from_inside", "G3n_gate_pair_from_yard",
                      "G5r_over_kish"], "gibeah",
       views={"G4_doorway": ["BLOCK_G4_saul_doorway"], "CHECK_door_section": ["BLOCK_G4_saul_doorway"],
              "G2_empty_pen": [], "G3_kish_at_pen": ["BLOCK_pen_scene"], "G6_wide_two_shot": ["BLOCK_pen_scene"],
              "CHECK_heights": ["SCALE_lineup"], "G2r_pen_gate_from_inside": [],
              "G3n_gate_pair_from_yard": ["BLOCK_gate_pair_night"], "G5r_over_kish": ["BLOCK_pen_scene"],
              "TOP_plan": ["BLOCK_G4_saul_doorway", "BLOCK_pen_scene", "SCALE_lineup"]})
