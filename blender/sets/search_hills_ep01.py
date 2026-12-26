"""The donkey search, Episode 1: the open country north of Gibeah as six places in one landscape (bible/sets/benjamin-road-stations.md, "Episode 1 search"). 1 Sam 9:3-5.
Run:  blender -b --factory-startup --python blender/sets/search_hills_ep01.py
Sheet coordinates: x east, y SOUTH, metres. The places stand 500 m apart along x, each with its own ground: Ephraim (0,0), the rock hollow (500,0), the stream bed (1000,0), Shalim (1500,0), the hillside (2000,0), the enclosure in Benjamin (2500,0).
Hills, tracks and walls only: people, bread, fire and light come from blender/scenes/search.py through stage.py."""
import math, os, random, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from _common import *
import _common as C, _land as T
sc = reset("Search_hills_ep01"); set_root("SEARCH_root", 0); land_, things = collection("SET_ground"), collection("SET_things")
EPH, HOL, BED, SHA, HIL, BEN = 0, 500, 1000, 1500, 2000, 2500; ST = (EPH, HOL, BED, SHA, HIL, BEN); sm, n = T.sm, T.n; q = random.Random(11)
bedx = lambda y: 1.7 * math.sin(y / 8.) + .5 * math.sin(y / 3.1); pathx = lambda y: 1.3 * math.sin(y / 11.)


def base(x, y):                                      # rounded limestone ridges, a long one to the north
    h = 50 * n(x, y, 430, 3) + 17 * n(x, y, 150, 5) + (62 + 34 * n(x, 0, 380, 9)) * math.exp(-((y + 640 + 90 * n(x, 0, 300, 2)) / 150) ** 2) + (40 + 40 * n(x, 0, 330, 4)) * math.exp(-((y - 760) / 190) ** 2); st = 2.6; k = h / st + .8 * n(x, y, 120, 8)
    return h + .5 * st * (sm(k % 1, .72, 1.) - k % 1) * max(0, min(1, .3 + 2 * n(x, y, 170, 11)))     # old terraces, patchy


def place(k, x, y):
    d = math.hypot(x, y)
    if k == EPH: return 46 - 30 * sm(abs(x - pathx(y)), 2.5, 105) - 8 * sm(-y, 14, 90) - .55 * sm(x, 3.4, 4.0) * sm(y, -1.5, 0) * (1 - sm(y, 15, 19))
    if k == HOL: return 24 + 5.5 * sm(d, 3.6, 13) * (1 - .82 * sm(y, 1.5, 9)) + 9 * sm(-y, 12, 70)
    if k == BED: b = abs(x - bedx(y)); return 6 + 1.25 * sm(b, 1.9, 3.5) + 7 * sm(b, 5, 60) - .012 * y
    if k == SHA: return 30 + .035 * x - 3.5 * sm(y, 6, 60) + 5 * sm(-y, 12, 90)
    if k == HIL: return 52 - .20 * y - 24 * sm(y, 12, 120) + 6 * sm(-y, 4, 60)
    return 27 + .07 * y + 8 * sm(-y, 10, 80)


def land(x, y):
    k = min(ST, key=lambda c: abs(x - c)); d = math.hypot(x - k, y); w = 1 - sm(d, 42, 170)
    h = base(x, y); h = h + (place(k, x - k, y) - h) * w if w > 0 else h
    return h + .30 * n(x, y, 9, 2) * sm(d, 6, 26) + .030 * n(x, y, 4.2, 6) + .014 * n(x, y, 1.3, 4)


T.begin(land); use(land_); GROUND = []
T.grid("Ground_far", -900, 3400, -1300, 1300, 20, dz=-.35, keep=lambda x, y: min(math.hypot(x - c, 0) if abs(y) < 100 else 999 for c in ST) > 100)
for i, c in enumerate(ST): T.grid(f"Ground_mid{i}", c - 120, c + 120, -120, 120, 2, dz=-.05, hole=(c - 22, c + 22, -22, 22)); T.grid(f"Ground_{i}", c - 24, c + 24, -24, 24, .3)
use(things)
for o_, R_ in [(bpy.data.objects[f"Ground_{i}"], 24) for i in range(6)] + [(bpy.data.objects[f"Ground_mid{i}"], 120) for i in range(6)]:      # each finer piece of ground tucks its edge under the next, so no gap shows
    c = ST[int(o_.name[-1])]
    for v in o_.data.vertices:
        d = max(abs(v.co.x - c), abs(v.co.y))
        if d > R_ - .01 or (R_ == 120 and 21.9 < d < 22.1): v.co.z -= .9      # and the coarse ground's inner edge dives under the fine piece, or a steep bank leaves a hole
clear = {EPH: lambda x, y: abs(x - pathx(y)) < 4 or (y < 0 and -9 < x < 30 - y * .2) or (3 < x < 16 and 0 < y < 16), HOL: lambda x, y: math.hypot(x, y) < 6, BED: lambda x, y: abs(x - bedx(y)) < 4.5, SHA: lambda x, y: math.hypot(x, y) < 9 or (y > 0 and abs(x) < 12), HIL: lambda x, y: math.hypot(x, y) < 9 or (y > 0 and abs(x) < 16), BEN: lambda x, y: math.hypot(x, y) < 10}
oliv = T.tree("Olive", 3000, 900); oak = T.tree("Oak", 3010, 900, trunk=(.05, .1, 1), l=1.05, r=.2, leaf="leaf", size=.075, spread=.8, wide=.3); sh = [T.shrub("Shrub", 180, h) for h in (.5, .75)]; [setattr(o, "location", (3020, -900, land(3020, 900))) for o in sh]
rk = [T.rock(f"Rock_seed{i}", 3030 + i * 6, 900, 1., i + 3) for i in range(5)]
for i, c in enumerate(ST):                            # trees, thorn, outcrops: thick in Ephraim, thin in Shalim
    for j in range((26, 14, 16, 7, 9, 13)[i]):
        a, d = q.uniform(0, 6.283), q.uniform(15, 150); x, y = d * math.cos(a), d * math.sin(a)
        if not clear[c](x, y): T.clone(oliv if (i == 0 and j % 3) or q.random() < .3 else oak, c + x, y, q.uniform(.75, 1.25), -.1)
    for j in range((90, 60, 80, 60, 60, 60)[i]):
        a, d = q.uniform(0, 6.283), 5 + 95 * q.random() ** 1.5; x, y = d * math.cos(a), d * math.sin(a)
        if not clear[c](x, y): T.clone([q.choice(sh)], c + x, y, q.uniform(.6, 1.5), -.03)
    for j in range(46):
        a, d = q.uniform(0, 6.283), 6 + 90 * q.random() ** 1.4; x, y = d * math.cos(a), d * math.sin(a); s = min(2.2, .28 * q.paretovariate(1.5))
        if not clear[c](x, y) or (s < .5 and i not in (0, 1) and math.hypot(x, y) > 5): T.clone([q.choice(rk)], c + x, y, s, -.22 * s)

# ---------------------------------------------------------------- Ephraim: the ridge path, a terrace wall, the two tracks and the far ridge
T.strip("Ridge_path", [(pathx(y), y) for y in range(70, -7, -4)], 1.0, seed=2); NEAR = [(pathx(-5), -5), (4, -9.5), (9.5, -13), (17, -18), (26, -27), (40, -44), (60, -70)]; FAR = [(pathx(-5), -5), (-1.5, -11), (-3.2, -20), (-4, -34), (0, -56), (6, -80)]
T.strip("Near_track", NEAR, .85, seed=5); T.strip("Far_track", FAR, .85, seed=8); T.strip("Far_track_beyond", [(30, -380), (52, -430), (10, -470), (46, -520), (14, -565), (34, -610), (24, -650)], 5.5, dz=.9, seed=9)
for j in range(11): y = .2 + j * 1.45; box(f"Terrace_wall{j}", 3.15, 3.72, y, y + 1.47, land(3.4, y + .7) - .5, land(3.4, y + .7) + .74 + .05 * (j % 3), "fieldstone")
for j in range(5): T.rock(f"Rest_rock{j}", *((-4.0, 6.0), (-4.6, 7.5), (-5.6, 5.2), (-3.4, 8.3), (-6.2, 7.2))[j], (.62, .55, .8, .3, .7)[j], j + 20, .62, -.12)
T.clone(oliv, -6.2, 6.4, 1.15, -.1); T.clone(oliv, 9.0, 4.5, 1.0, -.1); T.clone(oliv, 12.5, 9.5, 1.1, -.1); T.clone(oliv, 8.2, 11.5, .95, -.1)
# ---------------------------------------------------------------- the hollow: a floor ringed by leaning rock
for j, (x, y, s, e) in enumerate(((-3.6, -2.4, 2.0, 1), (-1.6, -4.4, 2.3, 2), (1.4, -4.6, 2.0, 3), (3.7, -2.9, 2.4, 4), (4.9, -.2, 1.9, 5), (-4.9, .4, 1.8, 6), (-4.6, 3.0, 1.1, 7), (4.4, 2.8, 1.0, 8), (-2.6, -6.6, 3.2, 9), (2.8, -7.2, 3.4, 10), (6.7, -4.4, 3.0, 11), (-6.9, -3.4, 2.9, 12))): T.rock(f"Hollow_rock{j}", HOL + x, y, (s, s * .85, s * 1.15), e + 30, .95, -.25 * s)
T.mound("Hollow_ash", HOL, 0, .38, .36, .035, "ash", 3)
for j in range(9): a = j / 9 * 6.283; T.rock(f"Hearth{j}", HOL + .40 * math.cos(a), .40 * math.sin(a), .095 + .02 * (j % 3), j + 50, .8, .02)
# ---------------------------------------------------------------- the dry stream bed: gravel, a last damp patch, hoofprints, a thorn bush leaning over
T.mound("Bed_damp", BED + bedx(0) + .1, .1, 1.35, 2.3, .012, "damp", 5); T.strip("Bed_silt", [(BED + bedx(y), y) for y in range(-22, 23, 2)], 1.9, "trodden", .02, 4)
for j in range(150):
    y = q.uniform(-20, 20); x = bedx(y) + q.gauss(0, 1.5); s = min(.42, .055 * q.paretovariate(1.6))
    if math.hypot(x - bedx(0), y) > 1.3 or s < .07: T.clone([q.choice(rk)], BED + x, y, s, -.2 * s)
T.prints("Bed_hoofprints", [(BED + bedx(0) + .16 * (-1) ** i + .22 * (i // 14) + q.gauss(0, .04), 1.7 - .21 * (i % 14) + q.gauss(0, .03), q.gauss(.1, .2)) for i in range(28)], dz=.032)
TH = (BED + 2.25, -.55); T.thorns("Bed_thorn", TH[0] - .55, TH[0] + .55, TH[1] - .7, TH[1] + .7, land(*TH) + .15, 1.5, 46); T.thorns("Bed_thorn_low", TH[0] - .7, TH[0] + .4, TH[1] - .6, TH[1] + .6, land(*TH) - .05, .9, 34)
TW = (BED - 1.12, 2.1); T.thorns("Bed_thorn_west", TW[0] - .4, TW[0] + .36, TW[1] - .4, TW[1] + .4, land(*TW) + .1, 1.3, 44)      # the one that catches Saul
# ---------------------------------------------------------------- Shalim: bare high ground and a table of rock; the hillside: a rock at their backs
T.rock("Table_rock", SHA, -.6, (1.5, .95, .62), 61, .95, -.10); T.rock("Table_rock2", SHA + 2.0, -1.6, (1.0, .9, .9), 62, .9, -.2); T.clone(oak, SHA - 9.5, -8.5, 1.35, -.1)
T.rock("Back_rock", HIL + .1, -1.75, (1.9, 1.0, 1.15), 71, .95, -.2); T.rock("Back_rock2", HIL - 2.4, -1.3, (1.1, .9, .7), 72, .9, -.2)
# ---------------------------------------------------------------- Benjamin: a shepherd's ring of stone, its gate dragged open, nothing in it
gapa = (math.radians(75), math.radians(103))
for j in range(20):
    a0, a1 = gapa[1] + (2 * math.pi - gapa[1] + gapa[0]) * j / 20, gapa[1] + (2 * math.pi - gapa[1] + gapa[0]) * (j + 1) / 20; am = (a0 + a1) / 2; x, y = BEN + 4.6 * math.cos(am), 4.6 * math.sin(am); g = land(x, y); L = 4.6 * (a1 - a0) / 2 + .10
    o = box(f"Fold_wall{j}", -L, L, -.27, .27, 0, 1.02 + .07 * math.sin(j * 2.3), "fieldstone"); T.roughen(("fieldstone",)) if 0 else None; me = o.data; ca, sa = math.cos(am + math.pi / 2), math.sin(am + math.pi / 2)
    for v in me.vertices: X, Y, zz = v.co; Y = -Y; v.co = (x + X * ca - Y * sa, -(y + X * sa + Y * ca), g - .25 + zz * 1.24)
    if j % 2 == 0: T.thorns(f"Fold_thorn{j}", x - .5, x + .5, y - .3, y + .3, g + 1.0, .5, 14)
hin = bpy.data.objects.new("Fold_gate_hinge", None); things.objects.link(hin); hin.location = (BEN + 1.15, -4.95, land(BEN + 1.15, 4.95)); hin.rotation_euler = (math.radians(-9), 0, math.radians(118)); T.hurdle("Fold_gate", 1.5, .95, hin)
T.mound("Fold_dung", BEN, -.3, 3.3, 3.0, .03, "dung", 6); T.strip("Fold_path", [(BEN + .1, 3.4), (BEN + .5, 7), (BEN + 1.4, 12), (BEN - 1, 24), (BEN - 4, 40)], 1.0, seed=12); T.rock("Fold_seat", BEN + 2.35, 6.15, (.42, .36, .40), 81, .9, -.08)
T.prints("Fold_old_prints", [(BEN + .1 + q.gauss(0, .30), 3.6 + q.random() * 2.6, 3.1 + q.gauss(0, .3)) for i in range(34)], dz=.032)
T.roughen(("fieldstone",), .4, .07)

chk = lambda t, ok, d: print("CHECK", "PASS" if ok else "FAIL", t, d)
chk("the far ridge stands above the fork", land(24, -650) > land(0, -5) + 5, f"{land(24, -650) - land(0, -5):.0f} m higher, 650 m off"); chk("nothing hides it", max(land(0 + 24 * k / 60, -5 - 645 * k / 60) - (land(0, -5) + 1.8 + (land(24, -650) - land(0, -5) - 1.8) * k / 60) for k in range(4, 55)) < 0, "straight line from Saul's eye to the ridge top is clear")
chk("the stream bed lies below its banks", land(BED + 5, 0) - land(BED + bedx(0), 0) > .9, f"{land(BED + 5, 0) - land(BED + bedx(0), 0):.2f} m"); chk("the hill falls away toward home", land(HIL, 100) < land(HIL, 0) - 20, f"{land(HIL, 0) - land(HIL, 100):.0f} m in 100 m")
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=__file__.replace(".py", ".blend"), compress=True); print("SAVED", round(os.path.getsize(__file__.replace(".py", ".blend")) / 1e6, 1), "MB", len(bpy.data.objects), "objects")
