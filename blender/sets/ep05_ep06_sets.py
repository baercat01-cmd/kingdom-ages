"""Episodes 5-6: the places fixed by the text that no set has yet (bible/sets/ep05-ep06-sets.md), four stations in one file:
  W (y 0)      Ep 5: an oak and terebinth wood on the western slopes, a honeycomb in the hollow of a low oak dripping onto
               the leaf litter (14:25-27)
  A (y 5000)   Ep 5: near Aijalon at the foot of the hills: the Philistine baggage left in the road (14:32), then by night
               the great stone rolled into the firelight, the slaughter on it, and Saul's first altar beside it (14:33-35)
  K (y 10000)  Ep 6: the city of Amalek on a wadi bank in the Negev, the ambush in the wadi (15:5), the Kenites' tents
               moving out (15:6)
  C (y 15000)  Ep 6: Carmel in the Judean hills, Saul's monument on a rise (15:12)
Run:  blender -b --factory-startup --python blender/sets/ep05_ep06_sets.py -- [--previews]
Plan coords: x east, y south (page down), metres; z is local to each station. Gilgal (the bleating sheep, Agag) is Ep 3's file.
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector

random.seed(1405)
C.PALETTE.update(dry=(0.62, 0.55, 0.38), litter=(0.45, 0.36, 0.22), oak=(0.24, 0.32, 0.16), terebinth=(0.30, 0.36, 0.18),
                 honey=(0.95, 0.65, 0.12), loess=(0.74, 0.64, 0.48), acacia=(0.40, 0.42, 0.25), tent=(0.20, 0.17, 0.14),
                 flock=(0.85, 0.82, 0.74), ox=(0.45, 0.36, 0.28), blood=(0.25, 0.04, 0.03), glow=(1.0, 0.45, 0.10),
                 jonathan=(0.95, 0.55, 0.15), bearer=(0.30, 0.65, 0.35), ahiah=(0.90, 0.90, 0.95), philistine=(0.55, 0.35, 0.65),
                 amalek=(0.50, 0.30, 0.20), kenite=(0.35, 0.45, 0.55), elder=(0.55, 0.45, 0.30))
sc = reset("Ep05_Ep06_Sets")
set_root("EP05_root", 0)
ground = collection("SET_ground")
wood = collection("W_wood")
w_pursuit = collection("W_pursuit", hide=True)
a_spoil = collection("A_spoil_evening", hide=True)
a_night = collection("A_great_stone_night", hide=True)
k_city = collection("K_amalek_city")
k_ambush = collection("K_ambush_in_wadi", hide=True)
k_kenites = collection("K_kenites_leaving", hide=True)
c_mon = collection("C_carmel_monument", hide=True)
cams = collection("CAMERAS")
STAGING = (w_pursuit, a_spoil, a_night, k_ambush, k_kenites, c_mon)
Y = {"W": 0.0, "A": 5000.0, "K": 10000.0, "C": 15000.0}
H = {"saul": 1.98, "samuel": 1.65, "jonathan": 1.72, "avg": 1.65}


def station(y):
    return min(Y, key=lambda k: abs(y - Y[k]))


WADI_Y = Y["K"] + 40.0


def zg(x, y):
    k = station(y); ly = y - Y[k]
    if k == "W":    # a west-facing slope, about 1 in 5, with a shallow fold the path follows
        return 0.2 * x + 2.5 * math.sin(ly / 35) - 1.5 * math.exp(-(ly / 12) ** 2)
    if k == "A":    # the foot of the hills: a shelf by the road, then the long fall west toward the valley of Aijalon
        return (0.0 if x > -150 else max(-180.0, (x + 150) * 0.09)) + .6 * math.sin(x / 23) * math.cos(ly / 31) + 0.02 * x
    if k == "K":    # Negev loess plain and a dry wadi, 6 m deep and 30 m wide, along x
        d = abs(y - WADI_Y)
        return -6.0 * (1 - min(1.0, max(0.0, (d - 8) / 14))) + .4 * math.sin(x / 41)
    r = math.hypot(x, ly)   # C: Carmel, a rounded rise 25 m over the hill-country fields round it
    return 25 * math.exp(-(r / 90) ** 2) + .8 * math.sin(x / 37)


def man(name, h, x, y, face, col, dz=0.0, **kw):
    return mannequin(name, h, x, y, face, col, z=zg(x, y) + dz, **kw)


def face_to(x, y, tx, ty):
    return math.degrees(math.atan2(ty - y, tx - x))


def at(x, y, dz):
    return (x, y, zg(x, y) + dz)


use(ground)
heightfield("W_ground", -150, 150, Y["W"] - 120, Y["W"] + 120, 75, 60, zg, "litter")
heightfield("A_ground", -3200, 200, Y["A"] - 400, Y["A"] + 400, 170, 40, zg, "dry")
heightfield("K_ground", -400, 400, Y["K"] - 300, Y["K"] + 300, 160, 120, zg, "loess")
heightfield("C_ground", -500, 500, Y["C"] - 500, Y["C"] + 500, 100, 100, zg, "dry")

# ---------------------------------------------------------------- W: the wood
use(wood)
PATH_Y = Y["W"]   # the pursuit comes down the fold, east to west


def tree(tag, x, y, h, r, col):
    z = zg(x, y)
    cyl(f"{tag}_trunk", x, y, z, h * .45, .22 * r / 3, "wood", r_top=.15 * r / 3, segs=8)
    sphere(f"{tag}_crown", x, y, z + h * .65, r, col, scale=(1, 1, .7))


n_trees = 0
for k in range(140):
    x, y = random.uniform(-140, 140), Y["W"] + random.uniform(-110, 110)
    if abs(y - PATH_Y) < 4:
        continue
    oak = random.random() < .65
    tree(f"W_{'oak' if oak else 'terebinth'}{k}", x, y, random.uniform(5, 8), random.uniform(2.5, 4), "oak" if oak else "terebinth")
    n_trees += 1
OAK = (10.0, PATH_Y + 3.2)   # the low oak at the path's edge, its hollow facing the path
zo = zg(*OAK)
cyl("W_low_oak_trunk", *OAK, zo, 2.2, .45, "wood", r_top=.35, segs=12)
sphere("W_low_oak_crown", OAK[0], OAK[1], zo + 4.2, 3.6, "oak", scale=(1.2, 1, .6))
HOLLOW_Z = 1.35   # waist-to-chest high: a staff's end reaches it (14:27)
box("W_hollow", OAK[0] - .18, OAK[0] + .18, OAK[1] - .48, OAK[1] - .36, zo + HOLLOW_Z - .25, zo + HOLLOW_Z + .25, "charred")
box("W_honeycomb", OAK[0] - .13, OAK[0] + .13, OAK[1] - .5, OAK[1] - .44, zo + HOLLOW_Z - .18, zo + HOLLOW_Z + .12, "honey")
for j in range(5):   # the drip line down the bark, and the pool on the leaf litter
    box(f"W_drip{j}", OAK[0] - .02, OAK[0] + .02, OAK[1] - .5, OAK[1] - .47, zo + HOLLOW_Z - .25 - j * .2, zo + HOLLOW_Z - .1 - j * .2, "honey")
cyl("W_honey_on_ground", OAK[0], OAK[1] - .7, zg(OAK[0], OAK[1] - .7), .02, .3, "honey")
use(w_pursuit)
for k in range(14):   # men coming down the path, each passing the comb
    x = OAK[0] + 14 - k * 2.6
    man(f"W_man{k}", random.uniform(1.58, 1.72), x, PATH_Y + random.uniform(-1.2, 1.2), 180, "avg")
man("W_jonathan", H["jonathan"], OAK[0] + 1.2, PATH_Y + 1.6, 120, "jonathan")   # 14:27: the staff's end into the comb
cyl("W_staff", OAK[0] + .6, PATH_Y + 1.0, zo + 1.2, 1.6, .02, "wood", rot=(0, 70, 120))

# ---------------------------------------------------------------- A: near Aijalon
use(a_spoil)
ROAD_Y = Y["A"]
for k in range(4):   # the Philistine baggage left in the road
    x = -40 - k * 9
    box(f"A_cart{k}", x - 1.3, x + 1.3, ROAD_Y - .8, ROAD_Y + .8, zg(x, ROAD_Y) + .4, zg(x, ROAD_Y) + 1.3, "wood")
for k in range(30):
    x, y = random.uniform(-90, -40), ROAD_Y + random.uniform(-12, 12)
    box(f"A_sheep{k}", x - .5, x + .5, y - .2, y + .2, zg(x, y) + .3, zg(x, y) + .85, "flock")
for k in range(6):
    x, y = random.uniform(-80, -50), ROAD_Y + random.uniform(-10, 10)
    box(f"A_ox{k}", x - 1.0, x + 1.0, y - .35, y + .35, zg(x, y) + .7, zg(x, y) + 1.5, "ox")
for k in range(24):
    man(f"A_man{k}", random.uniform(1.58, 1.72), random.uniform(-90, -40), ROAD_Y + random.uniform(-14, 14), random.uniform(0, 360), "avg")
use(a_night)
FIRE = (-20.0, ROAD_Y + 18.0)          # Saul's fire, by the road
STONE = (FIRE[0] - 2.8, FIRE[1] + 1.0)   # the great stone rolled into the firelight (14:33)
zs = zg(*STONE)
box("N_great_stone", STONE[0] - 1.0, STONE[0] + 1.0, STONE[1] - .65, STONE[1] + .65, zs - .2, zs + 1.05, "limestone")
box("N_blood_ground", STONE[0] - 1.6, STONE[0] + 1.6, STONE[1] + .65, STONE[1] + 2.4, zs - .01, zs + .015, "blood")
box("N_ox_on_stone", STONE[0] - .8, STONE[0] + .8, STONE[1] - .3, STONE[1] + .3, zs + 1.05, zs + 1.45, "ox")
ALTAR = (STONE[0] - 3.5, STONE[1] - .5)   # Saul's first altar, unhewn fieldstones, beside the stone (14:35)
za = zg(*ALTAR)
for i in range(4):
    for j in range(4 - i):
        a = 2 * math.pi * j / max(1, 4 - i) + i
        sphere(f"N_altar_stone{i}_{j}", ALTAR[0] + .45 * math.cos(a) * (1 - i * .2), ALTAR[1] + .45 * math.sin(a) * (1 - i * .2),
               za + .2 + i * .28, .26, "fieldstone")
cyl("N_fire_flame", *FIRE, zg(*FIRE), .4, .45, "glow")
man("N_saul", H["saul"], FIRE[0] - .8, FIRE[1] - 1.6, face_to(FIRE[0] - .8, FIRE[1] - 1.6, *STONE), "saul")
man("N_ahiah", 1.66, FIRE[0] - 1.8, FIRE[1] - 2.4, face_to(FIRE[0] - 1.8, FIRE[1] - 2.4, *STONE), "ahiah")
man("N_elder", 1.64, FIRE[0] + 1.2, FIRE[1] - 1.4, 180, "elder")
for k in range(10):
    a = 2 * math.pi * k / 10
    man(f"N_man{k}", random.uniform(1.58, 1.72), STONE[0] + 4.5 * math.cos(a), STONE[1] + 4.5 * math.sin(a), face_to(0, 0, -math.cos(a), -math.sin(a)), "avg")
JF = (FIRE[0] + 14.0, FIRE[1] + 6.0)   # Jonathan's fire a little way off
cyl("N_jonathan_fire_flame", *JF, zg(*JF), .3, .35, "glow")
man("N_jonathan", H["jonathan"], JF[0] - 1.0, JF[1], 0, "jonathan", dz=.52 * H["jonathan"] - H["jonathan"])
man("N_armourbearer", 1.68, JF[0] - 1.0, JF[1] + .6, 0, "bearer", dz=.52 * 1.68 - 1.68, bow_deg=35)
for k in range(8):
    x, y = FIRE[0] + random.uniform(-60, 30), FIRE[1] + random.uniform(-30, 30)
    cyl(f"N_campfire{k}_flame", x, y, zg(x, y), .3, .35, "glow")

# ---------------------------------------------------------------- K: the city of Amalek, the wadi, the Kenites
use(k_city)
CITY = (60.0, Y["K"] - 90.0)   # on the loess north of the wadi, a ring of houses and pens round an open centre
for k in range(22):
    a = 2 * math.pi * k / 22
    x, y = CITY[0] + 48 * math.cos(a), CITY[1] + 34 * math.sin(a)
    z = zg(x, y)
    box(f"K_house{k}", x - 3, x + 3, y - 2.5, y + 2.5, z - .5, z + 2.4, "mud_plaster")
for k in range(16):
    x, y = CITY[0] + random.uniform(-30, 30), CITY[1] + random.uniform(-20, 20)
    box(f"K_tent{k}", x - 3, x + 3, y - 2, y + 2, zg(x, y), zg(x, y) + 1.6, "tent")
for k in range(40):
    x, y = CITY[0] + random.uniform(-110, -60), CITY[1] + random.uniform(-30, 30)
    box(f"K_flock{k}", x - .5, x + .5, y - .2, y + .2, zg(x, y) + .3, zg(x, y) + .85, "flock")
for k in range(10):
    x, y = random.uniform(-300, 300), WADI_Y + random.uniform(-4, 4)
    sphere(f"K_acacia{k}", x, y, zg(x, y) + 2.5, 2.4, "acacia", scale=(1, 1, .4))
    cyl(f"K_acacia{k}_trunk", x, y, zg(x, y), 2.4, .15, "wood")
use(k_ambush)   # Saul's men lying in wait in the wadi (15:5)
for k in range(40):
    x, y = random.uniform(-80, 140), WADI_Y + random.uniform(-6, 6)
    man(f"KA_man{k}", random.uniform(1.58, 1.72), x, y, -90, "avg", dz=.52 * 1.65 - 1.65)
man("KA_saul", H["saul"], 40.0, WADI_Y + 1.0, -90, "saul", dz=.4)
use(k_kenites)   # the Kenites' tents struck and loaded, moving out east (15:6)
KEN = (-260.0, Y["K"] - 120.0)
for k in range(8):
    x, y = KEN[0] + k * 6, KEN[1] + random.uniform(-4, 4)
    box(f"KK_bundle{k}", x - 1.2, x + 1.2, y - .5, y + .5, zg(x, y) + .5, zg(x, y) + 1.4, "tent")
    man(f"KK_kenite{k}", random.uniform(1.58, 1.72), x + 2, y + 1, 0, "kenite")

# ---------------------------------------------------------------- C: Carmel and the monument
use(c_mon)
MON = (0.0, Y["C"])
cyl("C_monument_base", *MON, zg(*MON) - .2, .5, 1.2, "fieldstone", segs=10)
box("C_monument_stele", MON[0] - .45, MON[0] + .45, MON[1] - .2, MON[1] + .2, zg(*MON) + .3, zg(*MON) + 2.8, "limestone")
man("C_saul", H["saul"], MON[0] + 2.0, MON[1] + 1.5, face_to(2, 1.5, 0, 0), "saul")
for k in range(16):
    a = math.radians(30 + k * 8)
    man(f"C_man{k}", random.uniform(1.58, 1.72), MON[0] + 9 * math.cos(a), MON[1] + 9 * math.sin(a), math.degrees(a) + 180, "avg")
for k in range(50):   # the spared flocks below the rise
    x, y = random.uniform(80, 200), Y["C"] + random.uniform(40, 140)
    box(f"C_flock{k}", x - .5, x + .5, y - .2, y + .2, zg(x, y) + .3, zg(x, y) + .85, "flock")

# ---------------------------------------------------------------- hero cameras
use(cams)
camera("W1_comb_from_the_path", at(OAK[0] + 4.5, PATH_Y + 1.0, 1.6), (OAK[0], OAK[1] - .45, zo + HOLLOW_Z), 50)
camera("W2_pursuit_through_the_wood", at(OAK[0] - 25, PATH_Y - 3.0, 2.0), at(OAK[0] + 5, PATH_Y, 1.4), 35)
camera("A1_spoil_in_the_road", at(-20, ROAD_Y - 14, 3.0), at(-65, ROAD_Y, 0.5), 35)
camera("A2_great_stone_in_firelight", at(STONE[0] + 1.5, STONE[1] + 7.0, 1.7), at(*STONE, .9), 35)
camera("A3_altar_beside_the_stone", at(ALTAR[0] - 2.5, ALTAR[1] + 4.5, 1.5), at(ALTAR[0] + 1.5, ALTAR[1] + .5, .8), 35)
camera("A4_dusk_toward_aijalon", at(-150, ROAD_Y + 5, 30.0), at(-1600, ROAD_Y, 0), 35)
camera("K1_city_from_the_wadi", at(30.0, WADI_Y - 23.0, .6), at(*CITY, 2.0), 35)   # over the lip of the bank, lying flat
camera("K2_ambush_along_the_wadi", at(160, WADI_Y + 2, 1.6), at(0, WADI_Y, 0), 35)
camera("C1_monument_on_the_skyline", at(MON[0] + 35, MON[1] + 20, 1.7), at(*MON, 2.0), 85)
camera("TOP_city", (CITY[0], CITY[1] + 60, 400), (CITY[0], CITY[1] + 60, 0), 50, ortho_scale=320)
sun("Sun_ep05", 250, 25)
sc.camera = bpy.data.objects["W1_comb_from_the_path"]


# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


def show(*names):
    for c in STAGING:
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


check("14:27: the comb is in reach of a staff's end", .8 < HOLLOW_Z < 1.8, f"hollow {HOLLOW_Z:.2f} m up the low oak, {abs(OAK[1] - PATH_Y):.1f} m from the path")
dg = show("W_pursuit")
blk, who = ray(dg, at(OAK[0] + 4, PATH_Y, 1.6), (OAK[0], OAK[1] - .5, zo + HOLLOW_Z), ignore=("W_man", "W_jonathan", "W_staff", "W_honey", "W_hollow"))
check("14:26: every man on the path sees the honey", not blk, "clear from the path 4 m up" if not blk else f"blocked by {who}")
check("14:25: a wood", n_trees > 100, f"{n_trees} oaks and terebinths over 280 x 220 m")
check("14:33: a great stone, in the firelight", math.dist(STONE, FIRE) < 4, f"2.0 x 1.3 x 1.25 m, {math.dist(STONE, FIRE):.1f} m from Saul's fire")
check("14:35: Saul's altar beside the stone", math.dist(ALTAR, STONE) < 6, f"{math.dist(ALTAR, STONE):.1f} m apart; unhewn fieldstones (Exod 20:25)")
drop = zg(0, ROAD_Y) - zg(-3000, ROAD_Y)
check("14:31: from the road the hills fall away west toward Aijalon", drop > 150, f"{drop:.0f} m lower 3 km west")
dg = show("K_ambush_in_wadi")
wall_top = (CITY[0], CITY[1] + 34, zg(CITY[0], CITY[1] + 34) + 2.4 + 1.6)
blk, who = ray(dg, wall_top, (40.0, WADI_Y + 1.0, zg(40, WADI_Y + 1) + .4 + 1.4), ignore=("KA_", "K_house"))
check("15:5: the men in the wadi are hidden from the city", blk, f"blocked by {who}" if blk else "seen from the houses")
dg = show("C_carmel_monument")
eye = at(MON[0] + 35, MON[1] + 20, 1.7); top = at(*MON, 2.8)
beyond = tuple(top[i] + (top[i] - eye[i]) * 3 for i in range(3))
blk, who = ray(dg, top, beyond, ignore=("C_",))
check("15:12: the monument stands against the sky from the approach", not blk, "sky behind it" if not blk else f"{who} behind it")
show()
finish(sc, __file__, ["W1_comb_from_the_path", "W2_pursuit_through_the_wood", "A1_spoil_in_the_road", "A2_great_stone_in_firelight",
                      "A3_altar_beside_the_stone", "A4_dusk_toward_aijalon", "K1_city_from_the_wadi", "K2_ambush_along_the_wadi",
                      "C1_monument_on_the_skyline", "TOP_city"], "ep05",
       views={"W1_comb_from_the_path": ["W_pursuit"], "W2_pursuit_through_the_wood": ["W_pursuit"], "A1_spoil_in_the_road": ["A_spoil_evening"],
              "A2_great_stone_in_firelight": ["A_great_stone_night"], "A3_altar_beside_the_stone": ["A_great_stone_night"],
              "A4_dusk_toward_aijalon": ["A_spoil_evening"], "K1_city_from_the_wadi": ["K_ambush_in_wadi"],
              "K2_ambush_along_the_wadi": ["K_ambush_in_wadi"], "C1_monument_on_the_skyline": ["C_carmel_monument"],
              "TOP_city": ["K_ambush_in_wadi", "K_kenites_leaving"]})
