"""One stage for every scene of Episode 1: opens a built set, gives it real-looking surfaces, sky and light, and plays the scene's shots on it with the animated characters in people.py (E01-96). Free: nothing here is paid for.

A scene file (blender/scenes/<name>.py) looks like this:

    import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets"))
    import stage as S
    S.load("ramah_samuel_house.blend", hide=("EP01_day1_elders",), ground=("Ground", "Courtyard"))      # hide: collections or objects (blocking dummies)
    def door(m, s):                                                        # m = this frame's mesh, s = this moment of the shot
        S.act(m, s, "samuel", (4, -7), face=(9, -9), look="ephraim")       # face and look: degrees, a point (x, y[, height]) or somebody's name
        S.act(m, s, "ephraim", (9, -9), face="samuel", look="samuel", nod=5)
    SHOTS = [dict(id="R18-1", light="early", cam=((12, -14, 1.6), (4, -7, 1.3), 40), play=door, secs=4, say=[("samuel", "Here, then.", 1.0)])]   # say: who, the script's words, silence after
    S.run("ramah", SHOTS)

cam: (eye x, y, height above the ground), (look-at x, y, height) or (turn right +, tilt up +) in degrees, lens mm. "top" on the shot or in act(): only ground below this height counts (indoors, under a roof). cam may be a function of s for a moving camera.
at="words from the script" says where a shot with no lines belongs, when it is not straight after the shot before it (blender/scenes/episode.py puts everything in order).
s.t seconds, s.u 0..1 through the shot, s.D its length, s.ease(a, b) 0..1 between two times, s.said(i) when line i starts, s.on(who) is that person speaking.
Run:  blender -b --factory-startup --python blender/scenes/<name>.py -- check [shot ...]     three pictures a shot (KingsData/scenes/<name>/<shot>-1..3.png) and one sheet of all of them
      ... -- list        every shot, its length and lines; also proves every spoken line is in the script word for word
      ... -- film START STEP      every STEPth frame from START (long: only when Cody wants the scene played)
At most two Blenders draw at once on this laptop, whichever session they belong to: the others wait their turn here."""
import bpy, bmesh, sys, os, math, re, time, json, random, numpy as np
from mathutils import Vector, noise
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import people as P
from people import A, Rx, Rz
OUT = "C:/Users/baerc/KingsData/scenes/"; SCRIPT = HERE + "/../../seasons/season-1/ep01-review-v8/script.md"; ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["list"]
sc = None; _g = {}; R = random.Random(5)
ez = lambda t, a, b: float(P.smooth(t, a, b)); mix = lambda a, b, u: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * u; toward = lambda a, b: math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


# ---------------------------------------------------------------- surfaces: the set's own material names, made real
def mat(m, a, b, scale=3., bump=.5, cells=0., fine=40, peb=0):
    m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N, L = t.nodes.new, t.links.new; P_ = N("ShaderNodeBsdfPrincipled"); L(P_.outputs[0], N("ShaderNodeOutputMaterial").inputs[0]); P_.inputs["Roughness"].default_value = .95; P_.inputs["Specular IOR Level"].default_value = .12; co = N("ShaderNodeNewGeometry").outputs["Position"]
    def nz(s): x = N("ShaderNodeTexNoise"); x.inputs["Scale"].default_value = s; x.inputs["Detail"].default_value = 9; x.inputs["Roughness"].default_value = .62; L(co, x.inputs["Vector"]); return x.outputs[0]
    def mx(f, p, q, mode="MIX"):
        x = N("ShaderNodeMix"); x.data_type = "RGBA"; x.blend_type = mode
        for v, i in ((f, 0), (p, 6), (q, 7)):
            if hasattr(v, "node"): L(v, x.inputs[i])
            else: x.inputs[i].default_value = v
        return x.outputs[2]
    def ramp(v, lo, hi): x = N("ShaderNodeMapRange"); L(v, x.inputs[0]); x.inputs[1].default_value = lo; x.inputs[2].default_value = hi; return x.outputs[0]
    def mad(p, k, q): x = N("ShaderNodeMath"); x.operation = "MULTIPLY_ADD"; L(p, x.inputs[0]); x.inputs[1].default_value = k; L(q, x.inputs[2]); return x.outputs[0]
    col = mx(ramp(nz(scale), .36, .64), (*a, 1), (*b, 1)); col = mx(.55, col, mx(ramp(nz(scale * 7), .3, .7), (.55, .55, .55, 1), (1.3, 1.3, 1.3, 1)), "MULTIPLY"); h, hs = nz(fine), .012
    if peb:                                       # small stones pressed into the earth
        for s_, amt, hh in ((9., .30, 1.6), (26., .42, .8)):
            v = N("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = s_; L(co, v.inputs["Vector"]); s = N("ShaderNodeSeparateColor"); L(v.outputs["Color"], s.inputs[0]); q = N("ShaderNodeMath"); q.operation = "MULTIPLY"; L(ramp(v.outputs["Distance"], .42, .26), q.inputs[0]); k = N("ShaderNodeMath"); k.operation = "LESS_THAN"; L(s.outputs[0], k.inputs[0]); k.inputs[1].default_value = amt; L(k.outputs[0], q.inputs[1]); col = mx(q.outputs[0], col, mx(s.outputs[1], (.25, .215, .165, 1), (.45, .405, .33, 1))); h = mad(q.outputs[0], hh, h)
        hs = .02
    if cells:                                     # rough fieldstone
        v = N("ShaderNodeTexVoronoi"); v.feature = "DISTANCE_TO_EDGE"; v.inputs["Scale"].default_value = cells; w = N("ShaderNodeMapping"); w.inputs["Scale"].default_value = (1, 1, 1.75); L(co, w.inputs[0]); L(w.outputs[0], v.inputs["Vector"]); v2 = N("ShaderNodeTexVoronoi"); v2.inputs["Scale"].default_value = cells; L(w.outputs[0], v2.inputs["Vector"]); s = N("ShaderNodeSeparateColor"); L(v2.outputs["Color"], s.inputs[0])
        col = mx(.7, col, mx(s.outputs[0], (.6, .58, .55, 1), (1.3, 1.25, 1.2, 1)), "MULTIPLY"); e = ramp(v.outputs[0], 0, .07); col = mx(e, (.27, .215, .155, 1), col); h = mad(e, 3, h); hs = .03
    L(col, P_.inputs["Base Color"]); B = N("ShaderNodeBump"); B.inputs["Strength"].default_value = bump; B.inputs["Distance"].default_value = hs; L(h, B.inputs["Height"]); L(B.outputs[0], P_.inputs["Normal"]); return m


_dirt = dict(a=(.235, .185, .12), b=(.35, .285, .195), scale=.5, bump=1., peb=1); _plaster = dict(a=(.42, .335, .225), b=(.56, .465, .335), scale=.9, bump=.9, fine=22); _wood = dict(a=(.12, .085, .055), b=(.2, .15, .1), scale=5, bump=.8); _roof = dict(a=(.27, .22, .16), b=(.36, .30, .22), scale=1.5, bump=.8); _leaf = dict(a=(.08, .115, .045), b=(.14, .17, .085), scale=6, bump=.4)
_stone = dict(a=(.40, .335, .25), b=(.52, .45, .35), scale=1.2, bump=1., cells=5.2); _rock = dict(a=(.30, .265, .21), b=(.47, .43, .36), scale=2., bump=1., fine=30); _straw = dict(a=(.40, .33, .17), b=(.52, .44, .25), scale=4, bump=.8, fine=90); _pot = dict(a=(.33, .19, .11), b=(.44, .26, .16), scale=5, bump=.4); _cloth = dict(a=(.20, .145, .095), b=(.30, .23, .155), scale=4, bump=.6, fine=150)
LOOK = dict(earth=_dirt, sand=_dirt, earthcoat=_dirt, ground=_dirt, mud=_plaster, mud_plaster=_plaster, mud_plaster_fresh=dict(_plaster, a=(.34, .26, .17), b=(.45, .36, .25)), fieldstone=_stone, limestone=dict(_rock, a=(.42, .385, .32), b=(.58, .54, .46)), bedrock=_rock, rock=_rock, wood=_wood, umber=_wood, cedar=dict(_wood, a=(.22, .11, .06), b=(.32, .18, .10)), clay_roof=_roof,
            brush=dict(_straw, a=(.24, .19, .11), b=(.36, .29, .17)), wattle=dict(_straw, a=(.26, .19, .11), b=(.38, .29, .17)), straw=_straw, grass=dict(_dirt, a=(.28, .22, .145), b=(.41, .335, .225)), leaf=_leaf, leaves=_leaf, sage=_leaf, v11_leaf=_leaf, v11_trunk=_wood, pottery=_pot, dung=dict(a=(.10, .08, .05), b=(.16, .13, .08), scale=6, bump=1.), charred=dict(a=(.015, .013, .012), b=(.05, .045, .04), scale=8, bump=1.), ash=dict(a=(.18, .175, .165), b=(.32, .31, .29), scale=8, bump=.6), v11_ash=dict(a=(.18, .175, .165), b=(.32, .31, .29), scale=8, bump=.6),
            v11_silo=_rock, v11_fold=_stone, v11_pit=_dirt, v11_lid=_rock, lichen=dict(a=(.33, .32, .24), b=(.48, .44, .33), scale=14, bump=1.), wool=_cloth, tan=_cloth, goathair=dict(_cloth, a=(.03, .025, .022), b=(.07, .06, .05)), goat=dict(_cloth, a=(.03, .025, .022), b=(.09, .07, .055)), donkey=dict(_cloth, a=(.20, .175, .15), b=(.29, .26, .225)), fresh_earth=dict(a=(.15, .105, .065), b=(.22, .16, .10), scale=5, bump=1.))


def load(blend, hide=(), ground=("Ground",), keep=(), scatter=((0, 0, 40),), looks=True):
    """hide: names (or beginnings) of collections/objects that are only blocking; ground: the objects feet stand on; scatter: (x, y, radius) places to strew with stones and dry grass; looks=False: the set already has its own finished surfaces."""
    global sc, cam, sun, W_
    bpy.ops.wm.open_mainfile(filepath=HERE + "/" + blend); sc = bpy.context.scene; h = tuple(hide)
    for c in bpy.data.collections:
        if h and c.name.startswith(h): c.hide_render = True; [setattr(o, "hide_render", True) for o in c.all_objects if o]
        elif c.name in keep: c.hide_render = False; [setattr(o, "hide_render", False) for o in c.all_objects if o]
    for o in bpy.data.objects:
        if (h and o.name.startswith(h)) or o.type == "LIGHT": o.hide_render = True
        if o.animation_data and o.type == "CAMERA": o.animation_data_clear()
    for m in bpy.data.materials if looks else ():
        k = m.name.split(".")[0]
        if k in ("water", "pool"): mat(m, (.018, .022, .020), (.03, .035, .03), 1, .04); n = m.node_tree.nodes; q = next(x for x in n if x.type == "BSDF_PRINCIPLED"); q.inputs["Roughness"].default_value = .06; q.inputs["Specular IOR Level"].default_value = .5; continue
        if k in LOOK: mat(m, **LOOK[k])
        elif k in ("skin", "cream", "grey", "silver", "window", "white", "blue", "wine", "blue_cloth", "cloth") and m.use_nodes and not m.node_tree.nodes.get("Principled BSDF"): c = tuple(m.diffuse_color)[:3]; mat(m, tuple(v * .75 for v in c), c, 3, .5)      # sets drawn with fake light in their colours
        elif not m.use_nodes: c = tuple(m.diffuse_color)[:3]; mat(m, tuple(v * .75 for v in c), c, 3, .5)
    bv = {}
    for o in bpy.data.objects:                    # nothing built by hand has a razor edge
        if o.type == "MESH" and o.data.name not in bv and 6 < len(o.data.polygons) + 1 < 400 and min(o.dimensions) > .06 and not o.modifiers and not o.hide_render: bv[o.data.name] = 1; d = o.modifiers.new("worn", "BEVEL"); d.width = min(.05, min(o.dimensions) * .22); d.segments = 2; d.limit_method = "ANGLE"
    if any(s.material and s.material.name.split(".")[0] == "marker" for o in bpy.data.objects for s in o.material_slots): [setattr(o, "hide_render", True) for o in bpy.data.objects if any(s.material and s.material.name.split(".")[0] == "marker" for s in o.material_slots)]
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); _g["t"] = []
    for o in bpy.data.objects:
        if o.type == "MESH" and o.name in ground: V = [o.matrix_world @ v.co for v in o.data.vertices]; _g["t"].append(BVHTree.FromPolygons(V, [tuple(p.vertices) for p in o.data.polygons]))
    assert _g["t"], ("no such ground", ground)
    sky(); sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices(); [setattr(d, "use", d.type == "OPTIX") for d in pr.devices]; sc.cycles.device = "GPU"; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 960, 540, 100
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.render.image_settings.file_format = "PNG"; sc.render.use_persistent_data = True; sc.render.film_transparent = False; sc.use_nodes = False; sc.timeline_markers.clear()
    cam = bpy.data.objects.new("Stage camera", bpy.data.cameras.new("Stage camera")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_end = 6000; cam.data.clip_start = .05
    for x, y, r in scatter: strew(x, y, r)
    return sc


def z(x, y, top=9e3):
    """Height of the ground at x, y: the highest ground surface below `top`."""
    h = [q[0].z for t in _g["t"] for q in [t.ray_cast(Vector((x, y, min(top, 9e3))), Vector((0, 0, -1)))] if q[0]]; return max(h) if h else 0.


def strew(cx, cy, r, stones=900, grass=500, seed=1):
    """Loose stones and dry grass, always in the same places. Nothing on roofs or floors: only where the first thing met from above is the ground."""
    q = random.Random(seed); lk = bpy.data.materials.new("loose stone"); mat(lk, **_rock); dg = bpy.data.materials.new("dry blades"); mat(dg, (.40, .33, .17), (.52, .44, .25), 2, 0); D = bpy.context.evaluated_depsgraph_get(); rk, tf = [], []
    for i in range(5):
        b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=3, radius=1)
        for v in b.verts: p = v.co * 1.1 + Vector((i * 7.3, 0, 0)); v.co *= 1 + .34 * noise.noise(p) + .16 * noise.noise(p * 2.7); v.co.z = min(v.co.z * .62, .45)
        me = bpy.data.meshes.new("loose"); b.to_mesh(me); b.free(); me.materials.append(lk); me.shade_smooth(); rk.append(me); V, F = [], []
        for _ in range(46):
            a, r0, H, a2 = q.uniform(0, 6.28), .16 * q.random(), .3 * q.uniform(.45, 1.1), q.uniform(0, 6.28); x, y, c, s, l, k = r0 * math.cos(a), r0 * math.sin(a), math.cos(a2), math.sin(a2), .16 * q.uniform(.3, 1.3), len(V)
            for u, w in ((0, 1), (.55, .75), (1, .08)): V += [(x + c * l * u * u - s * .004 * w, y + s * l * u * u + c * .004 * w, H * u), (x + c * l * u * u + s * .004 * w, y + s * l * u * u - c * .004 * w, H * u)]
            F += [(k, k + 1, k + 3, k + 2), (k + 2, k + 3, k + 5, k + 4)]
        me = bpy.data.meshes.new("tuft"); me.from_pydata(V, [], F); me.materials.append(dg); tf.append(me)
    for i in range(stones + grass):
        a, d = q.uniform(0, 6.2832), r * math.sqrt(q.random()); x, y = cx + d * math.cos(a), cy + d * math.sin(a); g = z(x, y); ok, loc, *_ = sc.ray_cast(D, Vector((x, y, g + 60)), Vector((0, 0, -1)))
        if not ok or loc.z > g + .04 or (i >= stones and noise.noise(Vector((x / 5, y / 5, 3))) < .05): continue
        s = min(.3, .03 * q.paretovariate(1.75)) if i < stones else q.uniform(.4, 1.1); o = bpy.data.objects.new("strewn", q.choice(rk if i < stones else tf)); o.location = (x, y, g - (.2 * s if i < stones else 0)); o.scale = (s, s * q.uniform(.8, 1.2), s); o.rotation_euler = (0, 0, q.uniform(0, 6.28)); sc.collection.objects.link(o)


# ---------------------------------------------------------------- light: name -> sky low, sky high, sky strength, sun strength, sun height, sun bearing (deg from north, clockwise), sun colour, exposure
LIGHT = {"dawn": ((.62, .68, .93), (.27, .38, .80), 1.25, 0, 3, 100, (1, .8, .6), .45), "early": ((.74, .75, .90), (.25, .38, .80), .95, 3.6, 12, 105, (1, .78, .55), .45), "morning": ((.70, .76, .92), (.22, .36, .80), .9, 4.2, 32, 120, (1, .90, .76), .15), "noon": ((.72, .77, .88), (.20, .34, .78), .9, 5., 68, 175, (1, .96, .88), -.1),
         "late": ((.80, .74, .74), (.27, .38, .76), .85, 3.8, 18, 250, (1, .80, .58), .3), "dusk": ((.62, .42, .36), (.13, .17, .36), .55, 0, 2, 265, (1, .6, .4), .75), "night": ((.030, .040, .070), (.010, .016, .036), 1., .20, 42, 150, (.62, .74, 1), 1.0), "grey": ((.62, .63, .66), (.42, .44, .50), 1.05, .4, 40, 240, (.9, .92, 1), .2), "inside": ((.012, .015, .025), (.008, .010, .018), 1., .06, 40, 150, (.62, .74, 1), 1.0)}


def sky():
    global sun, W_
    W_ = bpy.data.worlds.new("sky"); sc.world = W_; W_.use_nodes = True; T = W_.node_tree; N, L = T.nodes.new, T.links.new; T.nodes.clear(); B = N("ShaderNodeBackground"); L(B.outputs[0], N("ShaderNodeOutputWorld").inputs[0]); tc = N("ShaderNodeTexCoord"); se = N("ShaderNodeSeparateXYZ"); cr = N("ShaderNodeValToRGB"); cr.name = "ramp"; L(tc.outputs["Generated"], se.inputs[0]); L(se.outputs[2], cr.inputs[0]); st = N("ShaderNodeTexVoronoi"); st.inputs["Scale"].default_value = 260; L(tc.outputs["Generated"], st.inputs["Vector"]); m = N("ShaderNodeMapRange"); L(st.outputs["Distance"], m.inputs[0]); m.inputs[1].default_value = .10; m.inputs[2].default_value = .03; m.inputs[4].default_value = 1; se2 = N("ShaderNodeSeparateColor"); L(st.outputs["Color"], se2.inputs[0]); k = N("ShaderNodeMath"); k.operation = "POWER"; L(se2.outputs[0], k.inputs[0]); k.inputs[1].default_value = 9; k2 = N("ShaderNodeMath"); k2.operation = "MULTIPLY"; L(m.outputs[0], k2.inputs[0]); L(k.outputs[0], k2.inputs[1]); k3 = N("ShaderNodeMath"); k3.name = "stars"; k3.operation = "MULTIPLY"; L(k2.outputs[0], k3.inputs[0]); ad = N("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; ad.inputs[0].default_value = 1; L(cr.outputs[0], ad.inputs[6]); L(k3.outputs[0], ad.inputs[7]); L(ad.outputs[2], B.inputs[0])
    sun = bpy.data.objects.new("Stage sun", bpy.data.lights.new("Stage sun", "SUN")); sc.collection.objects.link(sun)


def light(k, bearing=None):
    lo, hi, st, s, el, az, c, ex = LIGHT[k]; n = W_.node_tree.nodes; e = n["ramp"].color_ramp.elements; e[0].color, e[1].color = (*lo, 1), (*hi, 1); e[0].position, e[1].position = 0, .45; n["Background"].inputs[1].default_value = st; n["stars"].inputs[1].default_value = .55 if k in ("night", "inside") else 0; sun.data.energy, sun.data.color, sun.data.angle = s, c, math.radians(1.2); sc.view_settings.exposure = ex
    a, b = math.radians(90 - (az if bearing is None else bearing)), math.radians(el); sun.rotation_euler = Vector((math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b))).to_track_quat("Z", "Y").to_euler()


def flame(m, s, x, y, h=0., size=1., power=60., name="fire", top=9e3, logs=True):
    """A living fire (size 1 = a small cooking fire; .06 = an oil lamp): flames in the frame's mesh and a light that breathes. Call it from play()."""
    g = z(x, y, top) + h; k = f"flame {name}"; o = bpy.data.objects.get(k); f = s.t * 9
    if not o: o = bpy.data.objects.new(k, bpy.data.lights.new(k, "POINT")); sc.collection.objects.link(o)
    n = lambda q: noise.noise(Vector((f * .35, q, 0))); o.hide_render = False; o["used"] = s.key; o.data.energy = power * (1 + .30 * n(1) + .15 * n(7)); o.data.color = (1, .46, .16); o.data.shadow_soft_size = max(.02, .16 * size); o.location = (x + .05 * size * n(3), y + .05 * size * n(5), g + .38 * size)
    if logs and size > .3: [P.rod(m, A(x + .34 * size * math.cos(a), y + .34 * size * math.sin(a), g + .04), A(x - .10 * math.cos(a), y - .10 * math.sin(a), g + .14), .032, (.05, .035, .025)) for a in (.3, 1.6, 2.7, 4.1, 5.3)]
    for i in range(7 if size > .3 else 1):
        a, r = i * 2.4, (.11 * (i > 0)) * size; H = size * (.42 - .035 * i) * (1 + .35 * noise.noise(Vector((f, i * 3.1, 2)))); b = A(x + r * math.cos(a), y + r * math.sin(a), g + .05 * size); w = lambda q: A(noise.noise(Vector((f - q * 3, i, 5))), noise.noise(Vector((f - q * 3, i, 9))), 0) * .13 * size * q; m.loft([b, b + A(0, 0, H * .3) + w(.3), b + A(0, 0, H * .65) + w(.65), b + A(0, 0, H) + w(1)], np.array([.045, .065, .035, .002]) * size, (1, .42, .08), 3, (1, 0, 0), 10, 4)


# ---------------------------------------------------------------- people
def steps(d, L=.60, lift=.09, x=.07):              # feet after walking d metres: planted feet never slide
    out = []
    for s, o in ((-1, 0), (1, .5)):
        p = (d / (L / .6) + o) % 1
        if p < .6: u = p / .6; out.append((s * x, L * (.5 - u), .045 * ez(u, .62, 1), 28 * ez(u, .62, 1) - 14 * (1 - ez(u, 0, .15))))
        else: u = (p - .6) / .4; out.append((s * x, L * (-.5 + ez(u, 0, 1)), .045 * (1 - u) + lift * math.sin(math.pi * u), 34 * (1 - u) ** 2 - 14 * u * u))
    return out


def along(path, d):
    """The point d metres along a path of (x, y) points, and the way it is going."""
    for a, b in zip(path, path[1:]):
        L = math.dist(a, b)
        if d <= L or b is path[-1]: return tuple(mix(a, b, min(1, max(0, d / L)))), toward(a, b)
        d -= L


def local(who, right, fwd, up, s=None):
    """World point given from where `who` stands this frame: metres to the person's right, in front, above the ground. For hands and things held."""
    x, y, g, hd = (s or _now).at[who][:4]; return A(x, y, g) + Rz(-hd) @ A(right, fwd, up)


_now = None
def act(m, s, who, at=None, face=0., look=None, walk=None, sit=None, top=9e3, hands=None, left=None, right=None, level=None, still=.35, **k):
    """One person for this frame, alive: breathing, blinking, weight shifting, mouth moving on their own lines.
    walk=dict(path=[(x, y), ...], t0=0, v=1.1): walks the path and stops at its end, then turns to `face`. sit=seat height in metres. left/right = (world point, grip 0..1[, (finger direction, palm normal)]).
    level = floor height if not the ground. Anything else goes to people.person (lean, twist, nod, yaw, brow, eyes, feet ...)."""
    global _now; _now = s; sp = P.spec(who); seed = sum(map(ord, who)); t = s.t + seed * .37; mv = None
    if walk:
        pth, v = walk["path"], walk.get("v", 1.1); full = sum(math.dist(a, b) for a, b in zip(pth, pth[1:])); q = s.t - walk.get("t0", 0); d = min(full, max(0, v * q)); at, hw = along(pth, d); mv = d if 0 < d < full else None; stop = ez(q, full / v, full / v + .7)
    g = level if level is not None else z(at[0], at[1], top); pt = lambda q: (s.at[q][0], s.at[q][1], s.at[q][2] + s.at[q][4]) if isinstance(q, str) and q in s.at else (*s.before.get(q, at)[:2], None) if isinstance(q, str) else q
    hd = face if isinstance(face, (int, float)) else toward(at, pt(face))
    if walk: hd = hw if stop == 0 and s.t >= walk.get("t0", 0) else hw + ((hd - hw + 180) % 360 - 180) * stop
    H = sp["H"]; eye = (sit + .44 * H + .09) if sit else .93 * H; yaw, nod, tw = k.pop("yaw", 0.), k.pop("nod", 0.), k.pop("twist", 0.)
    if look is not None and not isinstance(look, (int, float)):
        q = pt(look); r = (toward(at, q) - hd + 180) % 360 - 180; r = max(-100, min(100, r)); tw += r * .35; yaw += r * .72
        if len(q) > 2 and q[2] is not None: nod += math.degrees(math.atan2(g + eye - (q[2] if isinstance(look, str) else z(q[0], q[1], top) + q[2]), max(.4, math.dist(at, q[:2])))) * .8
    elif look is not None: yaw += look
    e = math.sin(t * 1.5) * still; x = (t * .9) % 3.7; say = s.on(who); syl = .0
    if say: f = s.t; syl = max(0, .5 + .5 * math.sin(f * 17 + seed) * math.sin(f * 7.3 + 1)) * .8 + .12; yaw += 2.2 * math.sin(f * 2.1); nod += 2.5 * max(0, math.sin(f * 3.3)) - 1
    if mv is not None: k.setdefault("feet", steps(mv, .60 * H / 1.7, .08, .07 * H / 1.7)); k.setdefault("bob", -.022 + .012 * math.cos(4 * math.pi * mv)); k.setdefault("sway", math.sin(2 * math.pi * mv))
    s.at[who] = (at[0], at[1], g, hd, eye)
    if hands is None:
        hands = [None, None]; sw = math.sin(2 * math.pi * mv) * .17 if mv is not None else 0
        for i, q in enumerate((left, right)): hands[i] = (np.asarray(q[0], float), *(list(q[1:]) + [None])[:2]) if q else ((local(who, (-.15, .15)[i] * H / 1.7 * sp["wide"], .06 + (sw, -sw)[i], .47 * H, s), .3, None) if mv is not None else (None, .25, None))
    return P.person(m, who, at, hd, g, sit=sit, lean=k.pop("lean", 0.) + e, twist=tw, yaw=yaw, nod=nod + .8 * math.sin(t * .7) * still * 2, hands=hands, mouth=k.pop("mouth", syl), blink=k.pop("blink", max(0, 1 - abs(x - .1) / .09) if x < .2 else 0), **k)


def laid(m, pivot, R_, draw, shift=(0, 0, 0), tint=None, cut=None, above=None):
    """Draw somebody or something with draw(mesh), then turn the whole of it by R_ (a P.Rx/P.Rz matrix) about the world point pivot: lying down, falling, a statue on its face.
    tint = one colour for all of it (stone, bronze). cut = leave out what stands higher than this world height before turning (a broken-off head); above = keep only what stands higher."""
    q = P.Mesh(); draw(q); V = np.concatenate(q.V); C = np.concatenate(q.C); keep = [i for i, f in enumerate(q.F) if (cut is None or max(V[j][2] for j in f) < cut) and (above is None or min(V[j][2] for j in f) > above)]; pv = np.asarray(pivot, float)
    if tint is not None: C = np.broadcast_to(np.asarray(tint, float), C.shape) * (.7 + .6 * (C.mean(1, keepdims=True) > .2))
    m.V.append(pv + (V - pv) @ np.asarray(R_).T + np.asarray(shift, float)); m.C.append(C); m.F += [tuple(j + m.n for j in q.F[i]) for i in keep]; m.M += [1 if tint is not None else q.M[i] for i in keep]; m.n += len(V)


def fall(hd, deg): return Rz(-hd) @ Rx(-deg) @ Rz(hd)                 # for laid(): tip somebody who faces hd forward by deg (minus: backward)


def prop(blend, names, to):
    """Bring a locked prop (blender/props/<blend>) into the scene as one thing called `to`; move it from play() with S.put(to, x, y, z, turn, tip)."""
    with bpy.data.libraries.load(HERE + "/../props/" + blend) as (a, b): b.objects = [n for n in a.objects if n in names]
    assert to not in bpy.data.objects, f"the set already has something called {to}: give the prop another name"
    e = bpy.data.objects.new(to, None); sc.collection.objects.link(e)
    for o in b.objects: sc.collection.objects.link(o); o.parent = e
    return e


def put(name, x, y, h, turn=0., tip=(0., 0.)): o = bpy.data.objects[name]; o.location = (x, y, h); o.rotation_euler = (math.radians(tip[0]), math.radians(tip[1]), math.radians(-turn))


# ---------------------------------------------------------------- playing the shots
class Moment:
    def __init__(s, shot, t, prev): s.shot, s.t, s.D, s.at, s.before, s.key = shot, t, shot["_D"], {}, prev, f"{shot['id']}{t}"; s.u = t / s.D
    def ease(s, a, b): return ez(s.t, a, b)
    def said(s, i): return s.shot["_say"][i][1]
    def on(s, who): return any(w == who and a <= s.t < b for w, a, b, _ in s.shot["_say"])


def norm(q): return re.sub(r"[^a-z0-9 ]", "", re.sub(r"[/\s—–-]+", " ", q.lower().replace("’", "'").replace("'", ""))).strip()


def plan(shots):
    txt = " " + re.sub(r" +", " ", norm(re.sub(r"\[[^\]]*\]|\*\([^)]*\)\*", " ", open(SCRIPT, encoding="utf-8").read()))) + " "; bad = []
    for q in shots:
        t = q.get("wait", .6); L = []
        for who, words, gap in q.get("say", ()):
            n = len(words.split()); d = max(.7, n / 2.35 + .25 * len(re.findall(r"[.,;:?!/]", words))); L.append((who, t, t + d, words)); t += d + gap
            for part in words.split("//"):
                if f" {re.sub(' +', ' ', norm(part))} " not in txt: bad.append((q["id"], words))
        q["_say"], q["_D"] = L, max(q.get("secs", 0), t if L else 0) or 3.
    assert not bad, ("these lines are not in the script", bad); assert len({q["id"] for q in shots}) == len(shots), "two shots share an id"


def slot():
    """Wait for one of the laptop's two drawing places."""
    import msvcrt; os.makedirs(OUT, exist_ok=True); t0 = time.time()
    while True:
        for i in (0, 1):
            f = bpy.app.driver_namespace[f"slot{i}"] = os.fdopen(os.open(OUT + f"blender-{i}.lock", os.O_RDWR | os.O_CREAT), "r+")
            try: msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1); print("drawing place", i, "after", round(time.time() - t0), "s", flush=True); return
            except OSError: f.close()
        time.sleep(max(.2, 3 - (time.time() - t0 + float(os.environ.get("STAGE_WAITED", 0))) / 60))      # the longer it has waited, the oftener it asks, so nobody waits for ever


def frame(q, t, path, prev={}):
    m, s = P.Mesh(), Moment(q, t, prev); q["play"](m, s); s2 = s
    if not s.before: m, s = P.Mesh(), Moment(q, t, s2.at); q["play"](m, s)      # once more, so everyone can look at people placed after them
    P.show(m); me = bpy.data.objects["Rehearsal"].data
    if len(me.materials) < 4: me.materials.append(glow())
    for o in bpy.data.objects:
        if o.name.startswith("flame "): o.hide_render = o.get("used") != s.key
    if q.get("light", "morning") != _g.get("lit") or q.get("sun") != _g.get("sun"): light(q.get("light", "morning"), q.get("sun")); _g["lit"], _g["sun"] = q.get("light", "morning"), q.get("sun")
    for i in range(4):      # fill=[(x, y, height, watts, softness, colour)]: light bounced from a doorway or a lamp, only in this shot
        o = bpy.data.objects.get(f"fill {i}"); f = q.get("fill", ())[i:i + 1]
        if f and not o: o = bpy.data.objects.new(f"fill {i}", bpy.data.lights.new(f"fill {i}", "POINT")); sc.collection.objects.link(o)
        if o: o.hide_render = not f
        if f: o.location = f[0][:3]; o.data.energy, o.data.shadow_soft_size, o.data.color = f[0][3:]
    e, l, mm = (q["cam"](s) if callable(q["cam"]) else q["cam"])[:3]; top = q.get("top", 9e3); cam.data.lens = mm; cam.location = (e[0], e[1], z(e[0], e[1], top) + e[2])
    cam.rotation_euler = (math.radians(90 + l[1]), 0, math.radians(-l[0])) if len(l) == 2 else (Vector((l[0], l[1], z(l[0], l[1], top) + l[2])) - cam.location).to_track_quat("-Z", "Y").to_euler()
    if "exposure" in q: sc.view_settings.exposure = q["exposure"]; _g["lit"] = None
    sc.render.filepath = path; bpy.ops.render.render(write_still=True); return s.at


def glow():
    m = bpy.data.materials.get("flame glow") or bpy.data.materials.new("flame glow"); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (1, .36, .06, 1); e.inputs[1].default_value = 1.1; t.links.new(e.outputs[0], t.nodes.new("ShaderNodeOutputMaterial").inputs[0]); return m


def run(name, shots):
    plan(shots); d = OUT + name + "/"; os.makedirs(d, exist_ok=True); json.dump([dict(id=q["id"], secs=round(q["_D"], 2), at=q.get("at"), over=q.get("over", False), say=[(w, round(a, 2), round(b, 2), x) for w, a, b, x in q["_say"]]) for q in shots], open(d + "shots.json", "w"), indent=1)
    if ARGS[0] == "list": [print(q["id"], round(q["_D"], 1), "s", " | ".join(f"{w}: {x}" for w, _, _, x in q["_say"])) for q in shots]; print("LIST", len(shots), "shots", round(sum(q["_D"] for q in shots)), "s, every line is in the script", flush=True); return
    slot(); t0 = time.time()
    if ARGS[0] == "check":
        want = [q for q in shots if not ARGS[1:] or q["id"] in ARGS[1:]]; [frame(q, u * q["_D"], d + f"{q['id']}-{i}.png") for q in want for i, u in ((1, .04), (2, .5), (3, .96))]; sheet(d, want)
    if ARGS[0] == "film":
        n = 0
        for q in shots:
            for f in range(round(q["_D"] * 24)):
                p = d + f"film/{n:05d}.png"
                if n % int(ARGS[2]) == int(ARGS[1]) and not os.path.exists(p): frame(q, f / 24, p)
                n += 1
    print("DONE", round(time.time() - t0), "s", flush=True)


def sheet(d, want):
    """All the check pictures small on one page, one row a shot: KingsData/scenes/<name>/sheet-<n>.png, eight shots a page."""
    for k in range(0, len(want), 8):
        rows = []
        for q in want[k:k + 8]:
            r = []
            for i in (1, 2, 3): im = bpy.data.images.load(d + f"{q['id']}-{i}.png"); im.scale(480, 270); r.append(np.array(im.pixels[:], "f").reshape(270, 480, -1)); bpy.data.images.remove(im)
            rows.append(np.concatenate(r, 1))
        a = np.concatenate(rows[::-1], 0); o = bpy.data.images.new("sheet", a.shape[1], a.shape[0], alpha=True); a = a if a.shape[2] == 4 else np.dstack([a, np.ones(a.shape[:2], "f")]); o.pixels.foreach_set(a.astype("f").ravel()); p = d + f"sheet-{k // 8 + 1}.png"; o.filepath_raw, o.file_format = p, "PNG"; o.save(); print("SHEET", p, [q["id"] for q in want[k:k + 8]], flush=True)
