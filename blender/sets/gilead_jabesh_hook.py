"""The Ep 2 end hook east of the Jordan (4QSam-a; 1 Sam 11:1): a Gadite upland village at dusk, and Jabesh-gilead
(Tell el-Maqlub) at night and at dawn (bible/sets/gilead-jabesh-hook.md). Episode 2, shots 02-275 to 02-281.

Run:  blender -b --factory-startup --python blender/sets/gilead_jabesh_hook.py -- [--previews]
Plan coords: x east, y south (page down), metres. Two patches in one file:
  V (around x -1500): a stony upland village of Gad, the line of men, Nahash's stool by the fire
  J (origin):         Jabesh on its hill above a bend of the Wadi Yabis; the wall, the south-east gate;
                      Nahash's tent on the slope opposite, across the wadi to the east
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector

random.seed(11)
C.PALETTE.update(grass=(0.42, 0.45, 0.28), ammon=(0.45, 0.30, 0.22), nahash=(0.70, 0.55, 0.25), goathair=(0.12, 0.10, 0.09),
                 flame=(1.0, 0.55, 0.20), refugee=(0.55, 0.50, 0.42), water=(0.10, 0.12, 0.14), oleander=(0.30, 0.42, 0.22))
sc = reset("Gilead_Jabesh_Hook")
set_root("GILEAD_root", 0)
ground = collection("SET_ground")
town = collection("SET_jabesh")
vil = collection("V_dusk_line", hide=True)
gate_n = collection("J_night_arrival", hide=True)
dawn = collection("J_dawn_army", hide=True)
cams = collection("CAMERAS")
VX = -1500.0
H = {"nahash": 1.86, "avg": 1.66}


def zj(x, y):
    """Jabesh: an oval summit (140 x 90 m) at z 0 with the wall on its edge; slopes falling about 28 % to the
    wadi 60 m lower on the south and west (the bend); the far side of the wadi rising again to the east."""
    e = math.hypot(x / 70, y / 45)
    z = 0.0 if e < 1 else -min(60.0, (e - 1) * 55 * 0.28 * 1.6)
    if x > 180:  # the slope opposite, east across the side valley, rising toward the upland
        z = max(z, -60 + (x - 180) * 0.18)
    return z


def zv(x, y):
    """The Gadite village: stony upland, gently sloping."""
    return 0.02 * (x - VX) + 0.6 * math.sin(y / 19) + 0.4 * math.sin((x - VX) / 13)


def man_v(name, h, x, y, face, col, **kw):
    return mannequin(name, h, x, y, face, col, z=zv(x, y), **kw)


def man_j(name, h, x, y, face, col, dz=0.0, **kw):
    return mannequin(name, h, x, y, face, col, z=zj(x, y) + dz, **kw)


def face_to(x, y, tx, ty):
    return math.degrees(math.atan2(ty - y, tx - x))


# ---------------------------------------------------------------- ground
use(ground)
heightfield("Jabesh_ground", -400, 700, -350, 350, 176, 112, zj, "grass")
heightfield("Village_ground", VX - 90, VX + 90, -90, 90, 60, 60, zv, "grass")
for k in range(40):  # the Yabis below the town: a stream line with oleander
    a = math.radians(100 + k * 4.5)
    x, y = 130 * math.cos(a) * 1.4, 130 * math.sin(a) * .95 + 40
    cyl(f"Yabis_{k}", x, y, zj(x, y) - .3, .35, 3.0, "water", segs=8)
    if k % 3 == 0:
        sphere(f"Oleander_{k}", x + 4, y + 3, zj(x + 4, y + 3) + 1.2, 1.6, "oleander", scale=(1, 1, .7))
for k in range(25):  # oak park on the slopes behind the town
    x, y = random.uniform(-380, -120), random.uniform(-330, 330)
    sphere(f"Oak_park_{k}", x, y, zj(x, y) + 4, random.uniform(3, 5), "leaf", scale=(1, 1, .6))

# ---------------------------------------------------------------- Jabesh: wall on the summit's edge, a gate on the south-east
use(town)
GATE_A = 60.0   # degrees, sheet angle (south-east)
for k in range(360):  # 2.5 m blocks every degree: a continuous wall about 2.5 m thick, 5 m high
    if abs((k - GATE_A + 180) % 360 - 180) < 5:
        continue  # the gate passage
    am = math.radians(k)
    x, y = 70 * math.cos(am), 45 * math.sin(am)
    box(f"Wall_{k:03d}", x - 1.25, x + 1.25, y - 1.25, y + 1.25, -2.0, 5.0, "fieldstone")
gx, gy = 70 * math.cos(math.radians(GATE_A)), 45 * math.sin(math.radians(GATE_A))
for s in (-1, 1):  # a tower each side of the passage
    am = math.radians(GATE_A + s * 7.5)
    tx, ty = 70 * math.cos(am), 45 * math.sin(am)
    box(f"Gate_tower{s:+d}", tx - 2.2, tx + 2.2, ty - 2.2, ty + 2.2, -2.0, 6.0, "fieldstone")
for k in range(16):
    a = random.uniform(0, 2 * math.pi); r = random.uniform(0, .8)
    x, y = 62 * r * math.cos(a), 38 * r * math.sin(a)
    house_walls(f"JH{k:02d}", x - 4, x + 4, y - 3.5, y + 3.5, .6, 2.5)
    roof_slab(f"JH{k:02d}", x - 4, x + 4, y - 3.5, y + 3.5, top=2.5)
WALK = (70 * 1.01 * math.cos(math.radians(15)), 45 * 1.01 * math.sin(math.radians(15)))  # on the wall top at the east end

# ---------------------------------------------------------------- V: the Gadite village at dusk; the line; Nahash by the fire
use(ground)
for k in range(9):
    a = random.uniform(0, 2 * math.pi); r = random.uniform(18, 40)
    x, y = VX + r * math.cos(a), r * math.sin(a)
    if x > VX + 5 and abs(y) < 14:
        continue  # keep the fire ground open
    z = zv(x, y)
    box(f"V_house{k}", x - 3.5, x + 3.5, y - 3, y + 3, z - .5, z + 2.3, "fieldstone")
    box(f"V_house{k}_roof", x - 3.6, x + 3.6, y - 3.1, y + 3.1, z + 2.3, z + 2.6, "clay_roof")
use(vil)
FIRE = (VX + 10.0, 0.0)
cyl("V_fire", *FIRE, zv(*FIRE), .3, .7, "charred")
sphere("V_fire_flame", FIRE[0], FIRE[1], zv(*FIRE) + .5, .35, "flame")
STOOL = (FIRE[0] - 2.4, -1.2)
box("V_stool", STOOL[0] - .25, STOOL[0] + .25, STOOL[1] - .25, STOOL[1] + .25, zv(*STOOL), zv(*STOOL) + .45, "wood")
mannequin("V_nahash_on_stool", H["nahash"], *STOOL, face_to(*STOOL, FIRE[0] + 9, 0), "nahash", z=zv(*STOOL) + .45 + .52 * H["nahash"] - H["nahash"])
LINE_X = FIRE[0] + 9.0
for k in range(9):
    y = -6.0 + k * 1.5
    man_v(f"V_gad_man{k}", random.uniform(1.6, 1.7), LINE_X, y, 180, "avg")
for k in range(8):
    y = -6.5 + k * 1.9
    man_v(f"V_ammonite{k}", 1.72, LINE_X - 2.2 + (k % 2) * 4.4, y, 0 if k % 2 == 0 else 180, "ammon")
WIT = (FIRE[0] - 34.0, 22.0)
for k in range(5):
    man_v(f"V_witness{k}", random.uniform(1.5, 1.7), WIT[0] + k * .9, WIT[1] + (k % 2) * .7, face_to(*WIT, LINE_X, 0), "refugee")

# ---------------------------------------------------------------- J night: the seven thousand reach the gate by torchlight
use(gate_n)
out_x, out_y = math.cos(math.radians(GATE_A)), math.sin(math.radians(GATE_A))
for k in range(30):
    d = 4 + k * 1.3 + random.uniform(-.4, .4)
    x, y = gx + d * out_x * 1.05 + random.uniform(-1.6, 1.6), gy + d * out_y * .75 + random.uniform(-1.6, 1.6)
    man_j(f"J_refugee{k:02d}", random.uniform(1.58, 1.72), x, y, face_to(x, y, gx, gy), "refugee", bow_deg=random.choice((0, 10, 20)))
for k, (dx, dy) in enumerate([(-2.0, -1.0), (2.0, 1.0), (-3.0, 4.0), (6.0, 6.0)]):
    x, y = gx + dx, gy + dy
    cyl(f"J_torch{k}", x, y, zj(x, y), 2.0, .04, "wood")
    sphere(f"J_torch{k}_flame", x, y, zj(x, y) + 2.1, .14, "flame")
man_j("J_gatekeeper", 1.68, gx - 1.0 * out_x, gy - 1.0 * out_y, GATE_A, "kish")

# ---------------------------------------------------------------- J dawn: the army round the hill; Nahash's stool outside his tent
use(dawn)
TENT = (330.0, 70.0)
zt = zj(*TENT)
box("J_nahash_tent", TENT[0] - 3, TENT[0] + 4, TENT[1] - 2.5, TENT[1] + 2.5, zt - .3, zt + 2.2, "goathair")
NSTOOL = (TENT[0] - 4.2, TENT[1])
box("J_nahash_stool", NSTOOL[0] - .25, NSTOOL[0] + .25, NSTOOL[1] - .25, NSTOOL[1] + .25, zj(*NSTOOL), zj(*NSTOOL) + .45, "wood")
mannequin("J_nahash_on_stool", H["nahash"], *NSTOOL, face_to(*NSTOOL, 0, 0), "nahash", z=zj(*NSTOOL) + .45 + .52 * H["nahash"] - H["nahash"])
n_tents = 0
for k in range(80):
    a = math.radians(random.uniform(-40, 140)); r = random.uniform(150, 260)
    x, y = r * math.cos(a) * 1.3, r * math.sin(a)
    if math.hypot(x - TENT[0], y - TENT[1]) < 15:
        continue
    box(f"J_army_tent{k}", x - 2, x + 2, y - 1.5, y + 1.5, zj(x, y) - .3, zj(x, y) + 1.6, "goathair")
    n_tents += 1
for k in range(60):
    a = math.radians(random.uniform(-30, 130)); r = random.uniform(120, 170)
    x, y = r * math.cos(a) * 1.3, r * math.sin(a)
    man_j(f"J_ammonite{k:02d}", 1.72, x, y, face_to(x, y, 0, 0), "ammon")

# ---------------------------------------------------------------- cameras
use(cams)


def at_j(x, y, dz):
    return (x, y, zj(x, y) + dz)


def at_v(x, y, dz):
    return (x, y, zv(x, y) + dz)


camera("V1_275_the_line_at_the_firelight", at_v(FIRE[0] - 9.0, -9.0, 1.6), at_v(LINE_X, 0, 1.2), 50)
camera("V2_276_nahash_by_the_fire", at_v(STOOL[0] + 3.6, STOOL[1] + 1.4, 1.2), (STOOL[0], STOOL[1], zv(*STOOL) + 1.3), 50)
camera("V3_277_the_fire_ecu", at_v(FIRE[0] - 1.4, .6, .55), at_v(*FIRE, .35), 85)
camera("V4_278_witnesses_at_a_distance", at_v(WIT[0] - 4.0, WIT[1] + 3.0, 1.6), at_v(LINE_X, 0, 1.2), 135)
camera("J1_279_through_the_gate_by_torchlight", (gx - 7.0 * out_x, gy - 7.0 * out_y * .7, zj(gx, gy) + 1.6), at_j(gx + 10 * out_x, gy + 8 * out_y, 1.2), 35)
camera("J2_280_jabesh_at_night_ews", at_j(520.0, 260.0, 2.0), at_j(20.0, 10.0, 3.0), 135)
camera("J3_281_from_the_wall_at_dawn", (WALK[0], WALK[1], 5.0 + 1.6), at_j(*NSTOOL, 1.0), 50)
camera("TOP_jabesh", (60, 0, 600), (60, 0, 0), 50, ortho_scale=900)
sun("Sun_jabesh_dawn", 75, 3)
sc.camera = bpy.data.objects["J3_281_from_the_wall_at_dawn"]


# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


def show(*names):
    for c in (vil, gate_n, dawn):
        c.hide_viewport = c.hide_render = c.name not in names
    bpy.context.view_layer.update()
    return bpy.context.evaluated_depsgraph_get()


def ray(dg, a, b, ignore=()):
    a = Vector((a[0], -a[1], a[2])); b = Vector((b[0], -b[1], b[2]))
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


dg = show("J_dawn_army")
e = (WALK[0], WALK[1], 5.0 + 1.6)
blk, who = ray(dg, e, at_j(*NSTOOL, 1.0), ignore=("J_nahash", "Wall_01", "Wall_00"))
d_n = math.dist(WALK, NSTOOL)
check("281: Nahash on his stool in sight from the wall at dawn", not blk, f"{d_n:.0f} m; {'clear' if not blk else 'blocked by ' + who}")
check("281: he looks up at the town", zj(*NSTOOL) < -20, f"his stool {-zj(*NSTOOL):.0f} m below the town's floor, {-zj(*NSTOOL) + 5:.0f} m below the wall walk")
check("Jabesh is a small walled hilltop town", .8 < math.pi * 70 * 45 / 10000 < 3.5, f"about {math.pi * 70 * 45 / 10000:.1f} ha inside the wall (the size is ours); the wadi {-zj(0, 120):.0f} m below on the south; {n_tents} enemy tents round the hill")
dg = show("J_night_arrival")
blk, who = ray(dg, at_j(520.0, 260.0, 2.0), at_j(gx + 3 * out_x, gy + 3 * out_y, 2.1), ignore=("J_torch", "J_refugee"))
check("280: the torches at the gate in sight from across the valley", not blk, f"{math.dist((520, 260), (gx, gy)):.0f} m; {'clear' if not blk else 'blocked by ' + who}")
d_w = math.dist(WIT, (LINE_X, 0))
check("278: the witnesses are at a distance", d_w > 30, f"{d_w:.0f} m from the line (YT: no contact, no wound on screen)")
show()
finish(sc, __file__, ["V1_275_the_line_at_the_firelight", "V2_276_nahash_by_the_fire", "V4_278_witnesses_at_a_distance",
                      "J1_279_through_the_gate_by_torchlight", "J2_280_jabesh_at_night_ews", "J3_281_from_the_wall_at_dawn", "TOP_jabesh"],
       "gilead_ep02",
       views={"V1_275_the_line_at_the_firelight": ["V_dusk_line"], "V2_276_nahash_by_the_fire": ["V_dusk_line"],
              "V4_278_witnesses_at_a_distance": ["V_dusk_line"], "J1_279_through_the_gate_by_torchlight": ["J_night_arrival"],
              "J2_280_jabesh_at_night_ews": ["J_night_arrival"], "J3_281_from_the_wall_at_dawn": ["J_dawn_army"],
              "TOP_jabesh": ["J_dawn_army"]})
