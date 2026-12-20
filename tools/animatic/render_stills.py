"""Animatic stills: render named cameras from a built set, CPU only (Cycles, 16 samples, denoised, 960x540).

  blender -b <set>.blend --python tools/animatic/render_stills.py -- <out_dir> CAM[:COLL+COLL] ...

COLL names are collections to show; every other collection named in any CAM spec is hidden for that shot.
Copies the flat palette colours into the materials, sets a pale sky, adds a plain sun when the set has no lights of its own (the light studies add their own; this is
blocking only). Missing cameras are reported and skipped. The .blend is not saved. Never touches the GPU.
"""
import bpy, math, os, sys

args = sys.argv[sys.argv.index("--") + 1:]
out, specs = args[0], [a.split(":") for a in args[1:]]
toggled = {c for s in specs if len(s) > 1 for c in s[1].split("+")}
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = 16
sc.cycles.use_denoising = True
sc.render.threads_mode = "FIXED"
sc.render.threads = 6
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 960, 540, 100
sc.render.image_settings.file_format = "JPEG"

# flat palette colours into the node materials (the sets set only diffuse_color), as _light_studies.py does
for m in bpy.data.materials:
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = m.diffuse_color
        bsdf.inputs["Roughness"].default_value = 0.9

if not any(o.type == "LIGHT" for o in sc.objects):
    sun = bpy.data.objects.new("anim_sun", bpy.data.lights.new("anim_sun", "SUN"))
    sun.data.energy = 2.5
    sun.rotation_euler = (math.radians(45), 0, math.radians(135))
    sc.collection.objects.link(sun)
# a pale day sky everywhere; the animatic tints night and dusk shots itself
w = sc.world or bpy.data.worlds.new("anim_world")
sc.world = w
w.use_nodes = True
nt = w.node_tree
bg = next((n for n in nt.nodes if n.type == "BACKGROUND"), None)
if not bg:
    bg = nt.nodes.new("ShaderNodeBackground")
    wo = next((n for n in nt.nodes if n.type == "OUTPUT_WORLD"), None) or nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(bg.outputs[0], wo.inputs[0])
bg.inputs[0].default_value = (0.55, 0.62, 0.72, 1)
bg.inputs[1].default_value = 0.8

# timeline markers bind cameras to frames (Beersheba: 01-005 at frame 1, ...) and would override sc.camera:
# render each camera at its own marker frame, with the bindings cleared (Q-008, E01-42)
marker_frame = {m.camera.name: m.frame for m in sc.timeline_markers if m.camera}
for m in sc.timeline_markers:
    m.camera = None


def layer(name):
    def find(lc):
        if lc.name == name:
            return lc
        for ch in lc.children:
            r = find(ch)
            if r:
                return r
    return find(bpy.context.view_layer.layer_collection)


for s in specs:
    cam = bpy.data.objects.get(s[0])
    if not cam or cam.type != "CAMERA":
        print("MISSING camera", s[0])
        continue
    show = set(s[1].split("+")) if len(s) > 1 else set()
    for c in toggled:
        lc = layer(c)
        if lc:
            lc.exclude = c not in show
            lc.hide_viewport = False
            bpy.data.collections[c].hide_render = c not in show
    sc.camera = cam
    sc.frame_set(marker_frame.get(cam.name, sc.frame_current))
    sc.render.filepath = os.path.join(out, s[0] + ".jpg")
    bpy.ops.render.render(write_still=True)
    print("WROTE", sc.render.filepath)
