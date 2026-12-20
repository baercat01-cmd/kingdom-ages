"""Episodes 4-5: the places fixed by the text (bible/sets/ep04-michmash-pass.md), two stations in one file:
  M (y 0)     Geba and Michmash with the Wadi Suweinit between them (about 2.3 km apart): Geba's village and the
              Philistine post in it (13:3), the pomegranate at the edge of Gibeah with Saul's 600 (14:2), caves in the
              south wall (13:6), the pass with the crags Bozez (north, toward Michmash) and Seneh (south, toward Geba)
              (14:4-5), the Philistine outpost above Bozez (14:1, 11-14), Michmash and the Philistine camp (13:16-23)
  S (y 6000)  a Philistine smithy at a town's edge, Israelite farmers waiting with their shares (13:19-21)
Run:  blender -b --factory-startup --python blender/sets/ep04_michmash_pass.py -- [--previews]
Plan coords: x east, y south (page down), metres; z = height above sea level minus 500 (Geba's top 664 m = 164).
Gilgal is Ep 3's file (ep03_new_sets, station G); Gibeah's town is gibeah_hill_of_god. Cameras for the shot list come later.
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector

random.seed(1304)
C.PALETTE.update(dry=(0.62, 0.55, 0.38), chalk=(0.88, 0.86, 0.80), greyrock=(0.48, 0.45, 0.40), thorn=(0.30, 0.32, 0.20),
                 philistine=(0.55, 0.35, 0.65), jonathan=(0.95, 0.55, 0.15), bearer=(0.30, 0.65, 0.35), ahiah=(0.90, 0.90, 0.95),
                 tent=(0.62, 0.56, 0.46), cave=(0.06, 0.05, 0.05), pomegranate=(0.22, 0.38, 0.16), glow=(1.0, 0.45, 0.10),
                 hide=(0.45, 0.33, 0.22), iron=(0.30, 0.30, 0.32))
sc = reset("Ep04_Michmash_Pass")
set_root("EP04_root", 0)
ground = collection("SET_ground")
crags = collection("M_crags")
geba = collection("M_geba_village")
garrison = collection("M_geba_garrison", hide=True)
pom = collection("M_pomegranate_600", hide=True)
caves = collection("M_caves")
outpost = collection("M_outpost", hide=True)
climb = collection("M_climb", hide=True)
mich = collection("M_michmash_village")
camp = collection("M_philistine_camp", hide=True)
smithy = collection("S_smithy", hide=True)
cams = collection("CAMERAS")
STAGING = (garrison, pom, outpost, climb, camp, smithy)
YS = 6000.0
H = {"saul": 1.98, "jonathan": 1.72, "avg": 1.65}

# ---------------------------------------------------------------- the terrain (set decision 1)
GEBA, MICH = (-650.0, 950.0), (650.0, -950.0)   # 2.3 km apart, Michmash to the north-east (SWP coordinates)
PASS_X = 250.0                                   # the pass: where the gorge is narrowest, east of the line between them


def yw(x):  # the wadi's line, west to east, wandering
    return 80 * math.sin((x + 200) / 500)


def floor_z(x):  # the wadi floor, about 470 m at the pass, falling east toward the Jordan
    return -30 - 0.02 * (x - PASS_X)


def W(x):  # the width of each wall of the gorge: steep at the pass, gentler away from it
    near = max(0.0, 1 - abs(x - PASS_X) / 220)
    return 260 - 200 * near * near


def brow(x, side, back=10):  # a point just back from the rim on one side (+1 south, -1 north)
    return (x, yw(x) + side * (12 + W(x) + back))


def zg(x, y):
    if y > YS - 500:  # S: a flat town edge
        return 0.0
    d = y - yw(x)
    if d > 0:   # south side: Geba's plateau, about 620 m, its knoll 664 m
        rim = 120 + 44 * math.exp(-(math.dist((x, y), GEBA) / 260) ** 2)
    else:       # north side: Michmash's plateau, about 585 m, its hill about 600 m (estimate)
        rim = 85 + 15 * math.exp(-(math.dist((x, y), MICH) / 260) ** 2)
    t = min(1.0, max(0.0, (abs(d) - 12) / W(x)))
    s = 3 * t * t - 2 * t * t * t
    return floor_z(x) + (rim - floor_z(x)) * s + 1.2 * math.sin(x / 37) * math.cos(y / 29) * t


def man(name, h, x, y, face, col, dz=0.0, **kw):
    return mannequin(name, h, x, y, face, col, z=zg(x, y) + dz, **kw)


def face_to(x, y, tx, ty):
    return math.degrees(math.atan2(ty - y, tx - x))


def at(x, y, dz):
    return (x, y, zg(x, y) + dz)


use(ground)
heightfield("M_ground", -1300, 1500, -1700, 1500, 280, 320, zg, "dry")
heightfield("S_ground", -40, 40, YS - 40, YS + 40, 16, 16, zg, "earth")

# ---------------------------------------------------------------- the crags (set decision 2)
use(crags)


def crag(tag, x, side, mat, top):
    """A rock tooth standing out of one wall of the gorge into the floor: side -1 north wall, +1 south wall.
    Its face looks across the gorge; stacked blocks step back as they rise (a scramble on hands and feet, not a sheer wall)."""
    y0 = yw(x)
    z = floor_z(x) - 2
    step = 0
    while z < top:
        h = random.uniform(6, 9)
        inner = y0 + side * (11 + step * 2.2)          # the face, nearest the gorge's centre
        outer = y0 + side * (70 + step)
        w = random.uniform(30, 38) - step * 1.5
        box(f"{tag}_block{step}", x - w / 2 + random.uniform(-2, 2), x + w / 2 + random.uniform(-2, 2),
            min(inner, outer), max(inner, outer), z, z + h, mat)
        z_top = z + h
        z += h * 0.85
        step += 1
    return y0 + side * 11, z_top


BOZEZ_FACE, BOZEZ_TOP = crag("M_bozez", PASS_X, -1, "chalk", 70)    # north: its south-facing chalk face takes the sun ("shining")
SENEH_FACE, SENEH_TOP = crag("M_seneh", PASS_X - 25, +1, "greyrock", 95)  # south: in its own shade
for k in range(14):  # Seneh "the thorny": thorn scrub in its ledges
    x = PASS_X - 25 + random.uniform(-14, 14)
    y = yw(x) + random.uniform(14, 40)
    sphere(f"M_seneh_thorn{k}", x, y, max(zg(x, y), floor_z(x) + random.uniform(4, 60)), random.uniform(.6, 1.3), "thorn")

# ---------------------------------------------------------------- Geba: the village and the Philistine post in it
use(geba)
for k in range(16):
    a = 2 * math.pi * k / 16 + random.uniform(-.1, .1)
    r = random.uniform(30, 75)
    x, y = GEBA[0] + r * math.cos(a), GEBA[1] + r * math.sin(a)
    w, d = random.uniform(7, 11), random.uniform(6, 9)
    z = zg(x, y)
    box(f"M_geba_house{k}", x - w / 2, x + w / 2, y - d / 2, y + d / 2, z - 1, z + 2.6, "mud_plaster")
    box(f"M_geba_roof{k}", x - w / 2 - .2, x + w / 2 + .2, y - d / 2 - .2, y + d / 2 + .2, z + 2.6, z + 2.9, "clay_roof")
use(garrison)
POST = (GEBA[0] + 105, GEBA[1] - 40)   # on the knoll's north-east shoulder, looking over the wadi road (DRAMA)
zp = zg(*POST)
for i, (x0, x1, y0, y1) in enumerate([(-9, 9, -6.5, -6), (-9, 9, 6, 6.5), (-9, -8.5, -6, 6), (8.5, 9, -6, 2.5)]):
    box(f"G_post_wall{i}", POST[0] + x0, POST[0] + x1, POST[1] + y0, POST[1] + y1, zp - 1, zp + 1.3, "fieldstone")
for i, dx in enumerate((-5, 3)):
    box(f"G_post_hut{i}", POST[0] + dx - 2.5, POST[0] + dx + 2.5, POST[1] - 4, POST[1] - .5, zp - 1, zp + 2.3, "mud_plaster")
for k in range(7):
    man(f"G_philistine{k}", 1.70, POST[0] + random.uniform(-7, 7), POST[1] + random.uniform(0, 5), random.uniform(0, 360), "philistine")
man("G_jonathan", H["jonathan"], POST[0] + 14, POST[1] + 3, 180, "jonathan")

# ---------------------------------------------------------------- the pomegranate at the edge of Gibeah, Saul's 600 (14:2)
use(pom)
POM = brow(-160.0, +1, 25)   # on the south rim, in sight of the camp across the gorge (14:16)
zt = zg(*POM)
cyl("P_pomegranate_trunk", *POM, zt, 1.8, .14, "wood")
sphere("P_pomegranate_crown", POM[0], POM[1], zt + 2.6, 2.4, "pomegranate", scale=(1, 1, .7))
man("P_saul", H["saul"], POM[0] + .6, POM[1] + .4, face_to(*POM, *MICH), "saul")
man("P_ahiah_ephod", 1.66, POM[0] - 1.4, POM[1] + .9, face_to(*POM, *MICH), "ahiah")
WATCH = brow(POM[0] + 30, +1, 2)
man("P_watchman", 1.66, *WATCH, face_to(*WATCH, *MICH), "avg")
for k in range(36):  # stand-ins for the 600 camped behind the tree, south of it
    x, y = POM[0] + random.uniform(-60, 60), POM[1] + random.uniform(15, 70)
    man(f"P_man{k}", random.uniform(1.56, 1.72), x, y, random.uniform(0, 360), "avg")

# ---------------------------------------------------------------- caves in the south wall (13:6)
use(caves)
for k, x in enumerate((-260, -190, -120, -40, 40)):
    y = yw(x) + 40
    z = zg(x, y)
    box(f"M_cave{k}", x - 2.5, x + 2.5, y - 1.5, y + .5, z - 1, z + 2.4, "cave")

# ---------------------------------------------------------------- the outpost above Bozez, and the two in the gorge
use(outpost)
OUT = brow(PASS_X + 4, -1, 4)   # on the north rim behind Bozez's top
zo = zg(*OUT)
for k in range(10):
    a = 2 * math.pi * k / 10
    box(f"O_ring{k}", OUT[0] + 7 * math.cos(a) - 1.4, OUT[0] + 7 * math.cos(a) + 1.4,
        OUT[1] + 7 * math.sin(a) - .5, OUT[1] + 7 * math.sin(a) + .5, zo - .5, zo + .8, "fieldstone")
EDGE = (PASS_X, BOZEZ_FACE - 22)   # the brow where the jeering men stand (14:11-12)
for k in range(8):
    x = EDGE[0] + random.uniform(-9, 9)
    man(f"O_philistine{k}", 1.70, x, EDGE[1] - random.uniform(0, 6), 90, "philistine",
        dz=max(0.0, BOZEZ_TOP - zg(x, EDGE[1])))
use(climb)
JON = (PASS_X - 8, yw(PASS_X - 8) + 2)
man("C_jonathan", H["jonathan"], *JON, -90, "jonathan", dz=0)
man("C_armourbearer", 1.68, JON[0] - 2.0, JON[1] + 1.2, -80, "bearer")

# ---------------------------------------------------------------- Michmash and the Philistine camp
use(mich)
for k in range(14):
    a = 2 * math.pi * k / 14 + random.uniform(-.1, .1)
    r = random.uniform(25, 65)
    x, y = MICH[0] + r * math.cos(a), MICH[1] + r * math.sin(a)
    z = zg(x, y)
    box(f"M_mich_house{k}", x - 4, x + 4, y - 3.5, y + 3.5, z - 1, z + 2.6, "mud_plaster")
use(camp)
CAMP = (560.0, -420.0)   # on the plateau between Michmash and the pass (13:16, 23)
n_t = n_c = 0
for i in range(8):
    for j in range(7):
        x, y = CAMP[0] - 160 + i * 42 + random.uniform(-6, 6), CAMP[1] - 120 + j * 38 + random.uniform(-6, 6)
        z = zg(x, y)
        box(f"K_tent{n_t}", x - 4, x + 4, y - 2.5, y + 2.5, z - .5, z + 2.0, "tent"); n_t += 1
        if (i + j) % 2 == 0:
            man(f"K_man{n_t}", 1.70, x + 6, y + 2, random.uniform(0, 360), "philistine")
for k in range(24):   # chariots picketed in rows on the camp's north side (13:5)
    x, y = CAMP[0] - 150 + (k % 12) * 26, CAMP[1] - 170 - (k // 12) * 14
    z = zg(x, y)
    box(f"K_chariot{k}_box", x - .6, x + .6, y - .5, y + .5, z + .7, z + 1.6, "wood")
    for s in (-1, 1):
        cyl(f"K_chariot{k}_wheel", x, y + s * .9, z, 1.0, .5, "wood", rot=(90, 0, 0), segs=12)
    n_c += 1

# ---------------------------------------------------------------- S: the smithy (kit/smithy)
use(smithy)
SM = (0.0, YS)
box("S_town_wall", -20, 20, YS - 9, YS - 7.5, -.5, 3.2, "mud_plaster")
for i, (dx, dy) in enumerate([(-4.5, -3.5), (4.5, -3.5), (-4.5, 3.5), (4.5, 3.5)]):
    cyl(f"S_post{i}", dx, YS + dy, 0, 2.4, .08, "wood")
box("S_brush_roof", -5, 5, YS - 4, YS + 4, 2.4, 2.6, "brush")
cyl("S_hearth_bowl", -1.0, YS - 1.0, 0, .25, .45, "fieldstone")
cyl("S_hearth_glow", -1.0, YS - 1.0, .2, .08, .3, "glow")
box("S_tuyere", -.6, .2, YS - 1.08, YS - .92, .18, .3, "pottery")
for s in (-1, 1):
    sphere(f"S_bellows{s}", .8, YS - 1.0 + s * .45, .25, .3, "hide", scale=(1.3, 1, .6))
box("S_anvil_stone", .6, 1.2, YS + .6, YS + 1.1, 0, .45, "bedrock")
cyl("S_quench_pot", 1.9, YS + .2, 0, .5, .25, "pottery")
cyl("S_grindstone", -2.6, YS + 1.8, .25, .15, .4, "greyrock", rot=(90, 0, 0))
box("S_balance_beam", 2.6, 3.4, YS - 2.4, YS - 2.36, 1.1, 1.14, "wood")
man("S_smith", 1.70, .2, YS + .9, 180, "philistine", bow_deg=30)
man("S_bellows_boy", 1.35, 1.6, YS - 1.0, 180, "philistine", bow_deg=25)
for k in range(5):   # Israelite farmers outside the roof's edge, each with a share or mattock
    x, y = -3.5 + k * 1.7, YS + 6.0 + random.uniform(-.3, .3)
    man(f"S_farmer{k}", random.uniform(1.58, 1.72), x, y, -90, "avg")
    box(f"S_share{k}", x + .3, x + .55, y - .1, y + .1, .2, .5, "iron")

# ---------------------------------------------------------------- hero cameras (the shot list adds the rest)
use(cams)
RIM_S = brow(PASS_X - 70, +1, 2)
camera("P1_across_the_gorge_to_michmash", at(*RIM_S, 1.65), at(*MICH, 10), 35)        # Ep 4 hook: Jonathan's look
camera("P2_between_the_crags", at(PASS_X + 60, yw(PASS_X + 60), 1.6), at(PASS_X - 10, yw(PASS_X - 10), 12), 24)
camera("P3_up_bozez", at(PASS_X - 4, yw(PASS_X - 4) + 6, 1.5), (EDGE[0], EDGE[1], BOZEZ_TOP + 2), 24)
camera("P4_come_up_to_us", (EDGE[0] + 3, EDGE[1] - 4, BOZEZ_TOP + 1.7), at(*JON, 1.0), 50)
camera("G1_geba_post", at(POST[0] - 40, POST[1] + 10, 1.65), at(*POST, 1.4), 35)
camera("K1_philistine_camp_ws", at(CAMP[0] + 260, CAMP[1] + 170, 25), at(*CAMP, 0), 35)
camera("T1_watch_under_the_pomegranate", at(POM[0] + 4.5, POM[1] + 3.5, 1.7), at(*CAMP, 2), 50)
camera("S1_smithy_farmers_wait", (-6.5, YS + 9.0, 1.6), (0, YS, .8), 28)
camera("TOP_pass", (0, -100, 1500), (0, -100, 0), 50, ortho_scale=3000)
sun("Sun_ep04", 160, 55)
sc.camera = bpy.data.objects["P1_across_the_gorge_to_michmash"]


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


check("Geba to Michmash about 2.3 km, Michmash to the north-east", 2200 < math.dist(GEBA, MICH) < 2400 and MICH[0] > GEBA[0] and MICH[1] < GEBA[1],
      f"{math.dist(GEBA, MICH):.0f} m")
check("14:5: Bozez north of the gorge toward Michmash, Seneh south toward Geba", BOZEZ_FACE < yw(PASS_X) < SENEH_FACE,
      f"Bozez face y {BOZEZ_FACE:.0f}, wadi {yw(PASS_X):.0f}, Seneh face y {SENEH_FACE:.0f}; gap {SENEH_FACE - BOZEZ_FACE:.0f} m")
depth = zg(*brow(PASS_X, +1)) - floor_z(PASS_X)
check("The gorge at the pass is deep", 100 < depth < 200, f"south rim {zg(*brow(PASS_X, +1)) + 500:.0f} m, floor {floor_z(PASS_X) + 500:.0f} m: {depth:.0f} m")
dg = show("M_outpost", "M_climb")
blk, who = ray(dg, (EDGE[0], EDGE[1] - 2, BOZEZ_TOP + 1.6), at(*JON, 1.5), ignore=("O_", "C_"))
check("14:11: the men above Bozez see the two below", not blk, "clear" if not blk else f"blocked by {who}")
dg = show("M_climb", "M_philistine_camp")
blk, who = ray(dg, at(*JON, 1.6), at(*CAMP, 2.0), ignore=("C_", "K_"))
check("14:8: in the gorge the two are hidden from the camp until they show themselves", blk, f"blocked by {who}" if blk else "seen")
dg = show("M_pomegranate_600", "M_philistine_camp")
blk, who = ray(dg, at(*WATCH, 1.55), at(*CAMP, 2.0), ignore=("P_", "K_"))
check("14:16: Saul's watchmen at Gibeah see the camp across the gorge", not blk,
      f"{math.dist(WATCH, CAMP):.0f} m; {'clear' if not blk else 'blocked by ' + who}")
flat = [(OUT[0] + dx, OUT[1] - dy) for dx in range(-30, 31, 3) for dy in range(0, 60, 3)]
ok_cells = sum(1 for x, y in flat if abs(zg(x + 1.5, y) - zg(x - 1.5, y)) < .5 and abs(zg(x, y + 1.5) - zg(x, y - 1.5)) < .5)
check("14:14: about half an acre of field above the crag", ok_cells * 9 > 2000, f"{ok_cells * 9 / 10000:.2f} ha under 1-in-6 slope on the plateau above the crag, round the outpost")
check("13:5: the camp holds tents and chariots", n_t >= 50 and n_c >= 20, f"{n_t} tents, {n_c} chariots (stand-ins for a host)")
show()
finish(sc, __file__, ["P1_across_the_gorge_to_michmash", "P2_between_the_crags", "P3_up_bozez", "P4_come_up_to_us", "G1_geba_post",
                      "K1_philistine_camp_ws", "T1_watch_under_the_pomegranate", "S1_smithy_farmers_wait", "TOP_pass"], "ep04",
       views={"P1_across_the_gorge_to_michmash": ["M_philistine_camp"], "P2_between_the_crags": ["M_climb"],
              "P3_up_bozez": ["M_climb", "M_outpost"], "P4_come_up_to_us": ["M_climb", "M_outpost"],
              "G1_geba_post": ["M_geba_garrison"], "K1_philistine_camp_ws": ["M_philistine_camp"],
              "T1_watch_under_the_pomegranate": ["M_pomegranate_600", "M_philistine_camp"],
              "S1_smithy_farmers_wait": ["S_smithy"], "TOP_pass": ["M_philistine_camp", "M_outpost", "M_pomegranate_600"]})
