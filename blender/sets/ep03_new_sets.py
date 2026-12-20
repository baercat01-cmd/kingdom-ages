"""Episode 3's unbuilt places (bible/sets/ep03-new-sets.md), four stations in one file, 5 km apart down the page:
  B (y 0)       Bezek: the muster on a broad hill above the Jordan valley; the brow facing Gilead
  F (y 5000)    the Jordan ford at night: the human chain, Saul in the deepest water
  G (y 10000)   Gilgal: the valley floor, palms and spring, marl knolls, a ring of twelve stones, the altar
  T (y 15000)   an Ephraim village threshing floor: the bundle opened, the old man's house
Run:  blender -b --factory-startup --python blender/sets/ep03_new_sets.py -- [--previews]
Plan coords: x east, y south (page down), metres. Jabesh and Gibeah are the Ep 2 files (gilead_jabesh_hook,
gibeah_hill_of_god); their Ep 3 cameras come with the shot list.
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector

random.seed(1111)
C.PALETTE.update(grass=(0.50, 0.47, 0.30), dry=(0.62, 0.55, 0.38), marl=(0.80, 0.78, 0.72), water=(0.30, 0.27, 0.20),
                 tamarisk=(0.35, 0.40, 0.28), palm=(0.22, 0.35, 0.18), haze=(0.62, 0.62, 0.66), jonathan=(0.95, 0.55, 0.15),
                 donkey=(0.42, 0.38, 0.34), bundle=(0.45, 0.30, 0.25), stubble=(0.75, 0.66, 0.42), threshing=(0.78, 0.70, 0.52))
sc = reset("Ep03_New_Sets")
set_root("EP03_root", 0)
ground = collection("SET_ground")
bez = collection("B_bezek_muster", hide=True)
bez_brow = collection("B_brow_answer", hide=True)
ford = collection("F_ford_chain", hide=True)
gil = collection("G_gilgal_farewell", hide=True)
thr = collection("T_threshing_floor", hide=True)
cams = collection("CAMERAS")
Y = {"B": 0.0, "F": 5000.0, "G": 10000.0, "T": 15000.0}
H = {"saul": 1.98, "samuel": 1.65, "jonathan": 1.72, "avg": 1.65}


def station(y):
    return min(Y, key=lambda k: abs(y - Y[k]))


def zg(x, y):
    k = station(y); ly = y - Y[k]
    if k == "B":    # a broad hilltop (about 700 x 550 m) falling steeply east to the valley
        e = max(abs(x) / 350, abs(ly) / 275)
        z = 0.0 if e < 1 else -(e - 1) * 120
        if x > 350:
            z = min(z, -(x - 350) * 0.32)
        return z + 1.5 * math.sin(x / 90) * math.cos(ly / 70)
    if k == "F":    # the river: a 24 m channel along y, banks at 0, the bed 1.2 m below the water at the deepest
        d = abs(x)
        return 0.0 if d > 14 else (-0.2 if d > 12 else -0.15 - 1.2 * math.cos(d / 12 * math.pi / 2))
    if k == "G":    # the valley floor; low marl knolls to the east
        z = 0.15 * math.sin(x / 40)
        if x > 120:
            z += 6 * max(0, math.sin((x - 120) / 25)) * max(0, math.cos(ly / 30))
        return z
    return 0.02 * x + 0.5 * math.sin(ly / 15)  # T: a hill village slope


def man(name, h, x, y, face, col, dz=0.0, **kw):
    return mannequin(name, h, x, y, face, col, z=zg(x, y) + dz, **kw)


def face_to(x, y, tx, ty):
    return math.degrees(math.atan2(ty - y, tx - x))


# ---------------------------------------------------------------- ground
use(ground)
heightfield("B_ground", -700, 2600, -900, 900, 132, 72, zg, "dry")
box("B_gilead_wall", 24000, 30000, -2400, 2400, -700, 740, "haze")          # the Gilead hills across the valley, ~25 km
heightfield("F_ground", -120, 120, Y["F"] - 120, Y["F"] + 120, 96, 48, zg, "grass")
box("F_water", -14, 14, Y["F"] - 120, Y["F"] + 120, -.2, -.15, "water")
heightfield("G_ground", -400, 500, Y["G"] - 300, Y["G"] + 300, 90, 60, zg, "stubble")
box("G_moab_wall", 15000, 22000, Y["G"] - 2400, Y["G"] + 2400, -100, 1150, "haze")  # the wall of Moab across the river
heightfield("T_ground", -90, 90, Y["T"] - 90, Y["T"] + 90, 45, 45, zg, "dry")

# ---------------------------------------------------------------- B: Bezek
use(bez)
n_b = 0
for tribe in range(13):  # men settled by tribe and town over the hilltop (stand-ins: a few per group)
    cx, cy = random.uniform(-280, 250), random.uniform(-220, 220)
    for k in range(10):
        x, y = cx + random.uniform(-8, 8), cy + random.uniform(-8, 8)
        man(f"B_man{tribe:02d}_{k}", random.uniform(1.56, 1.72), x, y, random.uniform(0, 360), "avg")
        n_b += 1
COUNT = (120.0, 40.0)
man("B_elder_counting", 1.66, *COUNT, 180, "kish")
for k in range(6):  # men filing past him
    man(f"B_filing{k}", random.uniform(1.58, 1.7), COUNT[0] - 1.2 - k * .8, COUNT[1] + .6, 0, "avg")
SAUL_B = (150.0, 20.0)
man("B_saul", H["saul"], *SAUL_B, 200, "saul")
SAM_B = (138.0, 30.0)
box("B_samuel_donkey", SAM_B[0] - .5, SAM_B[0] + .5, SAM_B[1] - .18, SAM_B[1] + .18, zg(*SAM_B) + .55, zg(*SAM_B) + 1.05, "donkey")
man("B_samuel_on_donkey", H["samuel"], *SAM_B, 20, "samuel", dz=.7 - H["samuel"] * .47)
use(bez_brow)
BROW = (345.0, 0.0)
man("B_saul_on_brow", H["saul"], BROW[0] - 1.0, 0.0, 0, "saul")
man("B_samuel_behind", H["samuel"], BROW[0] - 2.4, -.9, 0, "samuel")
for k, dy in enumerate((-.6, .6)):
    man(f"B_messenger{k}", 1.66, BROW[0] + 1.4, dy, 180, "avg")

# ---------------------------------------------------------------- F: the ford at night
use(ground)
for k in range(30):  # tamarisk and poplar thicket along both banks
    s = random.choice((-1, 1)); x = s * random.uniform(15, 30); y = Y["F"] + random.uniform(-110, 110)
    if abs(y - Y["F"]) < 5:
        continue  # the ford's landing is open
    sphere(f"F_thicket{k}", x, y, zg(x, y) + 2.5, random.uniform(2.0, 3.5), "tamarisk", scale=(1, 1, .8))
use(ford)
chain = []
for k in range(15):  # west bank to east, hands on the shoulder in front, 1.6 m apart
    x = -16 + k * 2.2; y = Y["F"] + random.uniform(-.3, .3)
    h = H["saul"] if abs(x) < .8 else random.uniform(1.58, 1.72)
    nm = "F_saul_in_the_deepest" if abs(x) < .8 else f"F_man{k:02d}"
    man(nm, h, x, y, 0, "saul" if abs(x) < .8 else "avg", dz=0 if x < -12 or x > 12 else 0)
    chain.append((x, h))
man("F_jonathan_far_bank", H["jonathan"], 15.5, Y["F"] + .8, 180, "jonathan", bow_deg=25)

# ---------------------------------------------------------------- G: Gilgal
use(ground)
RING_C = (0.0, Y["G"])
for k in range(12):  # the twelve stones, shoulder-sized, in a ring 18 m across
    a = k * 2 * math.pi / 12
    x, y = RING_C[0] + 9 * math.cos(a), RING_C[1] + 9 * math.sin(a)
    box(f"G_stone{k:02d}", x - .35, x + .35, y - .3, y + .3, zg(x, y) - .2, zg(x, y) + random.uniform(.75, 1.0), "limestone")
ALT = (RING_C[0] + 16, RING_C[1] - 6)
box("G_altar", ALT[0] - 1.0, ALT[0] + 1.0, ALT[1] - 1.0, ALT[1] + 1.0, zg(*ALT), zg(*ALT) + 1.0, "fieldstone")
for k in range(18):  # palms round the spring to the west
    x, y = random.uniform(-260, -150), Y["G"] + random.uniform(-90, 90)
    cyl(f"G_palm_trunk{k}", x, y, zg(x, y), 9.0, .25, "wood", segs=8)
    sphere(f"G_palm_crown{k}", x, y, zg(x, y) + 9.5, 2.8, "palm", scale=(1, 1, .45))
cyl("G_spring_pool", -200, Y["G"], zg(-200, Y["G"]) - .3, .35, 8, "water")
use(gil)
SAM_G = (RING_C[0] + 9.6, RING_C[1])  # at the ring's east edge, his back to Moab, facing the people
cyl("G_rise", SAM_G[0] + .3, SAM_G[1], zg(*SAM_G) - .2, 1.0, 1.6, "earth", r_top=1.1)  # a low earth rise at the ring's edge
man("G_samuel_speaking", H["samuel"], *SAM_G, 180, "samuel", dz=.8)
SAUL_G = (RING_C[0] - 4.0, RING_C[1] + 3.0)
man("G_saul_among_his_men", H["saul"], *SAUL_G, 0, "saul")
for k, (dx, dy) in enumerate([(-1.0, 1.2), (-1.2, -1.0), (.9, 1.4), (-2.2, .2)]):
    man(f"G_saul_man{k}", random.uniform(1.6, 1.7), SAUL_G[0] + dx, SAUL_G[1] + dy, 0, "jonathan" if k == 0 else "avg")
SONS = (RING_C[0] - 6.0, RING_C[1] - 7.0)
man("G_joel", 1.70, *SONS, 0, "kish"); man("G_abiah", 1.66, SONS[0] + .2, SONS[1] - .8, 0, "kish")
n_g = 0
for k in range(220):  # the people west of the ring, facing Samuel
    x, y = random.uniform(-60, -11), RING_C[1] + random.uniform(-30, 30)
    if math.hypot(x - SAUL_G[0], y - SAUL_G[1]) < 3 or math.hypot(x - SONS[0], y - SONS[1]) < 2:
        continue
    man(f"G_person{k:03d}", random.uniform(1.52, 1.72), x, y, face_to(x, y, *SAM_G), "avg")
    n_g += 1

# ---------------------------------------------------------------- T: the threshing floor in an Ephraim village
TC = (0.0, Y["T"])
use(ground)
cyl("T_floor", *TC, zg(*TC) - .3, .32, 6.0, "threshing", segs=32)
for k in range(24):
    a = k * 2 * math.pi / 24
    x, y = TC[0] + 6.2 * math.cos(a), TC[1] + 6.2 * math.sin(a)
    box(f"T_kerb{k:02d}", x - .25, x + .25, y - .25, y + .25, zg(x, y) - .2, zg(x, y) + .2, "fieldstone")
OLDH = (TC[0] - 11.0, TC[1] - 7.0)
box("T_old_mans_house", OLDH[0] - 4, OLDH[0] + 4, OLDH[1] - 3.5, OLDH[1] + 3.5, zg(*OLDH) - .5, zg(*OLDH) + 2.4, "fieldstone")
for k, (dx, dy) in enumerate([(14, -4), (-4, -14), (10, 12), (-14, 8)]):
    x, y = TC[0] + dx, TC[1] + dy
    box(f"T_house{k}", x - 3.5, x + 3.5, y - 3, y + 3, zg(x, y) - .5, zg(x, y) + 2.3, "fieldstone")
use(thr)
man("T_jonathan_opening", H["jonathan"], TC[0] + .6, TC[1] + .4, 200, "jonathan", bow_deg=40)
man("T_messenger", 1.66, TC[0] + 1.6, TC[1] + 1.2, 200, "avg")
box("T_bundle", TC[0] - .35, TC[0] + .15, TC[1] - .2, TC[1] + .2, zg(*TC) + .02, zg(*TC) + .25, "bundle")
OLDM = (TC[0] - 2.4, TC[1] - 1.6)
man("T_old_man", 1.62, *OLDM, face_to(*OLDM, *TC), "kish")
for k in range(7):
    a = math.radians(200 + k * 22)
    x, y = TC[0] + 3.4 * math.cos(a), TC[1] + 3.4 * math.sin(a)
    man(f"T_villager{k}", random.uniform(1.56, 1.7), x, y, face_to(x, y, *TC), "avg")

# ---------------------------------------------------------------- cameras
use(cams)


def at(x, y, dz):
    return (x, y, zg(x, y) + dz)


camera("B1_bezek_muster_ws", at(60, 95, 6.0), at(140, 30, 0), 35)
camera("B2_counting_by_tens", at(COUNT[0] - 4.5, COUNT[1] + 3.5, 1.5), at(COUNT[0] - 1.5, COUNT[1] + .3, 1.3), 35)
camera("B3_samuel_arrives", at(SAUL_B[0] + 4.0, SAUL_B[1] + 4.0, 1.6), at(SAM_B[0], SAM_B[1], 1.6), 50)
camera("B4_brow_answer_toward_gilead", at(BROW[0] - 7.0, 3.0, 1.7), (24000, 0, 0), 35)
camera("F1_chain_across_the_ford", at(-22.0, Y["F"] + 14.0, 1.4), at(0, Y["F"], .6), 28)
camera("F2_saul_in_the_deepest", (-3.0, Y["F"] + 3.0, .75), (0, Y["F"], .9), 50)  # just above the water (-0.15)
camera("G1_gilgal_ring_ws", at(-80.0, Y["G"] + 40.0, 9.0), at(5.0, Y["G"], 1.0), 35)
camera("G2_samuel_from_the_people", at(-12.0, Y["G"] + 1.0, 1.6), at(SAM_G[0], SAM_G[1], 1.5), 85)
camera("G3_whose_ox_saul", at(SAUL_G[0] + 2.2, SAUL_G[1] - 1.4, 1.7), at(SAUL_G[0], SAUL_G[1], 1.85), 50)
camera("G4_sky_over_moab_behind_samuel", at(-30.0, Y["G"], 1.6), (SAM_G[0] + 400, Y["G"], 120), 28)
camera("T1_threshing_floor_faces", at(TC[0] + 4.5, TC[1] + 3.5, 1.5), at(TC[0] - 1.0, TC[1] - .6, 1.2), 35)
camera("T2_old_man_from_gibeah", at(OLDM[0] + 1.6, OLDM[1] + 1.0, 1.5), at(OLDM[0], OLDM[1], 1.5), 50)
camera("TOP_gilgal", (0, Y["G"], 150), (0, Y["G"], 0), 50, ortho_scale=110)
sun("Sun_ep03", 100, 45)
sc.camera = bpy.data.objects["G1_gilgal_ring_ws"]


# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


def show(*names):
    for c in (bez, bez_brow, ford, gil, thr):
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


area = 700 * 550 / 10000
check("11:8: the hilltop could hold the text's number standing", area * 10000 > 330000 * 1.0,
      f"{area:.0f} ha of hilltop; 330,000 men at 1 m² each is 33 ha (What's Real: 'elef may be a unit, not a thousand)")
dg = show("B_brow_answer")
blk, who = ray(dg, at(BROW[0] - 1.0, 0, 1.84), (24000, 0, 300), ignore=("B_saul",))
check("The brow at Bezek looks across the valley to Gilead", not blk, "clear to the Gilead hills" if not blk else f"blocked by {who}")
deep = -min(zg(x / 10, Y["F"]) for x in range(-140, 141)) - .15
avg_chest, saul_chest = .72 * 1.65, .72 * H["saul"]
check("The ford: chest-deep at the deepest, standing", avg_chest - .15 < deep < .818 * 1.58,
      f"{deep:.2f} m of water at the deepest; an average man's chest {avg_chest:.2f} m, a short man's shoulder {.818 * 1.58:.2f} m; Saul's chest {saul_chest:.2f} m, so he stands there")
dg = show("G_gilgal_farewell")
far = (-60.0, Y["G"] + 25.0)
blk, who = ray(dg, at(*far, 1.55), (SAM_G[0], SAM_G[1], zg(*SAM_G) + .8 + 1.5), ignore=("G_samuel",))
check("Gilgal: Samuel on his rise in sight from the back of the crowd", not blk,
      f"{math.dist(far, SAM_G):.0f} m, over {n_g} stand-ins; {'clear' if not blk else 'blocked by ' + who}")
check("T: the old man's house is close to the floor", math.dist(OLDH, TC) < 16, f"{math.dist(OLDH, TC):.0f} m from the floor's centre to his door wall")
show()
finish(sc, __file__, ["B1_bezek_muster_ws", "B4_brow_answer_toward_gilead", "F1_chain_across_the_ford", "F2_saul_in_the_deepest",
                      "G1_gilgal_ring_ws", "G2_samuel_from_the_people", "G4_sky_over_moab_behind_samuel", "T1_threshing_floor_faces",
                      "TOP_gilgal"], "ep03",
       views={"B1_bezek_muster_ws": ["B_bezek_muster"], "B4_brow_answer_toward_gilead": ["B_brow_answer"],
              "F1_chain_across_the_ford": ["F_ford_chain"], "F2_saul_in_the_deepest": ["F_ford_chain"],
              "G1_gilgal_ring_ws": ["G_gilgal_farewell"], "G2_samuel_from_the_people": ["G_gilgal_farewell"],
              "G4_sky_over_moab_behind_samuel": ["G_gilgal_farewell"], "T1_threshing_floor_faces": ["T_threshing_floor"],
              "TOP_gilgal": ["G_gilgal_farewell"]})
