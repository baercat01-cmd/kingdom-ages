"""Beersheba v13: daily life on the v12 village (Cody, 2026-12-20: "there are like no animals in there. Where are all the
tools? ... the sheep, the donkeys ... It needs to be a scene in the daily life.").

Midday on a hearing day in the barley harvest (late spring). Adds animals, work and tools; moves nothing in v12 or v11.
Plan of record: bible/sets/beersheba-open-place.md §7 ("Daily life, v13"). No chickens (not attested in Iron I Judah).
  blender -b blender/sets/beersheba_village_v12.blend --python blender/sets/beersheba_village_v13.py -- --previews
"""
import bpy, math, random, re, sys
from pathlib import Path
from mathutils import Vector

here = Path(__file__).resolve()
sys.path.insert(0, str(here.parent)); sys.dont_write_bytecode = True
import _common as c

assert Path(bpy.data.filepath).stem == "beersheba_village_v12", "open beersheba_village_v12.blend"
out = here.with_name("beersheba_village_v13.blend")
assert not out.exists(), "version the study before rebuilding"
sc = bpy.context.scene
rnd = random.Random(13)
c.PALETTE.update({"wool": (0.78, 0.73, 0.62), "goat": (0.13, 0.11, 0.09), "donkey": (0.46, 0.43, 0.40),
                  "ox": (0.36, 0.24, 0.15), "dog": (0.62, 0.50, 0.32), "jar": (0.70, 0.52, 0.36),
                  "basket": (0.62, 0.52, 0.32), "sheaf": (0.80, 0.70, 0.42), "grain": (0.76, 0.66, 0.42)})
COLL = c.collection("v13 • daily life (animals, work, tools)")
c.use(COLL)
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()


def z_at(x, n):
    hit, loc, *_ = sc.ray_cast(dg, Vector((x, n, 600)), Vector((0, 0, -1)))
    return loc.z if hit else 0.0


def frame(x, n, head_deg, name):
    e = bpy.data.objects.new(name, None); COLL.objects.link(e)
    e.location = (x, n, z_at(x, n)); e.rotation_euler = (0, 0, math.radians(head_deg))
    c.ROOT = e; return e


def done():
    c.ROOT = None


# ------------------------------------------------------------------ animals: simple silhouettes, the AI pass dresses them
def beast(kind, x, n, head, tag):
    L, W, Hb, leg, col = {"sheep": (1.0, .42, .45, .42, "wool"), "goat": (.95, .32, .38, .50, "goat"),
                         "donkey": (1.3, .38, .50, .72, "donkey"), "ox": (2.0, .70, .80, .95, "ox"),
                         "dog": (.75, .22, .28, .42, "dog")}[kind]
    k = rnd.uniform(.85, 1.1)
    frame(x, n, head, tag)
    c.sphere(f"{tag} body", 0, 0, (leg + Hb / 2) * k, .5 * k, col, scale=(L, W, Hb))
    graze = kind in ("sheep", "goat") and rnd.random() < .6
    hz = (leg + (.05 if graze else Hb)) * k
    c.sphere(f"{tag} head", .55 * L * k, 0, hz, .16 * k * (1.4 if kind in ("ox", "donkey") else 1), col, scale=(1.4, .8, .9))
    for sx in (-1, 1):
        for sy in (-1, 1):
            c.cyl(f"{tag} leg", sx * .32 * L * k, sy * .3 * W * k, 0, leg * k, .035 * k * (2 if kind == "ox" else 1), col, segs=6)
    if kind == "donkey":
        c.box(f"{tag} ears", .62 * L * k, .66 * L * k, -.05, .05, hz + .1, hz + .35, col)
    done()


def herd(kind_mix, cx, cn, r, count, head, tag, spread_head=40):
    for i in range(count):
        a, d = rnd.uniform(0, 2 * math.pi), r * math.sqrt(rnd.random())
        kind = rnd.choices(list(kind_mix), weights=list(kind_mix.values()))[0]
        beast(kind, cx + d * math.cos(a), cn + d * math.sin(a), head + rnd.uniform(-spread_head, spread_head), f"{tag} {i} {kind}")


def person(tag, x, n, face, bow=0.0, H=1.65):
    frame(x, n, 0, f"{tag} spot"); c.mannequin(tag, H * rnd.uniform(.9, 1.05), 0, 0, face, "avg", bow_deg=bow); done()


# ------------------------------------------------------------------ props: tools of the yard and the harvest
def jars(tag, x, n, k=3):
    frame(x, n, rnd.uniform(0, 360), tag)
    for i in range(k):
        c.cyl(f"{tag} {i}", .55 * i, rnd.uniform(-.2, .2), 0, rnd.uniform(.6, .9), .22, "jar", r_top=.12, segs=10)
    done()


def quern(tag, x, n, face):
    frame(x, n, face, tag); c.box(f"{tag} stone", -.35, .35, -.18, .18, 0, .14, "fieldstone"); done()
    person(f"{tag} woman", x - .6 * math.cos(math.radians(face)), n - .6 * math.sin(math.radians(face)), face, bow=55, H=1.55)


def loom(tag, x, n, face):
    frame(x, n, face, tag)
    for s in (-1, 1):
        c.cyl(f"{tag} post", 0, s * .7, 0, 2.0, .04, "wood", segs=6, rot=(0, 10, 0))
    c.box(f"{tag} cloth", -.05, .05, -.65, .65, .6, 1.8, "wattle")
    done()


def basket(tag, x, n):
    frame(x, n, 0, tag); c.cyl(tag, 0, 0, 0, .35, .3, "basket", r_top=.36, segs=10); done()


def sheaves(tag, x, n, k=8):
    frame(x, n, rnd.uniform(0, 360), tag)
    for i in range(k):
        c.cyl(f"{tag} {i}", (i % 4) * .5, (i // 4) * .5, 0, .9, .16, "sheaf", r_top=.2, segs=8, rot=(rnd.uniform(-8, 8), 0, 0))
    done()


def roof_drying(tag, x, n, z):
    e = bpy.data.objects.new(tag, None); COLL.objects.link(e); e.location = (x, n, z); c.ROOT = e
    c.box(tag, -1.0, 1.0, -.7, .7, 0, .03, "grain"); done()


# ------------------------------------------------------------------ where everything is (compass m from the bench)
# Family anchors copied from v12 CLUSTERS (yard sits 4-5 m in front of each group).
FAM = {"N": (-3, 46, 6), "NW": (-30, 31, -14), "W": (-45, -3, 22), "SW": (-20, -38, 30), "S": (6, -57, -8),
       "SE": (33, -43, -28), "SE2": (53, -27, -40), "E": (39, -9, -4), "NE": (50, 36, -18), "far S": (-6, -88, 12)}


def yard_pt(f, dx, dn):
    x, n, r = FAM[f]; ca, sa = math.cos(math.radians(r)), math.sin(math.radians(r))
    return x + dx * ca - dn * sa, n + dx * sa + dn * ca


# work in the yards: grinding grain, weaving, storage jars, baskets, a tethered donkey or two, kids and lambs kept home
for f, quern_on, loom_on, donkey_on in [("N", 1, 0, 1), ("NW", 1, 1, 0), ("W", 0, 0, 1), ("SW", 1, 0, 1), ("S", 1, 1, 1),
                                         ("SE", 0, 0, 1), ("SE2", 1, 0, 0), ("E", 1, 0, 1), ("NE", 0, 0, 1), ("far S", 1, 0, 0)]:
    r = FAM[f][2]
    jars(f"Jars {f}", *yard_pt(f, -1.5, -1.0))
    basket(f"Basket {f}", *yard_pt(f, 3.0, -3.5))
    if quern_on:
        quern(f"Quern {f}", *yard_pt(f, 1.0, -3.0), r - 90)
    if loom_on:
        loom(f"Loom {f}", *yard_pt(f, 6.0, -2.5), r - 90)
    if donkey_on:
        beast("donkey", *yard_pt(f, -4.5, -5.5), r + rnd.uniform(-30, 30), f"Donkey at {f}")
    herd({"sheep": 1, "goat": 1}, *yard_pt(f, 4.0, -4.5), 1.6, rnd.randint(1, 3), rnd.uniform(0, 360), f"Kids and lambs {f}", 180)
    if rnd.random() < .6:
        x, n = FAM[f][:2]; roof_drying(f"Grain drying on roof {f}", x, n, z_at(x, n) + 2.6)
person("Child with goats", -1, 30, 200, H=1.1); herd({"goat": 1}, 1, 28, 3, 5, 200, "Goats on the path", 60)
person("Woman with water jar", 4, -40, 90, H=1.6)
for i in range(3):
    beast("dog", *rnd.choice([(-8, 20), (24, -14), (-26, -26)]), rnd.uniform(0, 360), f"Village dog {i}")

# the petitioners' donkeys tethered at the old fold beside the open place (v11 fold, compass (20, 24))
herd({"donkey": 1}, 20, 24, 3.5, 5, 200, "Petitioners' donkeys", 90)
person("Boy minding the donkeys", 27.5, 18, 160, H=1.25)

# penned at home: ewes with young lambs, goats in milk, a ram
herd({"sheep": 3, "goat": 1}, -62, -22, 4.5, 22, 30, "Fold W penned", 180)
herd({"goat": 3, "sheep": 1}, 66, -44, 4.0, 12, 120, "Fold SE penned", 180)
herd({"sheep": 2, "goat": 1}, -22, -62, 3.5, 9, 0, "Fold S penned", 180)

# the flocks out on their bands at midday, each with a shepherd and a dog
herd({"sheep": 3, "goat": 2}, 205, 82, 22, 70, 20, "Main flock on the NE band", 50)
person("Shepherd NE", 192, 74, 20); beast("dog", 214, 70, 30, "Sheepdog NE")
herd({"sheep": 2, "goat": 2}, -112, -205, 18, 45, -110, "Flock on the south band", 50)
person("Shepherd S", -100, -196, -110); beast("dog", -120, -192, -120, "Sheepdog S")

# the wells in the wadi: goats and sheep at the troughs, women drawing, a donkey with water skins going up
herd({"goat": 2, "sheep": 1}, -4, -309, 5, 18, 80, "Watering at the troughs", 70)
person("Woman drawing at well 1", -6, -300.5, -90, bow=40); person("Woman drawing at well 0", -28, -294.6, -90, bow=40)
beast("donkey", -16, -250, 80, "Donkey with water skins"); person("Girl leading it", -15, -247, 80, H=1.35)

# threshing: oxen treading the sheaves in a circle (Deut 25:4; Hos 10:11), winnowing on the other floor, sheaf stacks
for i, (x, n) in enumerate([(-92, -16), (-98, 14)]):
    sheaves(f"Sheaf stack floor {i}", x + 6.5, n + 2, 12)
for k in range(2):
    a = math.radians(40 + 25 * k)
    beast("ox", -92 + 3.0 * math.cos(a), -16 + 3.0 * math.sin(a), math.degrees(a) + 90, f"Threshing ox {k}")
person("Driver on the threshing sledge", -92 + 3.0 * math.cos(math.radians(10)), -16 + 3.0 * math.sin(math.radians(10)), 100)
for k in range(3):
    person(f"Winnower {k}", -98 + 1.8 * k, 14 + rnd.uniform(-1, 1), 270, bow=15)

# the harvest in the barley strips south-east: reapers with sickles, binders, sheaves, gleaners, donkeys carrying in
for k in range(8):
    person(f"Reaper {k}", 160 + 4 * k + rnd.uniform(-1, 1), -95 + rnd.uniform(-3, 3), 0, bow=50)
for k in range(5):
    sheaves(f"Field sheaves {k}", 150 + 7 * k, -100 + rnd.uniform(-2, 2), 6)
for k in range(2):
    person(f"Gleaner {k}", 148 + 5 * k, -104, 90, bow=60, H=1.5)
for k, (x, n) in enumerate([(100, -55), (70, -40), (120, -62)]):
    beast("donkey", x, n, 160, f"Donkey with sheaves {k}"); sheaves(f"Load on donkey {k}", x - .3, n + .4, 2)
    person(f"Man leading donkey {k}", x - 1.5, n + .5, 160)

# Folds kept in working order (Cody, 2026-12-20: "not broken down at all ... up fairly high to keep goats in"): v12's fold()
# left open arcs (its gap argument was read as degrees of missing wall). Every fold is now a full ring of dry stone 1.4 m
# high with thorn brush piled along the top to about 2 m (goats climb and jump; brush keeps out jackals), and one woven
# hurdle gate 1.2 m wide, shut. [PLAUS: Num 32:16 "sheepfolds" built of stone; 1 Sam 24:3; traditional Levantine folds]
def fold_wall(tag, cx, cn, r, gate_deg):
    k = max(16, int(2 * math.pi * r / 0.9))
    step = 360 / k
    for i in range(k):
        a = i * step
        if abs((a - gate_deg + 180) % 360 - 180) < step * 0.7:
            gx, gn = cx + r * math.cos(math.radians(a)), cn + r * math.sin(math.radians(a))
            frame(gx, gn, a + 90, f"{tag} gate"); c.box(f"{tag} hurdle", -.6, .6, -.06, .06, 0, 1.5, "wattle"); done()
            continue
        x, n = cx + r * math.cos(math.radians(a)), cn + r * math.sin(math.radians(a))
        L = 2 * math.pi * r / k + .1
        frame(x, n, a + 90, f"{tag} wall {i}")
        c.box(f"{tag} stones {i}", -L / 2, L / 2, -.35, .35, 0, 1.4, "fieldstone")
        c.sphere(f"{tag} thorn {i}", 0, 0, 1.6, .45, "brush", scale=(L / .8, .9, .7))
        done()


for o in bpy.data.objects:  # retire the old open-arc stone rings (v11 and v12 folds) from render; the new walls replace them
    if re.fullmatch(r"Fold stone\d+|Fold (W|SE|NE|S) s\d+", o.name):
        o.hide_render = True; o.hide_viewport = True
for tag, cx, cn, r, gate in [("Fold old (v11)", 20, 24, 6, 250), ("Fold W", -62, -22, 6, 60), ("Fold SE", 66, -44, 5.5, 150),
                             ("Fold NE", 68, 22, 7, 30), ("Fold S", -22, -62, 5, 80)]:
    fold_wall(tag, cx, cn, r, gate)

# O15 establishing, re-framed (v12's was too far: the village a strip behind an empty field): a crane-height wide from
# the south-west, the threshing floors and the road north in the left third, the village filling the middle
est = bpy.data.objects["O15-establishing"]
e, t = Vector((-105, -115, 34)), Vector((-8, 2, 0))
est.location = e; est.rotation_euler = (t - e).to_track_quat("-Z", "Y").to_euler(); est.data.lens = 30

# ------------------------------------------------------------------ checks (same two as v11/v12)
bpy.context.view_layer.update()


def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}"); assert ok, label


near, who = min((min(math.hypot(*(o.matrix_world @ Vector(v)).xy) for v in o.bound_box), o.name)
                for o in COLL.all_objects if o.type == "MESH")
check("Life keeps clear of the bench", near >= 9.5, f"nearest new object {near:.1f} m ({who})")
heads = [o for o in bpy.data.objects if o.type == "MESH" and (o.name.endswith("_head") or o.name.endswith(" head"))
         and not any(cl.name.startswith(("v12", "v13")) for cl in o.users_collection)]  # the hearing cast only
cams = [o for o in bpy.data.objects if o.type == "CAMERA" and o.name.startswith("01-")]
newnames = {o.name for o in COLL.all_objects}
blocked = 0
for f in (1, 300, 450, 700, 900, 1150, 1300, sc.frame_end):
    sc.frame_set(f); dgf = bpy.context.evaluated_depsgraph_get()
    for cm in cams:
        for hd in heads:
            a = cm.matrix_world.translation
            b = hd.matrix_world @ (sum((Vector(v) for v in hd.bound_box), Vector()) / 8)
            d = b - a
            hit, loc, nn, i, ob, m = sc.ray_cast(dgf, a, d.normalized(), distance=d.length)
            blocked += bool(hit and ob.name in newnames)
check("No v13 object between any 01- camera and any head", blocked == 0, f"{len(cams)} cams x {len(heads)} heads x 8 frames")
n_an = sum(1 for o in COLL.objects if o.type == "EMPTY" and any(k in o.name for k in (" sheep", " goat", "onkey", " ox", "dog", "Ox")))
print(f"COUNT: {n_an} animals placed")
sc.frame_set(1)
sc.name = "Beersheba • v13 • the village on a working day"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True)
print("saved:", out)

if "--previews" in sys.argv:
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1600, 900, 100
    sh = sc.display.shading
    sh.light = "STUDIO"; sh.color_type = "MATERIAL"; sh.show_shadows = True; sh.show_cavity = True; sh.show_object_outline = False
    sc.render.image_settings.file_format = "JPEG"
    sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = 0.75
    for m in sc.timeline_markers:
        m.camera = None
    prev = here.parent.parent / "previews"
    for cm in bpy.data.collections["v12 • cameras"].objects:
        sc.camera = cm
        sc.render.filepath = str(prev / f"beersheba_v13_{cm.name}.jpg")
        bpy.ops.render.render(write_still=True)
        print("preview:", sc.render.filepath)
