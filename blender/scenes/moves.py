"""Moves and things several Gibeah and donkey-search scenes share (E01-96), on top of stage.py and people.py: lying down, bags, bows, mantles, sandals, a rope hinge."""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets"))
import stage as S, people as P
from people import A, Rx, Rz, unit
_e, _amber = (.055, .028, .013), (.10, .048, .016)
B_ = P.SPEC; mk = lambda base, **k: dict(B_[base], **k)
# the family, from bible/cast/: the boys, Merab, and the three at the spring, as different people; Jonathan at his cast height (1.82 m), Ahinoam carrying Michal
P.SPEC.update(jonathan=mk("jonathan", H=1.82, iris=_amber), saul=mk("saul", iris=_amber), kish=mk("kish", iris=_amber), ahinoam=mk("ahinoam", belly=.37),
              malchishua=mk("young_man", H=1.70, style="short", beard=0, young=1, bare=1, wide=1.0, cloth=(.38, .30, .20), skin=(.32, .18, .11), iris=_amber), abinadab=mk("child", H=1.50, head=.98, style="curls", wide=1.02, hem=.27, cloth=(.30, .215, .14)), ishbosheth=mk("child", H=1.42, head=.96, style="loose", wide=.86, hem=.25, cloth=(.48, .40, .28), skin=(.41, .26, .17), hair=(.012, .009, .008)),
              merab=mk("child", H=.86, head=.80, style="curls", wide=1.12, hem=.13, cloth=(.55, .47, .34)), terrace_farmer=mk("man", H=1.66, wrap=(.40, .32, .22), cloth=(.33, .25, .16), beard=.02, hair=(.05, .045, .04)),
              girl1=mk("maiden", H=1.56, cloth=(.47, .30, .17)), girl2=mk("woman", H=1.58, veil=None, style="tied", cloth=(.30, .235, .165), hem=.08), girl3=mk("maiden", H=1.44, cloth=(.52, .46, .34), wide=.84))
_d = lambda a, b, **k: dict(dict(a=a, b=b, scale=4, bump=.4), **k)
S.LOOK.update(ash=_d((.15, .132, .108), (.25, .22, .18), scale=8), olive=_d((.12, .14, .085), (.21, .23, .155)), scrub=_d((.12, .135, .07), (.22, .22, .13)), trodden=_d((.30, .245, .17), (.40, .34, .25), scale=.8, bump=1., peb=1), twig=_d((.16, .12, .075), (.27, .21, .14)), rope=_d((.17, .125, .075), (.24, .18, .11)), green=_d((.17, .19, .075), (.29, .28, .13)), damp=_d((.115, .085, .055), (.17, .13, .085), bump=1.), oven=_d((.09, .06, .042), (.30, .21, .14), scale=2.5, bump=1.), water=_d((.012, .015, .016), (.018, .022, .022), bump=.05), rough=_d((.25, .22, .175), (.42, .38, .315), scale=1.1, bump=1., fine=18))
MANTLE = (.215, .175, .13)            # Saul's grey-brown wool mantle, worn from the dawn he leaves; his blanket at night
BAG, CLOTH, LEATHER = (.23, .155, .095), (.50, .43, .32), (.13, .08, .05)


def lie(m, s, who, at, heading, side=0., flat=None, cover=None, level=None, **k):
    """Someone lying down: head at `at`, feet towards `heading`. side = degrees rolled on to the right (-) or left (+) side; cover = mantle colour, thrown over from the chest to the shins."""
    sp = P.spec(who); H = sp["H"]; q = P.Mesh(); t = s.t; br = .006 * math.sin(t * 1.5 + H * 9); feet = k.pop("feet", [(-.085, .0, 0, 18), (.085, .06, 0, 12)]); hands = k.pop("hands", [(A(-.05, .155 + br, .66 * H), .3, (A(.9, .1, .3), A(0, -1, 0))), (A(.10, .15 + br, .60 * H), .3, (A(-.9, .1, .2), A(0, -1, 0)))])
    P.person(q, who, (0, 0), 0, 0, hands=hands, feet=feet, blink=k.pop("blink", 1.), **k); g = level if level is not None else S.z(*at)
    T = Rz(-heading) @ np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]]) @ Rz(side)              # standing up +Z -> lying with the feet pointing along the heading, face up
    move = lambda V: (V - A(0, 0, H)) @ T.T + A(at[0], at[1], g + .115 + .05 * abs(math.sin(math.radians(side))))
    for V, C in zip(q.V, q.C): V = move(V); low = V[:, 2] < g + .012; V[low, 2] = g + .012; q_ = V; m.V.append(q_); m.C.append(C)
    m.F += [tuple(i + m.n for i in f) for f in q.F]; m.M += q.M; m.n += q.n
    if cover is not None:
        rows = np.linspace(.74, .12, 15); cols = np.linspace(-1, 1, 17); V = []
        for r in rows:
            for c in cols: w = .34 * H / 1.7; y = (.245 + .11 * r) * (1 - abs(c) ** 2.6) + .012 * math.sin(c * 9 + r * 14) + br * (r > .5); V.append(move(A(c * w * 1.12, 0, r * H)[None])[0] * A(1, 1, 0) + A(0, 0, max(g + .015 + .006 * math.sin(c * 20 + r * 30), g + .03 + y + .03 * math.sin(r * 9))))
        m.add(np.array(V), [(i * 17 + j, i * 17 + j + 1, (i + 1) * 17 + j + 1, (i + 1) * 17 + j) for i in range(14) for j in range(16)], cover, 1)
    s.at[who] = (at[0], at[1], g, heading, .15); return move


_dn = lambda who, s: max(0., .93 * P.spec(who)["H"] - s.at[who][4])      # how far the shoulders come down when seated (after act())
def bag(m, s, who, full=1., side=1, col=BAG, lean=0, frm=None, q=1.):
    """A cloth bag on a strap across the body, hanging at the hip. frm=(bag, top of the strap) and q: on its way there from somebody's hand (q=0) over the head (q=1)."""
    H = P.spec(who)["H"]; w = P.spec(who)["wide"]; dn = _dn(who, s); L = lambda *v: S.local(who, v[0] * H * side, (v[1] + math.tan(math.radians(lean)) * max(0, v[2] - .5)) * H, max(.22, v[2] * H - dn), s); c = L(.165 * w, .02, .47); f = unit(L(0, 1, 0) - L(0, 0, 0)); d = .035 + .05 * full; u = 1.3 if P.spec(who).get("cloak") else 1.; T = [L(.115 * w * (1.08 if u > 1 else 1), .062 * u, .66), L(.02, .080 * (1.08 if u > 1 else 1), .775), L(-.085 * w, .035, .822), L(-.095 * w, -.03, .812), *((L(-.05 * w, -.100, .765), L(.03, -.112, .68), L(.125 * w, -.095, .56)) if u > 1 else (L(0, -.082, .72), L(.12 * w, -.060, .58)))]
    if frm is not None:
        b, t = (np.asarray(v, float) for v in frm); o = _turn(who, s, (.05, 0, 0)); b0 = b + A(0, 0, .10); up = A(0, 0, .30 * math.sin(math.pi * q)); T = [S.mix(b0 + (t - b0) * k + o * g, p, q) + up * h for p, (k, g, h) in zip(T, ((.4, 1, .2), (.75, 1, .6), (1, .3, 1), (1, -.3, 1), *(((.85, -1, .9),) if len(T) > 6 else ()), (.75, -1, .8), (.4, -1, .3)))]; c = S.mix(b, c, q)
    m.loft([c + A(0, 0, .11), c + A(0, 0, .06), c - A(0, 0, .05), c - A(0, 0, .15), c - A(0, 0, .19)], [(.10, .02), (.125, .35 * d + .012), (.14, .8 * d), (.135, d), (.08, .4 * d)], col, 1, f, 18, 4, lambda th, u: 1 + .06 * np.sin(5 * th + 8 * u))
    P.rope(m, [c + A(0, 0, .10), *T, c + A(0, 0, .10)], .009)
    return c


def skin(m, s, who, side=-1):      # seated: it lies on the ground beside them
    H = P.spec(who)["H"]; down = _dn(who, s) > .2; c = S.local(who, side * (.24 if down else .155) * H, (.10 if down else -.03) * H, .14 if down else .47 * H, s); m.loft([c + A(0, 0, .16), c + A(0, 0, .12), c + A(0, 0, .02), c - A(0, 0, .10), c - A(0, 0, .15)], [.018, .03, .068, .06, .02], (.055, .038, .028), 1, (1, 0, 0), 14, 4); P.rope(m, [c + A(0, 0, .15), c + A(.05, .05, .10), c + A(.10, .06, -.04), c + A(.08, .10, -.125), c + A(.02, .12, -.125)] if down else [c + A(0, 0, .15), S.local(who, side * .10 * H, .02 * H, .83 * H, s), S.local(who, side * .10 * H, -.045 * H, .81 * H, s), c + A(0, 0, .15)], .007)   # goatskin water bag


_person = P.person
def _carrying(m, name, pos, heading, g, sit=None, **k):
    """Ahinoam is far along with Michal: low and wide, the cloth hanging straight from the top of the belly to the hem."""
    if name != "ahinoam": return _person(m, name, pos, heading, g, sit=sit, **k)
    P.SPEC[name]["belly"] = .37 if sit else 0; r = _person(m, name, pos, heading, g, sit=sit, **k)
    if not sit:
        H, wd, cl, hem = r["H"], P.SPEC[name]["wide"], P.SPEC[name]["cloth"], P.SPEC[name]["hem"] - .505      # (height from the hips, how far the back, the front and the sides stand out), in body heights
        R = [(.250, .066, .074, .100), (.185, .068, .088, .102), (.110, .070, .110, .108), (.040, .072, .122, .114), (-.030, .076, .120, .118), (-.140, .084, .112, .124), (-.300, .090, .106, .136), (hem - .004, .094, .104, .150)]
        c = lambda z, y: r["up"](0, y, z) if z > 0 else r["hip"] + r["B"] @ A(0, y, z) * H
        m.loft([c(z, (f - b) / 2) for z, b, f, _ in R], np.array([(w * wd, (f + b) / 2) for _, b, f, w in R]) * H, cl, 1, r["B"][:, 0], 40, 5, lambda th, u: 1 + .035 * np.clip((np.array(u) - .35) / .65, 0, 1) * np.sin(7 * th + 1.))
    return r
P.person = _carrying
_ik, IK = P.ik, []
def _keep(*a): r = _ik(*a); IK.append(r); del IK[:-2]; return r
P.ik = _keep                                          # the last two are always the elbows and wrists of whoever was drawn last
def scratch(m):                                       # the thorn's marks along the left forearm of the person just drawn (Saul, from the stream bed on)
    el, wr = IK[0]; u = unit(wr - el); o = unit(A(0, 0, 1) - u * u[2]); v = np.cross(u, o); r = float(np.linalg.norm(wr - el)) / .152 * .0225
    for a, b, t in ((.30, .72, .5), (.38, .80, .9), (.52, .74, 1.25)):
        for g in (1, -1): n = o * math.cos(t) + v * g * math.sin(t); p, q = el + (wr - el) * a + n * r, el + (wr - el) * b + n * r * .86; m.loft([p, (p + q) / 2 + n * r * .06, q], [.0008, .0022, .0008], (.30, .035, .028), 1, n, 5, 2)


def staff(m, s, who, hand, tip=None, top=.55): h = np.asarray(hand, float); e = h - A(0, 0, h[2] - s.at[who][2]) if tip is None else np.asarray(tip, float); u = unit(h - e); P.rod(m, e, h + u * top, .014)


def bow(m, grip, up=(0, 0, 1), fwd=(0, 1, 0), L=1.25, strung=1): g, u, f = np.asarray(grip, float), unit(A(*up)), unit(A(*fwd)); C = [g + u * (t * L / 2) - f * (.20 * t * t - .03 * abs(t) ** 6) * (1 if strung else .35) for t in np.linspace(-1, 1, 11)]; m.loft(C, [.006, .009, .012, .014, .015, .016, .015, .014, .012, .009, .006], (.20, .125, .065), 1, (.3, .8, .5), 8, 2); strung and m.loft([C[0], C[-1]], [.0018] * 2, (.42, .36, .27), 1, (.3, .8, .5), 5, 2)


def cloth(m, c, r=.16, col=CLOTH, h=.02, seed=0): V = [np.asarray(c) + A(0, 0, h)] + [np.asarray(c) + A(r * k / 5 * math.cos(a / 24 * 6.2832) * (1 + .12 * math.sin(a * 1.3 + seed)), r * k / 5 * math.sin(a / 24 * 6.2832) * (1 + .12 * math.cos(a * 1.7 + seed)), h * (1 - (k / 5) ** 2) + .006 * math.sin(a * 1.6 + k)) for k in range(1, 6) for a in range(24)]; m.add(V, [(0, 1 + a, 1 + (a + 1) % 24) for a in range(24)] + [(1 + k * 24 + a, 1 + (k + 1) * 24 + a, 1 + (k + 1) * 24 + (a + 1) % 24, 1 + k * 24 + (a + 1) % 24) for k in range(4) for a in range(24)], col, 1)


def mat(m, a, b, w=.75, col=(.42, .34, .20)):       # a reed mat from a to b
    a, b = A(*a[:2], S.z(*a[:2])), A(*b[:2], S.z(*b[:2])); u = unit(b - a); v = np.cross(A(0, 0, 1), u); k = 24; V = [a + (b - a) * i / k + v * w * (j / 6 - .5) + A(0, 0, .014 + .003 * math.sin(i * 2.6 + j * 3)) for i in range(k + 1) for j in range(7)]
    C = np.array([np.array(col) * (.82 if (i // 2 + j) % 2 else 1.) for i in range(k + 1) for j in range(7)]); m.add(V, [(i * 7 + j, (i + 1) * 7 + j, (i + 1) * 7 + j + 1, i * 7 + j + 1) for i in range(k) for j in range(6)], C, 1)


def loaf(m, c, r=.115, part=1., tilt=(0, 0, 1), turn=0.):
    """A curved, blistered tannur loaf, or part of one (part = .5 a half): a thick bent disc."""
    n = unit(A(*tilt)); u = unit(np.cross(n, A(.31, .92, .22))); v = np.cross(n, u); K = 20; V, C = [], []
    for sgn in (1, -1):
        for k in range(6):
            for a in range(K + 1): t = turn + a / K * 6.2832 * part; q = r * k / 5 * (1 + .05 * math.sin(a * 2.1)); V.append(np.asarray(c, float) + u * q * math.cos(t) + v * q * math.sin(t) + n * (.032 * (q * math.cos(t - turn) / r) ** 2 + sgn * .011 * (1 - (k / 5) ** 4) + .003 * math.sin(a * 3 + k * 5))); C.append(np.array((.50, .36, .20)) * (.55 if (a * 7 + k * 5) % 11 == 0 else 1. if k < 5 else .8))
    F = []
    for b in (0, 6 * (K + 1)):
        for k in range(5): F += [(b + k * (K + 1) + a, b + (k + 1) * (K + 1) + a, b + (k + 1) * (K + 1) + a + 1, b + k * (K + 1) + a + 1) for a in range(K)]
    if part < 1: F += [(k * (K + 1) + a, (k + 1) * (K + 1) + a, 6 * (K + 1) + (k + 1) * (K + 1) + a, 6 * (K + 1) + k * (K + 1) + a) for k in range(5) for a in (0, K)]
    m.add(V, F, np.array(C), 1)


hold = lambda who, s, right, fwd, up, grip=.5, d=None, palm=None: (S.local(who, right, fwd, up, s), grip, None if d is None else (_turn(who, s, d), _turn(who, s, palm or (0, 0, -1))))
def _turn(who, s, v): return Rz(-s.at[who][3]) @ A(*v)
def place(s, who, at, face, level=None): s.at[who] = (at[0], at[1], S.z(*at) if level is None else level, S.toward(at, face) if not isinstance(face, (int, float)) else face, 1.5)      # so hands can be worked out before act()
