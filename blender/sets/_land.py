"""Living ground for the blocked-out sets built with _common.py: land, trees, thorn brush, woven sticks, and walls that look hand-built. Geometry only; stage.py gives the real surfaces, by material name.
Sheet coordinates like _common (x right, y DOWN the page, z up). begin(z) sets the ground height function z(x, y) in sheet coordinates."""
import bpy, bmesh, math, random
from mathutils import Vector, noise
import _common as C
C.PALETTE.update(olive=(.21, .23, .15), scrub=(.19, .20, .115), trodden=(.46, .385, .28), twig=(.23, .175, .11), rock=(.47, .43, .36), rope=(.30, .23, .15), green=(.30, .30, .14), ash=(.27, .26, .24), damp=(.17, .13, .085))
R = random.Random(7); Z = None
def begin(z): global Z; Z = z
def n(x, y, s, k=0.): return noise.noise(Vector((x / s, y / s, k)))
def sm(x, a, b): t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)


def mesh(name, V, F, material, smooth=False):       # V already in Blender axes (x, -y, z)
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.materials.append(C.mat(material))
    if smooth: me.shade_smooth()
    return C._link(bpy.data.objects.new(name, me))


def grid(name, x0, x1, y0, y1, st, material="earth", hole=None, dz=0., keep=None):
    X, Y = round((x1 - x0) / st), round((y1 - y0) / st); V = [(x0 + i * st, -(y0 + j * st), Z(x0 + i * st, y0 + j * st) + dz) for j in range(Y + 1) for i in range(X + 1)]; F = []
    for j in range(Y):
        for i in range(X):
            cx, cy = x0 + (i + .5) * st, y0 + (j + .5) * st
            if (hole and hole[0] < cx < hole[1] and hole[2] < cy < hole[3]) or (keep and not keep(cx, cy)): continue
            F.append((j * (X + 1) + i, (j + 1) * (X + 1) + i, (j + 1) * (X + 1) + i + 1, j * (X + 1) + i + 1))
    return mesh(name, V, F, material, True)


def rods(name, paths, r, material="twig", seg=6):   # sticks, withies, ropes: tubes along sheet points
    V, F = [], []
    for P in paths:
        P = [Vector((p[0], -p[1], p[2])) for p in P]; b = len(V); k = len(P)
        for i, p in enumerate(P):
            u = (P[min(i + 1, k - 1)] - P[max(i - 1, 0)]).normalized(); s = u.cross(Vector((.31, .23, .92))).normalized(); t = u.cross(s); rr = r if not isinstance(r, tuple) else r[0] + (r[1] - r[0]) * i / (k - 1); V += [p + (s * math.cos(a / seg * 6.2832) + t * math.sin(a / seg * 6.2832)) * rr for a in range(seg)]
        F += [(b + i * seg + a, b + i * seg + (a + 1) % seg, b + (i + 1) * seg + (a + 1) % seg, b + (i + 1) * seg + a) for i in range(k - 1) for a in range(seg)] + [tuple(range(b, b + seg))[::-1], tuple(range(b + (k - 1) * seg, b + k * seg))]
    return mesh(name, V, F, material, True)


def thorns(name, x0, x1, y0, y1, z0, h, k):         # cut thorn branches heaped along a wall top
    P = []
    for _ in range(k):
        x, y, z = R.uniform(x0, x1), R.uniform(y0, y1), z0 + R.uniform(0, h * .6); a = R.uniform(0, 6.28); d = Vector((math.cos(a), math.sin(a), R.uniform(-.1, .55))); p = Vector((x, y, z)); L = [p.copy()]
        for _ in range(4):
            q = p + d * R.uniform(.05, .13); e = (d + Vector((R.gauss(0, .5), R.gauss(0, .5), R.gauss(.05, .4)))).normalized(); P.append([q, q + e * R.uniform(.06, .16)]); d = (d + Vector((R.gauss(0, .3), R.gauss(0, .3), R.gauss(0, .2)))).normalized(); p = q; L.append(p.copy())
        P.append(L)
    return rods(name, P, .0045, "twig", 4)


def hurdle(name, w, h, parent, y=0.):               # a woven wattle panel, hinged at x = 0, running to -x
    st = [[(-w * i / 8, y + R.gauss(0, .004), .02), (-w * i / 8 + R.gauss(0, .01), y, h * .5), (-w * i / 8 + R.gauss(0, .012), y, h + R.uniform(-.02, .07))] for i in range(9)]; a = rods(name + "_stakes", st, .017, "wood")
    we = [[(-w * i / 16 + .03, y + (.021 if (i + j * 2) % 4 < 2 else -.021) * (i % 2 == 0), .08 + j * (h - .12) / 30 + .006 * math.sin(i + j)) for i in range(17)] for j in range(31)]; b = rods(name, we, .013, "wattle")
    a.parent = b.parent = parent; return b


def tree(name, x, y, trunk=(.12, .05, 1), l=.95, r=.17, k=5, leaf="olive", ln=16, size=.085, spread=.72, wide=.16):
    S, tw = [], []
    def limb(p, d, l, r, k):
        q = p + d * l; S.append((p, q, r, r * .72))
        if k == 0: tw.append((q, d)); return
        for _ in range(3 if k > 1 else 4): e = (d + Vector((R.gauss(0, spread), R.gauss(0, spread), R.gauss(.12, spread * .6)))).normalized(); limb(q, e, l * R.uniform(.62, .88), r * .62, k - 1)
    limb(Vector((0, 0, -.1)), Vector(trunk).normalized(), l, r, k); V, F = [], []
    for p, q, r1, r2 in S:
        u = (q - p).normalized(); s = u.orthogonal().normalized(); t = u.cross(s); b = len(V)
        for c, rr in ((p, r1), (q, r2)): V += [c + (s * math.cos(a * 1.0472) + t * math.sin(a * 1.0472)) * rr for a in range(6)]
        F += [(b + a, b + (a + 1) % 6, b + 6 + (a + 1) % 6, b + 6 + a) for a in range(6)]
    o1 = mesh(name + "_wood", V, F, "wood", True); V, F = [], []
    for q, d in tw:
        for _ in range(ln):
            e = (d * .6 + Vector((R.gauss(0, .75), R.gauss(0, .75), R.gauss(.1, .5)))).normalized(); o = q + e * R.uniform(-.3, .3) * l; s = e.orthogonal().normalized(); s = (s * math.cos(R.random() * 6) + e.cross(s) * math.sin(R.random() * 6)).normalized(); b = len(V); a = size * R.uniform(.6, 1.3); w = a * wide
            V += [o, o + e * a * .5 + s * w, o + e * a, o + e * a * .5 - s * w]; F.append((b, b + 1, b + 2, b + 3))
    o2 = mesh(name + "_leaves", V, F, leaf)
    for o in (o1, o2): o.location = (x, -y, Z(x, y))
    return o1, o2


def clone(objs, x, y, s=1., dz=0.):                 # the same thing somewhere else, turned
    a = R.uniform(0, 6.28)
    for o in objs: c = C._link(bpy.data.objects.new(o.name, o.data)); c.location = (x, -y, Z(x, y) + dz); c.scale = (s, s, s * R.uniform(.85, 1.15)); c.rotation_euler.z = a


def rock(name, x, y, s, seed=0, flat=.7, dz=0., material="rock"):
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=4, radius=1); q = random.Random(seed); cuts = [(Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(.2, .7))).normalized(), q.uniform(.5, .85)) for _ in range(9)]
    for v in b.verts:
        p = v.co * 1.1 + Vector((seed * 7.3, 0, 0)); v.co *= 1 + .34 * noise.noise(p) + .16 * noise.noise(p * 2.7) + .05 * noise.noise(p * 8)
        for c, d in cuts:
            e = v.co.dot(c) - d
            if e > 0: v.co -= c * e * .93
        v.co *= 1 + .025 * noise.noise(p * 15); v.co.z *= flat
    me = bpy.data.meshes.new(name); b.to_mesh(me); b.free(); me.materials.append(C.mat(material)); me.shade_smooth(); o = C._link(bpy.data.objects.new(name, me)); s = s if isinstance(s, tuple) else (s, s, s); o.scale = s; o.location = (x, -y, Z(x, y) + dz); return o


def shrub(name="Shrub", k=200, h=.55):
    V, F = [], []
    for _ in range(k):
        a, r0 = R.uniform(0, 6.28), .3 * R.random(); x, y = r0 * math.cos(a), r0 * math.sin(a); H = h * R.uniform(.4, 1.1); l = .35 * R.uniform(.3, 1.3); c, s = math.cos(a), math.sin(a); q = len(V)
        for u, w in ((0, 1), (.55, .75), (1, .08)): V += [(x + c * l * u * u - s * .012 * w, y + s * l * u * u + c * .012 * w, H * u), (x + c * l * u * u + s * .012 * w, y + s * l * u * u - c * .012 * w, H * u)]
        F += [(q, q + 1, q + 3, q + 2), (q + 2, q + 3, q + 5, q + 4)]
    return mesh(name, V, F, "scrub")


def roughen(names, cut=.45, wob=.055):
    """Blocked-out boxes become hand-built walls: cut finer, every corner a little off, the same wherever two pieces meet."""
    for o in list(bpy.data.objects):
        if o.type != "MESH" or not o.data.materials or o.data.materials[0].name.split(".")[0] not in names or len(o.data.polygons) > 6: continue
        b = bmesh.new(); b.from_mesh(o.data); lo = [min(v.co[i] for v in b.verts) for i in range(3)]; hi = [max(v.co[i] for v in b.verts) for i in range(3)]; th = min(h - l for h, l in zip(hi, lo)); st = max(cut, max(h - l for h, l in zip(hi, lo)) / 40); w = wob * min(1, th / .3)
        for ax in range(3):
            c = math.ceil((lo[ax] + .03) / st) * st
            while c < hi[ax] - .03: q = [0, 0, 0]; q[ax] = 1; co = [0, 0, 0]; co[ax] = c; bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=co, plane_no=q); c += st
        if o.data.materials[0].name.split('.')[0] in ('clay_roof', 'brush') and hi[0] - lo[0] > 1.5:       # roofs sit inside the wall faces, never level with them
            for v in b.verts: v.co.x += .06 if v.co.x < lo[0] + .01 else -.06 if v.co.x > hi[0] - .01 else 0; v.co.y += .06 if v.co.y < lo[1] + .01 else -.06 if v.co.y > hi[1] - .01 else 0
        for v in b.verts: v.co += Vector([w * noise.noise(v.co * 1.7 + Vector((j * 9, 0, 0))) + w * .4 * noise.noise(v.co * 5 + Vector((j * 9, 4, 0))) for j in range(3)])
        b.to_mesh(o.data); b.free()


def box4(name, x0, x1, y0, y1, z0, z1, t=.3):        # a parapet round all four sides of a roof
    for i, q in enumerate(((x0, x1, y0, y0 + t), (x0, x1, y1 - t, y1), (x0, x0 + t, y0, y1), (x1 - t, x1, y0, y1))): C.box(f"{name}_{i}", *q, z0, z1, "mud_plaster")


def strip(name, pts, w, material="trodden", dz=.012, seed=0):    # a worn path: a ribbon along sheet points with ragged edges
    P = [Vector(p) for p in pts]; L = []
    for a, b in zip(P, P[1:]):
        k = max(1, int((b - a).length / .22)); L += [a + (b - a) * i / k for i in range(k)]
    L.append(P[-1]); V, F = [], []
    for i, p in enumerate(L):
        u = (L[min(i + 3, len(L) - 1)] - L[max(i - 3, 0)]).normalized(); s = Vector((-u.y, u.x)); e = [w * (.5 + .28 * n(i, 0, 5, seed + k) + .12 * n(i, 0, 1.6, seed + k)) for k in (1, 5)]
        for f in (-1, -.5, 0, .5, 1): q = p + s * (e[1] if f > 0 else e[0]) * f; V.append((q.x, -q.y, Z(q.x, q.y) + dz * (1 - abs(f) ** 4 * 1.6)))
    for i in range(len(L) - 1): F += [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for j in range(4)]
    return mesh(name, V, F, material, True)


def mound(name, x, y, rx, ry, h, material, seed=0):  # ash, dung, damp earth: a low heap with a ragged edge
    V, F = [(x, -y, Z(x, y) + h)], []
    for k in range(1, 8):
        for a in range(32): u = k / 7; t = a / 32 * 6.2832; e = u * (1 + .22 * n(math.cos(t) * 2, math.sin(t) * 2, 1, seed)); px, py = x + rx * e * math.cos(t), y + ry * e * math.sin(t); V.append((px, -py, Z(px, py) - .012 + (h + .012) * (1 - u * u) * (1 + .3 * n(px, py, .35, seed))))
    F = [(0, 1 + (a + 1) % 32, 1 + a) for a in range(32)] + [(1 + k * 32 + a, 1 + k * 32 + (a + 1) % 32, 1 + (k + 1) * 32 + (a + 1) % 32, 1 + (k + 1) * 32 + a) for k in range(6) for a in range(32)]
    return mesh(name, V, F, material, True)



def prints(name, pts, material="damp", dz=.020):      # small hoofprints, two deep half-rings each: (x, y, turn in radians)
    V, F = [], []
    for i, (x, y, a) in enumerate(pts):
        for k in range(13):
            t = math.radians(-125 + 250 * k / 12); X, Y = math.sin(t) * .038, math.cos(t) * .050; w = .34 + .1 * math.sin(k * 1.7 + i)
            for s in (1, 1 - w): px, py = x + s * (X * math.cos(a) + Y * math.sin(a)), y + s * (X * math.sin(a) - Y * math.cos(a)); V.append((px, -py, Z(px, py) + dz))
            if k: b = len(V) - 4; F.append((b, b + 1, b + 3, b + 2))
    return mesh(name, V, F, material)
