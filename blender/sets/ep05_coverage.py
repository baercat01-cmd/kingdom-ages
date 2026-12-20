"""Q-504: cameras for every Ep 5 shot that still needs one (seasons/season-1/ep05-shots.csv, "BLENDER: <file>.blend, <station>,
camera to build: ..."). Same method as ep04_coverage.py (Q-407).

Run once per base set (each writes <base>_ep05.blend next to this script and never touches the base):
  blender -b --factory-startup --python blender/sets/ep05_coverage.py -- ep04_michmash_pass [--previews] [--write-csv]
  ... -- gibeah_hill_of_god      (also Kish's compound, which that file contains)
  ... -- ep05_ep06_sets          (the wood, near Aijalon, and the Benjamin places built here as station terrain)
A station's anchor is sheet (x, y) or the name of an object in the base. A role is (dx, dy, facing, pose) for a new
stand-in, or the name of a figure already in the base (the smith, the officer), used as it stands.
One camera per shot, named by its shot id, aimed at the shot's first listed character (or the station's detail point for
inserts) at the distance its framing and lens imply, turned round the subject until it is in frame with nothing in the way.
ponytail: rule-placed layout cameras, not composed coverage; failed or bad-reading shots get hand-placed cameras later.
"""
import csv, io, math, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _common import *  # noqa: F401,F403
import _common as C
from _derive import open_base
import bpy
from mathutils import Matrix, Vector
from bpy_extras.object_utils import world_to_camera_view as w2c

args = sys.argv[sys.argv.index("--") + 1:]
BASE = args[0]
ROOTS = {"gibeah_hill_of_god": "GIBEAH_root", "ep05_ep06_sets": "EP05_root", "ep04_michmash_pass": "EP04_root"}
STAGING = {
    "gibeah_hill_of_god": lambda n: n.startswith(("EP02_", "CAMERAS", "SCALE_")) and n != "EP02_hill",
    "ep05_ep06_sets": lambda n: n in ("W_pursuit", "A_spoil_evening", "A_great_stone_night", "K_ambush_in_wadi", "K_kenites_leaving",
                                      "C_carmel_monument", "CAMERAS"),
    "ep04_michmash_pass": lambda n: n in ("M_geba_garrison", "M_pomegranate_600", "M_outpost", "M_climb", "M_philistine_camp", "S_smithy",
                                          "M_geba_post_taken", "M_saul_camp_michmash", "M_saul_camp_rings", "M_saul_camp_empty",
                                          "R_bethhoron_column", "CAMERAS"),
}[BASE]
sc = open_base(BASE + ".blend", ROOTS[BASE], hide=[c.name for c in bpy.data.collections if STAGING(c.name)], drop_suns=False)
CSV = os.path.join(HERE, "..", "..", "seasons", "season-1", "ep05-shots.csv")
FILES = {"gibeah_hill_of_god": ("gibeah_hill_of_god", "gibeah_kish_compound"), "ep05_ep06_sets": ("ep05_ep06_sets", "benjamin"),
         "ep04_michmash_pass": ("ep04_michmash_pass",)}[BASE]
C.PALETTE.update(jonathan=(0.95, 0.55, 0.15), bearer=(0.30, 0.65, 0.35), philistine=(0.55, 0.35, 0.65), ahinoam=(0.80, 0.45, 0.60),
                 elder=(0.55, 0.45, 0.30), glow=(1.0, 0.45, 0.10), ahiah=(0.90, 0.90, 0.95), wheat=(0.80, 0.70, 0.40),
                 chalkpath=(0.85, 0.82, 0.74), grass=(0.47, 0.46, 0.30))
for k, v in C.PALETTE.items():
    if k not in C.MATS:
        mat(k)

H = {"saul": 1.98, "samuel": 1.65, "kish": 1.68, "jonathan": 1.72, "bearer": 1.68, "ahinoam": 1.58, "elder": 1.64, "uncle": 1.68,
     "merab": 1.55, "boy": 1.35}
COL = {"saul": "saul", "samuel": "samuel", "kish": "kish", "jonathan": "jonathan", "bearer": "bearer", "ahinoam": "ahinoam", "ahiah": "ahiah",
       "elder": "elder", "po1": "philistine", "po2": "philistine", "uncle": "kish", "abner": "kish"}
ROLE_OF = {"person/saul": "saul", "person/samuel": "samuel", "person/kish": "kish", "person/jonathan-son-of-saul": "jonathan",
           "person/jonathan-armourbearer": "bearer", "person/ahinoam-wife-of-saul": "ahinoam", "person/ahiah": "ahiah",
           "person/abner": "abner", "person/merab": "merab", "person/saul-uncle": "uncle", "person/malchishua": "malchishua",
           "person/abinadab-son-of-saul": "abinadab", "person/ish-bosheth": "ishbosheth", "crowd/elder-of-bezek": "elder",
           "crowd/farmer-of-gibeah": "farmer", "crowd/bread-man": "breadman", "crowd/philistine-of-the-outpost": "po1",
           "crowd/second-philistine": "po2", "crowd/gibeah-file": "file", "crowd/young-man-at-donkey": "youngman",
           "crowd/watchman": "watchman", "crowd/hebrew-porter": "porter", "crowd/father-at-donkey": "father",
           "crowd/cave-boy": "caveboy", "crowd/cave-father": "cavefather"}

# station: (anchor, camera side in sheet degrees from the subject, roles, extras (count, radius, colour), detail (dx, dy, z[, "anchor"]),
#           base collections to show). pose: "" stand, "sit", "rise" (about 1.2 m up), "a" (at the anchor's own height), "z<abs>"
YW = 62.7   # the wadi line at the pass (ep04_michmash_pass: yw(250)); Bozez's face rises from y 52 northward
STATIONS = {
    "ep04_michmash_pass": {
        "M_climb, foot of Bozez": ("C_jonathan", 90, {"jonathan": "C_jonathan", "bearer": "C_armourbearer"}, (0, 0, ""), (0, -10.0, 1.5), ["M_climb"]),
        "M_pomegranate_600": ("P_pomegranate_trunk", 200, {"saul": "P_saul", "ahiah": "P_ahiah_ephod", "watchman": "P_watchman",
                                                          "jonathan": (2.5, -1.5, 90, ""), "bearer": (3.5, -1.0, 90, ""), "elder": (3.0, 2.0, 200, ""),
                                                          "farmer": (5.0, 3.0, 200, ""), "abner": (-2.5, 1.5, 0, "")},
                              (0, 0, ""), (.6, -1.0, 1.4), ["M_pomegranate_600"]),
        "south rim, shield slot": ("P1_across_the_gorge_to_michmash", 90, {"jonathan": (0, 0, 270, ""), "bearer": (1.4, .8, 270, "")},
                                   (0, 0, ""), (.4, -.6, .1), []),
        "M_caves": ("M_cave2", 270, {"caveboy": (0, -2.5, 270, ""), "cavefather": (1.0, -2.8, 270, "")}, (3, 2.5, "avg"), (0, -1.0, 1.0), []),
        "M_climb, Seneh": ("C_jonathan", 180, {"jonathan": "C_jonathan", "bearer": "C_armourbearer"}, (0, 0, ""), (0, 6.0, 4.0), ["M_climb"]),
        "M_outpost": ("O_philistine0", 270, {"po1": "O_philistine1", "po2": "O_philistine2", "jonathan": (1.5, 3.0, 270, "a"),
                                             "bearer": (3.0, 3.5, 270, "a")}, (0, 0, ""), (0, 0, .1, "anchor"), ["M_outpost"]),
        "M_climb, gully": ((250.0, 47.0), 90, {"jonathan": (0, 0, 270, "z-12"), "bearer": (1.5, 1.5, 270, "z-17")}, (0, 0, ""), (0, -.4, -11.0, "abs"), []),
        "M_philistine_camp": ("K_tent27", 90, {"porter": (0, 8.0, 90, ""), "po1": (2.0, 9.0, 270, "")}, (0, 0, ""), (0, 6.0, 1.0), ["M_philistine_camp"]),
    },
    "gibeah_hill_of_god": {
        "hilltop threshing floor, west kerb": ((-35.0, -20.0), 120, {"saul": (-5.0, 0, 0, ""), "samuel": (5.0, -1.0, 180, ""),
                                               "jonathan": (-3.5, 2.0, 0, ""), "farmer": (2.0, 2.5, 200, "")}, (20, 5.5, "avg"), (-5.2, .4, .9), []),
        "Kish yard": ((12.5, 20.5), 270, {"saul": (0, 0, 90, ""), "kish": (2.0, -1.0, 200, ""), "ahinoam": (-1.5, 1.0, 0, ""),
                                         "merab": (-2.5, 1.5, 0, ""), "jonathan": (1.0, 1.8, 270, ""), "uncle": (3.0, .5, 180, "")},
                      (3, 3.0, "avg"), (.8, .4, 1.0), []),
        "lane at the gate": ((15.0, 27.6), 100, {"saul": (-1.0, 0, 0, ""), "abner": (1.5, .5, 180, ""), "father": (4.0, -.5, 180, ""),
                                                 "youngman": (4.5, .8, 180, "")}, (0, 0, ""), (3.0, 0, 1.1), []),
        "village lane": ((34.0, -10.0), 0, {"saul": (0, 0, 270, ""), "father": (1.5, -3.0, 90, ""), "youngman": (2.5, -3.5, 90, ""),
                                           "breadman": (-1.5, 2.5, 270, "")}, (4, 4.0, "avg"), (1.5, -3.0, 1.1), []),
    },
    "ep05_ep06_sets": {
        "W_wood, W_pursuit": ("W_low_oak_trunk", 270, {"jonathan": "W_jonathan", "bearer": (2.5, -4.0, 120, ""), "farmer": (-6.0, -2.5, 180, ""),
                                                       "breadman": (-9.0, -3.5, 180, "")}, (0, 0, ""), (0, -.47, 1.35), ["W_pursuit"]),
        "A_spoil_evening": ("A_cart1", 90, {"saul": (6.0, 8.0, 180, ""), "farmer": (2.0, 4.0, 180, ""), "breadman": (3.0, 5.0, 200, "")},
                            (0, 0, ""), (0, -2.0, 1.0), ["A_spoil_evening"]),
        "A_great_stone_night": ("N_great_stone", 90, {"saul": "N_saul", "ahiah": "N_ahiah", "elder": "N_elder", "jonathan": "N_jonathan",
                                                       "bearer": "N_armourbearer", "farmer": (2.0, 3.0, 270, "")}, (0, 0, ""), (0, -.9, 1.2),
                                ["A_great_stone_night"]),
        "A_great_stone_night, altar": ("N_altar_stone0_0", 180, {"saul": "N_saul", "ahiah": "N_ahiah", "elder": "N_elder", "jonathan": "N_jonathan",
                                                                  "bearer": "N_armourbearer", "farmer": (1.5, 3.5, 270, "")}, (0, 0, ""), (0, 0, .7),
                                       ["A_great_stone_night"]),
        "Ephraim ravine": ((0.0, 20000.0), 90, {"father": (0, 1.5, 270, ""), "caveboy": (1.0, 1.8, 270, "")}, (0, 0, ""), (0, 0, .2), []),
        "Gibeah wheat valley": ((0.0, 21000.0), 90, {"farmer": (0, 0, 0, ""), "file": (-3.0, 1.0, 0, "")}, (9, 6.0, "avg"), (.8, .6, .9), []),
        "Beth-aven road": ((0.0, 22000.0), 90, {"saul": (0, 0, 270, "rise"), "farmer": (3.0, 2.0, 270, ""), "breadman": (4.0, 3.0, 90, ""),
                                                "jonathan": (-180.0, 0, 180, "")}, (16, 9.0, "avg"), (0, 0, 1.0), []),
        "Moab road (terrain redress to build)": ((0.0, 23000.0), 90, {}, (8, 12.0, "avg"), (0, 0, 1.0), []),
        "border valley (terrain redress to build)": ((0.0, 24000.0), 90, {}, (8, 12.0, "avg"), (0, 0, 1.0), []),
    },
}[BASE]


def slug(st):
    return re.sub(r"\W+", "_", st)[:48]


DIST = {"ECU": .55, "CU": 1.1, "MCU": 1.7, "MS": 3.2, "WS": 9.0, "EWS": 30.0}


def world(x, y, z):
    return C.ROOT.matrix_world @ Vector((x, -y, z))


def sheet(w):
    q = C.ROOT.matrix_world.inverted() @ w
    return (q.x, -q.y, q.z)


def wmat(o):
    """World matrix from the parent chain: objects in hidden collections are never evaluated, so matrix_world is stale."""
    return (wmat(o.parent) @ o.matrix_parent_inverse if o.parent else Matrix()) @ o.matrix_basis


def at_obj(name):
    """Where an object really is: a mesh's bounding-box centre (box() meshes keep their origin at 0), else its origin."""
    o = bpy.data.objects[name]
    m = wmat(o)
    if o.type == "MESH":
        return sheet(sum((m @ Vector(c) for c in o.bound_box), Vector()) / 8)
    return sheet(m.translation)


# ---------------------------------------------------------------- station terrain and props the bases lack
if BASE == "gibeah_hill_of_god":
    use(collection("EP05_props"))
    cyl("EP05_threshing_floor", -35.0, -20.0, -.05, .08, 6.0, "earth", segs=32)   # as Ep 4 (Q-407)
    for k in range(22):
        a = 2 * math.pi * k / 22
        sphere(f"EP05_kerb{k}", -35.0 + 6.2 * math.cos(a), -20.0 + 6.2 * math.sin(a), .1, .3, "fieldstone")
if BASE == "ep05_ep06_sets":   # the Benjamin places with no set: plain terrain per station (no "benjamin.blend" exists)
    use(collection("EP05_props"))
    heightfield("Ravine_ground", -60, 60, 19940, 20060, 30, 30, lambda x, y: .9 * abs(y - 20000) - 4 * math.exp(-((y - 20000) / 6) ** 2), "bedrock")
    cyl("EP05_cistern_mouth", 0, 20000.0, -4.3, .4, .5, "charred")
    heightfield("Wheat_ground", -120, 120, 20880, 21120, 40, 40, lambda x, y: .03 * x, "earth")
    box("EP05_wheat_uncut", 4.0, 100.0, 20960.0, 21060.0, 0, .9, "wheat")
    heightfield("Bethaven_road_ground", -400, 200, 21800, 22200, 60, 40, lambda x, y: 6 * math.exp(-(x / 40) ** 2) + .02 * x, "dry")
    for j in range(40):
        cyl(f"Bethaven_road_track_{j}", 150 - j * 13, 22000.0, -.2 + 6 * math.exp(-((150 - j * 13) / 40) ** 2) + .02 * (150 - j * 13), .25, 1.6, "bedrock", segs=8)
    heightfield("Moab_road_ground", -300, 300, 22700, 23300, 40, 40, lambda x, y: .08 * abs(y - 23000) + 2 * math.sin(x / 50), "dry")
    heightfield("Border_valley_ground", -300, 300, 23700, 24300, 40, 40, lambda x, y: .15 * abs(y - 24000), "grass")
bpy.context.view_layer.update()
_dg = bpy.context.evaluated_depsgraph_get()
GROUNDISH = ("ground", "hill", "lane", "road", "courtyard", "village_top", "level", "floor", "path", "track", "street_seg", "water", "summit")


def ground(x, y):
    """The first hit on a ground-like object straight down, past roofs, walls and figures."""
    a, left = world(x, y, 3000), 6000.0
    while left > 0:
        hit, loc, nrm, idx, o, mtx = sc.ray_cast(_dg, a, Vector((0, 0, -1)), distance=left)
        if not hit:
            return 0.0
        if any(g in o.name.lower() for g in GROUNDISH):
            return sheet(loc)[2]
        left -= (a - loc).length + .01; a = loc + Vector((0, 0, -.01))
    return 0.0


# ---------------------------------------------------------------- read the shots
rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
shots, unknown = {}, set()
for r in rows:
    m = re.search(r"BLENDER: ([^,]+)\.blend, (.+?), camera to build", r["notes"])
    if not m or r["blender_camera"].strip() or m.group(1) not in FILES:
        continue
    if m.group(2) in STATIONS:
        shots.setdefault(m.group(2), []).append(r)
    else:
        unknown.add(m.group(2))
for u in sorted(unknown):
    print(f"CHECK FAIL: no station defined for '{u}'")

# ---------------------------------------------------------------- stand-ins, then cameras
bpy.context.view_layer.update()
anchor_z = {st: (at_obj(s[0])[2] if isinstance(s[0], str) else 0.0) for st, s in STATIONS.items()}
anchors = {st: (at_obj(s[0])[:2] if isinstance(s[0], str) else s[0]) for st, s in STATIONS.items()}
cams = collection("EP05_CAMERAS")
placed = {}   # (station, role) -> (sheet head point, names to ignore)
for st, (_, bearing, roles, extras, detail, show) in STATIONS.items():
    col = collection("EP05_" + slug(st), hide=False)
    use(col)
    ax, ay = anchors[st]
    for role, spec in roles.items():
        if isinstance(spec, str):   # a figure already standing in the base
            placed[(st, role)] = (at_obj(spec + "_head"), (spec,))
            continue
        dx, dy, face, pose = spec
        x, y = ax + dx, ay + dy
        h = H.get(role, 1.66); z = ground(x, y)
        if pose.startswith("z"):
            z = float(pose[1:])
        elif pose == "a":
            z = anchor_z[st]
        elif pose == "rise":
            z += 1.2
        zr = z + (.52 * h - h if pose == "sit" else 0)
        nm = f"Q_{slug(st)}_{role}"
        mannequin(nm, h, x, y, face, COL.get(role, "avg"), z=zr)
        placed[(st, role)] = ((x, y, zr + .93 * h), (nm,))
    n, rad, colr = extras
    for k in range(n):
        a = 2 * math.pi * k / max(n, 1) + .4; rr = rad * (.6 + .4 * ((k * 7) % 5) / 4)
        x, y = ax + rr * math.cos(a), ay + rr * math.sin(a)
        mannequin(f"Q_{slug(st)}_x{k:02d}", 1.6 + (k % 4) * .03, x, y, math.degrees(a) + 180, colr, z=ground(x, y))
        if False:
            cyl(f"Q_{slug(st)}_fire{k}_flame", x + 1.2, y, ground(x + 1.2, y), .3, .35, "glow")
use(cams)
SHOWN = sorted({c for s in STATIONS.values() for c in s[5]})


def show_only(st):
    for st2 in STATIONS:
        c = bpy.data.collections["EP05_" + slug(st2)]
        c.hide_viewport = c.hide_render = st2 != st
    for n in SHOWN:
        c = bpy.data.collections[n]
        c.hide_viewport = c.hide_render = n not in STATIONS[st][5]
    bpy.context.view_layer.update()
    return bpy.context.evaluated_depsgraph_get()


def figure_root(o):
    while o.parent and o.parent.type == "EMPTY" and o.parent != C.ROOT:
        o = o.parent
    return o.name


def blocked(dg, a, b, ignore, crowd_ok):
    d = b - a; n, left = d.normalized(), d.length - .15
    while left > 0:
        hit, loc, nrm, idx, o, mtx = sc.ray_cast(dg, a, n, distance=left)
        if not hit:
            return None
        root = figure_root(o)
        is_fig = (root + "_head") in bpy.data.objects
        if not (root.startswith(ignore) or (crowd_ok and is_fig and not root.startswith("Q_"))):
            return o.name
        left -= (loc - a).length + .01; a = loc + n * .01
    return None


results = []
for st, rs in shots.items():
    _, bearing, roles, extras, detail, show = STATIONS[st]
    ax, ay = anchors[st]
    dg = show_only(st)
    figs = [o for o in bpy.data.objects if o.type == "EMPTY" and (o.name + "_head") in bpy.data.objects
            and any(not c.hide_render for c in o.users_collection)]
    for i, r in enumerate(rs):
        sid = r["shot_id"]
        fr = (r["framing"].split() or ["MS"])[0].upper()
        lm = re.match(r"\d+", r["lens_mm"] or "")
        lens = float(lm.group()) if lm else 50.0
        chars = [ROLE_OF[t] for t in r["characters"].split("|") if t in ROLE_OF and (st, ROLE_OF[t]) in placed]
        if chars:
            hp, ignore = placed[(st, chars[0])]
            tz = hp[2] - (.25 if fr == "MS" else 0) - (.6 if fr in ("WS", "EWS") else 0)
            tgt = (hp[0], hp[1], tz)
        else:
            gx, gy = ax + detail[0], ay + detail[1]
            gz = anchor_z[st] if detail[3:] == ("anchor",) else 0.0 if detail[3:] == ("abs",) else ground(gx, gy)
            tgt, ignore = (gx, gy, gz + detail[2]), ()
        d = DIST.get(fr, 3.2) * lens / 50
        eh = .6 if fr in ("WS", "EWS") else 0
        best = None
        for off in (0, 25, -25, 50, -50, 80, -80, 115, -115, 150, 180):
            a = math.radians(bearing + (i % 3 - 1) * 8 + off)
            ex, ey = tgt[0] + d * math.cos(a), tgt[1] + d * math.sin(a)
            ez = max(tgt[2] + eh + (2.0 if fr == "EWS" else 0), ground(ex, ey) + 1.2)
            if fr in ("ECU", "CU") and not chars:
                ez = tgt[2] + .3 * d   # inserts look a little down, and stay under roofs and crowns
            if sid in bpy.data.objects:
                bpy.data.objects.remove(bpy.data.objects[sid])
            cam = camera(sid, (ex, ey, ez), tgt, lens)
            bpy.context.view_layer.update()
            v = w2c(sc, cam, world(*tgt))
            eye = cam.matrix_world.translation.copy()
            blk = blocked(dg, eye, world(*tgt), tuple(ignore), fr in ("WS", "EWS"))
            near = next((o.name for o in figs if o.name not in ignore and (o.matrix_world.translation.xy - eye.xy).length < 1.0), None)
            blk = blk or (f"{near} in front of the lens" if near and fr not in ("ECU", "CU") else None)
            if .1 < v.x < .9 and .1 < v.y < .9 and v.z > 0 and not blk:
                best = (off, None); break
            best = best or (off, blk or "out of frame")
        ok = best[1] is None
        results.append((sid, st, ok))
        print(f"CHECK {'PASS' if ok else 'FAIL'}: {sid} {fr} {lens:.0f} mm at '{st}': "
              f"{'on ' + chars[0] if chars else 'the detail point'}, {d:.1f} m, {'clear' if ok else 'still ' + best[1]} (turned {best[0]}°)")

n_ok = sum(1 for *_, ok in results if ok)
print(f"SUMMARY {BASE}: {n_ok}/{len(results)} shots with a clear camera")
for st2 in STATIONS:
    c = bpy.data.collections["EP05_" + slug(st2)]
    c.hide_viewport = c.hide_render = True
out = os.path.join(HERE, BASE + "_ep05.blend")
workbench(sc)
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
print("saved:", out)

if "--previews" in args:  # one frame per station: its first shot
    prev = os.path.join(HERE, "..", "previews")
    for st, rs in shots.items():
        show_only(st)
        sc.camera = bpy.data.objects[rs[0]["shot_id"]]
        sc.render.filepath = os.path.join(prev, f"ep05cov_{rs[0]['shot_id']}_{slug(st)}.jpg")
        bpy.ops.render.render(write_still=True)

if "--write-csv" in args:
    raw = open(CSV, encoding="utf-8", newline="").read()
    rows2 = list(csv.DictReader(io.StringIO(raw))); fields = list(rows2[0].keys())
    done = {sid: (st, ok) for sid, st, ok in results}
    for r in rows2:
        if r["shot_id"] in done:
            st, ok = done[r["shot_id"]]
            extra = STATIONS[st][5]
            r["blender_camera"] = r["shot_id"]
            r["notes"] += (f" CAMERA 2026-12-20 (Q-504): {BASE}_ep05.blend, camera {r['shot_id']}, show EP05_{slug(st)}"
                           + (" + " + " + ".join(extra) if extra else "") + ("" if ok else "; check failed, hand-place before the still"))
    o = io.StringIO(); w = csv.DictWriter(o, fieldnames=fields, lineterminator="\r\n" if "\r\n" in raw else "\n")
    w.writeheader(); w.writerows(rows2); open(CSV, "w", encoding="utf-8", newline="").write(o.getvalue())
    print("csv: filled", len(done))
