"""Beersheba v11: Iron I dressing on top of v10_final. Adds nothing near the bench and moves nothing.

Review note: bible/sets/beersheba-open-place.md (why: Tel Beer-sheba Strata IX-VIII, pits and first houses).
Run (from the folder that holds v10_final):
  blender -b beersheba_hearing_v10_final.blend --python beersheba_hearing_v11.py -- [--previews]
Previews only, on the saved v11 (builds nothing, saves nothing):
  blender -b beersheba_hearing_v11.blend --python beersheba_hearing_v11.py -- --previews
Writes beersheba_hearing_v11.blend next to this script; refuses to overwrite. Plan coords as v6-v10: bench centre
(0, 0), +y toward the petitioners (Blender -Y). Workbench previews only (GPU rule).
"""
import bpy, math, os, sys
from pathlib import Path
from mathutils import Vector

here = Path(__file__).resolve()
stem = Path(bpy.data.filepath).stem
assert stem in ("beersheba_hearing_v10_final", "beersheba_hearing_v11"), "open v10_final (build) or v11 (previews)"
out = here.with_name("beersheba_hearing_v11.blend")
sc = bpy.context.scene


def previews():
    """Workbench stills of 01-005, 01-006 and an orthographic plan. Run after saving: changes are not kept.

    The scene's timeline markers bind a camera to each shot's first frame (01-005 at frame 1, 01-006 at 121, ...),
    and a render re-evaluates them, so a camera picked at frame 1 snaps back to 01-005. Each shot renders at its
    own marker frame; the plan renders with the marker bindings cleared.
    """
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 960, 540, 100
    sc.display.shading.color_type = "MATERIAL"
    sc.display.shading.show_shadows = True
    sc.render.image_settings.file_format = "JPEG"
    prev = here.parent.parent / "previews"
    prev.mkdir(exist_ok=True)
    frame = {m.camera.name: m.frame for m in sc.timeline_markers if m.camera}
    for name in ("01-005", "01-006"):
        cam = bpy.data.objects[name]
        sc.frame_set(frame.get(name, sc.frame_current))
        sc.camera = cam
        write(prev / f"beersheba_v11_{name}.jpg", cam)
    plan = bpy.data.objects.new("v11 plan", bpy.data.cameras.new("v11 plan"))
    sc.collection.objects.link(plan)
    plan.data.type = "ORTHO"; plan.data.ortho_scale = 90
    plan.location, plan.rotation_euler = (0, 0, 60), (0, 0, 0)  # straight down, north (+Y) up
    for m in sc.timeline_markers:
        m.camera = None
    sc.frame_set(1)
    sc.camera = plan
    write(prev / "beersheba_v11_v11_plan.jpg", plan)


def write(path, cam):
    sc.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    assert sc.camera == cam, f"render used {sc.camera.name}, not {cam.name}"
    print("preview:", path)


if stem == "beersheba_hearing_v11":
    assert "--previews" in sys.argv, "v11 is already built; only --previews runs on it"
    previews()
    raise SystemExit
assert not out.exists(), "version the study before rebuilding"
coll = bpy.data.collections.new("v11 • Iron I dressing (Strata IX-VIII)")
sc.collection.children.link(coll)
COLS = {"pit": (0.30, 0.25, 0.19), "silo": (0.46, 0.43, 0.38), "lid": (0.62, 0.58, 0.50),
        "leaf": (0.33, 0.38, 0.22), "trunk": (0.30, 0.20, 0.12), "fold": (0.46, 0.43, 0.38), "ash": (0.35, 0.33, 0.31)}
NEW = []


def mat(n):
    m = bpy.data.materials.get("v11_" + n) or bpy.data.materials.new("v11_" + n)
    m.diffuse_color = (*COLS[n], 1)
    return m


def cyl(name, x, y, z0, h, r, m, r_top=None, segs=24):
    bpy.ops.mesh.primitive_cone_add(vertices=segs, radius1=r, radius2=r if r_top is None else r_top, depth=h,
                                    location=(x, -y, z0 + h / 2))
    ob = bpy.context.active_object
    ob.name = name
    for c in ob.users_collection:
        c.objects.unlink(ob)
    coll.objects.link(ob)
    ob.data.materials.append(mat(m))
    NEW.append(ob)
    return ob


def blob(name, x, y, z, r, m, sz=1.0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=r, location=(x, -y, z))
    ob = bpy.context.active_object
    ob.name = name; ob.scale.z = sz
    for c in ob.users_collection:
        c.objects.unlink(ob)
    coll.objects.link(ob)
    ob.data.materials.append(mat(m))
    NEW.append(ob)
    return ob


# Stratum IX-VIII: big pits (granaries and pit dwellings, some floored over in VIII), 6-8 m across [PLAUS: Herzog]
for i, (x, y, r) in enumerate([(-15, -11, 3.5), (15, -13, 3.0), (-22, 10, 4.0)]):
    cyl(f"Pit{i} hollow", x, y, -0.25, 0.26, r, "pit", segs=32)
    for k in range(14):  # rough rim of earth and stones
        a = 2 * math.pi * k / 14
        blob(f"Pit{i} rim{k}", x + (r + .25) * math.cos(a), y + (r + .25) * math.sin(a), 0, .45, "silo", .35)
# small stone-lined silos with lids
for i, (x, y) in enumerate([(-11, -4), (-12.2, -6.6), (11, -8), (12.6, -9.8), (-9.5, 12.5)]):
    cyl(f"Silo{i} lining", x, y, 0, .12, .8, "silo")
    cyl(f"Silo{i} lid", x, y, .12, .08, .55, "lid")
# ash patch from an outdoor hearth by the west house
cyl("Ash patch", -10.5, -1.5, 0, .02, 1.2, "ash")
# a dry-stone fold for the petitioners' animals, at the edge of the open place
for k in range(28):
    a = 2 * math.pi * k / 28
    if 0.2 < a < 0.65:
        continue  # the gap
    blob(f"Fold stone{k}", 20 + 6 * math.cos(a), -24 + 6 * math.sin(a), .3, .5, "fold", .9)
# tamarisks (Abraham planted one at Beersheba, Gen 21:33) along the wadi side, far behind the bench
for i, (x, y, s) in enumerate([(-40, -14, 1.0), (30, -36, 1.3), (39, -26, 1.1)]):
    cyl(f"Tamarisk{i} trunk", x, y, 0, 2.0 * s, .15 * s, "trunk")
    blob(f"Tamarisk{i} crown", x, y, 3.0 * s, 2.3 * s, "leaf", .7)

# ---------------------------------------------------------------- checks: nothing new near the action or in front of a face
def check(label, ok, detail):
    print(f"CHECK {'PASS' if ok else 'FAIL'}: {label}: {detail}")
    assert ok, label


near = min(math.hypot(o.location.x, o.location.y) for o in NEW)
check("Dressing keeps clear of the bench and petitioners", near >= 9.5, f"nearest new object {near:.1f} m from the bench centre")
heads = [o for o in bpy.data.objects if o.type == "MESH" and (o.name.endswith("_head") or o.name.endswith(" head"))]
cams = [o for o in bpy.data.objects if o.type == "CAMERA" and o.name.startswith("01-")]
newnames = {o.name for o in NEW}
blocked = 0
for f in (1, 300, 450, 700, 900, 1150, 1300, sc.frame_end):
    sc.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    for cam in cams:
        for h in heads:
            a = cam.matrix_world.translation
            b = h.matrix_world @ (sum((Vector(v) for v in h.bound_box), Vector()) / 8)
            d = b - a
            hit, loc, n, i, ob, m = sc.ray_cast(dg, a, d.normalized(), distance=d.length)
            blocked += bool(hit and ob.name in newnames)
check("No new object between any 01- camera and any head", blocked == 0,
      f"{len(cams)} cameras x {len(heads)} heads x 8 frames, {blocked} blocked by v11 objects")
sc.frame_set(1)
sc.name = "Beersheba • v11 • Iron I dressing"
bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True)
print("saved:", out)

if "--previews" in sys.argv:
    previews()
