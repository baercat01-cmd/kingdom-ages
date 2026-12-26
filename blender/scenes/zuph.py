"""The land of Zuph, late morning of Day 3 (1 Sam 9:5-13): the rocky rise where the servant stops Saul turning home, and the spring below the town. Set: ramah_spring_v1.blend, the same spring where the elders camped (fire.py), now in daylight. Run as stage.py says.
World metres as in the set: x east, y NORTH; the pool is at (4, -5), the town 200 m north and 45 m up. The rise is 35 m down the slope, south-west of the spring; the road home falls away south."""
import sys, os, math, random, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moves as V, stage as S, people as P
from people import A, unit
import bpy
mix, ez = S.mix, S.ez; L = lambda s, w, *v: S.local(w, *v, s)


def dress():
    """Daylight shows what dusk hid: the solid crowns become leaves in the same places, and the rise gets its outcrops."""
    st = next(o.data for o in bpy.data.objects if o.type == "MESH" and o.name.startswith("Limestone outcrop") and o.data.materials and o.data.materials[0].name == "rock")
    for o in bpy.data.objects:
        if o.type == "MESH" and o.name.startswith("Limestone outcrop") and "sage" in o.data.materials[0].name: o.data = st      # stone, not leaves; swap the mesh, because the olives share the old one
    cold = bpy.data.materials.new("cold ash"); S.mat(cold, (.30, .29, .27), (.42, .41, .39), 3, .3); char = bpy.data.materials.new("char"); S.mat(char, (.025, .023, .022), (.07, .065, .06), 3, .3)
    for o in bpy.data.objects:                        # three days on, the elders' fires are out; and the town stands clear on its skyline
        if o.name.startswith("Coal"): o.hide_render = True
        if o.name.startswith(("Fuel", "Ash circle")): o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = char if o.name.startswith("Fuel") else cold
        if o.name.startswith(("House", "Roof", "Door")) and o.location.y > 150: x, y, h = o.location; g = S.z(x, y); x, y = x * 1.1, 200 + (y - 200) * 1.1; o.location = (x, y, S.z(x, y) + 1.9 * (h - g)); o.scale = o.scale * 1.9
    q = np.random.default_rng(4); S.LOOK["leaf"] and None
    for o in [o for o in bpy.data.objects if o.type == "MESH" and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split(".")[0] in ("sage", "leaves", "leaf") and (o.name.startswith(("Canopy", "Crown", "Tree", "Olive")) or max(o.dimensions) > 1.2) and "outcrop" not in o.name]:
        d = np.array(o.dimensions) / 2; near = math.hypot(o.matrix_world.translation.x, o.matrix_world.translation.y) < 60; k = int((2600 if near else 900) * min(3., d[0] * d[1])); u = q.normal(size=(k, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; c = np.mean([o.matrix_world @ S.Vector(b) for b in o.bound_box], axis=0); lump = 1 + .22 * np.sin(u @ A(5.1, 2.3, 3.7) + 1.3 * len(o.name)); p = c + u * d * (q.uniform(.15, 1, (k, 1)) ** .4) * lump[:, None]
        e = u * .4 + q.normal(size=(k, 3)) * .6; e /= np.linalg.norm(e, axis=1)[:, None]; s = np.cross(e, q.normal(size=(k, 3))); s /= np.linalg.norm(s, axis=1)[:, None]; a = q.uniform(.06, .13, (k, 1)) * (1 if near else 2.6); w = a * .22
        me = bpy.data.meshes.new("leaves"); me.from_pydata(np.stack([p, p + e * a * .5 + s * w, p + e * a, p + e * a * .5 - s * w], 1).reshape(-1, 3), [], [(i, i + 1, i + 2, i + 3) for i in range(0, 4 * k, 4)]); me.materials.append(LEAF); n = bpy.data.objects.new("Daylight leaves", me); S.sc.collection.objects.link(n); o.hide_render = True
    rk = [bpy.data.meshes[k] for k in bpy.data.meshes.keys() if k.startswith("loose")]; r = random.Random(8)
    for i in range(70):
        a, d = r.uniform(0, 6.283), r.uniform(3, 34); x, y = -15 + d * math.cos(a), -40 + d * math.sin(a); f = r.uniform(.12, .5) if i % 5 else r.uniform(.6, 1.5)
        if abs(x + 14.6 + .11 * (y + 36)) < 1.5 + f or (y > -32 and abs(x + 14 - (y + 32) * .55) < 2.2 + f) or math.hypot(x + 9, y + 48) < 4: continue
        o = bpy.data.objects.new("rise rock", r.choice(rk)); o.location = (x, y, S.z(x, y) - .2 * f); o.scale = (f, f * r.uniform(.7, 1.2), f * r.uniform(.7, 1.1)); o.rotation_euler = (0, 0, r.uniform(0, 6)); S.sc.collection.objects.link(o)


if __name__ == "__main__":
    S.load("ramah_spring_v1.blend", hide=("05 •", "06 •", "07 •", "08 •", "Fire tongue", "Flame", "Bed", "Pack"), ground=("Slope • al-Ram working location",), scatter=((0, 0, 14), (-15, -40, 24))); LEAF = bpy.data.materials.new("daylight leaf"); S.mat(LEAF, **S.LOOK["olive"]); dress()

ROAD = [(-14.0, -29.5), (-14.4, -36), (-15.4, -43), (-16.0, -47.0)]                      # the shoulder, and the homeward path running down off it
TOWN = (8, 205, 6)
P.SPEC["saul"]["cloak"] = V.MANTLE
def bagon(m, s, full=0.): V.scratch(m); V.bag(m, s, "saul", full, side=-1)
def servant(m, s, at, face, look=None, stick=1, **k):
    if "walk" not in k and stick and "right" not in k: V.place(s, "servant", at, s.before.get(face, at)[:2] if isinstance(face, str) else face); k["right"] = (L(s, "servant", .25, .27, 1.05), .85, None)
    S.act(m, s, "servant", at, face=face, look=look, **k); V.skin(m, s, "servant"); stick and V.staff(m, s, "servant", L(s, "servant", .25, .27, 1.05) if "walk" not in k else L(s, "servant", .16, .08, .76), top=.42)
def z1(m, s): S.act(m, s, "saul", (-14, -29.5), face=(-14.2, -36), look=(-14, -60, 0) if s.t > 1.5 else TOWN, walk=dict(path=[(-19.5, -24.0), (-16, -27), (-14.0, -29.5), (-14.3, -34)], v=1.1)); bagon(m, s); servant(m, s, (-15.1, -26.6), TOWN[:2], TOWN if s.t > 1.8 else (-14, -31, 0), walk=dict(path=[(-21.0, -22.6), (-17, -26.0), (-15.6, -27.0)], v=1.05))
def z2(m, s): S.act(m, s, "saul", (-14.4, -36.5), face=(-15, -43), look="servant" if s.t < 3.4 else (-16, -60, 0), walk=dict(path=[(-14.05, -31.0), (-14.4, -36.5), (-15.4, -43)], t0=2.6, v=.85)) if s.t >= 2.6 else S.act(m, s, "saul", (-14.05, -31.0), face=(-14.5, -40), look="servant"); bagon(m, s); servant(m, s, (-13.6, -28.6), TOWN[:2] if s.t < 4 else "saul", TOWN if s.t < 1.8 else "saul")
PATH = [(-14.4, -35.0), (-15.4, -43), (-16.0, -47.0), (-16.4, -49.6)]
def z3(m, s):                                        # he walks fast to keep up, talking, pointing back uphill; it stops Saul
    d = S.sum_ if 0 else None; v = 1.02; end = s.D - .7; full = v * end; S.act(m, s, "saul", (-16, -47), face=(-16.6, -52), look=None if s.t < end - .4 else (-15, -44, 1.5), walk=dict(path=trim(PATH, full), v=v)); bagon(m, s); sp = s.at["saul"]; hd = sp[3]; off = S.Rz(-hd) @ A(-.72 + .10 * math.sin(s.t * 1.3), -.42 + .22 * s.ease(1, 5), 0); at = (sp[0] + off[0], sp[1] + off[1]); mv = v * min(s.t, end) * 1.06; pt = s.ease(1.0, 1.5) * (1 - s.ease(3.4, 4.0)) + s.ease(5.2, 5.7) * (1 - s.ease(8.2, 8.8)); g = S.z(*at); s.at["servant"] = (*at, g, hd, 1.5); u = unit(A(TOWN[0], TOWN[1], S.z(TOWN[0], TOWN[1])) - A(*at, g + 1.4)); sh = L(s, "servant", -.17, 0, 1.33); h = mix(L(s, "servant", -.2, .15, .85), sh + (S.Rz(-hd) @ A(-.38, -.26, .10)) if 1 else sh + u * .4, pt)
    S.act(m, s, "servant", at, face=hd, look="saul" if pt < .5 else (-6, 0, 12), feet=S.steps(mv, .52, .08, .07) if s.t < end else None, bob=-.02, twist=-18 * pt, left=(h, .2, (unit(u * .9 + A(0, 0, .15)), A(0, 0, -1)) if pt > .4 else None), right=(L(s, "servant", .20, .22 + .12 * math.sin(mv * 5.6), .92), .85, None)); V.skin(m, s, "servant"); h2 = L(s, "servant", .20, .22 + .12 * math.sin(mv * 5.6), .92); V.staff(m, s, "servant", h2, top=.42)
def trim(p, d):
    o = [p[0]]
    for a, b in zip(p, p[1:]):
        l = math.dist(a, b)
        if d <= l: o.append(tuple(mix(a, b, d / l))); return o
        o.append(b); d -= l
    return o
def lead3(s): v = 1.02; d = v * min(s.t, s.D - .7); (x, y), hd = S.along(PATH, d); x2, y2 = S.along(PATH + [(-17.6, -58)], d + 3.3)[0]; return (x2 + 1.25, y2, 1.55), (x + .10, y, 1.45), 38
SAUL, SERV = (-16.0, -45.6), (-14.95, -44.75)
def pair(m, s, saul={}, sv={}, face=SERV, palm=0, knot=0):
    kw = dict(sv); V.place(s, "servant", SERV, SAUL)
    if knot or palm:
        k = s.ease(1.9, 2.4) if knot else 0; o = s.ease(3.2, 3.9) if knot else 1.; j = .010 * math.sin(s.t * 11) * (1 - k); b = L(s, "servant", .06, .165, .85); kw.update(left=(mix(b + V._turn("servant", s, (-.05 + j, .02, 0)), L(s, "servant", -.16, .20, .92), o), .6, (V._turn("servant", s, (.8, .3, -.1)), V._turn("servant", s, (0, -1, 0))) if o < .5 else None)); h = mix(b + V._turn("servant", s, (.06, .03 + j, .01)), L(s, "servant", .10, .46, 1.02), o); kw.update(right=(h, .55 * (1 - o) + .06, (V._turn("servant", s, mix((-.6, .6, 0), (-.25, 1, .05), o)), V._turn("servant", s, mix((0, -1, .2), (0, 0, 1), o)))))
        if o > .55 or palm: silver(m, h + V._turn("servant", s, (-.02, .085, .022)))
        elif s.t < 2.6: m.ball(b, A(.019, .017, .020), (.52, .45, .33), 1, n=8)
    if "right" not in kw: kw["right"] = (L(s, "servant", .24, .2, .95), .6, None)
    S.act(m, s, "saul", SAUL, face=face, **{**dict(look="servant"), **saul}); bagon(m, s); S.act(m, s, "servant", SERV, face=SAUL, **{**dict(look="saul"), **kw}); V.skin(m, s, "servant"); P.rod(m, L(s, "servant", -.17, .20, .0), L(s, "servant", -.135, -.03, 1.62), .014)      # his staff leans in the crook of his arm while he needs both hands
def silver(m, c): m.loft([c + A(-.011, -.003, 0), c + A(-.003, .001, .001), c + A(.011, .003, .0)], [(.0052, .002), (.0066, .0026), (.0040, .0018)], (.62, .62, .60), 1, (0, 1, 0), 6, 1)      # cut silver: a snipped strip, 2 cm long; a quarter shekel is under 3 grams
def z4(m, s): V.place(s, "servant", SERV, SAUL); pair(m, s, dict(nod=2), dict(left=(mix(L(s, "servant", -.2, .15, .9), L(s, "servant", -.26, .40, 1.12), .5 + .5 * math.sin(s.t * 1.7)), .1, None), lean=4))
def z5(m, s):
    n = s.said(0); look = (TOWN if s.t < n - 1.3 else (-15.8, -44.6, .1)) if s.t < n - .2 else "servant"; V.place(s, "saul", SAUL, SERV); b = L(s, "saul", -.32, .12, .98); q = s.ease(n + 2.8, n + 3.4) * (1 - s.ease(n + 5.4, n + 6)); pair(m, s, dict(look=look if q < .5 else b, left=(mix(L(s, "saul", -.27, .05, .95), b, q), .5, None)), {})
def z6(m, s): pair(m, s, dict(look=L(s, "servant", .06, .16, .85) if 0 else (-15.1, -44.9, .85) if s.t < 3.1 else (-15.35, -45.1, 1.0)), dict(look=None if s.t < 3.4 else "saul", nod=22 * (1 - s.ease(3.2, 3.8))), knot=1)
def z7(m, s): pair(m, s, dict(look=(-15.35, -45.1, 1.0)), {}, palm=1)
def z8(m, s): pair(m, s, dict(look=(-15.35, -45.1, 1.0)), dict(nod=2), palm=1)
def z9(m, s): f = s.ease(1.7, 2.2) * (1 - s.ease(3.4, 4.4)); pair(m, s, dict(look=(-15.35, -45.1, 1.0) if s.t < 1.1 else "servant", mouth=.75 * f * (.6 + .4 * math.sin(s.t * 15)), nod=-9 * f, brow=.6 * s.ease(1, 1.6), lean=-4 * f, bob=.006 * f * math.sin(s.t * 15)), dict(mouth=.15 * f), palm=1)
def z10(m, s): q = s.ease(s.said(0), s.said(0) + .5); V.place(s, "saul", SAUL, SERV); pair(m, s, dict(right=(mix(L(s, "saul", .26, .06, .95), A(*SERV, S.z(*SERV)) + A(-.16, .02, 1.36), q), .1, None), lean=7 * q, brow=.4), dict(look="saul", brow=.3))
UP = [(-14.6, -44.2), (-12.6, -38), (-9.5, -30), (-5, -20)]
def z11(m, s): S.act(m, s, "saul", UP[2], face=(0, 0), look=(0, 0, 3), walk=dict(path=[(-15.6, -45.2), *UP], v=1.15)); bagon(m, s); servant(m, s, UP[3], (0, 0), (-4, -12, 2), walk=dict(path=UP + [(-2, -12)], v=1.2))

# ================================================================ the spring
G1, G2, G3, M1, M2 = (2.35, -.75), (3.35, -.55), (3.0, .35), (1.95, -2.35), (.95, -2.0)
def girl(m, s, w, at, face, look, side=1, **k):       # an empty jar carried on the shoulder, one hand up to it
    H = P.spec(w)["H"]; hand = k.pop("hand", None); S.act(m, s, w, at, face=face, look=look, **{("left" if side > 0 else "right"): (hand, .3, None) if hand is not None else None, **k}) if 0 else None
    if "walk" in k: wk = k["walk"]; v = wk.get("v", 1.1); q = s.t - wk.get("t0", 0); D = sum(math.dist(a, b) for a, b in zip(wk["path"], wk["path"][1:])); p, h = S.along(wk["path"], min(D, max(0, v * q))); fc = S.toward(p, s.before.get(face, at)[:2] if isinstance(face, str) else face); st = S.ez(q, D / v, D / v + .7) if q >= 0 else 1; V.place(s, w, p, h + ((fc - h + 180) % 360 - 180) * st)      # she turns as stage.py turns her
    else: V.place(s, w, at, face if not isinstance(face, str) else s.before.get(face, at)[:2])
    c = L(s, w, side * .125 * H, -.02, .835 * H); u = V._turn(w, s, (side * .30, -.05, 1)); h = c + unit(u) * .20 + V._turn(w, s, (side * .10, .07, 0)); S.act(m, s, w, at, face=face, look=look, **{"right" if side > 0 else "left": (h, .3, (V._turn(w, s, (-side * .5, .2, .8)), V._turn(w, s, (-side, 0, 0)))), **k}); a = math.atan2(.30 * side, 1); hd = s.at[w][3]; P.jar(m, c - A(0, 0, .02), P.Rz(-hd) @ np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]) @ P.Rz(80), .92)
def men(m, s, saul={}, sv={}): S.act(m, s, "saul", M1, **{**dict(face=G1, look="girl1", nod=5), **saul}); bagon(m, s); servant(m, s, M2, **{**dict(face=G1, look="girl1"), **sv})
def girls(m, s, a={}, b={}, c={}): girl(m, s, "girl1", **{**dict(at=G1, face=M1, look="saul"), **a}); girl(m, s, "girl2", **{**dict(at=G2, face=M1, look="saul", side=-1), **b}); girl(m, s, "girl3", **{**dict(at=G3, face=M1, look="saul"), **c})
def g1(m, s): v = 1.05; girls(m, s, dict(look="girl2" if s.t < 2.6 else (1.9, -4.2, 1.8), walk=dict(path=[(.4, 6.6), (2.1, 1.6), G1], v=v)), dict(look="girl1" if s.t < 3 else (1.9, -3, 1.), walk=dict(path=[(1.6, 6.9), (3.1, 2), G2], v=v), mouth=.4 * max(0, math.sin(s.t * 14)) * (s.t < 2.4)), dict(look=(2, 0, 0) if s.t < 3 else "girl1", walk=dict(path=[(1.2, 8.2), (2.7, 3), G3], v=v)))
def g2(m, s): girls(m, s, dict(brow=.4)); men(m, s, dict(walk=dict(path=[(.2, -4.6), M1], v=1.2)), dict(walk=dict(path=[(-1.0, -4.0), M2], v=1.2)))
def still(m, s, **k): girls(m, s, **{q: k[q] for q in "abc" if q in k}); men(m, s, k.get("saul", {}), k.get("sv", {}))
def g3(m, s): V.place(s, "girl1", G1, M1); still(m, s, a=dict(nod=-3, brow=.3, left=(mix(L(s, "girl1", -.18, .1, .8), L(s, "girl1", -.42, -.18, 1.05), s.ease(1.6, 2.2)), .15, None)))
def g4(m, s): still(m, s, a=dict(look="girl2" if s.t < 1.2 else "saul"), b=dict(lean=4, nod=-3), c=dict(look="girl2"))
OFF = [M2, (.35, .6), (.5, 5), (.9, 8.2)]
def g5(m, s): n = s.said(0); still(m, s, a=dict(at=(1.55, -1.45), face="saul", walk=dict(path=[G1, (1.75, -1.35)], t0=n - .3, v=.9), nod=-6), b=dict(look="girl1"), c=dict(look="saul"), sv=dict(face=(1, 9), look="saul" if s.t > 3.4 else (.6, 5, 1), walk=dict(path=OFF[:3], t0=.2, v=1.0)))
A1 = (1.72, -1.38); late = dict(face=(0, 0), at=0)
def rest(m, s, a={}, b={}, c={}, saul={}): girls(m, s, {**dict(at=A1, face="saul", nod=-5), **a}, {**dict(look="saul"), **b}, c); S.act(m, s, "saul", M1, **{**dict(face=A1, look="girl1", nod=5), **saul}); bagon(m, s); servant(m, s, (.75, 7.0), (1.5, -1), "saul")
def g6(m, s): rest(m, s, a=dict(look="girl3"), b=dict(look="girl3"), c=dict(at=(2.65, -.1), look="saul", nod=-4), saul=dict(look="girl3"))
def g7(m, s): rest(m, s, c=dict(at=(2.65, -.1), look="girl1"), b=dict(look="girl1" if s.t < 2 else "saul"))
def g8(m, s): b = (2.35, -.98); q = s.ease(.45, .95); rest(m, s, a=dict(look="girl2" if q > .5 and s.t < 2 else "saul", twist=5 * q), b=dict(at=b, face=M1, walk=dict(path=[G2, b], v=1.5, t0=-.25), look="saul" if s.t > .8 else "girl1", right=(mix(L(s, "girl2", .2, .1, .8) if "girl2" in s.at else A(*b, 1), A(1.95, -1.22, S.z(1.95, -1.22) + .98), q), .7, None)), c=dict(at=(2.65, -.1), look="girl2"))
def g9(m, s): n = s.ease(.2, .5) * (1 - s.ease(.8, 1.1)); girls(m, s, dict(at=A1, face=(1, 4), look="saul"), dict(at=(2.35, -.98), face=(1.6, 2), look="girl1" if s.t > 2.4 else "saul"), dict(at=(2.65, -.1), face=(1, 3), look="saul")); w = dict(path=[M1, (.75, -1.2), (.45, 2), (.6, 7)], t0=1.0, v=1.3); S.act(m, s, "saul", (.6, 7), face=(1, 20), look="girl1" if s.t < 1.1 else (.75, 9, 1.5), nod=14 * n, walk=w) if s.t > 1. else S.act(m, s, "saul", M1, face=A1, look="girl1", nod=5 + 14 * n); bagon(m, s); servant(m, s, (.75, 8.2), (.6, 0) if s.t < 3 else (2, 30), "saul" if s.t < 3.2 else TOWN)


def Q(id, cam, play, secs=0, say=(), light="morning", **k): return dict(id=id, light=light, cam=cam, play=play, secs=secs, say=list(say), **k)
SA_C = ((-15.0, -43.65, 1.62), (-15.98, -45.55, 1.74), 48)
SHOTS = [
    Q("42-01", ((-10.6, -37.5, 1.55), (-14.6, -26.5, 1.9), 30), z1, 4.4), Q("42-02", ((-12.4, -39.2, 1.45), (-14.0, -32.5, 1.6), 34), z2, 0, [("saul", "Come. / Let us turn back, / before my father stops worrying about the donkeys / and starts worrying about us.", .8)], wait=.8), Q("42-03", lead3, z3, 0, [("servant", "Look, / there is a man of God in this town. / People respect him. / Everything he says / surely comes to pass.", 1.6)], wait=.7),
    Q("42-04", ((-17.02, -45.53, 1.66), (-15.0, -44.86, 1.40), 44), z4, 0, [("servant", "Let us go to him now. / Perhaps he can tell us / about the road we have been travelling.", .5)]), Q("42-05", SA_C, z5, 0, [("saul", "If we go, / what shall we bring him? / The bread in our bags is gone. / We have no gift for the man of God. // What have we left?", .6)], wait=2.8),
    Q("42-06", ((-16.6, -43.9, 1.36), (-15.2, -45.0, 1.20), 33), z6, 4.8), Q("42-07", ((-15.75, -45.35, 1.42), (-15.36, -45.08, 1.04), 60), z7, 2.4), Q("42-08", ((-16.85, -45.40, 1.58), (-15.03, -44.86, 1.36), 50), z8, 0, [("servant", "Look. / I have a quarter of a shekel of silver here. / I will give it to the man of God, / and he will tell us our way.", .6)]), Q("42-09", SA_C, z9, 4.4), Q("42-10", SA_C, z10, 0, [("saul", "Well said. / Come, let us go.", .7)]), Q("42-11", ((-18.2, -49.5, 1.75), (-10.8, -30, 1.9), 32), z11, 5.5),
    Q("43-01", ((5.2, -9.6, 2.15), (2.3, 0, 1.15), 30), g1, 5.4), Q("43-02", ((1.0, 2.7, 1.80), (2.1, -2.0, 1.15), 32), g2, 0, [("saul", "Is the seer here?", -1.65), ("servant", "Is the seer here?", .4)], wait=2.2), Q("43-03", ((2.62, -2.72, 1.58), (2.34, -.75, 1.42), 48), g3, 0, [("girl1", "He is! / Just ahead of you.", .3)]),
    Q("43-04", ((2.62, -2.55, 1.58), (3.30, -.55, 1.38), 45), g4, 0, [("girl2", "Hurry now! / For he came to town today, / because the people have a sacrifice at the high place today.", .4)]), Q("43-05", ((4.7, -3.0, 1.55), (1.4, -.9, 1.25), 32), g5, 0, [("girl1", "You will find him as soon as you enter the town, / before he goes up to the high place to eat.", .3)], wait=.7), Q("43-06", ((2.72, -2.3, 1.50), (2.62, -.1, 1.28), 52), g6, 0, [("girl3", "The people will not eat until he comes.", .3)], wait=.4),
    Q("43-07", ((3.15, -2.30, 1.58), (1.76, -1.36, 1.40), 50), g7, 0, [("girl1", "He blesses the sacrifice first, / and then the invited guests eat.", .3)], wait=.4), Q("43-08", ((.75, -3.1, 1.60), (2.1, -1.15, 1.34), 42), g8, 0, [("girl2", "Go up now, / for you will find him about this time.", .5)], wait=.9), Q("43-09", ((3.0, -3.4, 1.60), (1.0, 3.0, 1.60), 34), g9, 5)]
for q in SHOTS: q["at"] = q.get("at") or {'42-01': 'The land of Zuph.', '43-01': 'Dappled shade by a spring below the town'}.get(q["id"])      # where the silent openings belong in the script (episode.py)
if __name__ == "__main__": S.run("zuph", SHOTS)
