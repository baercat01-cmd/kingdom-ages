"""Q-307: cameras for every Ep 3 shot that still needs one (seasons/season-1/ep03-shots.csv, "camera to build: <station>").

Run once per base set (each writes <base>_ep03.blend next to this script and never touches the base):
  blender -b --factory-startup --python blender/sets/ep03_coverage.py -- gibeah_hill_of_god [--previews] [--write-csv]
  ... -- gilead_jabesh_hook
  ... -- ep03_new_sets
For each station below: stand-ins for the roles in its shots (a staging collection EP03_<station>), then one camera per
shot, named by its shot id. The camera aims at the shot's first listed character (or the station's detail point for
inserts) at the distance its framing and lens imply, and walks round the subject until the head is in frame with
nothing in the way. Every shot prints a CHECK line. --write-csv fills blender_camera and adds a BLENDER note.
ponytail: one camera per shot, placed by rule, is a layout pass for the stills, not hand-composed coverage; shots
whose check fails or that read badly get a hand-placed camera later.
"""
import csv, io, math, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _common import *  # noqa: F401,F403
import _common as C
from _derive import open_base
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c

args = sys.argv[sys.argv.index("--") + 1:]
BASE = args[0]
ROOTS = {"gibeah_hill_of_god": "GIBEAH_root", "gilead_jabesh_hook": "GILEAD_root", "ep03_new_sets": "EP03_root"}
sc = open_base(BASE + ".blend", ROOTS[BASE], hide=[c.name for c in bpy.data.collections if c.name.startswith(("EP02_", "V_", "J_", "B_", "F_", "G_", "T_", "CAMERAS", "EP02_CAMERAS", "SCALE_"))
                                                    and c.name not in ("EP02_hill",)], drop_suns=False)
CSV = os.path.join(HERE, "..", "..", "seasons", "season-1", "ep03-shots.csv")
C.PALETTE.update(nahash=(0.70, 0.55, 0.25), ammon=(0.45, 0.30, 0.22), gad=(0.50, 0.45, 0.38), jonathan=(0.95, 0.55, 0.15),
                 uncle=(0.55, 0.35, 0.65), ahinoam=(0.80, 0.45, 0.60), ox=(0.45, 0.36, 0.28), grass=(0.47, 0.46, 0.30))
for k, v in C.PALETTE.items():
    if k not in C.MATS:
        mat(k)

H = {"saul": 1.98, "samuel": 1.65, "kish": 1.68, "uncle": 1.68, "jonathan": 1.72, "ahinoam": 1.58, "nahash": 1.75,
     "elder": 1.64, "messenger": 1.68, "runner": 1.66, "gad": 1.70, "captain": 1.74, "oldman": 1.62, "big": 1.80,
     "wall": 1.68, "joel": 1.70, "abiah": 1.66, "x": 1.65}
ROLE_OF = {"person/saul": "saul", "person/samuel": "samuel", "person/kish": "kish", "person/saul-uncle": "uncle",
           "person/jonathan-son-of-saul": "jonathan", "person/ahinoam-wife-of-saul": "ahinoam", "person/nahash": "nahash",
           "crowd/elder-of-jabesh": "elder", "crowd/messenger-of-jabesh": "messenger", "crowd/son-of-the-elder": "runner",
           "crowd/man-of-gad": "gad", "crowd/nahash-captain": "captain", "crowd/old-man-of-ephraim": "oldman",
           "crowd/man-of-israel": "big", "crowd/man-at-the-wall": "wall", "person/joel-son-of-samuel": "joel",
           "person/abiah-son-of-samuel": "abiah"}
COL = {"saul": "saul", "samuel": "samuel", "kish": "kish", "uncle": "uncle", "jonathan": "jonathan", "ahinoam": "ahinoam",
       "nahash": "nahash", "captain": "ammon", "gad": "gad"}

# ---------------------------------------------------------------- stations: anchor (sheet x, y), the side cameras favour
# (sheet degrees from the subject toward the camera), roles {role: (dx, dy, facing, pose)}, extras (count, radius, colour),
# detail point for inserts (dx, dy, z above ground), base collections to show. pose: "" stand, "sit", "top" (on a wall top z 5),
# "low" (in the water, half sunk)
GJ = (35.0, 39.0)   # Jabesh gate (gilead_jabesh_hook.py, sheet angle 60 on the 70 x 45 oval)
OUT = (math.cos(math.radians(60)), math.sin(math.radians(60)))
def jg(d, side=0.0):  # a point d m out from Jabesh's gate along the path, side m across it
    return (GJ[0] + d * OUT[0] - side * OUT[1], GJ[1] + d * OUT[1] + side * OUT[0])


STATIONS = {
    "gibeah_hill_of_god": {
        "lane at the gate": ((15.0, 27.6), 100, {"saul": (-3.5, 0, 0, ""), "messenger": (8.5, .6, 180, "sit"), "runner": (9.3, .3, 180, "sit"),
                             "uncle": (6.5, -.2, 180, ""), "kish": (4.0, -1.0, 180, ""), "ahinoam": (3.0, -1.3, 180, ""), "jonathan": (2.4, -1.8, 180, "")},
                             (10, 3.0, "avg"), (-3.3, .25, 1.0), []),  # detail: Saul's hand on the goad
        "threshold above elbow line": ((18.75, 27.2), 90, {"saul": (0, -.6, 90, ""), "messenger": (-.8, 1.6, -90, ""), "runner": (.3, 1.7, -90, ""),
                                       "jonathan": (1.3, 1.5, -90, "")}, (6, 1.5, "avg"), (0, 1.9, 1.55), []),  # detail: the young men's faces
        "outbound runners above shoulders": ((34.0, 22.0), 200, {"jonathan": (0, 0, -90, ""), "messenger": (.7, .2, -90, ""), "runner": (-2.5, -3.0, -90, "")},
                                             (4, 2.0, "avg"), (1.4, 1.4, 1.5), []),
        "basin at the gate": ((18.75, 26.9), 60, {"saul": (-.5, 0, 0, ""), "ahinoam": (.5, .2, 180, "")}, (0, 0, ""), (0, .1, .1), []),
    },
    "gilead_jabesh_hook": {
        "gate path": (jg(24), 150, {"nahash": (0, 0, 240, "sit"), "captain": (1.2, -.9, 240, ""), "elder": (-4.5, -6.5, 60, ""),
                     "gad": (-21.0, -12.0, 60, "top")}, (8, 4.0, "ammon"), (0, 0, 1.0), []),
        "rope station": ((-70.6, 0.0), 0, {"gad": (1.2, 0, 180, "top"), "messenger": (-2.2, .4, 0, ""), "elder": (1.6, 1.0, 180, "top"),
                         "runner": (-2.2, -.8, 0, "")}, (0, 0, ""), (-1.2, 0, 4.0), []),
        "open river path": ((-182.0, 40.0), 90, {"messenger": (0, 0, 180, ""), "runner": (1.2, .5, 180, "")}, (0, 0, ""), (0, 0, 1.0), []),
        "watch at the parapet": ((-65.8, -15.4), 20, {"gad": (0, 0, 180, "top"), "elder": (4.0, 1.5, 0, "sit")}, (12, 6.0, "gad"), (7.8, 1.8, .6), []),  # detail: the families asleep in the lanes inside
        "rope return": ((-70.6, 0.0), 20, {"gad": (1.2, 0, 180, "top"), "elder": (1.8, 1.2, 180, "top"), "messenger": (-2.0, 0, 0, ""),
                        "runner": (-2.2, .9, 0, "")}, (0, 0, ""), (-.3, 0, 5.6), []),  # detail z is above the ground below the wall (-0.3 here): just over the stones
        "sentry line": (jg(24), 150, {"nahash": (0, 0, 240, "sit"), "captain": (1.2, -.9, 240, ""), "elder": (-21.0, -12.0, 60, "top")},
                        (6, 4.0, "ammon"), (0, 0, 1.0), []),
        "wadi fork": ((-157.6, 101.8), 120, {"saul": (0, 0, 300, ""), "jonathan": (1.0, 1.5, 300, "")}, (10, 4.0, "avg"), (0, 0, 1.0), []),
        "tent mouth": ((326.0, 70.0), 180, {"captain": (3.8, 0, 180, "sit"), "saul": (-14.0, 3.0, 0, "")}, (6, 6.0, "ammon"), (0, 0, .5),
                       ["J_dawn_army"]),
        "bare eastern ridge": ((450.0, 120.0), 200, {}, (1, 3.0, "ammon"), (0, 0, 1.0), []),
        "relief at the gate": (jg(9), 150, {"saul": (0, 0, 240, ""), "jonathan": (-1.0, 1.4, 240, ""), "elder": (-3.6, -4.4, 60, ""),
                               "gad": (-5.0, -6.5, 60, "")}, (16, 5.0, "gad"), (-4.5, -5.5, .9), []),
        "crowd below the gate": ((5.0, 62.0), 120, {"samuel": (0, 0, 270, "sit"), "big": (-2.6, -.4, 0, ""), "wall": (-4.0, 1.6, 0, ""),
                                 "saul": (2.5, -2.0, 200, "")}, (24, 7.0, "avg"), (0, 0, .8), []),
    },
    "ep03_new_sets": {
        "westward crossing": ((0.0, 5000.0), 160, {"messenger": (3.0, 0, 180, "low"), "runner": (4.0, .5, 180, "low")}, (0, 0, ""), (0, 0, .5), []),
        "parallel landings": ((0.0, 5060.0), 200, {}, (8, 3.0, "avg"), (0, 0, .8), []),
        "waterline downstream": ((0.0, 5005.0), 150, {"big": (1.0, 0, 0, "low"), "jonathan": (13.0, .6, 180, "")}, (8, 4.0, "avg"), (2.0, 1.5, -.1), ["F_ford_chain"]),
        "floor above the kerb": ((0.0, 15000.0), 30, {"jonathan": (3.5, 3.0, 220, ""), "messenger": (4.4, 3.6, 220, ""), "oldman": (-2.4, -1.6, 30, "")},
                                 (8, 3.4, "avg"), (0, 0, .2), []),
        "muster slope": ((150.0, 20.0), 210, {"saul": (0, 0, 200, ""), "kish": (-12.0, 9.0, 340, "")}, (40, 14.0, "avg"), (-29.5, 20.3, 1.0), ["B_bezek_muster"]),
        "Samuel arrival": ((138.0, 30.0), 300, {"samuel": (0, 0, 20, ""), "saul": (2.2, -1.6, 200, "")}, (20, 9.0, "avg"), (0, 0, 1.0), []),
        "north approach": ((100.0, -255.0), 250, {"jonathan": (0, 0, 90, ""), "messenger": (.9, -.4, 90, ""), "oldman": (-.5, -4.0, 90, ""),
                           "saul": (2.0, 12.0, 270, "")}, (14, 5.0, "avg"), (0, 0, 1.0), []),
        "brow reverse": ((345.0, 0.0), 160, {"saul": (-1.0, 0, 0, ""), "messenger": (1.4, -.6, 180, ""), "samuel": (-2.4, -.9, 0, "")},
                         (0, 0, ""), (0, 0, 1.0), []),
        "offering ground": ((16.0, 9994.0), 200, {"saul": (-10.0, 6.0, 0, "sit"), "kish": (-12.0, 8.0, 0, "sit"), "samuel": (-6.5, 6.0, 180, ""),
                            "joel": (-22.0, -1.0, 0, "")}, (24, 9.0, "avg"), (0, 0, 1.1), []),
        "east rise and listeners": ((9.6, 10000.0), 180, {"samuel": (0, 0, 180, "rise"), "joel": (-15.6, -7.0, 0, ""), "abiah": (-15.4, -7.8, 0, ""),
                                    "wall": (-20.0, 5.0, 0, ""), "big": (-17.0, -3.0, 0, ""), "saul": (-13.6, 3.0, 0, "")}, (0, 0, ""), (0, 0, 2.3),
                                    ["G_gilgal_farewell"]),
        "listeners during history": ((-20.0, 10000.0), 0, {"joel": (4.0, -7.0, 0, ""), "abiah": (4.2, -7.8, 0, "")}, (0, 0, ""), (0, 0, 1.4),
                                     ["G_gilgal_farewell"]),
        "weather over the ring": ((0.0, 10000.0), 180, {}, (0, 0, ""), (-22.0, 0, 1.6), ["G_gilgal_farewell"]),  # the heads turning east
        "rain on the assembly": ((-15.0, 10000.0), 180, {"samuel": (24.6, 0, 180, "rise"), "big": (-2.0, -3.0, 0, "")}, (0, 0, ""), (0, 0, 1.2),
                                 ["G_gilgal_farewell"]),
        "ridge road": ((0.0, 20000.0), 250, {"jonathan": (0, 0, 270, ""), "messenger": (.8, .4, 270, "")}, (3, 4.0, "avg"), (0, 0, 1.0), []),
    },
}[BASE]

def slug(st):
    return re.sub(r"\W+", "_", st)


DIST = {"ECU": .55, "CU": 1.1, "MCU": 1.7, "MS": 3.2, "WS": 9.0, "EWS": 30.0}


def world(x, y, z):
    return C.ROOT.matrix_world @ Vector((x, -y, z))


def sheet(w):
    q = C.ROOT.matrix_world.inverted() @ w
    return (q.x, -q.y, q.z)


bpy.context.view_layer.update()
_dg = bpy.context.evaluated_depsgraph_get()


GROUNDISH = ("ground", "hill", "lane", "road", "courtyard", "village_top", "level", "floor", "path", "track", "street_seg", "water", "summit")


def ground(x, y):
    """The ground under (x, y): the first hit on a ground-like object, past roofs, walls and stand-ins."""
    a, left = world(x, y, 2000), 4000.0
    while left > 0:
        hit, loc, nrm, idx, o, mtx = sc.ray_cast(_dg, a, Vector((0, 0, -1)), distance=left)
        if not hit:
            return 0.0
        if any(g in o.name.lower() for g in GROUNDISH):
            return sheet(loc)[2]
        left -= (a - loc).length + .01; a = loc + Vector((0, 0, -.01))
    return 0.0


if BASE == "ep03_new_sets":  # the Ephraim ridge road (no set yet): a ridge with a track along its crest
    use(collection("EP03_ridge_ground"))
    heightfield("Ridge_ground", -120, 120, 19880, 20120, 60, 60, lambda x, y: -0.06 * abs(x) * (1 + .3 * math.sin(y / 30)), "grass")
    for j in range(30):
        cyl(f"Ridge_track_{j}", 0, 19880 + j * 8, -.2, .23, 1.4, "bedrock", segs=8)
    bpy.context.view_layer.update(); _dg = bpy.context.evaluated_depsgraph_get()

# ---------------------------------------------------------------- read the shots
rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
shots = {}
for r in rows:
    m = re.search(r"camera to build: (.*?) (?:MCU|MS|WS|EWS|CU|ECU) \d+mm", r["notes"])
    name = m.group(1) if m else ("ridge road" if "Ephraim ridge terrain, camera to build: ridge road" in r["notes"] else None)
    if name in STATIONS and not r["blender_camera"].strip():
        shots.setdefault(name, []).append(r)

# ---------------------------------------------------------------- stand-ins, then cameras
cams = collection("EP03_CAMERAS")
placed = {}   # (station, role) -> (sheet head point, root name)
for st, (anchor, bearing, roles, extras, detail, show) in STATIONS.items():
    col = collection("EP03_" + slug(st), hide=False)
    use(col)
    for role, (dx, dy, face, pose) in roles.items():
        x, y = anchor[0] + dx, anchor[1] + dy
        h = H.get(role, 1.65); z = ground(x, y)
        if pose == "top":
            z = 5.0
        elif pose == "rise":
            z = z + .8
        zr = z + (.52 * h - h if pose == "sit" else 0)
        nm = f"S_{slug(st)}_{role}"
        mannequin(nm, h, x, y, face, COL.get(role, "avg"), z=zr)
        placed[(st, role)] = ((x, y, zr + .93 * h), nm)
    if st == "lane at the gate":  # the yoke of oxen in front of Saul (11:5, 11:7)
        for k, dy in enumerate((-.45, .45)):
            ox, oy = anchor[0] - 1.6, anchor[1] + dy
            box(f"S_lane_ox{k}", ox - .9, ox + .9, oy - .28, oy + .28, ground(ox, oy) + .7, ground(ox, oy) + 1.4, "ox")
        box("S_lane_yoke", anchor[0] - 1.0, anchor[0] - .9, anchor[1] - .8, anchor[1] + .8, ground(*anchor) + 1.3, ground(*anchor) + 1.4, "wood")
    n, rad, colr = extras
    for k in range(n):
        a = 2 * math.pi * k / max(n, 1) + .4; rr = rad * (.6 + .4 * ((k * 7) % 5) / 4)
        x, y = anchor[0] + rr * math.cos(a), anchor[1] + rr * math.sin(a)
        mannequin(f"S_{slug(st)}_x{k:02d}", 1.6 + (k % 4) * .03, x, y, math.degrees(a) + 180, colr, z=ground(x, y))
use(cams)


def show_only(st):
    for st2 in STATIONS:
        c = bpy.data.collections["EP03_" + slug(st2)]
        c.hide_viewport = c.hide_render = st2 != st
    for c in bpy.data.collections:
        if c.name in sum((s[5] for s in STATIONS.values()), []):
            c.hide_viewport = c.hide_render = c.name not in STATIONS[st][5]
    bpy.context.view_layer.update()
    return bpy.context.evaluated_depsgraph_get()


def blocked(dg, a, b, ignore):
    d = b - a; n, left = d.normalized(), d.length - .15
    while left > 0:
        hit, loc, nrm, idx, o, mtx = sc.ray_cast(dg, a, n, distance=left)
        if not hit:
            return None
        if not any(o.name.startswith(i) for i in ignore):
            return o.name
        left -= (loc - a).length + .01; a = loc + n * .01
    return None


results = []
for st, rs in shots.items():
    anchor, bearing, roles, extras, detail, show = STATIONS[st]
    dg = show_only(st)
    for i, r in enumerate(rs):
        sid = r["shot_id"]
        fr = r["framing"].split()[0].upper() if r["framing"] else "MS"
        lens = float(re.match(r"\d+", r["lens_mm"]).group()) if re.match(r"\d+", r["lens_mm"] or "") else 50.0
        chars = [ROLE_OF[t] for t in r["characters"].split("|") if t in ROLE_OF and (st, ROLE_OF[t]) in placed]
        if chars:
            hp, nm = placed[(st, chars[0])]
            tz = hp[2] - (.25 if fr == "MS" else 0) - (.6 if fr in ("WS", "EWS") else 0)
            tgt, ignore = (hp[0], hp[1], tz), (nm, "G_" + chars[0], "B_" + chars[0])  # the base file's own figure of the same person
        else:
            gx, gy = anchor[0] + detail[0], anchor[1] + detail[1]
            tgt, ignore = (gx, gy, ground(gx, gy) + detail[2]), ()
        d = DIST.get(fr, 3.2) * lens / 50
        eh = .6 if fr in ("WS", "EWS") else 0
        best = None
        for off in (0, 25, -25, 50, -50, 80, -80, 115, -115, 150, 180):
            a = math.radians(bearing + (i % 3 - 1) * 8 + off)
            ex, ey = tgt[0] + d * math.cos(a), tgt[1] + d * math.sin(a)
            ez = max(tgt[2] + eh + (2.0 if fr == "EWS" else 0), ground(ex, ey) + 1.2)
            if fr in ("ECU", "CU") and not chars:
                ez = tgt[2] + d * 1.0
            camname = sid
            if camname in bpy.data.objects:
                bpy.data.objects.remove(bpy.data.objects[camname])
            cam = camera(camname, (ex, ey, ez), tgt, lens)
            bpy.context.view_layer.update()
            v = w2c(sc, cam, world(*tgt))
            blk = blocked(dg, cam.matrix_world.translation.copy(), world(*tgt), ignore + ("S_" + slug(st) + "_x",) if fr in ("WS", "EWS") else ignore)
            eye = cam.matrix_world.translation
            near = next((o.name for o in bpy.data.objects if o.type == "EMPTY" and o.name.startswith(("S_", "G_", "B_", "Tribe", "V_", "J_"))
                         and not o.name.endswith("_upper") and o.name not in ignore and (o.matrix_world.translation.xy - eye.xy).length < 1.0
                         and not o.hide_get() and any(not c.hide_render for c in o.users_collection)), None)
            blk = blk or (f"{near} in front of the lens" if near and fr not in ("ECU", "CU") else None)  # inserts are meant to be close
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
    c = bpy.data.collections["EP03_" + slug(st2)]
    c.hide_viewport = c.hide_render = True
out = os.path.join(HERE, BASE + "_ep03.blend")
workbench(sc)
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
print("saved:", out)

if "--previews" in args:  # one frame per station: its first shot
    prev = os.path.join(HERE, "..", "previews")
    for st, rs in shots.items():
        show_only(st)
        sc.camera = bpy.data.objects[rs[0]["shot_id"]]
        sc.render.filepath = os.path.join(prev, f"ep03cov_{rs[0]['shot_id']}_{slug(st)}.jpg")
        bpy.ops.render.render(write_still=True)

if "--write-csv" in args:
    raw = open(CSV, encoding="utf-8", newline="").read()
    rows2 = list(csv.DictReader(io.StringIO(raw))); fields = list(rows2[0].keys())
    done = {sid: st for sid, st, ok in results}
    for r in rows2:
        if r["shot_id"] in done:
            st = done[r["shot_id"]]
            r["blender_camera"] = r["shot_id"]
            r["notes"] += (f" CAMERA 2026-12-19 (Q-307): {BASE}_ep03.blend, camera {r['shot_id']}, show EP03_{slug(st)}"
                           + ("" if dict((s, ok) for s, _, ok in results)[r["shot_id"]] else "; check failed, hand-place before the still"))
    o = io.StringIO(); w = csv.DictWriter(o, fieldnames=fields, lineterminator="\r\n" if "\r\n" in raw else "\n")
    w.writeheader(); w.writerows(rows2); open(CSV, "w", encoding="utf-8", newline="").write(o.getvalue())
    print("csv: filled", len(done))
