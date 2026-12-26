"""Beersheba as ONE locked set to film in (E01-66, E01-93): the v14 village, every house, track, pit and fold where it was, with real surfaces.

  blender -b --factory-startup --python blender/sets/beersheba_v15.py -- [--save] [CAM ...]
Pictures go to KingsData/scenes/beersheba/set/<CAM>.png; --save writes beersheba_village_v15.blend, which blender/scenes/beersheba_*.py film in.
Metres. Origin = the judges' bench, z 0 = the open place, +Y = north, +X = east; the judges face south (-Y).
Plan of record: bible/sets/beersheba-open-place.md (section 8). Nothing is moved from v14. What changes: the flat block-out people of the hearing are gone
(scenes put rehearsal characters in), the ground is one piece of trodden loess with the tracks worn into it, and walls are uneven mud plaster on fieldstone.
Surfaces, stones, grass and trees are the farmer valley's own functions, so both places belong to one film."""
import bpy, bmesh, math, random, sys, os, ast, json, re, numpy as np
from mathutils import Matrix, Vector, noise, kdtree
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = "C:/Users/baerc/KingsData/scenes/beersheba/set/"
bpy.ops.wm.open_mainfile(filepath=HERE + "/beersheba_village_v14.blend", load_ui=False); sc = bpy.context.scene; sc.frame_set(1)
R = random.Random(15); exec(compile(ast.Module([f for f in ast.parse(open(HERE + "/farmer_valley_v2.py", encoding="utf-8").read()).body if isinstance(f, ast.FunctionDef) and f.name in ("n", "mat", "obj", "rock", "blades", "put", "limb", "tree")], []), "farmer_valley_v2", "exec"))

# ---------------------------------------------------------------- the lie of the land: v12's ground (real terrain, flat under the open place) plus a few centimetres of relief
_m = json.load(open(HERE + "/../terrain/beersheba_dem.json")); _d = np.load(HERE + "/../terrain/beersheba_dem.npy"); _S = _d.shape[0]


def dem(x, y):
    fx, fy = min(max((x - 40) / _m["px_east_m"] + _S // 2, 0), _S - 1.001), min(max((40 - y) / _m["px_north_m"] + _S // 2, 0), _S - 1.001); i, j = int(fy), int(fx); u, v = fy - i, fx - j
    return float((_d[i, j] * (1 - u) + _d[i + 1, j] * u) * (1 - v) + (_d[i, j + 1] * (1 - u) + _d[i + 1, j + 1] * u) * v)


_z0 = dem(0, 0)
def z(x, y): t = min(max((math.hypot(x, y) - 70) / 190, 0), 1); t = t * t * (3 - 2 * t); return t * (dem(x, y) - _z0) + .03 + .035 * n(x, y, 7) + .012 * n(x, y, 1.6, 2)


# ---------------------------------------------------------------- clear the block-out: flat people, flat ground, ribbon tracks (their lines are kept and worn into the ground)
bpy.context.view_layer.update()
GONE = ("Cast marks", "Lens tests", "Proposed background • scene 15", "v10 • staff and movement", "v7 | cameras and concealment", "v8 pouch silhouette", "v9 • performance"); TRACK = re.compile("Road|Track (down|east|to)|House path|Flock band")
folk = {}                                          # where the village's own people were standing or kneeling: name -> (x, y, height of the head)
for o in bpy.data.objects:
    if o.type == "MESH" and o.name.endswith("_head") and o.material_slots and o.material_slots[0].name.startswith("avg"): p = o.matrix_world.translation; folk[o.name[:-5]] = (round(p.x, 2), round(p.y, 2), round(p.z, 2))
ways = kdtree.KDTree(20000); wide = []
for o in list(bpy.data.objects):
    if o.type == "MESH" and TRACK.match(o.name):
        V = [o.matrix_world @ v.co for v in o.data.vertices]
        L_ = [((a + b) / 2, (a - b).length / 2) for a, b in zip(V[::2], V[1::2])]
        for (p, w), (p2, w2) in zip(L_, L_[1:]):
            k = max(1, int((p2 - p).length / .6))
            for i in range(k if p.length < 175 and k < 40 else 0): q = p.lerp(p2, i / k); ways.insert((q.x, q.y, 0), len(wide)); wide.append(w + (w2 - w) * i / k)
        m = bmesh.new(); m.from_mesh(o.data); bmesh.ops.delete(m, geom=[v for v in m.verts if (o.matrix_world @ v.co).length < 147], context="VERTS"); m.to_mesh(o.data); m.free()
ways.balance()
drop = [o for o in bpy.data.objects if o.type in ("CAMERA", "LIGHT") or o.name == "Loess" or any(c.name in GONE for c in o.users_collection) or (o.type == "MESH" and o.material_slots and o.material_slots[0].name.startswith("avg") and (o.matrix_world.translation.length < 130)) or o.name.startswith("Tamarisk") or (o.type == "MESH" and o.hide_render)]
CROWNS = [(o.matrix_world.translation.x, o.matrix_world.translation.y, o.dimensions.z) for o in bpy.data.objects if re.match(r"Tamarisk\d+ crown", o.name)]
def low(o): return min((o.matrix_world @ Vector(b)).z for b in o.bound_box)
drop += [o for o in bpy.data.objects if o.type == "MESH" and o not in drop and 2.3 < low(o) < 4.8 and re.match(r"Fold old|Jars|Loom|Basket|Quern|Kids|Goats|Village dog|Donkey|Fold S penned", o.name)]    # v13 dropped these from above and they landed on roofs; the house wall closes the fold there
for o in bpy.data.objects:
    if o.name.startswith("Grain drying"): o.matrix_world.translation.z -= 2.56
bpy.data.batch_remove(drop)
for col in bpy.data.collections: col.hide_render = False


def worn(x, y):                                    # 1 = bare trodden earth: the open place, and every track and path
    _, i, d = ways.find((x, y, 0)); w = wide[i]; k = .7 + .35 * n(x, y, 3, 9)
    return max(min(1, max(0, (1.45 - d / (w * k + .3)) * 1.6)), min(1, max(0, 1.9 - math.hypot(x * .8, y + 4) / (8.5 + 3 * n(x, y, 5, 8)))))


# ---------------------------------------------------------------- surfaces: pale buff loess, mud plaster that has been patched every year, fieldstone footings
GROUND = mat("loess", (.36, .285, .185), (.45, .365, .245), .3, .7, "worn", (.53, .445, .32), fine=55); ROCK = mat("loess rock", (.33, .29, .23), (.50, .45, .37), 3.5, 1.0, fine=60)
SLAB = mat("bench stone", (.31, .285, .24), (.50, .465, .39), 4.5, 1.0, fine=55); FIELD = mat("fieldstone wall", (.38, .335, .265), (.50, .45, .36), 1.2, 1.0, cells=4.6)
MUD = [mat(f"mud plaster {i}", a, b, .9, .9, fine=22) for i, (a, b) in enumerate((((.40, .31, .205), (.53, .43, .30)), ((.43, .345, .235), (.57, .475, .345)), ((.36, .275, .18), (.49, .39, .27))))]
ROOF = mat("roof mud", (.33, .265, .185), (.43, .36, .255), 1.5, .8); WOOD = mat("beam wood", (.12, .085, .055), (.2, .15, .1), 5, .8); LEAF = mat("tamarisk", (.10, .125, .065), (.17, .195, .11), 6, 0); DRY = mat("dry grass", (.45, .37, .19), (.56, .47, .27), 2, 0)
HIDE = mat("hide", (.03, .022, .017), (.09, .065, .045), 4, .3); WOOL = mat("fleece", (.42, .36, .27), (.55, .48, .37), 6, .9, fine=90); ASS = mat("ass hide", (.20, .17, .145), (.29, .255, .22), 4, .4); JAR = mat("fired jar", (.33, .19, .11), (.42, .26, .16), 3, .4); THORN = mat("thorn", (.13, .10, .065), (.24, .19, .12), 9, 1, fine=70); PIT = mat("pit earth", (.23, .18, .12), (.31, .25, .17), 1.2, .9)
TRACKS = mat("track earth", (.47, .395, .28), (.55, .465, .34), .3, .6, fine=55)
SWAP = dict(track=TRACKS, flock=TRACKS, ash=PIT, v11_ash=PIT, mud_plaster=None, mud_plaster_fresh=MUD[2], fieldstone=FIELD, clay_roof=ROOF, brush=THORN, wood=WOOD, goat=HIDE, wool=WOOL, donkey=ASS, jar=JAR, pottery=JAR, steppe=GROUND, v11_pit=PIT, dung=PIT, v11_silo=ROCK, v11_lid=SLAB, limestone=SLAB, leaf=LEAF, v11_leaf=LEAF, wattle=THORN, dog=ASS)
house_of = lambda name: re.split(r" (?:l|r|back|front|roof|b|f|f-) ?|_", name)[0]
for o in bpy.data.objects:
    if o.type == "MESH":
        for s in o.material_slots:
            k = s.material.name.split(".")[0] if s.material else ""
            if k in SWAP: s.link = "OBJECT"; s.material = SWAP[k] or MUD[sum(map(ord, house_of(o.name))) % 3]


def roughen(o, cut, wob):                          # a straight block becomes hand-built: cut up, then pushed about a little
    me = o.data.copy(); mw = o.matrix_world; s = mw.to_scale(); b = bmesh.new(); b.from_mesh(me); bmesh.ops.scale(b, vec=s, verts=b.verts)
    for ax in range(3):
        q = [v.co[ax] for v in b.verts]; lo, hi = min(q), max(q); c = lo + cut
        while c < hi - .06: no, co = [0, 0, 0], [0, 0, 0]; no[ax], co[ax] = 1, c; bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=co, plane_no=no); c += cut
    l, r, _ = mw.decompose(); M = Matrix.Translation(l) @ r.to_matrix().to_4x4()
    for v in b.verts: w = M @ v.co; v.co += Vector([wob * noise.noise(w * 1.6 + Vector((k * 9, 0, 0))) + wob * .35 * noise.noise(w * 5 + Vector((k * 9, 3, 0))) for k in range(3)])
    b.to_mesh(me); b.free(); o.data = me; o.parent = None; o.matrix_world = M


ROCKS = [rock(i) for i in range(9)]
for o in list(bpy.data.objects):
    if o.type != "MESH" or not o.material_slots or o.matrix_world.translation.length > 75: continue
    if re.search(r"brick|socle|roof$|yard|court [bflr]|fieldstone|mud_plaster|_clay$|_brush$|threshold", o.name) and "drying" not in o.name: roughen(o, .3 if o.matrix_world.translation.length < 25 else .6, .07)
    elif o.name == "Bench": roughen(o, .12, .035); o.data.materials.clear(); o.data.materials.append(SLAB); [setattr(s, "link", "DATA") for s in o.material_slots]
    elif re.match(r"Pit\d rim", o.name): l = o.matrix_world.translation.copy(); o.hide_render = True; [put(R.choice(ROCKS), l.x + R.gauss(0, .3), l.y + R.gauss(0, .3), R.uniform(.16, .34), .3) for _ in range(4)]


# ---------------------------------------------------------------- one piece of ground, out to where the v12 terrain takes over
def grid(name, r, st, hole=0., low=.0):
    K = round(2 * r / st); X = [-r + i * st for i in range(K + 1)]; ok = lambda i, j: not (abs(X[i] + st / 2) < hole and abs(X[j] + st / 2) < hole); fade = lambda x, y: .5 * max(0, max(abs(x), abs(y)) / r - .93) / .07 if low else 0
    o = obj(name, [(x, y, z(x, y) + low - fade(x, y) - (.06 if hole and max(abs(x), abs(y)) < hole + st else 0)) for y in X for x in X], [(j * (K + 1) + i, j * (K + 1) + i + 1, (j + 1) * (K + 1) + i + 1, (j + 1) * (K + 1) + i) for j in range(K) for i in range(K) if ok(i, j)], GROUND, smooth=True)
    v = []; [v.extend([w := worn(x, y), w, w, 1]) for y in X for x in X]; o.data.color_attributes.new("worn", "FLOAT_COLOR", "POINT").data.foreach_set("color", v); return o


grid("Ground_near", 15, .125); grid("Ground_mid", 150, 1.0, 14.0, .03)

# ---------------------------------------------------------------- what lies on it: little stone on loess, straw and dung blown about, dry spring grass off the paths
TUFT = [blades(f"tuft{i}", DRY, 46, .3, .16, .004, .16) for i in range(4)]; SHRUB = [blades(f"shrub{i}", LEAF, 260, .5, .34, .012, .34) for i in range(3)]; STRAW = [blades(f"straw{i}", DRY, 14, .02, .16, .0016, .22) for i in range(3)]
inside = [(o.matrix_world.translation.x, o.matrix_world.translation.y) for o in bpy.data.objects if o.type == "MESH" and o.name.endswith("roof")]
free = lambda x, y: all(abs(x - a) > 2.6 or abs(y - b) > 2.6 for a, b in inside) and not (abs(x) < 1.4 and abs(y) < .45)
for _ in range(2600):
    a, r0 = R.uniform(0, 6.28), 17 * R.random() ** .6; x, y = r0 * math.cos(a), r0 * math.sin(a) - 2
    if free(x, y): put(R.choice(ROCKS), x, y, min(.05, .008 * R.paretovariate(1.6)), .2)
for _ in range(1500):
    a, r0 = R.uniform(0, 6.28), 30 * R.random() ** .6; x, y = r0 * math.cos(a), r0 * math.sin(a) - 2
    if free(x, y): put(R.choice(STRAW), x, y, R.uniform(.5, 1.3), -.02, .03)
for _ in range(2500):
    x, y = R.uniform(-80, 80), R.uniform(-80, 80)
    if free(x, y) and R.random() > worn(x, y) * .9: put(R.choice(ROCKS), x, y, min(.35, .03 * R.paretovariate(1.7)), .25)
for _ in range(17000):
    x, y = R.uniform(-95, 95), R.uniform(-95, 95)
    if n(x, y, 7, 6) + .5 * n(x, y, 2, 7) > R.uniform(-.1, .5) and worn(x, y) < .15 and free(x, y): put(R.choice(TUFT), x, y, R.uniform(.25, .8), 0, .15)
for _ in range(900):
    x, y = R.uniform(-145, 145), R.uniform(-145, 145)
    if worn(x, y) < .1 and math.hypot(x, y) > 40 and n(x, y, 22, 11) > R.uniform(-.1, .5): put(R.choice(SHRUB), x, y, R.uniform(.5, 1.2), .1, .1)
for i, (x, y, h) in enumerate(CROWNS): tree(f"Tamarisk_{i}", x, y, (.2, .1, .95), 1.15, .13, 5, LEAF, 34, .16, .66)
for x, y in ((-6.1, 4.5), (6.9, -7.5)):              # beam ends under the eaves of the two houses at the open place
    [obj("Beam", [(sx * .06, sy * .28, sz * .055) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], WOOD, (x - 1.6 + k * .46, y - 1.6, 2.12)) for k in range(8)]
b = bmesh.new(); bmesh.ops.create_cube(b, size=1); me = bpy.data.meshes.new("Witness stone"); b.to_mesh(me); b.free(); me.materials.append(SLAB); STEP = bpy.data.objects.new("Witness stone", me); sc.collection.objects.link(STEP); STEP.location, STEP.scale, STEP.rotation_euler = (1.62, -.30, .07), (.86, .74, .19), (0, 0, .06); bpy.context.view_layer.update(); roughen(STEP, .12, .04)   # "Come up here ... Mind the step": the flat stone at Abiah's end where a witness stands to be heard

# ---------------------------------------------------------------- light and cameras
W = bpy.data.worlds.new("sky"); sc.world = W; W.use_nodes = True; T = W.node_tree; B = T.nodes["Background"]; tc = T.nodes.new("ShaderNodeTexCoord"); se = T.nodes.new("ShaderNodeSeparateXYZ"); cr = T.nodes.new("ShaderNodeValToRGB"); T.links.new(tc.outputs["Generated"], se.inputs[0]); T.links.new(se.outputs[2], cr.inputs[0]); T.links.new(cr.outputs[0], B.inputs[0])
sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN")); sc.collection.objects.link(sun)
LIGHT = {"noon": ((.80, .79, .74), (.30, .43, .70), .85, 4.2, 158, 68, (1, .95, .87))}   # late April, about 11:30 (E01-33): horizon, zenith, sky strength, sun strength, compass, height


def light(k="noon"):
    lo, hi, st, s, az, el, col = LIGHT[k]; E_ = cr.color_ramp.elements; E_[0].color, E_[1].color = (*lo, 1), (*hi, 1); E_[0].position, E_[1].position = 0, .5; B.inputs[1].default_value = st; sun.data.energy = s; sun.data.angle = math.radians(1.2); sun.data.color = col
    a, e = math.radians(az), math.radians(el); sun.rotation_euler = Vector((math.cos(e) * math.sin(a), math.cos(e) * math.cos(a), math.sin(e))).to_track_quat("Z", "Y").to_euler()


CAMS = {  # name: (eye x, y, metres above the ground there), (look-at x, y, z above ground there), lens mm, light
    "open_place": ((-1.3, -13.5, 2.6), (0, 0, .7), 32, "noon"), "from_bench": ((0, 1.9, 1.7), (0, -6, 1.1), 32, "noon"), "arrival": ((-46, 9, 1.7), (-4, -3, 1.0), 40, "noon"), "leaving": ((3.5, -1.0, 1.6), (-22, -13, 1.0), 40, "noon"),
    "east": ((-6, -5, 1.6), (9, -4, 1), 32, "noon"), "north": ((2, -7, 1.6), (-1, 20, 1), 35, "noon"), "wide": ((-60, -70, 22), (0, 0, 0), 32, "noon")}
sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices(); [setattr(d, "use", d.type == "OPTIX") for d in pr.devices]; sc.cycles.device = "GPU"; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.render.threads_mode = "AUTO"
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 960, 540, 100; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = -.35; sc.render.image_settings.file_format = "PNG"; sc.render.use_persistent_data = True
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_end = 6000; light()
if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []; json.dump({k: v for k, v in folk.items() if not k.startswith(("Arrival", "Old witness"))}, open(HERE + "/beersheba_village_folk.json", "w"), indent=0)
    if "--save" in args: bpy.context.preferences.filepaths.save_version = 0; bpy.data.orphans_purge(do_recursive=True); bpy.ops.wm.save_as_mainfile(filepath=HERE + "/beersheba_village_v15.blend", compress=True)
    for k in [a for a in args if a != "--save"]:
        e, t, mm, li = CAMS[k]; light(li); cam.data.lens = mm; cam.location = (e[0], e[1], z(*e[:2]) + e[2]); cam.rotation_euler = (Vector((t[0], t[1], z(*t[:2]) + t[2])) - cam.location).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = OUT + k + ".png"; bpy.ops.render.render(write_still=True); print("SET", k, flush=True)
