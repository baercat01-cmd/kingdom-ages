"""Mizpah, 1 Sam 10:17-25: the assembly camp, the baggage lines and the hilltop (bible/sets/mizpah-assembly-ep02.md).
Episode 2, shots 02-199 to 02-261.

Run:  blender -b --factory-startup --python blender/sets/mizpah_assembly_ep02.py -- [--previews]
Built on top of mizpah_and_the_stone.blend (Ep 1): the same hill, village and altar, eighteen years on.
Plan coords as Ep 1: origin the open summit (z 0), x east, y south (page down). Angles below are sheet
angles: 0 = east, 90 = south, 180 = west. The assembly stands on the open west slope below the altar;
the tribes camp round the hill below the village; Benjamin camps west, Judah next to it on the south-west.
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
from _derive import open_base
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

sc = open_base("mizpah_and_the_stone.blend", "MIZPAH_root",
               hide=["MIZPAH_1056", "STONE_1056_new", "STONE_1038_day2", "DAY2_163_walk", "CAMERAS"])
random.seed(10)
C.PALETTE.update(goathair=(0.12, 0.10, 0.09), pack=(0.52, 0.44, 0.32), sack=(0.66, 0.60, 0.48),
                 donkey=(0.42, 0.38, 0.34), bag=(0.86, 0.82, 0.70), uncle=(0.55, 0.35, 0.65),
                 jonathan=(0.95, 0.55, 0.15), judah=(0.20, 0.18, 0.16), flame=(1.0, 0.55, 0.20), scroll=(0.80, 0.72, 0.55))
camp = collection("EP02_camp")
est = collection("EP02_dayM1_establish", hide=True)
nfire = collection("EP02_night_fires", hide=True)
nbag = collection("EP02_night_baggage", hide=True)
asm = collection("EP02_assembly", hide=True)
found = collection("EP02_found", hide=True)            # Jonathan and the men who ran after him
sit_d = collection("EP02_saul_sitting_day", hide=True)  # 249: down on the ground in the nook
stand = collection("EP02_saul_standing", hide=True)     # 251-: on his feet
pres = collection("EP02_presented", hide=True)
scrl = collection("EP02_scroll", hide=True)
cams = collection("EP02_CAMERAS")

ALTAR = (-42.0, 0.0)
H = {"saul": 1.98, "samuel": 1.65, "kish": 1.68, "uncle": 1.68, "jonathan": 1.72}
SHOULDER = 0.818 * H["saul"]


def zm(x, y):  # Ep 1's hill (mizpah_and_the_stone.py): flat summit r<45, 8 % falling to 14 % on the west
    r = math.hypot(x, y)
    if r < 45:
        return 0.0
    west = max(0.0, -x / r)
    return max(-60.0, -(r - 45) * (0.08 + 0.06 * west))


def pol(r, th):
    t = math.radians(th)
    return r * math.cos(t), r * math.sin(t)


def man(name, h, x, y, face, col, **kw):
    return mannequin(name, h, x, y, face, col, z=zm(x, y) + kw.pop("dz", 0.0), **kw)


def face_to(x, y, tx, ty):
    return math.degrees(math.atan2(ty - y, tx - x))


def seated(name, h, x, y, face, col, seat=0.0):
    """A figure sitting on the ground (or on a seat this high): a standing mannequin sunk so its crown is at seat + 0.52 h."""
    return man(name, h, x, y, face, col, dz=0.52 * h - h + seat)


# ---------------------------------------------------------------- the camp round the hill (always on)
SECT = {"Benjamin": 178, "Judah": 148, "Simeon": 118, "Reuben": 88, "Gad": 58, "Manasseh": 28, "Ephraim": 358,
        "Issachar": 328, "Zebulun": 298, "Asher": 268, "Naphtali": 238, "Dan": 208}
NIGHT_B, NIGHT_J = (160.0, 165.5), (160.0, 161.5)  # (r, angle): Kish's family fire; the Judah fire across the gap
NOOK = (203.0, 172.0)                               # where Saul sits among the packs
AISLE = (169.0, 175.5)                              # a path up the hill: no tents, so the nook sees Samuel's fire
use(camp)
n_tent = n_fire = 0
for tribe, th0 in SECT.items():
    for k in range(9):
        th = th0 + random.uniform(-13, 13)
        if AISLE[0] < th < AISLE[1] or abs(th - 163.5) < 2.5:  # the aisle, and the narrow gap Benjamin|Judah
            continue
        r = random.uniform(122, 188)
        x, y = pol(r, th)
        if math.hypot(x - pol(*NIGHT_B)[0], y - pol(*NIGHT_B)[1]) < 9:
            continue
        a = math.radians(th + 90)
        dx, dy = 2.0 * abs(math.cos(a)) + 1.5 * abs(math.sin(a)), 2.0 * abs(math.sin(a)) + 1.5 * abs(math.cos(a))
        z = zm(x, y)
        box(f"Tent_{tribe}_{k}", x - dx, x + dx, y - dy, y + dy, z - .3, z + 1.6, "goathair")
        n_tent += 1
    for k, dth in enumerate((-8, 8)):
        x, y = pol(150, th0 + dth)
        cyl(f"Fire_{tribe}_{k}", x, y, zm(x, y), .25, .45, "charred")
        n_fire += 1
    # baggage lines at the camp's outer edge, then the donkey lines beyond them
    for k in range(70):
        th, r = th0 + random.uniform(-14, 14), random.uniform(198.5, 206)
        x, y = pol(r, th)
        if tribe == "Benjamin" and math.hypot(x - pol(*NOOK)[0], y - pol(*NOOK)[1]) < 1.6:
            continue
        w, d, hgt = random.uniform(.5, 1.0), random.uniform(.4, .7), random.uniform(.45, .95)
        z = zm(x, y)
        box(f"Pack_{tribe}_{k}", x - w / 2, x + w / 2, y - d / 2, y + d / 2, z - .1, z + hgt, random.choice(["pack", "sack"]))
    for k in range(12):
        x, y = pol(212, th0 - 12 + k * 2.2)
        z = zm(x, y)
        box(f"Donkey_{tribe}_{k}", x - .5, x + .5, y - .18, y + .18, z + .55, z + 1.05, "donkey")
        box(f"Donkey_{tribe}_{k}_head", x + .45, x + .75, y - .1, y + .1, z + .9, z + 1.25, "donkey")
    x0, y0 = pol(212, th0 - 13); x1, y1 = pol(212, th0 + 13)
    cyl(f"Tether_post_{tribe}_a", x0, y0, zm(x0, y0), 1.0, .05, "wood")
    cyl(f"Tether_post_{tribe}_b", x1, y1, zm(x1, y1), 1.0, .05, "wood")
# Saul's nook: a wall of piled packs on the uphill side and both flanks, 1.25 m high
NX, NY = pol(*NOOK)
NZ = zm(NX, NY)
ux, uy = -NX / NOOK[0], -NY / NOOK[0]  # unit vector uphill (toward the summit)
vx, vy = -uy, ux
for i, (a, b, w, d, hgt) in enumerate([(.95, 0, 2.6, .45, 1.25), (0, 1.15, .7, 1.6, 1.15), (0, -1.15, .7, 1.6, 1.2)]):
    cx, cy = NX + a * ux + b * vx, NY + a * uy + b * vy
    hw = (abs(w * vx) + abs(d * ux)) / 2; hd = (abs(w * vy) + abs(d * uy)) / 2
    box(f"Nook_packs{i}", cx - hw, cx + hw, cy - hd, cy + hd, NZ - .1, NZ + hgt, "pack")
BAG = (NX + .95 * ux + .9 * vx, NY + .95 * uy + .9 * vy, NZ + 1.25)  # Ahinoam's bag on top of the uphill wall, at his shoulder
box("Ahinoam_bag", BAG[0] - .22, BAG[0] + .22, BAG[1] - .16, BAG[1] + .16, BAG[2], BAG[2] + .38, "bag")
box("Samuel_hearth", ALTAR[0] - 3.2, ALTAR[0] - 2.2, -.5, .5, -.05, .25, "charred")  # the one fire still burning up the hill
FLAME = (ALTAR[0] - 2.7, 0.0, 0.55)
sphere("Fire_samuel_flame", *FLAME, .25, "flame")

# ---------------------------------------------------------------- Day M-1, late afternoon: the bag set down
use(est)
BAG_EST = (NX + 0.3 * vx - 4.0 * vx, NY + 0.3 * vy - 4.0 * vy)
man("Saul_setting_bag", H["saul"], BAG_EST[0] + .6 * ux, BAG_EST[1] + .6 * uy, face_to(0, 0, -ux, -uy), "saul", bow_deg=55)

# ---------------------------------------------------------------- Night M-1: the family fire and the Judah fire
use(nfire)
bx, by = pol(*NIGHT_B); jx, jy = pol(*NIGHT_J)
cyl("Fire_benjamin_family", bx, by, zm(bx, by), .3, .45, "charred")
sphere("Fire_benjamin_family_flame", bx, by, zm(bx, by) + .45, .22, "flame")
cyl("Fire_judah_next", jx, jy, zm(jx, jy), .3, .45, "charred")
sphere("Fire_judah_next_flame", jx, jy, zm(jx, jy) + .45, .22, "flame")
for nm, h, col, a in (("Kish_fire", H["kish"], "kish", 200), ("Uncle_fire", H["uncle"], "uncle", 300),
                      ("Jonathan_fire", H["jonathan"], "jonathan", 60)):
    px, py = bx + 1.3 * math.cos(math.radians(a)), by + 1.3 * math.sin(math.radians(a))
    seated(nm, h, px, py, face_to(px, py, bx, by), col)
SAUL_SHADOW = (bx + 3.6 * math.cos(math.radians(130)), by + 3.6 * math.sin(math.radians(130)))
seated("Saul_in_shadow", H["saul"], *SAUL_SHADOW, face_to(*SAUL_SHADOW, bx, by), "saul")
for k, a in enumerate((20, 100, 170, 250, 320)):
    px, py = jx + 1.3 * math.cos(math.radians(a)), jy + 1.3 * math.sin(math.radians(a))
    seated(f"Judah_fire_man{k}", random.uniform(1.6, 1.7), px, py, face_to(px, py, bx, by) if k in (1, 2) else face_to(px, py, jx, jy), "judah")

# ---------------------------------------------------------------- Night M-1, late: Saul among the packs, Jonathan beside him
use(nbag)
# at night he sits up on a pack in the nook, looking up the hill; in the morning he is down on the ground in it
box("Night_seat_pack", NX - .3, NX + .3, NY - .3, NY + .3, NZ - .1, NZ + .5, "sack")
seated("Saul_nook_night", H["saul"], NX, NY, face_to(NX, NY, NX + ux, NY + uy), "saul", seat=.5)
JN = (NX - .2 * ux + .75 * vx, NY - .2 * uy + .75 * vy)
seated("Jonathan_beside_night", H["jonathan"], *JN, face_to(*JN, NX + ux, NY + uy), "jonathan")

# ---------------------------------------------------------------- Day M, morning: the assembly by tribes on the west slope
use(asm)
SAM_RISE = (ALTAR[0] - 4.0, 0.0)  # the brow below the altar: the edge of the flat summit
man("Samuel_on_the_rise", H["samuel"], *SAM_RISE, 180, "samuel")
for k, dy in enumerate((-2.2, 2.2)):  # whoever works the lot: beside the altar, kept out of frame [DOC 10:20-21 unstated]
    man(f"Priest{k}", 1.66, ALTAR[0] + .5, dy, 180, "avg")
ORDER = ["Dan", "Naphtali", "Asher", "Zebulun", "Issachar", "Manasseh", "Ephraim", "Gad", "Reuben", "Simeon", "Judah", "Benjamin"]
crowd_h = []
BLOCK = {}
for i, tribe in enumerate(ORDER):
    th0 = 212 - i * 6.0   # Dan at the north end of the arc, Benjamin last at the south end (146)
    BLOCK[tribe] = th0
    for row in range(4):
        for col in range(5):
            if tribe == "Benjamin":
                continue  # Benjamin stands by families, below
            th = th0 + (col - 2) * 1.0 + random.uniform(-.2, .2)
            r = 62 + row * 1.1 + random.uniform(-.2, .2)
            x, y = pol(r, th)
            h = random.uniform(1.56, 1.70); crowd_h.append(h)
            man(f"Tribe_{tribe}_{row}{col}", h, x, y, face_to(x, y, *SAM_RISE), "judah" if tribe == "Judah" else "avg")
# Benjamin by families: four groups with gaps; Matri (Kish's family) nearest Samuel, a gap where Saul should stand
FAMS = [("Matri", 0.0), ("Fam2", 1.9), ("Fam3", 3.8), ("Fam4", 5.7)]
SAUL_GAP = None
A10_EYE = pol(56, 150.5)


def behind_gap(x, y):
    """Q-208: on A10's line through the empty place and beyond it (the rear rank must not fill the gap)."""
    ex, ey = A10_EYE; gx, gy = SAUL_GAP
    dx, dy = gx - ex, gy - ey; L = math.hypot(dx, dy)
    t = ((x - ex) * dx + (y - ey) * dy) / L / L
    lat = abs((x - ex) * dy - (y - ey) * dx) / L
    return t > .9 and lat < .75
for fam, off in FAMS:
    for k in range(5):
        th = BLOCK["Benjamin"] + 2.6 - off * .55 + (k % 3) * .55
        r = 62 + (k // 3) * 1.1 + (1.0 if fam != "Matri" else 0)
        x, y = pol(r, th)
        if fam == "Matri" and k in (0, 1, 2, 3):
            # Q-208: Saul's empty place is in the front row, at his father's side; the uncle beyond it, Jonathan behind Kish
            nm, h, col = [("Kish_asm", H["kish"], "kish"), (None, 0, None), ("Uncle_asm", H["uncle"], "uncle"),
                          ("Jonathan_asm", H["jonathan"], "jonathan")][k]
            if nm is None:
                SAUL_GAP = (x, y)
                continue
        else:
            if SAUL_GAP and behind_gap(x, y):
                continue
            nm, h, col = f"Benjamin_{fam}_{k}", random.uniform(1.56, 1.70), "avg"
            crowd_h.append(h)
        man(nm, h, x, y, face_to(x, y, *SAM_RISE), col)

# ---------------------------------------------------------------- Day M: found among the packs, standing among the men who ran
use(stand)
man("Saul_standing_nook", H["saul"], NX, NY, face_to(NX, NY, NX + ux, NY + uy), "saul")
use(sit_d)
seated("Saul_nook_day", H["saul"], NX, NY, face_to(NX, NY, NX + ux, NY + uy), "saul")
use(found)
man("Jonathan_found", H["jonathan"], NX + 1.5 * ux - .45 * vx, NY + 1.5 * uy - .45 * vy, face_to(0, 0, -ux, -uy), "jonathan")
RING = []
for k, (a, b) in enumerate([(2.0, -1.2), (2.3, .4), (1.9, 1.6), (.8, 2.2), (-.6, 2.0), (2.8, -.5), (3.1, 1.1), (1.0, -2.1)]):
    px, py = NX + a * ux + b * vx, NY + a * uy + b * vy
    h = random.uniform(1.58, 1.70); crowd_h.append(h)
    man(f"Runner{k}", h, px, py, face_to(px, py, NX, NY), "avg")
    RING.append((px, py, h))
# 247: Jonathan's last 26 m into the baggage lines, 5 s (5.2 m/s); the camera follows 8 m behind
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
RUN0 = (NX + 28 * ux + .5 * vx, NY + 28 * uy + .5 * vy)
RUN1 = (NX + 2.2 * ux + .5 * vx, NY + 2.2 * uy + .5 * vy)
runner = man("Jonathan_running_247", H["jonathan"], *RUN0, face_to(0, 0, -ux, -uy), "jonathan", bow_deg=12)
for f, (rx, ry) in ((1, RUN0), (120, RUN1)):
    runner.location = (rx, -ry, zm(rx, ry))
    runner.keyframe_insert("location", frame=f)

# ---------------------------------------------------------------- Day M: presented; Samuel beside him on the rise
use(pres)
man("Saul_presented", H["saul"], SAM_RISE[0] - .2, .9, 180, "saul")  # beside Samuel_on_the_rise (EP02_assembly)

# ---------------------------------------------------------------- Day M, midday: the scroll
use(scrl)
SC = (ALTAR[0] - 1.6, 1.4)
box("Writing_stone", SC[0] - .35, SC[0] + .35, SC[1] - .3, SC[1] + .3, -.05, .45, "fieldstone")
seated("Samuel_writing", H["samuel"], SC[0], SC[1], 180, "samuel")
# Q-208: the scroll open across both knees, a roll at each end, the reed at the line he is writing
box("Scroll_open_sheet", SC[0] - .62, SC[0] - .34, SC[1] - .22, SC[1] + .22, .5, .505, "scroll")
for k, yy in enumerate((SC[1] - .25, SC[1] + .25)):
    cyl(f"Scroll_roll{k}", SC[0] - .48, yy, .505, .3, .035, "scroll", rot=(0, 90, 0))
cyl("Reed_pen", SC[0] - .5, SC[1] + .05, .56, .2, .005, "wood", rot=(0, 35, 20))
REED_TIP = (SC[0] - .5, SC[1] + .05, .505)
cyl("Scroll_laid_up", ALTAR[0] + .2, -.95, .0, .3, .05, "scroll", rot=(90, 0, 0))  # laid by the altar's foot [DRAMA]

# ---------------------------------------------------------------- cameras
use(cams)
sc.frame_start, sc.frame_end, sc.render.fps = 1, 120, 24


def at(x, y, dz):
    return (x, y, zm(x, y) + dz)


def P(a, b, dz):  # a point a metres uphill and b metres across from the nook
    return at(NX + a * ux + b * vx, NY + a * uy + b * vy, dz)


bag_est = (BAG_EST[0], BAG_EST[1], zm(*BAG_EST) + .3)
box("Bag_set_down_est", bag_est[0] - .22, bag_est[0] + .22, bag_est[1] - .16, bag_est[1] + .16, bag_est[2] - .3, bag_est[2] + .08, "bag", coll=est)
camera("Z1_199_bag_set_down", (bag_est[0] - .9 * ux + .3 * vx, bag_est[1] - .9 * uy + .3 * vy, bag_est[2] + .25), bag_est, 85)
z2 = camera("Z2_200_pull_out", (bag_est[0] - 2.5 * ux, bag_est[1] - 2.5 * uy, bag_est[2] + 1.0), bag_est, 35)
e1 = Vector((bag_est[0] - 2.5 * ux, -(bag_est[1] - 2.5 * uy), bag_est[2] + 1.0))
e2x, e2y = NX - 70 * ux, NY - 70 * uy
e2 = Vector((e2x, -e2y, zm(e2x, e2y) + 22))
r1 = (Vector((bag_est[0], -bag_est[1], bag_est[2])) - e1).to_track_quat("-Z", "Y").to_euler()
r2 = (Vector((-10, 0, 2)) - e2).to_track_quat("-Z", "Y").to_euler()
for f, e, r in ((1, e1, r1), (120, e2, r2)):
    z2.location, z2.rotation_euler = e, r
    z2.keyframe_insert("location", frame=f); z2.keyframe_insert("rotation_euler", frame=f)
fx, fy = bx + 6.5 * math.cos(math.radians(320)), by + 6.5 * math.sin(math.radians(320))
camera("Z3_201_family_fire", at(fx, fy, 1.3), at(bx, by, .6), 35)
ob = bpy.data.objects
jon = ob["Jonathan_fire"].location
camera("Z4_202_next_fire_over_jonathan", (bx + 1.9 * math.cos(math.radians(80)), by + 1.9 * math.sin(math.radians(80)), zm(bx, by) + 1.0), at(jx, jy, .8), 85)
camera("Z5_jonathan_single_fire", at(bx - .6, by - .9, .85), (jon.x, -jon.y, jon.z + .55 * H["jonathan"] - .05), 50)
camera("Z7_213_stick_in_fire", at(bx + .9, by + .5, .7), at(bx, by, .35), 85)
camera("Z10_216_nook_toward_samuels_fire", P(-1.8, -.6, 1.7), FLAME, 35)
camera("Z11_217_two_in_the_packs", P(-2.4, 1.6, 1.1), P(.2, .4, .6), 35)
camera("Z12_saul_single_nook", P(-.4, 1.9, .9), P(0, 0, .85), 50)
camera("A1_222_assembly_ews", at(*pol(165, 180), 20.0), (-58, 0, -1.0), 50)  # from down the slope over the camp: the people below him
camera("A2_223_samuel_from_the_crowd", (SAM_RISE[0] - 2.3, .5, zm(SAM_RISE[0] - 2.3, .5) + 1.25), (SAM_RISE[0], 0, zm(*SAM_RISE) + 1.5), 50)  # low, from the front of the crowd
camera("A3_226_over_samuel_to_the_tribes", (SAM_RISE[0] + 2.5, .8, 1.9), at(*pol(68, 180), 1.0), 35)
a4 = camera("A4_227_track_front_of_tribes", at(*pol(57, 200), 1.6), at(*pol(63, 200), 1.4), 50)
for f, th in ((1, 200), (120, 186)):
    ex, ey = pol(57, th); tx, ty = pol(63, th)
    e = Vector((ex, -ey, zm(ex, ey) + 1.6)); t = Vector((tx, -ty, zm(tx, ty) + 1.4))
    a4.location, a4.rotation_euler = e, (t - e).to_track_quat("-Z", "Y").to_euler()
    a4.keyframe_insert("location", frame=f); a4.keyframe_insert("rotation_euler", frame=f)
kish = ob["Kish_asm"].location
camera("A6_230_kish", (kish.x + 2.2, -kish.y + 1.0, kish.z + 1.5), (kish.x, -kish.y, kish.z + 1.55), 50)
camera("A8_233_benjamin_last", at(*pol(55, 150), 1.7), at(*pol(64, 147), 1.2), 35)
camera("A10_240_the_gap", at(*A10_EYE, 1.6), at(*SAUL_GAP, 1.3), 35)
camera("A11_245_samuel_locked", (SAM_RISE[0] - 2.4, .4, zm(*SAM_RISE) + 1.5), (SAM_RISE[0], 0, zm(*SAM_RISE) + 1.52), 85)
a12 = camera("A12_247_follow_jonathan", at(RUN0[0] + 8 * ux, RUN0[1] + 8 * uy, 1.7), at(*RUN0, 1.2), 35)
for f, (rx, ry) in ((1, RUN0), (120, RUN1)):
    e = Vector((rx + 8 * ux, -(ry + 8 * uy), zm(rx + 8 * ux, ry + 8 * uy) + 1.7)); t = Vector((rx - 6 * ux, -(ry - 6 * uy), zm(rx, ry) + .6))
    a12.location, a12.rotation_euler = e, (t - e).to_track_quat("-Z", "Y").to_euler()
    a12.keyframe_insert("location", frame=f); a12.keyframe_insert("rotation_euler", frame=f)
camera("A13_248_the_bag", P(2.2, .9, 1.25), BAG, 85)
camera("A14_249_saul_among_packs", P(1.3, .35, 2.15), P(-.05, 0, .75), 50)  # Q-208: over Jonathan's shoulder and higher, so Saul's eyes clear the pack
a15 = camera("A15_251_stands_tilt", P(1.5, -.2, 1.6), P(0, 0, 1.3), 35)  # eye-level in the crowd; tilts from chest to face
e15 = a15.location.copy()
for f, zt in ((1, 1.3), (48, 1.85)):
    t = Vector(P(0, 0, zt)); t.y = -t.y
    a15.rotation_euler = (t - e15).to_track_quat("-Z", "Y").to_euler()
    a15.keyframe_insert("rotation_euler", frame=f)
camera("A17_253_samuel_beside_him", (SAM_RISE[0] - 4.5, 0, zm(SAM_RISE[0] - 4.5, 0) + 1.6), (SAM_RISE[0], 0, 1.4), 50)
camera("A18_256_over_them_to_the_crowd", (SAM_RISE[0] + 3.0, -1.5, 2.2), at(*pol(66, 175), .8), 28)
camera("A19_259_reed_on_scroll", (SC[0] - 1.0, SC[1] + .45, 1.05), REED_TIP, 100)  # Q-208: angled down to the contact point
camera("A20_260_scroll_laid_up", (ALTAR[0] - .5, -1.9, .5), (ALTAR[0] + .2, -.95, .05), 85)
camera("TOP_assembly", (-110, 60, 400), (-110, 60, 0), 50, ortho_scale=320)
sun("Sun_EP02_morning", 95, 40)  # Day M about 08:30, early May: behind Samuel, on the people's faces
sc.camera = ob["A1_222_assembly_ews"]


# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


def show(*names):
    for c in (est, nfire, nbag, asm, found, sit_d, stand, pres, scrl):
        c.hide_viewport = c.hide_render = c.name not in names
    bpy.context.view_layer.update()
    return bpy.context.evaluated_depsgraph_get()


def ray(dg, a, b, ignore=()):
    a = Vector((a[0], -a[1], a[2])); b = Vector((b[0], -b[1], b[2])); d = b - a
    n, left = d.normalized(), d.length - .05
    while left > 0:  # step past the figures named in ignore (the eye may start inside its own head)
        hit, loc, nrm, idx, o, mtx = sc.ray_cast(dg, a, n, distance=left)
        if not hit:
            return False, "-"
        if not any(o.name.startswith(i) for i in ignore):
            return True, o.name
        left -= (loc - a).length + .01
        a = loc + n * .01
    return False, "-"


saul_head = (NX, NY, NZ + 0.52 * H["saul"] - .08)
dg = show("EP02_night_baggage")
blk, who = ray(dg, (NX, NY, NZ + .5 + .52 * H["saul"] - .12), FLAME, ignore=("Saul_nook", "Fire_samuel"))
check("216: Samuel's fire up the hill is in sight from the nook", not blk, "clear" if not blk else f"blocked by {who}")
dg = show("EP02_assembly")
views = [("Samuel on the rise", (SAM_RISE[0], 0, zm(*SAM_RISE) + 1.55)), ("Kish's family", at(*SAUL_GAP, 1.55)),
         ("the Judah block front", at(*pol(62, BLOCK["Judah"]), 1.55))]
res = [(lbl, *ray(dg, e, saul_head, ignore=("Saul", "Samuel_on"))) for lbl, e in views]
check("Saul is hidden among the packs from the assembly", all(r[1] for r in res), "; ".join(f"{l}: {'hidden by ' + w if b else 'SEEN'}" for l, b, w in res))
d_run = math.dist(SAUL_GAP, (NX, NY))
check("The run from the families to the baggage", 80 < d_run < 200, f"{d_run:.0f} m: about {d_run / 5.2:.0f} s at a run; Samuel's rise to the nook {math.dist(SAM_RISE, (NX, NY)):.0f} m")
check("Samuel stands above the people", zm(*SAM_RISE) - zm(*pol(62, 180)) > 1.5,
      f"his feet {zm(*SAM_RISE) - zm(*pol(62, 180)):.1f} m above the front row on the west, {zm(*SAM_RISE) - zm(*pol(66, 146)):.1f} m above Benjamin's")
d_fires = math.dist((bx, by), (jx, jy))
check("The narrow space between the tribes' fires", 8 < d_fires < 14, f"{d_fires:.1f} m between Kish's fire and Judah's")
dg = show("EP02_night_fires")
blk, who = ray(dg, (bx + 1.3 * math.cos(math.radians(60)), by + 1.3 * math.sin(math.radians(60)), zm(bx, by) + .52 * H["jonathan"] - .1), (jx, jy, zm(jx, jy) + .7), ignore=("Judah_fire", "Fire_judah", "Jonathan_fire"))
check("202/205: Jonathan sees the men at the next fire", not blk, "clear" if not blk else f"blocked by {who}")
hmax = max(crowd_h)
check("10:23: the crowd's heads come to his shoulders", hmax <= 0.868 * H["saul"],
      f"tallest of {len(crowd_h)} men {hmax:.2f} m; Saul's shoulder {SHOULDER:.2f}, chin {0.868 * H['saul']:.2f}, crown {H['saul']}")
dg = show("EP02_found", "EP02_saul_standing")
sc.camera = a15
fr = {}
for f in (1, 48):
    sc.frame_set(f)
    fr[f] = world_to_camera_view(sc, a15, Vector((NX, -NY, NZ + H["saul"] - .12))).y
check("251: the tilt finds his face", fr[1] > 1.0 and 0.3 < fr[48] < .9, f"his face at {fr[1]:.2f} of frame height at frame 1 (above the frame), {fr[48]:.2f} at frame 48")
sc.frame_set(1)
z1 = ob["Z1_199_bag_set_down"]
v = world_to_camera_view(sc, z1, Vector((bag_est[0], -bag_est[1], bag_est[2])))
check("199: the bag fills the ECU", 0.3 < v.x < .7 and .3 < v.y < .7 and v.z < 1.2, f"bag centre at ({v.x:.2f}, {v.y:.2f}), {v.z:.2f} m from the lens")
dg = show("EP02_night_baggage")
blk, who = ray(dg, P(2.2, .9, 1.25), (BAG[0], BAG[1], BAG[2] + .2), ignore=("Ahinoam_bag",))
check("248: Jonathan sees the bag as he comes", not blk, "clear" if not blk else f"blocked by {who}")
dg = show("EP02_assembly")
far = (SAUL_GAP[0] + 12 * (SAUL_GAP[0] - A10_EYE[0]) / math.dist(SAUL_GAP, A10_EYE), SAUL_GAP[1] + 12 * (SAUL_GAP[1] - A10_EYE[1]) / math.dist(SAUL_GAP, A10_EYE))
blk, who = ray(dg, at(*A10_EYE, 1.6), at(*far, 1.3))
check("240: the empty place reads in A10 (nobody behind it)", not blk, "open ground through the gap" if not blk else f"filled by {who}")
dg = show("EP02_found", "EP02_saul_sitting_day")
sd = bpy.data.objects["Saul_nook_day"].location
blk, who = ray(dg, P(1.3, .35, 2.15), (sd.x, -sd.y, sd.z + .936 * H["saul"]), ignore=("Saul_nook_day",))
check("249: Jonathan sees his father's eyes over the pack", not blk, "clear" if not blk else f"blocked by {who}")
check("Camp counts", n_tent > 80, f"{n_tent} shelters, {n_fire} cooking fires, 12 baggage and donkey lines; the aisle up to Samuel kept open")

show()
finish(sc, __file__, ["TOP_assembly", "Z2_200_pull_out", "Z3_201_family_fire", "Z10_216_nook_toward_samuels_fire",
                      "A1_222_assembly_ews", "A2_223_samuel_from_the_crowd", "A3_226_over_samuel_to_the_tribes",
                      "A10_240_the_gap", "A14_249_saul_among_packs", "A15_251_stands_tilt", "A17_253_samuel_beside_him",
                      "A18_256_over_them_to_the_crowd"], "mizpah_ep02",
       views={"TOP_assembly": ["EP02_assembly"], "Z2_200_pull_out": ["EP02_dayM1_establish"],
              "Z3_201_family_fire": ["EP02_night_fires"], "Z10_216_nook_toward_samuels_fire": ["EP02_night_baggage"],
              "A1_222_assembly_ews": ["EP02_assembly"], "A2_223_samuel_from_the_crowd": ["EP02_assembly"],
              "A3_226_over_samuel_to_the_tribes": ["EP02_assembly"], "A10_240_the_gap": ["EP02_assembly"],
              "A14_249_saul_among_packs": ["EP02_found", "EP02_saul_sitting_day"], "A15_251_stands_tilt": ["EP02_found", "EP02_saul_standing"],
              "A17_253_samuel_beside_him": ["EP02_presented", "EP02_assembly"],
              "A18_256_over_them_to_the_crowd": ["EP02_presented", "EP02_assembly"]})
