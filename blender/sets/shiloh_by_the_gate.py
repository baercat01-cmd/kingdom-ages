"""Shiloh by the gate, 1 Sam 4:12-18 (bible/sets/shiloh-by-the-gate.md). Episode 1, shots 01-052 to 01-054.

Run:  blender -b --factory-startup --python blender/sets/shiloh_by_the_gate.py -- [--previews]
Plan coords: north up, x east, y south (page down), metres. Origin = the passage centre at the old wall's inner face.
The tell rises north; the road falls south to the valley (z -25 at y 120, -61 at y 300 where S4 stands).
"""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *  # noqa: F401,F403
import _common as C
import bpy
from mathutils import Vector

random.seed(12)
C.PALETTE.update(eli=(0.86, 0.82, 0.70), runner=(0.55, 0.42, 0.30), grass=(0.48, 0.50, 0.30))
sc = reset("Shiloh_Gate")
set_root("SHILOH_root", 0)
ground = collection("SET_ground")
arch = collection("SET_wall_town")
eli_c = collection("S_eli_and_seat")
runner_in = collection("S_runner_arrives")
runner_back = collection("S_runner_at_eli", hide=True)
cams = collection("CAMERAS")
C.ROOF, C.BEAM_UNDER, C.THRESH, C.SOCLE = 2.5, 1.95, 0.15, 1.2

WALL_T, GAP = 5.0, 4.0
SEAT = (-3.2, 7.0)
SEAT_H = 0.45
ROAD_W = 3.0


def zt(x, y):
    """Inside the wall: rising gently north (0.06). Outside: the glacis drops 0.25 for 15 m, then the road slope to the valley."""
    if y <= WALL_T:
        return max(0.0, -y) * 0.06
    g = min(y - WALL_T, 15.0) * 0.18
    return -g - max(0.0, y - WALL_T - 15.0) * 0.21


use(ground)
heightfield("Tell_and_slope", -90, 130, -100, 340, 110, 220, zt, "grass")  # to y 340: past S4's camera (y 300), no edge in frame
# the road, a trodden strip draped on the slope down to the S4 camera, bending east below y 20
road_dx = lambda y: 0.08 * max(0, y - 20)
road = heightfield("Road", -ROAD_W / 2, ROAD_W / 2, WALL_T, 305, 2, 150, lambda x, y: zt(x + road_dx(y), y) + .04, "bedrock")
for v in road.data.vertices:
    v.co.x += road_dx(-v.co.y)
box("Passage_floor", -GAP / 2, GAP / 2, -1, WALL_T, -.05, .02, "bedrock")
box("Seat_flat", SEAT[0] - 1.2, SEAT[0] + 1.2, SEAT[1] - 1.2, SEAT[1] + 1.2, zt(*SEAT) - .1, zt(*SEAT) + .01, "earth")

# ---------------------------------------------------------------- the old wall, ruined runs
use(arch)
i = 0
for lo, hi in ((-60.0, -GAP / 2), (GAP / 2, 60.0)):
    x = lo
    while x < hi:
        x1 = min(hi, x + random.uniform(4, 9))
        box(f"OldWall_{i:02d}", x, x1, 0, WALL_T, 0, random.uniform(2.0, 4.0), "fieldstone"); i += 1
        x = x1
for s_, x0 in ((-1, -GAP / 2 - 1.1), (1, GAP / 2)):  # two big flanking stones at the passage's outer end
    box(f"Passage_stone{s_:+d}", x0, x0 + 1.1, WALL_T - .4, WALL_T + .8, zt(0, WALL_T) - .1, 1.6, "limestone")
# storehouses against the inner face, west (Area C)
house_walls("Store", -55, -35, -12, -.1, .6, C.ROOF, door=(-41, 1.0, 1.75))
roof_slab("Store", -55, -35, -12, -.1)
pillar_row("Store_row", -6.0, [-52, -48.5, -45, -41.5, -38], along="x")
for j in range(12):
    cyl(f"Store_jar{j}", -54 + j * 1.5, -10.8, 0, 1.05, .27, "pottery", r_top=.12)
for j, (hx, hy) in enumerate([(-28, -14), (-16, -20), (8, -12), (20, -22), (32, -10), (-6, -34), (14, -38)]):
    z = zt(hx, hy)
    house_walls(f"House{j}", hx - 4, hx + 4, hy - 4, hy + 4, .6, C.ROOF, door=(hx, .9, 1.7))
    roof_slab(f"House{j}", hx - 4, hx + 4, hy - 4, hy + 4)
    for ob in bpy.data.objects:
        if ob.name.startswith(f"House{j}_"):
            ob.location.z += z
box("Sanctuary_enclosure", -14, 14, -92, -68, zt(0, -80), zt(0, -80) + 3.0, "fieldstone")
box("Sanctuary_curtains", -8, 8, -86, -74, zt(0, -80) + 3.0, zt(0, -80) + 5.0, "brush")
cyl("Sanctuary_smoke", 6, -77, zt(0, -80) + 3, 18, .5, "avg", r_top=2.5)

# ---------------------------------------------------------------- Eli, the seat, the runner
use(eli_c)
sz = zt(*SEAT)
box("Eli_seat", SEAT[0] - .3, SEAT[0] + .3, SEAT[1] - .25, SEAT[1] + .25, sz, sz + SEAT_H, "wood")
box("Eli_fleece", SEAT[0] - .32, SEAT[0] + .32, SEAT[1] - .27, SEAT[1] + .27, sz + SEAT_H, sz + SEAT_H + .05, "straw")
# seated proxy, as the v6 judges: body on the seat, thighs forward toward the road (SSE), shins down
cyl("Eli_body", SEAT[0], SEAT[1], sz + SEAT_H + .05, .62, .27, "eli", r_top=.22)
sphere("Eli_head", SEAT[0] + .03, SEAT[1] + .05, sz + SEAT_H + .82, .13, "eli")
EYE = Vector((SEAT[0] + .05, -(SEAT[1] + .12), sz + SEAT_H + .82))  # world coords
for dx in (-.12, .12):
    box("Eli_thigh", SEAT[0] + dx - .08, SEAT[0] + dx + .08, SEAT[1], SEAT[1] + .48, sz + SEAT_H - .02, sz + SEAT_H + .14, "eli")
    cyl("Eli_shin", SEAT[0] + dx, SEAT[1] + .46, sz, SEAT_H, .07, "eli")
cyl("Eli_staff", SEAT[0] + .35, SEAT[1] - .1, sz, 1.5, .02, "wood", rot=(0, -8, 0))
use(runner_in)
mannequin("Runner_on_road", 1.68, .6, 34, 270, "runner", z=zt(.6, 34))
mannequin("Townswoman_stops", 1.55, 1.0, 2.0, 90, "avg")
use(runner_back)
mannequin("Runner_at_eli", 1.68, -2.0, 7.9, 200, "runner", z=zt(-2.0, 7.9), bow_deg=20)

# ---------------------------------------------------------------- cameras
use(cams)
camera("S1_052_eli_from_behind", (-3.6, 5.3, 1.9), (-.5, 40, zt(-.5, 40) + .5), 35)
camera("S2_053_runner_up_road", (1.9, 16, zt(1.9, 16) + .9), (-.5, 3.0, 1.0), 50)
camera("S3_054_eli_face", (-.4, 7.6, sz + 1.05), (SEAT[0], SEAT[1] + .05, sz + SEAT_H + .82), 85)
camera("S4_establishing_from_valley", (30, 300, -55), (0, 0, 2), 135)
camera("TOP_plan", (0, -20, 140), (0, -20, 0), 50, ortho_scale=150)
sun("Sun_late_afternoon", 255, 18)
sc.camera = bpy.data.objects["S1_052_eli_from_behind"]

# ---------------------------------------------------------------- checks
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")


edge = abs(SEAT[0]) - ROAD_W / 2
check("Eli sits by the wayside, not in it", 1.0 < edge < 3.0, f"seat {edge:.1f} m from the road edge, {SEAT[1]-WALL_T:.1f} m out from the wall face")
check("Nothing behind the seat to stop a fall backward", SEAT[1] - .25 - WALL_T > 1.0, f"{SEAT[1]-.25-WALL_T:.2f} m of open ground behind him to the wall")
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
tgt = Vector((.6, -34, zt(.6, 34) + 1.5))
d = tgt - EYE
hit, loc, n, idx, ob, m = sc.ray_cast(dg, EYE + d.normalized() * .2, d.normalized(), distance=d.length - .6)
check("His face is turned down an open road (what he cannot see)", not hit or ob.name.startswith("Runner"),
      "clear to the runner 27 m down the road" if not hit else f"blocked by {ob.name}")
check("Passage takes a loaded donkey and the runner together", GAP >= 0.9 + 0.7 + 1.0, f"{GAP} m; donkey with packs about 0.9 m, a man 0.7 m")

finish(sc, __file__, ["TOP_plan", "S1_052_eli_from_behind", "S2_053_runner_up_road", "S3_054_eli_face",
                      "S4_establishing_from_valley"], "shiloh_gate",
       views={"TOP_plan": ["S_runner_arrives"], "S1_052_eli_from_behind": ["S_runner_arrives"],
              "S2_053_runner_up_road": ["S_runner_arrives"], "S3_054_eli_face": ["S_runner_at_eli"],
              "S4_establishing_from_valley": []})
