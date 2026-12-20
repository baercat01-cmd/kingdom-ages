"""The roads of Ep 2 (bible/sets/benjamin-road-stations.md): five stations, each its own patch of ground, 500 m apart.
  R (x 0)     Rachel's pillar on the plateau road, Day D mid-morning      02-100 to 02-106, 02-110 to 02-117
  G (x 500)   a roadside, generations earlier (Gen 35:16-20)              02-107 to 02-109
  O (x 1000)  the oak of Tabor on a ridge road, late morning              02-118 to 02-126
  W (x 1500)  a terrace wall by the road, midday                          02-127 to 02-138
  M (x 2000)  the road south from Mizpah to Gibeah, evening              02-262 to 02-272
Run:  blender -b --factory-startup --python blender/sets/benjamin_road_stations.py -- [--previews]
Plan coords: x east, y south (page down), metres; every station's road runs north-south along its own x.
Saul walks south (toward Gibeah) on every station but G. The stations are generic plateau ground, not mapped
sites: the route on the map is the What's Real map's job (Rachel's tomb north, on Saul's road; Q1).
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector

random.seed(35)
C.PALETTE.update(grass=(0.47, 0.46, 0.30), uncle=(0.55, 0.35, 0.65), jonathan=(0.95, 0.55, 0.15), donkey=(0.42, 0.38, 0.34),
                 camel=(0.62, 0.50, 0.36), bag=(0.86, 0.82, 0.70), lichen=(0.55, 0.60, 0.40), bread=(0.80, 0.62, 0.35),
                 kid=(0.25, 0.22, 0.20), woman=(0.80, 0.45, 0.60), wine=(0.35, 0.22, 0.15))
sc = reset("Benjamin_Road_Stations")
set_root("ROADS_root", 0)
ground = collection("SET_ground")
rach = collection("R_rachel_day", hide=True)
gen_b = collection("G_birth", hide=True)
gen_g = collection("G_grave", hide=True)
oak = collection("O_oak_meeting", hide=True)
wallc = collection("W_wall_bread", hide=True)
home = collection("M_road_home", hide=True)
cams = collection("CAMERAS")
H = {"saul": 1.98, "servant": 1.58, "uncle": 1.68, "jonathan": 1.72, "avg": 1.65}
X = {"R": 0.0, "G": 500.0, "O": 1000.0, "W": 1500.0, "M": 2000.0}


def zl(x, y):
    """Plateau ground: a gentle rise to the east of each road, small swells; G has a shallow wadi; W has terraces."""
    sx = x - X[min(X, key=lambda k: abs(x - X[k]))]
    z = 0.035 * sx + 0.4 * math.sin(y / 23.0) + 0.3 * math.sin(sx / 17.0)
    if abs(x - X["G"]) < 200:
        z -= 3.0 * math.exp(-((sx + 30) / 18) ** 2)
    if abs(x - X["W"]) < 200 and sx < -1.9:
        z += 0.55 + 1.4 * max(0, math.floor((-sx - 1.9) / 6))  # terraces stepping up to the west of the road
    return z


def man(name, h, x, y, face, col, dz=0.0, **kw):
    return mannequin(name, h, x, y, face, col, z=zl(x, y) + dz, **kw)


def seated(name, h, x, y, face, col, seat=0.0):
    return mannequin(name, h, x, y, face, col, z=zl(x, y) + seat + .52 * h - h)


def face_to(x, y, tx, ty):
    return math.degrees(math.atan2(ty - y, tx - x))


def donkey(name, x, y, face=90, load=True):
    a = math.radians(face); dx, dy = math.cos(a), math.sin(a)
    z = zl(x, y)
    box(f"{name}_body", x - .5 * abs(dx) - .18 * abs(dy), x + .5 * abs(dx) + .18 * abs(dy),
        y - .5 * abs(dy) - .18 * abs(dx), y + .5 * abs(dy) + .18 * abs(dx), z + .55, z + 1.05, "donkey")
    sphere(f"{name}_head", x + .65 * dx, y + .65 * dy, z + 1.15, .14, "donkey", scale=(1.6, .8, .9))
    if load:
        box(f"{name}_load", x - .35, x + .35, y - .35, y + .35, z + 1.05, z + 1.4, "bag")


# ---------------------------------------------------------------- ground and roads
use(ground)
for k, x0 in X.items():
    heightfield(f"Ground_{k}", x0 - 90, x0 + 90, -90, 90 if k != "M" else 140, 72, 72 if k != "M" else 92, zl, "grass")
    for j in range(46 if k != "M" else 58):
        y = -88 + j * 4
        cyl(f"Road_{k}_{j}", x0, y, zl(x0, y) - .2, .23, 1.5, "bedrock", segs=8)

# ---------------------------------------------------------------- R: Rachel's pillar [DOC Gen 35:20, 1 Sam 10:2]
PIL = (X["R"] + 2.6, 0.0)
zp = zl(*PIL)
box("Rachel_pillar", PIL[0] - .28, PIL[0] + .28, PIL[1] - .22, PIL[1] + .22, zp - .3, zp + 2.2, "limestone")
box("Rachel_pillar_lichen_N", PIL[0] - .29, PIL[0] + .29, PIL[1] - .24, PIL[1] - .22, zp + .3, zp + 2.0, "lichen")
for j in range(14):  # the socket of small stones, and the heap travellers add to
    a = j * 2 * math.pi / 14; r = random.uniform(.45, 1.1)
    sphere(f"Rachel_heap{j}", PIL[0] + r * math.cos(a), PIL[1] + r * math.sin(a), zp + .1, random.uniform(.12, .22), "fieldstone")
use(rach)
donkey("R_donkey", PIL[0] + 1.8, 2.4, 90)
man("R_man_tying_load", H["avg"], PIL[0] + 1.6, 1.8, 60, "avg", bow_deg=15)
EAT = (PIL[0] + 1.25, 1.25)  # Q-208: beside the man tying the load, within elbow reach, so one can nudge the other
seated("R_man_eating", 1.66, *EAT, face_to(*EAT, X["R"], -4), "kish", seat=.35)
box("R_eating_stone", EAT[0] - .25, EAT[0] + .25, EAT[1] - .25, EAT[1] + .25, zl(*EAT) - .1, zl(*EAT) + .35, "fieldstone")
SAUL_R = (X["R"] + .5, -1.8)
man("R_saul_slowing", H["saul"], *SAUL_R, face_to(*SAUL_R, *PIL), "saul")
man("R_servant", H["servant"], X["R"] - .6, -3.6, 90, "servant")
box("R_bag_on_saul", SAUL_R[0] - .25, SAUL_R[0] + .15, SAUL_R[1] + .1, SAUL_R[1] + .35, zl(*SAUL_R) + .95, zl(*SAUL_R) + 1.3, "bag")

# ---------------------------------------------------------------- G: a roadside generations earlier [DOC Gen 35:16-20]
GX = X["G"]
use(gen_b)
box("G_mat", GX + 3.0, GX + 4.8, 2.0, 3.0, zl(GX + 3.9, 2.5), zl(GX + 3.9, 2.5) + .04, "straw")
mannequin("G_woman_in_labour", 1.58, GX + 3.9, 2.5, 180, "woman", z=zl(GX + 3.9, 2.5) + .2 - 1.58 + .45, bow_deg=-35)
seated("G_midwife_kneeling", 1.56, GX + 3.2, 3.3, face_to(GX + 3.2, 3.3, GX + 3.9, 2.5), "avg", seat=.25)
seated("G_woman_holding_her", 1.58, GX + 4.7, 2.2, face_to(GX + 4.7, 2.2, GX + 3.9, 2.5), "woman")
for j in range(6):
    donkey(f"G_caravan_donkey{j}", GX - .3, -6 - j * 2.2, 90)
for j, y in enumerate((-20.0, -23.5)):
    z = zl(GX, y)
    box(f"G_camel{j}_body", GX - .45, GX + .45, y - .9, y + .9, z + 1.3, z + 2.0, "camel")
    box(f"G_camel{j}_neck", GX - .15, GX + .15, y + .8, y + 1.4, z + 1.8, z + 2.6, "camel")
man("G_jacob_waiting", 1.72, GX + 1.6, 0.4, face_to(GX + 1.6, .4, GX + 3.9, 2.5), "kish")
for j in range(4):
    man(f"G_household{j}", random.uniform(1.55, 1.7), GX - 1.2 + j * .6, -2.5 - j * .4, 60, "avg")
use(gen_g)
GRAVE = (GX + 3.9, 2.5)
box("G_grave_heap", GRAVE[0] - .9, GRAVE[0] + .9, GRAVE[1] - .5, GRAVE[1] + .5, zl(*GRAVE) - .1, zl(*GRAVE) + .45, "fieldstone")
box("G_new_pillar", GRAVE[0] + .9, GRAVE[0] + 1.3, GRAVE[1] - .2, GRAVE[1] + .15, zl(*GRAVE) - .3, zl(*GRAVE) + 1.9, "limestone")
man("G_jacob_setting_stone", 1.72, GRAVE[0] + 1.7, GRAVE[1] + .4, face_to(GRAVE[0] + 1.7, GRAVE[1] + .4, GRAVE[0] + 1.1, GRAVE[1]), "kish", bow_deg=25)

# ---------------------------------------------------------------- O: the oak of Tabor [DOC 10:3-4]
OX = X["O"]
OAK = (OX + 5.0, 0.0)
use(ground)
zo = zl(*OAK)
cyl("Oak_trunk", OAK[0], OAK[1], zo - .2, 4.2, .75, "wood", r_top=.55)
for j, (dx, dy, dz, r) in enumerate([(0, 0, 7.6, 7.5), (-3.5, 1.5, 6.6, 4.5), (3.0, -2.0, 6.8, 4.8), (1.0, 3.2, 6.4, 4.2)]):
    sphere(f"Oak_crown{j}", OAK[0] + dx, OAK[1] + dy, zo + dz, r, "leaf", scale=(1, 1, .55))
SUN_O = (135.0, 62.0)  # late morning, late April
use(oak)
sa, se = math.radians(SUN_O[0]), math.radians(SUN_O[1])
toward_sun = (math.sin(sa), -math.cos(sa))  # sheet coords: x east, y south
SERV_O = (OX + 1.4, -2.6)  # in the shade pool on the road side, sandal off
seated("O_servant_in_shade", H["servant"], *SERV_O, 90, "servant")
SAUL_O = (OX + .2, -.8)
man("O_saul_turning", H["saul"], *SAUL_O, 90, "saul")
for j, (dx, dy) in enumerate([(-1.0, 5.0), (.4, 5.9), (1.6, 6.8)]):  # Q-208: staggered so each load has its own silhouette
    p = (OX + dx, dy)
    man(f"O_bethel_man{j}", random.uniform(1.6, 1.68), *p, -90, ["kish", "avg", "avg"][j])
k0 = (OX - 1.0, 5.0)
for j, (dx, dz) in enumerate([(-.12, 1.15), (.12, 1.15), (.28, .95)]):  # two kids in the sling, one under his arm
    sphere(f"O_kid{j}", k0[0] + dx, k0[1] - .2, zl(*k0) + dz, .13, "kid", scale=(1.4, .8, .9))
box("O_wineskin", OX + .2, OX + .6, 6.05, 6.35, zl(OX + .4, 6.2) + 1.0, zl(OX + .4, 6.2) + 1.45, "wine")
box("O_bread_bundle", OX + 1.4, OX + 1.8, 6.65, 6.95, zl(OX + 1.6, 6.8) + 1.35, zl(OX + 1.6, 6.8) + 1.55, "bread")

# ---------------------------------------------------------------- W: the terrace wall by the road, midday
WX = X["W"]
use(ground)
box("W_terrace_wall", WX - 2.5, WX - 1.9, -14, 14, zl(WX - 2.2, 0) - .6, zl(WX, 0) + .55, "fieldstone")
use(wallc)
WS = zl(WX, 0) + .55
seated("W_saul_on_wall", H["saul"], WX - 2.2, 0.0, 0, "saul", seat=WS - zl(WX - 2.2, 0))
seated("W_servant_on_wall", H["servant"], WX - 2.2, .85, 0, "servant", seat=WS - zl(WX - 2.2, .85))
box("W_bag_between", WX - 2.4, WX - 2.0, .3, .55, WS, WS + .3, "bag")
sphere("W_loaf_half_a", WX - 1.75, .35, WS + .55, .07, "bread", scale=(1.6, 1, .5))

# ---------------------------------------------------------------- M: the road home from Mizpah, evening, walking south
MX = X["M"]
use(home)
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
rig = bpy.data.objects.new("M_walk_rig", None)
home.objects.link(rig); rig.parent = C.ROOT
walkers = [("M_saul", H["saul"], MX + .3, 0.0, "saul"), ("M_uncle", H["uncle"], MX + 1.1, -.4, "uncle"),
           ("M_jonathan", H["jonathan"], MX - .7, -1.4, "jonathan")]
for j in range(12):
    walkers.append((f"M_band{j}", random.uniform(1.6, 1.72), MX + random.uniform(-1.2, 1.2), -3.5 - j * .9, "avg"))
for nm, h, x, y, col in walkers:
    m = mannequin(nm, h, x, y, 90, col, z=zl(x, y))
    m.parent = rig
box("M_bag_on_saul", MX + .3 - .25, MX + .3 + .1, -.3, .05, zl(MX, 0) + 1.0, zl(MX, 0) + 1.35, "bag", coll=home)
bpy.data.objects["M_bag_on_saul"].parent = rig
SPEED, F_END = 1.25, 1440          # 1.25 m/s, 60 s
WALL_Y = 52.0
for f, dy in ((1, 0.0), (F_END, SPEED * F_END / 24)):
    rig.location = (0, -dy, 0)
    rig.keyframe_insert("location", frame=f)
use(ground)
box("M_wall_of_the_three", MX + 2.6, MX + 3.2, WALL_Y - 5, WALL_Y + 5, zl(MX + 2.9, WALL_Y) - .3, zl(MX + 2.9, WALL_Y) + 1.05, "fieldstone")
use(home)
for j, dy in enumerate((-1.2, 0.0, 1.3)):
    man(f"M_man_at_wall{j}", random.uniform(1.62, 1.7), MX + 3.55, WALL_Y + dy, 180, ["kish", "avg", "avg"][j], bow_deg=-5)

# ---------------------------------------------------------------- cameras
use(cams)
sc.frame_start, sc.frame_end, sc.render.fps = 1, F_END, 24


def at(x, y, dz):
    return (x, y, zl(x, y) + dz)


def head(nm, h):
    o = bpy.data.objects[nm].location
    return (o.x, -o.y, o.z + .93 * h)


R0 = X["R"]
camera("R1_100_pillar_ws", at(R0 - 7.5, 8.5, 1.6), at(R0 + 1.8, -.5, 1.3), 35)
camera("R2_101_saul_slows", at(R0 - 3.2, 1.6, 1.6), head("R_saul_slowing", H["saul"]), 50)
camera("R3_servant_mcu", at(R0 + 1.2, -2.4, 1.5), head("R_servant", H["servant"]), 50)
camera("R4_saul_mcu", at(R0 - 1.2, -3.4, 1.6), head("R_saul_slowing", H["saul"]), 50)
camera("R5_110_the_two_men", at(PIL[0] + 5.0, -2.5, 1.5), at(PIL[0] + 1.4, 1.6, 1.0), 50)  # Q-208: round the pillar from the north-east, both men and the nudge, the donkey beyond
camera("R6_112_man_at_the_tomb", at(PIL[0] + 3.2, 3.2, 1.3), head("R_man_eating", 1.66), 50)
camera("R7_113_saul_turns_cu", at(R0 + 2.2, -.9, 1.8), head("R_saul_slowing", H["saul"]), 85)
camera("R8_117_saul_goes_on", at(R0 + 4.0, 12.0, 1.7), at(R0, -2.0, 1.3), 35)
camera("G1_107_roadside_ws", at(GX + 12.0, 9.0, 1.6), at(GX + 2.5, 0.0, .8), 50)
camera("G2_108_the_man_and_the_child", at(GX + 3.0, -1.6, 1.5), head("G_jacob_waiting", 1.72), 50)
camera("G3_109_the_stone_on_the_grave", at(GX + 9.0, 6.0, 1.5), at(GRAVE[0] + 1.0, GRAVE[1], 1.0), 50)
camera("O1_118_the_oak_ws", at(OX - 26.0, -30.0, 1.6), at(OAK[0] - 1.0, OAK[1], 4.0), 35)
camera("O2_119_three_men_on_the_road", at(OX + 1.7, -3.2, 1.65), at(OX + .3, 5.9, 1.3), 50)  # Q-208: past his right shoulder
camera("O3_120_the_third_kid", at(OX + 1.6, 3.2, 1.5), at(k0[0], k0[1], 1.0), 50)
camera("O4_121_servant_mcu", at(SERV_O[0] + 1.0, SERV_O[1] + 1.4, .9), head("O_servant_in_shade", H["servant"]), 50)
camera("O5_122_man_with_the_bread", at(OX + .1, 3.4, 1.6), head("O_bethel_man2", 1.64), 50)
camera("O6_123_saul_mcu", at(OX - .3, 1.2, 1.65), head("O_saul_turning", H["saul"]), 50)
camera("O7_125_two_loaves_ecu", at(OX - 1.0, 2.2, 1.35), at(OX - .3, 2.6, 1.15), 85)
camera("W1_127_two_on_the_wall", at(WX + 2.6, .6, 1.3), at(WX - 2.2, .45, WS - zl(WX, .45) + .8), 35)
camera("W2_servant_mcu", at(WX - .8, 1.6, WS - zl(WX - .8, 1.6) + .7), head("W_servant_on_wall", H["servant"]), 50)
camera("W3_saul_mcu", at(WX - .8, -.8, WS - zl(WX - .8, -.8) + .75), head("W_saul_on_wall", H["saul"]), 50)
camera("W4_135_saul_stops_chewing_cu", at(WX - 1.1, -.3, WS - zl(WX - 1.1, -.3) + .85), head("W_saul_on_wall", H["saul"]), 85)
m1 = camera("M1_262_walking_toward_us_follow", at(MX + .6, 12.0, 1.7), at(MX + .3, 0, 1.5), 50)
m2 = camera("M2_263_lateral_track", at(MX + 6.0, 0.0, 1.6), at(MX + .3, 0, 1.4), 35)
m4 = camera("M4_265_the_uncle_beside_him", at(MX + 2.6, 2.4, 1.55), at(MX + .7, -.2, 1.6), 50)
for cam, off in ((m1, (.3, 12.0)), (m2, (5.7, 0.0)), (m4, (2.3, 2.6))):
    for f in (1, F_END):
        dy = SPEED * (f - 1) / 24
        cam.location = (MX + off[0], -(off[1] + dy), zl(MX + off[0], off[1] + dy) + 1.65)
        cam.keyframe_insert("location", frame=f)
camera("M5_268_three_at_the_wall", at(MX - 1.5, WALL_Y - 7.0, 1.6), at(MX + 3.3, WALL_Y, 1.4), 50)
camera("M6_269_man_at_the_wall_mcu", at(MX + 1.6, WALL_Y + .8, 1.6), head("M_man_at_wall1", 1.66), 50)
camera("M8_272_walking_away", at(MX - .8, WALL_Y - 4.0, 1.7), at(MX + .3, WALL_Y + 30, 1.4), 50)
camera("TOP_R", (R0, 0, 60), (R0, 0, 0), 50, ortho_scale=24)
sun("Sun_R_mid_morning", 120, 50)
sc.camera = bpy.data.objects["R1_100_pillar_ws"]


# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


def show(*names):
    for c in (rach, gen_b, gen_g, oak, wallc, home):
        c.hide_viewport = c.hide_render = c.name not in names
    bpy.context.view_layer.update()
    return bpy.context.evaluated_depsgraph_get()


def ray_hits(dg, a, b):
    a = Vector((a[0], -a[1], a[2])); b = Vector((b[0], -b[1], b[2])); d = b - a
    hit, loc, nrm, idx, o, mtx = sc.ray_cast(dg, a, d.normalized(), distance=d.length)
    return hit, (o.name if hit else "-")


check("The pillar is taller than a man", 2.2 > H["saul"], f"2.2 m against Saul's {H['saul']} m and an average man's {H['avg']} m")
dg = show("O_oak_meeting")
e = head("O_servant_in_shade", H["servant"])
e = (e[0] + .25 * toward_sun[0], e[1] + .25 * toward_sun[1], e[2] + .25)  # start just outside his head
hit, who = ray_hits(dg, e, (e[0] + 60 * toward_sun[0] * math.cos(se), e[1] + 60 * toward_sun[1] * math.cos(se), e[2] + 60 * math.sin(se)))
check("118: the servant sits in the oak's shade at late morning", hit and who.startswith("Oak"), f"the line to the sun (az {SUN_O[0]:.0f}°, el {SUN_O[1]:.0f}°) {'meets ' + who if hit else 'is open: he is in the sun'}")
d_wall = math.dist((MX + .3, WALL_Y), (MX + 3.55, WALL_Y))
f_pass = 1 + WALL_Y / SPEED * 24
check("268/269: the three at the wall are within earshot as he passes", d_wall < 4.5, f"{d_wall:.1f} m from Saul's line to the men; he passes them at frame {f_pass:.0f} ({WALL_Y / SPEED:.0f} s into the walk at {SPEED} m/s)")
from bpy_extras.object_utils import world_to_camera_view as w2c


def seen(cam, nm, h, ignore, dg):
    c = bpy.data.objects[cam].matrix_world.translation
    hd = head(nm, h)
    v = w2c(sc, bpy.data.objects[cam], Vector((hd[0], -hd[1], hd[2])))
    hit, who = False, "-"
    a = c.copy(); b = Vector((hd[0], -hd[1], hd[2])); d = b - a; n, left = d.normalized(), d.length - .12
    while left > 0:
        h_, loc, nrm, idx, o, mtx = sc.ray_cast(dg, a, n, distance=left)
        if not h_:
            break
        if not any(o.name.startswith(i) for i in ignore):
            hit, who = True, o.name; break
        left -= (loc - a).length + .01; a = loc + n * .01
    return (.03 < v.x < .97 and .03 < v.y < .97 and v.z > 0 and not hit), who


dg = show("R_rachel_day")
r = [seen("R5_110_the_two_men", n, 1.66, (n,), dg) for n in ("R_man_tying_load", "R_man_eating")]
check("110: both men at the tomb read in R5", all(x[0] for x in r), f"tying {'seen' if r[0][0] else 'hidden by ' + r[0][1]}, eating {'seen' if r[1][0] else 'hidden by ' + r[1][1]}; {math.dist(EAT, (PIL[0] + 1.6, 1.8)):.2f} m apart")
dg = show("O_oak_meeting")
r = [seen("O2_119_three_men_on_the_road", f"O_bethel_man{j}", 1.64, (f"O_bethel_man{j}", "O_bread", "O_wine", "O_kid"), dg) for j in range(3)]  # a man's own load is his silhouette
check("119: the three bearers each read past Saul", all(x[0] for x in r), ", ".join("seen" if x[0] else "hidden by " + x[1] for x in r))
show()
finish(sc, __file__, ["R1_100_pillar_ws", "R5_110_the_two_men", "G1_107_roadside_ws", "G3_109_the_stone_on_the_grave",
                      "O1_118_the_oak_ws", "O2_119_three_men_on_the_road", "W1_127_two_on_the_wall", "M1_262_walking_toward_us_follow",
                      "M5_268_three_at_the_wall", "TOP_R"], "roads_ep02",
       views={"R1_100_pillar_ws": ["R_rachel_day"], "R5_110_the_two_men": ["R_rachel_day"], "G1_107_roadside_ws": ["G_birth"],
              "G3_109_the_stone_on_the_grave": ["G_grave"], "O1_118_the_oak_ws": ["O_oak_meeting"],
              "O2_119_three_men_on_the_road": ["O_oak_meeting"], "W1_127_two_on_the_wall": ["W_wall_bread"],
              "M1_262_walking_toward_us_follow": ["M_road_home"], "M5_268_three_at_the_wall": ["M_road_home"],
              "TOP_R": ["R_rachel_day"]})
