"""Q-407: cameras for every Ep 4 shot that still needs one (seasons/season-1/ep04-shots.csv, "BLENDER: <file>.blend, <station>,
camera to build: ..."). Same method as ep03_coverage.py (Q-307).

Run once per base set (each writes <base>_ep04.blend next to this script and never touches the base):
  blender -b --factory-startup --python blender/sets/ep04_coverage.py -- ep04_michmash_pass [--previews] [--write-csv]
  ... -- gibeah_hill_of_god      (also Kish's compound, which that file contains)
  ... -- ep03_new_sets           (Gilgal, the ford, and the ascent from Gilgal built here as station terrain)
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
ROOTS = {"gibeah_hill_of_god": "GIBEAH_root", "ep03_new_sets": "EP03_root", "ep04_michmash_pass": "EP04_root"}
STAGING = {
    "gibeah_hill_of_god": lambda n: n.startswith(("EP02_", "CAMERAS", "SCALE_")) and n != "EP02_hill",
    "ep03_new_sets": lambda n: n.startswith(("B_", "F_", "G_", "T_", "CAMERAS")),
    "ep04_michmash_pass": lambda n: n in ("M_geba_garrison", "M_pomegranate_600", "M_outpost", "M_climb", "M_philistine_camp", "S_smithy",
                                          "M_geba_post_taken", "M_saul_camp_michmash", "M_saul_camp_rings", "M_saul_camp_empty",
                                          "R_bethhoron_column", "CAMERAS"),
}[BASE]
sc = open_base(BASE + ".blend", ROOTS[BASE], hide=[c.name for c in bpy.data.collections if STAGING(c.name)], drop_suns=False)
CSV = os.path.join(HERE, "..", "..", "seasons", "season-1", "ep04-shots.csv")
FILES = {"gibeah_hill_of_god": ("gibeah_hill_of_god", "gibeah_kish_compound"), "ep03_new_sets": ("ep03_new_sets", "benjamin"),
         "ep04_michmash_pass": ("ep04_michmash_pass",)}[BASE]
C.PALETTE.update(jonathan=(0.95, 0.55, 0.15), bearer=(0.30, 0.65, 0.35), philistine=(0.55, 0.35, 0.65), ahinoam=(0.80, 0.45, 0.60),
                 elder=(0.55, 0.45, 0.30), glow=(1.0, 0.45, 0.10), chalkpath=(0.85, 0.82, 0.74), grass=(0.47, 0.46, 0.30))
for k, v in C.PALETTE.items():
    if k not in C.MATS:
        mat(k)

H = {"saul": 1.98, "samuel": 1.65, "kish": 1.68, "jonathan": 1.72, "bearer": 1.68, "ahinoam": 1.58, "elder": 1.64}
COL = {"saul": "saul", "samuel": "samuel", "kish": "kish", "jonathan": "jonathan", "bearer": "bearer", "ahinoam": "ahinoam",
       "elder": "elder", "sentry": "philistine", "smith": "philistine", "boy": "philistine", "officer": "philistine", "pscout": "philistine"}
ROLE_OF = {"person/saul": "saul", "person/samuel": "samuel", "person/kish": "kish", "person/jonathan-son-of-saul": "jonathan",
           "person/jonathan-armourbearer": "bearer", "person/ahinoam-wife-of-saul": "ahinoam", "crowd/elder-of-bezek": "elder",
           "crowd/farmer-of-gibeah": "farmer", "crowd/philistine-smith": "smith", "crowd/bellows-boy": "boy", "crowd/scout": "scout",
           "crowd/philistine-officer": "officer", "crowd/straggler": "straggler", "crowd/philistine-scout": "pscout",
           "crowd/philistine-sentry": "sentry", "crowd/runner-from-geba": "runner"}

# station: (anchor, camera side in sheet degrees from the subject, roles, extras (count, radius, colour), detail (dx, dy, z),
#           base collections to show). pose: "" stand, "sit", "rise" (on a rock about 1.2 m), "z<abs>" (absolute height)
RING, ALT, WROCK = (0.0, 10000.0), (16.0, 9994.0), (-145.0, 10012.0)
STATIONS = {
    "ep04_michmash_pass": {
        "S_smithy, bench across yard": ("S_anvil_stone", 60, {"smith": "S_smith", "boy": "S_bellows_boy", "farmer": "S_farmer2"},
                                        (0, 0, ""), (-.1, -.3, .9), ["S_smithy"]),
        "M_geba_village + M_geba_garrison, outer wall": ("G_standing_stone", 30, {"jonathan": (13.0, 4.0, 180, ""), "bearer": (14.2, 5.0, 180, ""),
                                                         "sentry": (2.0, 3.0, 0, "")}, (0, 0, ""), (3.0, 4.0, .4), ["M_geba_garrison"]),
        "M_geba_village, yard after the fight": ("G_standing_stone", 60, {"jonathan": (1.6, 1.4, 200, "")}, (0, 0, ""), (0, 0, .7), []),
        "M_saul_camp_michmash + M_saul_camp_rings, north rim": ("A_saul_at_rim", 300, {"saul": "A_saul_at_rim", "runner": "A_runner_kneeling"},
                                                                 (0, 0, ""), (.5, .45, 1.3), ["M_saul_camp_michmash", "M_saul_camp_rings"]),  # detail: the horn into his hand
        "M_geba_village, post wall facing road, stone upright": ("G_standing_stone", 30, {"jonathan": (13.0, 4.0, 180, ""),
                                                                 "bearer": (14.2, 5.0, 180, "")}, (0, 0, ""), (0, 0, .9), ["M_geba_garrison"]),
        "pass floor at x 250, crossing under Seneh": ("C_jonathan", 0, {"jonathan": (0, 0, 180, ""), "bearer": (-2.0, 1.2, 180, ""),
                                                      "saul": (3.0, .5, 180, "")}, (0, 0, ""), (0, 0, 1.0), []),
        "R_bethhoron_column, spur crest": ((-300.0, 11966.0), 90, {}, (0, 0, ""), (0, 0, 1.2), ["R_bethhoron_column"]),
        "M_caves and south wall, Benjamin refuge inserts": ("M_cave2", 270, {}, (5, 2.5, "avg"), (0, -1.0, 1.0), []),
        "M_saul_camp_empty + M_saul_camp_rings": ("E_officer", 120, {"officer": "E_officer"}, (0, 0, ""), (-.9, .4, .6, "anchor"),
                                                  ["M_saul_camp_empty", "M_saul_camp_rings"]),
        "M_geba_post_taken, doorway looking north": ("T_stone_fallen", 90, {"saul": (3.0, -2.0, 270, ""), "scout": (3.0, -4.5, 90, "")},
                                                     (0, 0, ""), (250.0, -2500.0, 40.0), ["M_geba_post_taken"]),  # detail: smoke beyond a fold on the Ophrah road, north (13:17)
        "M_geba_post_taken, supper groups to gate": ("T_stone_fallen", 60, {"jonathan": (6.0, 4.0, 200, "sit"), "saul": (8.0, 3.0, 200, "")},
                                                     (0, 0, ""), (6.5, 4.6, .5), ["M_geba_post_taken"]),
        "M_philistine_camp, southern edge": ("K_tent27", 90, {"officer": (0, 8.0, 90, ""), "pscout": (1.5, 9.5, 270, "")},
                                             (0, 0, ""), (0, 6.0, 1.0), ["M_philistine_camp"]),
        "south rim to M_philistine_camp and M_outpost": ("P1_across_the_gorge_to_michmash", 90, {"jonathan": (0, 0, 270, "")},
                                                         (0, 0, ""), (0, -40.0, 1.0), ["M_philistine_camp", "M_outpost"]),
        "M_outpost, lip of Bozez": ("O_philistine0", 270, {}, (0, 0, ""), (0, 0, .1, "anchor"), ["M_outpost"]),  # on the crag top, not the slope below
        "south rim, pair of rocks at Jonathan\u2019s feet": ("P1_across_the_gorge_to_michmash", 90, {"jonathan": (0, 0, 270, ""),
                                                             "bearer": (1.4, .8, 270, "")}, (0, 0, ""), (.4, -.6, .1), []),
    },
    "gibeah_hill_of_god": {
        "hilltop threshing floor, west kerb": ((-35.0, -20.0), 120, {"saul": (-5.0, 0, 0, ""), "jonathan": (-3.5, 2.0, 0, ""),
                                               "bearer": (-3.0, 3.0, 0, ""), "elder": (4.0, -1.0, 180, ""), "farmer": (2.0, 2.5, 200, "")},
                                               (24, 5.5, "avg"), (-5.2, .4, .9), []),
        "south approach and crest above the fires": ((20.0, 78.0), 270, {"jonathan": (0, 0, 90, ""), "bearer": (1.2, -.6, 90, ""),
                                                     "farmer": (3.0, 6.0, 270, "")}, (30, 26.0, "avg"), (0, 25.0, 0), []),
        "Kish roof, parapet toward floor": ((29.6, 15.05), 250, {"ahinoam": (.6, 0, 270, "z2.9")}, (0, 0, ""), (0, 0, 3.4), []),
        "lane and threshold looking into Kish\u2019s yard": ((18.75, 27.2), 90, {"saul": (0, -.6, 90, ""), "kish": (0, 1.6, -90, "")},
                                                           (0, 0, ""), (0, .5, 1.0), []),
    },
    "ep03_new_sets": {
        "G_gilgal_farewell, altar toward west road": (ALT, 180, {"saul": (-1.6, 0, 0, ""), "samuel": (-9.0, 6.0, 0, "")}, (0, 0, ""), (0, 0, 1.0), []),
        "G_gilgal_farewell, ring to west approach, full camp": ((-20.0, 10000.0), 0, {"elder": (0, 0, 180, ""), "saul": (-3.0, 2.0, 180, "")},
                                                                (30, 22.0, "avg"), (0, .7, 1.0), []),  # detail: beside the elder, his cord
        "west path between palms, watch rock": ((-150.0, 10005.0), 30, {"jonathan": (0, 0, 180, "")}, (8, 6.0, "avg"), (3.0, 3.0, .4), []),
        "camp boundary, count file and spent fires": ((-60.0, 9985.0), 120, {"elder": (0, 0, 0, "sit"), "jonathan": (2.0, 1.0, 180, "")},
                                                      (10, 8.0, "avg"), (.5, .3, .6), []),
        "G_gilgal_farewell, flat stone at Saul\u2019s side": ((-4.0, 10003.0), 60, {"saul": (0, 0, 0, "sit"), "jonathan": (1.5, 1.2, 180, "")},
                                                               (6, 6.0, "avg"), (.8, .3, .45), []),
        "west entry to ring, thinning town groups": ((-12.0, 10000.0), 0, {"saul": (0, 0, 180, ""), "farmer": (-4.0, 1.5, 0, ""),
                                                     "straggler": (-10.0, 3.0, 0, "")}, (20, 14.0, "avg"), (-4.0, 2.2, .9), []),  # detail: the farmer's hands
        "watch rock looking west, same path as G2": (WROCK, 0, {"jonathan": (0, 0, 180, "rise"), "saul": (1.5, .5, 180, "")},
                                                     (0, 0, ""), (0, 0, 1.4), []),
        "palm path to ring, farmer\u2019s file": ((-120.0, 10000.0), 90, {"saul": (0, 0, 180, ""), "farmer": (-3.0, 0, 0, "")},
                                                    (10, 8.0, "avg"), (-3.0, .2, 1.0), []),
        "adjacent flat stones, altar beyond": ((8.0, 9996.0), 200, {"saul": (0, 0, 0, "sit"), "elder": (1.2, .5, 180, "sit")},
                                               (0, 0, ""), (.6, .25, .5), []),
        "edge of camp, watch rock and western road": ((-140.0, 10010.0), 30, {"elder": (0, 0, 180, ""), "jonathan": (2.0, 1.0, 180, "")},
                                                      (6, 8.0, "avg"), (0, 0, 1.0), []),
        "G_gilgal_farewell, altar from Saul\u2019s side": (ALT, 180, {"saul": (-3.0, 0, 0, ""), "jonathan": (-4.5, 1.2, 0, "")},
                                                            (0, 0, ""), (0, 0, 1.1), []),
        "altar reverse, present grade": (ALT, 0, {"saul": (-1.6, 0, 0, ""), "samuel": (-6.0, 4.0, -30, ""), "jonathan": (-5.0, -2.0, 0, "")},
                                         (8, 9.0, "avg"), (0, 0, 1.1), []),
        "G_gilgal_farewell, last file and counting stone": ((-30.0, 10002.0), 60, {"elder": (0, 0, 180, "sit"), "saul": (2.0, -1.5, 180, "")},
                                                            (8, 5.0, "avg"), (.6, .2, .5), []),
        "F_ford_chain, west bank toward east landing": ((-14.0, 5000.0), 180, {}, (0, 0, ""), (0, 0, 1.0), ["F_ford_chain"]),
        "western ascent from Gilgal, switchback": ((0.0, 25000.0), 90, {"saul": (0, 0, 180, ""), "jonathan": (1.5, .8, 180, ""),
                                                   "elder": (-3.0, 0, 180, "")}, (20, 40.0, "avg"), (.75, .4, 1.1), []),  # detail: the skin passed between the two walking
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
    use(collection("EP04_props"))
    cyl("EP04_threshing_floor", -35.0, -20.0, -.05, .08, 6.0, "earth", segs=32)   # the hilltop floor above the houses
    for k in range(22):
        a = 2 * math.pi * k / 22
        sphere(f"EP04_kerb{k}", -35.0 + 6.2 * math.cos(a), -20.0 + 6.2 * math.sin(a), .1, .3, "fieldstone")
if BASE == "ep03_new_sets":
    use(collection("EP04_props"))
    box("EP04_watch_rock", WROCK[0] - 1.2, WROCK[0] + 1.2, WROCK[1] - 1.0, WROCK[1] + 1.0, -.2, 1.2, "bedrock")
    box("EP04_flat_stone_saul", -3.4, -2.8, 10003.0, 10003.6, 0, .4, "limestone")
    box("EP04_flat_stones", 8.3, 9.2, 9995.8, 9996.6, 0, .4, "limestone")
    box("EP04_counting_stone", -29.6, -29.0, 10002.0, 10002.5, 0, .4, "limestone")
    for k, (x, y) in enumerate([(-58.0, 9984.0), (-63.0, 9988.0), (-56.0, 9990.0)]):   # spent fires at the boundary
        cyl(f"EP04_spent_fire{k}", x, y, 0, .06, .5, "charred")
    # the ascent from Gilgal (no set yet): white marl slopes rising west, a switchback track
    heightfield("Ascent_ground", -260, 200, 24760, 25240, 92, 96, lambda x, y: max(0.0, -x) * .28 + 1.5 * math.sin(y / 40), "chalkpath")
    for j in range(40):
        t = j / 39
        x = 150 - 380 * t
        y = 25000 + 30 * math.sin(t * 6 * math.pi)
        cyl(f"Ascent_track_{j}", x, y, max(0.0, -x) * .28 + 1.5 * math.sin(y / 40) - .15, .2, 2.0, "dry", segs=8)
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
anchor_z = {st: at_obj(s[0])[2] for st, s in STATIONS.items() if isinstance(s[0], str)}
anchors = {st: (at_obj(s[0])[:2] if isinstance(s[0], str) else s[0]) for st, s in STATIONS.items()}
cams = collection("EP04_CAMERAS")
placed = {}   # (station, role) -> (sheet head point, names to ignore)
for st, (_, bearing, roles, extras, detail, show) in STATIONS.items():
    col = collection("EP04_" + slug(st), hide=False)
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
        if st.startswith("south approach") and k % 3 == 0:   # the thousand round low fires
            cyl(f"Q_{slug(st)}_fire{k}_flame", x + 1.2, y, ground(x + 1.2, y), .3, .35, "glow")
use(cams)
SHOWN = sorted({c for s in STATIONS.values() for c in s[5]})


def show_only(st):
    for st2 in STATIONS:
        c = bpy.data.collections["EP04_" + slug(st2)]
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
            gz = anchor_z[st] if detail[3:] == ("anchor",) else ground(gx, gy)
            tgt, ignore = (gx, gy, gz + detail[2]), ()
        d = DIST.get(fr, 3.2) * lens / 50
        eh = .6 if fr in ("WS", "EWS") else 0
        best = None
        for off in (0, 25, -25, 50, -50, 80, -80, 115, -115, 150, 180):
            a = math.radians(bearing + (i % 3 - 1) * 8 + off)
            ex, ey = tgt[0] + d * math.cos(a), tgt[1] + d * math.sin(a)
            ez = max(tgt[2] + eh + (2.0 if fr == "EWS" else 0), ground(ex, ey) + 1.2)
            if fr in ("ECU", "CU") and not chars:
                ez = tgt[2] + min(d, 1.0)   # inserts stay under roofs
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
    c = bpy.data.collections["EP04_" + slug(st2)]
    c.hide_viewport = c.hide_render = True
out = os.path.join(HERE, BASE + "_ep04.blend")
workbench(sc)
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
print("saved:", out)

if "--previews" in args:  # one frame per station: its first shot
    prev = os.path.join(HERE, "..", "previews")
    for st, rs in shots.items():
        show_only(st)
        sc.camera = bpy.data.objects[rs[0]["shot_id"]]
        sc.render.filepath = os.path.join(prev, f"ep04cov_{rs[0]['shot_id']}_{slug(st)}.jpg")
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
            r["notes"] += (f" CAMERA 2026-12-20 (Q-407): {BASE}_ep04.blend, camera {r['shot_id']}, show EP04_{slug(st)}"
                           + (" + " + " + ".join(extra) if extra else "") + ("" if ok else "; check failed, hand-place before the still"))
    o = io.StringIO(); w = csv.DictWriter(o, fieldnames=fields, lineterminator="\r\n" if "\r\n" in raw else "\n")
    w.writeheader(); w.writerows(rows2); open(CSV, "w", encoding="utf-8", newline="").write(o.getvalue())
    print("csv: filled", len(done))
