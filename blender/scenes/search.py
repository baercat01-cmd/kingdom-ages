"""The search for the donkeys, Episode 1 (1 Sam 9:3-5): Ephraim, the hollow in the rocks, the stream bed under Samuel's speech, Shalim, the hillside on Night 2, the empty enclosure in Benjamin. Set: blender/sets/search_hills_ep01.py. Run as stage.py says.
Positions are the set's sheet metres (x east, y SOUTH) from each place's own middle. What carries over: the servant has the bag until the stream bed, Saul after it; three loaves (one eaten the first noon, one that night, the last at Shalim); the servant's right sandal parts in Ephraim and his heel is raw by morning."""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moves as V, stage as S, people as P
from people import A, unit
X = 0.; W = lambda x, y, *h: (x + X, -y, *h); mix, ez = S.mix, S.ez; L = lambda s, w, *v: S.local(w, *v, s)
EPH, HOL, BED, SHA, HIL, BEN = 0, 500, 1000, 1500, 2000, 2500
if __name__ == "__main__": S.load("search_hills_ep01.blend", ground=("Ground_far",) + tuple(f"Ground_mid{i}" for i in range(6)) + tuple(f"Ground_{i}" for i in range(6)), scatter=((0, -2, 26), (500, 0, 9), (1000, 0, 18), (1500, -2, 22), (2000, -3, 18), (2500, -6, 18)))
p_ = lambda q: W(*q) if isinstance(q, tuple) else q
def act(m, s, who, at, face=None, look=None, **k): S.act(m, s, who, W(*at), face=p_(face) if face is not None else 0., look=p_(look), **k); who == "saul" and X >= SHA and V.scratch(m)      # the scratch stays
def set_(s, who, at, face): V.place(s, who, W(*at), p_(face) if isinstance(face, tuple) else S.toward(W(*at), s.before.get(face, W(0, 0))[:2]) if isinstance(face, str) else face)
def staffed(m, s, h, top=.42): V.staff(m, s, "servant", h, top=top)
pathx = lambda y: 1.3 * math.sin(y / 11.); road = lambda a, b, dx=0: [W(pathx(y) + dx, y) for y in np.linspace(a, b, 8)]


# ================================================================ the hills of Ephraim, Day 1
def servant(m, s, at, face=None, look=None, bagged=1, stick=1, **k):
    if "walk" not in k and stick: set_(s, "servant", at, face); h = L(s, "servant", .25, .27, 1.05); k.setdefault("right", (h, .85, None))
    act(m, s, "servant", at, face, look, **k); V.skin(m, s, "servant"); bagged and V.bag(m, s, "servant", full=.8 if bagged == 1 else bagged)
    if stick: staffed(m, s, h if "walk" not in k else L(s, "servant", .15, .06 + 0, .76))
def e1(m, s): act(m, s, "saul", (pathx(17), 17), (0, 0), (2, -40, 14), walk=dict(path=road(27.5, 14), v=1.25)); servant(m, s, (1, 19), (0, 0), (0, 0, 0), walk=dict(path=road(30, 17, .5), v=1.2))
def e2(m, s):                                        # noon in the shade of an olive: the servant divides the first loaf
    a, b = (-4.02, 6.15), (-4.62, 7.20); set_(s, "servant", b, a); set_(s, "saul", a, b); t = s.ease(.6, 1.1); g = s.ease(1.4, 2.3); e = s.ease(2.9, 3.4); c = L(s, "servant", 0, .36, .72); l, r = c + V._turn("servant", s, (-.03 - .06 * t, 0, 0)), c + V._turn("servant", s, (.03 + .06 * t, 0, 0)); to = (L(s, "saul", .04, .46, .76) + L(s, "servant", .04, .56, .72)) / 2; r2 = mix(r, to, g); mth = L(s, "saul", .04, .20, .98); r3 = mix(r2, mth, e)
    g_ = g * (1 - s.ease(2.6, 3.1)); act(m, s, "servant", b, a, "saul" if s.t > 1.3 else None, sit=.30, lean=16 * g_, nod=0 if s.t > 1.3 else 20, left=(l, .7, None), right=(mix(r2, L(s, "servant", .13, .30, .55), ez(s.t, 2.6, 3.1)), .7, None)); lw, rw = V.IK[0][1], V.IK[1][1]; act(m, s, "saul", a, b, "servant", sit=.31, lean=6 + 12 * g_, left=(L(s, "saul", -.16, .40, .50), .3, None), right=(mix(L(s, "saul", .18, .42, .52), r3, s.ease(1.6, 2.3)), .6, None), mouth=.25 * (s.t > 3.4) * max(0, math.sin(s.t * 6)))
    lw = lw + unit(l - L(s, "servant", 0, 0, l[2])) * .07; rw = mix(rw + unit(A(*W(*a), 0) - A(*W(*b), 0)) * .08, V.IK[1][1] + A(0, 0, .02) + unit(A(*W(*b), 0) - A(*W(*a), 0)) * .07, s.ease(2.25, 2.55)); V.loaf(m, lw + A(0, 0, .035), .115, .5, tilt=(0, .5, .85), turn=math.pi); V.loaf(m, rw + A(0, 0, .035), .115, .5, tilt=(0, .5, .85)); V.bag(m, s, "servant", .7)
def e3(m, s):                                        # the terrace farmer: the near track, then the far one
    q = s.ease(1.9, 2.7); f = (4.22, 1.9); set_(s, "terrace_farmer", f, (1.4, .2)); near, far = W(9.5, -13, 0), W(24, -300, 0); sh = L(s, "terrace_farmer", .17, 0, 1.38); d = unit(mix(unit(A(near[0], near[1], S.z(*near[:2])) - sh), unit(A(far[0], far[1], S.z(*W(0, -5)) + 45) - sh), q)); h = mix(L(s, "terrace_farmer", .2, .3, 1.02), sh + d * .50, s.ease(.2, .8))
    act(m, s, "terrace_farmer", f, (1.4, .2), ((9.5, -13, 0) if s.t < 2.2 else (24, -400, 60)) if (.5 < s.t < 1.5 or 2.1 < s.t < 3.2) else "saul", right=(h, .25, (d, A(0, 0, -1))), left=(A(*W(3.62, 2.35), S.z(*W(2.9, 2.35)) + .80), .2, (V._turn("terrace_farmer", s, (0, 1, 0)), A(0, 0, -1))), mouth=.4 * max(0, math.sin(s.t * 11) * math.sin(s.t * 2.7)))
    act(m, s, "saul", (1.35, .9), f, "terrace_farmer" if s.t < .8 or s.t > 3.6 else (9.5, -13, 0) if s.t < 2.2 else (24, -400, 60)); servant(m, s, (1.0, 2.5), f, "terrace_farmer" if s.t < 1. else (9.5, -13, 0))
def e4(m, s): act(m, s, "saul", (.15, -4.4), (4, -40), (24, -400, 60) if s.t < 2.6 else (-60, -30, 30)); servant(m, s, (9.5, -13), (17, -18), (12, -14.5, 0), walk=dict(path=[W(*q) for q in ((2.4, -7.4), (4, -9.5), (9.5, -13))], v=1.15))
def e5(m, s): act(m, s, "saul", (.15, -4.4), (3, -40), (24, -400, 60) if s.t < .5 else (-50, -40, 32) if s.t < 1.5 else (6, -10.5, 1.0)); act(m, s, "servant", (6.4, -11), "saul", "saul")
SAN = (4.2, -9.6)
def strap(m, s, side=1, gone=.5):                    # the thong between the toes has begun to part: one end stands loose
    f = L(s, "servant", side * .10, .10, .0); u = lambda *v: V._turn("servant", s, v); P.rope(m, [f + u(-.045, 0, .03), f + u(-.02, .02, .075), f + u(.02, .04 * gone, .085 + .02 * gone), f + u(.055, .07 * gone, .06 + .05 * gone)], .0045); P.rope(m, [f + u(.045, -.02, .02), f + u(.058, 0, .05), f + u(.075, .02, .045)], .0045)
def e6(m, s):
    lv = S.z(*W(*SAN)) + .02
    if s.t < 2.9: servant(m, s, SAN, (.15, -4.4), level=lv, look=None if .4 < s.t < 2.1 else "saul", nod=26 * s.ease(.3, .8) * (1 - s.ease(2., 2.5)), feet=[(-.105, 0, 0, 0), (.11, .10, .03 * s.ease(.8, 1.2) * (1 - s.ease(1.8, 2.1)), -14 * s.ease(.8, 1.2) * (1 - s.ease(1.8, 2.1)))])
    else: servant(m, s, (-1.2, -10.6), (-3, -20), (-1.5, -11, 0), walk=dict(path=[W(*SAN), W(1.6, -9.6), W(-1.2, -10.8)], t0=2.9, v=1.0))
    strap(m, s) if s.t < 2.9 else None; act(m, s, "saul", (-1.7, -12.6), (-3, -20), None if s.t > 1 else "servant", walk=dict(path=[W(-.7, -8.6), W(-1.6, -11.5), W(-2.6, -16), W(-3.4, -22)], v=1.15))
def e7(m, s): servant(m, s, SAN, (.15, -4.4), None, level=S.z(*W(*SAN)) + .02, nod=26, feet=[(-.105, 0, 0, 0), (.11, .10, .02 * s.ease(.3, .8), -10 * s.ease(.3, .8))]); strap(m, s, gone=.4 + .6 * s.ease(.4, .9))

# ================================================================ the hollow, Night 1
SA, SV = (-.62, -.98), (.55, -1.02)
def hollow(m, s, saul={}, sv={}, loaves=0, cloth=1):
    S.flame(m, s, *W(0, 0), .02, .42, 34, "hollow"); f = [(-.13, .36, 0, 8), (.15, .28, 0, 12)]; k = dict(sit=.10, lean=6, feet=f)
    set_(s, "servant", SV, (.05, .3)); set_(s, "saul", SA, (-.05, .3)); act(m, s, "saul", SA, (-.05, .3), **{**k, "look": (0, .1, .2), **saul}); act(m, s, "servant", SV, (.05, .3), **{**k, **(dict(sit=.07, feet=[(.10, .29, 0, 14), (-.105, .24, 0, 14)]) if cloth else {}), "look": (0, .1, .2), **sv}); lap = L(s, "servant", .0, .25, .275)
    if cloth: V.cloth(m, lap, .17, h=.012)
    for i in range(loaves): V.loaf(m, lap + A(.03 * i, .01, .035 + .028 * i), .12, turn=i)
    c = L(s, "servant", .34, -.05, .0); m.loft([c + A(0, 0, .22), c + A(0, 0, .16), c + A(0, 0, .06), c + A(0, 0, .01)], [(.05, .02), (.12, .06), (.15, .09), (.13, .08)], V.BAG, 1, (1, 0, 0), 18, 4); return lap
def lapof(s, w="servant"): set_(s, "servant", SV, (.05, .3)); set_(s, "saul", SA, (-.05, .3)); return L(s, "servant", .0, .25, .275)
def h1(m, s): c = lapof(s); o = s.ease(.5, 2.); u = lambda *v: V._turn("servant", s, v); hollow(m, s, dict(look=(.5, -.7, .3) if s.t > 1.2 else (0, 0, .2)), dict(look=None, nod=24, left=(c + u(-.07 - .13 * o, .02, .07 - .03 * o), .6, None), right=(c + u(.07 + .13 * o, .02, .07 - .03 * o), .6, None)), 2); o < .8 and m.ball(c + A(0, 0, .055), A(.15 * (1 - .3 * o), .14 * (1 - .3 * o), .055 * (1 - o)), V.CLOTH, 1)
def h2(m, s): c = lapof(s); r = s.ease(.1, .55) * (1 - s.ease(1.1, 1.8)); b = s.ease(.5, .9); u = V._turn("servant", s, (.10, -.06, .06)) * b; hollow(m, s, dict(look="servant" if s.t > .9 else tuple((.5, -.7, .3)), left=(mix(L(s, "saul", -.10, .34, .34), c + A(-.13, 0, .10), r), .3, None)), dict(look="saul", nod=-2, twist=-10 * b, left=(c + u + A(-.05, 0, .05), .6, None), right=(c + u + A(.10, 0, .05), .6, None))); [V.loaf(m, c + u + A(.02 * i, .01, .035 + .028 * i), .12, turn=i) for i in range(2)]
def h3(m, s):                                        # he tears one and holds out the larger piece; Saul looks at the two, gives it back, and takes the smaller
    c = lapof(s) + A(0, 0, .12); u = lambda *v: V._turn("servant", s, v); t = s.ease(.5, 1.); g = s.ease(1.2, 1.9); x = s.ease(3.0, 3.8); y = s.ease(3.8, 4.5); mid = (L(s, "saul", .10, .34, .52) + L(s, "servant", -.10, .34, .52)) / 2; big, small = c + u(-.03 - .06 * t, .03, 0), c + u(.03 + .06 * t, .03, 0); big1 = mix(big, mid + A(0, -.03, 0), g); sm1 = mix(small, mid + A(.10, -.10, -.03), ez(s.t, 2.6, 3.1)); sa = L(s, "saul", .06, .30, .46)
    big2 = mix(big1, c + u(-.06, .02, -.02), y); sm2 = mix(sm1, sa, y); rs = mix(L(s, "saul", .10, .34, .34), big1 + A(-.04, 0, 0), s.ease(1.4, 2.0)); rs = mix(rs, sm1 + A(-.04, 0, 0), x) if s.t < 3.8 else sm2
    hollow(m, s, dict(look=(.0, -.7, .5) if s.t < 4.1 else "servant", nod=4, right=(rs, .6, None)), dict(look="saul" if s.t > 1.1 else None, nod=18 if s.t <= 1.1 else 2, left=(big2 + A(.02, 0, -.02), .6, None), right=(sm1 + A(.03, 0, 0) if s.t < 3.8 else mix(sm1, L(s, "servant", .14, .30, .36), y), .6, None)), 1); V.loaf(m, big2 + A(0, 0, .03), .125, .60, (.1, .5, .8), 2.6); V.loaf(m, sm2 + A(0, 0, .03), .125, .40, (.1, .5, .8), .2)
def eatb(s, w, a=.5): h = mix(L(s, w, .08, .30, .36), L(s, w, .03, .17, .50 * P.spec(w)["H"]), s.ease(a, a + .4) * (1 - s.ease(a + .7, a + 1.2))); return h
def h4(m, s): lapof(s); b = eatb(s, "saul", .3); h = L(s, "servant", .06, .28, .40); hollow(m, s, dict(look="servant", right=(b, .6, None)), dict(look=(.1, 0, .05), nod=14, right=(h, .6, None), left=(L(s, "servant", -.08, .28, .38), .5, None)), 1); V.loaf(m, b + A(0, 0, .04), .125, .4, (.1, .5, .8)); V.loaf(m, h + A(0, 0, .04), .125, .5, (.1, .5, .8), 2.6)
def h5(m, s): lapof(s); b = L(s, "saul", .06, .30, .38); f = s.ease(.3, .8) * (1 - s.ease(1.9, 2.6)); hollow(m, s, dict(look="servant" if s.t < 1.6 else (0, 0, .1), right=(b, .6, None), mouth=.55 * f * (.6 + .4 * math.sin(s.t * 14)), brow=.35, nod=-6 * f, lean=6 + 2 * math.sin(s.t * 14) * f), dict(look=(.1, 0, .05), nod=14), 1); V.loaf(m, b + A(0, 0, .04), .125, .3, (.1, .5, .8))
def mend(m, s, saul={}, up=0):                        # foot drawn up, both hands at the strap
    lapof(s); ft = [(-.15, .36, 0, 8), (.06, .24, .0, 0)]; a = L(s, "servant", .02, .30, .12 + .01 * math.sin(s.t * 6)); b = L(s, "servant", .12, .31, .12 + .015 * math.sin(s.t * 6 + 2)); hollow(m, s, saul, dict(feet=ft, look=None if not up else "saul", nod=27 if not up else 6, lean=20, left=(a, .75, None), right=(b, .75, None)), cloth=0); P.rope(m, [a, (a + b) / 2 - A(0, 0, .03), b], .004)
def h6(m, s): mend(m, s, dict(look="servant" if s.t > 1.8 else (0, 0, .2)))
def h7(m, s): mend(m, s, dict(look="servant", brow=.5, nod=2))
def h8(m, s): mend(m, s, dict(look="servant"), up=s.t > s.said(0) + 2.6)
def h9(m, s): k = (4 - 3 * s.u, 9, 1.0); mend(m, s, dict(look=k if s.t > .5 else (0, 0, .2), nod=-4), 0); 
def h10(m, s):
    P.SPEC["saul"]["cloak"] = None                    # it is his blanket
    S.flame(m, s, *W(0, 0), .0, .30, 20, "hollow"); mv = V.lie(m, s, "saul", W(-1.35, -1.75), 180 - 8, cover=V.MANTLE, blink=max(0, 1 - abs((s.t % 2.9) - 1.4) / .1), hands=[(A(-.10, .155, 1.22), .3, (A(.9, .1, .3), A(0, -1, 0))), (A(.10, .15, 1.14), .3, (A(-.9, .1, .2), A(0, -1, 0)))]); V.lie(m, s, "servant", W(1.25, -1.35), 180 + 10, side=48, cover=(.30, .245, .17), blink=1., feet=[(-.05, .06, 0, 24), (.06, .16, 0, 18)])

# ================================================================ the stream bed, Day 2, under Samuel's words
KN, SB = (-.42, .75), (-.2, 2.7)
def kneel(m, s, look=(.1, -.2, 0), q=1.):
    set_(s, "servant", KN, (.15, -.4)); h = L(s, "servant", .17, .42, .05); act(m, s, "servant", KN, (.15, -.4), look, sit=.27, lean=22, feet=[(-.13, .33, 0, 0), (.12, -.26, .055, 52)], right=(mix(L(s, "servant", .16, .40, .30), h, q), .1, (V._turn("servant", s, (0, .6, -.8)), A(0, 0, -1))), left=(L(s, "servant", -.16, .32, .50), .3, None)); V.skin(m, s, "servant"); V.bag(m, s, "servant", .35)
def raw(m, s, r=.12, f=-.26): c = L(s, "servant", r, f, .055) + V._turn("servant", s, (0, -.057, .066)); m.ball(c, A(.013, .006, .012), (.24, .055, .04), 1, n=9)
def b1(m, s): kneel(m, s, (.15 - .1 * s.u, -.3 - 2.4 * s.u, 0), 1 - .6 * s.ease(1.8, 2.8)); raw(m, s); act(m, s, "saul", SB, (-.3, .4), (.1, -.3, 0) if s.t < 1.8 else (-.55, 1.1, .08), nod=3)
def b2(m, s): kneel(m, s, (.1, -1.2, 0)); raw(m, s); act(m, s, "saul", SB, (-.3, .4), (-.55, 1.1, .08))
def b3(m, s):                                        # the servant gets up and turns; Saul steps in and lifts the bag off him; the thorn beside him has his left forearm
    a, b = (-.30, .86), (-.14, 2.02); up, w = s.ease(0, .7), s.ease(0, .7); at = tuple(mix(SB, b, w)); h0, h1 = S.toward(W(*a), W(.15, -.4)), S.toward(W(*a), W(*b)); hd = h0 + ((h1 - h0 + 180) % 360 - 180) * s.ease(.15, 1.); set_(s, "servant", a, hd); set_(s, "saul", at, a); t = s.t - .6; q = S.ez(t, .1, .8); lift = S.ez(t, .8, 1.7); on = S.ez(t, 1.9, 2.8); lo = A(0, 0, -.48 * (1 - up)); st = L(s, "servant", .13, .06, 1.33) + lo; hip = L(s, "servant", .27, .04, .78) + lo; mine = L(s, "saul", .30, .10, 1.02)
    top = mix(mix(st, L(s, "saul", -.34, .30, 1.42), lift), L(s, "saul", .12, .04, 1.62), on); bg = mix(mix(hip, L(s, "saul", -.24, .32, .98), lift), mine, on); f = [tuple(mix(p, r, up)) for p, r in (((-.13, .33, 0, 0), (-.105, 0, 0, 0)), ((.12, -.26, .055, 52), (.105, .03, 0, 0)))]
    act(m, s, "servant", a, hd, "saul" if s.t > .8 else None, feet=f, lean=22 * (1 - up), right=(L(s, "servant", .24, .16, .80) + lo * .6, .2, None), nod=2, **({} if up > .99 else dict(sit=.27 + .455 * up))); V.skin(m, s, "servant")
    jerk = math.exp(-((t - 1.35) / .16) ** 2); act(m, s, "saul", at, a, (-1.0, 1.95, 1.1) if 1.25 < t < 1.9 else "servant", feet=S.steps(.69 * w, .5, .07, .06) if .02 < w < .98 else None, left=(mix(L(s, "saul", -.24, .15, .95), top + A(0, 0, -.03), q * (1 - on)) + V._turn("saul", s, (.07 * jerk, 0, .03 * jerk)), .7, None), right=(mix(L(s, "saul", .24, .12, .95), top + A(0, 0, -.12), S.ez(t, 1.6, 2.2)), .6, None), brow=-.5 * jerk); t > 1.35 and V.scratch(m)
    m.loft([bg + A(0, 0, .11), bg + A(0, 0, .06), bg - A(0, 0, .05), bg - A(0, 0, .15), bg - A(0, 0, .19)], [(.10, .02), (.12, .03), (.135, .045), (.13, .055), (.08, .025)], V.BAG, 1, (0, 1, 0), 18, 4); P.rope(m, [bg + A(0, .05, .10), (bg + top) / 2 + A(.04, .04, .06), top, (bg + top) / 2 + A(-.04, -.04, .06), bg + A(0, -.05, .10)], .009)

# ================================================================ Shalim, Day 2; the hillside, Night 2
AS, AV = (-.52, .12), (.42, .16)
def rockpair(m, s, saul={}, sv={}): k = dict(sit=.40, lean=5); set_(s, "saul", AS, (-.3, 5)); set_(s, "servant", AV, (.2, 5)); act(m, s, "saul", AS, (-.3, 5), **{**k, "look": (0, 8, .3), **saul}); act(m, s, "servant", AV, (.2, 5), **{**k, "sit": .36, "look": (0, 8, .3), **sv}); V.skin(m, s, "servant")
def seatbag(m, s, full=.3): c = L(s, "saul", -.31, .06, .45); m.loft([c + A(0, 0, .12), c + A(0, 0, .06), c - A(0, 0, .02), c - A(0, 0, .06)], [(.11, .03), (.125, .05), (.14, .06), (.12, .05)], V.BAG, 1, (0, 1, 0), 18, 4); P.rope(m, [c + A(0, 0, .11), L(s, "saul", -.10, .13, .92), L(s, "saul", .15, .05, 1.16), L(s, "saul", .02, -.14, .95), c + A(0, 0, .11)], .009); return c
def a1(m, s):                                        # the last curved loaf, broken; Saul gets his half
    set_(s, "saul", AS, (-.3, 5)); set_(s, "servant", AV, (.2, 5)); c = L(s, "servant", 0, .34, .72); u = lambda *v: V._turn("servant", s, v); t = s.ease(.7, 1.1); g = s.ease(1.5, 2.3); l, r = c + u(-.03 - .07 * t, 0, 0), c + u(.03 + .07 * t, 0, 0); to = (L(s, "saul", -.05, .40, .76) + L(s, "servant", -.12, .40, .72)) / 2; l2 = mix(l, to, g); l3 = mix(l2, L(s, "saul", .02, .30, .78), s.ease(2.3, 2.9)); V.cloth(m, L(s, "servant", 0, .28, .55), .17, h=.015)
    seatbag(m, s); rockpair(m, s, dict(look="servant" if 1.2 < s.t else (0, 9, .2), right=(mix(L(s, "saul", .17, .36, .54), l3 + V._turn("saul", s, (.05, 0, 0)), s.ease(1.6, 2.3)), .6, None)), dict(look="saul" if s.t > 1.4 else None, nod=0 if s.t > 1.4 else 20, left=(mix(l2, L(s, "servant", -.15, .34, .50), s.ease(2.4, 2.9)), .7, None), right=(r, .7, None))); V.loaf(m, l3 + A(0, 0, .04), .115, .5, (0, .5, .85), math.pi); V.loaf(m, r + A(0, 0, .04), .115, .5, (0, .5, .85))
def a2(m, s):                                        # the empty cloth, folded small, goes back into the bag on Saul's hip
    set_(s, "saul", AS, (-.3, 5)); set_(s, "servant", AV, (.2, 5)); f = s.ease(.2, 1.1); g = s.ease(1.3, 2.1); c = L(s, "servant", 0, .32, .58); b = seatbag(m, s) + A(0, 0, .12); q = mix(c, b, g); u = lambda *v: V._turn("servant", s, v); g < .95 and (V.cloth(m, q, .16 * (1 - .55 * f), h=.015 + .02 * f)); h = L(s, "saul", .06, .30, .80 + .10 * s.ease(.8, 1.3)); V.loaf(m, h + A(0, 0, .04), .115, .4, (0, .5, .85), math.pi)
    rockpair(m, s, dict(look=(-.05, .3, .5) if s.t > 1.2 else (0, 9, .2), right=(h, .6, None), mouth=.2 * max(0, math.sin(s.t * 6))), dict(look=None, nod=20, twist=-14 * g, right=(q + u(.09 * (1 - .6 * f) * (1 - g), 0, .02), .6, None), left=(mix(q, c, g) + u(-.09 * (1 - .6 * f), 0, .02), .6, None)))
NS, NV = (-.55, -.62), (.50, -.60)
def night(m, s, saul={}, sv={}): f = [(-.13, .40, 0, 8), (.15, .32, 0, 12)]; k = dict(sit=.10, lean=3, feet=f); set_(s, "servant", NV, (.4, 6)); set_(s, "saul", NS, (-.9, 60)); act(m, s, "saul", NS, (-.9, 60), **{**k, "look": (-8, 400, -20), **saul}); act(m, s, "servant", NV, (.4, 6), **{**k, "look": (0, 9, .2), **sv}); c = L(s, "saul", -.34, .02, .05); m.loft([c + A(0, 0, .16), c + A(0, 0, .11), c + A(0, 0, .04), c], [(.05, .02), (.12, .05), (.15, .08), (.13, .07)], V.BAG, 1, (0, 1, 0), 18, 4)
def n1(m, s):
    set_(s, "servant", NV, (.4, 6)); c = L(s, "servant", .02, .32, .50); sh = .018 * math.sin(s.t * 19) * (s.t < 1.4); e = s.ease(1.9, 2.5) * (1 - s.ease(3.0, 3.5)); p = L(s, "servant", .02, .31, .37); k = s.ease(1.4, 1.9); top = mix(c + A(0, 0, .12 + sh), L(s, "servant", -.16, .30, .32), k); pal = mix(p, L(s, "servant", .02, .16, .80), e); m.loft([top, top - A(0, 0, .09), top - A(0, 0, .19)], [(.03, .012), (.055, .02), (.09, .012)], V.CLOTH, 1, V._turn("servant", s, (1, 0, 0)), 16, 4)
    night(m, s, {}, dict(look=None, nod=18 * (1 - e), left=(top, .8, None), right=(pal, .15, (V._turn("servant", s, (-.6, .6, .1 + .6 * e)), A(0, 0, 1))), mouth=.3 * e)); [m.ball(pal + A(.01 * math.cos(i * 2.2), .01 * math.sin(i * 2.2), .02), .005, (.46, .32, .17), 1, n=5) for i in range(5) if .5 < s.t < 2.45]
def n2(m, s): night(m, s, dict(nod=-1, brow=.2), dict(look=(0, 3, .05), nod=8))

# ================================================================ Benjamin, first light, Day 3
FS = (2.35, 6.05)
def fold(m, s, look=None, **k):
    set_(s, "servant", FS, (1.4, 9.5)); a, b = L(s, "servant", .03, .36, .16 + .012 * math.sin(s.t * 5)), L(s, "servant", .14, .36, .17 + .012 * math.sin(s.t * 5 + 2)); act(m, s, "servant", FS, (1.4, 9.5), look, sit=.30, lean=30, nod=16 if look is None else 0, feet=[(-.14, .40, 0, 6), (.08, .33, 0, 0)], left=(a, .75, None), right=(b, .75, None)); P.rope(m, [a, (a + b) / 2 - A(0, 0, .04), b], .004); V.skin(m, s, "servant")
def f1(m, s): fold(m, s); q = s.ease(1.8, 2.7); act(m, s, "saul", (.12, 4.55), tuple(mix((-.4, 0), (-3, 8), q * .4)), (-1.2 + 2.4 * s.ease(.2, 1.5), 0, .1) if s.t < 2.1 else (-30, 60, 4), right=(A(*W(1.02, 4.62), S.z(*W(1.02, 4.62)) + 1.12), .2, None) if s.t < 1.9 else None); V.bag(m, s, "saul", 0., side=-1)
def f2(m, s): fold(m, s, "saul" if s.t > 1.7 else None); act(m, s, "saul", (.55, 5.6), "servant", "servant", nod=2); V.bag(m, s, "saul", 0., side=-1)


def Q(id, ox, light, cam, play, secs=0, say=(), **k):
    def p(m, s): global X; X = ox; P.SPEC["saul"]["cloak"] = V.MANTLE; play(m, s)
    def c(s): global X; X = ox; e, l, mm = cam(s) if callable(cam) else cam; return W(*e), W(*l), mm
    return dict(id=id, light=light, cam=c, play=p, secs=secs, say=list(say), **k)
NI = dict(exposure=1.8)
SHOTS = [
    Q("34-01", EPH, "morning", ((2.7, 33.5, 1.9), (-.2, 12, 1.5), 30), e1, 5), Q("34-02", EPH, "noon", ((-1.7, 8.7, 1.25), (-4.3, 6.7, .78), 38), e2, 4), Q("34-03", EPH, "noon", ((-1.2, 8.8, 1.65), (2.0, -4, 1.7), 30), e3, 4.4), Q("34-04", EPH, "late", ((-1.6, 1.2, 1.95), (3.2, -20, 3.4), 30), e4, 4.2),
    Q("34-05", EPH, "late", ((1.7, -7.0, 1.55), (.15, -4.4, 1.80), 55), e5, 0, [("saul", "We can reach the far one before dark.", .8)], wait=1.9), Q("34-06", EPH, "late", ((3.35, -8.75, .42), (4.05, -9.5, .10), 55), e7, 2.2), Q("34-07", EPH, "late", ((6.6, -6.7, 1.35), (1.6, -10.3, 1.0), 32), e6, 5),
    Q("35-01", HOL, "night", ((1.5, 3.2, 1.25), (-.02, -.8, .52), 36), h1, 3.4, **NI), Q("35-02", HOL, "night", ((.25, 1.25, .86), (-.03, -1.0, .62), 36), h2, 0, [("servant", "Your wife gave these to me.", .7)], **NI), Q("35-03", HOL, "night", ((.0, 1.15, .90), (-.04, -1.0, .60), 38), h3, 5, **NI),
    Q("35-04", HOL, "night", ((-.1, .75, .80), (.52, -1.0, .72), 55), h4, 0, [("servant", "She told me you would do that.", .5)], **NI), Q("35-05", HOL, "night", ((.52, .20, .90), (-.60, -.98, .84), 45), h5, 2.8, **NI), Q("35-06", HOL, "night", ((-.30, 1.15, .66), (.60, -.95, .56), 42), h6, 0, [("servant", "When we find them, / I shall ride one home.", .5)], wait=1.0, **NI),
    Q("35-07", HOL, "night", ((.52, .20, .90), (-.60, -.98, .84), 45), h7, 2, **NI), Q("35-08", HOL, "night", ((-.1, .75, .74), (.52, -1.0, .62), 50), h8, 0, [("servant", "Your father said to bring them back. / He did not say how.", .8)], **NI), Q("35-09", HOL, "night", ((2.1, 3.6, 1.5), (-.02, -.8, .6), 35), h9, 3.2, **NI), Q("35-10", HOL, "night", ((-1.95, .75, 1.55), (-.60, -1.40, .10), 28), h10, 4, **dict(exposure=1.9)),
    Q("36-01", BED, "morning", ((1.9, -2.3, 1.35), (-.45, 1.1, .72), 30), b1, 0, [("samuel", "…your finest young men, / and your donkeys,", .1)], wait=.4), Q("36-02", BED, "morning", ((.22, 1.95, .42), (-.44, 1.04, .13), 48), b2, 1.6), Q("36-03", BED, "morning", ((2.5, 1.30, 1.42), (-.25, 1.45, 1.08), 26), b3, 4.2, [("samuel", "and put them to work for himself.", .4)], wait=.3),
    Q("37-01", SHA, "noon", ((2.6, 4.6, 1.25), (-.1, 0, .72), 35), a1, 3.2), Q("37-02", SHA, "noon", ((.40, 2.4, 1.16), (-.05, .2, .82), 38), a2, 2.8), Q("38-01", HIL, "night", ((2.6, 2.0, .95), (-.05, -.6, .55), 36), n1, 3.8, **dict(exposure=3.1)), Q("38-02", HIL, "night", ((1.0, .95, .92), (-.55, -.62, .92), 48), n2, 3, **dict(exposure=3.1)),
    Q("41-01", BEN, "dawn", ((4.9, 10.2, 1.55), (.9, 4.4, .85), 32), f1, 4, sun=85, exposure=.95), Q("41-02", BEN, "dawn", ((.2, 8.2, .85), (2.2, 6.1, .62), 42), f2, 2.8, sun=85, exposure=.95)]
for q in SHOTS: q["at"] = q.get("at") or {'34-01': 'The hills of Ephraim.', '35-01': 'The land of Shalisha. The same night.', '37-01': 'The land of Shalim.', '38-01': 'The servant shakes the last crumbs', '41-01': 'The land of Benjamin.'}.get(q["id"])      # where the silent openings belong in the script (episode.py)
if __name__ == "__main__": S.run("search", SHOTS)
