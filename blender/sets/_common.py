"""Shared helpers for the set scripts (run inside Blender: blender -b --factory-startup --python <set>.py).

Coordinates: every set script works in its set sheet's plan coordinates (metres, x to the right,
y DOWN the page, as the ASCII plans are drawn). `box()` and friends flip y so that +y on the page
becomes -Y in Blender. Everything is parented to one root empty that is then rotated to the
real compass bearing (Blender +Y = north, +X = east).
"""
import bpy, bmesh, math, os, sys
sys.dont_write_bytecode = True
from mathutils import Vector

ROOT = None
# house constants (Gibeah values; a set script may override them on this module before building)
ROOF, PARA, BEAM_UNDER, SOCLE, THRESH = 2.6, 3.2, 2.0, 1.2, 0.15
COLL = None
MATS = {}

PALETTE = {  # flat colours only; the look comes from the AI pass
    "mud_plaster": (0.42, 0.30, 0.20), "mud_plaster_fresh": (0.30, 0.21, 0.14),
    "fieldstone": (0.46, 0.43, 0.38), "limestone": (0.70, 0.66, 0.58),
    "wood": (0.30, 0.20, 0.12), "brush": (0.36, 0.33, 0.20), "clay_roof": (0.50, 0.38, 0.26),
    "earth": (0.55, 0.45, 0.33), "bedrock": (0.62, 0.58, 0.50), "pottery": (0.62, 0.40, 0.26),
    "charred": (0.12, 0.10, 0.09), "wattle": (0.45, 0.37, 0.22), "straw": (0.72, 0.62, 0.38),
    "dung": (0.25, 0.20, 0.13), "leaf": (0.25, 0.35, 0.15), "water": (0.10, 0.12, 0.14),
    "fig_mannequin": (0.85, 0.85, 0.88), "saul": (0.80, 0.25, 0.20), "kish": (0.25, 0.45, 0.80),
    "servant": (0.30, 0.65, 0.35), "samuel": (0.85, 0.75, 0.30), "avg": (0.75, 0.75, 0.78), "marker": (1.0, 0.85, 0.0),
}


def reset(scene_name):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.name = scene_name
    sc.unit_settings.system = "METRIC"
    return sc


def mat(name):
    if name not in MATS:
        m = bpy.data.materials.new(name)
        m.diffuse_color = (*PALETTE[name], 1.0)
        m.roughness = 0.9
        MATS[name] = m
    return MATS[name]


def collection(name, parent=None, hide=False):
    c = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(c)
    c.hide_render = hide
    c.hide_viewport = hide
    return c


def set_root(name, bearing_deg_ccw):
    """Root empty: rotate z by bearing so the plan lands on its real compass orientation."""
    global ROOT
    ROOT = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(ROOT)
    ROOT.rotation_euler = (0, 0, math.radians(bearing_deg_ccw))
    return ROOT


def use(c):
    global COLL
    COLL = c


def _link(ob, coll=None):
    (coll or COLL).objects.link(ob)
    ob.parent = ROOT
    return ob


def _bm_to_obj(bm, name, material, coll=None):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat(material))
    return _link(bpy.data.objects.new(name, me), coll)


def box(name, x0, x1, y0, y1, z0, z1, material, coll=None):
    """Axis-aligned box in sheet coords (y down the page)."""
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x = x0 + (v.co.x + 0.5) * (x1 - x0)
        v.co.y = -(y0 + (v.co.y + 0.5) * (y1 - y0))
        v.co.z = z0 + (v.co.z + 0.5) * (z1 - z0)
    return _bm_to_obj(bm, name, material, coll)


def cyl(name, x, y, z0, h, r, material, r_top=None, segs=16, coll=None, rot=None):
    """Vertical cylinder/cone standing on z0; rot=(rx, ry, rz) degrees lays it over about its centre."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=r,
                          radius2=r if r_top is None else r_top, depth=h)
    ob = _bm_to_obj(bm, name, material, coll)
    ob.location = (x, -y, z0 + h / 2)
    if rot:
        ob.rotation_euler = tuple(math.radians(a) for a in rot)
    return ob


def sphere(name, x, y, z, r, material, coll=None, scale=(1, 1, 1)):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=r)
    for v in bm.verts:
        v.co = Vector((v.co.x * scale[0] + x, v.co.y * scale[1] - y, v.co.z * scale[2] + z))
    return _bm_to_obj(bm, name, material, coll)


def heightfield(name, x0, x1, y0, y1, nx, ny, zf, material, coll=None):
    """Ground grid in sheet coords; zf(x, y) gives the height."""
    bm = bmesh.new()
    vs = [[bm.verts.new((x0 + (x1 - x0) * i / nx, -(y0 + (y1 - y0) * j / ny), 0)) for j in range(ny + 1)]
          for i in range(nx + 1)]
    for col in vs:
        for v in col:
            v.co.z = zf(v.co.x, -v.co.y)
    for i in range(nx):
        for j in range(ny):
            bm.faces.new((vs[i][j], vs[i + 1][j], vs[i + 1][j + 1], vs[i][j + 1]))
    return _bm_to_obj(bm, name, material, coll)


def wall(name, run0, run1, t0, t1, z0, z1, axis, material, openings=(), coll=None):
    """A wall running along `axis` ('x' or 'y') from run0 to run1, thickness t0..t1 on the other axis.
    openings: (s0, s1, zlo, zhi) along the run; the wall is split into boxes around them."""
    def piece(i, a0, a1, b0, b1):
        if a1 - a0 < 1e-4 or b1 - b0 < 1e-4:
            return
        nm = f"{name}.{i:02d}"
        if axis == "x":
            box(nm, a0, a1, t0, t1, b0, b1, material, coll)
        else:
            box(nm, t0, t1, a0, a1, b0, b1, material, coll)
    i, cur = 0, run0
    for s0, s1, zlo, zhi in sorted(openings):
        piece(i, cur, s0, z0, z1); i += 1
        piece(i, s0, s1, z0, zlo); i += 1
        piece(i, s0, s1, zhi, z1); i += 1
        cur = s1
    piece(i, cur, run1, z0, z1)


def mannequin(name, H, x, y, facing_deg, colour, bow_deg=0.0, z=0.0, coll=None):
    """Plain stand-in figure of stature H. facing_deg: direction the figure faces in sheet coords,
    0 = toward +x, 90 = toward +y (down the page). bow_deg bends the upper body forward at the hip."""
    root = bpy.data.objects.new(name, None)
    _link(root, coll)
    root.location = (x, -y, z)
    root.rotation_euler = (0, 0, math.radians(-facing_deg))  # face +X at 0, page-down at 90
    parts = []
    hip, sh = 0.53 * H, 0.818 * H
    head_h = H / 7.5
    # legs + pelvis (stay upright)
    for s in (-1, 1):
        parts.append(cyl(f"{name}_leg", 0, s * 0.055 * H, 0, hip, 0.035 * H, colour, coll=coll))
    upper = bpy.data.objects.new(f"{name}_upper", None)
    _link(upper, coll)
    upper.parent = root
    upper.location = (0, 0, hip)
    upper.rotation_euler = (0, math.radians(bow_deg), 0)  # bow toward +X (the facing)
    up = [cyl(f"{name}_torso", 0, 0, 0, sh - hip, 0.09 * H, colour, r_top=0.11 * H, coll=coll),
          cyl(f"{name}_neck", 0, 0, sh - hip, 0.05 * H, 0.03 * H, colour, coll=coll),
          sphere(f"{name}_head", 0, 0, H - hip - head_h / 2, head_h / 2, colour, coll=coll,
                 scale=(0.8, 0.75, 1.0))]
    for s in (-1, 1):
        up.append(cyl(f"{name}_arm", 0, s * 0.13 * H, sh - hip - 0.38 * H, 0.36 * H, 0.025 * H, colour, coll=coll))
    for p in parts:
        p.parent = root
    for p in up:
        p.parent = upper
    return root


def camera(name, eye, target, lens_mm, coll=None, ortho_scale=None):
    """eye/target in sheet coords (x, y, z)."""
    cd = bpy.data.cameras.new(name)
    cd.lens = lens_mm
    cd.sensor_width = 36.0
    cd.clip_end = 5000
    if ortho_scale:
        cd.type = "ORTHO"; cd.ortho_scale = ortho_scale
    ob = _link(bpy.data.objects.new(name, cd), coll)
    e = Vector((eye[0], -eye[1], eye[2])); t = Vector((target[0], -target[1], target[2]))
    ob.location = e
    ob.rotation_euler = (t - e).to_track_quat("-Z", "Y").to_euler()
    return ob


def sun(name, azimuth_deg, elevation_deg, coll=None):
    """World-space sun (not parented to the root: azimuth is a true compass bearing)."""
    ld = bpy.data.lights.new(name, "SUN")
    ld.energy = 4.0
    ob = bpy.data.objects.new(name, ld)
    (coll or COLL).objects.link(ob)
    a, e = math.radians(azimuth_deg), math.radians(elevation_deg)
    to_sun = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))
    ob.rotation_euler = (-to_sun).to_track_quat("-Z", "Y").to_euler()
    ob.location = to_sun * 50
    sc = bpy.context.scene
    sc.display.light_direction = to_sun  # Workbench shadow direction
    return ob


# ---------------------------------------------------------------- pillared-house parts (kit/pillared-house)
def house_walls(tag, x0, x1, y0, y1, t, top, door=None, door_wall="front"):
    """door_wall: "front" = the y1 wall (centre is an x), "east" = the x1 wall (centre is a y)."""
    """Four walls, fieldstone socle to SOCLE, mud plaster above. door=(centre, width, clear) on the front (y1) wall."""
    ops = []
    if door:
        c, w, clear = door
        ops = [(c - w / 2, c + w / 2, 0.0, THRESH + clear + 0.2)]  # +0.2 = lintel beam
    fo, eo = (ops, []) if door_wall == "front" else ([], ops)
    for lo, hi, m in ((0, SOCLE, "fieldstone"), (SOCLE, top, "mud_plaster")):
        wall(f"{tag}_front_{m}", x0, x1, y1 - t, y1, lo, hi, "x", m, fo)
        wall(f"{tag}_back_{m}", x0, x1, y0, y0 + t, lo, hi, "x", m)
        wall(f"{tag}_west_{m}", y0 + t, y1 - t, x0, x0 + t, lo, hi, "y", m)
        wall(f"{tag}_east_{m}", y0 + t, y1 - t, x1 - t, x1, lo, hi, "y", m, eo)
    if door:
        c, w, clear = door
        if door_wall == "front":
            box(f"{tag}_threshold", c - w / 2, c + w / 2, y1 - t, y1 + 0.1, 0, THRESH, "limestone")
            box(f"{tag}_lintel", c - w / 2 - 0.25, c + w / 2 + 0.25, y1 - t, y1 + 0.03,
                THRESH + clear, THRESH + clear + 0.2, "wood")
            # door leaf standing open against the inside of the wall
            box(f"{tag}_door_leaf", c + w / 2 + 0.02, c + w / 2 + 0.08, y1 - t - w, y1 - t, THRESH, THRESH + clear - 0.02, "wood")
        else:
            box(f"{tag}_threshold", x1 - t, x1 + 0.1, c - w / 2, c + w / 2, 0, THRESH, "limestone")
            box(f"{tag}_lintel", x1 - t, x1 + 0.03, c - w / 2 - 0.25, c + w / 2 + 0.25,
                THRESH + clear, THRESH + clear + 0.2, "wood")
            box(f"{tag}_door_leaf", x1 - t - w, x1 - t, c - w / 2 - 0.08, c - w / 2 - 0.02, THRESH, THRESH + clear - 0.02, "wood")


def pillar_row(tag, xc, ys, top=None, y_span=None, along="y"):
    top = BEAM_UNDER if top is None else top
    """A row of monolithic pillars at fixed xc (along='y') or fixed y=xc (along='x'), with the beam on top."""
    for i, y in enumerate(ys):
        px, py = (xc, y) if along == "y" else (y, xc)
        box(f"{tag}_base{i}", px - 0.3, px + 0.3, py - 0.3, py + 0.3, 0, 0.2, "limestone")
        box(f"{tag}_pillar{i}", px - 0.22, px + 0.22, py - 0.22, py + 0.22, 0.2, top, "limestone")
    if y_span:
        if along == "y":
            box(f"{tag}_beam", xc - 0.12, xc + 0.12, y_span[0], y_span[1], top, top + 0.2, "wood")
        else:
            box(f"{tag}_beam", y_span[0], y_span[1], xc - 0.12, xc + 0.12, top, top + 0.2, "wood")


def joists(tag, x0, x1, y0, y1, along, z=None, step=0.5):
    z = BEAM_UNDER if z is None else z
    """Round-ish roof beams at 0.5 m spacing between z and z+0.2. along='x' beams span in x."""
    if along == "x":
        y = y0 + 0.25
        i = 0
        while y < y1:
            box(f"{tag}_j{i}", x0, x1, y - 0.08, y + 0.08, z, z + 0.18, "wood"); y += step; i += 1
    else:
        x = x0 + 0.25
        i = 0
        while x < x1:
            box(f"{tag}_j{i}", x - 0.08, x + 0.08, y0, y1, z, z + 0.18, "wood"); x += step; i += 1


def roof_slab(tag, x0, x1, y0, y1, top=None):
    top = ROOF if top is None else top
    box(f"{tag}_brush", x0, x1, y0, y1, BEAM_UNDER + 0.18, BEAM_UNDER + 0.3, "brush")
    box(f"{tag}_clay", x0, x1, y0, y1, BEAM_UNDER + 0.3, top, "clay_roof")


def parapet(tag, segs, z0=None, h=0.6):
    z0 = ROOF if z0 is None else z0
    for i, (x0, x1, y0, y1) in enumerate(segs):
        box(f"{tag}_para{i}", x0, x1, y0, y1, z0, z0 + h, "mud_plaster")


def upper_room(tag, x0, x1, y0, y_front, t_side, t_front, base=None, wall_h=2.0, window_x=None, door_x=None):
    base = ROOF if base is None else base
    top = base + wall_h
    ops_front = []
    if window_x is not None:
        ops_front.append((window_x - 0.3, window_x + 0.3, base + 0.8, base + 1.6))  # 0.6 x 0.8 (kit: Michal's window)
    if door_x is not None:
        ops_front.append((door_x - 0.4, door_x + 0.4, base, base + 1.7))
    wall(f"{tag}_front", x0, x1, y_front - t_front, y_front, base, top, "x", "mud_plaster", ops_front)
    wall(f"{tag}_back", x0, x1, y0, y0 + t_side, base, top, "x", "mud_plaster")
    wall(f"{tag}_west", y0 + t_side, y_front - t_front, x0, x0 + t_side, base, top, "y", "mud_plaster")
    wall(f"{tag}_east", y0 + t_side, y_front - t_front, x1 - t_side, x1, base, top, "y", "mud_plaster")
    if window_x is not None:
        box(f"{tag}_shutter", window_x + 0.3, window_x + 0.34, y_front - 0.55, y_front + 0.0, base + 0.8, base + 1.6, "wood")
    box(f"{tag}_roof", x0, x1, y0, y_front, top, top + 0.3, "clay_roof")
    parapet(f"{tag}_up", [(x0, x1, y_front - 0.3, y_front), (x0, x1, y0, y0 + 0.3),
                          (x0, x0 + 0.3, y0, y_front), (x1 - 0.3, x1, y0, y_front)], z0=top + 0.3, h=0.6)
    return top + 0.9  # parapet top


def workbench(sc, res=(960, 540)):
    sc.render.engine = "BLENDER_WORKBENCH"  # GPU rule: no Cycles/Eevee while the training runs
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sh = sc.display.shading
    sh.light = "STUDIO"
    sh.color_type = "MATERIAL"
    sh.show_shadows = True
    sh.shadow_intensity = 0.55
    sh.show_cavity = True
    sh.show_object_outline = True
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.exposure = 0.6
    sc.render.image_settings.file_format = "JPEG"
    sc.render.image_settings.quality = 80
    sc.world = bpy.data.worlds.new("sky")
    sc.world.color = (0.62, 0.68, 0.75)


def render_previews(sc, cams, outdir, prefix, views=None, frames=None):
    """views: {camera: [collections to show]}; every collection named in any view is hidden otherwise.
    frames: {camera: frame} for animated shots (default: the current frame)."""
    f0 = sc.frame_current
    os.makedirs(outdir, exist_ok=True)
    views = views or {}
    toggled = {n for names in views.values() for n in names}
    saved = {n: bpy.data.collections[n].hide_render for n in toggled}
    for cname in cams:
        for n in toggled:
            bpy.data.collections[n].hide_render = n not in views.get(cname, toggled)
        sc.frame_set((frames or {}).get(cname, f0))
        sc.camera = bpy.data.objects[cname]
        sc.render.filepath = os.path.join(outdir, f"{prefix}_{cname}.jpg")
        bpy.ops.render.render(write_still=True)
        print("preview:", sc.render.filepath)
    for n, h in saved.items():
        bpy.data.collections[n].hide_render = h
    sc.frame_set(f0)


def finish(sc, script_file, preview_cams, prefix, views=None, frames=None):
    here = os.path.dirname(os.path.abspath(script_file))
    blend = os.path.join(here, os.path.splitext(os.path.basename(script_file))[0] + ".blend")
    workbench(sc)
    bpy.context.preferences.filepaths.save_version = 0  # no .blend1 backups
    bpy.ops.wm.save_as_mainfile(filepath=blend, compress=True)
    print("saved:", blend)
    if "--previews" in sys.argv:
        render_previews(sc, preview_cams, os.path.join(here, "..", "previews"), prefix, views, frames)
