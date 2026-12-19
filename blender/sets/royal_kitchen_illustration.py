"""The king's kitchen, an illustration of 1 Sam 8:13 (bible/sets/royal-kitchen-illustration.md). Episode 1, shot 01-177.

Run:  blender -b --factory-startup --python blender/sets/royal_kitchen_illustration.py -- [--previews]
Plan coords: x along the hall (east), y across, page-down = south, metres. Origin = the middle of the trough, z 0 = floor.
The hall's back wall (with the high openings) is on the south; the oven court is to the north. Root rotated 0.
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector

random.seed(13)
C.PALETTE.update(flour=(0.86, 0.83, 0.76), w2=(0.75, 0.30, 0.25), stranger=(0.62, 0.55, 0.45), glow=(0.95, 0.45, 0.15))
sc = reset("Royal_Kitchen")
set_root("KITCHEN_root", 0)
arch = collection("SET_kitchen")
roof = collection("SET_roof")
people = collection("PEOPLE")
cams = collection("CAMERAS")

HALL = (-12.0, 12.0, -4.0, 4.0)       # x0, x1, y0 (pillar row, court side), y1 (back wall, south)
ROOF_Z, WALL_T = 3.6, 0.4
C.BEAM_UNDER = ROOF_Z  # roof build-up sits on the wall tops, above the openings
OPEN_XS = [-9.0, -6.0, -3.0, 0.0, 3.0, 6.0, 9.0]
SILL, OPEN_W, OPEN_H = 3.0, 0.5, 0.6  # tall enough for a 45° shaft through a 0.4 m wall
TROUGH = (-3.0, 3.0, -0.35, 0.35, 0.45)
SPACING = 0.8
OVENS_Y = -8.0
SUN_AZ, SUN_EL = 160.0, 45.0           # mid-morning, from the south-south-east

use(arch)
box("Floor", -13, 13, -15, 4.6, -.1, 0, "earth")
x0, x1, yc, yb = HALL
wall("Back_wall_S", x0, x1, yb, yb + WALL_T, 0, ROOF_Z, "x", "mud_plaster",
     [(x - OPEN_W / 2, x + OPEN_W / 2, SILL, SILL + OPEN_H) for x in OPEN_XS])
wall("End_W", yc, yb + WALL_T, x0 - WALL_T, x0, 0, ROOF_Z, "y", "mud_plaster")
wall("End_E", yc, yb + WALL_T, x1, x1 + WALL_T, 0, ROOF_Z, "y", "mud_plaster", [(1.0, 2.2, 0, 1.9)])  # storeroom door
pillar_row("Pillars", yc, [x0 + .5 + i * 3.4 for i in range(8)], top=ROOF_Z - .2, y_span=(x0, x1), along="x")
box("Trough", TROUGH[0], TROUGH[1], TROUGH[2], TROUGH[3], 0, TROUGH[4], "mud_plaster")
box("Trough_dough", TROUGH[0] + .1, TROUGH[1] - .1, TROUGH[2] + .08, TROUGH[3] - .08, TROUGH[4] - .05, TROUGH[4] + .02, "flour")
for i in range(8):
    x = -6 + i * 12 / 7
    box(f"Quern{i}", x - .25, x + .25, 2.2, 2.6, 0, .22, "fieldstone")
for i in range(20):
    cyl(f"Jar{i:02d}", x0 + .6 + i * 1.15, 3.6, 0, 1.05, .27, "pottery", r_top=.12)
for i in range(8):
    x = -10.5 + i * 3.0
    cyl(f"Tannur{i}", x, OVENS_Y, 0, .8, .38, "charred", r_top=.3)
    cyl(f"Tannur{i}_glow", x, OVENS_Y, .78, .03, .22, "glow")
for nm, a, b, c, d in (("Court_wall_N", -13, 13, -14.6, -14), ("Court_wall_W", -13, -12.4, -14, -4), ("Court_wall_E", 12.4, 13, -14, -9)):
    box(nm, a, b, c, d, 0, 2.2, "mud_plaster")
use(roof)
roof_slab("Hall", x0, x1, yc, yb + WALL_T, top=ROOF_Z + .3)

# ---------------------------------------------------------------- people
use(people)
n_places = 0
for side, yy, face in ((+1, TROUGH[3] + .4, 270), (-1, TROUGH[2] - .4, 90)):
    x = TROUGH[0] + SPACING / 2 + (SPACING / 2 if side < 0 else 0)  # near row staggered so faces show between backs
    while x < TROUGH[1] - (SPACING / 4 if side < 0 else 0):
        her = side > 0 and abs(x) < SPACING / 2
        # kneeling proxy: a standing figure sunk to knee height and bent over the trough
        mannequin("W2_HER" if her else f"Kneader{n_places:02d}", 1.58 if her else random.uniform(1.48, 1.64), x, yy, face,
                  "w2" if her else "stranger", bow_deg=35, z=-.42)
        n_places += 1
        x += SPACING
for i in range(8):
    x = -6 + i * 12 / 7
    mannequin(f"Grinder{i}", random.uniform(1.48, 1.62), x, 2.85, 270, "stranger", bow_deg=40, z=-.42)
mannequin("Overseer", 1.72, 3.9, -.9, 180, "kish")
mannequin("Scribe", 1.64, 4.0, .3, 180, "samuel", bow_deg=15)
for i in range(3):
    mannequin(f"Oven_woman{i}", 1.55, -7.5 + i * 6.0, OVENS_Y + .8, 90, "stranger", bow_deg=30)

# ---------------------------------------------------------------- camera K1: 28 mm lateral track, ends centred on her
use(cams)
CAM_Y, CAM_Z, TRACK = -3.0, 1.5, (-3.0, 0.0)
k1 = camera("K1_177_track_along_trough", (TRACK[0], CAM_Y, CAM_Z), (TRACK[0], 1.2, .7), 28)
for f, x in ((1, TRACK[0]), (96, TRACK[1])):
    k1.location.x = x
    k1.keyframe_insert("location", frame=f)
sc.frame_start, sc.frame_end, sc.render.fps = 1, 96, 24
camera("TOP_plan", (0, -5, 40), (0, -5, 0), 50, ortho_scale=30)
sun("Sun_mid_morning", SUN_AZ, SUN_EL)
sc.camera = k1

# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


trough_len = TROUGH[1] - TROUGH[0]
check("The trough is a royal one", trough_len >= 5, f"{trough_len:.0f} m long, about ten household kneading bowls (about 0.6 m) end to end")
check("Room to knead", SPACING >= 0.75, f"{n_places} places at {SPACING} m along both sides")
check("Light comes from above", SILL > 1.75, f"openings at {SILL} m, above every head")
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
a, e = math.radians(SUN_AZ), math.radians(SUN_EL)
to_sun = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))
land = Vector((-.9, -1.5, .5))  # world coords of plan (-0.9, 1.5): the near (south) row of women
hit, loc, n, i, ob, m = sc.ray_cast(dg, land, to_sun, distance=40)
check("A shaft from the middle opening falls on her side of the trough", not hit, "clear to the sky through the opening" if not hit else f"blocked by {ob.name}")
from bpy_extras.object_utils import world_to_camera_view
her = bpy.data.objects["W2_HER_head"].matrix_world.translation
res = {}
for f in (1, 96):
    sc.frame_set(f)
    res[f] = world_to_camera_view(sc, k1, her)
in_frame = lambda v: 0 < v.x < 1 and 0 < v.y < 1 and v.z > 0
check("Track starts on strangers, ends with her in the centre third", (not (1/3 < res[1].x < 2/3)) and 1/3 < res[96].x < 2/3 and in_frame(res[96]),
      f"her head at x {res[1].x:.2f} of frame width at the start, {res[96].x:.2f} at the end")
sc.frame_set(96)
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
cw = k1.matrix_world.translation
d = her - cw
hit, loc, n, i, ob, m = sc.ray_cast(dg, cw, d.normalized(), distance=d.length)
check("Her face is seen past the near row at the end of the track", hit and ob.name.startswith("W2_HER"), f"first hit: {ob.name if hit else 'none'}")

finish(sc, __file__, ["TOP_plan", "K1_177_track_along_trough"], "kitchen",
       views={"TOP_plan": [], "K1_177_track_along_trough": ["SET_roof"]})
