"""Animatic stills: render named cameras from a built set, CPU only (Cycles, 16 samples, denoised, 960x540).

  blender -b <set>.blend --python tools/animatic/render_stills.py -- <out_dir> CAM[:COLL+COLL] ...

COLL names are collections to show; every other collection named in any CAM spec is hidden for that shot.
Adds a plain sun and sky when the set has no lights of its own (the light studies add their own; this is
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

if not any(o.type == "LIGHT" for o in sc.objects):
    sun = bpy.data.objects.new("anim_sun", bpy.data.lights.new("anim_sun", "SUN"))
    sun.data.energy = 3.5
    sun.rotation_euler = (math.radians(45), 0, math.radians(135))
    sc.collection.objects.link(sun)
    w = sc.world or bpy.data.worlds.new("anim_world")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = next((n for n in nt.nodes if n.type == "BACKGROUND"), None)
    if not bg:
        bg = nt.nodes.new("ShaderNodeBackground")
        wo = next((n for n in nt.nodes if n.type == "OUTPUT_WORLD"), None) or nt.nodes.new("ShaderNodeOutputWorld")
        nt.links.new(bg.outputs[0], wo.inputs[0])
    if bg:
        bg.inputs[0].default_value = (0.55, 0.62, 0.72, 1)
        bg.inputs[1].default_value = 1.0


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
    sc.render.filepath = os.path.join(out, s[0] + ".jpg")
    bpy.ops.render.render(write_still=True)
    print("WROTE", sc.render.filepath)
