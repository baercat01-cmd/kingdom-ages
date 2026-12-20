"""The sanctuary at Shiloh at night, 1 Sam 3 (bible/sets/shiloh-sanctuary-night.md). Episode 1, shots 01-145 to 01-147.

Run:  blender -b --factory-startup --python blender/sets/shiloh_sanctuary_night.py -- [--previews]
Plan coords: x along the house axis, doors at x 0 (east), the house running west to x -13.5; y across, page-down = south.
z 0 = floor. Root rotated 0 (plan +x = east).
"""
import math, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector

CUBIT = 0.45
C.PALETTE.update(goathair=(0.10, 0.08, 0.07), skins=(0.35, 0.16, 0.10), veil=(0.18, 0.10, 0.30), gold=(0.60, 0.45, 0.15),
                 flame=(1.0, 0.75, 0.30), linen=(0.88, 0.86, 0.80), predawn=(0.35, 0.45, 0.65))
sc = reset("Shiloh_Sanctuary_Night")
set_root("SANCT_root", 0)
walls = collection("SET_stone_walls")
cover = collection("SET_curtains_above")
furn = collection("SET_furniture")
boy_c = collection("BOY_asleep")
ark_c = collection("ARK_behind_veil")
cams = collection("CAMERAS")

L_IN, W_IN = 30 * CUBIT, 10 * CUBIT          # 13.5 x 4.5 m inside
X_BACK, Y_HALF = -L_IN, W_IN / 2
X_VEIL = X_BACK + 10 * CUBIT                  # inner room is a 10-cubit cube
T, STONE_H, TOP = 0.8, 2.0, 10 * CUBIT
DOOR_HALF, DOOR_H = 0.9, 2.2
LAMP = (-5.5, 1.7)
FLAME = (LAMP[0] + .14, LAMP[1] - .08, 1.29)  # the burning spout, on the side toward the mat
MAT = (-4.6, -3.2, 1.25, 1.95)
HEAD = (-4.45, 1.6, .13)

use(walls)
box("Floor", X_BACK - T, T, -Y_HALF - T, Y_HALF + T, -.1, 0, "earth")
wall("Wall_N", X_BACK - T, T, -Y_HALF - T, -Y_HALF, 0, STONE_H, "x", "fieldstone")
wall("Wall_S", X_BACK - T, T, Y_HALF, Y_HALF + T, 0, STONE_H, "x", "fieldstone")
wall("Wall_W", -Y_HALF, Y_HALF, X_BACK - T, X_BACK, 0, STONE_H, "y", "fieldstone")
wall("Wall_E", -Y_HALF, Y_HALF, 0, T, 0, STONE_H, "y", "fieldstone", [(-DOOR_HALF, DOOR_HALF, 0, DOOR_H)])
box("Lintel_frame_E", -DOOR_HALF - .3, DOOR_HALF + .3, .0, .15, DOOR_H, TOP, "wood")
box("Door_leaf_N", .02, .1, -DOOR_HALF, -.015, .02, DOOR_H - .02, "wood")
box("Door_leaf_S", .02, .1, .015, DOOR_HALF, .02, DOOR_H - .02, "wood")
box("Predawn_gap", .09, .11, -.012, .012, .02, DOOR_H - .02, "predawn")
use(cover)
for i in range(7):  # posts and beams carrying the coverings
    x = X_BACK + i * L_IN / 6
    for s in (-1, 1):
        box(f"Post{i}{s:+d}", x - .08, x + .08, s * Y_HALF - .08, s * Y_HALF + .08, STONE_H, TOP, "wood")
    box(f"Beam{i}", x - .08, x + .08, -Y_HALF, Y_HALF, TOP - .16, TOP, "wood")
for s in (-1, 1):
    box(f"Curtain_side{s:+d}", X_BACK, 0, s * Y_HALF - .03, s * Y_HALF + .03, STONE_H, TOP, "goathair")
box("Curtain_W", X_BACK - .03, X_BACK + .03, -Y_HALF, Y_HALF, STONE_H, TOP, "goathair")
box("Curtain_E_above_doors", -.03, .03, -Y_HALF, Y_HALF, DOOR_H, TOP, "goathair")
box("Coverings_roof", X_BACK - .3, .3, -Y_HALF - .3, Y_HALF + .3, TOP, TOP + .12, "skins")

use(furn)
box("Veil", X_VEIL - .03, X_VEIL + .03, -Y_HALF, Y_HALF, 0, TOP, "veil")
cyl("Lamp_stand", LAMP[0], LAMP[1], 0, 1.1, .07, "pottery", r_top=.05)
cyl("Lamp_stand_foot", LAMP[0], LAMP[1], 0, .08, .18, "pottery")
cyl("Lamp_bowl", LAMP[0], LAMP[1], 1.1, .15, .1, "pottery", r_top=.18)
for k in range(7):
    a = 2 * math.pi * k / 7 - math.radians(30)
    sphere(f"Lamp_spout{k}", LAMP[0] + .18 * math.cos(a), LAMP[1] + .18 * math.sin(a), 1.25, .025, "pottery", scale=(1.6, 1, .6))
sphere("Lamp_flame", *FLAME, .018, "flame", scale=(1, 1, 2.2))
tw, td, th = 2 * CUBIT, 1 * CUBIT, 1.5 * CUBIT
box("Table", LAMP[0] - tw / 2, LAMP[0] + tw / 2, -1.6 - td / 2, -1.6 + td / 2, 0, th, "wood")
for k in range(6):
    cyl(f"Loaf{k}", LAMP[0] - .3 + (k % 3) * .3, -1.6 - .1 + (k // 3) * .2, th, .05, .1, "straw")
box("Incense_altar", -8.2 - CUBIT / 2, -8.2 + CUBIT / 2, -CUBIT / 2, CUBIT / 2, 0, 2 * CUBIT, "wood")

use(boy_c)
box("Mat", MAT[0], MAT[1], MAT[2], MAT[3], 0, .03, "straw")
cyl("Boy_body_lying", (MAT[0] + MAT[1]) / 2 + .15, HEAD[1], .15 - .6, 1.2, .13, "linen", rot=(0, 90, 0))
sphere("Boy_head", HEAD[0], HEAD[1], HEAD[2], .1, "fig_mannequin")
box("Boy_blanket", MAT[0] + .4, MAT[1], MAT[2] + .05, MAT[3] - .05, .03, .24, "wattle")

use(ark_c)
AX = (X_BACK + X_VEIL) / 2
box("Ark", AX - 2.5 * CUBIT / 2, AX + 2.5 * CUBIT / 2, -1.5 * CUBIT / 2, 1.5 * CUBIT / 2, 0, 1.5 * CUBIT, "gold")

use(cams)
camera("SH1_145_flame_ecu", (-4.3, .6, 1.29), FLAME, 100)
camera("SH2_146_boy_by_the_lamp", (-3.4, -.9, .9), (-4.9, 1.65, .6), 35)  # 35 mm so the lamp and the boy share the frame
camera("SH3_147_eyes_open", (-4.6, .95, .38), HEAD, 100)
camera("TOP_plan", (X_BACK / 2, 0, 20), (X_BACK / 2, 0, 0), 50, ortho_scale=17)
sun("Predawn_sky", 90, 2)
sc.camera = bpy.data.objects["SH2_146_boy_by_the_lamp"]

# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


def W(x, y, z):
    return Vector((x, -y, z))


bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()


def first_hit(a, b):
    d = b - a
    hit, loc, n, i, ob, m = sc.ray_cast(dg, a, d.normalized(), distance=d.length)
    return ob.name if hit else None


check("Sizes in cubits", True, f"house {L_IN:.1f} x {W_IN:.1f} m (30 x 10 cubits); inner room {X_VEIL - X_BACK:.1f} m cube; "
      f"table {tw:.2f} x {td:.2f} x {th:.2f}; incense altar {CUBIT:.2f} x {CUBIT:.2f} x {2*CUBIT:.2f}")
check("Lamp on the south side, table on the north (Exod 26:35)", LAMP[1] > 0 > -1.6, f"lamp y {LAMP[1]}, table y -1.6 (south is +y)")
eye = W(*HEAD)
TIP = W(FLAME[0], FLAME[1], FLAME[2] + .035)  # the flame tip, above the spout lip
eye = eye + (TIP - eye).normalized() * .12  # from the face surface, not inside the head proxy
h = first_hit(eye, TIP + (eye - TIP).normalized() * .005)
check("The boy, lying, can see the flame", h is None or h.startswith("Lamp_flame"), f"first hit: {h or 'none'}; flame {math.dist((HEAD[0],HEAD[1]),(FLAME[0],FLAME[1])):.2f} m from his head")
ark = W(AX, 0, .4)
for cam in [o for o in bpy.data.objects if o.type == "CAMERA" and o.name.startswith("SH")]:
    h = first_hit(cam.matrix_world.translation, ark)
    check(f"Ark hidden from {cam.name}", h is not None and h != "Ark", f"first hit: {h}")
check("Doors a few steps from the mat", MAT[1] > -4, f"{-MAT[1]:.1f} m from the mat's foot to the doors")

finish(sc, __file__, ["TOP_plan", "SH1_145_flame_ecu", "SH2_146_boy_by_the_lamp", "SH3_147_eyes_open"], "shiloh_sanct",
       views={"TOP_plan": [], "SH1_145_flame_ecu": ["SET_curtains_above"],
              "SH2_146_boy_by_the_lamp": ["SET_curtains_above"], "SH3_147_eyes_open": ["SET_curtains_above"]})
