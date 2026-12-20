"""Beersheba v14 look: the surfaces live in the model, so every camera sees the same village (Cody, 2026-12-20:
"all the buildings would look the same in every shot ... when we go into a scene, it should match the aerial").

Replaces v13's flat colours with procedural materials. Every building's plaster tone, patching, damp line and roof
wear is fixed by its object name (Object Info > Random is stable per object), so building 7 is building 7 from the
drone, the establishing shot and the ground. The AI pass afterwards only refines light, dust and cloth, held to these
renders; it never repaints buildings per shot.

  blender -b blender/sets/beersheba_village_v13.blend --python blender/sets/beersheba_look_v14.py -- [cams...] [--gpu]
Cycles on the CPU by default (never touches the GPU while training runs). Saves beersheba_village_v14.blend (refuses to
overwrite) and renders blender/previews/look_v14/beersheba_v14_<camera>.jpg.
"""
import bpy, math, sys
from pathlib import Path

here = Path(__file__).resolve()
assert Path(bpy.data.filepath).stem == "beersheba_village_v13", "open beersheba_village_v13.blend"
out = here.with_name("beersheba_village_v14.blend")
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
CAMS = [a for a in args if not a.startswith("--")] or ["P12-aerial-b", "O15-establishing", "01-019"]
sc = bpy.context.scene


def node_mat(name, base, var=0.12, scale=3.0, bump=0.3, rough=0.95, patch=None, damp=False):
    """Matte material: base colour varied by noise; per-object tone shift (stable random); optional patches and damp line."""
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new

    def IN(node, name):
        return next(x for x in node.inputs if x.name == name and (x.type == "RGBA" or node.bl_idname != "ShaderNodeMix" or name == "Factor"))

    def OUT(node, name):
        return next(x for x in node.outputs if x.name == name and (x.type == "RGBA" or node.bl_idname != "ShaderNodeMix"))
    outp = N("ShaderNodeOutputMaterial"); bsdf = N("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.15
    tc = N("ShaderNodeTexCoord"); oi = N("ShaderNodeObjectInfo")
    noise = N("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = scale; noise.inputs["Detail"].default_value = 8
    L(tc.outputs["Object"], noise.inputs["Vector"])
    # colour = base * (1 + var*(noise-.5)) * per-object tone (0.88..1.12)
    rgb = N("ShaderNodeRGB"); rgb.outputs[0].default_value = (*base, 1)
    tone = N("ShaderNodeMapRange"); tone.inputs["To Min"].default_value = 0.86; tone.inputs["To Max"].default_value = 1.12
    L(oi.outputs["Random"], tone.inputs["Value"])
    nmix = N("ShaderNodeMapRange"); nmix.inputs["To Min"].default_value = 1 - var; nmix.inputs["To Max"].default_value = 1 + var
    L(noise.outputs["Fac"], nmix.inputs["Value"])
    mul1 = N("ShaderNodeMix"); mul1.data_type = "RGBA"; mul1.blend_type = "MULTIPLY"; mul1.inputs["Factor"].default_value = 1
    L(rgb.outputs[0], IN(mul1, "A")); L(nmix.outputs[0], IN(mul1, "B"))
    mul2 = N("ShaderNodeMix"); mul2.data_type = "RGBA"; mul2.blend_type = "MULTIPLY"; mul2.inputs["Factor"].default_value = 1
    L(OUT(mul1, "Result"), IN(mul2, "A")); L(tone.outputs[0], IN(mul2, "B"))
    col = OUT(mul2, "Result")
    if patch:  # plaster patches of a different age: large-scale voronoi mask, colour stable per object
        vor = N("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 1.3
        L(tc.outputs["Object"], vor.inputs["Vector"])
        add = N("ShaderNodeVectorMath"); add.operation = "ADD"; L(tc.outputs["Object"], add.inputs[0]); L(oi.outputs["Random"], add.inputs[1])
        L(add.outputs[0], vor.inputs["Vector"])
        ramp = N("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].position = 0.55; ramp.color_ramp.elements[1].position = 0.6
        L(vor.outputs["Distance"], ramp.inputs["Fac"])
        pc = N("ShaderNodeRGB"); pc.outputs[0].default_value = (*patch, 1)
        mixp = N("ShaderNodeMix"); mixp.data_type = "RGBA"
        L(ramp.outputs["Color"], IN(mixp, "Factor")); L(col, IN(mixp, "A")); L(pc.outputs[0], IN(mixp, "B"))
        col = OUT(mixp, "Result")
    if damp:  # darker band at the foot of walls (splash, dirt, rising damp), up to ~0.5 m
        sep = N("ShaderNodeSeparateXYZ"); L(tc.outputs["Object"], sep.inputs[0])
        rng = N("ShaderNodeMapRange"); rng.inputs["From Min"].default_value = 0.0; rng.inputs["From Max"].default_value = 0.6
        rng.inputs["To Min"].default_value = 0.72; rng.inputs["To Max"].default_value = 1.0
        geo = N("ShaderNodeNewGeometry"); sepw = N("ShaderNodeSeparateXYZ"); L(geo.outputs["Position"], sepw.inputs[0])
        oz = N("ShaderNodeMath"); oz.operation = "SUBTRACT"; L(sepw.outputs["Z"], oz.inputs[0]); L(oi.outputs["Location"], oz.inputs[1])
        L(oz.outputs[0], rng.inputs["Value"])
        md = N("ShaderNodeMix"); md.data_type = "RGBA"; md.blend_type = "MULTIPLY"; IN(md, "Factor").default_value = 1
        L(col, IN(md, "A")); L(rng.outputs[0], IN(md, "B")); col = OUT(md, "Result")
    L(col, bsdf.inputs["Base Color"])
    bn = N("ShaderNodeBump"); bn.inputs["Strength"].default_value = bump
    n2 = N("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = scale * 12; n2.inputs["Detail"].default_value = 10
    L(tc.outputs["Object"], n2.inputs["Vector"]); L(n2.outputs["Fac"], bn.inputs["Height"]); L(bn.outputs["Normal"], bsdf.inputs["Normal"])
    L(bsdf.outputs[0], outp.inputs[0])
    return m


LOOK = {  # name of the flat material in v11-v13 -> look
    "mud_plaster": dict(base=(0.47, 0.36, 0.25), var=0.10, scale=2.5, patch=(0.56, 0.45, 0.33), damp=True),
    "mud_plaster_fresh": dict(base=(0.40, 0.30, 0.21), var=0.10, scale=4),
    "fieldstone": dict(base=(0.52, 0.48, 0.41), var=0.28, scale=6, bump=0.8),
    "limestone": dict(base=(0.72, 0.68, 0.60), var=0.12, scale=5, bump=0.4),
    "clay_roof": dict(base=(0.50, 0.40, 0.29), var=0.18, scale=1.6, patch=(0.42, 0.36, 0.26)),
    "brush": dict(base=(0.40, 0.36, 0.24), var=0.35, scale=9, bump=1.0),
    "earth": dict(base=(0.62, 0.52, 0.38), var=0.10, scale=0.08),
    "steppe": dict(base=(0.62, 0.52, 0.38), var=0.14, scale=0.02),
    "track": dict(base=(0.72, 0.63, 0.49), var=0.08, scale=0.2),
    "flock": dict(base=(0.66, 0.57, 0.43), var=0.12, scale=0.1),
    "stubble": dict(base=(0.78, 0.69, 0.48), var=0.12, scale=0.5),
    "barley": dict(base=(0.70, 0.62, 0.34), var=0.16, scale=0.3),
    "bedrock": dict(base=(0.66, 0.62, 0.55), var=0.20, scale=0.4, bump=0.6),
    "dung": dict(base=(0.30, 0.24, 0.16), var=0.15, scale=2), "charred": dict(base=(0.18, 0.16, 0.14), var=0.15, scale=2),
    "ash": dict(base=(0.42, 0.40, 0.37), var=0.10, scale=1), "wood": dict(base=(0.32, 0.23, 0.15), var=0.15, scale=5),
    "wattle": dict(base=(0.46, 0.38, 0.24), var=0.25, scale=8, bump=0.8), "straw": dict(base=(0.76, 0.66, 0.42), var=0.2, scale=6),
    "sheaf": dict(base=(0.80, 0.70, 0.44), var=0.15, scale=6), "grain": dict(base=(0.76, 0.66, 0.42), var=0.1, scale=5),
    "jar": dict(base=(0.68, 0.50, 0.35), var=0.10, scale=3), "basket": dict(base=(0.60, 0.50, 0.32), var=0.2, scale=8),
    "leaf": dict(base=(0.30, 0.36, 0.22), var=0.25, scale=4), "water": dict(base=(0.05, 0.05, 0.05), var=0.0),
    "wool": dict(base=(0.80, 0.75, 0.64), var=0.1, scale=6), "goat": dict(base=(0.12, 0.10, 0.08), var=0.15, scale=6),
    "donkey": dict(base=(0.48, 0.45, 0.42), var=0.1, scale=5), "ox": dict(base=(0.38, 0.25, 0.16), var=0.1, scale=5),
    "dog": dict(base=(0.64, 0.52, 0.34), var=0.1, scale=5), "avg": dict(base=(0.62, 0.56, 0.46), var=0.15, scale=4),
    "pottery": dict(base=(0.62, 0.42, 0.28), var=0.1, scale=3), "dung_cake": dict(base=(0.30, 0.24, 0.16), var=0.15, scale=2),
}
ALIAS = {"v11_pit": "dung", "v11_silo": "fieldstone", "v11_lid": "limestone", "v11_fold": "fieldstone",
         "v11_trunk": "wood", "v11_leaf": "leaf", "v11_ash": "ash", "earthcoat": "earth"}
for m in list(bpy.data.materials):  # "mud_plaster.001" etc. are the same surface made again by a later script
    key = ALIAS.get(m.name, m.name.split(".")[0])
    if key in LOOK:
        node_mat(m.name, **LOOK[key])
for m in bpy.data.materials:  # any v11 flat colour we did not map keeps its colour, made matte
    if not m.use_nodes:
        m.use_nodes = True
        b = m.node_tree.nodes.get("Principled BSDF")
        if b:
            b.inputs["Base Color"].default_value = m.diffuse_color; b.inputs["Roughness"].default_value = 0.95

# ------------------------------------------------------------------ light: the set's sun (158 deg / 68 deg, late April ~11:30) and a real sky
for o in [o for o in bpy.data.objects if o.type == "LIGHT"]:
    o.hide_render = True
sun = bpy.data.objects.new("v14 sun", bpy.data.lights.new("v14 sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy = 4.5; sun.data.angle = math.radians(0.6)
az, el = math.radians(158), math.radians(68)
sun.rotation_euler = (math.pi / 2 - el, 0, math.pi - az)  # light points down from azimuth az (compass, Blender +Y north)
world = bpy.data.worlds.new("v14 sky"); sc.world = world; world.use_nodes = True
bg = world.node_tree.nodes["Background"]  # a plain pale spring sky: the physical sky node blew every surface out to white
bg.inputs["Color"].default_value = (0.50, 0.62, 0.80, 1); bg.inputs["Strength"].default_value = 0.8

sc.render.engine = "CYCLES"
gpu = "--gpu" in args
sc.cycles.device = "GPU" if gpu else "CPU"
sc.cycles.samples = 48; sc.cycles.use_denoising = True
sc.render.threads_mode = "FIXED"; sc.render.threads = 6
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1600, 900, 100
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Base Contrast" if "AgX - Base Contrast" in [
    i.identifier for i in sc.view_settings.bl_rna.properties["look"].enum_items] else "None"
sc.view_settings.exposure = -1.2
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92
for mk in sc.timeline_markers:
    mk.camera = None
sc.frame_set(1)
sc.name = "Beersheba • v14 • the look lives in the model"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True)
print("saved:", out)
prev = here.parent.parent / "previews" / "look_v14"; prev.mkdir(parents=True, exist_ok=True)
for name in CAMS:
    sc.camera = bpy.data.objects[name]
    sc.render.filepath = str(prev / f"beersheba_v14_{name}.jpg")
    bpy.ops.render.render(write_still=True)
    print("render:", sc.render.filepath, flush=True)
