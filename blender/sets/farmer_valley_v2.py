"""The farmer's well and village as ONE locked set (E01-93). Every shot at the well starts from a render of this model.

  blender -b --factory-startup --python blender/sets/farmer_valley_v2.py -- [CAM ...] [--fast] [--save]
Renders to KingsData/sets/farmer-valley/<CAM>.png; --save writes farmer_valley_v2.blend beside this file.
Metres. Origin = the well, z 0 = valley floor, +Y = toward the village, +X = right as seen from the well.
Placed to match the filmed shot O01-well-home v2: points measured in that picture are thrown onto the ground (`hit`).
Plan of record: bible/sets/farmer-village-well.md (houses about 115-125 m off, 12 m up; fig, strip, stones, riverbed).
"""
import bpy, bmesh, math, random, sys
from mathutils import Matrix, Vector, noise
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = "C:/Users/baerc/KingsData/sets/farmer-valley/"
R = random.Random(12)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
F = 2322 / 1672                                   # 50 mm lens, picture 1672 x 941
HOME, HORIZON = Vector((.3, -1.9, 1.25)), 350     # the camera of the filmed shot


def n(x, y, s, k=0.): return noise.noise(Vector((x / s, y / s, k)))


def z(x, y):
    t = min(1, max(0, (y - 9) / 103)); up = (12 - .085 * (x + 22)) * (t ** 1.12)            # long even slope, a little higher on the left
    if y > 112: up -= .02 * (y - 112)
    bed = -.9 * math.exp(-((y + 24 + 3 * math.sin(x / 23)) / 6) ** 2)                        # the dry riverbed
    far = 0 if y > -70 else 26 * (1 - math.exp(-((y + 70) / 210) ** 2)) * (.75 + .5 * n(x, y, 260, 3))
    side = 9 * (1 - math.exp(-(max(0, abs(x) - 90) / 130) ** 2)) * (.7 + .6 * n(x, y, 150, 5))
    rough = min(1, max(0, (math.hypot(x, y) - 5) / 14))
    ledge = far + side; ledge += .9 * min(1, max(0, ledge / 3)) * (abs((ledge / 2.6 + .6 * n(x, y, 60, 8)) % 1 - .5) * 2) ** 3
    return up + bed + ledge + rough * (.55 * n(x, y, 17) + .16 * n(x, y, 4, 2)) + .03 * n(x, y, 1.1, 4)


def hit(px, py):
    d = Vector(((px - 836) / 1672 / F, 1, (HORIZON - py) / 1672 / F)); p = HOME.copy()
    while p.y < 135 and p.z > z(p.x, p.y): p += d * (.02 + .004 * p.y)
    return p.x, p.y


PATH = [hit(*q) for q in ((330, 158), (225, 190), (215, 222), (330, 280), (470, 325), (590, 378), (690, 450), (720, 560), (730, 700))] + [(-.2, 3.2), (-1.0, 1.2)]
BUSH = hit(172, 712)
# x, y, width, depth, height, turn, name, door side; three compounds of kin (plan table, section 3)
HOUSES = [(-33.5, 116.5, 8, 9, 2.6, -12, "Farmer", "s"), (-25.2, 119, 6.6, 6.6, 2.4, 6, "Farmer_brother", "w"), (-9.5, 124, 12, 9, 2.8, 5, "Landowner", "s"), (1.6, 119, 7, 7.5, 2.5, -8, "Landowner_kin", "w"), (-57, 121, 8, 7.5, 2.5, 14, "Neighbour", "s"), (-48.5, 126.5, 7, 6.5, 2.4, -6, "Neighbour_kin", "w")]
FIG = (-34, 54); STONES = [(-17 - 3.6 * i, 23 + .8 * (i % 2)) for i in range(5)]   # left of the path, as in the approved plan


def seg(p, a, b):
    ax, ay = a; bx, by = b; l = (bx - ax) ** 2 + (by - ay) ** 2; t = min(1, max(0, ((p[0] - ax) * (bx - ax) + (p[1] - ay) * (by - ay)) / l)); return math.hypot(p[0] - ax - t * (bx - ax), p[1] - ay - t * (by - ay))


def worn(x, y):                                    # 1 = bare trodden earth
    d = min(seg((x, y), a, b) for a, b in zip(PATH, PATH[1:])); w = .75 + .5 * n(x, y, 3, 9) + .012 * max(0, 40 - y)
    return max(min(1, max(0, 1.5 - d / w)), min(1, max(0, 1.7 - math.hypot(x, y) / (5.2 + 2 * n(x, y, 4, 8)))))


# ---------------------------------------------------------------- materials: matte, colour broken up at three sizes, real relief
def mat(name, a, b, scale=3., bump=.5, attr=None, c=None, cells=0., fine=40, peb=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; N, L = t.nodes.new, t.links.new; P = t.nodes["Principled BSDF"]; P.inputs["Roughness"].default_value = .95; P.inputs["Specular IOR Level"].default_value = .12
    g = N("ShaderNodeNewGeometry"); co = N("ShaderNodeTexCoord").outputs["Object"] if cells else g.outputs["Position"]

    def nz(s, d=9): x = N("ShaderNodeTexNoise"); x.inputs["Scale"].default_value = s; x.inputs["Detail"].default_value = d; x.inputs["Roughness"].default_value = .62; L(co, x.inputs["Vector"]); return x.outputs[0]

    def mix(f, p, q, mode="MIX"):
        x = N("ShaderNodeMix"); x.data_type = "RGBA"; x.blend_type = mode
        for v, i in ((f, 0), (p, 6), (q, 7)):
            if hasattr(v, "node"): L(v, x.inputs[i])
            else: x.inputs[i].default_value = v
        return x.outputs[2]

    def ramp(v, lo, hi): x = N("ShaderNodeMapRange"); L(v, x.inputs[0]); x.inputs[1].default_value = lo; x.inputs[2].default_value = hi; return x.outputs[0]
    col = mix(ramp(nz(scale), .36, .64), (*a, 1), (*b, 1)); col = mix(.55, col, mix(ramp(nz(scale * 7), .3, .7), (.55, .55, .55, 1), (1.3, 1.3, 1.3, 1)), "MULTIPLY")
    if attr:
        x = N("ShaderNodeVertexColor"); x.layer_name = attr; col = mix(x.outputs[0], col, mix(ramp(nz(1.7), .3, .7), (*c, 1), tuple(v * .84 for v in c) + (1,)))
    h = nz(fine); hs = .012
    if peb:                                       # small stones pressed into the earth, two sizes
        for s_, amt, hh in ((9., .30, 1.6), (26., .42, .8)):
            v = N("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = s_; v.inputs["Randomness"].default_value = 1; L(co, v.inputs["Vector"]); s = N("ShaderNodeSeparateColor"); L(v.outputs["Color"], s.inputs[0])
            q = N("ShaderNodeMath"); q.operation = "MULTIPLY"; L(ramp(v.outputs["Distance"], .42, .26), q.inputs[0]); k = N("ShaderNodeMath"); k.operation = "LESS_THAN"; L(s.outputs[0], k.inputs[0]); k.inputs[1].default_value = amt; L(k.outputs[0], q.inputs[1])
            col = mix(q.outputs[0], col, mix(s.outputs[1], (.25, .215, .165, 1), (.45, .405, .33, 1))); j = N("ShaderNodeMath"); j.operation = "MULTIPLY_ADD"; L(q.outputs[0], j.inputs[0]); j.inputs[1].default_value = hh; L(h, j.inputs[2]); h = j.outputs[0]
        hs = .02
    if cells:                                     # rough fieldstone wall
        v = N("ShaderNodeTexVoronoi"); v.feature = "DISTANCE_TO_EDGE"; v.inputs["Scale"].default_value = cells; w = N("ShaderNodeMapping"); w.inputs["Scale"].default_value = (1, 1, 1.75); L(co, w.inputs[0]); L(w.outputs[0], v.inputs["Vector"])
        v2 = N("ShaderNodeTexVoronoi"); v2.inputs["Scale"].default_value = cells; L(w.outputs[0], v2.inputs["Vector"]); s = N("ShaderNodeSeparateColor"); L(v2.outputs["Color"], s.inputs[0])
        col = mix(.7, col, mix(s.outputs[0], (.6, .58, .55, 1), (1.3, 1.25, 1.2, 1)), "MULTIPLY"); e = ramp(v.outputs[0], 0, .07); col = mix(e, (.27, .215, .155, 1), col); h2 = N("ShaderNodeMath"); h2.operation = "MULTIPLY_ADD"; L(e, h2.inputs[0]); h2.inputs[1].default_value = 3; L(h, h2.inputs[2]); h = h2.outputs[0]; hs = .03
    L(col, P.inputs["Base Color"]); B = N("ShaderNodeBump"); B.inputs["Strength"].default_value = bump; B.inputs["Distance"].default_value = hs; L(h, B.inputs["Height"]); L(B.outputs[0], P.inputs["Normal"]); return m


GROUND = mat("ground", (.205, .16, .10), (.30, .245, .165), .35, 1.0, "worn", (.385, .325, .24), peb=1)
ROCK = mat("rock", (.27, .24, .195), (.46, .42, .355), 3.5, 1.0, fine=60)
SLAB = mat("slab", (.20, .185, .155), (.43, .405, .35), 4.5, 1.0, fine=55)
WALLS = mat("wall", (.40, .335, .25), (.52, .45, .35), 1.2, 1.0, cells=5.2)
ROOF = mat("roof", (.27, .22, .16), (.36, .30, .22), 1.5, .8)
WOOD = mat("wood", (.12, .085, .055), (.2, .15, .1), 5, .8); DARK = mat("dark", (.004, .004, .004), (.006, .006, .006), 1, 0)
DRY = mat("dry grass", (.40, .33, .17), (.52, .44, .25), 2, 0); LEAF = mat("tamarisk", (.10, .125, .065), (.17, .195, .11), 6, 0); FIGL = mat("fig leaf", (.07, .12, .03), (.12, .18, .05), 6, 0); STUB = mat("stubble", (.45, .37, .19), (.56, .48, .27), 2, 0)
GRAVEL = mat("gravel", (.40, .37, .32), (.52, .49, .43), 3, 1.0)


def obj(name, verts, faces, m, loc=(0, 0, 0), smooth=False):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.materials.append(m)
    if smooth: me.shade_smooth()
    o = bpy.data.objects.new(name, me); o.location = loc; sc.collection.objects.link(o); return o


def grid(name, x0, x1, y0, y1, st, m, hole=None, low=.08):
    X, Y = round((x1 - x0) / st), round((y1 - y0) / st); V = [(x0 + i * st, y0 + j * st) for j in range(Y + 1) for i in range(X + 1)]
    ok = lambda i, j: not hole or not (hole[0] < x0 + (i + .5) * st < hole[1] and hole[2] < y0 + (j + .5) * st < hole[3])
    o = obj(name, [(x, y, z(x, y) - (low if hole and hole[0] - st < x < hole[1] + st and hole[2] - st < y < hole[3] + st else 0)) for x, y in V], [(j * (X + 1) + i, j * (X + 1) + i + 1, (j + 1) * (X + 1) + i + 1, (j + 1) * (X + 1) + i) for j in range(Y) for i in range(X) if ok(i, j)], m, smooth=True)
    c = o.data.color_attributes.new("worn", "FLOAT_COLOR", "POINT"); v = []
    for x, y in V: w = worn(x, y) if abs(x) < 60 and -15 < y < 130 else 0.; w = max(w, .8 * min(1, max(0, 1.6 - abs(y + 24 + 3 * math.sin(x / 23)) / 4.5))); v += [w, w, w, 1]
    c.data.foreach_set("color", v); return o


grid("Ground_near", -8, 8, -8, 12, .08, GROUND); grid("Ground", -72, 72, -48, 140, .5, GROUND, (-7, 7, -7, 11)); grid("Land", -560, 560, -640, 320, 4, GROUND, (-60, 60, -36, 128), 1.2)


# ---------------------------------------------------------------- stones, grass, bushes: a few shapes, thousands of places, always the same places
def rock(i, flat=.62, sub=4, sharp=.34):
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=1); q = random.Random(i); cuts = [(Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(.2, .7))).normalized(), q.uniform(.5, .82)) for _ in range(9)]
    for v in b.verts:
        p = v.co * 1.1 + Vector((i * 7.3, 0, 0)); v.co *= 1 + sharp * noise.noise(p) + .16 * noise.noise(p * 2.7) + .05 * noise.noise(p * 8); v.co.z *= flat; v.co.x *= 1.22
        v.co.z = min(v.co.z, .5)
        for c, d in cuts:                          # broken faces, as split limestone has
            e = v.co.dot(c) - d * (1 + .05 * noise.noise(p * 5))
            if e > 0: v.co -= c * e * .93
        v.co *= 1 + .022 * noise.noise(p * 17)
    me = bpy.data.meshes.new(f"rock{i}"); b.to_mesh(me); b.free(); me.materials.append(ROCK); me.shade_smooth(); return me


def blades(name, m, k, h, lean, wd, spread):
    V, F_ = [], []
    for _ in range(k):
        a, r0 = R.uniform(0, 6.28), spread * R.random(); x, y = r0 * math.cos(a), r0 * math.sin(a); a2 = a + R.uniform(-1, 1); H = h * R.uniform(.45, 1.1); l = lean * R.uniform(.3, 1.3); c, s = math.cos(a2), math.sin(a2); q = len(V)
        for u, w in ((0, 1), (.55, .75), (1, .08)): V += [(x + c * l * u * u - s * wd * w, y + s * l * u * u + c * wd * w, H * u), (x + c * l * u * u + s * wd * w, y + s * l * u * u - c * wd * w, H * u)]
        F_ += [(q, q + 1, q + 3, q + 2), (q + 2, q + 3, q + 5, q + 4)]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F_); me.materials.append(m); return me


def put(me, x, y, s, sink=0., tilt=.25):
    o = bpy.data.objects.new(me.name, me); o.location = (x, y, z(x, y) - sink * s); o.scale = [s * R.uniform(.8, 1.25) for _ in "xyz"]; o.rotation_euler = (R.uniform(-tilt, tilt), R.uniform(-tilt, tilt), R.uniform(0, 6.28)); sc.collection.objects.link(o); return o


ROCKS = [rock(i) for i in range(9)]; TUFT = [blades(f"tuft{i}", DRY, 46, .3, .16, .004, .16) for i in range(4)]
line = lambda *q: [hit(*p) for p in q]
rows = [line((0, 245), (150, 268), (360, 300)), line((400, 350), (430, 365), (520, 375)), line((640, 210), (900, 185), (1100, 190)), line((830, 390), (1000, 380), (1200, 380)), line((290, 215), (420, 225), (600, 235)), [(4, 40), (22, 43), (44, 39)], [(-52, 60), (-30, 66)], [(8, 78), (30, 82), (55, 76)]]
for L_ in rows:                                    # old field edges
    for a, b in zip(L_, L_[1:]):
        for _ in range(int(math.dist(a, b) * 9)): u = R.random(); put(R.choice(ROCKS), a[0] + u * (b[0] - a[0]) + R.gauss(0, .45), a[1] + u * (b[1] - a[1]) + R.gauss(0, .45), R.uniform(.07, .30), .2)
for _ in range(15000):                             # loose stones: mostly small, thinned on the trodden ground
    x, y = R.uniform(-70, 70), R.uniform(-46, 128); s = min(.5, .035 * R.paretovariate(1.75))
    if R.random() > worn(x, y) * .93: put(R.choice(ROCKS), x, y, s, .25)
for _ in range(5200): a, r0 = R.uniform(0, 6.28), 1.6 + 12 * R.random() ** .7; put(R.choice(ROCKS), r0 * math.cos(a), r0 * math.sin(a), min(.07, .009 * R.paretovariate(1.5)), .2)
for _ in range(1500): x = R.uniform(-70, 70); put(R.choice(ROCKS), x, -24 - 3 * math.sin(x / 23) + R.gauss(0, 3), min(.4, .06 * R.paretovariate(1.8)), .2)
for _ in range(30000):
    x, y = R.uniform(-70, 70), R.uniform(-46, 128)
    if n(x, y, 7, 6) + .5 * n(x, y, 2, 7) > R.uniform(-.25, .35) and worn(x, y) < .2: put(R.choice(TUFT), x, y, R.uniform(.22, .75), 0, .15)
for px, py, w_, k in ((85, 440, .8, 90), (1130, 425, 1.3, 90), (950, 355, 1.6, 45)):  # the taller dry patches in the picture
    c = hit(px, py)
    for _ in range(k): x, y = c[0] + R.gauss(0, w_), c[1] + R.gauss(0, w_ * .6); put(R.choice(TUFT), x, y, R.uniform(.7, 1.25), 0, .12)


def limb(p, d, l, r, k, tw, S, spread=.7):          # a small real tree: branches that divide, sprays at the tips
    q = p + d * l; S.append((p, q, r, r * .72))
    if k == 0: tw.append((q, d)); return
    for _ in range(3 if k > 1 else 4): e = (d + Vector((R.gauss(0, spread), R.gauss(0, spread), R.gauss(.12, spread * .6)))).normalized(); limb(q, e, l * R.uniform(.62, .88), r * .62, k - 1, tw, S, spread)


def tree(name, x, y, trunk, l, r, k, leaf, ln, size, spread=.7, flat=0):
    S, tw = [], []; limb(Vector((0, 0, -.05)), Vector(trunk).normalized(), l, r, k, tw, S, spread); V, F_ = [], []
    for p, q, r1, r2 in S:
        u = (q - p).normalized(); s = u.orthogonal().normalized(); t = u.cross(s); b = len(V)
        for c, rr in ((p, r1), (q, r2)): V += [c + (s * math.cos(a * 1.0472) + t * math.sin(a * 1.0472)) * rr for a in range(6)]
        F_ += [(b + a, b + (a + 1) % 6, b + 6 + (a + 1) % 6, b + 6 + a) for a in range(6)]
    obj(name + "_wood", V, F_, WOOD, (x, y, z(x, y)), True); V, F_ = [], []
    for q, d in tw:
        for _ in range(ln):
            e = (d * .6 + Vector((R.gauss(0, .75), R.gauss(0, .75), R.gauss(.1, .5)))).normalized(); o = q + e * R.uniform(-.3, .3) * l; s = e.orthogonal().normalized(); s = (s * math.cos(R.random() * 6)+ e.cross(s) * math.sin(R.random() * 6)).normalized(); b = len(V); a = size * R.uniform(.6, 1.3); w = a * (.5 if flat else .05)
            V += [o, o + e * a * .5 + s * w, o + e * a, o + e * a * .5 - s * w]; F_.append((b, b + 1, b + 2, b + 3))
    obj(name + "_leaves", V, F_, leaf, (x, y, z(x, y)))


tree("Tamarisk", *BUSH, (.42, .1, .9), .30, .034, 5, LEAF, 60, .06, .62)
tree("Fig", *FIG, (.12, 0, 1), 1.35, .17, 5, FIGL, 9, .2, .7, 1)
for i in range(16): x = R.uniform(-60, 62); tree(f"Scrub{i}", x, R.uniform(70, 124) if i % 3 else R.uniform(-60, -30), (0, 0, 1), .3, .02, 3, LEAF, 26, .1, .9)

SHRUB = [blades(f"shrub{i}", LEAF, 260, .5, .34, .012, .34) for i in range(3)]
for _ in range(9000):                              # the hills around: thorn scrub and boulders, thicker in the folds
    x, y = R.uniform(-420, 420), R.uniform(-420, 260)
    if (abs(x) < 72 and -48 < y < 140) or n(x, y, 45, 6) + .5 * n(x, y, 12, 7) < R.uniform(-.3, .4): continue
    put(R.choice(SHRUB), x, y, R.uniform(.7, 2.0), .1, .1) if R.random() < .55 else put(R.choice(ROCKS), x, y, min(1.6, .28 * R.paretovariate(1.6)), .35)
for _ in range(420):                               # and a little of the same scrub on the near slope
    x, y = R.uniform(-70, 70), R.uniform(14, 128)
    if worn(x, y) < .1 and n(x, y, 16, 11) > R.uniform(-.1, .5): put(R.choice(SHRUB), x, y, R.uniform(.35, .85), .1, .1)

# ---------------------------------------------------------------- the well
o = obj("Shaft", [(math.cos(a / 24 * 6.2832) * .40, math.sin(a / 24 * 6.2832) * .40, h) for h in (.44, -6) for a in range(24)], [(a, (a + 1) % 24, 24 + (a + 1) % 24, 24 + a) for a in range(24)] + [tuple(range(24, 48))], ROCK)
for ring, (h, rr, cnt) in enumerate(((.13, .66, 11), (.36, .64, 10))):
    for i in range(cnt):
        a = (i + .5 * ring) / cnt * 6.2832; k = bpy.data.objects.new("Ring_stone", rock(20 + i + 20 * ring, .8, 4, .26)); k.location = (rr * math.cos(a), rr * math.sin(a), h); k.scale = (.19 * R.uniform(.95, 1.25), .27 * R.uniform(.9, 1.1), .19); k.rotation_euler = (0, 0, a); sc.collection.objects.link(k)


def slab():
    V = [(0, 0, .105)]; F_ = []
    prof = ((.18, .105), (.33, .10), (.42, .09), (.455, .065), (.465, .0), (.455, -.07), (.42, -.09), (.18, -.09))
    for r0, h in prof:
        for a in range(96): u = a / 96 * 6.2832; c, s = math.cos(u), math.sin(u); e = 1 + (.05 * noise.noise(Vector((c * 1.6, s * 1.6, 3))) + .018 * noise.noise(Vector((c * 7, s * 7, h * 9)))) * (r0 > .4); V.append((c * r0 * e, s * r0 * e, h + .018 * noise.noise(Vector((c * r0 * 6, s * r0 * 6, 1))) + .008 * noise.noise(Vector((c * r0 * 13, s * r0 * 13, 2)))))
    F_ += [(0, 1 + a, 1 + (a + 1) % 96) for a in range(96)]
    for k in range(len(prof) - 1): F_ += [(1 + 96 * k + a, 1 + 96 * (k + 1) + a, 1 + 96 * (k + 1) + (a + 1) % 96, 1 + 96 * k + (a + 1) % 96) for a in range(96)]
    c_ = len(V); V.append((0, 0, -.09)); F_ += [(c_, 1 + 96 * (len(prof) - 1) + (a + 1) % 96, 1 + 96 * (len(prof) - 1) + a) for a in range(96)]
    return obj("Slab", V, F_, SLAB, smooth=True)


SL = slab()
SEAT = put(ROCKS[3], -2.25, 3.6, .42, -.25, .05); SEAT.name = "Old_man_seat"; put(ROCKS[5], 1.5, .9, .22, .1, .05).name = "Loose_stone"
for x, y, r0 in ((2.6, -2.2, .3), (-2.9, -2.6, .2)):   # troughs for the flocks, on the valley side
    for q in range(7): put(ROCKS[q], x + (q - 3) * .2, y + R.gauss(0, .05), r0, -.1)
put(ROCKS[7], -7, -9, 2.6, .55, .02).name = "Spoil_heap"
for x, y in STONES:
    k = put(R.choice(ROCKS), x, y, .3, -.9, .12); k.scale = (.2, .17, .62)
    for _ in range(9): put(R.choice(ROCKS), x + R.gauss(0, .3), y + R.gauss(0, .3), R.uniform(.1, .2), .1)
for i in range(4200):                              # the farmer's strip: cut barley between the fig and the stones
    v = R.random(); y = 24 + 28 * v; x = -17 - 14.4 * R.random() - 5 * v; put(TUFT[i % 4], x, y, R.uniform(.35, .6), 0, .1)


# ---------------------------------------------------------------- the five houses, their yards and the oven
def box(name, x0, x1, y0, y1, z0, z1, m, cut=.35, wob=.05):
    b = bmesh.new(); bmesh.ops.create_cube(b, size=1); [setattr(v, "co", Vector((x0 + (v.co.x + .5) * (x1 - x0), y0 + (v.co.y + .5) * (y1 - y0), z0 + (v.co.z + .5) * (z1 - z0)))) for v in b.verts]
    for ax in range(3):
        lo, hi = ((x0, x1), (y0, y1), (z0, z1))[ax]; c = lo + cut
        while c < hi - .05: q = [0, 0, 0]; q[ax] = 1; co = [0, 0, 0]; co[ax] = c; bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=co, plane_no=q); c += cut
    for v in b.verts: v.co += Vector([wob * noise.noise(v.co * 1.7 + Vector((k * 9, 0, 0))) for k in range(3)])
    me = bpy.data.meshes.new(name); b.to_mesh(me); b.free(); me.materials.append(m); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o


PLASTER = mat("plaster", (.42, .335, .225), (.56, .465, .335), .9, .9, fine=22); PALE = mat("plaster_pale", (.52, .44, .32), (.63, .55, .42), .9, .8, fine=22); JARS = mat("jar", (.33, .19, .11), (.42, .26, .16), 3, .4); HIDE = mat("goat", (.03, .022, .017), (.09, .065, .045), 4, .3)


def block(name, x, y, turn, parts):              # parts: local x0 x1 y0 y1 z0 z1, material
    for q in parts:
        o = box(name, *q[:6], q[6], *(q[7:] or (.35, .07))); o.location = (x, y, 0); o.rotation_euler.z = math.radians(turn)


def low_wall(name, pts, h, m):                    # a rough courtyard wall that follows the ground
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        L_ = math.dist((xa, ya), (xb, yb)); k = max(1, round(L_ / 1.4))
        for i in range(k):
            u, v = i / k, (i + 1) / k; cx, cy = xa + (xb - xa) * (u + v) / 2, ya + (yb - ya) * (u + v) / 2; g = z(cx, cy); block(name, cx, cy, math.degrees(math.atan2(yb - ya, xb - xa)), [(-L_ / k / 2 - .04, L_ / k / 2 + .04, -.27, .27, g - .4, g + h + R.uniform(-.09, .09), m)])


for x, y, w, d, h, turn, name, door in HOUSES:
    g = min(z(x + a * w / 2, y + c * d / 2) for a in (-1, 1) for c in (-1, 1)) - .3; f = max(z(x, y - d / 2), z(x - w / 2, y)); t_ = f + h; s = f + 1.15; X, Y = w / 2, d / 2; P_ = PALE if name.startswith("Landowner") else PLASTER; q = []
    def side(x0, x1, y0, y1, hole=None):          # stone to about 1.1 m, plastered mudbrick above, a doorway where asked
        spans = [(x0, x1, y0, y1)] if not hole else [(x0, hole - .45, y0, y1), (hole + .45, x1, y0, y1)] if x1 - x0 > y1 - y0 else [(x0, x1, y0, hole - .45), (x0, x1, hole + .45, y1)]
        for a in spans: q.append((*a, g, s, WALLS)); q.append((a[0] + .025, a[1] - .025, a[2] + .025, a[3] - .025, s - .25, t_, P_))
        if hole is not None and hole != 0 or hole: a = (hole - .5, hole + .5, y0 + .03, y1 - .03) if x1 - x0 > y1 - y0 else (x0 + .03, x1 - .03, hole - .5, hole + .5); q.append((*a, f + 1.7, t_, P_)); q.append((*a, g, f + .15, WALLS))
    side(-X, X, -Y, -Y + .65, .12 * w if door == "s" else None); side(-X, X, Y - .65, Y); side(-X, -X + .65, -Y, Y, -.12 * d if door == "w" else None); side(X - .65, X, -Y, Y)
    q += [(-X + .6, X - .6, -Y + 1.5, -Y + 1.6, g, t_, DARK, 9, 0), (-X + 1.5, -X + 1.6, -Y + .6, Y - .6, g, t_, DARK, 9, 0), (-X - .1, X + .1, -Y - .1, Y + .1, t_ - .04, t_ + .2, ROOF, .4, .07)]
    for a in ((-X - .06, X + .06, -Y - .06, -Y + .24), (-X - .06, X + .06, Y - .24, Y + .06), (-X - .06, -X + .24, -Y, Y), (X - .24, X + .06, -Y, Y)): q.append((*a, t_ + .1, t_ + .5, P_))       # the low parapet of Deut 22:8
    q += [(-X + .4 + k * .6, -X + .53 + k * .6, -Y - .22, -Y + .1, t_ - .16, t_ - .03, WOOD, 9, 0) for k in range(int((w - .6) / .6))]
    if name == "Landowner": q += [(-X + .3, X - .3, Y - 3.4, Y, t_, t_ + 2.1, PALE), (-X + .2, X - .2, Y - 3.5, Y + .1, t_ + 2.06, t_ + 2.3, ROOF, .4, .07), (-1.2, -.45, Y - 3.43, Y - 3.3, t_ + .3, t_ + 1.6, DARK, 9, 0)]
    block(name, x, y, turn, q)
    for _ in range(26): a = R.uniform(-X - .3, X + .3); put(R.choice(ROCKS), x + a, y - Y - R.uniform(.1, .6), R.uniform(.06, .17), .2)
low_wall("Farmer_yard", [(-38.6, 113), (-38.2, 106.4), (-32.2, 105.6)], 1.15, WALLS); low_wall("Farmer_yard", [(-30.2, 105.5), (-23.4, 106.6), (-22.0, 115.6)], 1.15, WALLS)
low_wall("Landowner_yard", [(-16.4, 121), (-16.0, 111.2), (-7.4, 110.6)], 1.75, PALE); low_wall("Landowner_yard", [(-5.4, 110.5), (4.6, 111.2), (5.0, 116)], 1.75, PALE); low_wall("Neighbour_yard", [(-61.5, 117.5), (-60.6, 111.6), (-54.4, 111.8)], 1.1, WALLS); low_wall("Neighbour_yard", [(-52.4, 112), (-45.4, 114.6), (-45.2, 123)], 1.1, WALLS)
for x, y in ((-36.2, 109.5), (-37.0, 109.9), (-24.6, 113.8), (-13.2, 118.4), (-55.5, 115.6)):   # storage jars in the yards
    b = bmesh.new(); bmesh.ops.create_uvsphere(b, u_segments=20, v_segments=12, radius=1, matrix=Matrix.Translation((0, 0, .46)) @ Matrix.Diagonal((.27, .27, .46, 1))); bmesh.ops.create_cone(b, segments=20, radius1=.13, radius2=.15, depth=.2, matrix=Matrix.Translation((0, 0, .95)), cap_ends=False); me = bpy.data.meshes.new("Jar"); b.to_mesh(me); b.free(); me.materials.append(JARS); me.shade_smooth(); put(me, x, y, 1, .05, .03)
b = bmesh.new()                                    # goats outside the yards, first light, waiting to be taken out
for c, s_ in (((0, 0, .62), (.17, .42, .2)), ((0, .46, .84), (.07, .16, .09)), ((0, .36, .74), (.08, .13, .12)), ((-.09, .26, .24), (.035, .035, .27)), ((.09, .28, .24), (.035, .035, .27)), ((-.09, -.28, .24), (.035, .035, .27)), ((.09, -.26, .24), (.035, .035, .27)), ((.05, .42, .98), (.015, .05, .09)), ((-.05, .42, .98), (.015, .05, .09))): bmesh.ops.create_uvsphere(b, u_segments=12, v_segments=8, radius=1, matrix=Matrix.Translation(c) @ Matrix.Diagonal((*s_, 1)))
GOAT = bpy.data.meshes.new("Goat"); b.to_mesh(GOAT); b.free(); GOAT.materials.append(HIDE); GOAT.shade_smooth()
for _ in range(11): put(GOAT, -43 + R.gauss(0, 2.4), 107 + R.gauss(0, 1.6), R.uniform(.8, 1.02), 0, .02)
ox, oy = -27.6, 109.6; ov = put(ROCKS[1], ox, oy, .62, -.35, .02); ov.name = "Oven"; ov.data = ov.data.copy(); ov.data.materials[0] = ROOF

# ---------------------------------------------------------------- light and cameras
W = bpy.data.worlds.new("sky"); sc.world = W; W.use_nodes = True; T = W.node_tree; B = T.nodes["Background"]; lp = T.nodes.new("ShaderNodeLightPath"); mx = T.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; T.links.new(lp.outputs[0], mx.inputs[0]); T.links.new(mx.outputs[2], B.inputs[0]); tc = T.nodes.new("ShaderNodeTexCoord"); se = T.nodes.new("ShaderNodeSeparateXYZ"); cr = T.nodes.new("ShaderNodeValToRGB")
T.links.new(tc.outputs["Generated"], se.inputs[0]); T.links.new(se.outputs[2], cr.inputs[0]); T.links.new(cr.outputs[0], mx.inputs[7]); E_ = cr.color_ramp.elements
sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN")); sc.collection.objects.link(sun)
LIGHT = {"dawn": ((.62, .68, .93), (.27, .38, .80), 1.25, 0, 3), "early": ((.74, .75, .90), (.25, .38, .80), .95, 3.6, 8), "night": ((.035, .045, .075), (.012, .018, .04), 1.0, .22, 38)}


def light(k):
    lo, hi, st, s, el = LIGHT[k]; E_[0].color, E_[1].color = (*lo, 1), (*hi, 1); mx.inputs[6].default_value = {"dawn": (.86, .87, .93, 1), "early": (.62, .66, .80, 1), "night": (.03, .038, .062, 1)}[k]; E_[0].position, E_[1].position = .0, .45; B.inputs[1].default_value = st; sun.data.energy = s; sun.data.angle = math.radians(1.5)
    sun.data.color = (1, .78, .55) if k == "early" else (.7, .8, 1); a = math.radians(90 - 14); e = math.radians(el); v = Vector((math.cos(e) * math.sin(a), math.cos(e) * math.cos(a), math.sin(e))); sun.rotation_euler = v.to_track_quat("Z", "Y").to_euler()


CAMS = {  # name: (eye x, y, metres above the ground there), (look-at x, y, z above ground there), lens mm, light, stone closed?
    # or (turn left -/right +, tilt up +) in degrees
    "home_up": (HOME, None, 50, "dawn", 1), "talk": ((.45, -2.9, 1.15), (-8, -2.9), 50, "dawn", 1), "walk": ((.36, -2.6, 1.4), (-9.5, -4.3), 40, "dawn", 1),
    "draw": ((.45, -2.3, 1.1), (1.6, -3), 50, "early", 0), "pay": ((.75, -.6, 1.5), (-11, -.8), 60, "early", 1),
    "valley": ((-2.6, 6.5, 1.7), (1, -20, .6), 32, "early", 1), "side_right": ((-8, -1.5, 1.5), (6, 4, .5), 35, "early", 1), "side_left": ((7.5, -2.5, 1.5), (-6, 5, .5), 35, "early", 1),
    "from_ridge": ((-19, 106, 1.6), (-1, 4, 0), 50, "dawn", 1), "path_down": ((-13.5, 58, 1.5), (-1, 0, .4), 40, "dawn", 1), "path_up": ((-1.5, 13, 1.4), (-22, 112, 1), 45, "early", 1),
    "fig_field": ((-9, 10, 1.6), (-30, 54, 1.0), 35, "early", 1), "wide": ((-34, -30, 5), (-8, 50, 1), 28, "early", 1), "above": ((-34, -46, 38), (-9, 40, 0), 26, "early", 1), "night": ((-6, -9, 1.6), (-9, 100, -2), 32, "night", 1)}
# marks: where everyone is in a shot (x, y, height, seated, colour), as plain stand-ins; --marks renders <CAM>-marks.png beside the empty set
GIRL, HIRED, OLD, FATHER = (.8, .5, .1), (.12, .05, .02), (.3, .3, .3), (.75, .6, .1)
MARKS = {"walk": [(-.5, 5.4, 1.32, 0, GIRL), (.55, -.52, 1.75, 1, HIRED), (-2.25, 3.55, 1.7, 1, OLD)], "talk": [(-.76, .98, 1.32, 0, GIRL), (.55, -.52, 1.75, 1, HIRED), (-2.25, 3.55, 1.7, 1, OLD)],
         "draw": [(1.0, .25, 1.32, 0, GIRL)], "pay": [(.12, 1.75, 1.68, 0, FATHER)]}


def stand_in(x, y, h, seated, col):
    m = bpy.data.materials.new("mark"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*col, 1); g = z(x, y); f = h / 1.7; top = (.42 if seated else .72) * f
    parts = [((x, y, g + top + .28 * f), (.21 * f, .14 * f, .34 * f)), ((x, y, g + top + .75 * f), (.1 * f, .11 * f, .13 * f))] + [((x + s * .1 * f, y - (.2 * f if seated else 0), g + (.3 if seated else .43) * f), (.09 * f, (.3 if seated else .09) * f, (.3 if seated else .45) * f)) for s in (-1, 1)]
    b = bmesh.new()
    for c, s in parts: bmesh.ops.create_uvsphere(b, u_segments=24, v_segments=12, radius=1, matrix=Matrix.Translation(c) @ Matrix.Diagonal((*s, 1)))
    me = bpy.data.meshes.new("mark"); b.to_mesh(me); b.free(); me.materials.append(m); me.shade_smooth(); o = bpy.data.objects.new("mark", me); sc.collection.objects.link(o); return o


sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices(); [setattr(d, "use", d.type == "OPTIX") for d in pr.devices]; sc.cycles.device = "GPU"
fast = "--fast" in args; sc.cycles.samples = 24 if fast else 96; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.render.resolution_x, sc.render.resolution_y = (840, 472) if fast else (1672, 941)
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = .45; sc.render.image_settings.file_format = "PNG"
sc.render.use_persistent_data = True
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_end = 3000
if __name__ == "__main__":
    for k in [a for a in args if not a.startswith("--")] or ["home_up"]:
        e, t, mm, li, closed = CAMS[k]; light(li); cam.data.lens = mm; cam.data.shift_y = 0
        if t is None: cam.location = e; cam.rotation_euler = (math.pi / 2, 0, 0); cam.data.shift_y = -(470.5 - HORIZON) / 1672
        else:
            cam.location = (e[0], e[1], z(e[0], e[1]) + e[2])
            cam.rotation_euler = (math.radians(90 + t[1]), 0, math.radians(-t[0])) if len(t) == 2 else (Vector((t[0], t[1], z(t[0], t[1]) + t[2])) - cam.location).to_track_quat("-Z", "Y").to_euler()
        SL.location, SL.rotation_euler = ((0, 0, .6), (0, 0, .4)) if closed else ((-.83, .62, .46), Vector((-.69, .52, .5)).to_track_quat("Z", "Y").to_euler())   # leaning on the far side of the ring
        sc.render.filepath = OUT + ("fast-" if fast else "") + k + ".png"; bpy.ops.render.render(write_still=True); print("SET", k, flush=True)
        if "--marks" in args and k in MARKS:
            people = [stand_in(*m) for m in MARKS[k]]; sc.render.filepath = OUT + k + "-marks.png"; bpy.ops.render.render(write_still=True); [bpy.data.objects.remove(o) for o in people]
    if "--save" in args: bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=__file__.replace(".py", ".blend"), compress=True)
