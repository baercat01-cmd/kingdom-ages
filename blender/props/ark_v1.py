"""The Ark, covered for travel: the locked prop for every Episode 1 shot (E01-66, E01-34).

Ex 25:10   2.5 x 1.5 x 1.5 cubits; at 45 cm a cubit, 1.13 x 0.68 x 0.68 m.
Ex 25:12-15 four gold rings at its feet, two on each long side; gold-overlaid acacia poles stay in.
Ex 25:18-20 two cherubim at the ends of the cover, facing each other, wings spread upward over it.
Num 4:5-6  on the march: the veil over it, then skins, then a cloth wholly blue; then the poles.
So the camera never sees gold or cherubim: only the blue cloth, tented into a peak by the wings,
and the gold poles. Never uncovered, never glowing (E01-34).

blender -b -P blender/props/ark_v1.py  ->  blender/props/ark_v1.blend + blender/previews/ark_v1/*.jpg
"""
import bpy, bmesh, math, os
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
L, Wd, Hh = 1.13, 0.68, 0.68           # x = long axis, y = width, z = up
POLE_Y, POLE_Z, POLE_LEN = Wd / 2 + 0.07, 0.16, 2.9

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene


def mat(name, rgb, rough, metal=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    return m


BLUE = mat("tekhelet_wool", (0.035, 0.05, 0.16), 0.9)      # murex blue-violet, matte wool, sun-faded
GOLD = mat("gold_overlay_worn", (0.55, 0.40, 0.16), 0.45, 1.0)
GROUND = mat("riverbed", (0.30, 0.27, 0.23), 1.0)
FIG = mat("figure", (0.45, 0.42, 0.38), 0.9)


def obj(name, bm, m):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    o.data.materials.append(m)
    sc.collection.objects.link(o)
    return o


# The cloth drapes three hidden forms: the chest, and at each end a cherub (body facing the
# middle, two wings rising up and forward so the tips nearly meet over the centre, Ex 25:20).
def hull(name, pts):
    bm = bmesh.new()
    for p in pts:
        bm.verts.new(p)
    bmesh.ops.convex_hull(bm, input=bm.verts[:])
    return obj(name, bm, BLUE)


hx, hy = L / 2 + 0.03, Wd / 2 + 0.03
parts = [hull("chest", [(sx * (hx + 0.03), sy * (hy + 0.03), 0.04) for sx in (-1, 1) for sy in (-1, 1)]
               + [(sx * hx, sy * hy, Hh + 0.04) for sx in (-1, 1) for sy in (-1, 1)])]
for sx in (-1, 1):
    parts.append(hull("cherub", [(sx * x, y, Hh + z) for x in (0.52, 0.34) for y in (-0.12, 0.12) for z in (0.0, 0.30)]))
    for sy in (-1, 1):  # each wing: thin blade from shoulder up and in to its tip
        parts.append(hull("wing", [(sx * 0.46, sy * 0.06, Hh + 0.26), (sx * 0.40, sy * 0.30, Hh + 0.30),
                                   (sx * 0.0, sy * 0.22, Hh + 0.58), (sx * 0.0, sy * 0.04, Hh + 0.56),
                                   (sx * 0.44, sy * 0.10, Hh + 0.34)]))
bpy.ops.object.select_all(action="DESELECT")
for p in parts:
    p.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.join()
form = bpy.context.object
form.name = "Ark hidden form (chest + cherubim)"
form.modifiers.new("collide", "COLLISION")
form.collision.thickness_outer, form.collision.cloth_friction = 0.02, 80

# One woollen sheet dropped over the form and simulated, so it hangs and sags like cloth.
bpy.ops.mesh.primitive_grid_add(x_subdivisions=112, y_subdivisions=104, size=1, location=(0, 0, Hh + 0.75))
cloth = bpy.context.object
cloth.name = "Ark cloth"
cloth.scale = (3.25, 3.4, 1)
bpy.ops.object.transform_apply(scale=True)
cloth.data.materials.append(BLUE)
cs = cloth.modifiers.new("cloth", "CLOTH").settings
cs.quality, cs.mass, cs.tension_stiffness, cs.compression_stiffness, cs.bending_stiffness = 8, 0.4, 12, 12, 0.6
cloth.modifiers["cloth"].collision_settings.distance_min = 0.008
cloth.modifiers["cloth"].point_cache.frame_end = 120
for f in range(1, 121):
    sc.frame_set(f)
bpy.context.view_layer.objects.active = cloth
bpy.ops.object.modifier_apply(modifier="cloth")
sc.frame_set(1)
form.data.materials.clear(); form.data.materials.append(BLUE)  # reads as the under-layer where the sheet arches
sol = cloth.modifiers.new("thick", "SOLIDIFY")
sol.thickness = 0.006
sub = cloth.modifiers.new("sub", "SUBSURF")
sub.levels = sub.render_levels = 1
for poly in cloth.data.polygons:
    poly.use_smooth = True

# Poles and rings (rings near the feet, Ex 25:12).
for sy in (-1, 1):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.03, depth=POLE_LEN, location=(0, sy * POLE_Y, POLE_Z), rotation=(0, math.pi / 2, 0), vertices=20)
    p = bpy.context.object
    p.name = f"Ark pole {'N' if sy > 0 else 'S'}"
    p.data.materials.append(GOLD)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.05, minor_radius=0.012, location=(sx * 0.40, sy * POLE_Y, POLE_Z), rotation=(0, math.pi / 2, 0))
        bpy.context.object.data.materials.append(GOLD)

# Scale reference: ground and four bearers' places at the pole ends (preview only, hidden in the asset).
ref = bpy.data.collections.new("preview reference")
sc.collection.children.link(ref)
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, -0.95))
bpy.context.object.data.materials.append(GROUND)
for sx in (-1, 1):
    for sy in (-1, 1):
        x, y = sx * (POLE_LEN / 2 - 0.25), sy * (POLE_Y + 0.18)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.17, depth=1.55, location=(x, y, -0.95 + 0.78))
        bpy.context.object.data.materials.append(FIG)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, location=(x, y, -0.95 + 1.68))
        bpy.context.object.data.materials.append(FIG)
for o in list(bpy.context.scene.collection.objects):
    if o.name.startswith(("Plane", "Cylinder", "Sphere")):
        sc.collection.objects.unlink(o)
        ref.objects.link(o)
# Carried on shoulders: lift the Ark so poles sit at shoulder height (about 1.40 m above ground).
for o in sc.collection.objects:
    o.location.z += 1.40 - 0.95 - POLE_Z

# Light, world, cameras.
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(35), 0, math.radians(-40)))
bpy.context.object.data.energy = 4.0
w = bpy.data.worlds.new("sky")
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.62, 0.75, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.9
sc.world = w
views = {"side": (0, -6.5, 1.3), "three-quarter": (4.6, -4.6, 2.0), "end": (6.5, 0.0, 1.3), "high": (3.0, -3.5, 4.5)}
target = Vector((0, 0, 0.85))
sc.render.engine = "CYCLES"
sc.cycles.device, sc.cycles.samples, sc.cycles.use_denoising = "CPU", 48, True
sc.render.threads_mode, sc.render.threads = "FIXED", 6
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
sc.render.image_settings.file_format = "JPEG"
sc.view_settings.view_transform, sc.view_settings.exposure = "AgX", -0.6
out = os.path.join(ROOT, "blender", "previews", "ark_v1")
os.makedirs(out, exist_ok=True)
for name, eye in views.items():
    cd = bpy.data.cameras.new(name)
    cd.lens = 50
    c = bpy.data.objects.new(f"Ark cam {name}", cd)
    sc.collection.objects.link(c)
    c.location = eye
    c.rotation_euler = (target - Vector(eye)).to_track_quat("-Z", "Y").to_euler()
    sc.camera = c
    sc.render.filepath = os.path.join(out, f"ark_v1_{name}.jpg")
    bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, "blender", "props", "ark_v1.blend"))
