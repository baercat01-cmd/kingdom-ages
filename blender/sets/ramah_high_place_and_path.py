"""Ramah for Ep 2: the feast hall at the high place (1 Sam 9:12-24), the fold below the town (9:12), the path down
from the town gate where Saul is anointed (9:26-10:8), and the fork below it (bible/sets/ramah-high-place-and-path.md).
Episode 2, shots 02-001 to 02-008, 02-032 to 02-040, 02-059 to 02-070, 02-097 to 02-099.

Run:  blender -b --factory-startup --python blender/sets/ramah_high_place_and_path.py -- [--previews]
Built on top of ramah_samuel_house.blend: the town, the street, the town gate (x 58) and the high place hill
(x 160, y -10) are the base's. Plan coords as the Ramah sheet: x east, y down the page (south); root -10°.
Outside the gate the ground falls 8 % to the east (street_z in the base script).
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
from _derive import open_base
import bpy
from mathutils import Vector, noise
from bpy_extras.object_utils import world_to_camera_view

sc = open_base("ramah_samuel_house.blend", "RAMAH_root", hide=["EP01_day1_elders", "CAMERAS"])
random.seed(9)
C.PALETTE.update(trodden=(0.37, 0.30, 0.205), cook=(0.55, 0.42, 0.30), guest=(0.80, 0.78, 0.70), boy=(0.60, 0.70, 0.40), flame=(1.0, 0.55, 0.20),
                 bag=(0.86, 0.82, 0.70), grass=(0.45, 0.47, 0.30), animal=(0.85, 0.82, 0.75))
site = collection("EP02_site")
morn = collection("EP02_hall_morning", hide=True)
wash = collection("EP02_hall_wash", hide=True)
bless = collection("EP02_altar_blessing", hide=True)
meal = collection("EP02_hall_meal", hide=True)
fold = collection("EP02_fold_dayC", hide=True)
anoint = collection("EP02_anointing_dawn", hide=True)
fork = collection("EP02_fork_dayD", hide=True)
cams = collection("EP02_CAMERAS")
H = {"saul": 1.98, "samuel": 1.65, "servant": 1.58, "cook": 1.70, "boy": 1.35, "avg": 1.65}

ALTAR = (160.0, -10.0)        # base: HighPlace_altar
GATE = (58.5, 7.8)            # base: the town gate, street centre line y 7.8
ANOINT = (68.0, 15.5)         # on the path just below the last compound walls (TownGate_wall_S runs to y 25 at x 58-59)
FORK = (128.0, 34.0)          # the path splits: north-east to the high place, south to the ridge road and Gibeah
FOLD = (104.0, 44.0)          # a shepherd's fold in the fields below, off the path


def street_z(x):  # base script
    if x <= 18:
        return 0.0
    if x <= 58:
        return -(x - 18) * 0.1
    return -4.0 - min(x - 58, 160) * 0.08


def zr(x, y):
    """Ground outside the gate: the base's slope, and the high place hill (a sphere scaled 30, 30, 12 at z -14)."""
    z = street_z(x) - .02
    d = math.hypot(x - ALTAR[0], y - ALTAR[1])
    if d < 30:
        z = max(z, -14 + 12 * math.sqrt(1 - (d / 30) ** 2))
    return z


def man(name, h, x, y, face, col, dz=0.0, **kw):
    return mannequin(name, h, x, y, face, col, z=zr(x, y) + dz, **kw)


def face_to(x, y, tx, ty):
    return math.degrees(math.atan2(ty - y, tx - x))


def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


# ---------------------------------------------------------------- the hall (lishkah) on the high place
use(site)
ZT = -2.3                                    # the levelled top
HX0, HX1, HY0, HY1, T = 171.4, 182.6, -13.1, -6.9, .6    # outside walls; inside 10.0 x 5.0 m; the door faces the altar
HCY = (HY0 + HY1) / 2
box("HP_levelled_top", 155, 184.5, -17.5, -3.5, -9, ZT, "bedrock")
DOOR_Y, DOOR_W, DOOR_H = HCY, 1.0, 1.8
for lo, hi, m in ((ZT, ZT + 1.0, "fieldstone"), (ZT + 1.0, ZT + 2.6, "mud_plaster")):
    wall(f"Hall_N_{m}", HX0, HX1, HY0, HY0 + T, lo, hi, "x", m)
    wall(f"Hall_S_{m}", HX0, HX1, HY1 - T, HY1, lo, hi, "x", m)
    wall(f"Hall_E_{m}", HY0 + T, HY1 - T, HX1 - T, HX1, lo, hi, "y", m)
    wall(f"Hall_W_{m}", HY0 + T, HY1 - T, HX0, HX0 + T, lo, hi, "y", m,
         [(DOOR_Y - DOOR_W / 2, DOOR_Y + DOOR_W / 2, ZT, ZT + DOOR_H)])
box("Hall_lintel", HX0 - .05, HX0 + T + .05, DOOR_Y - .8, DOOR_Y + .8, ZT + DOOR_H, ZT + DOOR_H + .2, "wood")
IX0, IX1, IY0, IY1 = HX0 + T, HX1 - T, HY0 + T, HY1 - T
MIDX = (IX0 + IX1) / 2
for k, x in enumerate((MIDX - 2.4, MIDX + 2.4)):  # two posts carry the ridge beam over the 5 m span
    box(f"Hall_post{k}", x - .12, x + .12, HCY - .12, HCY + .12, ZT, ZT + 2.4, "wood")
box("Hall_ridge_beam", IX0, IX1, HCY - .15, HCY + .15, ZT + 2.4, ZT + 2.6, "wood")
for k, (x0, x1) in enumerate(((IX0, MIDX - .4), (MIDX + .4, IX1))):  # roof with a smoke hole over the hearth
    box(f"Hall_roof{k}", x0, x1, HY0, HY1, ZT + 2.6, ZT + 2.9, "clay_roof")
box("Hall_roof_N_of_hole", MIDX - .4, MIDX + .4, HY0, HCY - .4, ZT + 2.6, ZT + 2.9, "clay_roof")
box("Hall_roof_S_of_hole", MIDX - .4, MIDX + .4, HCY + .4, HY1, ZT + 2.6, ZT + 2.9, "clay_roof")
HEARTH = (MIDX, HCY)
cyl("Hall_hearth", *HEARTH, ZT, .12, .55, "charred")
sphere("Hearth_flame", HEARTH[0], HEARTH[1], ZT + .25, .18, "flame")
BH, BD = .45, .45
SEATS = []
box("Bench_N", IX0, IX1, IY0, IY0 + BD, ZT, ZT + BH, "fieldstone")
box("Bench_S", IX0, IX1, IY1 - BD, IY1, ZT, ZT + BH, "fieldstone")
box("Bench_E", IX1 - BD, IX1, IY0 + BD, IY1 - BD, ZT, ZT + BH, "fieldstone")
x = IX0 + .5
while x < IX1 - BD - .3:
    SEATS += [(x, IY0 + BD / 2 + .15, 90), (x, IY1 - BD / 2 - .15, -90)]
    x += .6
y = IY0 + BD + .4
while y < IY1 - BD - .3:
    SEATS.append((IX1 - BD / 2 - .15, y, 180))
    y += .6
HEAD = (IX1 - BD / 2 - .15, HCY)       # the chief place: the middle of the east bench, the far end from the door
# the cook's place outside: three-stone fires and pots by the north-west corner
for k in range(3):
    cyl(f"Cook_fire{k}", 164.5 + k * 1.6, -16.0, ZT, .15, .35, "charred")
    cyl(f"Cook_pot{k}", 164.5 + k * 1.6, -16.0, ZT + .15, .35, .3, "pottery", r_top=.22)
box("Cook_board", 168.8, 170.0, -16.3, -15.7, ZT, ZT + .8, "wood")

# ---------------------------------------------------------------- the path down from the gate, the fold, the fork
PATH = [GATE, ANOINT, (90.0, 22.0), FORK]
GROUND = bpy.data.objects["Ground"]


def ribbon(name, pts, w=1.25):
    """A trodden path laid on the ground itself, one smooth strip: a little crowned, two worn lines, edges running out into the field."""
    S = [Vector(lerp(a, b, k / max(1, round(math.dist(a, b))))) for a, b in zip(pts, pts[1:]) for k in range(max(1, round(math.dist(a, b))))] + [Vector(pts[-1])]
    for _ in range(12):  # round off the corners
        S = [S[0]] + [(p + q * 2 + r) / 4 for p, q, r in zip(S, S[1:], S[2:])] + [S[-1]]
    V = []
    for i, p in enumerate(S):
        d = (S[min(i + 1, len(S) - 1)] - S[max(i - 1, 0)]).normalized()
        for j in range(11):
            o = (j / 5 - 1) * w * (1 + .18 * noise.noise((i * .21, j // 6, 4)))
            x, y = p.x - d.y * o, p.y + d.x * o
            hit, loc, *_ = GROUND.ray_cast((x, -y, 50), (0, 0, -1))
            u = abs(j / 5 - 1)
            V.append((x, -y, (loc.z if hit else zr(x, y)) + .05 - .10 * u ** 4 - .02 * math.exp(-((u - .4) / .16) ** 2) + .012 * noise.noise((x * 1.4, y * 1.4, 7))))
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], [(i * 11 + j, i * 11 + j + 1, i * 11 + j + 12, i * 11 + j + 11) for i in range(len(S) - 1) for j in range(10)])
    me.materials.append(C.mat("trodden")); me.shade_smooth(); me.update()
    if me.polygons[0].normal.z < 0: me.flip_normals()
    return C._link(bpy.data.objects.new(name, me))


ribbon("Path", PATH)
for name, end in (("Path_to_high_place", (150.0, -6.0)), ("Path_south", (150.0, 90.0))):  # the two branches at the fork
    ribbon(name, [FORK, end], 1.1)
for k in range(28):  # the last compound walls the path drops below (south of the gate), and the fold's ring wall
    a = k * 2 * math.pi / 28
    if 0.2 < a < 0.75:
        continue  # its gate, toward the path
    fx, fy = FOLD[0] + 5 * math.cos(a), FOLD[1] + 5 * math.sin(a)
    box(f"Fold_wall{k:02d}", fx - .6, fx + .6, fy - .6, fy + .6, zr(fx, fy) - .2, zr(fx, fy) + 1.1, "fieldstone")
box("Fold_thorn_top", FOLD[0] - 5.2, FOLD[0] - 4.6, FOLD[1] - 3, FOLD[1] + 3, zr(*FOLD) + 1.1, zr(*FOLD) + 1.5, "brush")
box("Edge_compound_wall", 59.0, 66.0, 21.0, 21.8, zr(62, 21) - .5, zr(62, 21) + 2.0, "fieldstone")

# ---------------------------------------------------------------- Day C, late morning: preparations, the cook
use(morn)
man("Samuel_at_hall_door", H["samuel"], HX0 - 2.0, DOOR_Y - .4, 0, "samuel", dz=ZT - zr(HX0 - 2.0, DOOR_Y))
man("Cook_at_hall_door", H["cook"], HX0 - .9, DOOR_Y + .7, 200, "cook", dz=ZT - zr(HX0 - .9, DOOR_Y))
for k, (x, y) in enumerate([(158.0, -15.0), (163.0, -5.0), (156.5, -8.0)]):
    man(f"Wood_carrier{k}", random.uniform(1.6, 1.7), x, y, face_to(x, y, 164.5, -16), "avg", dz=ZT - zr(x, y), bow_deg=10)
sphere("Tethered_animal", 158.0, -9.0, ZT + .55, .3, "animal", scale=(1.8, .8, 1))

# ---------------------------------------------------------------- Day C, early afternoon: washing at the door
use(wash)
man("Saul_at_door_wash", H["saul"], HX0 - .9, DOOR_Y, 0, "saul", dz=ZT - zr(HX0 - .9, DOOR_Y), bow_deg=30)
man("Servant_at_door_wash", H["servant"], HX0 - 1.8, DOOR_Y + .9, 0, "servant", dz=ZT - zr(HX0 - 1.8, DOOR_Y + .9))
man("Boy_pouring", H["boy"], HX0 - 1.0, DOOR_Y - .8, 80, "boy", dz=ZT - zr(HX0 - 1.0, DOOR_Y - .8), bow_deg=25)

# ---------------------------------------------------------------- at the altar: the blessing (seen from the hall door)
use(bless)
SAM_B = (ALTAR[0] + 1.4, ALTAR[1] - 1.2)  # at the altar's north-east corner, clear of the standing stone, his back to the hall
man("Samuel_blessing", H["samuel"], *SAM_B, face_to(*SAM_B, *ALTAR), "samuel", dz=ZT - zr(*SAM_B))
for k in range(5):
    x, y = HX0 - 2.5 - k * .7, DOOR_Y + 1.6 + (k % 2) * .6
    man(f"Guest_waiting{k}", random.uniform(1.58, 1.7), x, y, face_to(x, y, *ALTAR), "guest", dz=ZT - zr(x, y))

# ---------------------------------------------------------------- the meal: thirty guests, Saul and the servant at the head
use(meal)
head_i = min(range(len(SEATS)), key=lambda i: math.dist(SEATS[i][:2], HEAD))
order = sorted(range(len(SEATS)), key=lambda i: -SEATS[i][0])  # fill from the head end back toward the door
N_GUESTS = 30
taken = set()
saul_seat = SEATS[head_i]
serv_seat = min((s for i, s in enumerate(SEATS) if i != head_i), key=lambda s: math.dist(s[:2], (HEAD[0], HEAD[1] + .6)))
for nm, h, col, s in (("Saul_chief_place", H["saul"], "saul", saul_seat), ("Servant_beside_him", H["servant"], "servant", serv_seat)):
    mannequin(nm, h, s[0], s[1], s[2], col, z=ZT + BH + .52 * h - h)
    taken.add(s)
g = 0
for i in order:
    s = SEATS[i]
    if s in taken or g >= N_GUESTS:
        continue
    h = random.uniform(1.58, 1.72)
    mannequin(f"Guest{g:02d}", h, s[0], s[1], s[2], "guest", z=ZT + BH + .52 * h - h)
    g += 1
SAM_M = (HEAD[0] - 1.3, HEAD[1] - .9)
mannequin("Samuel_standing_by_head", H["samuel"], *SAM_M, 0, "samuel", z=ZT)
COOK_M = (HEAD[0] - 1.1, HEAD[1] + .3)
mannequin("Cook_with_portion", H["cook"], *COOK_M, 0, "cook", z=ZT, bow_deg=20)
PORTION = (HEAD[0] - .55, HEAD[1] + .1, ZT + .75)
box("Portion_board", PORTION[0] - .3, PORTION[0] + .3, PORTION[1] - .2, PORTION[1] + .2, PORTION[2] - .03, PORTION[2], "wood")
sphere("Portion_leg_under_cloth", PORTION[0], PORTION[1], PORTION[2] + .08, .12, "guest", scale=(2.2, 1, .7))
box("Saul_bag_under_bench", HEAD[0] - .1, HEAD[0] + .3, HEAD[1] - .5, HEAD[1] - .2, ZT, ZT + .3, "bag")

# ---------------------------------------------------------------- Day C, mid-morning: the fold
use(fold)
BOY0 = (FOLD[0] - 6.0, FOLD[1] - 4.0)
man("Shepherd_boy", H["boy"], *BOY0, face_to(*BOY0, *GATE), "boy")
sphere("Young_animal", BOY0[0] + .5, BOY0[1] + .2, zr(*BOY0) + .45, .22, "animal", scale=(1.6, .7, .9))
man("Samuel_stops_him", H["samuel"], BOY0[0] - .9, BOY0[1] - .4, face_to(BOY0[0] - .9, BOY0[1] - .4, *BOY0), "samuel", bow_deg=12)
for k in range(12):
    a = random.uniform(0, 2 * math.pi); r = random.uniform(0, 3.8)
    x, y = FOLD[0] + r * math.cos(a), FOLD[1] + r * math.sin(a)
    sphere(f"Sheep{k}", x, y, zr(x, y) + .45, .3, "animal", scale=(1.6, .8, .9))

# ---------------------------------------------------------------- Day D, dawn: the anointing; the servant far down at the fork
use(anoint)
dirx, diry = (FORK[0] - ANOINT[0]) / math.dist(ANOINT, FORK), (FORK[1] - ANOINT[1]) / math.dist(ANOINT, FORK)
SAM_A = (ANOINT[0] + .55 * dirx, ANOINT[1] + .55 * diry)   # Samuel downhill of Saul, facing up the path to him
SAUL_A = (ANOINT[0] - .6 * dirx, ANOINT[1] - .6 * diry)  # 1.15 m apart: his bow brings his crown to Samuel
man("Samuel_anointing", H["samuel"], *SAM_A, face_to(*SAM_A, *SAUL_A), "samuel")
man("Saul_bending", H["saul"], *SAUL_A, face_to(*SAUL_A, *SAM_A), "saul", bow_deg=55)
SERV_F = (FORK[0] + .8, FORK[1] + .6)
man("Servant_waiting_at_fork", H["servant"], *SERV_F, face_to(*SERV_F, *ANOINT), "servant")

# ---------------------------------------------------------------- Day D, early morning: the fork
use(fork)
mannequin("Servant_mending_sandal", H["servant"], SERV_F[0], SERV_F[1], face_to(*SERV_F, *ANOINT), "servant", z=zr(*SERV_F) + .52 * H["servant"] - H["servant"] + .3)
box("Fork_stone", SERV_F[0] - .3, SERV_F[0] + .3, SERV_F[1] - .25, SERV_F[1] + .25, zr(*SERV_F) - .1, zr(*SERV_F) + .3, "fieldstone")
SAUL_F = (FORK[0] - 2.2, FORK[1] - 1.0)
man("Saul_at_fork_pointing", H["saul"], *SAUL_F, face_to(*SAUL_F, 150, 90), "saul")

# ---------------------------------------------------------------- cameras
use(cams)


def at(x, y, dz):
    return (x, y, zr(x, y) + dz)


def head(nm, h):
    o = bpy.data.objects[nm].location
    return (o.x, -o.y, o.z + .93 * h)


# the anointing, 02-001-008 (golden hour)
camera("A1_001_two_on_the_path_ws", at(ANOINT[0] - 1.0, ANOINT[1] + 9.0, 1.6), at(*ANOINT, 1.4), 50)
camera("A2_002_flask_ms", at(ANOINT[0] - .9 * diry * 3, ANOINT[1] + .9 * dirx * 3, 1.55), at(*ANOINT, 1.45), 50)
def posed_head(x, y, z, h, face, bow):
    """Head centre of a mannequin bowed at the hip (head() assumes it stands upright)."""
    hip, L = .53 * h, .47 * h - h / 15
    f, b = math.radians(face), math.radians(bow)
    return (x + math.cos(f) * math.sin(b) * L, y + math.sin(f) * math.sin(b) * L, z + hip + math.cos(b) * L)


SAUL_HEAD = posed_head(*SAUL_A, zr(*SAUL_A), H["saul"], face_to(*SAUL_A, *SAM_A), 55)
# Q-208: aim at the bowed crown, from Samuel's left, a little above: flask, oil on the hair, the beard below
camera("A3_004_oil_ecu", (SAUL_HEAD[0] + .75 * diry + .25 * dirx, SAUL_HEAD[1] - .75 * dirx + .25 * diry, SAUL_HEAD[2] + .3),
       (SAUL_HEAD[0], SAUL_HEAD[1], SAUL_HEAD[2] + .02), 100)
camera("A4_006_samuel_mcu", (SAUL_A[0] - .4 * dirx + .5 * diry, SAUL_A[1] - .4 * diry - .5 * dirx, zr(*SAUL_A) + 1.55), head("Samuel_anointing", H["samuel"]), 50)
A5E = (ANOINT[0] - 3.0 * dirx - 1.6 * diry, ANOINT[1] - 3.0 * diry + 1.6 * dirx)  # up the path and to the side of the pair
camera("A5_008_servant_down_the_path_135", at(*A5E, 1.8), at(*SERV_F, 1.0), 135)
# the fold, 02-032-034
camera("F1_032_boy_starts_up_ws", at(BOY0[0] + 9.0, BOY0[1] + 6.0, 1.6), at(BOY0[0] - 4, BOY0[1] - 3, 1.0), 35)
camera("F2_033_samuel_stops_him", at(BOY0[0] + 2.4, BOY0[1] + 1.4, 1.5), at(BOY0[0] - .4, BOY0[1] - .2, 1.1), 50)
camera("F3_034_follow_to_the_gate", at(BOY0[0] + 4.0, BOY0[1] + 3.0, 1.7), at(*GATE, 1.5), 50)
# the high place and the hall
camera("H1_035_high_place_ws", at(150.0, 4.0, 1.7), (164.0, -18.0, ZT + 1.2), 35)
camera("H2_036_cook_and_samuel", (HX0 - 4.5, DOOR_Y + 1.6, ZT + 1.6), (HX0 - 1.4, DOOR_Y + .1, ZT + 1.45), 35)
camera("H3_037_samuel_mcu", (HX0 - .6, DOOR_Y + .4, ZT + 1.55), head("Samuel_at_hall_door", H["samuel"]), 50)
camera("H4_038_cook_mcu", (HX0 - 2.9, DOOR_Y + .6, ZT + 1.55), head("Cook_at_hall_door", H["cook"]), 50)
camera("H5_040_through_the_door_to_the_head", (HX0 - 2.6, DOOR_Y + .2, ZT + 1.6), (HEAD[0], HEAD[1], ZT + 1.0), 35)
camera("H6_059_washing_at_the_door", (HX0 - 3.8, DOOR_Y - 2.4, ZT + 1.5), (HX0 - 1.0, DOOR_Y, ZT + .9), 35)
camera("H7_060_altar_from_the_hall_door", (IX0 + .4, DOOR_Y, ZT + 1.5), (SAM_B[0], SAM_B[1], ZT + 1.2), 85)
camera("H8_061_down_the_hall_to_the_head", (IX0 + .3, IY1 - .9, ZT + 1.7), (HEAD[0], HEAD[1] - .3, ZT + .9), 28)  # Q-208: the south side, clear of the posts
camera("H9_062_samuel_both_of_you", (SAM_M[0] - 1.6, SAM_M[1] + 1.0, ZT + 1.5), head("Samuel_standing_by_head", H["samuel"]), 50)
camera("H10_063_two_at_the_head", (HEAD[0] - 2.0, HEAD[1] + 1.4, ZT + 1.2), (HEAD[0], HEAD[1] + .3, ZT + .9), 35)
camera("H11_067_portion_ecu", (PORTION[0] + .15, PORTION[1] - 1.1, PORTION[2] + .8), (PORTION[0], PORTION[1], PORTION[2] + .06), 85)  # Q-208: from the north, clear of the cook
camera("H12_069_saul_and_servant", (HEAD[0] - 1.6, HEAD[1] + .3, ZT + 1.0), (HEAD[0], HEAD[1] + .3, ZT + 1.0), 50)
# the fork, 02-097-099
camera("K1_097_fork_ms", at(FORK[0] + 3.5, FORK[1] - 2.5, 1.5), at(FORK[0] - .5, FORK[1] - .2, 1.0), 35)
camera("TOP_site", (110, 10, 300), (110, 10, 0), 50, ortho_scale=140)
sun("Sun_EP02_dayC_late_morning", 120, 60)
sc.camera = bpy.data.objects["H8_061_down_the_hall_to_the_head"]


# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


def show(*names):
    for c in (morn, wash, bless, meal, fold, anoint, fork):
        c.hide_viewport = c.hide_render = c.name not in names
    bpy.context.view_layer.update()
    return bpy.context.evaluated_depsgraph_get()


def ray(dg, a, b, ignore=()):
    R = C.ROOT.matrix_world
    a, b = R @ Vector((a[0], -a[1], a[2])), R @ Vector((b[0], -b[1], b[2]))
    d = b - a; n, left = d.normalized(), d.length - .05
    while left > 0:
        hit, loc, nrm, idx, o, mtx = sc.ray_cast(dg, a, n, distance=left)
        if not hit:
            return False, "-"
        if not any(o.name.startswith(i) for i in ignore):
            return True, o.name
        left -= (loc - a).length + .01
        a = loc + n * .01
    return False, "-"


check("9:22: the hall seats about thirty, and two more", len(SEATS) >= 32,
      f"{len(SEATS)} places at 0.6 m on the benches of a {IX1 - IX0:.1f} × {IY1 - IY0:.1f} m hall; {g} guests seated, plus Saul and the servant")
far = max(SEATS, key=lambda s: math.dist(s[:2], (IX0, DOOR_Y)))
check("The chief place is the far end from the door", math.dist(HEAD, (IX0, DOOR_Y)) >= math.dist(far[:2], (IX0, DOOR_Y)) - .7,
      f"head of the room {math.dist(HEAD, (IX0, DOOR_Y)):.1f} m from the door (farthest seat {math.dist(far[:2], (IX0, DOOR_Y)):.1f} m)")
check("Saul stoops at the hall door", H["saul"] > DOOR_H, f"door {DOOR_H} m clear; Saul {H['saul']} m, Samuel {H['samuel']} m walks upright")
dg = show("EP02_altar_blessing")
blk, who = ray(dg, (IX0 + .4, DOOR_Y, ZT + 1.5), (SAM_B[0], SAM_B[1], ZT + 1.4), ignore=("Samuel_blessing",))
d_alt = math.dist((HX0, DOOR_Y), SAM_B)
check("060: the altar seen from the hall door, too far to hear", not blk and 8 < d_alt < 20,
      f"{d_alt:.1f} m from the door to Samuel at the altar; {'clear' if not blk else 'blocked by ' + who}")
dg = show("EP02_anointing_dawn")
blk, who = ray(dg, at(*A5E, 1.8), (SERV_F[0], SERV_F[1], zr(*SERV_F) + 1.2), ignore=("Servant_waiting",))
d_f = math.dist(ANOINT, SERV_F)
check("008: the servant far down the path, in sight", not blk and 40 < d_f < 120, f"{d_f:.0f} m down the path (a 135 mm wide shot); {'clear' if not blk else 'blocked by ' + who}")
pour = .818 * H["samuel"] + .25                      # "as far as is comfortable": the flask a little above his shoulder
crown_bow = .53 * H["saul"] + .47 * H["saul"] * math.cos(math.radians(55))
check("002/003: Saul has to bend for the oil", crown_bow < pour < H["saul"],
      f"Samuel's comfortable pour height {pour:.2f} m; Saul's crown {H['saul']} m standing, {crown_bow:.2f} m bowed 55° at the hips")
dg = show("EP02_fold_dayC")
blk, who = ray(dg, at(BOY0[0] + 4.0, BOY0[1] + 3.0, 1.7), (GATE[0], GATE[1], zr(*GATE) + 2.0), ignore=("Shepherd", "Samuel_stops", "Young"))
check("034: the town gate in sight from the fold path", not blk, f"{math.dist(BOY0, GATE):.0f} m up to the gate, {zr(*BOY0) - zr(*GATE):.1f} m climb; {'clear' if not blk else 'blocked by ' + who}")
from bpy_extras.object_utils import world_to_camera_view as w2c


def in_frame(cam_name, pt, ignore, dg):
    cam = bpy.data.objects[cam_name]
    wp = C.ROOT.matrix_world @ Vector((pt[0], -pt[1], pt[2]))
    v = w2c(sc, cam, wp)
    q = C.ROOT.matrix_world.inverted() @ cam.matrix_world.translation  # the camera in sheet coords
    blk = ray(dg, (q.x, -q.y, q.z), pt, ignore)[0]
    return 0.05 < v.x < .95 and .05 < v.y < .95 and v.z > 0, blk, v


dg = show("EP02_anointing_dawn")
ok, blk, v = in_frame("A3_004_oil_ecu", SAUL_HEAD, ("Saul_bending",), dg)
check("004/007: the oil insert holds Saul's bowed head", ok and not blk, f"head at ({v.x:.2f}, {v.y:.2f}) of the frame, {v.z:.2f} m away; {'clear' if not blk else 'blocked'}")
dg = show("EP02_hall_meal")
ok, blk, v = in_frame("H11_067_portion_ecu", (PORTION[0], PORTION[1], PORTION[2] + .06), ("Portion",), dg)
check("067: the portion on its board fills the insert", ok and not blk, f"at ({v.x:.2f}, {v.y:.2f}), {v.z:.2f} m; {'clear' if not blk else 'blocked'}")
sv = bpy.data.objects["Servant_beside_him"].location
svh = (sv.x, -sv.y, sv.z + .93 * H["servant"])
ok, blk, v = in_frame("H8_061_down_the_hall_to_the_head", svh, ("Servant_beside",), dg)
check("061: the servant beside Saul is seen down the hall", ok and not blk, f"his head at ({v.x:.2f}, {v.y:.2f}); {'clear' if not blk else 'blocked'}")
show()
finish(sc, __file__, ["TOP_site", "A1_001_two_on_the_path_ws", "A5_008_servant_down_the_path_135", "F1_032_boy_starts_up_ws",
                      "F3_034_follow_to_the_gate", "H1_035_high_place_ws", "H2_036_cook_and_samuel", "H6_059_washing_at_the_door",
                      "H7_060_altar_from_the_hall_door", "H8_061_down_the_hall_to_the_head", "H10_063_two_at_the_head",
                      "K1_097_fork_ms", "A3_004_oil_ecu", "H11_067_portion_ecu"], "ramah_ep02",
       views={"TOP_site": ["EP02_anointing_dawn", "EP02_fold_dayC"], "A1_001_two_on_the_path_ws": ["EP02_anointing_dawn"],
              "A5_008_servant_down_the_path_135": ["EP02_anointing_dawn"], "F1_032_boy_starts_up_ws": ["EP02_fold_dayC"],
              "F3_034_follow_to_the_gate": ["EP02_fold_dayC"], "H1_035_high_place_ws": ["EP02_hall_morning"],
              "H2_036_cook_and_samuel": ["EP02_hall_morning"], "H6_059_washing_at_the_door": ["EP02_hall_wash", "EP02_hall_meal"],
              "H7_060_altar_from_the_hall_door": ["EP02_altar_blessing"], "H8_061_down_the_hall_to_the_head": ["EP02_hall_meal"],
              "H10_063_two_at_the_head": ["EP02_hall_meal"], "K1_097_fork_ms": ["EP02_fork_dayD"],
              "A3_004_oil_ecu": ["EP02_anointing_dawn"], "H11_067_portion_ecu": ["EP02_hall_meal"]})
