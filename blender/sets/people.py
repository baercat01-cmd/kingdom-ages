"""Rehearsal characters for any built set: simple animated people with real proportions, faces, hair and clothes (E01-93).
Cody, 2026-12-25: "for the stand-ins, can you make them appear somewhat real, even as animated characters". Never in the finished film.
person(spec, pose) builds one mesh for one frame. Metres; heading in degrees, 0 = facing +Y, 90 = facing +X. Right hand is index 1."""
import bpy, math, numpy as np
A = lambda *v: np.array(v, float)
unit = lambda v: v / (np.linalg.norm(v) + 1e-9)


def Rx(d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return A([1, 0, 0], [0, c, -s], [0, s, c])
def Rz(d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return A([c, -s, 0], [s, c, 0], [0, 0, 1])
def smooth(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


SKIN = {"girl": (.40, .235, .145), "hired": (.36, .20, .12), "old": (.33, .185, .115), "father": (.33, .175, .10)}
SPEC = {"girl": dict(H=1.32, head=1.0, skin=SKIN["girl"], cloth=(.46, .37, .25), hair=(.012, .009, .008), style="braid", hem=.17, bare=1, wide=.90, iris=(.055, .028, .013)),
        "hired": dict(H=1.75, head=1.04, skin=SKIN["hired"], cloth=(.105, .062, .042), hair=(.014, .010, .009), style="curls", beard=.010, hem=.24, wide=1.05, iris=(.055, .028, .013)),
        "old": dict(H=1.70, head=1.04, skin=SKIN["old"], cloth=(.27, .215, .16), hair=(.15, .145, .135), style="short", beard=.034, hem=.16, wide=1.08, cloak=(.235, .185, .135), iris=(.05, .028, .014)),
        "father": dict(H=1.70, head=1.03, skin=SKIN["father"], cloth=(.45, .36, .235), hair=(.055, .048, .043), style="short", beard=.012, hem=.27, wide=.98, thin=.93, iris=(.05, .026, .013))}
# Episode 1 cast, from bible/cast/. hair styles: braid, curls, short, tied (long, tied at the nape), loose (to the shoulders), bald (dark or white back and sides, tied). veil/wrap = head cloth colour;
# beard = thickness, blen = how far it hangs, cloak = mantle colour, stripe = its bands, belly = stomach.  "name#3" is the same kind of person with his own height, cloth and hair: use it for crowds.
_e = (.055, .028, .013); _blk = (.014, .010, .009); _oat = (.42, .34, .235); _brown = (.16, .105, .07)
SPEC.update({
    "samuel": dict(H=1.65, head=1.03, skin=(.33, .19, .115), cloth=(.50, .44, .34), hair=(.27, .26, .24), style="tied", beard=.030, blen=.075, hem=.07, wide=.92, thin=.93, cloak=(.60, .53, .41), iris=_e),
    "samuel_prime": dict(H=1.65, head=1.03, skin=(.33, .19, .115), cloth=(.50, .44, .34), hair=(.045, .038, .034), style="tied", beard=.028, blen=.05, hem=.07, wide=.96, thin=.94, cloak=(.60, .53, .41), iris=_e),
    "samuel_boy": dict(H=1.40, head=1.0, skin=(.38, .225, .14), cloth=(.58, .54, .45), hair=(.02, .015, .012), style="tied", hem=.17, wide=.88, bare=1, young=1, iris=_e),
    "joel": dict(H=1.68, head=1.06, skin=(.38, .23, .145), cloth=(.46, .33, .19), hair=(.03, .021, .016), style="short", beard=.018, blen=.02, hem=.07, wide=1.18, belly=.35, cloak=(.21, .075, .055), iris=_e),
    "abiah": dict(H=1.72, head=1.0, skin=(.41, .26, .17), cloth=(.45, .37, .25), hair=(.035, .025, .02), style="short", beard=.008, hem=.07, wide=.88, thin=.90, cloak=(.13, .13, .16), iris=_e),
    "landowner": dict(H=1.74, head=1.07, skin=(.36, .215, .135), cloth=(.40, .24, .13), hair=(.16, .16, .155), style="short", beard=.016, blen=.015, hem=.07, wide=1.22, belly=.28, cloak=(.12, .06, .045), iris=_e),
    "landowner_man": dict(H=1.72, head=1.02, skin=(.36, .215, .135), cloth=(.55, .48, .36), hair=_blk, style="tied", beard=.010, hem=.27, wide=.98, iris=_e),
    "witness": dict(H=1.68, head=1.03, skin=(.33, .185, .115), cloth=_oat, hair=(.06, .052, .046), style="short", beard=.022, hem=.24, wide=1.0, cloak=(.24, .18, .12), iris=_e),
    "old_witness": dict(H=1.62, head=1.03, skin=(.32, .18, .11), cloth=(.33, .26, .18), hair=(.36, .35, .33), style="bald", beard=.030, blen=.05, hem=.10, wide=.94, thin=.92, cloak=(.20, .15, .105), iris=_e),
    "ephraim": dict(H=1.68, head=1.04, skin=(.36, .215, .135), cloth=_oat, hair=(.10, .095, .09), style="bald", beard=.026, blen=.04, hem=.08, wide=1.05, belly=.12, cloak=(.105, .062, .04), stripe=(.55, .47, .35), iris=_e),
    "ephraim_prime": dict(H=1.68, head=1.04, skin=(.36, .215, .135), cloth=_oat, hair=(.02, .015, .013), style="tied", beard=.024, blen=.03, hem=.08, wide=1.0, cloak=(.105, .062, .04), stripe=(.55, .47, .35), iris=_e),
    "manasseh": dict(H=1.64, head=1.04, skin=(.32, .18, .11), cloth=(.40, .34, .25), hair=(.52, .51, .48), style="tied", beard=.034, blen=.10, hem=.08, wide=.95, thin=.93, cloak=(.12, .078, .052), iris=_e),
    "manasseh_young": dict(H=1.68, head=1.02, skin=(.34, .195, .12), cloth=(.36, .28, .18), hair=_blk, style="curls", beard=.010, hem=.30, wide=.98, iris=_e),
    "judah": dict(H=1.70, head=1.07, skin=(.22, .115, .068), cloth=(.38, .31, .21), hair=(.055, .052, .05), style="loose", beard=.034, blen=.05, hem=.10, wide=1.20, wrap=(.30, .24, .17), cloak=(.05, .042, .037), iris=_e),
    "benjamin": dict(H=1.65, head=1.02, skin=(.33, .19, .115), cloth=_oat, hair=(.03, .025, .022), style="loose", beard=.016, blen=.12, hem=.10, wide=.93, thin=.94, wrap=(.46, .39, .28), cloak=(.18, .125, .085), iris=_e),
    "elder": dict(H=1.67, head=1.03, skin=(.33, .19, .118), cloth=_oat, hair=(.12, .115, .11), style="short", beard=.026, blen=.04, hem=.09, wide=1.03, cloak=(.20, .14, .095), iris=_e),
    "man": dict(H=1.68, head=1.03, skin=(.33, .19, .118), cloth=(.36, .28, .185), hair=(.02, .016, .014), style="short", beard=.014, hem=.25, wide=1.0, iris=_e),
    "young_man": dict(H=1.70, head=1.01, skin=(.36, .21, .13), cloth=(.42, .33, .22), hair=_blk, style="curls", beard=.004, hem=.27, wide=.95, iris=_e),
    "soldier": dict(H=1.70, head=1.03, skin=(.32, .18, .112), cloth=(.27, .20, .13), hair=_blk, style="short", beard=.014, hem=.30, wide=1.06, wrap=(.33, .27, .19), iris=_e),
    "philistine": dict(H=1.72, head=1.03, skin=(.40, .25, .165), cloth=(.24, .055, .04), hair=(.03, .02, .015), style="short", hem=.30, wide=1.06, wrap=(.42, .09, .06), iris=_e),
    "saul": dict(H=1.98, head=1.10, skin=(.31, .17, .105), cloth=(.36, .27, .175), hair=(.022, .016, .013), style="loose", beard=.022, blen=.015, hem=.24, wide=1.07, cloak=None, iris=_e),
    "servant": dict(H=1.62, head=1.0, skin=(.29, .16, .095), cloth=(.43, .35, .24), hair=_blk, style="curls", beard=.011, hem=.29, wide=.93, iris=_e),
    "kish": dict(H=1.68, head=1.08, skin=(.28, .155, .092), cloth=(.40, .32, .21), hair=(.50, .49, .46), style="short", beard=.030, blen=.025, hem=.09, wide=1.15, cloak=(.22, .15, .10), iris=_e),
    "jonathan": dict(H=1.72, head=1.0, skin=(.31, .17, .105), cloth=(.44, .36, .25), hair=(.018, .013, .011), style="tied", hem=.28, wide=.90, young=1, bare=1, iris=_e),
    "ahinoam": dict(H=1.65, head=.98, skin=(.41, .26, .17), cloth=(.30, .20, .135), hair=_blk, style="tied", veil=(.58, .51, .40), hem=.05, wide=.90, young=1, iris=_e),
    "woman": dict(H=1.55, head=.98, skin=(.36, .21, .13), cloth=(.33, .24, .16), hair=_blk, style="tied", veil=(.46, .38, .27), hem=.05, wide=.92, young=1, iris=_e),
    "maiden": dict(H=1.52, head=.98, skin=(.39, .235, .15), cloth=(.48, .37, .24), hair=_blk, style="braid", hem=.08, wide=.88, young=1, bare=1, iris=_e),
    "child": dict(H=1.12, head=.94, skin=(.38, .225, .14), cloth=(.42, .34, .23), hair=_blk, style="curls", hem=.18, wide=.88, young=1, bare=1, iris=_e),
    "eli": dict(H=1.68, head=1.07, skin=(.44, .295, .21), cloth=(.62, .58, .49), hair=(.55, .54, .51), style="bald", beard=.032, blen=.10, hem=.05, wide=1.22, belly=.45, cloak=(.19, .125, .085), iris=(.25, .25, .25)),
    "priest": dict(H=1.68, head=1.03, skin=(.35, .205, .128), cloth=(.63, .59, .50), hair=(.03, .023, .02), style="short", beard=.026, blen=.03, hem=.05, wide=1.03, wrap=(.60, .56, .47), iris=_e)})


def spec(name):
    """SPEC[name]; for "elder#7" the same with that person's own height, build, cloth, cloak and hair."""
    if name in SPEC: return SPEC[name]
    b, k = name.split("#"); q = np.random.default_rng(sum(map(ord, b)) * 101 + int(k)); s = dict(SPEC[b]); v = lambda c, a: tuple(np.clip(A(*c) * q.uniform(1 - a, 1 + a) * q.uniform(.93, 1.07, 3), .01, .7)); s.update(H=s["H"] * q.uniform(.96, 1.04), wide=s["wide"] * q.uniform(.93, 1.1), skin=v(s["skin"], .14), cloth=v(s["cloth"], .4), hair=v(s["hair"], .5))
    if s.get("cloak"): s["cloak"] = v(s["cloak"], .45)
    if s.get("beard"): s["beard"] *= q.uniform(.7, 1.2)
    if s["style"] == "short" and b in ("elder", "man"): s["style"] = ("short", "curls", "tied", "short")[int(q.integers(4))]; s["wrap"] = (None, None, v((.38, .31, .21), .3))[int(q.integers(3))]
    SPEC[name] = s; return s


class Mesh:
    def __init__(s): s.V, s.F, s.C, s.M, s.n = [], [], [], [], 0

    def add(s, V, F, col, mat):
        V = np.asarray(V, float); s.V.append(V); s.C.append(np.broadcast_to(np.asarray(col, float), (len(V), 3))); s.F += [tuple(i + s.n for i in f) for f in F]; s.M += [mat] * len(F); s.n += len(V)

    def loft(s, P, R, col, mat, side=(1, 0, 0), n=20, per=5, fold=None, cap=True):
        """A smooth skin through rings: centres P, half-widths R [(across, deep)], `side` = the across direction."""
        P, R = np.asarray(P, float), np.asarray([(r, r) if np.isscalar(r) else r for r in R], float); K = (len(P) - 1) * per + 1; t = np.linspace(0, len(P) - 1, K)
        def cr(Q):
            i = np.clip(t.astype(int), 0, len(Q) - 2); u = (t - i)[:, None]; q = lambda j: Q[np.clip(j, 0, len(Q) - 1)]; m0, m1 = (q(i + 1) - q(i - 1)) / 2, (q(i + 2) - q(i)) / 2
            return (2 * u**3 - 3 * u**2 + 1) * q(i) + (u**3 - 2 * u**2 + u) * m0 + (-2 * u**3 + 3 * u**2) * q(i + 1) + (u**3 - u**2) * m1
        C, r = cr(P), np.maximum(cr(R), 1e-4); T = np.gradient(C, axis=0); th = np.arange(n) / n * 2 * np.pi; V = []; sd = np.asarray(side, float)
        for k in range(K):
            tt = unit(T[k]); a = unit(sd - tt * (sd @ tt)); b = np.cross(tt, a); f = 1 if fold is None else fold(th, k / (K - 1)); V.append(C[k] + np.outer(np.cos(th) * r[k, 0] * f, a) + np.outer(np.sin(th) * r[k, 1] * f, b))
        F = [(k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j) for k in range(K - 1) for j in range(n)]
        if cap: F += [tuple(range(n))[::-1], tuple(range((K - 1) * n, K * n))]
        s.add(np.concatenate(V), F, col, mat)

    def ball(s, c, r, col, mat, R=np.eye(3), n=14): U, F = SPH(n); s.add(np.asarray(c) + (U * np.asarray(r)) @ R.T, F, col, mat)


_S = {}
def SPH(n):
    if n not in _S:
        m = n * 2; V = [(0, 0, 1)] + [(math.sin(i / n * math.pi) * math.cos(j / m * 2 * math.pi), math.sin(i / n * math.pi) * math.sin(j / m * 2 * math.pi), math.cos(i / n * math.pi)) for i in range(1, n) for j in range(m)] + [(0, 0, -1)]
        F = [(0, 1 + j, 1 + (j + 1) % m) for j in range(m)] + [(1 + i * m + j, 1 + (i + 1) * m + j, 1 + (i + 1) * m + (j + 1) % m, 1 + i * m + (j + 1) % m) for i in range(n - 2) for j in range(m)] + [(len(V) - 1, 1 + (n - 2) * m + (j + 1) % m, 1 + (n - 2) * m + j) for j in range(m)]
        _S[n] = np.array(V, float), F
    return _S[n]


def ik(a, b, l1, l2, pole):
    d = b - a; L = min(np.linalg.norm(d), (l1 + l2) * .995); u = unit(d); x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); h = math.sqrt(max(l1 * l1 - x * x, 0)); p = unit(pole - u * (pole @ u)); return a + u * x + p * h, a + u * L


def face(d, sp):
    """Unit directions -> points of a real-ish head: brow, sockets, nose, cheekbones, lips, chin, jaw."""
    x, y, z = d.T; th = sp.get("thin", 1); young = sp["style"] == "braid" or sp.get("young"); g = lambda cx, cz, sx, sz: np.exp(-((x - cx) / sx) ** 2 - ((z - cz) / sz) ** 2) * smooth(y, 0, .5)
    w = .076 * th * (1 - (.30 if not young else .26) * smooth(-z, .15, 1.0)); r = np.stack([x * w, y * .094 * (1 - .10 * smooth(-z, .5, 1)), z * (.116 if not young else .108)], 1)
    f = -.007 * smooth(y, .6, 1) + .006 * (g(.3, .2, .3, .09) + g(-.3, .2, .3, .09)) * (0 if young else 1) - .011 * (g(.36, .05, .17, .11) + g(-.36, .05, .17, .11)) + .006 * (g(.55, -.16, .2, .16) + g(-.55, -.16, .2, .16))
    f += (.021 if young else .029) * np.exp(-(x / np.interp(z, [-.3, .15], [.13, .09])) ** 2) * smooth(z, -.32, -.22) * (1 - smooth(z, -.2, .22)) * smooth(y, 0, .5) + .007 * (g(.12, -.24, .07, .05) + g(-.12, -.24, .07, .05)) + .005 * g(0, -.46, .28, .14) + .009 * g(0, -.80, .22, .14)
    if not young: f -= .006 * (g(.6, -.42, .18, .2) + g(-.6, -.42, .18, .2)) / th ** 6
    r[:, 1] += f; return r


def head(m, sp, c, R, po):
    k, sk, hc = sp["head"], A(*sp["skin"]), sp["hair"]; U, F = SPH(44); P = face(U, sp); x, y, z = U.T; g = lambda cx, cz, sx, sz: np.exp(-((x - cx) / sx) ** 2 - ((z - cz) / sz) ** 2) * smooth(y, 0, .5); put = lambda q: c + (np.asarray(q) * k) @ R.T
    ax = np.abs(x); shade = np.zeros_like(x) if not sp.get("beard") else .72 * smooth(-.20 - .16 * np.exp(-((ax - .48) / .2) ** 2) + .55 * smooth(ax, .7, .97) - z, -.12, .16) * smooth(y, -.3, .1)
    warm = (g(.5, -.15, .25, .2) + g(-.5, -.15, .25, .2) + g(0, -.2, .14, .14))[:, None]; dark = (g(.36, .04, .2, .12) + g(-.36, .04, .2, .12))[:, None]; skin_ = sk * (1 + warm * A(.18, -.03, -.05)) * (1 - .28 * dark); skin_ = skin_ * (1 - shade[:, None]) + A(*hc) * 1.3 * shade[:, None]; m.add(put(P), F, skin_, 0)
    jaw = po.get("mouth", 0.); lp = lambda a, dz=0, out=0: face(unit_rows(A([math.sin(a), math.cos(a), dz])), sp)[0] + A(0, out, 0)
    zm = -.46; m.loft([put(lp(a, zm + .015 - .02 * (a / .3) ** 2, .0015)) for a in np.linspace(-.27, .27, 7)], [.001, .003, .0042, .0038, .0042, .003, .001], sk * A(.86, .60, .60), 0, R[:, 2], 8, 3)
    m.loft([put(lp(a, zm - .055 - .03 * (1 - (a / .3) ** 2) - jaw * .13 * (1 - (a / .3) ** 2), .001)) for a in np.linspace(-.25, .25, 7)], [.001, .0035, .005, .0055, .005, .0035, .001], sk * A(.92, .64, .62), 0, R[:, 2], 8, 3)
    if jaw > .05: m.ball(put(lp(0, zm - .02 - jaw * .06, -.004)), A(.017, .006, .003 + .011 * jaw) * k, (.03, .008, .008), 0, R, 8)
    look = po.get("eyes", (0, 0)); blink = po.get("blink", 0.)
    for s in (-1, 1):
        e = face(unit_rows(A([s * .37, .9, .055])), sp)[0] + A(0, -.0075, 0); Re = R @ Rz(-look[0]) @ Rx(-look[1]); m.ball(put(e), .0125 * k, (.62, .58, .53), 2, R, 10); m.ball(put(e) + Re @ A(0, .0074, 0) * k, A(.0058, .0058, .0058) * k, sp["iris"], 2, Re, 8); m.ball(put(e) + Re @ A(0, .0109, 0) * k, A(.0025, .0025, .0025) * k, (.002, .002, .002), 2, Re, 6)
        U2, F2 = SPH(12); up = U2 * .0142; tilt = Rx(7 - 60 * blink - .7 * look[1]); keep = [f for f in F2 if all(U2[i][2] > -.02 for i in f)]; m.add(put(e + up @ tilt.T), keep, sk * .80, 0)
        keep = [f for f in F2 if all(U2[i][2] < -.35 for i in f)]; m.add(put(e + up), keep, sk * .92, 0)
        b = [put(face(unit_rows(A([s * q, .9, .235 + .035 * math.sin((q - .1) * 4) + po.get("brow", 0) * .05])), sp)[0] + A(0, .002, 0)) for q in np.linspace(.13, .64, 6)]; m.loft(b, [(.004, .003), (.0058, .004), (.006, .004), (.0055, .0035), (.004, .003), (.0015, .001)], A(*hc) * (1 if sp["style"] != "short" else .9), 1, R[:, 2], 8, 3)
        m.ball(put(A(s * .077 * sp.get("thin", 1), -.008, .0)), A(.008, .018, .031) * k, sk * .94, 0, R @ Rz(-s * 18), 10)
    rng = np.random.default_rng(3); nz = np.sin(x * 37 + 3 * np.sin(z * 23)) * np.sin(y * 31 + 2 * np.sin(x * 19)) * .5
    line = z - y * .72 - .9 * np.maximum(0, -z - .15) - (.05 if sp["style"] != "short" else .16 - .10 * np.abs(x)); on = smooth(line, 0, .16); T = dict(braid=.013, curls=.012, short=.010).get(sp["style"], .012)
    if sp["style"] == "bald": on = on * smooth(-z - .5 * np.maximum(0, y), -.42, -.22)
    if sp["style"] == "braid": T = T * (1 + .16 * np.sin(np.arctan2(x, z + .2) * 46))
    O = np.stack([x * .077 * sp.get("thin", 1), y * .096 - .002, z * .117], 1); Q = O * (.70 + .30 * smooth(line, -.05, .05))[:, None] + U * (on * (T + .0025 * nz * (sp["style"] != "braid")))[:, None]; m.add(put(Q), F, A(*hc) * (1 + .35 * nz[:, None]), 1)
    if sp["style"] == "curls":
        i = np.where(line > .03)[0]; i = rng.choice(i, 460, replace=False); B, Fb = SPH(5)
        for j in i: r = rng.uniform(.008, .0135); m.add(put(O[j] + U[j] * (.012 + rng.uniform(0, .009)) + B * A(r, r, r * .8)), Fb, A(*hc) * rng.uniform(.7, 1.7), 1)
    if sp["style"] == "braid":
        sway = po.get("sway", 0.); top = c + R @ A(.0, -.088, -.05) * k; n = 34
        for ph in (0, 2.094, 4.189):
            path = []
            for q in np.linspace(0, 1, n): a = q * 19 + ph; path.append(top + R @ A(math.sin(a) * .013 + sway * .05 * q * q, 0, 0) + A(0, 0, -.40 * q) + (R[:, 1] * A(1, 1, 0)) * (-.030 - .028 * math.sin(q * 2.4) + math.sin(2 * a) * .007))
            m.loft(path, [.0135 * (1 - .35 * q) for q in np.linspace(0, 1, n)], A(*hc) * 1.3, 1, R[:, 0], 8, 1)
        m.ball(path[-1] + A(0, 0, -.012), A(.011, .011, .03), hc, 1)
    fw = lambda a, rx, ry, h: put(A(math.sin(a) * rx, -math.cos(a) * ry, h))             # a = 0 behind the head
    def drape(lv, span, col, wav=.03): th = np.linspace(-span, span, 40); m.add(np.concatenate([[fw(a, rx * (1 + wav * math.sin(a * 11 + h * 30)), ry * (1 + wav * math.sin(a * 9)), h) for a in th] for h, rx, ry in lv]), [(i * 40 + j, i * 40 + j + 1, (i + 1) * 40 + j + 1, (i + 1) * 40 + j) for i in range(len(lv) - 1) for j in range(39)], col, 1)
    if sp["style"] in ("tied", "bald") and not sp.get("veil"): L = .20 if sp["style"] == "tied" else .12; m.loft([put(A(0, -.070, -.045)), put(A(0, -.103, -.075)), put(A(0, -.112, -.10)), put(A(0, -.112, -.10)) - A(0, 0, L * .5) - R[:, 1] * A(.012, .012, 0), put(A(0, -.105, -.10)) - A(0, 0, L)], [(.05, .02), (.024, .018), (.017, .015), (.030, .020), (.006, .005)], A(*hc) * 1.15, 1, R[:, 0], 16, 6, lambda th, u: 1 + .10 * np.sin(6 * th + 5 * u))
    if sp["style"] == "loose": drape([(.075, .070, .090), (.0, .090, .106), (-.08, .098, .108), (-.15, .108, .106), (-.20, .112, .100), (-.225, .100, .088)], 1.95, A(*hc) * 1.15, .045)
    if sp.get("wrap"): m.loft([fw(a, .087 * sp.get("thin", 1), .108, .052 - .018 * math.cos(a)) for a in np.linspace(0, 6.283, 28)], [(.017, .006)] * 28, A(*sp["wrap"]), 1, R[:, 2], 8, 1, cap=False)
    if sp.get("veil"): v = A(*sp["veil"]); keep = [f for f in F if all(line[i] > -.03 for i in f)]; m.add(put(O + U * .022 + A(0, 0, .002)), keep, v, 1); drape([(.06, .092, .110), (-.02, .100, .118), (-.10, .108, .122), (-.18, .130, .128), (-.26, .165, .140), (-.33, .180, .148)], 2.05, v, .04)
    if sp.get("beard"):
        ax = np.abs(x); ln = -.27 - .20 * np.exp(-((ax - .48) / .17) ** 2) + .55 * smooth(ax, .74, .97); b = smooth(ln - z, -.04, .16) * smooth(y, -.28, .05) * (1 - np.exp(-(x / .25) ** 4 - ((z + .50) / .080) ** 4) * (y > 0)); tb = sp["beard"] * (.45 + .55 * smooth(-z, .45, .85)); O = face(U, sp); Q = O * (.90 + .10 * smooth(b, 0, .35))[:, None] + U * A(.7, .9, 1.25) * (b * (tb + .0022 * nz))[:, None]; Q[:, 2] -= jaw * .006 * smooth(-z, .5, .9); hang = sp.get("blen", 0) * smooth(-z, .5, .95) * b * (y > -.1); Q[:, 2] -= hang; Q[:, 0] *= 1 - .35 * hang / .12; Q[:, 1] += hang * .10
        m.add(put(Q), F, A(*hc) * (1.15 + .5 * nz[:, None]), 1)


def unit_rows(v): return v / np.linalg.norm(v, axis=1, keepdims=True)


def hand(m, w, d, palm, sk, s, k, grip=0.):
    """wrist w, pointing d, palm normal; s = -1 left, 1 right; grip 0 open .. 1 fist"""
    d, palm = unit(d), unit(palm - unit(d) * (palm @ unit(d))); a = np.cross(d, palm) * s; m.loft([w - d * .012 * k, w + d * .03 * k, w + d * .075 * k, w + d * .092 * k], [(.021 * k, .017 * k), (.034 * k, .014 * k), (.040 * k, .013 * k), (.036 * k, .010 * k)], sk, 0, a, 12, 3)
    for q, (o, L) in enumerate(((.029, .070), (.010, .078), (-.010, .073), (-.028, .058))):
        p = w + d * .086 * k + a * o * k; pts, dd = [p], d
        for j in range(3): ang = (8 + 78 * grip) * (1 if j else .8); dd = unit(dd * math.cos(math.radians(ang)) + np.cross(np.cross(d, palm), dd) * -math.sin(math.radians(ang)) * -1) if grip else unit(d + palm * .10 * (j + 1)); pts.append(pts[-1] + dd * L * k / 3)
        m.loft(pts, [.0092 * k, .0088 * k, .0078 * k, .005 * k], sk, 0, a, 8, 3)
    p = w + d * .028 * k + a * .030 * k; m.loft([p, p + (d * .55 + a * .7 + palm * .2) * .035 * k, p + (d * .9 + a * (.75 - .8 * grip) + palm * (.25 + .5 * grip)) * .058 * k], [.012 * k, .0105 * k, .006 * k], sk, 0, palm, 8, 3)


def leg_at(hip, knee, ank, zz):
    a, b = (hip, knee) if zz > knee[2] else (knee, ank); t = np.clip((zz - a[2]) / (b[2] - a[2] - 1e-6), 0, 1.3); return a + (b - a) * t


def person(m, name, pos, heading, g, sit=None, lean=0., twist=0., yaw=0., nod=0., hands=((None, 0, None), (None, 0, None)), feet=None, bob=0., **po):
    """pos (x, y); g = ground height; hands = 2 x (world wrist target or None, grip, (pointing, palm) or None); feet = 2 x local (x, y, z, toe-down degrees)"""
    sp = spec(name); H = sp["H"]; sk = A(*sp["skin"]); wd = sp["wide"]; B = Rz(-heading); o = A(pos[0], pos[1], g); hz = (sit + .09 if sit else .505 * H + bob); hip = o + A(0, 0, hz); Ru = B @ Rz(-twist) @ Rx(-lean); up = lambda *v: hip + Ru @ (A(*v) * H)
    side, fwd = Ru[:, 0], Ru[:, 1]; feet = feet or ([(-.10, .44, 0, 0), (.13, .38, 0, 0)] if sit else [(-.065 * H, .0, 0, 0), (.065 * H, .02, 0, 0)]); legs = []
    for i, s in enumerate((-1, 1)):
        # standing legs are straight, not crouched
        fx, fy, fz, toe = feet[i]; h = hip + B @ A(s * .052 * H * wd, 0, 0); an = o + B @ A(fx, fy, fz) + A(0, 0, .045 * H); seg = .246 * H if sit else min(.246 * H, max(.232 * H, .504 * np.linalg.norm(an - h))); kn, an = ik(h, an, seg, seg, B @ A(s * .12, 1, 0)); legs.append((h, kn, an)); tf = B @ Rx(-toe)
        m.loft([h, (h + kn) / 2, kn, kn + (an - kn) * .3, an + (kn - an) * .15, an - A(0, 0, .012 * H)], np.array([.050, .045, .034, .035, .022, .023]) * H, sk, 0, B[:, 0], 14, 4)
        f = an - A(0, 0, .022 * H); m.loft([f + tf @ A(0, -.034, .0) * H, f + tf @ A(0, .0, .008) * H, f + tf @ A(s * .003, .06, -.006) * H, f + tf @ A(s * .004, .105, -.013) * H], np.array([(.012, .012), (.021, .024), (.027, .015), (.021, .008)]) * H, sk * .9, 0, B[:, 0], 12, 4)
        if not sp.get("bare"): so = A(0, 0, -.021 * H); m.loft([f + so + tf @ A(0, -.05, 0) * H, f + so + tf @ A(0, .05, 0) * H, f + so + tf @ A(0, .118, .0) * H], np.array([(.022, .006), (.03, .006), (.02, .005)]) * H, (.10, .055, .03), 1, B[:, 0], 12, 4); m.loft([f + tf @ A(-.032, .055, -.012) * H, f + tf @ A(0, .055, .016) * H, f + tf @ A(.032, .055, -.012) * H], [.005 * H] * 3, (.10, .055, .03), 1, B[:, 1], 6, 4)
    # clothes
    cl, ph = A(*sp["cloth"]), sum(map(ord, name)); fold = lambda amt, n: (lambda th, u: 1 + amt * smooth(np.array(u), .05, 1.) * (np.sin(n * th + ph) * .6 + np.sin((n * 2 - 3) * th + ph * 2 + 3 * u) * .4)); waist = up(0, 0, .035)
    m.loft([up(0, .004, .347), up(0, .002, .328), up(0, 0, .300), up(0, .006, .235), up(0, .008 + .05 * sp.get("belly", 0), .13), waist], np.array([(.038, .036), (.064 * wd, .046), (.096 * wd, .056), (.100 * wd, .068), (.094 * wd, .067 + .05 * sp.get("belly", 0)), (.090 * wd, .066 + .03 * sp.get("belly", 0))]) * H, cl, 1, side, 32, 5, fold(.035, 5))
    m.loft([up(0, 0, .046), up(0, 0, .022)], np.array([(.100 * wd, .070)] * 2) * H, cl * .55, 1, side, 28, 2)
    if sit:
        for h, kn, an in legs: e = an + (kn - an) * (.55 if name == "hired" else .28); m.loft([h + A(0, 0, .02), (h + kn) / 2 + A(0, 0, .012), kn + A(0, 0, .008), kn + (e - kn) * .5, e], np.array([(.085, .078), (.075, .068), (.062, .060), (.060, .060), (.070, .066)]) * H, cl, 1, B[:, 0], 24, 5, fold(.07, 4))
        c0 = (legs[0][0] + legs[1][0]) / 2; c1 = (legs[0][1] + legs[1][1]) / 2; gap = np.linalg.norm(legs[0][1] - legs[1][1]) / 2; m.loft([waist, c0 + A(0, 0, .01), (c0 + c1) / 2 - A(0, 0, .02), c1 - A(0, 0, .055)], [(.096 * wd * H, .066 * H), (.115 * H, .085 * H), (.075 * H + gap * .5, .05 * H), (max(gap, .03), .025 * H)], cl * .95, 1, B[:, 0], 24, 5, fold(.05, 5))
    else:
        P, R = [waist], [(.096 * wd * H, .066 * H)]
        for zz in np.linspace(o[2] + .47 * H + bob, o[2] + sp["hem"] * H + bob, 5):
            l, r = (leg_at(*q, zz) for q in legs); c = (l + r) / 2; dl = B.T @ (r - l) / 2; q = (o[2] + .47 * H - zz) / (.47 * H); P.append(A(c[0], c[1], zz)); R.append((abs(dl[0]) + (.062 + .030 * q) * H * wd, abs(dl[1]) + (.062 + .022 * q) * H))
        m.loft(P, R, cl, 1, B[:, 0], 40, 5, fold(.085, 6))
    for i, s in enumerate((-1, 1)):
        sh = up(s * .102 * wd, 0, .284); tgt, gr, ori = hands[i]; tgt = np.asarray(tgt, float) if tgt is not None else (hip + B @ A(s * .125 * wd, .05, -.02) * H if not sit else (legs[i][1] + A(0, 0, .065) - B @ A(0, .05, 0)))
        el, wr = ik(sh, tgt, .172 * H, .152 * H, B @ A(s * .55, -.7, -.75)); m.loft([sh, (sh + el) / 2, el, el + (wr - el) * .35, wr], np.array([.032, .029, .024, .025, .0165]) * H * (.92 if name == "girl" else 1), sk, 0, side, 14, 4)
        e = sh + (el - sh) * (.86 if name != "girl" else .8); m.loft([up(s * .036 * wd, 0, .300), up(s * .072 * wd, 0, .291), sh + Ru @ A(s * .002, 0, -.004) * H, (sh + e) / 2, e], np.array([(.030, .018), (.040, .028), (.041, .034), (.039, .036), (.050, .046)]) * H, cl, 1, fwd, 24, 5, fold(.06, 4), cap=False)
        d, pl = ori if ori is not None else (unit(wr - el) * .8 + (A(0, 0, -.2) if not sit else B[:, 1] * .5), (B @ A(-s, 0, 0) if not sit else A(0, 0, -1))); hand(m, wr, np.asarray(d, float), np.asarray(pl, float), sk * .97, s, H / 1.72 * (1.0 if name != "girl" else 1.04), gr)
    if sp.get("cloak"):                                   # a wool cloak round the shoulders, open in front
        ck = A(*sp["cloak"]); th = np.linspace(math.radians(118), math.radians(422), 34); V = []; lv = [(.345, .050, .046), (.322, .092, .062), (.29, .128, .080), (.20, .150, .104), (.08, .158, .122), (-.04, .172, .142), (-.13, .190, .155)]
        for zz, rx, ry in lv: f = 1 + .05 * np.sin(9 * th + zz * 9) * (zz < .25); V.append(up(0, -.004, zz) + (np.outer(np.cos(th) * rx * f, side) + np.outer(np.sin(th) * ry * f, fwd)) * H)
        n = len(th); m.add(np.concatenate(V), [(k * n + j, k * n + j + 1, (k + 1) * n + j + 1, (k + 1) * n + j) for k in range(len(lv) - 1) for j in range(n - 1)], ck if not sp.get("stripe") else np.where((np.tile(np.arange(n), len(lv)) % 6 < 2)[:, None], A(*sp["stripe"]), ck), 1)
    k = sp["head"]; Rh = B @ Rz(-twist * .6) @ Rz(-yaw) @ Rx(-lean * .45 - nod); pv = up(0, .008, .352); m.loft([up(0, .0, .315), (up(0, .0, .315) + pv) / 2, pv + Rh @ A(0, .008, .035)], np.array([.040, .034, .033]) * H * (.82 if name == "girl" else 1.0), sk * .93, 0, side, 18, 4)
    c = pv + Rh @ A(0, .024, .100) * k; head(m, sp, c, Rh, po)
    if name == "girl":
        ring = [up(.045 * math.sin(a), .004 + .050 * math.cos(a), .334 - .022 * (math.cos(a) + 1) / 2) for a in np.linspace(0, 6.283, 16)]; m.loft(ring, [.0018] * 16, (.03, .02, .015), 1, A(0, 0, 1), 5, 1); m.ball(up(0, .062, .306), .008, (.02, .012, .012), 2, n=6)
    return dict(hip=hip, up=up, B=B, wr=[None, None], H=H)


def jar(m, c, R=np.eye(3), s=1.):
    prof = [(0, .012), (.01, .055), (.05, .088), (.11, .104), (.165, .092), (.205, .055), (.222, .040), (.250, .046), (.256, .044), (.250, .034), (.215, .028)]; th = np.arange(28) / 28 * 6.2832; V = np.concatenate([np.stack([np.cos(th) * r, np.sin(th) * r, np.full(28, h)], 1) for h, r in prof]) * s
    m.add(np.asarray(c) + V @ R.T, [(k * 28 + j, k * 28 + (j + 1) % 28, (k + 1) * 28 + (j + 1) % 28, (k + 1) * 28 + j) for k in range(len(prof) - 1) for j in range(28)], (.33, .165, .095), 1); hd = [A(.098, 0, .15), A(.135, 0, .185), A(.115, 0, .225), A(.045, 0, .228)]; m.loft([np.asarray(c) + R @ (q * s) for q in hd], [.011 * s] * 4, (.33, .165, .095), 1, R[:, 1], 8, 4)


def rod(m, a, b, r=.014, col=(.17, .11, .065)): a, b = np.asarray(a, float), np.asarray(b, float); m.loft([a, (a * 2 + b) / 3 + A(.006, 0, 0), (a + b * 2) / 3 - A(.005, .004, 0), b], [r, r * 1.1, r, r * .9], col, 1, (.3, .9, .1) if abs(unit(b - a)[1]) < .9 else (1, 0, 0), 8, 3)      # a staff, spear shaft or stick
def bowl(m, c, r=.085, col=(.36, .19, .11), full=None): th = np.arange(24) / 24 * 6.2832; pr = [(.35, 0), (.8, .25), (1, .6), (.93, .6), (.7, .3), (0.01, .12)]; V = np.concatenate([np.stack([np.cos(th) * q * r, np.sin(th) * q * r, np.full(24, h * r)], 1) for q, h in pr]); m.add(np.asarray(c) + V, [(k * 24 + j, k * 24 + (j + 1) % 24, (k + 1) * 24 + (j + 1) % 24, (k + 1) * 24 + j) for k in range(5) for j in range(24)], col, 1); full and m.ball(np.asarray(c) + A(0, 0, r * .42), A(.86, .86, .12) * r, full, 1)
def loaf(m, c, r=.085, half=0): m.ball(c, A(r, r * (.5 if half else 1), r * .28), (.46, .30, .15), 1)
def rope(m, P, r=.011): m.loft(P, [r] * len(P), (.12, .085, .05), 1, (.3, .5, .8), 8, 4)


def materials():
    out = []
    for name, rough, sss, bump, spec in (("skin", .55, .12, .0, .35), ("cloth", .95, 0, .5, .1), ("eye", .15, 0, 0, .5)):
        m = bpy.data.materials.get("rehearsal " + name)
        if not m:
            m = bpy.data.materials.new("rehearsal " + name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; P = N["Principled BSDF"]; a = N.new("ShaderNodeVertexColor"); a.layer_name = "c"; L.new(a.outputs[0], P.inputs["Base Color"]); P.inputs["Roughness"].default_value = rough; P.inputs["Specular IOR Level"].default_value = spec
            if sss: P.inputs["Subsurface Weight"].default_value = sss; P.inputs["Subsurface Radius"].default_value = (.012, .005, .003); P.inputs["Subsurface Scale"].default_value = 1
            if bump: n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 170; b = N.new("ShaderNodeBump"); b.inputs["Strength"].default_value = bump; b.inputs["Distance"].default_value = .002; L.new(n.outputs[0], b.inputs["Height"]); L.new(b.outputs[0], P.inputs["Normal"])
        out.append(m)
    return out


def show(m, name="Rehearsal"):
    """Put this frame's people in the scene, replacing the last frame's."""
    o = bpy.data.objects.get(name); me = bpy.data.meshes.new(name); me.from_pydata(np.concatenate(m.V).tolist(), [], m.F); [me.materials.append(x) for x in materials()]; me.polygons.foreach_set("material_index", m.M)
    c = me.color_attributes.new("c", "FLOAT_COLOR", "POINT"); C = np.concatenate(m.C); c.data.foreach_set("color", np.concatenate([np.clip(C, 0, 1), np.ones((len(C), 1))], 1).ravel()); me.shade_smooth()
    if o: old = o.data; o.data = me; bpy.data.meshes.remove(old)
    else: o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    return o
