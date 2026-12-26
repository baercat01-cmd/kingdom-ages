"""Episode 1, "The road south": night, the farmer, three old men and two neighbours with a water jar leave the valley. Music only, no words. Played on the farmer's valley, the same well and path as the cold open.
The valley is built by blender/sets/farmer_valley_v2.py; the first run here saves it (its ground renamed so the stage keeps the worn path) to KingsData/sets/farmer-valley/farmer_valley_stage.blend."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy; BL = "C:/Users/baerc/KingsData/sets/farmer-valley/farmer_valley_stage.blend"
if "list" not in sys.argv and not os.path.exists(BL):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets")); import farmer_valley_v2 as V
    for m in bpy.data.materials: m.name = "valley " + m.name
    V.SL.location, V.SL.rotation_euler = (0, 0, .6), (0, 0, .4); bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=BL, compress=True)
from beersheba import *
if "list" not in sys.argv: S.load(os.path.relpath(BL, S.HERE), ground=("Ground_near", "Ground", "Land"), scatter=())

ROAD = [(-9.2, 30), (-3.6, 9), (-2.0, 2.2), (-1.75, -2.5), (-.6, -9), (1.2, -17), (2.2, -24), (4.5, -33), (6, -44)]      # past the well on its east side, over the dry riverbed, up into the dark
def party(v, start):                               # one line of six, each keeping his own pace and side of the path; start = metres the farmer has already walked
    r = {}
    for who, back, side in (("farmer", 0, 0), ("old_witness", 1.15, .62), ("witness", 2.6, -.35), ("witness2", 3.3, .45), ("neighbour", 4.9, -.30), ("woman", 5.6, .42)): r[who] = dict(walk=dict(path=[(x + side, y) for x, y in ROAD], v=v, t0=-(start - back) / v), look=None)
    r["farmer"].update(staff=1, nod=5); r["old_witness"].update(lean=7, nod=8); r["witness"].update(nod=6); r["witness2"].update(lean=3, nod=4); r["woman"].update(carry="jar", nod=4); return r


FROM_WELL = 21.7 + 7.0                              # metres along ROAD to the well
SHOTS = [
    dict(id="R1-past-the-well", light="night", exposure=2.2, sun=235, cam=lambda s: ((-4.9, -7.4 - .25 * s.u, 1.35), (-1.2, 3.5, 1.05), 32), ph=party(1.05, FROM_WELL - 5), secs=9,
         feel="They pass the well with its stone still on. Nobody stops. The farmer looks at it once and walks on.", ov=lambda s: dict(farmer=dict(yaw=42 * s.ease(1.6, 2.6) * (1 - s.ease(4.2, 5.2)), nod=5 + 8 * s.ease(1.6, 2.6)), neighbour=dict(yaw=30 * s.ease(6, 7)))),
    dict(id="R2-hand-on-shoulder", light="night", exposure=2.2, sun=235, cam=lambda s: ((lambda p: (p[0][0] + 1.5, p[0][1] - 3.1, 1.5))(S.along(ROAD, FROM_WELL + 6 + .95 * s.t)), (lambda p: (p[0][0] + .15, p[0][1] + .3, 1.3))(S.along(ROAD, FROM_WELL + 6 + .95 * s.t)), 50), ph=party(.95, FROM_WELL + 6), secs=7,
         feel="The oldest is short of breath and will not say so. He puts a hand on the farmer's shoulder: partly to steady himself, partly to tell him he is not alone. The farmer does not look round; he slows for him.",
         ov=lambda s: dict(farmer=dict(yaw=-12 * s.ease(3.0, 3.8) * (1 - s.ease(5, 6)), nod=5 + 6 * s.ease(3, 4)), old_witness=dict(walk=dict(path=[(x - .50, y) for x, y in ROAD], v=.95, t0=-(FROM_WELL + 6 - .62) / .95), lean=6, nod=-2, **({"left": tuple([tuple(mix(loc(s, "old_witness", -.12, .15, .85), loc(s, "farmer", .165, -.06, 1.455), s.ease(1.2, 2.2))), .25, (way(s, "farmer", (-.3, .9, -.25)), A(0, 0, -1))])} if s.t > 1.2 else {})))),
    dict(id="R3-into-the-dark", light="night", exposure=2.2, sun=235, cam=((-.2, -9.5, 1.7), (3.2, -33, 1.9), 35), ph=party(1.05, FROM_WELL + 19.5), secs=9, feel="Six people with a day's walk in front of them. The hills do not get any nearer."),
]
for q in SHOTS: q["play"] = room
S.run("beersheba/road", SHOTS)
