"""Build the Episode 1 terrain sets from the heightmaps made by tools/terrain/dem.py.

blender -b --factory-startup --python blender/terrain/build_terrain.py -- [area ...] [--previews]

Per area: blender/terrain/<area>.blend, 1 unit = 1 m, Z = metres above sea level,
origin at the centre of the area's bounds, +Y north. Ground cover is a colour attribute
("cover") read by one flat material: placeholders for the AI pass, not a look.
--previews renders small Workbench stills (no Cycles, no EEVEE) to blender/previews/.
"""
import bpy, json, math, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PREV = ROOT / "blender" / "previews"
STEP = {"benjamin": 2, "michmash": 1}  # vertex spacing in heightmap pixels: ~55 m / ~28 m

# Crags (Bozez north, Seneh south): our reconstruction. Steepest facing pair of cliffs in the
# Wadi Suweinit on the cleaned GLO-30 ground (tools/terrain/dem.py, 2026-12-18), ~3 km ESE of Geba.
CRAGS = {"Bozez (crag, north; our reconstruction)": (31.85333, 35.29264),
         "Seneh (crag, south; our reconstruction)": (31.85222, 35.29278)}
SITES = ("gibeah", "ramah", "geba", "michmash", "mizpah", "gibeon", "nob", "bethel")

# 1050 BCE ground cover, after bible/land/benjamin-plateau-and-michmash.md section 4
COVER = {
    "fields":    (0.58, 0.38, 0.24),  # grain on terra rossa, plateau top
    "terraces":  (0.47, 0.42, 0.26),  # olives and vines on terraces round the villages
    "garrigue":  (0.52, 0.50, 0.38),  # low rocky scrub between
    "woodland":  (0.25, 0.32, 0.18),  # oak-terebinth on slopes falling west/north-west, and wadi brush
    "limestone": (0.80, 0.77, 0.69),  # bare cliffs and ledges
    "steppe":    (0.78, 0.73, 0.58),  # drying slopes east of Geba and Michmash
}


def load(area):
    meta = json.loads((HERE / f"{area}.json").read_text())
    img = bpy.data.images.load(str(HERE / f"{area}.png"))
    img.colorspace_settings.name = "Non-Color"
    W, H = img.size
    px = np.empty(W * H * 4, np.float32)
    img.pixels.foreach_get(px)
    g = px[0::4].reshape(H, W)[::-1]  # Blender stores rows bottom-up; flip so row 0 = north
    bpy.data.images.remove(img)
    z = meta["elev_min_m"] + g * (meta["elev_max_m"] - meta["elev_min_m"])
    return meta, z


def to_xy(meta, lat, lon):
    b = meta["bounds_deg"]
    latc, lonc = (b["s"] + b["n"]) / 2, (b["w"] + b["e"]) / 2
    return ((lon - lonc) * 111320 * math.cos(math.radians(latc)), (lat - latc) * 110574)


def height_at(meta, z, lat, lon):
    b = meta["bounds_deg"]
    r = (b["n"] - lat) / meta["pixel_deg"]
    c = (lon - b["w"]) / meta["pixel_deg"]
    r0, c0 = int(r), int(c)
    fr, fc = r - r0, c - c0
    q = z[r0:r0 + 2, c0:c0 + 2]
    return float(q[0, 0] * (1 - fr) * (1 - fc) + q[0, 1] * (1 - fr) * fc + q[1, 0] * fr * (1 - fc) + q[1, 1] * fr * fc)


def places():
    P = json.load(open(ROOT / "atlas" / "places.json", encoding="utf-8-sig"))
    return {p["id"].split("/")[1]: (p["lat"], p["lon"], p["name"]) for p in P}


def cover(meta, z, lats, lons, P):
    dx, dy = meta["pixel_m"]
    gy, gx = np.gradient(z, dy * 1.0, dx * 1.0)
    slope = np.degrees(np.arctan(np.hypot(gx, gy)))
    aspect_w = -gx  # positive where the ground falls to the west
    LAT, LON = np.meshgrid(lats, lons, indexing="ij")
    km = lambda la, lo: np.hypot((LON - lo) * 111.32 * math.cos(math.radians(la)), (LAT - la) * 110.574)
    near = np.min([km(P[s][0], P[s][1]) for s in SITES if s in P], axis=0)
    out = np.empty(z.shape + (3,), np.float32)
    cls = np.full(z.shape, "garrigue", object)
    cls[(slope < 8) & (z > 640)] = "fields"
    cls[(slope >= 6) & (slope < 22) & (near < 1.5)] = "terraces"
    cls[(slope >= 8) & (slope < 30) & (near >= 1.5) & ((aspect_w > 0.05) | (z < 650)) & (LON < 35.27)] = "woodland"
    east = np.clip((LON - 35.27) / 0.04, 0, 1)  # dries out over ~4 km east of Geba-Michmash
    rng = np.random.default_rng(7).random(z.shape)
    cls[(rng < east) & (cls != "terraces")] = "steppe"
    cls[slope >= 30] = "limestone"
    for k, c in COVER.items():
        out[cls == k] = c
    return out


def build(area):
    meta, zfull = load(area)
    s = STEP[area]
    z = zfull[::s, ::s]
    b = meta["bounds_deg"]
    H, W = z.shape
    lats = b["n"] - np.arange(H) * meta["pixel_deg"] * s
    lons = b["w"] + np.arange(W) * meta["pixel_deg"] * s
    x0, y0 = to_xy(meta, b["n"], b["w"])
    dx, dy = meta["pixel_m"][0] * s, meta["pixel_m"][1] * s
    X, Y = np.meshgrid(x0 + np.arange(W) * dx, y0 - np.arange(H) * dy)
    verts = np.stack([X.ravel(), Y.ravel(), z.ravel()], 1).astype(np.float32)
    i = np.arange(H * W).reshape(H, W)
    a, bb, c, d = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, 1:].ravel(), i[1:, :-1].ravel()
    quads = np.stack([a, d, c, bb], 1)  # counter-clockwise seen from above

    bpy.ops.wm.read_factory_settings(use_empty=True)
    me = bpy.data.meshes.new(f"terrain_{area}")
    me.vertices.add(len(verts))
    me.vertices.foreach_set("co", verts.ravel())
    me.loops.add(quads.size)
    me.loops.foreach_set("vertex_index", quads.ravel().astype(np.int32))
    me.polygons.add(len(quads))
    me.polygons.foreach_set("loop_start", np.arange(0, quads.size, 4, dtype=np.int32))
    me.update(calc_edges=True)
    me.validate()

    P = places()
    col = cover(meta, z, lats, lons, P).reshape(-1, 3)
    attr = me.color_attributes.new("cover", "FLOAT_COLOR", "POINT")
    attr.data.foreach_set("color", np.concatenate([col, np.ones((len(col), 1), np.float32)], 1).ravel())
    me.color_attributes.active_color = attr

    mat = bpy.data.materials.new("ground_cover_1050BCE")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    an = nt.nodes.new("ShaderNodeAttribute")
    an.attribute_name = "cover"
    nt.links.new(an.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.95
    me.materials.append(mat)

    ob = bpy.data.objects.new(f"terrain_{area}", me)
    bpy.context.scene.collection.objects.link(ob)
    for p in me.polygons:
        p.use_smooth = True

    # markers: red pins, 1 m = 1 unit; name = site
    mk = bpy.data.collections.new("markers")
    bpy.context.scene.collection.children.link(mk)
    red = bpy.data.materials.new("marker")
    red.diffuse_color = (0.85, 0.08, 0.05, 1)
    pins = {}
    for k in SITES:
        if k in P and b["s"] < P[k][0] < b["n"] and b["w"] < P[k][1] < b["e"]:
            pins[P[k][2]] = (P[k][0], P[k][1])
    for nm, ll in CRAGS.items():
        if b["s"] < ll[0] < b["n"] and b["w"] < ll[1] < b["e"]:
            pins[nm] = ll
    pin_h = 120 if area == "benjamin" else 40
    for nm, (la, lo) in pins.items():
        x, y = to_xy(meta, la, lo)
        pm = bpy.data.meshes.new(nm)
        import bmesh
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=pin_h / 12, radius2=0, depth=pin_h)
        bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, pin_h / 2))
        bm.to_mesh(pm)
        bm.free()
        pm.materials.append(red)
        po = bpy.data.objects.new(nm, pm)
        po.location = (x, y, height_at(meta, zfull, la, lo))
        po["lat"], po["lon"] = la, lo
        mk.objects.link(po)

    sc = bpy.context.scene
    sc.unit_settings.system = "METRIC"
    sc["terrain_meta"] = json.dumps(meta)
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading
    sh.light, sh.color_type = "STUDIO", "VERTEX"
    sh.studio_light = "outdoor.sl"
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.exposure = 0.0
    sh.show_shadows, sh.show_cavity = True, True
    sh.shadow_intensity = 0.6
    sc.display.light_direction = (-0.55, -0.35, 0.75)
    sc.world = bpy.data.worlds.new("sky")
    sc.world.color = (0.62, 0.72, 0.84)
    cam_data = bpy.data.cameras.new("cam")
    cam_data.clip_start, cam_data.clip_end = 1, 60000
    cam = bpy.data.objects.new("cam", cam_data)
    sc.collection.objects.link(cam)
    sc.camera = cam
    bpy.context.preferences.filepaths.save_version = 0  # no .blend1 backups
    out = HERE / f"{area}.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True)
    print(f"BUILT {out.name}: {len(verts)} verts, {len(quads)} quads, pins {list(pins)}")
    return meta, zfull, cam


def highest(meta, z, lat0, lat1, lon):
    """Highest point on a north-south transect: a rim to stand on."""
    lats = np.linspace(lat0, lat1, 40)
    return max(((height_at(meta, z, la, lon), (la, lon)) for la in lats))[1]


def shoot(meta, z, cam, name, frm, to, eye=None, lens=35, alt=None, hide_pins=False):
    """frm/to are (lat, lon); eye = metres above ground at frm, or alt = absolute altitude."""
    import mathutils
    sc = bpy.context.scene
    fx, fy = to_xy(meta, *frm)
    tx, ty = to_xy(meta, *to)
    fz = alt if alt is not None else height_at(meta, z, *frm) + eye
    tz = height_at(meta, z, *to)
    if eye is not None:  # eye level: look near the horizon, not down at the target's feet
        tz = max(tz, fz - 0.07 * math.hypot(tx - fx, ty - fy))
    cam.location = (fx, fy, fz)
    d = mathutils.Vector((tx - fx, ty - fy, tz - fz))
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens
    for o in bpy.data.collections["markers"].objects:  # never film from inside our own pin
        o.hide_render = hide_pins or math.hypot(o.location.x - fx, o.location.y - fy) < 250
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1280, 640, 100
    sc.render.image_settings.file_format = "JPEG"
    sc.render.image_settings.quality = 82
    sc.render.filepath = str(PREV / f"{name}.jpg")
    bpy.ops.render.render(write_still=True)
    print("PREVIEW", name)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    areas = [a for a in argv if not a.startswith("--")] or list(STEP)
    PREV.mkdir(parents=True, exist_ok=True)
    P = places()
    ll = lambda k: P[k][:2]
    for area in areas:
        meta, z, cam = build(area)
        if "--previews" not in argv:
            continue
        if area == "benjamin":
            shoot(meta, z, cam, "terrain_benjamin_air", (31.770 + 0.012, 35.205), (31.86, 35.24), alt=2600, lens=30)
            shoot(meta, z, cam, "terrain_benjamin_eye_gibeah_north", ll("gibeah"), ll("mizpah"), eye=1.7, lens=28, hide_pins=True)
            shoot(meta, z, cam, "terrain_benjamin_eye_gibeah_to_michmash", (31.82306, 35.23111), ll("michmash"), eye=1.7, lens=50)
        else:
            shoot(meta, z, cam, "terrain_michmash_air", (31.840 + 0.007, 35.250), (31.858, 35.283), alt=1250, lens=30)
            # Geba's summit (highest ground within 250 m of the atlas point; tools/terrain/dem.py --sight)
            shoot(meta, z, cam, "terrain_michmash_eye_geba_to_michmash", (31.85833, 35.26222), ll("michmash"), eye=1.7, lens=50)
            south_rim = highest(meta, z, 31.8470, 31.8515, 35.2928)  # above Seneh, looking north across to Bozez
            shoot(meta, z, cam, "terrain_michmash_eye_crags_from_south_rim", south_rim, CRAGS["Bozez (crag, north; our reconstruction)"], eye=1.7, lens=35)
            shoot(meta, z, cam, "terrain_michmash_air_gorge_low", (31.8505, 35.3020), (31.8580, 35.2700), alt=720, lens=30)
