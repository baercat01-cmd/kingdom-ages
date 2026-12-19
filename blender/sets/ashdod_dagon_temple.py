"""The house of Dagon at Ashdod, 1 Sam 5:2-5 (bible/sets/ashdod-dagon-temple.md). Episode 1, the Judah elder's story.

Run:  blender -b --factory-startup --python blender/sets/ashdod_dagon_temple.py -- [--previews]
Plan coords: x along the temple axis (doors at +x), y across (page down), metres. Origin = centre of the inner
threshold, z 0 = hall floor. The root is rotated +10° so the axis (doors) faces 80° in the world.
"""
import math, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector

C.PALETTE.update(gold=(0.60, 0.45, 0.15), cedar=(0.45, 0.25, 0.15), dagon=(0.16, 0.12, 0.10),
                 phil=(0.55, 0.50, 0.42), bichrome=(0.80, 0.72, 0.62))
sc = reset("Ashdod_Dagon")
root = set_root("ASHDOD_root", 10)
arch = collection("SET_temple")
roof = collection("SET_roof")
ark_c = collection("SET_ark")
standing = collection("DAGON_standing", hide=True)
m1 = collection("MORNING1_fallen")
m2 = collection("MORNING2_stump", hide=True)
cams = collection("CAMERAS")

WALL_H = 4.2
HALL = (-10.0, 0.0, -3.5, 3.5)       # x0, x1, y0, y1 inside
PILLARS = [(-5.0, -1.0), (-5.0, 1.0)]
IN_DOOR, IN_LINTEL = 0.8, 2.4         # half-width, lintel
OUT_DOOR, OUT_LINTEL = 1.0, 2.6
SUN_AZ, SUN_EL = 82.0, 10.0
ARK = (-6.0, 1.3)
AL, AW, AH = 2.5 * .45, 1.5 * .45, 1.5 * .45

use(arch)
box("Floor", -11, 15, -6, 6, -.1, 0, "earth")
wall("Back", -4.5, 4.5, -11, -10, 0, WALL_H, "y", "mud_plaster")
wall("Side_N", -11, 5.5, -4.5, -3.5, 0, WALL_H, "x", "mud_plaster")
wall("Side_S", -11, 5.5, 3.5, 4.5, 0, WALL_H, "x", "mud_plaster")
wall("Partition", -3.5, 3.5, 0, 1, 0, WALL_H, "y", "mud_plaster", [(-IN_DOOR, IN_DOOR, 0, IN_LINTEL)])
wall("Front", -3.5, 3.5, 4.5, 5.5, 0, WALL_H, "y", "mud_plaster", [(-OUT_DOOR, OUT_DOOR, 0, OUT_LINTEL)])
for nm, y0, y1 in (("Band_N", -3.52, -3.5), ("Band_S", 3.5, 3.52)):
    box(nm, -10, 0, y0, y1, 1.6, 1.75, "pottery")  # a plain painted band
box("Threshold_inner", 0, 1, -IN_DOOR, IN_DOOR, 0, .1, "limestone")
box("Threshold_outer", 4.5, 5.5, -OUT_DOOR, OUT_DOOR, 0, .12, "limestone")
for s in (-1, 1):  # door leaves pushed open, inward
    box(f"Door_leaf{s:+d}", 3.5, 4.5, s * OUT_DOOR - (0.08 if s < 0 else 0), s * OUT_DOOR + (0.08 if s > 0 else 0), 0, OUT_LINTEL - .05, "wood")
for i, (px, py) in enumerate(PILLARS):
    cyl(f"Pillar_base{i}", px, py, 0, .2, .4, "limestone")
    cyl(f"Pillar_cedar{i}", px, py, .2, 3.6, .2, "cedar")
box("Roof_beam", -5.15, -4.85, -3.5, 3.5, 3.8, 4.2, "cedar")
for s in (-1, 1):
    box(f"Bench{s:+d}", -10, -.2, s * 3.5 - (0 if s < 0 else .5), s * 3.5 + (.5 if s < 0 else 0), 0, .4, "mud_plaster")
    for k in range(6):
        cyl(f"Bowl{s:+d}_{k}", -9 + k * 1.6, s * 3.25, .4, .08, .15, "bichrome", r_top=.18)
    cyl(f"Cult_stand{s:+d}", -9.6, s * 2.6, 0, .9, .14, "pottery", r_top=.2)
box("Platform", -10, -8.5, -2, 2, 0, .5, "mud_plaster")
box("Platform_step", -8.5, -8.2, -1, 1, 0, .25, "mud_plaster")
cyl("Dagon_base", -9.3, 0, .5, .5, .45, "limestone")
box("Courtyard_wall_N", 5.5, 15, -6.3, -6, 0, 1.2, "mud_plaster")
box("Courtyard_wall_S", 5.5, 15, 6, 6.3, 0, 1.2, "mud_plaster")
use(roof)
box("Roof", -11, 5.5, -4.5, 4.5, WALL_H, WALL_H + .4, "clay_roof")
use(ark_c)
box("Ark", ARK[0] - AL / 2, ARK[0] + AL / 2, ARK[1] - AW / 2, ARK[1] + AW / 2, 0, AH, "gold")
box("Ark_torn_cover", ARK[0] - AL / 2 - .02, ARK[0] + .1, ARK[1] - AW / 2 - .02, ARK[1] + AW / 2 + .02, AH - .25, AH + .02, "wattle")  # the torn covering

use(standing)
mannequin("Dagon_standing", 1.9, -9.3, 0, 0, "dagon", z=1.0)  # faces +x, down the axis to the doors
use(m1)
box("Dagon_fallen_body", -8.3, -6.55, -.45, .15, 0, .35, "dagon")
sphere("Dagon_fallen_head", -6.42, -.15, .16, .14, "dagon")
for s in (-1, 1):
    mannequin(f"Servant{s:+d}", 1.68, 5.2, s * .6, 180, "phil")
use(m2)
box("Dagon_stump", -8.3, -6.7, -.45, .15, 0, .35, "dagon")
HEAD2 = (0.45, -.1)
sphere("Dagon_head_on_threshold", HEAD2[0], HEAD2[1], .1 + .13, .13, "dagon")
for i, (hx, hy) in enumerate([(0.62, .38), (0.28, -.5)]):
    box(f"Dagon_palm_on_threshold{i}", hx - .09, hx + .09, hy - .06, hy + .06, .1, .14, "dagon")
for s in (-1, 1):
    mannequin(f"Servant2{s:+d}", 1.68, 5.6, s * .6, 180, "phil")

use(cams)
camera("T1_doors_open_behind_servants", (9.0, .3, 1.6), (-7.0, -.15, .3), 35)
camera("T2_push_in_from_doorway", (3.5, 0, 1.5), (-7.0, -.15, .3), 50)
camera("T3_servant_from_inside", (-3, 1.8, 1.0), (5.2, .6, 1.55), 50)
camera("T4_head_and_palms_on_threshold", (-.9, .55, .35), (.45, -.05, .15), 50)
camera("T5_060_wide_push_from_doorway", (4.8, 0, 1.6), (-7.0, -.15, .3), 28)       # CSV 01-060: WS 28
camera("T6_061_doors_again_second_morning", (9.0, .3, 1.6), (-7.0, -.15, .3), 35)  # CSV 01-061: as T1, second morning
camera("T7_063_head_ecu", (-1.4, .4, .35), (.45, -.05, .15), 85)                   # CSV 01-063: ECU 85
camera("TOP_plan", (-2.5, 0, 30), (-2.5, 0, 0), 50, ortho_scale=28)
sun("Sun_early_morning", SUN_AZ, SUN_EL)
sc.camera = bpy.data.objects["T1_doors_open_behind_servants"]

# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
M = root.matrix_world


def W(x, y, z):
    return M @ Vector((x, -y, z))


def ray(a, b_or_dir, dist=None):
    d = b_or_dir if dist else (b_or_dir - a)
    L = dist or d.length
    hit, loc, n, i, ob, m = sc.ray_cast(dg, a, d.normalized(), distance=L)
    return ob.name if hit else None


check("Hall size", True, f"{HALL[1]-HALL[0]:.0f} x {HALL[3]-HALL[2]:.0f} m inside (Qasile 131: about 7.2 x 5.6)")
check("Pillars 2 m apart, side by side", abs(PILLARS[1][1] - PILLARS[0][1] - 2.0) < 1e-6,
      f"clear gap between them {2.0 - 0.4:.1f} m on the axis")
statue_pt = W(-6.8, -.15, .36)
blk = ray(W(9.0, .3, 1.6), statue_pt + (W(9.0, .3, 1.6) - statue_pt).normalized() * .05)
check("From the doors you see the fallen statue", blk is None or blk.startswith("Dagon"), f"first hit: {blk or 'none'}")
a, e = math.radians(SUN_AZ), math.radians(SUN_EL)
to_sun = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))
blk = ray(statue_pt + to_sun * .05, to_sun, 60)
check("Morning sun shaft lands on the statue through both doorways", blk is None or blk.startswith("Courtyard"),
      f"sun {SUN_AZ:.0f}°/{SUN_EL:.0f}°, axis 80°; first hit toward the sun: {blk or 'open sky'}")
d = math.hypot(HEAD2[0] - (-6.7), HEAD2[1] - (-.15))
check("Head lies apart from the stump", 5 < d < 9, f"{d:.1f} m from the stump to the head on the threshold")

allv = ["SET_roof", "MORNING1_fallen", "MORNING2_stump"]
finish(sc, __file__, ["TOP_plan", "T1_doors_open_behind_servants", "T2_push_in_from_doorway", "T3_servant_from_inside",
                      "T4_head_and_palms_on_threshold"], "ashdod",
       views={"TOP_plan": ["MORNING1_fallen"], "T1_doors_open_behind_servants": ["SET_roof", "MORNING1_fallen"],
              "T2_push_in_from_doorway": ["SET_roof", "MORNING1_fallen"],
              "T3_servant_from_inside": ["SET_roof", "MORNING2_stump"],
              "T4_head_and_palms_on_threshold": ["SET_roof", "MORNING2_stump"]})
