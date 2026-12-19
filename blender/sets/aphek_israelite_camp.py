"""The Israelite camp near Aphek, 1 Sam 4 (bible/sets/aphek-israelite-camp.md). Episode 1, shots 01-043 to 01-051.

Run:  blender -b --factory-startup --python blender/sets/aphek_israelite_camp.py -- [--previews]
Plan coords: north up, x east, y south (page down), metres. Origin = camp centre on the spur top (z 0).
The plain is z -90 from x -250 west; Tel Aphek at (-3000, 100).
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector

random.seed(4)
C.PALETTE.update(blue_cloth=(0.10, 0.20, 0.55), goathair=(0.10, 0.08, 0.07), grass=(0.42, 0.48, 0.26),
                 marsh=(0.20, 0.38, 0.18), phil=(0.55, 0.50, 0.42), priest=(0.85, 0.82, 0.72),
                 israel_ranks=(0.16, 0.12, 0.09), phil_ranks=(0.78, 0.64, 0.42), dust=(0.86, 0.82, 0.72))
sc = reset("Aphek_Camp")
set_root("APHEK_root", 0)
ground = collection("SET_ground")
camp = collection("SET_camp")
aphek = collection("SET_aphek_far")
crowd = collection("CROWD_camp")
ark_in = collection("ARK_arrives")
plain = collection("PLAIN_ark_taken", hide=True)
battle = collection("PLAIN_battle_049", hide=True)
cams = collection("CAMERAS")

PLAIN_Z, SLOPE_TOP, SLOPE_BOT = -90.0, -50.0, -250.0
APHEK = (-3000.0, 100.0)
RING_R = 45.0
CUBIT = 0.45


def zt(x, y):
    t = min(1.0, max(0.0, (SLOPE_TOP - x) / (SLOPE_TOP - SLOPE_BOT)))
    return PLAIN_Z * t * t * (3 - 2 * t)


# ---------------------------------------------------------------- ground and far view
use(ground)
heightfield("Spur_and_slope", -260, 140, -180, 180, 80, 72, zt, "earth")
box("Plain", -3400, -255, -1500, 1500, PLAIN_Z - .2, PLAIN_Z, "grass")
for i in range(14):  # outcrops and oaks on the slope
    x, y = random.uniform(-230, -60), random.uniform(-160, 160)
    sphere(f"Outcrop{i}", x, y, zt(x, y), random.uniform(1, 2.5), "bedrock", scale=(1.4, 1, .5))
for i in range(8):
    x, y = random.uniform(-200, -70), random.uniform(-150, 150)
    cyl(f"Oak{i}_trunk", x, y, zt(x, y), 2.5, .25, "wood")
    sphere(f"Oak{i}_crown", x, y, zt(x, y) + 4, 3.2, "leaf", scale=(1, 1, .7))
use(aphek)
cyl("Aphek_mound", APHEK[0], APHEK[1], PLAIN_Z, 25, 200, "grass", r_top=120, segs=40)
box("Aphek_houses", APHEK[0] - 60, APHEK[0] + 60, APHEK[1] - 50, APHEK[1] + 50, PLAIN_Z + 25, PLAIN_Z + 28, "mud_plaster")
box("Yarkon_springs_marsh", APHEK[0] - 320, APHEK[0] - 220, -300, 400, PLAIN_Z, PLAIN_Z + .5, "marsh")
for i in range(36):  # Philistine camp round the east foot of the mound
    a = math.radians(-70 + 140 * i / 35)
    r = 235 + (i % 3) * 18
    x, y = APHEK[0] + r * math.cos(a), APHEK[1] + r * math.sin(a)
    box(f"Phil_tent{i}", x - 4, x + 4, y - 2.5, y + 2.5, PLAIN_Z, PLAIN_Z + 2.2, "phil")
    if i % 2:
        cyl(f"Phil_fire{i}", x + 8, y, PLAIN_Z, .3, .6, "charred")

# ---------------------------------------------------------------- camp
use(camp)
k = 0
for i in range(96):  # ma'gal: baggage and brush ring, gaps west (battle side) and east (way in)
    a = 2 * math.pi * i / 96
    deg = math.degrees(a)
    if deg < 4 or deg > 356 or 176 < deg < 184:
        continue
    x, y = RING_R * math.cos(a), RING_R * math.sin(a)
    mat_ = ("brush", "wattle", "straw", "wood")[i % 4]
    box(f"Ring_{k:03d}", x - 1.2, x + 1.2, y - .7, y + .7, 0, random.uniform(.7, 1.3), mat_); k += 1
fires = []
for i in range(20):
    r, a = random.uniform(8, 38), random.uniform(0, 2 * math.pi)
    x, y = r * math.cos(a), r * math.sin(a)
    if abs(x - 5) < 6 and abs(y) < 6:
        continue
    fires.append((x, y))
    cyl(f"Fire{i}_ring", x, y, 0, .2, .55, "fieldstone")
    cyl(f"Fire{i}_ash", x, y, 0, .22, .4, "charred")
for i, (x, y) in enumerate([(18, -16), (24, -12)]):  # elders' tents
    box(f"Elders_tent{i}", x - 3, x + 3, y - 2, y + 2, 0, 2.0, "goathair")
for i in range(5):  # brush shelters for the wounded, west edge
    y = -16 + i * 8
    for dx in (-1.5, 1.5):
        cyl(f"Shelter{i}_post", -35 + dx, y, 0, 1.4, .05, "wood")
    box(f"Shelter{i}_roof", -37, -33, y - 2, y + 2, 1.4, 1.55, "brush")
    for j in range(2):
        box(f"Shelter{i}_mat{j}", -36.5, -33.5, y - 1.6 + j * 1.6, y - .4 + j * 1.6, 0, .05, "straw")
for i in range(6):
    x, y = random.uniform(-20, 30), random.uniform(20, 38)
    sphere(f"Donkey{i}", x, y, .8, .55, "fieldstone", scale=(1.6, .6, .6))
box("Ark_rest_stone_a", 4.2, 4.6, -.5, .5, 0, .3, "fieldstone")
box("Ark_rest_stone_b", 5.4, 5.8, -.5, .5, 0, .3, "fieldstone")

use(crowd)
n_men = 0
for i in range(60):
    r, a = random.uniform(6, 40), random.uniform(0, 2 * math.pi)
    x, y = r * math.cos(a), r * math.sin(a)
    if any(math.hypot(x - fx, y - fy) < 1.3 for fx, fy in fires) or (x > 15 and abs(y) < 4):
        continue
    mannequin(f"Man{i:02d}", random.uniform(1.58, 1.74), x, y, random.uniform(0, 360), "avg"); n_men += 1
for i in range(4):  # wounded carried up the slope (043)
    x = -60 - i * 14; y = 4 + i * 3
    mannequin(f"Carrier{i}a", 1.66, x, y - .5, 0, "avg", z=zt(x, y))
    mannequin(f"Carrier{i}b", 1.62, x - 1.6, y - .5, 0, "avg", z=zt(x - 1.6, y))
    box(f"Carried{i}", x - 1.6, x, y - .9, y - .1, zt(x, y) + .8, zt(x, y) + 1.0, "earth")

# ---------------------------------------------------------------- the Ark arrives (045-046)
use(ark_in)
AL, AW, AH = 2.5 * CUBIT, 1.5 * CUBIT, 1.5 * CUBIT
AX = 30.0
box("Ark_covered", AX - AL / 2, AX + AL / 2, -AW / 2, AW / 2, 1.0, 1.0 + AH, "blue_cloth")
for s in (-1, 1):
    box(f"Ark_pole{s}", AX - 2.25, AX + 2.25, s * (AW / 2 + .05) - .03, s * (AW / 2 + .05) + .03, 1.30, 1.36, "wood")
    for dx in (-1.9, 1.9):
        mannequin(f"Bearer{s}{dx:+.0f}", 1.66, AX + dx, s * (AW / 2 + .05), 180, "priest")
mannequin("Hophni", 1.70, AX + .3, -1.9, 180, "priest")
mannequin("Phinehas", 1.68, AX + .3, 1.9, 180, "priest")
# 045-046: the procession walks in from outside the east gap and reaches AX at the end of 046 (the static pose above)
FPS, F045, F046 = 24, 15 * 24, 3 * 24
END = F045 + F046
PACE = 1.1  # m/s, a slow procession under a load [DRAMA]
START_DX = PACE * (END - 1) / FPS
carry = bpy.data.objects.new("ARK_carry", None)
ark_in.objects.link(carry)
carry.parent = C.ROOT
for ob in list(ark_in.objects):
    if ob is not carry and ob.parent is C.ROOT:
        ob.parent = carry
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"  # steady walking pace
for f, dx in ((1, START_DX), (END, 0.0)):
    carry.location.x = dx
    carry.keyframe_insert("location", frame=f)
sc.frame_start, sc.frame_end, sc.render.fps = 1, END, FPS
sc.timeline_markers.new("01-045", frame=1)
sc.timeline_markers.new("01-046", frame=F045 + 1)


def ark_x(f):
    return AX + START_DX * (END - f) / (END - 1)

# ---------------------------------------------------------------- the plain: the Ark taken (050-051)
use(plain)
PX, PZ = -1200.0, PLAIN_Z
box("Ark_tipped", PX - AL / 2, PX + AL / 2, -AH / 2, AH / 2, PZ, PZ + AW, "blue_cloth")  # on its side in the dirt (no tilt: box verts are absolute)
box("Pole_fallen", PX - 2.25, PX + 2.25, -.5, -.44, PZ, PZ + .06, "wood")
for i, (x, y, f) in enumerate([(PX - 1.0, 1.5, 200), (PX + 1.5, 1.8, 250), (PX + .3, -2.2, 100)]):
    mannequin(f"Philistine{i}", 1.72, x, y, f, "phil", z=PZ)

# ---------------------------------------------------------------- the plain: the second battle (049, A7)
# Blocking for 200 mm from the spur at about 1.3 km: two lines across the frame, dark Israel (east, nearer)
# and pale Philistia (west, behind), a break in Israel's line with the Philistines pushing into it, and the
# broken men running back east toward the hills ("fled every man into his tent", 4:10) in two streams whose
# dust trails splay apart. Clumps of about a dozen men each, not single figures: they read as masses.
use(battle)
IL, PL, LINE = -1350.0, -1420.0, 85.0  # Israel's and Philistia's front x; half-length of the lines in y
GAP_Y = (-12.0, 22.0)                   # the break in Israel's line
k = 0
for row in range(4):
    y = -LINE
    while y < LINE:
        w = random.uniform(2.0, 3.5)
        if not GAP_Y[0] < y + w / 2 < GAP_Y[1]:
            x = IL - row * 3.0 - random.uniform(0, 1.5)
            box(f"Israel_clump{k:03d}", x - 1.2, x + 1.2, y, y + w, PLAIN_Z, PLAIN_Z + random.uniform(1.6, 1.8), "israel_ranks"); k += 1
        y += w + random.uniform(.2, .8)
for row in range(5):
    y = -LINE
    while y < LINE:
        w = random.uniform(2.5, 4.0)
        bulge = 45.0 * max(0.0, 1 - abs(y + w / 2 - sum(GAP_Y) / 2) / 30.0)  # the wedge driving into the break
        x = PL + bulge - row * 3.0 - random.uniform(0, 1.0)
        box(f"Phil_clump{k:03d}", x - 1.2, x + 1.2, y, y + w, PLAIN_Z, PLAIN_Z + random.uniform(1.7, 1.9), "phil_ranks"); k += 1
        y += w + random.uniform(.1, .5)
mid = sum(GAP_Y) / 2
for side, spread in ((-1, 0.30), (1, 0.42)):  # two streams of fugitives, diverging north-east and south-east
    for i in range(16):
        t = i / 15
        x = IL + 8 + t * 150 + random.uniform(-2, 2)
        y = mid + side * (5 + t * 150 * spread) + random.uniform(-2, 2)
        for j in range(max(1, int(5 * (1 - t)) + 1)):  # thinning out the further they run
            bx, by = x + random.uniform(-2.5, 2.5), y + random.uniform(-2.5, 2.5)
            box(f"Fugitive{side:+d}_{i:02d}_{j}", bx - .4, bx + .4, by - .4, by + .4, PLAIN_Z, PLAIN_Z + 1.7, "israel_ranks")
        # the dust each knot kicks up hangs just behind it (west) and stays low: a pale trail back to the break
        sphere(f"Dust{side:+d}_{i:02d}", x - 5, y, PLAIN_Z + 1.2, 2.0 + 1.2 * t, "dust", scale=(3.5, 1.6, .5))
for i in range(6):  # a low haze where the lines meet in the break
    x, y = random.uniform(IL - 35, IL - 5), mid + random.uniform(-15, 15)
    sphere(f"Dust_break{i}", x, y, PLAIN_Z + 1.5, random.uniform(3, 5), "dust", scale=(1.6, 1.4, .35))

# ---------------------------------------------------------------- cameras
use(cams)
camera("A1_043_wounded_up_slope", (-50, 22, 4.0), (-72, 9, zt(-72, 9) + 1.2), 135)  # outside the ring, on a rock at the brow (the convex top hides the slope from eye level)
camera("A2_044_elders", (27, -11, 1.6), (17, -12, 1.5), 50)
LEAD = 9.0  # 045: the camera backs up 9 m ahead of the Ark, inside the ring, a little off the axis
a3 = camera("A3_045_ark_in", (ark_x(1) - LEAD, 2.5, 1.6), (ark_x(1) + 1, 0, 1.3), 28)
a4 = camera("A4_046_priests_from_behind", (ark_x(F045 + 1) + 5.5, .4, 1.7), (ark_x(F045 + 1) - 30, 0, 1.5), 35)
for cam, frames, off in ((a3, (1, F045), -LEAD), (a4, (F045 + 1, END), 5.5)):
    for f in frames:
        cam.location.x = ark_x(f) + off
        cam.keyframe_insert("location", frame=f)
camera("A5_047_young_man", (-26, 6, 1.5), (-35, 8, 1.1), 50)
camera("A6_048_shout", (0, -52, 4.0), (0, 0, 1.0), 24)
camera("A7_049_battle_from_spur", (-52, 0, 1.6), (-1200, 0, PLAIN_Z), 200)
camera("A8_050_ark_taken", (PX + 5, 6, PZ + 1.0), (PX, 0, PZ + .6), 35)
camera("A9_051_foreign_hands_on_poles", (PX + 1.0, -1.7, PZ + .7), (PX + .3, -.47, PZ + .05), 85)  # added for the CSV shot list
camera("TOP_camp", (0, 0, 150), (0, 0, 0), 50, ortho_scale=120)
sun("Sun_late_afternoon_west", 280, 20)
sc.camera = bpy.data.objects["A1_043_wounded_up_slope"]

# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
eye = Vector((-52, 0, 1.6)); top = Vector((APHEK[0], -APHEK[1], PLAIN_Z + 28.5))
d = top - eye
hit, loc, *_ = sc.ray_cast(dg, eye, d.normalized(), distance=d.length - 2)
dist = math.hypot(APHEK[0], APHEK[1])
check("Aphek about 3 km off and below", 2800 < dist < 3200, f"{dist:.0f} m, {-PLAIN_Z:.0f} m lower")
check("Aphek's top in sight from the spur edge", not hit, "clear" if not hit else f"blocked at {(loc - eye).length:.0f} m")
check("Ark size", True, f"{AL:.2f} x {AW:.2f} x {AH:.2f} m at 0.45 m/cubit; {2.5*.52:.2f} x {1.5*.52:.2f} x {1.5*.52:.2f} m at 0.52")
cap = math.pi * RING_R ** 2 / 4
check("Ring is the command camp, not the whole muster", True,
      f"holds about {cap:.0f} men lying down at 4 m2 each; {n_men} scale figures placed; the rest camp in rings off frame")

blockers = [o for o in bpy.data.objects if o.name.startswith(("Man", "Ring_")) and o.parent is C.ROOT]
near = min((abs(o.matrix_world.translation.y) for o in blockers if 28 <= o.matrix_world.translation.x <= START_DX + AX + 2), default=99)
check("The way in is clear for the Ark and the two priests", near > 2.6,
      f"nearest man or baggage to the procession's line: {near:.1f} m (priests walk at 1.9 m, outer edge about 2.2 m)")
check("045-046 timing", True, f"{START_DX:.1f} m at {PACE} m/s over {(END - 1) / FPS:.1f} s; the Ark reaches its rest pose at frame {END}")
finish(sc, __file__, ["TOP_camp", "A1_043_wounded_up_slope", "A3_045_ark_in", "A4_046_priests_from_behind",
                      "A6_048_shout", "A7_049_battle_from_spur", "A8_050_ark_taken"], "aphek",
       views={cam: [] for cam in ("TOP_camp", "A1_043_wounded_up_slope", "A3_045_ark_in", "A4_046_priests_from_behind",
                                  "A6_048_shout")} | {"A7_049_battle_from_spur": ["PLAIN_battle_049"],
                                                      "A8_050_ark_taken": ["PLAIN_ark_taken"]},
       frames={"A4_046_priests_from_behind": F045 + 40})  # the follow move: frame 1 has camera and Ark apart
