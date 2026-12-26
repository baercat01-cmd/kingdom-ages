"""Samuel's house and street at Ramah (bible/sets/ramah-samuel-house.md). Episode 1.

Run:  blender -b --factory-startup --python blender/sets/ramah_samuel_house.py -- [--previews]
Plan coordinates follow the set sheet §3: north up, x east, y down the page (south). The root is
rotated -10° so the house front faces ~100° in the world.
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector, noise

sc = reset("Ramah_SamuelHouse")
set_root("RAMAH_root", -10)  # door faces +X (90°); -10° puts it at 100°

arch = collection("SET_architecture")
ground = collection("SET_ground")
base = collection("EP01_baseline")
day1 = collection("EP01_day1_elders")
night1 = collection("EP01_night1", hide=True)   # cold open: Samuel on his mat
night2 = collection("EP01_night2_roof", hide=True)
day3 = collection("EP01_day3_gate", hide=True)    # Samuel on the mounting stone, the crowd in the street
endhook = collection("EP01_endhook_street", hide=True)
gate_meet = collection("EP01_d7_gate_meeting", hide=True)  # Ep 1 draft 7 end / Ep 2 Day C: Saul just inside the town gate
roof_two = collection("EP02_roof_two_shot", hide=True)     # Ep 2 Night C: Samuel and Saul at the parapet
for n in ("EP01_day2_packed", "EP01_day3_empty", "EP02_roof_bed"):
    collection(n, hide=True)  # empty: dress later; toggle, don't rebuild
cams = collection("CAMERAS")

# ---------------------------------------------------------------- numbers from the sheet
C.ROOF, C.BEAM_UNDER, C.THRESH, C.SOCLE = 2.5, 1.95, 0.15, 1.2
ROOF, THRESH = C.ROOF, C.THRESH
DOOR_W, DOOR_CLEAR = 0.9, 1.7
LINTEL = THRESH + DOOR_CLEAR
DOOR_Y = 5.7          # centred on the central space (sheet fix: aisle on the NORTH side)
MOUNT_H = 0.35
H = {"samuel": 1.65, "saul": 1.98, "servant": 1.58, "avg": 1.65}


def eye(h):
    return 0.936 * h


def street_z(x):
    """The street drops ~4 m over its 40 m from Samuel's gate (x 18) to the town gate (x 58), then on down."""
    if x <= 18:
        return 0.0
    if x <= 58:
        return -(x - 18) * 0.1
    return -4.0 - min(x - 58, 160) * 0.08


# ================================================================ SAMUEL'S HOUSE  x 0-9, y 0-8.5, walls 0.7
use(arch)
house_walls("Sam", 0.0, 9.0, 0.0, 8.5, 0.7, ROOF, door=(DOOR_Y, DOOR_W, DOOR_CLEAR), door_wall="east")
# interior x 0.7-8.3, y 0.7-7.8. Broad room x 0.7-3.2 | partition 3.2-3.7 | aisle (N) y 0.7-3.1,
# pillar row y 3.1-3.6, central space y 3.6-7.8 (roofed back x 3.7-6.0, open front x 6.0-8.3)
wall("Sam_partition", 0.7, 7.8, 3.2, 3.7, 0, ROOF, "y", "mud_plaster", [(5.25, 6.15, 0, 1.7)])
pillar_row("Sam_row", 3.35, [4.3, 5.8, 7.3], along="x", y_span=(3.7, 8.3))
joists("Sam_aisle", 3.7, 8.3, 0.7, 3.35, "y")
joists("Sam_broad", 0.7, 3.2, 0.7, 7.8, "x")
joists("Sam_central_back", 3.7, 6.0, 3.35, 7.8, "y")
roof_slab("Sam_roof_W", -0.05, 6.0, -0.05, 8.55)
roof_slab("Sam_roof_N", 6.0, 9.05, -0.05, 3.47)
roof_slab("Sam_roof_E", 8.3, 9.05, 3.47, 8.55)
roof_slab("Sam_roof_S", 6.0, 8.3, 7.8, 8.55)
# parapet 0.55 m, eroded at the NE corner, gap at the head of the outside stair (south side, x 2-3)
parapet("Sam", [(0.0, 7.6, 0.0, 0.35), (0.0, 0.35, 0.0, 8.5), (8.65, 9.0, 1.4, 8.5),
                (0.0, 2.0, 8.15, 8.5), (3.0, 9.0, 8.15, 8.5)], h=0.55)
parapet("Sam_eroded", [(7.6, 9.0, 0.0, 0.35), (8.65, 9.0, 0.35, 1.4)], h=0.25)
parapet("Sam_kerb", [(6.0, 8.3, 3.47, 3.6), (5.87, 6.0, 3.47, 7.8)], h=0.25)
# outside stone stair against the south wall, climbing west from the courtyard end (x 8) to the roof at x 2
for i in range(12):
    x = 8.0 - i * 0.5
    box(f"Sam_outside_stair{i:02d}", x - 0.5, x, 8.5, 9.5, 0, ROOF * (i + 1) / 12, "fieldstone")
cyl("Sam_roof_roller", 4.0, 2.0, ROOF, 0.55, 0.17, "limestone", rot=(0, 90, 0))
for i, (x, y) in enumerate([(0.6, 4.0), (0.6, 6.5), (5.0, 0.6), (1.5, 0.6)]):
    box(f"Sam_roof_grass{i}", x - 0.25, x + 0.25, y - 0.1, y + 0.1, ROOF, ROOF + 0.12, "leaf")
box("Sam_cobbles_aisle", 3.7, 8.3, 0.7, 3.1, 0, 0.03, "fieldstone")
for i in range(6):  # six jars only: a modest house
    cyl(f"Sam_jar{i}", 1.05, 1.2 + i * 0.6, 0, 0.75, 0.22, "pottery", r_top=0.12)
box("Sam_chest", 1.0, 1.6, 5.4, 6.4, 0, 0.5, "wood")
box("Sam_niche_lamp_oil_horn", 0.68, 0.72, 4.6, 4.9, 1.2, 1.35, "pottery")
box("Sam_mat_coldopen", 5.2, 6.4, 3.6, 4.5, 0, 0.02, "straw")
cyl("Sam_lamp", 6.05, 4.55, 0, 0.05, 0.07, "pottery")

# ================================================================ KIN HOUSE x 11-17, y 0-5 (poor variant, two rooms)
C.ROOF, C.BEAM_UNDER = 2.3, 1.8
house_walls("Kin", 11.0, 17.0, 0.0, 5.0, 0.6, 2.3, door=(15.0, 0.85, 1.65))
wall("Kin_partition", 0.6, 4.4, 13.4, 13.8, 0, 2.3, "y", "mud_plaster", [(2.0, 2.8, 0, 1.6)])
roof_slab("Kin_roof", 10.95, 17.05, -0.05, 5.05, top=2.3)
parapet("Kin", [(11.0, 17.0, 0.0, 0.3), (11.0, 17.0, 4.7, 5.0), (11.0, 11.3, 0.0, 5.0), (16.7, 17.0, 0.0, 5.0)],
        z0=2.3, h=0.5)
C.ROOF, C.BEAM_UNDER = 2.5, 1.95

# ================================================================ COMPOUND WALLS, PEN, GATE, MOUNTING STONE
CW = 1.2
wall("Cmp_N_a", 9.0, 11.0, 0.0, 0.5, 0, CW, "x", "fieldstone")
wall("Cmp_N_b", 17.0, 18.0, 0.0, 0.5, 0, CW, "x", "fieldstone")
wall("Cmp_E", 0.0, 13.0, 17.5, 18.0, 0, CW, "y", "fieldstone", [(7.0, 8.6, 0, 9)])  # gate 1.6 m
wall("Cmp_S", 0.0, 18.0, 12.5, 13.0, 0, CW, "x", "fieldstone")
wall("Cmp_W", 8.5, 12.5, 0.0, 0.5, 0, CW, "y", "fieldstone")
wall("Pen_W", 9.0, 12.5, 14.0, 14.5, 0, 1.2, "y", "fieldstone")
wall("Pen_N", 14.0, 17.5, 9.0, 9.5, 0, 1.2, "x", "fieldstone", [(15.0, 16.0, 0, 9)])
box("Pen_hurdle", 15.0, 16.05, 9.2, 9.26, 0.05, 1.05, "wattle")
for i, z in enumerate((0.3, 0.7, 1.05)):  # wooden-pole gate, standing open against the inside of the east wall
    box(f"Cmp_gate_pole{i}", 16.0, 17.45, 8.65, 8.75, z, z + 0.08, "wood")
box("Mounting_stone", 18.1, 18.8, 8.7, 9.4, -0.1, MOUNT_H, "limestone")

# ================================================================ GROUND, STREET, TOWN GATE, HIGH PLACE
use(ground)
heightfield("Ground", -60, 260, -80, 90, 160, 85, lambda x, y: street_z(x) - 0.02, "earth")  # 2 m cells, so the breaks at the two gates are true


def far_land(x, y):
    """The hills of Benjamin round the town: level with the set's ground at its edge, then valleys and further ridges."""
    d = math.hypot(max(-60 - x, 0, x - 260), max(-80 - y, 0, y - 90)); n = lambda s, k: noise.noise((x / s, y / s, k))
    if d == 0:
        return street_z(x) - 1.6
    u = min(1.0, d / 230); u = u * u * (3 - 2 * u)
    hills = -46 + 34 * n(330, 1.0) + 13 * n(120, 4.0) + 4 * n(45, 7.0) + 40 * min(1.0, max(0.0, d - 500) / 1100)
    return (street_z(min(x, 260)) - 0.5) * (1 - u) + hills * u


heightfield("Far_land", -1900, 2100, -1900, 1900, 200, 190, far_land, "earth")
box("Courtyard", 9.0, 18.0, 0.0, 13.0, -0.02, 0.005, "earth")
def lane_z(x, y):
    """The lane: worn bedrock and earth on the 10 % slope, a shallow drain gully down the middle. No built steps: donkeys use it."""
    edge = min(1.0, max(0.0, min(x - 18.0, 58.0 - x)))
    return street_z(x) + 0.02 + edge * (0.035 * noise.noise((x / 1.3, y / 1.1, 2.0)) - 0.06 * math.exp(-((y - 7.8) / 0.16) ** 2))


heightfield("Street_lane", 18.0, 58.0, 6.45, 9.15, 200, 18, lane_z, "bedrock")


def town_house(tag, x0, x1, y0, y1, h, door):
    """A neighbour's house: fieldstone foot, plaster above, flat roof with its parapet, one dark doorway ("N" or "S", None = blank)."""
    z0 = min(street_z(x0), street_z(x1)); z1 = max(street_z(x0), street_z(x1)); xc = x0 + (x1 - x0) * 0.4
    ops = [(xc - 0.45, xc + 0.45, z0 - 1.0, z1 + 1.75)]
    for lo, hi, m, o in ((z0 - 1.0, z1 + 1.0, "fieldstone", 0.0), (z1 + 1.0, z1 + h, "mud_plaster", 0.03)):
        wall(f"{tag}_N_{m}", x0 + o, x1 - o, y0 + o, y0 + 0.5, lo, hi, "x", m, ops if door == "N" else ())
        wall(f"{tag}_S_{m}", x0 + o, x1 - o, y1 - 0.5, y1 - o, lo, hi, "x", m, ops if door == "S" else ())
        wall(f"{tag}_W_{m}", y0 + 0.5, y1 - 0.5, x0 + o, x0 + 0.5, lo, hi, "y", m)
        wall(f"{tag}_E_{m}", y0 + 0.5, y1 - 0.5, x1 - 0.5, x1 - o, lo, hi, "y", m)
    box(f"{tag}_floor", x0 + 0.5, x1 - 0.5, y0 + 0.5, y1 - 0.5, z0 - 1.0, z1 + 0.05, "earth")
    box(f"{tag}_roof", x0 - 0.05, x1 + 0.05, y0 - 0.05, y1 + 0.05, z1 + h - 0.25, z1 + h, "clay_roof")
    parapet(tag, [(x0, x1, y0, y0 + 0.28), (x0, x1, y1 - 0.28, y1), (x0, x0 + 0.28, y0, y1), (x1 - 0.28, x1, y0, y1)], z0=z1 + h, h=0.45)


for i in range(10):
    x0 = 18.0 + i * 4.0
    zt = street_z(x0 + 2.0)
    for side, (a, b) in (("N", (6.05, 6.55)), ("S", (9.05, 9.55))):
        h = 1.2 + (i % 3) * 0.35
        box(f"Street_wall{side}{i}", x0, x0 + 4.0, a, b, zt - 1.0, zt + h, "fieldstone")
    for side, (a, b) in (("N", (0.5, 6.05)), ("S", (9.55, 15.0))):  # the houses behind the street walls
        if (i + (side == "S")) % 2 == 0:
            town_house(f"Street_house{side}{i}", x0 + 0.3, x0 + 3.9, a, b, 2.4, None)
# the rest of the town round the compound: a hill village of thirty-odd houses, close but never in ranks
_r = random.Random(23)
TOWN = [(x + _r.uniform(-1.2, 1.2), y + _r.uniform(-1.4, 1.4)) for y in (-31, -20, -9, 23, 34, 45) for x in range(-20, 54, 11)] + [(-16, 2), (-17, 13), (-28, 7)]
for i, (x, y) in enumerate(TOWN):
    w, d = _r.uniform(6.0, 8.2), _r.uniform(5.5, 7.5)
    town_house(f"Town{i:02d}", x - w / 2, x + w / 2, y - d / 2, y + d / 2, _r.uniform(2.2, 2.7), "S" if y < 7 else "N")
# town gate: a 2.5 m gap between the back walls of two edge compounds, two wooden leaves open inward
zg = street_z(58.0)
box("TownGate_wall_N", 58.0, 59.0, -10.0, 6.55, zg - 1.0, zg + 2.6, "fieldstone")
box("TownGate_wall_S", 58.0, 59.0, 9.05, 25.0, zg - 1.0, zg + 2.6, "fieldstone")
box("TownGate_leaf_N", 56.8, 58.0, 6.6, 6.7, zg, zg + 2.0, "wood")
box("TownGate_leaf_S", 56.8, 58.0, 8.9, 9.0, zg, zg + 2.0, "wood")
box("TownGate_bench", 59.3, 61.3, 9.3, 9.8, zg - 0.3, zg + 0.4, "limestone")
# the high place: a low hilltop outside the gate with the altar of 7:17 and a standing stone [DRAMA]
sphere("HighPlace_hill", 160, -10, -14.0, 1.0, "earth", scale=(30, 30, 12))  # top ~ -2 m, on the skyline from the roof
box("HighPlace_altar", 159.0, 161.0, -10.8, -9.2, -2.4, -1.3, "fieldstone")
box("HighPlace_stone", 162.0, 162.5, -10.3, -9.9, -2.5, -0.7, "limestone")

# ================================================================ EP01 BASELINE DRESSING (late April)
use(base)
TANNUR = (10.6, 7.0)  # just outside the door, on Samuel's right as he comes out (south)
cyl("Tannur", *TANNUR, 0, 0.8, 0.35, "charred", r_top=0.26)
for i in range(8):
    a = math.radians(200 + i * 30)  # open toward the door (north-west)
    x, y = TANNUR[0] + 0.75 * math.cos(a), TANNUR[1] - 0.75 * math.sin(a)
    box(f"Tannur_windbreak{i}", x - 0.15, x + 0.15, y - 0.15, y + 0.15, 0, 0.45, "fieldstone")
box("Quern", 12.7, 13.3, 5.8, 6.2, 0, 0.18, "fieldstone")
cyl("Cistern_mouth", 11.0, 10.0, 0, 0.25, 0.45, "limestone")
cyl("Cistern_hole", 11.0, 10.0, 0, 0.26, 0.3, "water")
box("Cistern_cover", 11.6, 12.2, 10.2, 10.8, 0, 0.12, "limestone")
box("Bench", 9.0, 9.45, 1.0, 3.5, 0, 0.45, "limestone")
FIG = (16.5, 6.4)


def fig_tree(x, y, seed=5):
    """A real fig: a short leaning trunk that divides low, broad leaves; about 4.6 m high, its underside clear of men's heads."""
    r, wood, tips = random.Random(seed), [], []

    def limb(p, d, l, rad, k):
        q = p + d * l; wood.append((p, q, rad, rad * 0.72))
        if k <= 2:
            tips.append((q, d))
        if k:
            for _ in range(3):
                limb(q, (d + Vector((r.gauss(0, 0.62), r.gauss(0, 0.62), r.gauss(0.06, 0.32)))).normalized(), l * r.uniform(0.62, 0.86), rad * 0.62, k - 1)
    limb(Vector((0, 0, -0.1)), Vector((-0.10, 0.06, 1)).normalized(), 1.85, 0.17, 5)
    V, F = [], []
    for p, q, r1, r2 in wood:
        u = (q - p).normalized(); s = u.orthogonal().normalized(); t = u.cross(s); n = len(V)
        V += [c + (s * math.cos(k * 1.0472) + t * math.sin(k * 1.0472)) * rr for c, rr in ((p, r1), (q, r2)) for k in range(6)]
        F += [(n + k, n + (k + 1) % 6, n + 6 + (k + 1) % 6, n + 6 + k) for k in range(6)]
    L, G = [], []
    for q, d in tips:
        for _ in range(7):
            e = (d * 0.5 + Vector((r.gauss(0, 0.8), r.gauss(0, 0.8), r.gauss(0.05, 0.45)))).normalized(); o = q + e * r.uniform(-0.1, 0.22); s = e.orthogonal().normalized(); a = r.uniform(0.13, 0.25); n = len(L)
            if o.z < 1.95:
                continue
            L += [o, o + e * a * 0.5 + s * a * 0.5, o + e * a, o + e * a * 0.5 - s * a * 0.5]; G.append((n, n + 1, n + 2, n + 3))
    for name, v, f, m in (("Fig_trunk", V, F, "wood"), ("Fig_canopy", L, G, "leaf")):
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(c) for c in v], [], f); me.materials.append(C.mat(m))
        C._link(bpy.data.objects.new(name, me)).location = (x, -y, 0)


fig_tree(*FIG)
cyl("Water_jar_door", 9.4, 4.7, 0, 0.7, 0.24, "pottery", r_top=0.12)
cyl("Gift_oil_skin", 9.4, 6.7, 0, 0.35, 0.2, "wattle")
cyl("Gift_bread_basket", 9.9, 6.9, 0, 0.15, 0.25, "straw")
box("Staff_against_doorpost", 9.0, 9.05, 6.2, 6.25, 0, 1.7, "wood")
box("Woodpile_by_kin_house", 11.2, 13.0, 5.0, 5.6, 0, 0.8, "wood")
box("Loom", 16.6, 16.8, 1.0, 2.2, 0, 2.0, "wood")
cyl("Donkey_standin", 16.5, 11.0, 0, 1.2, 0.3, "fieldstone")
for i, (x, y) in enumerate([(15.0, 11.5), (15.6, 12.0), (16.0, 10.2), (17.0, 12.0)]):
    cyl(f"Goat_standin{i}", x, y, 0, 0.65, 0.17, "fieldstone")

# ================================================================ EP01 DAY 1: ~40 ELDERS IN THE YARD
use(day1)
rng = random.Random(81)
keep_out = [(TANNUR, 1.0), ((13.0, 6.0), 0.6), ((11.0, 10.0), 0.7), (FIG, 0.45), ((9.6, 5.7), 1.0)]
spots = []
y = 5.35
while y < 12.3:
    x = 10.0
    while x < 17.3:
        p = (x + rng.uniform(-0.12, 0.12), y + rng.uniform(-0.12, 0.12))
        in_pen = p[0] > 13.8 and p[1] > 8.8
        if not in_pen and all(math.dist(p, c) > r for c, r in keep_out):
            spots.append(p)
        x += 0.72
    y += 0.72
spots.sort(key=lambda p: math.dist(p, (9.0, DOOR_Y)))
for i, p in enumerate(spots[:40]):
    h = rng.uniform(1.58, 1.72)
    face = math.degrees(math.atan2(DOOR_Y - p[1], 9.0 - p[0]))
    mannequin(f"Elder{i:02d}", h, p[0], p[1], face, "avg")
N_ELDERS = min(40, len(spots))

# ================================================================ SCALE FIGURES
use(day1)
mannequin("Samuel_doorway", H["samuel"], 9.1, DOOR_Y, 0, "samuel", z=THRESH)
# cold open: Samuel seated on his mat against the back pillar's south face, facing south-west, the door
# behind his left shoulder. Stand-in = a standing figure sunk 0.77 m so his head is at seated height.
use(night1)
mannequin("Samuel_seated_coldopen", H["samuel"], 5.8, 3.85, 135, "samuel", z=-0.77)
use(night2)
mannequin("Samuel_roof_parapet", H["samuel"], 8.25, 4.0, 0, "samuel", z=ROOF)
use(day3)
mannequin("Samuel_on_mounting_stone", H["samuel"], 18.45, 9.05, 0, "samuel", z=MOUNT_H)
for i, x in enumerate((20.0, 21.0, 22.0)):  # men in the street below the mounting stone
    mannequin(f"Street_man{i}", H["avg"], x, 8.0 + (i % 2) * 0.6, 180, "avg", z=street_z(x))
use(endhook)
mannequin("Saul_endhook", H["saul"], 46.0, 7.3, 180, "saul", z=street_z(46.0))
mannequin("Servant_endhook", H["servant"], 46.6, 8.4, 180, "servant", z=street_z(46.6))
mannequin("Samuel_endhook_gate", H["samuel"], 19.6, 7.8, 0, "samuel", z=street_z(19.6))
use(gate_meet)  # draft 7: Saul has just stepped into the gate; Samuel stops in front of him instead of passing
mannequin("Saul_in_gate", H["saul"], 57.4, 7.3, 180, "saul", z=street_z(57.4))
mannequin("Servant_in_gate", H["servant"], 57.9, 8.5, 180, "servant", z=street_z(57.9))
mannequin("Samuel_stops", H["samuel"], 56.4, 7.6, 0, "samuel", z=street_z(56.4))
use(roof_two)
mannequin("Samuel_roof_two", H["samuel"], 8.25, 3.9, 0, "samuel", z=ROOF)
mannequin("Saul_roof_two", H["saul"], 8.25, 5.0, 0, "saul", z=ROOF)

# ================================================================ CAMERAS (set sheet §8)
use(cams)
camera("R1_coldopen_lamp", (4.0, 6.8, 1.0), (6.9, 4.6, 0.8), 35)
camera("R2_through_doorway", (5.3, 3.7, 1.1), (9.0, DOOR_Y, 1.0), 35)
camera("R3_establishing", (210, 230, -10), (25, 8, 1), 100)
camera("R4_back_of_crowd", (16.6, 8.2, 1.6), (9.2, DOOR_Y, 1.4), 50)
camera("R5_samuel_face", (11.2, 5.9, 1.6), (9.1, DOOR_Y, 1.62), 85)
camera("R6_from_kin_roof", (12.0, 4.4, 3.9), (12.8, 10.5, 0.3), 35)
camera("R7_roof_parapet", (6.2, 4.6, 4.2), (60, 0, -2), 35)
zs = street_z(26.0)
camera("R8_mounting_stone", (26.0, 7.6, zs + 1.6), (18.45, 9.0, 1.7), 50)
camera("R9_empty_courtyard", (10.2, 12.0, 1.5), (15.8, 6.2, 1.4), 35)
zs = street_z(50.0)
camera("R10_endhook_street", (50.0, 7.8, zs + 1.6), (19.0, 7.8, 0.6), 70)
# added 2026-12-18 for the Ep 1 draft 7 and Ep 2 shot lists
camera("R7b_roof_two_shot", (5.0, 4.5, ROOF + 1.7), (12.0, 4.4, ROOF + 1.2), 35)
camera("R8b_reverse_over_crowd", (17.9, 9.5, MOUNT_H + 1.75), (30.0, 7.8, street_z(30.0) + 1.2), 50)
camera("R8c_behind_ephraim_elder", (21.2, 8.2, street_z(21.2) + 1.6), (18.45, 9.05, MOUNT_H + 1.45), 50)
camera("R13_gate_up_street", (59.4, 8.7, street_z(58.0) + 1.6), (20.0, 7.8, street_z(20.0) + 1.4), 50)
camera("R13b_gate_side_on", (54.2, 6.8, street_z(54.2) + 1.6), (57.2, 7.9, street_z(57.2) + 1.5), 35)  # from the street, Samuel's left
zs = street_z(51.0)
camera("R13c_samuel_pov_gate", (51.0, 7.7, zs + eye(H["samuel"])), (57.5, 7.6, street_z(57.5) + 1.6), 50)
camera("TOP_plan", (20, 7, 60), (20, 7, 0), 50, ortho_scale=46)
door_sec = camera("CHECK_door_section", (9.0, DOOR_Y - 0.4, 1.0), (9.0, DOOR_Y + 5, 1.0), 50, ortho_scale=3.2)
door_sec.data.clip_start = 0.01

use(cams)
sun("Sun_EP01_day1_0830", 99, 38)
sc.camera = bpy.data.objects["R4_back_of_crowd"]

# ================================================================ CHECKS
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")

check("Samuel walks upright through his door", H["samuel"] < DOOR_CLEAR, f"{(DOOR_CLEAR-H['samuel'])*100:.0f} cm to spare")
check("Saul must bow at Samuel's door", H["saul"] > DOOR_CLEAR, f"{(H['saul']-DOOR_CLEAR)*100:.0f} cm too tall")
gap = (MOUNT_H + eye(H["samuel"])) - (street_z(19.5) + H["avg"])
check("Samuel on the mounting stone is seen over the crowd", gap > 0.1,
      f"his eyes are {gap:.2f} m above the head tops of 1.65 m men in the street at the gate (more further down)")
check("40 elders fit the courtyard", N_ELDERS == 40, f"placed {N_ELDERS} at ~0.7 m spacing, clear of oven, quern, cistern, fig and the door")
check("Street drop", True, f"{-street_z(58):.1f} m from Samuel's gate to the town gate over 40 m")

finish(sc, __file__, ["TOP_plan", "R4_back_of_crowd", "R6_from_kin_roof", "R1_coldopen_lamp", "R7_roof_parapet",
                      "R8_mounting_stone", "R10_endhook_street", "CHECK_door_section",
                      "R7b_roof_two_shot", "R8b_reverse_over_crowd", "R8c_behind_ephraim_elder", "R13_gate_up_street",
                      "R13b_gate_side_on", "R13c_samuel_pov_gate"], "ramah",
       views={"R1_coldopen_lamp": ["EP01_night1"], "R4_back_of_crowd": ["EP01_day1_elders"],
              "R6_from_kin_roof": ["EP01_day1_elders"], "R7_roof_parapet": ["EP01_night2_roof"],
              "R8_mounting_stone": ["EP01_day3_gate"], "R10_endhook_street": ["EP01_endhook_street"],
              "CHECK_door_section": ["EP01_day1_elders"],
              "R7b_roof_two_shot": ["EP02_roof_two_shot"], "R8b_reverse_over_crowd": ["EP01_day3_gate"],
              "R8c_behind_ephraim_elder": ["EP01_day3_gate"], "R13_gate_up_street": ["EP01_d7_gate_meeting"],
              "R13b_gate_side_on": ["EP01_d7_gate_meeting"], "R13c_samuel_pov_gate": ["EP01_d7_gate_meeting"],
              "TOP_plan": ["EP01_day1_elders", "EP01_day3_gate", "EP01_endhook_street"]})
