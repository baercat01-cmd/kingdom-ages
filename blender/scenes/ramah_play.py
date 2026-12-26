"""Plays the Ramah scenes (the data in ramah.py) on the shared stage: turns plan metres into the set's world, moves people along
their paths, keys their eyes, hands and bearing, and fills the yard, the lane and the pen with the people and animals that belong there."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "sets")]
import numpy as np, bpy, random, stage as S, people as P, animals
from people import A, Rx, Rz
import ramah as D

ez, C10, S10 = S.ez, math.cos(math.radians(10)), math.sin(math.radians(10))
P.SPEC.update(farmer=dict(P.SPEC["father"], cloak=(.23, .165, .11), wrap=(.42, .36, .27)), son=dict(P.SPEC["young_man"]), helper=dict(P.SPEC["young_man"], H=1.60, beard=0, young=1),
              dad=dict(P.SPEC["man"], H=1.68, hair=(.05, .045, .04), beard=.024, blen=.02, hem=.10, cloak=(.26, .19, .125)))
for _i in range(1, 9): P.SPEC[f"elder{_i}"] = dict(P.spec(f"{'elder' if _i % 2 else 'man'}#{_i}"))
P.SPEC["woman"] = dict(P.SPEC["woman"], cloth=(.165, .10, .075), veil=(.40, .32, .22))
_sky = ((.72, .77, .90), (.24, .37, .78)); S.LIGHT.update(ramah1=(*_sky, 1.35, 4.2, 34, 100, (1, .90, .76), .45), ramah2=(*_sky, 1.45, 4.6, 58, 140, (1, .95, .86), .3))      # brighter shade than the shared lights: the elders have the sun behind them and their faces must read
S.LIGHT["ramahfirst"] = ((.68, .69, .78), (.36, .42, .62), 1.2, 0, 3, 100, (1, .8, .6), .55)      # first light: blue-grey, no sun yet
S.LOOK["trodden"] = dict(a=(.29, .235, .16), b=(.41, .34, .24), scale=1.4, bump=.7)      # the path: the same earth, worn bare
S.LIGHT["night"] = ((.022, .031, .062), (.006, .010, .026), .95, .85, 44, 165, (.62, .74, 1), 1.9)      # a high full moon: the sleepers and his face must read (named "night" so stage.py puts the stars out)
LIGHTS = {"day1": ("ramah1", 100, .45), "day2": ("ramah2", 140, .3), "day2early": ("ramah2", 110, .3), "day3": ("early", 82, .45), "noon": ("noon", 178, -.1), "lamp": ("inside", 170, 1.35), "moon": ("night", 165, 1.55), "firstlight": ("ramahfirst", None, .55)}
STONE = (-4.0, -1200.0)
where = "ramah"


def W(q):                                          # plan metres (x east, y south) -> the set's world
    x, y = q[0], q[1]
    if where == "stone": return (STONE[0] + x, -(STONE[1] + y), *q[2:])
    return (x * C10 - y * S10, -x * S10 - y * C10, *q[2:])


def key(v, t, d=.6):                               # a value, or [(second, value)]: each change starts at its second and takes d
    if not isinstance(v, list): return v
    out = v[0][1]
    for a, b in v[1:]: out = out + (b - out) * ez(t, a, a + d)
    return out


def seated(who): return bool(who.get("sit"))


# ---------------------------------------------------------------- where everyone is
def travel(a, t):
    """(plan spot, plan direction or None, metres walked or None) at t."""
    if a["at"] == "trail":
        path, start, off, v = a["trail"]; full = sum(math.dist(p, q) for p, q in zip(path, path[1:]))
        if isinstance(v, list): d = sum((min(t, (v + [(1e9, 0)])[i + 1][0]) - t0) * vv for i, (t0, vv) in enumerate(v) if t > t0) if t >= 0 else 0
        else: d = v * t
        b = max(.01, start - d); p, _ = S.along(path, min(b, full)); q, _ = S.along(path, max(0, min(b, full) - .8)); u = P.unit(A(*q) - A(*p)); return (p[0] - u[1] * off, p[1] + u[0] * off), tuple(u), 50 - b
    if isinstance(a["at"], list):
        path = a["at"]; full = sum(math.dist(p, q) for p, q in zip(path, path[1:])); v = a.get("v", .9); q = t - a.get("go", 0); T = full / v; d = v * q if q < T - .4 else full - (v * max(0, T + .4 - q) ** 2 / 1.6 if q < T + .4 else 0)
        d = min(full, max(0, d)); p, _ = S.along(path, d); f, _ = S.along(path, min(full, d + .35)); b, _ = S.along(path, max(0, d - .35)); return p, tuple(P.unit(A(*f) - A(*b))), d if 0 < d < full - 1e-3 else None
    return a["at"], None, None


def bearing(v): v = W(v) if where == "ramah" else (v[0], -v[1]); return math.degrees(math.atan2(v[0], v[1]))
def turned(a, b, u): return a + ((b - a + 180) % 360 - 180) * u


def ground(a, at): return a["z"] if "z" in a else S.z(*W(at))


def stage_all(s, cast):
    t = s.t
    for a in cast: a["_p"], a["_u"], a["_d"] = travel(a, t); a["_g"] = ground(a, a["_p"]); H = P.spec(a["name"])["H"]; s.at[a["name"]] = (*W(a["_p"]), a["_g"], 0., (a["sit"] + .44 * H + .09) if a.get("sit") else .93 * H)
    for a in cast:
        f = a.get("face"); f = next((b["_p"] for b in cast if b["name"] == f), None) if isinstance(f, str) else f
        still = bearing((f[0] - a["_p"][0], f[1] - a["_p"][1])) if f is not None else 0
        if a["at"] == "trail": hd = bearing(a["_u"])
        elif a["_u"] is not None:
            path = a["at"]; end = a.get("go", 0) + sum(math.dist(p, q) for p, q in zip(path, path[1:])) / a.get("v", .9); t0, t1 = a.get("turn", (end - .5, end + .3)); hd = turned(bearing(a["_u"]), still, ez(t, t0, t1))
            if t < a.get("go", 0) + .3 and a.get("go", 0) > .3: hd = turned(still, bearing(a["_u"]), ez(t, a["go"] - .5, a["go"] + .3))
        elif "start_face" in a: q = a["start_face"]; hd = turned(bearing((q[0] - a["_p"][0], q[1] - a["_p"][1])), still, ez(t, *a["turn"]))
        else: hd = still
        a["_h"] = hd; q = s.at[a["name"]]; s.at[a["name"]] = (*q[:3], hd, q[4])


def look_at(s, a):
    def pt(q):
        if isinstance(q, str): v = s.at.get(q) or named(q); return A(v[0], v[1], v[2] + v[4])
        w = W(q); return A(w[0], w[1], S.z(w[0], w[1]) + q[2])
    L = a.get("look")
    if not L: return None
    out = pt(L[0][1]); [out := out + (pt(q) - out) * ez(s.t, t, t + .45) for t, q in L[1:]]
    return (out[0], out[1], out[2] - S.z(out[0], out[1]))


def named(n):                                      # someone the shot looks at who is just out of the picture
    p = dict(ephraim=D.E1, farmer=D.F1, judah=D.J1, samuel=D.SAM)[n]; w = W(p); return (*w, S.z(*w), 0, 1.55)


# ---------------------------------------------------------------- hands and what they hold
def hand(s, a, v, side):
    """-> (world wrist, grip, (finger direction, palm) or None)"""
    n = a["name"]; H = P.spec(n)["H"] / 1.7; hd = a["_h"]; B = Rz(-hd); d = a["_d"]; sw = 0 if d is None else math.sin(2 * math.pi * d) * .15 * side
    if v is None: return S.local(n, side * .175 * P.spec(n)["wide"], .05 - sw, (.80 if not a.get("sit") else .3) * H, s), .25, (B @ A(-side * .10, .12, -1), B @ A(-side, 0, 0))
    if v == "staff": tip = staff_tip(s, a, side); return S.local(n, side * .27, .17 + .35 * (tip - .30), 1.02 * H, s), .92, (B @ A(-side * .15, 1, .05), B @ A(-side, -.1, 0))
    if v == "staff2": return S.local(n, side * .035 - side * .02, .22, (1.10 if side > 0 else 1.01) * H, s), .92, (B @ A(-side * .75, .65, .05), B @ A(-side * .5, -.8, 0))
    if v[0] == "on":
        if v[5] > .7:          # a hand closed round a wrist: from its outer side, fingers running across it away from the holder
            w = S.local(v[1], *v[2:5], s); b = A(*s.at[n][:2], 0) - w; b[2] = 0; b = P.unit(b); c = P.unit(S.local(v[1], -.95, .3, 0, s) - S.local(v[1], 0, 0, 0, s)); return w + c * .075 + b * .06 + A(0, 0, .02), v[5], (-b, -c)
        return S.local(v[1], *v[2:5], s), v[5], (P.unit(s.at[v[1]][:3] - S.local(n, 0, 0, 0, s)) * A(1, 1, 0) + A(0, 0, .15), P.unit(S.local(v[1], 0, 0, v[4], s) - S.local(v[1], *v[2:5], s)))
    if v[0] == "world": w = W(v[1:3]); p = A(w[0], w[1], v[3]); u = P.unit((p - A(*s.at[n][:2], p[2])) * A(1, 1, 0)); flat = a.get("z", 0) > 2; low = v[3] < 1; return p - u * (.03 if flat else .10), v[4], (u + A(0, 0, -.1 if flat else -.4 if low else 1.1), A(0, 0, -1) if flat or low else u)
    if v[0] == "stone": p = A(STONE[0] + .172 + v[1], -(STONE[1] + .05), S.z(STONE[0] + .6, -STONE[1]) + D_HOLLOW - .075 + v[2]); return p + A(.030, .0, -.035), .06, (A(-.12, -.10, 1), A(-1, 0, 0))
    if v[0] == "eyes": e = s.at[n]; rub = math.sin(s.t * 8); return S.local(n, .045 + .008 * rub, .20, e[4] - .16 + .014 * rub, s), .2, (B @ A(-.25, -.05, 1), B @ A(0, -1, -.1))
    x, f, u, g = v[:4]
    if len(v) > 4: return S.local(n, x, f, u * H, s), g, (B @ A(-side * .1, .1, -1), B @ A(-side, 0, 0))          # the hand hangs
    if n == "woman": q = key([(0, 1.), *zip(a.get("stops", ()), (0., 1.))], s.t, .4); f, u = f + .03 * q * math.sin(s.t * 4), u - .025 * q * math.cos(s.t * 4)          # kneading
    return S.local(n, x, f, u * H, s), g, (B @ A(-side * .35, 1, .25), B @ A(-side * .55, .1, 1 if a.get("sit") is None and g < .3 else -.4))


D_HOLLOW = 1.20
def staff_tip(s, a, side): d = a["_d"]; return .30 if d is None else S.steps(d, .60, .06)[0 if side > 0 else 1][1] + .16


def arm(s, a, side):
    v = a.get("R" if side > 0 else "L", [(0, None)]); p, g, o = hand(s, a, v[0][1], side)
    for t, q in v[1:]:
        u = ez(s.t, t, t + .8)
        if u: p2, g2, o2 = hand(s, a, q, side); p, g, o = p + (p2 - p) * u + A(0, 0, .03 * math.sin(math.pi * u)), g + (g2 - g) * u, (np.asarray(o[0]) * (1 - u) + np.asarray(o2[0]) * u, np.asarray(o[1]) * (1 - u) + np.asarray(o2[1]) * u)
    return p, g, o


def props(m, s, a):
    n = a["name"]; H = P.spec(n)["H"] / 1.7
    for side, k in ((1, "R"), (-1, "L")):
        q = [v for t, v in a.get(k, []) if t <= s.t] or [None]
        if q[-1] == "staff" or (q[-1] == "staff2" and side > 0):
            two = q[-1] == "staff2"; tip = staff_tip(s, a, side) if not two else .30; h = S.local(n, 0 if two else side * .245, .29 if two else .255 + .35 * (tip - .30), 1.06 * H, s); d = a["_d"]; lift = 0 if d is None else S.steps(d, .60, .06)[0 if side > 0 else 1][2]
            w = S.local(n, .01 if two else side * .27, .31 if two else tip, 0, s); foot = A(w[0], w[1], (S.z(w[0], w[1]) if "z" not in a else a["z"]) + max(0, lift)); u = P.unit(h - foot); P.rod(m, foot, foot + u * (1.19 if two else 1.62 if n != "farmer" else 1.42), .0145)
    if n == "woman": h = [arm(s, a, q)[0] for q in (-1, 1)]; m.ball((h[0] + h[1]) / 2 + Rz(-a["_h"]) @ A(0, .07, -.02), A(.095, .095, .04), (.60, .50, .36), 1)          # raw dough, pale
    if a.get("leads"):
        w = S.local(n, .55, -.35, 0, s); g = S.z(w[0], w[1]); kid(m, (w[0], w[1]), a["_h"], g, a["_d"]); h = arm(s, a, 1)[0]; neck = A(w[0], w[1], g) + Rz(-a["_h"]) @ A(0, .30, .52); P.rope(m, [h, (h + neck) / 2 - A(0, 0, .05), neck], .007)


def kid(m, pos, hd, g, walk=None, col=(.36, .27, .18), size=1.):
    """A young goat, half a metre at the shoulder; also, larger and dark, the household's goats."""
    B = Rz(-hd) * size; o = A(*pos, g); at = lambda *v: o + B @ A(*v); c = A(*col); sd = Rz(-hd)[:, 0]; r = lambda *q: np.array(q) * size
    m.loft([at(0, -.27, .42), at(0, -.24, .43), at(0, -.05, .41), at(0, .15, .42), at(0, .25, .44)], r((.03, .04), (.075, .085), (.095, .105), (.085, .10), (.05, .07)), c, 1, sd, 16, 4)
    m.loft([at(0, .20, .45), at(0, .29, .55), at(0, .32, .63)], r((.05, .065), (.04, .05), (.038, .042)), c, 1, sd, 12, 4); m.loft([at(0, .28, .66), at(0, .34, .66), at(0, .42, .62), at(0, .47, .595)], r((.03, .03), (.042, .045), (.03, .032), (.016, .018)), c * 1.1, 1, sd, 12, 4)
    for q in (-1, 1): m.loft([at(q * .035, .31, .68), at(q * .085, .29, .66), at(q * .10, .29, .61)], r((.012, .008), (.02, .008), (.006, .004)), c * .8, 1, (0, 0, 1), 8, 3); m.ball(at(q * .034, .365, .665), .008 * size, (.02, .015, .01), 2, n=6)
    m.loft([at(0, -.26, .47), at(0, -.31, .53), at(0, -.33, .56)], r(.018, .016, .005), c, 1, sd, 8, 3)
    for i, (x, y) in enumerate(((-.05, .18), (.05, .18), (-.05, -.20), (.05, -.20))):
        f = (0, 0) if walk is None else S.steps(walk * 1.8 + (.5 if i in (1, 2) else 0), .30, .05)[0][1:3]; y1 = y + f[0] * (walk is not None); h = max(0, f[1]) * (walk is not None)
        m.loft([at(x, y, .40), at(x, (y + y1) / 2 + (.02 if i < 2 else -.03), .21 + h / 2), at(x, y1, .02 + h)], r(.034, .019, .014), c * .85, 1, sd, 8, 3)


# ---------------------------------------------------------------- one person, this moment
def play_one(m, s, a, shot):
    t, n = s.t, a["name"]; H = P.spec(n)["H"]; k = {q: key(a[q], t, .35 if q == "blink" else .6) for q in ("lean", "nod", "brow", "twist") if q in a}
    if a["_d"] is not None: d = a["_d"]; k.update(feet=S.steps(d, .60 * H / 1.7, .08, .07 * H / 1.7), bob=-.022 + .012 * math.cos(4 * math.pi * d), sway=math.sin(2 * math.pi * d))
    if a.get("sit"): k["feet"] = [(-.12, .56, 0, 0), (.13, .50, 0, 0)] if a.get("against") else [(-.13, .30, 0, 0), (.14, .22, 0, 0)]
    if a.get("open") is not None: k["mouth"] = key(a["open"], t) * (.85 + .15 * math.sin(t * 9))
    elif shot.get("mood") and n not in ("samuel", "manasseh", "woman"): k["mouth"] = {"breath": .35, "roar": .75 + .2 * math.sin(t * 7 + len(n)), "voices": .5 + .4 * math.sin(t * 9 + 2 * len(n))}[shot["mood"]]
    elif shot.get("loud") and s.on(n): k["mouth"] = .7 + .3 * abs(math.sin(t * 8))
    elif shot.get("whisper"): k["mouth"] = .12 * s.on(n)
    if "blink" in a and key(a["blink"], t, .35) > .5: k["brow"] = -1.
    q = look_at(s, a)
    if "blink" in a or a.get("blinkless"): k["blink"] = key(a["blink"], t, .35) if "blink" in a else 0.          # eyes shut under his hand, or held open
    S.act(m, s, n, W(a["_p"]), face=a["_h"], look=q, sit=a.get("sit"), level=a.get("z"), hands=[arm(s, a, -1), arm(s, a, 1)], still=.35 if a["_d"] is None else .1, **k)
    props(m, s, a)


# ---------------------------------------------------------------- the crowd: fourteen men, each built once a mood, standing in many places
P.SPEC["son"]["cloth"], P.SPEC["dad"]["cloth"] = (.32, .25, .155), (.24, .20, .15)
SPOTS = {}
def spots(day):
    """Where the unnamed men stand: always the same men in the same places all through a day."""
    if day in SPOTS: return SPOTS[day]
    q = random.Random(81); out = []; keep = [((10.6, 7.0), 1.05), ((10.0, 6.3), .8), ((13.0, 6.0), .55), ((11.0, 10.0), .75), ((16.5, 6.4), .5), ((11.9, 10.5), .6), ((9.6, 5.7), 1.2)]
    if day == "day3":
        named_ = [D.E3, D.F3, D.J3, D.M3, D.B3, D.MS]
        for x in np.arange(21.8, 46, 1.05):
            p = (x + q.uniform(-.3, .3), 7.15 + 1.35 * q.random())
            if all(math.dist(p, e) > .75 for e in named_) and all(abs(p[0] - dx) > .9 or abs(p[1] - dy) > .55 for dx, dy, *_ in DONKEYS3): out.append((*p, (18.4, 8.8), q.randrange(14)))
        SPOTS[day] = out; return out
    names = [D.E1, D.F1, D.F1B, D.J1, D.M1, D.B1, D.SAM] if day == "day1" else [D.E2, D.F2, D.J2, D.B2, D.M2, D.SON, D.DAD]; step = .84 if day == "day1" else .68; y = 5.6
    while y < 12.2:
        x = 10.0 + (.35 if int(y * 9) % 2 else 0)
        while x < 17.2:
            p = (x + q.uniform(-.13, .13), y + q.uniform(-.13, .13))
            if not (p[0] > 13.6 and p[1] > 8.6) and not (y < 6.0 and x < 13.4) and all(math.dist(p, c) > r for c, r in keep) and all(math.dist(p, e) > .62 for e in names): out.append((*p, D.DOOR, q.randrange(14)))
            x += step
        y += step
    for x in np.arange(18.8, 27 if day == "day1" else 44, .80 if day == "day1" else .70):          # and down the lane, looking up it to the gate
        for yy in (7.05, 7.85, 8.6)[:: 1]:
            if q.random() < (.6 if day == "day1" else .85): out.append((x + q.uniform(-.2, .2), yy + q.uniform(-.12, .12), (17, 7.6), q.randrange(14)))
    SPOTS[day] = out; return out


DONKEYS3 = [(23.9, 8.68, 95, "bags", "brown"), (26.3, 7.15, 80, "bags", "grey"), (29.4, 8.3, 98, "bags", "dark"), (33.0, 7.4, 92, "bags", "brown"), (37.5, 8.2, 88, None, "grey")]      # x, y, compass-in-plan the donkey faces, load, coat
TPL = {}
def template(i, mood):
    """One of the fourteen, in a mood: calm | breath | roar | wait | sleep. Built once at the world's origin, then stood where he belongs."""
    if (i, mood) in TPL: return TPL[i, mood]
    n = f"{'elder' if i % 3 else 'man'}#{i + 20}"; q = random.Random(i * 7 + 1); sp = P.spec(n); sp["cloth"] = ((.46, .40, .29), (.20, .14, .09), (.36, .29, .19), (.24, .22, .19), (.30, .235, .145), (.15, .068, .05), (.13, .10, .07))[(i * 3) % 7]; H = sp["H"]; m = P.Mesh(); f = H / 1.7; hang = lambda sd: (A(sd * .175 * P.spec(n)["wide"], .05, .80 * f), .25, (A(-sd * .1, .12, -1), A(-sd, 0, 0))); L, R_ = hang(-1), hang(1); k = dict(yaw=q.uniform(-7, 7), nod=q.uniform(-3, 4), lean=q.uniform(-1, 3))
    if mood == "sleep": P.person(m, n, (0, 0), 0, 0, hands=[(A(-.12, .11, .84 * f), .6, None), (A(.12, .11, .86 * f), .6, None)], blink=1., nod=10, feet=[(-.07, .02, 0, 30), (.08, .0, 0, 34)])
    else:
        st = i % 3 == 1; fold = i % 5 == 2 and not st
        if fold: L, R_ = (A(.05, .235, 1.02 * f), .5, (A(1, .1, .1), A(0, -1, 0))), (A(-.05, .265, 1.05 * f), .5, (A(-1, .1, .1), A(0, -1, 0)))
        if st: R_ = (A(.27, .17, 1.02 * f), .92, (A(-.15, 1, .05), A(-1, -.1, 0))); P.rod(m, A(.27, .30, 0), A(.235, .22, 1.62), .0145)
        if mood == "breath": k.update(lean=-3, nod=-5, mouth=.35, brow=.5)
        if mood == "voices" and i % 3 == 0: k.update(mouth=.7, brow=-.2)
        if mood == "roar":
            k.update(mouth=q.uniform(.65, 1.), nod=q.uniform(-10, -2), brow=q.uniform(-.8, .2), lean=q.uniform(0, 5))
            if not st and i % 2: R_ = (A(.27, .20, q.uniform(1.62, 1.85) * f), .95, (A(0, .1, 1), A(-.3, 1, 0)))
        P.person(m, n, (0, 0), 0, 0, hands=[L, R_], **k)
    o = P.show(m, f"crowd {i} {mood}"); o.hide_render = o.hide_viewport = True
    if mood == "sleep":                              # his mantle over him, shoulders to shins, and his bag under his head
        m = P.Mesh(); ck = A(*(P.spec(n).get("cloak") or (.24, .18, .12))); fold_ = lambda th, u: 1 + .05 * np.sin(5 * th + 6 * u + i) + .03 * np.sin(11 * th + 9 * u); m.loft([A(0, .02, 1.40 * f), A(0, .03, 1.32 * f), A(0, .03, .95 * f), A(0, .03, .5 * f), A(0, .03, .14 * f), A(0, .02, .08 * f)], [(.17, .06), (.32, .185), (.31, .21), (.27, .18), (.22, .15), (.12, .06)], ck, 1, (1, 0, 0), 30, 7, fold_)
        m.ball(A(0, -.055, 1.60 * f), A(.17, .055, .11), ck * .7, 1); c = P.show(m, f"mantle {i}"); c.hide_render = c.hide_viewport = True; TPL[i, "mantle"] = c
    TPL[i, mood] = o; return o


OUTFIT = {}
def instance(tag, src):
    o = OUTFIT.get(tag)
    if not o: o = OUTFIT[tag] = bpy.data.objects.new("crowd " + tag, src.data); S.sc.collection.objects.link(o)
    o.data = src.data; o.hide_render = False; return o


def crowd(s, shot):
    for o in OUTFIT.values(): o.hide_render = True
    day = shot.get("crowd")
    if day:
        mood = shot.get("mood", "calm"); ends = [shot["_plan"](s, k) for k in (0, 1)]; low = ends[0][0][2] < 2.4          # judged from both ends of the camera's move, so nobody pops in or out
        def blocks(p, e, l): eye, tgt = A(*e[:2]), A(*l[:2]); L = np.linalg.norm(tgt - eye); u = (tgt - eye) / L; q = (p - eye) @ u; return np.linalg.norm(p - eye) < 1.0 or (0 < q < L + .1 and abs((p - eye) @ A(-u[1], u[0])) < (.34 if e[2] < 1.8 else .22) + .06 * q)
        here = [a["_p"] for a in shot["cast"]]
        for i, (x, y, f, who) in enumerate(spots(day)):
            if low and any(blocks(A(x, y), e, l) for e, l, _ in ends): continue
            p = (x, y)
            if any(math.dist(p, h) < .52 for h in here): continue
            r = random.Random(i); o = instance(f"{day} {i}", template(who, mood)); w = W((x, y)); o.location = (w[0], w[1], S.z(*w)); o.rotation_euler = (math.radians(.6 * math.sin(s.t * 1.1 + i)), 0, -math.radians(bearing((f[0] - x, f[1] - y)) + r.uniform(-9, 9) + 1.5 * math.sin(s.t * .8 + i * 2)))
    if shot.get("sleepers"):
        for i, (x, y, a, side) in enumerate(SLEEP):
            roll = side; z0 = S.z(*W((x, y)))
            if i == 0 and shot["sleepers"] != True: roll = -78 + 156 * (ez(s.t, .5, 2.0) if shot["sleepers"] == "turn" else 1)
            w = W((x, y))
            for k in ("sleep", "mantle"): template(i % 14, "sleep"); o = instance(f"sleep {k} {i}", TPL[i % 14, k]); M = S.Vector((w[0], w[1], z0 + .135 + .055 * abs(math.sin(math.radians(roll))))); o.rotation_mode = "XYZ"; Q = (__import__("mathutils").Matrix.Translation(M) @ __import__("mathutils").Matrix.Rotation(math.radians(a), 4, "Z") @ __import__("mathutils").Matrix.Rotation(math.radians(90), 4, "X") @ __import__("mathutils").Matrix.Rotation(math.radians(roll), 4, "Z")); o.matrix_world = Q


# asleep on Night 2: x, y (his feet), which way he lies, turned on his back (0) or side; five along the yard, the rest in the lane
SLEEP = [(11.6, 8.05, 82, -78), (12.4, 9.3, 95, 70), (13.0, 10.6, 70, 0), (12.9, 11.9, 88, -74), (14.6, 7.55, 100, 8), (9.75, 9.7, 178, 72), (9.7, 12.0, 172, 0), (13.4, 7.1, 96, -70), (19.3, 7.2, 85, 74), (22.0, 8.5, 92, 0), (24.6, 7.1, 88, -72), (27.4, 8.4, 95, 68), (30.5, 7.3, 84, 0), (33.6, 8.4, 92, -75)]


# ---------------------------------------------------------------- the shots, handed to the stage
def build(q):
    c0, c1 = q["cam"]
    def plan(s, u=None): u = s.u if u is None else u; return tuple(tuple(np.asarray(S.mix(a, b, u))) for a, b in zip(c0[:2], c1[:2])) + (c0[2] + (c1[2] - c0[2]) * u,)
    def cam(s): e, l, mm = plan(s); return W(e), W(l), mm
    def play(m, s):
        s.before = s.before or {"-": 0}; q["_plan"] = plan; stage_all(s, q["cast"]); st = bpy.data.objects.get("Staff_against_doorpost"); st and setattr(st, "hide_render", q["shot"] == "01-167"); crowd(s, q); door(s, q)
        for a in q["cast"]: play_one(m, s, a, q)
        if q["light"] == "lamp" and s.t < q.get("out", 1e9): w = W(D.LAMP); S.flame(m, s, w[0] + .07, w[1], D.LAMP_Z + .035, .075, 9., "lamp", logs=False)
        if q["light"] == "lamp":                       # a clay saucer with a pinched lip, on a low rough stone
            w = A(*W(D.LAMP), S.z(*W(D.LAMP))); m.loft([w, w + A(0, 0, .02), w + A(0, 0, D.LAMP_Z - .02), w + A(0, 0, D.LAMP_Z)], [(.17, .15), (.185, .16), (.165, .15), (.14, .13)], (.30, .26, .20), 1, n=9, per=3); P.bowl(m, w + A(0, 0, D.LAMP_Z), .065, full=(.10, .07, .03))
            P.rope(m, [w + A(.0, 0, D.LAMP_Z + .02), w + A(.045, 0, D.LAMP_Z + .036), w + A(.07, 0, D.LAMP_Z + .046)], .004)
        if q.get("donkeys") is True:
            for i, (x, y, h, load, coat) in enumerate(DONKEYS3): w = W((x, y)); animals.donkey(m, w, h + 10, S.z(*w), load=load, coat=coat, look=12 * math.sin(s.t * .5 + i), ears=8 * math.sin(s.t * 1.7 + i * 2), sway=math.sin(s.t * 1.3 + i))
        if q.get("donkeys") == "fork":
            for x, y, load, coat in ((132.6, 40.6, "bags", "brown"), (135.6, 47.4, "bags", "grey")): d = .95 * (s.t + 1); v = P.unit(A(150 - 128, 90 - 34)); w = W((x + v[0] * d, y + v[1] * d)); animals.donkey(m, w, bearing(v), S.z(*w), walk=d, load=load, coat=coat)
    say = [(w, x, p + (q.get("slow", 1) - 1) * len(x.split()) / 2.35) for w, x, p in q.get("say", ())]; L = LIGHTS[q["light"]]
    (ax, ay), (bx, by) = W(c0[0])[:2], W(c0[1])[:2]; into = math.cos(math.radians(S.toward((ax, ay), (bx, by)) - (L[1] or 0))) if q["light"].startswith("day") else 0      # looking into the sun, the camera opens up for the faces
    return dict(id=q["shot"][3:], light=L[0], cam=cam, play=play, secs=q.get("dur", 0), say=say, wait=q.get("lead_in", .6), exposure=L[2] + (.42 if q["light"] == "day2" else .7) * max(0, into), **({"sun": L[1]} if L[1] else {}), **({"at": q["script"]} if "script" in q else {}))


def door(s, q):
    o = bpy.data.objects.get("Sam_door_leaf")
    if not o: return
    u = key([(t, float(v)) for t, v in q["door"]], s.t, .9) if "door" in q else 1.; a = math.radians(-90 * (1 - u)); h = A(8.30, -5.20); R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]); p = h - R @ h; o.location = (p[0], p[1], 0); o.rotation_euler = (0, 0, a)


def furnish():
    """What always lives at Samuel's: goats and the donkey in the pen, and in place of the plain stand-ins."""
    m = P.Mesh()
    for i, (x, y, h) in enumerate(((15.0, 11.4, 200), (15.7, 12.0, 60), (15.9, 10.1, 320), (17.0, 11.9, 130))): w = W((x, y)); kid(m, w, h, 0, None, ((.05, .04, .034), (.10, .07, .05), (.30, .25, .19), (.04, .033, .03))[i], 1.28)
    w = W((16.6, 10.9)); animals.donkey(m, w, 250, 0, coat="dark", graze=.6); P.show(m, "Pen animals")


def load(blend, hide, keep=(), **k):
    """stage.load, but hiding whole collections here: walking c.all_objects while changing it crashes Blender."""
    S.load(blend, **k)
    for c in bpy.data.collections:
        if c.name in keep: c.hide_render = False; [setattr(o, "hide_render", False) for o in list(c.all_objects)]
    for c in bpy.data.collections:
        if c.name.startswith(hide): [setattr(o, "hide_render", True) for o in list(c.all_objects)]
    for o in bpy.data.objects:
        if o.name.startswith(hide): o.hide_render = True


def main():
    global where
    first = S.slot; done = []; S.slot = lambda: done or (done.append(1), first()); args = list(S.ARGS)
    for place in ("ramah", "stone"):
        where = place; todo = [build(q) for q in D.SHOTS if q["place"] == place]
        if S.ARGS[0] == "check" and args[1:] and not any(q["id"] in args[1:] for q in todo): continue
        OUTFIT.clear(); TPL.clear(); S._g.clear()
        if place == "ramah":
            paths = ("Path", "Path_to_high_place", "Path_south")
            load("ramah_high_place_and_path.blend", hide=("EP01_day", "EP01_night", "EP01_endhook", "EP01_d7", "EP02_hall", "EP02_altar", "EP02_fold", "EP02_anoint", "EP02_fork", "EP02_roof", "Donkey_standin", "Goat_standin", "Fold_thorn", "Sam_lamp"), ground=("Ground", "Courtyard", "Street_lane") + paths, scatter=((*W((80, 20)), 30), (*W((125, 32)), 32), (*W((38, 7.8)), 21)))
            furnish()
        else: load("mizpah_and_the_stone.blend", hide=("MIZPAH_1056", "STONE_1056", "DAY2_163", "Samuel_day2", "The_stone_hollow"), keep=("STONE_1038_day2",), ground=("Stone_ridge", "RidgeRoad"), scatter=((-4, 1200, 26),))
        S.run("ramah" if place == "ramah" else "ramah-stone", todo)
