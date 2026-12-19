"""Gibeah as "the hill of God" (1 Sam 10:5-16): the road up past a Philistine post, the street below the high place,
the high place above the town, the lane, and the roof of Saul's house (bible/sets/gibeah-hill-of-god.md).
Episode 2, shots 02-139 to 02-165 and 02-183 to 02-192.

Run:  blender -b --factory-startup --python blender/sets/gibeah_hill_of_god.py -- [--previews]
Built on top of gibeah_kish_compound.blend: the compound, Saul's house and the lane are the same objects. The
flat ground of the base file is replaced by the hill: the village on a flat top, a knoll 6.5 m higher 85 m
up the page (NNW in the world) for the high place, terraced slopes below, and the road coming up from the
north past the post. Plan coords as the compound sheet: origin its back-left corner, y down the page (SSE).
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

sc = open_base("gibeah_kish_compound.blend", "GIBEAH_root", hide=["SCALE_figures", "CAMERAS"])
bpy.data.objects.remove(bpy.data.objects["Ground"])  # the base's flat plate; the hill below replaces it
random.seed(5)
C.PALETTE.update(phil=(0.55, 0.50, 0.42), prophet=(0.50, 0.38, 0.25), uncle=(0.55, 0.35, 0.65),
                 ahinoam=(0.80, 0.45, 0.60), flame=(1.0, 0.62, 0.30), bag=(0.86, 0.82, 0.70), grass=(0.45, 0.47, 0.30))
hill = collection("EP02_hill")
post = collection("EP02_post", hide=True)
street = collection("EP02_street_band", hide=True)
turn = collection("EP02_turn", hide=True)
hp_sit = collection("EP02_high_place_sitting", hide=True)
lane = collection("EP02_lane_uncle", hide=True)
roof = collection("EP02_roof_night", hide=True)
cams = collection("EP02_CAMERAS")
H = {"saul": 1.98, "servant": 1.58, "uncle": 1.68, "ahinoam": 1.58, "phil": 1.72, "avg": 1.65}
ROOF = 2.6

HP = (15.0, -85.0)      # the high place on the knoll
P = (34.0, -25.0)       # the turn: the path up to the high place leaves the street here
N = (48.0, -62.0)       # where the road comes up onto the hilltop
POST = (62.0, -90.0)    # the Philistine post, beside the road near the top
ROAD = [(150.0, -330.0), (100.0, -175.0), POST, N, P, (34.0, 27.6)]  # from the ridge road up to the lane
TANNUR = (12.5, 18.0)   # Kish's courtyard oven (base file)


def zg(x, y):
    """Flat village top (an ellipse round the compound); terraces falling about 16 % below it; the knoll."""
    e = math.hypot((x - 20) / 75, (y - 8) / 60)
    t = 0.16 * max(0.0, e - 1) * 65
    z = -(math.floor(t / 1.6) * 1.6 + max(0.0, (t % 1.6) - 1.2) * 4)  # 1.6 m terraces: treads, then a riser
    d = math.hypot(x - HP[0], y - HP[1])
    if d < 40:
        z = max(z, 6.5 * 0.5 * (1 + math.cos(math.pi * d / 40)))
    return z


def man(name, h, x, y, face, col, dz=0.0, **kw):
    return mannequin(name, h, x, y, face, col, z=zg(x, y) + dz, **kw)


def seated(name, h, x, y, face, col, z0=None):
    z = zg(x, y) if z0 is None else z0
    return mannequin(name, h, x, y, face, col, z=z + 0.52 * h - h)


def face_to(x, y, tx, ty):
    return math.degrees(math.atan2(ty - y, tx - x))


def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


# ---------------------------------------------------------------- the hill, the road, the path, more houses
use(hill)
heightfield("Hill", -250, 300, -400, 250, 220, 260, zg, "grass")
box("Village_top", -45, 85, -45, 60, -.06, -.01, "earth")
for i in range(len(ROAD) - 1):
    a, b = ROAD[i], ROAD[i + 1]
    n = max(1, int(math.dist(a, b) / 4))
    for k in range(n):
        x, y = lerp(a, b, (k + .5) / n)
        cyl(f"Road_{i}_{k}", x, y, zg(x, y) - .2, .23, 1.6 if i < 4 else 1.7, "bedrock", segs=8)
for k in range(14):  # the path up to the high place
    x, y = lerp(P, HP, (k + .5) / 14)
    cyl(f"HP_path_{k}", x, y, zg(x, y) - .2, .22, .9, "earth", segs=8)
for i, (cx, cy, w, d) in enumerate([(55, -50, 9, 8), (40, -50, 8, 8), (52, -36, 8, 9), (24, -38, 9, 8), (44, -16, 8, 8), (66, -60, 8, 8), (75, -40, 9, 8), (68, -22, 8, 9)]):
    z = zg(cx, cy)
    box(f"Street_house{i}", cx - w / 2, cx + w / 2, cy - d / 2, cy + d / 2, z - 1, z + 2.6, "mud_plaster")
    box(f"Street_house{i}_parapet", cx - w / 2, cx + w / 2, cy - d / 2, cy - d / 2 + .3, z + 2.6, z + 3.1, "mud_plaster")
# the high place: a levelled top, a cold altar, a standing stone, a shade tree [kit/sanctuary §3]
ZH = zg(*HP)
box("HP_level", HP[0] - 7, HP[0] + 7, HP[1] - 7, HP[1] + 7, ZH - 1.0, ZH, "bedrock")
box("HP_altar", HP[0] - 2.7, HP[0] - 1.3, HP[1] - .7, HP[1] + .7, ZH, ZH + .8, "fieldstone")
STONE = (HP[0] + 1.5, HP[1] + 1.0)
box("HP_standing_stone", STONE[0] - .25, STONE[0] + .25, STONE[1] - .2, STONE[1] + .2, ZH, ZH + 1.7, "limestone")
cyl("HP_terebinth_trunk", HP[0] - 4, HP[1] - 3.5, ZH, 3.0, .35, "wood")
sphere("HP_terebinth_crown", HP[0] - 4, HP[1] - 3.5, ZH + 4.2, 3.2, "leaf", scale=(1, 1, .6))
# the Philistine post: a short rough wall on the downhill side of the road, a lookout heap, spears, a fire pit
ux, uy = (N[0] - POST[0]) / math.dist(N, POST), (N[1] - POST[1]) / math.dist(N, POST)  # up the road
vx, vy = -uy, ux                                                                    # across it
ZP = zg(*POST)
for k in range(4):
    cx, cy = POST[0] + (k - 1.5) * 1.6 * ux + 2.6 * vx, POST[1] + (k - 1.5) * 1.6 * uy + 2.6 * vy
    box(f"Post_wall{k}", cx - .8, cx + .8, cy - .45, cy + .45, zg(cx, cy) - .3, zg(cx, cy) + 1.3, "fieldstone")
LOOK = (POST[0] + 2.0 * ux + 4.4 * vx, POST[1] + 2.0 * uy + 4.4 * vy)
box("Post_lookout", LOOK[0] - 1.2, LOOK[0] + 1.2, LOOK[1] - 1.2, LOOK[1] + 1.2, zg(*LOOK) - .3, zg(*LOOK) + 1.5, "fieldstone")
for k in range(3):
    sx, sy = POST[0] + (k - 1) * .25 * ux + 2.0 * vx, POST[1] + (k - 1) * .25 * uy + 2.0 * vy
    cyl(f"Post_spear{k}", sx, sy, zg(sx, sy), 2.2, .02, "wood", rot=(0, 12, 0))
cyl("Post_fire_pit", POST[0] - 2.0 * ux + 3.5 * vx, POST[1] - 2.0 * uy + 3.5 * vy, ZP - .05, .2, .45, "charred")

# ---------------------------------------------------------------- 02-139-143: the post (afternoon)
use(post)
SOLD = (POST[0] + .9 * vx, POST[1] + .9 * vy)
man("Phil_soldier_spear", H["phil"], *SOLD, face_to(*SOLD, POST[0] - 3 * ux, POST[1] - 3 * uy), "phil")
SPEAR_C = (SOLD[0] - 1.0 * vx, SOLD[1] - 1.0 * vy)  # Q-208: level across the road at torso height, butt toward Saul
cyl("Phil_spear_across", *SPEAR_C, ZP + 1.05 - 1.1, 2.2, .025, "wood", rot=(0, 90, math.degrees(math.atan2(vy, -vx))))
man("Phil_lookout", H["phil"], *LOOK, face_to(*LOOK, *ROAD[1]), "phil", dz=1.5)
man("Phil_at_wall", H["phil"], POST[0] + 1.2 * ux + 2.0 * vx, POST[1] + 1.2 * uy + 2.0 * vy, 200, "phil")
SAUL_P = (POST[0] - 1.6 * ux - .3 * vx, POST[1] - 1.6 * uy - .3 * vy)
man("Saul_at_post", H["saul"], *SAUL_P, face_to(*SAUL_P, *SOLD), "saul")
man("Servant_at_post", H["servant"], SAUL_P[0] - .9 * ux - .8 * vx, SAUL_P[1] - .9 * uy - .8 * vy, face_to(*SAUL_P, *SOLD), "servant")
BAGP = (SAUL_P[0] + .25 * vx, SAUL_P[1] + .25 * vy)  # on his shoulder, held out to the soldier
box("Bag_at_post", BAGP[0] - .2, BAGP[0] + .2, BAGP[1] - .15, BAGP[1] + .15, zg(*BAGP) + 1.15, zg(*BAGP) + 1.5, "bag")

# ---------------------------------------------------------------- 02-144-153: the street, the band coming down
use(street)
SAUL_S = lerp(N, P, .78)
man("Saul_in_street", H["saul"], *SAUL_S, face_to(*SAUL_S, *lerp(P, HP, .2)), "saul")
man("Servant_in_street", H["servant"], SAUL_S[0] - 1.2, SAUL_S[1] - 1.0, face_to(*SAUL_S, *P), "servant")
NB = (SAUL_S[0] - 3.0, SAUL_S[1] + 2.6)
man("Neighbour", H["avg"], *NB, face_to(*NB, *SAUL_S), "kish")
for k in range(9):  # the band, a loose column on the lower path
    x, y = lerp(P, HP, .05 + k * .05)
    x += random.uniform(-.6, .6)
    man(f"Prophet{k}", random.uniform(1.6, 1.7), x, y, face_to(x, y, *P), "prophet", bow_deg=random.choice((0, 0, 8)))
x, y = lerp(P, HP, .05); box("Prophet_drum", x + .3, x + .7, y - .05, y + .05, zg(x, y) + 1.0, zg(x, y) + 1.4, "straw")
x, y = lerp(P, HP, .10); box("Prophet_nebel", x + .3, x + .4, y - .3, y + .3, zg(x, y) + .7, zg(x, y) + 1.6, "wood")
for k, (dx, dy, f) in enumerate([(4.0, -3.0, 160), (5.0, -1.5, 170), (3.5, 1.5, 190), (4.8, 2.6, 200), (-3.5, -4.5, 20)]):
    man(f"Townsperson{k}", random.uniform(1.55, 1.7), SAUL_S[0] + dx, SAUL_S[1] + dy, face_to(SAUL_S[0] + dx, SAUL_S[1] + dy, *SAUL_S), "avg")

# ---------------------------------------------------------------- 02-154: the turn
use(turn)
man("Saul_going_up", H["saul"], *lerp(P, HP, .1), face_to(*P, *HP), "saul")
man("Servant_going_down", H["servant"], P[0] + .2, P[1] + 3.0, 90, "servant")

# ---------------------------------------------------------------- 02-155/156: on the high place, late afternoon
use(hp_sit)
SEAT = (STONE[0], STONE[1] + .55)  # his back to the stone's south face, looking down at the town
seated("Saul_against_stone", H["saul"], *SEAT, face_to(*SEAT, *TANNUR), "saul", z0=ZH)
SV = (HP[0] - 4.5, HP[1] - 4.0)
seated("Servant_behind", H["servant"], *SV, face_to(*SV, *SEAT), "servant", z0=ZH)
box("Bag_by_servant", SV[0] + .3, SV[0] + .7, SV[1] - .2, SV[1] + .1, ZH, ZH + .35, "bag")

# ---------------------------------------------------------------- 02-157-165: the lane, the uncle at his gate across it
use(lane)
UN = (15.0, 30.4)  # at Ner's gate, the compound across the lane (village house at x 10-20, y 33-42)
man("Uncle_at_gate", H["uncle"], *UN, face_to(*UN, 21.0, 27.6), "uncle")
man("Saul_lane", H["saul"], 21.0, 27.4, face_to(21.0, 27.4, *UN), "saul")
man("Servant_lane", H["servant"], 21.9, 28.4, face_to(21.9, 28.4, *UN), "servant")

# ---------------------------------------------------------------- 02-183-192: Saul's roof, Night D
use(roof)
SR = (29.6, 15.05)       # seated on the east roof at the front parapet, looking out SSE over the lane and the village
AH = (SR[0] + .6, SR[1])  # Ahinoam close beside him (she has to reach his crown)
seated("Saul_roof", H["saul"], *SR, 90, "saul", z0=ROOF)
seated("Ahinoam_roof", H["ahinoam"], *AH, 90, "ahinoam", z0=ROOF)
sphere("Ahinoam_belly", AH[0], AH[1] + .17, ROOF + .32, .16, "ahinoam", scale=(1, .9, 1.1))  # seven months (Michal)
LAMP = (SR[0] + .3, SR[1] + .25, ROOF)
cyl("Roof_lamp", LAMP[0], LAMP[1], ROOF, .05, .07, "pottery")
sphere("Lamp_flame", LAMP[0] + .06, LAMP[1], ROOF + .07, .012, "flame")
for k, (x, y) in enumerate([(31.0, 13.2), (30.6, 13.0), (23.0, 13.5)]):
    box(f"Roof_flax{k}", x - .5, x + .5, y - .15, y + .15, ROOF, ROOF + .2, "straw")

# ---------------------------------------------------------------- cameras
use(cams)


def at(x, y, dz):
    return (x, y, zg(x, y) + dz)


def eye_of(nm, h, seated_=False):  # mannequin root + 0.936 h, standing or sunk to sit
    o = bpy.data.objects[nm].location
    return (o.x, -o.y, o.z + .936 * h)


R1 = (100.0, -175.0)
P1E = lerp(R1, POST, .5)
camera("P1_139_town_above_terraces", at(*P1E, 1.7), (62, -52, 1.5), 85)  # the houses on the north brow above the post
camera("P2_140_spear_across", at(SAUL_P[0] - 3.6 * ux - 1.1 * vx, SAUL_P[1] - 3.6 * uy - 1.1 * vy, 1.5), (SPEAR_C[0], SPEAR_C[1], ZP + 1.15), 35)  # Q-208: up the road behind Saul's left shoulder: the shaft crosses the frame in front of him
camera("P3_141_soldier", at(SAUL_P[0] - .3 * vx, SAUL_P[1] - .3 * vy, 1.75), eye_of("Phil_soldier_spear", H["phil"]), 50)
camera("P4_142_loaf_in_the_bag", at(SAUL_P[0] + 1.0 * ux + .4 * vx, SAUL_P[1] + 1.0 * uy + .4 * vy, 1.5), (SAUL_P[0] + .55 * ux, SAUL_P[1] + .55 * uy, ZP + 1.2), 85)
camera("P5_143_back_on_his_shoulder", at(SAUL_P[0] - 4.0 * ux + 1.5 * vx, SAUL_P[1] - 4.0 * uy + 1.5 * vy, 1.6), at(*SAUL_P, 1.4), 35)
camera("Q1_144_neighbour", at(SAUL_S[0] + 3.5, SAUL_S[1] - 2.5, 1.6), at(*lerp(SAUL_S, NB, .5), 1.5), 35)
camera("Q2_145_band_down_the_path", at(P[0] + 2.0, P[1] + 3.0, 1.6), at(*lerp(P, HP, .35), 1.6), 35)
camera("Q3_146_saul_stops", at(SAUL_S[0] - 2.6, SAUL_S[1] + 3.0, 1.6), eye_of("Saul_in_street", H["saul"]), 50)
camera("Q4_147_locked_off_cu", at(SAUL_S[0] - 1.1, SAUL_S[1] + 1.2, 1.75), eye_of("Saul_in_street", H["saul"]), 85)
camera("Q5_148_into_the_band", at(SAUL_S[0] + 7.0, SAUL_S[1] - 5.0, 1.8), at(*P, 1.2), 35)
camera("Q6_149_the_townspeople", at(SAUL_S[0] - 2.0, SAUL_S[1] - 2.5, 1.6), at(SAUL_S[0] + 4.2, SAUL_S[1] - .5, 1.5), 35)
camera("Q7_150_townsman", at(SAUL_S[0] + 2.4, SAUL_S[1] - 1.6, 1.6), eye_of("Townsperson1", 1.62), 50)
camera("Q8_154_the_turn", at(P[0] + 2.5, P[1] + 11.0, 1.8), at(*lerp(P, HP, .15), 1.6), 35)  # down the street: the servant toward us, Saul away up the path
camera("H1_155_over_saul_to_the_roofs", (SEAT[0] - 1.0, SEAT[1] - 6.0, ZH + 1.15), (TANNUR[0], TANNUR[1], 2.5), 85)
camera("H2_156_sitting_locked_off", at(HP[0] + 9.0, HP[1] + 7.0, 1.4), (HP[0] - 1.0, HP[1] - 1.0, ZH + .8), 35)
camera("L1_157_into_the_lane", (6.0, 27.8, 1.6), (24.0, 27.8, 1.3), 35)
camera("L2_158_uncle", (19.3, 27.9, 1.62), eye_of("Uncle_at_gate", H["uncle"]), 50)
camera("L3_160_saul", (16.4, 29.4, 1.6), eye_of("Saul_lane", H["saul"]), 50)
camera("L4_two_shot", (18.0, 24.4, 1.6), (18.0, 29.0, 1.55), 50)
# the roof: Samuel's roof composition (R7b, Ramah: 3.25 m behind the pair, aimed 3.75 m past them, 35 mm), lowered for seated figures
camera("R1_183_roof_match_r7b", (SR[0] + .3, SR[1] - 3.25, ROOF + 1.2), (SR[0] + .3, SR[1] + 3.75, ROOF + .7), 35)
camera("R2_184_stair_head", (31.2, 15.3, ROOF + .9), (28.4, 12.2, ROOF + .8), 35)
camera("R3_185_her_hand_at_his_crown", (SR[0] + .3, SR[1] + 1.4, ROOF + .95), (SR[0] + .25, SR[1], ROOF + .9), 50)
camera("R4_188_ahinoam_cu", (SR[0] - .2, SR[1] + .95, ROOF + .85), eye_of("Ahinoam_roof", H["ahinoam"], True), 85)
camera("R5_190_saul_cu", (AH[0] + .3, SR[1] + .95, ROOF + .9), eye_of("Saul_roof", H["saul"], True), 85)
camera("R6_192_hands_and_lamp", (SR[0] + .3, SR[1] + .45, ROOF + .6), (LAMP[0], LAMP[1], ROOF + .15), 85)
camera("TOP_hill", (40, -80, 400), (40, -80, 0), 50, ortho_scale=330)
sun("Sun_EP02_afternoon", 250, 35)  # Day D afternoon at the post and in the street
sc.camera = bpy.data.objects["P1_139_town_above_terraces"]


# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


def show(*names):
    for c in (post, street, turn, hp_sit, lane, roof):
        c.hide_viewport = c.hide_render = c.name not in names
    bpy.context.view_layer.update()
    return bpy.context.evaluated_depsgraph_get()


def ray(dg, a, b, ignore=()):
    a = Vector((a[0], -a[1], a[2])); b = Vector((b[0], -b[1], b[2]))
    R = C.ROOT.matrix_world
    a, b = R @ a, R @ b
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


dg = show("EP02_high_place_sitting")
e = eye_of("Saul_against_stone", H["saul"], True)
blk, who = ray(dg, e, (TANNUR[0], TANNUR[1], 6.0), ignore=("Saul_against",))
check("155: from the high place he sees his own household's smoke", not blk,
      f"eye {e[2] - ZH:.2f} m above the levelled top, {ZH:.1f} m above the village; smoke at 6 m over the tannur {'clear' if not blk else 'blocked by ' + who}")
check("The high place is above the town", ZH > 5, f"{ZH:.1f} m above the village floor, {math.dist(HP, TANNUR):.0f} m from Kish's oven")
dg = show("EP02_post")
from bpy_extras.object_utils import world_to_camera_view as w2c
sp = bpy.data.objects["Phil_spear_across"]
bpy.context.view_layer.update()
ends = [sp.matrix_world @ Vector((0, 0, z)) for z in (-1.0, 1.0)]
vv = [w2c(sc, bpy.data.objects["P2_140_spear_across"], e) for e in ends]
check("140: the spear across the road reads in P2", all(.02 < v.x < .98 and .02 < v.y < .98 and v.z > 0 for v in vv) and abs(ends[0].z - ends[1].z) < .05,
      f"both ends in frame at ({vv[0].x:.2f}, {vv[0].y:.2f}) and ({vv[1].x:.2f}, {vv[1].y:.2f}); level at {ends[0].z - ZP:.2f} m above the road")
check("The post is near the top of the road", -9 < ZP < -3, f"{-ZP:.1f} m below the village floor, {math.dist(POST, N):.0f} m below where the road tops out")
blk, who = ray(dg, at(*P1E, 1.7), (66, -60, 2.5))
check("139: the town is in sight from the road below", not blk, "clear" if not blk else f"blocked by {who}")
blk, who = ray(dg, at(*P1E, 1.7), at(*SOLD, 1.5), ignore=("Phil_soldier",))
check("139: the post is in sight from the road below", not blk, "clear" if not blk else f"blocked by {who}")
dg = show("EP02_street_band")
blk, who = ray(dg, eye_of("Saul_in_street", H["saul"]), at(*lerp(P, HP, .3), 1.5), ignore=("Saul_in", "Prophet"))
check("145/146: Saul sees the band coming down the path", not blk, "clear" if not blk else f"blocked by {who}")
d_turn = math.dist(P, (34.0, 27.6))
check("154: the turn to the lane and home", d_turn < 70, f"{d_turn:.0f} m down the street from the turn to the lane; {math.dist(P, HP):.0f} m up the path to the high place")
# the roof: can she reach his crown? (seated: shoulder at 0.338 h above the floor, reach about 0.44 h)
sh = (AH[0] - .18 * H["ahinoam"] / 1.58 * .9, ROOF + .338 * H["ahinoam"])
crown = (SR[0], ROOF + .52 * H["saul"])
reach = math.hypot(crown[0] - sh[0], crown[1] - sh[1])
check("185: she can reach the crown of his head", reach < .44 * H["ahinoam"],
      f"{reach:.2f} m from her shoulder to his crown, arm about {.44 * H['ahinoam']:.2f} m; they sit {AH[0] - SR[0]:.1f} m apart")
check("183: over the parapet, seated", .52 * H["saul"] - .11 > .6, f"his seated eye {.52 * H['saul'] - .11:.2f} m over a 0.60 m parapet; hers {.52 * H['ahinoam'] - .11:.2f} m")
dg = show("EP02_roof_night")
cam = bpy.data.objects["R1_183_roof_match_r7b"]
pts = {n: world_to_camera_view(sc, cam, bpy.data.objects[n].matrix_world.translation + Vector((0, 0, .93 * h)))
       for n, h in (("Saul_roof", H["saul"]), ("Ahinoam_roof", H["ahinoam"]))}
check("183: both in the match frame", all(0 < v.x < 1 and 0 < v.y < 1 for v in pts.values()),
      ", ".join(f"{n} at ({v.x:.2f}, {v.y:.2f})" for n, v in pts.items()))

show()
finish(sc, __file__, ["TOP_hill", "P1_139_town_above_terraces", "P2_140_spear_across", "Q2_145_band_down_the_path",
                      "Q5_148_into_the_band", "Q8_154_the_turn", "H1_155_over_saul_to_the_roofs", "H2_156_sitting_locked_off",
                      "L1_157_into_the_lane", "R1_183_roof_match_r7b", "R3_185_her_hand_at_his_crown"], "gibeah_ep02",
       views={"TOP_hill": ["EP02_street_band", "EP02_post"], "P1_139_town_above_terraces": ["EP02_post"],
              "P2_140_spear_across": ["EP02_post"], "Q2_145_band_down_the_path": ["EP02_street_band"],
              "Q5_148_into_the_band": ["EP02_street_band"], "Q8_154_the_turn": ["EP02_turn"],
              "H1_155_over_saul_to_the_roofs": ["EP02_high_place_sitting"], "H2_156_sitting_locked_off": ["EP02_high_place_sitting"],
              "L1_157_into_the_lane": ["EP02_lane_uncle"], "R1_183_roof_match_r7b": ["EP02_roof_night"],
              "R3_185_her_hand_at_his_crown": ["EP02_roof_night"]})
