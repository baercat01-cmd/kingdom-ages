"""Saul's family at Gibeah, every Episode 1 scene in Kish's compound (script ep01-review-v8: dusk, the supper, the pen gate at night, dawn of Day 1, Night 2). Played on blender/sets/gibeah_kish_compound.blend; run as stage.py says.
Positions are the set sheet's plan coordinates (x right, y down the page, metres); W() turns them into the set's world, which is rotated 30 degrees to its real bearing."""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moves as V, stage as S, people as P
from people import A, unit
import bpy
S.load("gibeah_kish_compound.blend", hide=("SCALE_figures", "BLOCK_", "SCALE_", "Water_jar_door", "Water_jar_juglet", "Tannur_loaves"), ground=("Ground", "Ground_hill", "Ground_land"), scatter=())
_c, _s = math.cos(math.radians(30)), math.sin(math.radians(30)); W = lambda x, y, *h: (x * _c + y * _s, x * _s - y * _c, *h); CAM = lambda e, l, mm: (W(*e), W(*l), mm)
HINGE = bpy.data.objects["Pen_gate_hinge"]; OVEN, GATEK, GATES = (12.5, 18.0), (7.0, 16.85), (6.78, 17.43)
ez = S.ez; mix = S.mix; L = lambda s, w, *v: S.local(w, *v, s)
def swing(s, a=-14, amp=0.): HINGE.rotation_euler.z = math.radians(a + amp * math.sin(s.t * 1.9) * math.exp(-s.t * .12))
def loaves(m, c, k=3):
    for i in range(k): V.loaf(m, A(*c) + A(.02 * math.sin(i * 3), .02 * math.cos(i * 2), .028 * i), .13, turn=i)
def lamp(m, s): P.bowl(m, A(*W(13.25, 16.05), .15), .06); S.flame(m, s, *W(13.25, 16.05), h=.17, size=.07, power=9, name="door lamp")
def oven(m, s, power=70, low=0): S.flame(m, s, *W(*OVEN), h=.60 - low, size=.42, power=power, name="oven", logs=False)


def kish(m, s, at=GATEK, face=(7.0, 13), look=(5.5, 12, .2), arm=None, **k):
    """Kish with his staff in his right hand; arm = where his left hand goes."""
    V.place(s, "kish", W(*at), W(*face)); h = L(s, "kish", .27, .30, 1.10); S.act(m, s, "kish", W(*at), face=W(*face), look=look if isinstance(look, (str, int, float)) or look is None else W(*look), right=(h, .85, (V._turn("kish", s, (-.4, .9, .1)), V._turn("kish", s, (-.8, -.4, 0)))), left=arm, **k); V.staff(m, s, "kish", h, top=.40)


def saul(m, s, at, face, look=None, **k): S.act(m, s, "saul", W(*at), face=W(*face) if not isinstance(face, (str, int, float)) else face, look=W(*look) if isinstance(look, tuple) else look, **k)
def path(*q): return [W(*p) for p in q]


# ================================================================ dusk: the empty pen
CR = (6.45, 14.05)                                   # where he crouches by the prints
def crouch(m, s, look, nod=0., point=0.):
    hd = S.toward(W(*CR), W(7.0, 16.2)); V.place(s, "saul", W(*CR), hd); d = mix(L(s, "saul", .16, .46, .06), L(s, "saul", .20, .62, .10), point)
    S.act(m, s, "saul", W(*CR), face=hd, look=look if isinstance(look, str) else W(*look), sit=.24, lean=20, nod=nod, feet=[(-.16, .30, 0, 0), (.17, -.02, .035, 34)], right=(d, .12, (V._turn("saul", s, (0, .75, -.65)), A(0, 0, -1))), left=(L(s, "saul", -.20, .36, .52), .3, None))
def s1(m, s): swing(s, -14, 9); kish(m, s); saul(m, s, (14, 12.5), (14, 16))
def s2(m, s): swing(s, -16, 15); kish(m, s)
def s3(m, s): swing(s, -14, 4); q = s.ease(s.said(0) - .3, s.said(0) + .1); kish(m, s, look=(6.2, 13.2, .3), yaw=9 * q, nod=-9 * q, brow=-.5)
def s4(m, s):
    fc = tuple(mix((14, 22), (11, 19), s.ease(2.9, 3.8)))
    y = 14.55 + 2.75 * s.ease(.2, 3.0) if s.t < 3 else 17.3; b = ez(y, 14.5, 14.8) * (1 - ez(y, 16.15, 17.0)); walk = y - 14.55
    lv = .15 * ez(y, 15.05, 15.2) * (1 - ez(y, 16.1, 16.3)); V.place(s, "saul", W(14, y), W(*fc), lv); j = V.S.local("saul", -.42, .32, 1.30 - .10 * b, s)
    S.act(m, s, "saul", W(14, y), face=W(*fc), look="kish" if s.t > 2.9 else None, level=lv, lean=49 * b + 3, nod=-24 * b, feet=S.steps(walk, .66, .09, .08) if .02 < walk < 2.72 else None, mouth=.16 * max(0, math.sin(s.t * 6.5)), right=(L(s, "saul", .20, .34 + .1 * b, 1.18 - .3 * b), .7, None)); V.loaf(m, L(s, "saul", .18, .44 + .1 * b, 1.20 - .3 * b), .09, .5); kish(m, s)
def s5(m, s):
    p = s.ease(3.6, 4.2); V.place(s, "kish", W(*GATEK), W(7, 13)); a = mix(L(s, "kish", -.20, .10, .85), L(s, "kish", -.22, .56, 1.24), p); swing(s)
    kish(m, s, look=(5.8, 13, .2) if s.t < 2.6 or p > .3 else "saul", arm=(a, .5 * (1 - p) + .15, (V._turn("kish", s, (-.1, 1, -.15)), A(0, 0, -1)) if p > .3 else None)); saul(m, s, GATES, (7.0, 13), look="kish" if s.t < 3.8 else (5.8, 13, .2), walk=dict(path=path((12.2, 18.9), (9.6, 18.2), GATES), v=1.25), nod=6 if s.t > 2.8 else 0)
def s6(m, s):                                        # over the hurdle, one long leg at a time, a hand on the post
    swing(s, -3); u = s.u; kish(m, s, at=(7.95, 17.0), look="saul"); y0, y1 = 16.05, 14.55; y = y0 + (y1 - y0) * ez(u, .22, .80); x = 7.0; hd = S.toward(W(7, 16), W(7, 13)); F = []
    for sx, a, b in ((-.11, .55, .90), (.11, .10, .52)):
        q = ez(u, a, b); fy = y0 + (y1 - y0) * q; F.append((sx, -(fy - y), .93 * math.sin(math.pi * min(1, max(0, (u - a) / (b - a)))) ** .75, -8 * math.sin(math.pi * q)))
    V.place(s, "saul", W(x, y), hd); S.act(m, s, "saul", W(x, y), face=hd, look=W(6.2, 13.4, 0), feet=F, bob=.05 * math.sin(math.pi * u) - .02, lean=10 * math.sin(math.pi * u), right=(A(*W(7.68, 15.68), 1.56), .5, (V._turn("saul", s, (0, .9, -.3)), A(0, 0, -1))) if .05 < u < .82 else None)
def s7(m, s): swing(s); q = s.ease(1.2, 3.0); crouch(m, s, mix((5.9, 14.7, 0), (7.6, 18.2, 0), q).tolist() if 0 else tuple(mix((6.2, 14.7, 0), (7.6, 18.6, 0), q)), nod=4, point=s.ease(.3, 1.0) * (1 - q)); kish(m, s, at=(7.55, 16.95), face=(6.8, 14), look="saul")
def s8(m, s): swing(s); crouch(m, s, (6.95, 15.9, .1) if s.t < 2.4 else "kish"); kish(m, s, at=(7.55, 16.95), face=(6.8, 14), look="saul")
def s9(m, s): swing(s); crouch(m, s, "kish"); kish(m, s, at=(7.55, 16.95), face=(6.8, 14), look="saul", brow=-.6)
def s10(m, s): swing(s); q = s.ease(.1, .7); crouch(m, s, "kish" if q > .5 else (6.7, 15.0, 0), nod=2); kish(m, s, at=(7.55, 16.95), face=(6.8, 14), look="saul")
def s11(m, s): swing(s); crouch(m, s, "kish"); kish(m, s, at=(7.55, 16.95), face=(6.8, 14), look="saul" if s.t < 2.4 else (4, 12, .3), brow=-.5)
def s12(m, s): swing(s); q = s.ease(1.4, 2.2); saul(m, s, (6.6, 14.4), (7.4, 17) if q < .1 else tuple(mix((7.4, 17), (-9, 17.5), q)), look="kish" if q < .5 else (-60, 26, 1), nod=3 * (1 - q)); kish(m, s, at=(7.55, 16.95), face=(6.8, 14), look="saul" if s.t < 2.6 else (0, 15, .8))

# ================================================================ night: supper round the oven
SEAT = dict(ahinoam=(13.85, 18.75), saul=(14.25, 19.95), kish=(13.15, 21.0), jonathan=(11.95, 21.0), malchishua=(11.2, 20.25), abinadab=(11.05, 19.55), ishbosheth=(11.3, 18.85), servant=(15.35, 20.95)); MID = (12.7, 19.75)
def down(m, s, who, face=MID, look=MID + (.1,), sit=.07, at=None, **k):
    H = P.spec(who)["H"]; k.setdefault("feet", [(.10 * H / 1.7, .30 * H / 1.7, 0, 14), (-.11 * H / 1.7, .25 * H / 1.7, 0, 14)]); S.act(m, s, who, W(*(at or SEAT[who])), face=W(*face), look=look if isinstance(look, str) or look is None else W(*look), sit=sit, lean=k.pop("lean", 7), **k)
def mouthful(s, who, a, b, side=1):                  # a hand with bread: from the lap up to the mouth and back
    H = P.spec(who)["H"]; q = s.ease(a, a + .5) * (1 - s.ease(b, b + .6)); return mix(L(s, who, side * .10, .30 * H / 1.7, .15 * H + .12), L(s, who, side * .055, .235 * H / 1.7, .425 * H + .02), q)
def eat(m, s, who, a=.4, b=1.2, side=1, bread=1, **k):
    V.place(s, who, W(*SEAT[who]), W(*MID)); h = mouthful(s, who, a, b, side); near = s.ease(b, b + .4) * (1 - s.ease(b + 2.2, b + 2.8)); up = s.ease(a, a + .5) * (1 - s.ease(b, b + .6)); k["right" if side > 0 else "left"] = (h, .7, (V._turn(who, s, (-side * .25, -.15 * up + .5 * (1 - up), .9 * up + .2)), V._turn(who, s, (-side * .5, -.8, 0)))); k.setdefault("mouth", .20 * near * max(0, math.sin(s.t * 6.3)) if not s.on(who) else .5 + .4 * math.sin(s.t * 15)); down(m, s, who, **k); bread and V.loaf(m, h + V._turn(who, s, (-side * .02, .05 - .06 * up, .05 + .05 * up)), .05, .5)
def board(m, s, merab=1, lit=1):                      # what is on the ground between them
    V.mat(m, W(11.5, 21.4), W(11.0, 18.5), .95); V.mat(m, W(14.1, 21.2), W(13.9, 18.4), .95, (.38, .30, .17)); V.mat(m, W(12.0, 21.3), W(13.5, 21.3), .8); V.cloth(m, A(*W(12.55, 19.9), .012), .42, (.42, .35, .25), .012); P.bowl(m, A(*W(12.75, 20.05), .03), .17, full=(.17, .10, .045)); loaves(m, W(12.35, 19.65, .05), 3); P.bowl(m, A(*W(12.95, 19.55), .02), .10, full=(.10, .12, .04)); P.jar(m, A(*W(14.65, 19.15), .0), s=.9)
    if lit: oven(m, s); lamp(m, s); m.ball(A(*W(12.62, 20.38), .05), A(.16, .13, .11), (.34, .30, .24), 1, n=9); P.bowl(m, A(*W(12.62, 20.38), .155), .06); S.flame(m, s, *W(12.62, 20.38), h=.19, size=.09, power=19, name="meal lamp")
    if merab: V.lie(m, s, "merab", W(13.45, 18.95), S.toward(W(13.45, 18.95), W(14.45, 18.5)), side=24, level=.17, cover=(.33, .24, .16)); 
def aloud(s, who, a, b): return .55 * s.ease(a, a + .25) * (1 - s.ease(b, b + .5)) * (.6 + .4 * math.sin(s.t * 13 + len(who)))     # laughing
def family(m, s, skip=(), laugh=None, look={}, merab=1, **over):
    board(m, s, merab); lk = lambda w, d: look.get(w, d)
    for w, d, a in (("malchishua", (12.35, 19.65, .1), .3), ("abinadab", (12.35, 19.65, .1), 1.0), ("ishbosheth", "abinadab", .7), ("servant", (15.0, 20.3, 0), 0.)):
        if w in skip: continue
        if w == "servant": eat(m, s, w, *((.1, .5) if s.t < 1.5 else (1.8, 2.2) if s.t < 3.1 else (3.4, 3.8)), look=lk(w, d), nod=8, lean=14)
        elif w == "ishbosheth": eat(m, s, w, 1.0, 1.8, look=lk(w, d), mouth=aloud(s, w, *laugh) if laugh else 0)
        else:                                          # two brothers and one loaf
            V.place(s, w, W(*SEAT[w]), W(*MID)); g = A(*W(11.62 + .05 * math.sin(s.t * 3), 19.92 + .05 * math.sin(s.t * 4)), .40); r = dict(right=(g + A(*W(0, -.07), 0), .6, None)) if w == "abinadab" else dict(left=(g + A(*W(0, .09), 0), .6, None)); down(m, s, w, look=lk(w, d), lean=20, twist=(9 if w == "abinadab" else -9) * math.sin(s.t * 2.6), mouth=aloud(s, w, *laugh) if laugh else 0, **r)
    "malchishua" in skip or V.loaf(m, A(*W(11.67 + .05 * math.sin(s.t * 3), 19.93 + .05 * math.sin(s.t * 4)), .44), .12, tilt=(.5, .2, .8))
    if "jonathan" not in skip:                        # turning a bowstring between his fingers
        V.place(s, "jonathan", W(*SEAT["jonathan"]), W(*MID)); a, b = L(s, "jonathan", -.09, .34, .42), L(s, "jonathan", .10, .34, .44 + .01 * math.sin(s.t * 5)); down(m, s, "jonathan", look=lk("jonathan", tuple(MID) + (.3,)), left=(a, .8, None), right=(b, .8, None), mouth=aloud(s, "j", *laugh) if laugh else None or (0. if not s.on("jonathan") else .5 + .4 * math.sin(s.t * 16)), **over.get("jonathan", {})); c = (a + b) / 2; P.rope(m, [a + A(0, 0, .03), a - A(0, 0, .10), c - A(0, 0, .22 + .02 * math.sin(s.t * 3)), b - A(0, 0, .10), b + A(0, 0, .03)], .0022)
    if "ahinoam" not in skip: V.place(s, "ahinoam", W(*SEAT["ahinoam"]), W(*MID)); down(m, s, "ahinoam", look=lk("ahinoam", "merab"), lean=2, left=(L(s, "ahinoam", -.10, .36, .30), .15, (V._turn("ahinoam", s, (.6, .7, -.2)), A(0, 0, -1))), **{"mouth": aloud(s, "a", *laugh) * .5, **over.get("ahinoam", {})} if laugh else over.get("ahinoam", {}))
    if "saul" not in skip: eat(m, s, "saul", *over.get("saul_eats", (.8, 1.5)), look=lk("saul", tuple(MID) + (.4,)), **({"mouth": aloud(s, "s", *laugh)} if laugh else {}), **over.get("saul", {}))
def n1(m, s):
    q = s.ease(.5, 3.4); family(m, s, skip=("ahinoam",), laugh=(.1, 2.2), merab=0, look=dict(saul="ahinoam")); V.lie(m, s, "merab", W(13.45, 18.95), S.toward(W(13.45, 18.95), W(14.45, 18.5)), side=24, level=.17 + .53 * (1 - q), cover=(.33, .24, .16)); down(m, s, "kish"); V.place(s, "ahinoam", W(13.95, 18.55), W(*MID)); H = 1.65
    S.act(m, s, "ahinoam", W(13.95, 18.55), face=W(*MID), look="merab", sit=.60 - .53 * q, lean=24 * math.sin(math.pi * min(1, q * .9 + .1)) + 3, feet=[tuple(mix((-.12, .16, 0, 0), (.10, .30, 0, 14), ez(q, .55, 1))), tuple(mix((.14, .20, 0, 0), (-.11, .25, 0, 14), ez(q, .55, 1)))], left=(L(s, "ahinoam", -.05, .30, .72 - .42 * q), .1, None), right=(A(*W(14.35, 18.35), .10 + .52 * (1 - q)), .1, None))
def n2(m, s): family(m, s, skip=("saul", "ahinoam", "servant"), laugh=(0, 1.6), look=dict(jonathan="abinadab" if s.t > 1.8 else (12.0, 20.5, .4))); down(m, s, "kish", look="abinadab")
def n3(m, s):
    family(m, s, skip=("malchishua", "abinadab", "ishbosheth"), look=dict(saul="kish" if s.t > 2 else (12.7, 19.7, .1), ahinoam="kish" if s.t > 3 else "merab")); up = s.ease(2.3, 3.4)
    if s.t < 3.35: V.place(s, "kish", W(*SEAT["kish"]), W(*mix(MID, (8, 18.6), up))); eat(m, s, "kish", .3, .9, look=tuple(MID) + (.1,) if s.t < 1.6 else (7.0, 16.0, 1.0), bread=s.t < 1.3) if up < .02 else S.act(m, s, "kish", W(*SEAT["kish"]), face=W(*mix(MID, (8, 18.6), up)), look=W(7, 16, 1), sit=.07 + .55 * up, lean=30 * math.sin(math.pi * up * .8), feet=[(-.12, .16, 0, 0), (.13, .22, 0, 0)], right=(A(*W(13.55, 21.25), .05 + .6 * up), .1, None))
    else: S.act(m, s, "kish", W(*SEAT["kish"]), face=W(7, 16), look=W(7, 16, 1), walk=dict(path=path(SEAT["kish"], (10.0, 20.9), (7.4, 17.4)), t0=3.35, v=.9))
def n4(m, s): family(m, s, skip=("malchishua", "abinadab", "ishbosheth", "jonathan"), look=dict(ahinoam=(9.4, 19.4, 1.5), saul="ahinoam"), ahinoam=dict(brow=.5, yaw=-4)); S.act(m, s, "kish", W(9.2, 19.6), face=W(7, 16.8), look=W(7, 16, 1))
def n5(m, s): family(m, s, skip=("saul", "servant"), look=dict(ahinoam="kish", jonathan="kish", ishbosheth="kish", malchishua="kish")); q = s.ease(.2, 1.0); S.act(m, s, "kish", W(9.2, 19.6), face=W(*mix((7, 16.8), (9.6, 23), q * .8)), look="ahinoam" if q > .4 else W(7, 16, 1), brow=-.6 * q)
def n6(m, s): family(m, s, skip=("jonathan", "malchishua", "abinadab", "ishbosheth"), look=dict(ahinoam="kish", saul=(12.7, 19.9, .1)), saul_eats=(.2, 2.2), saul=dict(nod=12, mouth=.30 * max(0, math.sin(s.t * 12)) * s.ease(.4, .8), brow=.5, twist=2 * math.sin(s.t * 12))); S.act(m, s, "kish", W(9.2, 19.6), face=W(*MID), look="ahinoam")
def n7(m, s): swing(s); family(m, s, skip=("servant",), look=dict(saul="kish", ahinoam="kish", jonathan="kish")); kish(m, s, at=(7.1, 16.95), face=(8.6, 20.5), look="saul" if s.t < s.D - 1.5 else (3, 17.2, 1.0), brow=-.6)
def n8(m, s): family(m, s, skip=("servant", "ahinoam"), look=dict(jonathan="saul", malchishua="jonathan", abinadab="jonathan", ishbosheth="jonathan", saul="jonathan"), jonathan=dict(lean=16, brow=.6)); kish(m, s, look=(3, 17.2, 1))
def n9(m, s): family(m, s, skip=("jonathan", "malchishua", "abinadab", "ishbosheth"), look=dict(saul="jonathan", ahinoam="saul", servant="saul"), saul=dict(nod=-3)); down(m, s, "jonathan", look="saul"); kish(m, s, look=(3, 17.2, 1))
def n11(m, s): swing(s); family(m, s, look=dict(saul="kish", jonathan="saul" if s.t < 1.6 else (12, 20.4, .2), ahinoam="saul"), saul_eats=(9, 9), saul=dict(twist=6)); kish(m, s, face=(5.5, 13), look=(-9, 17, 1))

# ================================================================ night: the pen gate
HILLS = (-60, 24, 1.0)
def p1(m, s): swing(s); family(m, s, skip=("saul",)); kish(m, s, face=(1.0, 14.6), look=HILLS, mouth=.18 * max(0, math.sin(s.t * 7) * math.sin(s.t * 2.3)), nod=5); saul(m, s, GATES, (1.0, 15.3), look="kish" if s.t < 3.2 else HILLS, walk=dict(path=path((11.4, 20.0), (8.9, 18.7), GATES), v=1.1), lean=8 * s.ease(3.6, 4.5), twist=6 * s.ease(3.6, 4.5))
def beside(m, s, hand=1., talk=0, **k):
    swing(s); family(m, s, skip=("saul",)); kish(m, s, face=(1.0, 14.6), look=k.pop("klook", HILLS), nod=4, mouth=.16 * max(0, math.sin(s.t * 7) * math.sin(s.t * 2.3)) * (s.t < 1.4) * talk); V.place(s, "saul", W(*GATES), W(1.0, 15.3))      # side by side: Kish stands at his right hand, and the hand lies on the near shoulder
    sh = L(s, "kish", -.15, -.03, 1.46); a = mix(L(s, "saul", .24, .10, .92), sh, hand); S.act(m, s, "saul", W(*GATES), face=W(1.0, 15.3), look=k.pop("slook", "kish"), lean=10 * k.pop("bend", 1.), right=(a, .1, (V._turn("saul", s, (.75, .5, -.25)), A(0, 0, -1)) if hand > .6 else None), **k)
def p2(m, s): beside(m, s, s.ease(1.2, 2.0), 1)
def p3(m, s): b = 1 - s.ease(.6, 1.6); beside(m, s, 1 - .0 * b, 0, bend=.4 + .6 * b, slook="kish" if s.t < 1.4 else W(*HILLS))

# ================================================================ dawn, Day 1
SA, JO, AH, SV = (13.75, 20.05), (14.55, 18.55), (13.45, 17.35), (14.45, 17.95); JARP = (13.42, 19.52)
def servant(m, s, at, face, look=None, bagged=0, hands=1, **k):
    V.place(s, "servant", W(*at), W(*face) if isinstance(face, tuple) else face); h = L(s, "servant", .25, .27, 1.05); k.setdefault("right", (h, .85, None)); S.act(m, s, "servant", W(*at), face=W(*face), look=W(*look) if isinstance(look, tuple) else look, **k); V.skin(m, s, "servant"); V.staff(m, s, "servant", h if "right" not in k or 1 else k["right"][0], top=.42); bagged and V.bag(m, s, "servant")
def knot(m, s, who="servant"): m.ball(L(s, who, .075, .112, .850), A(.019, .017, .020), (.52, .45, .33), 1, n=8)
def fire(m, s, p=34): oven(m, s, p, .12)
def boys(m, s, look="saul", door=1):
    for w, x, y in (("malchishua", 13.78, 16.42 if door else 0), ("abinadab", 14.22, 16.52), ("ishbosheth", 14.02, 15.85)): S.act(m, s, w, W(x, y), face=W(14, 21), look=look, level=.15 if y < 16.1 else 0, twist=6 * math.sin(s.t + x * 9))
def merab(m, s, at, face, look="saul", **k): S.act(m, s, "merab", W(*at), face=W(*face) if isinstance(face, tuple) else face, look=look, **k)
def jon(m, s, at=JO, face="saul", look="saul", jar=0, **k):
    V.place(s, "jonathan", W(*at), W(*face) if isinstance(face, tuple) else S.toward(W(*at), s.before.get(face, W(*SA))[:2])); g = L(s, "jonathan", .26, .16, .82); S_ = dict(right=(g, .85, None))
    if jar: c = L(s, "jonathan", -.13, .27, .92); S_["left"] = (c + A(*V._turn("jonathan", s, (.02, .11, .02))), .25, (V._turn("jonathan", s, (.9, .2, .0)), V._turn("jonathan", s, (0, -1, 0)))); P.jar(m, c, P.Rz(-s.at["jonathan"][3] + 150), 1.15)
    S.act(m, s, "jonathan", W(*at), face=W(*face) if isinstance(face, tuple) else face, look=W(*look) if isinstance(look, tuple) else look, **{**S_, **k}); V.bow(m, g, up=V._turn("jonathan", s, (.12, .35, 1)), fwd=V._turn("jonathan", s, (0, 1, -.3)), L=1.32, strung=0)
def ahin(m, s, at=AH, face=OVEN, look=None, **k): S.act(m, s, "ahinoam", W(*at), face=W(*face) if isinstance(face, tuple) else face, look=W(*look) if isinstance(look, tuple) else look, **k)
def d1(m, s): swing(s); fire(m, s); kish(m, s, look=(4.6, 12, .2), lean=5)
def d2(m, s): swing(s); fire(m, s); kish(m, s, at=(7.2, 16.95), face=(9.0, 18.4), look="saul", brow=-.3, nod=-3 * s.ease(3, 3.5)); saul(m, s, (8.75, 18.0), "kish", look="kish", nod=3)
def d3(m, s):
    fire(m, s); servant(m, s, (11.3, 20.6), (9.0, 18.5), look="saul" if s.t < .9 or s.t > 2.9 else None, nod=22 * s.ease(.8, 1.2) * (1 - s.ease(2.7, 3.1)), left=(mix((*W(0, 0), 0), (0, 0, 0), 0) if 0 else None, .2, None) if 0 else None)
def d3b(m, s):
    fire(m, s); V.place(s, "servant", W(11.3, 20.6), W(9.0, 18.5)); q = s.ease(.7, 1.2) * (1 - s.ease(2.7, 3.2)); a = mix(L(s, "servant", -.22, .06, .74), L(s, "servant", -.045, .15, .865 + .006 * math.sin(s.t * 14)), q); servant(m, s, (11.3, 20.6), (9.0, 18.5), look="saul" if q < .3 else None, nod=20 * q, left=(a, .55, (V._turn("servant", s, (.85, .35, .0)), V._turn("servant", s, (.2, -1, 0))) if q > .5 else None)); knot(m, s); saul(m, s, (8.75, 18.0), (11.3, 20.6), look="servant"); kish(m, s, at=(7.2, 16.95), face=(9, 18.4), look="saul")
def d4(m, s):
    fire(m, s); y = 15.0 + 3.3 * s.ease(.1, 2.6); u = ez(y, 14.9, 15.1) * (1 - ez(y, 16.2, 16.8)); lv = .15 * ez(y, 15.05, 15.2) * (1 - ez(y, 16.1, 16.3)); w = y - 15.0; pos = (14.0 + .5 * ez(y, 16.6, 18.3), y); jon(m, s, pos, (14.6, 21.5), look="saul", level=lv, lean=20 * u, nod=-6 * u, feet=S.steps(w, .62, .09, .075) if .02 < w < 3.25 else None)
    saul(m, s, SA, "jonathan", look="jonathan"); ahin(m, s, look=None, nod=14)
    if s.t > 1.5: boys(m, s, "jonathan")
def talk(m, s, who):
    fire(m, s); boys(m, s, "saul" if who == "saul" else "jonathan"); saul(m, s, SA, "jonathan", look="jonathan", nod=4, lean=3); jon(m, s, nod=-3, brow=.3); ahin(m, s, look="saul" if s.t > .8 else None, nod=10 if s.t <= .8 else 0); P.jar(m, A(*W(*JARP), 0), P.Rz(40), 1.15)
def d5(m, s): talk(m, s, "saul")
def d6(m, s): talk(m, s, "jonathan")
def d8(m, s):                                        # the jar goes into Jonathan's free arm; the bow stays in the other hand
    fire(m, s); boys(m, s); dn = s.ease(.1, .8) * (1 - s.ease(1.0, 1.8)); tr = s.ease(1.5, 2.5); got = s.t > 2.75; at = (13.98, 19.40); hd = S.toward(W(*at), W(*mix(JARP, JO, s.ease(1.0, 1.9)))); V.place(s, "saul", W(*at), hd); V.place(s, "jonathan", W(*JO), W(*at)); a, b = A(*W(*JARP), .0), L(s, "jonathan", -.13, .27, .92); c = a if s.t < .9 else mix(a + A(0, 0, .95 * s.ease(.9, 1.8)), b, tr); sd = P.Rz(-hd) @ A(1, 0, 0)
    P.jar(m, c, P.Rz(-40), 1.15) if not got else None; h = c + A(0, 0, .19); fr = s.ease(2.8, 3.3); jon(m, s, face=at, look=W(*JARP, .8) and "saul" if s.t > 2.4 else (*JARP, .6), jar=got, nod=0 if s.t > 2.6 else 6, **({} if got else dict(left=(mix(L(s, "jonathan", -.22, .10, .85), b + A(0, 0, .12), s.ease(1.7, 2.5)), .2, None))))
    S.act(m, s, "saul", W(*at), face=hd, look="jonathan" if s.t > 1.7 else W(*JARP, .3), lean=52 * dn + 8 * tr * (1 - fr), bob=-.17 * dn, left=(mix(h - sd * .13, L(s, "saul", -.26, .08, .92), fr), .15, (A(*(sd * .3)) + A(0, 0, -.6) + V._turn("saul", s, (0, .6, 0)), sd) if fr < .5 else None), right=(mix(h + sd * .13, L(s, "saul", .26, .08, .92), fr), .15, (A(*(-sd * .3)) + A(0, 0, -.6) + V._turn("saul", s, (0, .6, 0)), -sd) if fr < .5 else None))
def d9(m, s):                                        # a loaf off the inner wall, three into the cloth, the cloth into her own bag, the bag to the servant
    fire(m, s); lv = s.ease(.1, .8) * (1 - s.ease(1.3, 2.0)); o = A(*W(12.62, 17.92), .74); tn = s.ease(3.0, 3.7); face = tuple(mix(OVEN, SV, tn)); V.place(s, "ahinoam", W(*AH), W(*face)); lap = L(s, "ahinoam", .0, .36, .92); hh = mix(lap + A(0, 0, .10), o, lv); give = s.ease(3.6, 4.5); gb = L(s, "ahinoam", .02, .50, .98); fold = s.ease(1.9, 2.8)
    if s.t < 2.9:
        V.cloth(m, lap - A(0, 0, .02), .19 * (1 - .35 * fold), h=.02 + .05 * fold); loaves(m, lap + A(0, 0, .01), 2 if s.t < 1.9 else 3); s.t > .75 and s.t < 1.95 and V.loaf(m, hh + A(0, 0, -.02), .13, tilt=(.2, .1, .9)); fold > .5 and m.ball(lap + A(0, 0, .065), A(.13, .11, .065), V.CLOTH, 1)
        ahin(m, s, face=face, look=(*OVEN, .8) if s.t < 1.4 else None, nod=18 if s.t >= 1.4 else 6, lean=20 * lv, left=(lap + A(0, 0, -.03), .1, (V._turn("ahinoam", s, (.7, .6, 0)), A(0, 0, 1))), right=(hh, .5, None)); servant(m, s, SV, "ahinoam" and AH, look="ahinoam")
    else:
        c = mix(L(s, "ahinoam", .02, .34, .95), gb, give); f = V._turn("ahinoam", s, (0, 1, 0)); m.loft([c + A(0, 0, .12), c + A(0, 0, .06), c - A(0, 0, .06), c - A(0, 0, .16), c - A(0, 0, .20)], [(.09, .02), (.125, .06), (.14, .09), (.13, .09), (.08, .04)], V.BAG, 1, V._turn("ahinoam", s, (1, 0, 0)), 18, 4); m.ball(c + V._turn("ahinoam", s, (.105, .0, 0)) - A(0, 0, .155), A(.028, .04, .026), (.10, .068, .045), 1, n=8)      # the darned corner
        ahin(m, s, face=SV, look="servant", left=(c + V._turn("ahinoam", s, (-.12, 0, 0)) + A(0, 0, .08), .7, None), right=(mix(c + A(0, 0, .36 - .28 * s.ease(2.95, 3.4)), c + V._turn("ahinoam", s, (.12, 0, 0)) + A(0, 0, .08), s.ease(3.4, 3.6)), .7, None)); s.t < 3.42 and m.ball(c + A(0, 0, .28 - .28 * s.ease(2.95, 3.4)), A(.10, .06, .075), V.CLOTH, 1); V.place(s, "servant", W(*SV), W(*AH)); servant(m, s, SV, AH, look="ahinoam", left=(mix(L(s, "servant", -.24, .1, .8), c + A(0, 0, .13), s.ease(3.8, 4.5)), .5, None))
    saul(m, s, (12.9, 20.5), AH, look="ahinoam")
def given(m, s, **k): V.place(s, "ahinoam", W(*AH), W(*SV)); servant(m, s, SV, AH, look="ahinoam", **{"bagged": 1, **k})
def d10(m, s):                                       # she puts the strap over his head herself; later her hand goes back to the bag
    fire(m, s); given(m, s, bagged=0); on = s.ease(.35, 1.35); t = L(s, "servant", -.20, .44, 1.36); V.bag(m, s, "servant", .8, frm=(L(s, "servant", -.02, .42, .86), t), q=on); q = s.ease(3.4, 3.8) * (1 - s.ease(4.8, 5.3)); w = 1 - s.ease(1.45, 2.0); a = mix(mix(L(s, "ahinoam", .05, .24, .98), mix(t, L(s, "servant", -.15, .10, 1.42), on) + A(0, 0, .30 * math.sin(math.pi * on)), w), L(s, "servant", .20, .16, .86), q); ahin(m, s, face=SV, look="servant", nod=10 * q, right=(a, .5, None), left=(L(s, "ahinoam", -.02, .24, .92), .1, None), brow=.4); saul(m, s, (12.6, 19.9), AH, look="ahinoam", brow=.3)
def d11(m, s):                                       # Merab: a fistful of tunic, up over his head, a shriek, and back to her mother
    fire(m, s); at = (14.0, 19.6); t = s.t; up = s.ease(1.6, 2.3) * (1 - s.ease(3.3, 3.9)); grab = s.ease(.9, 1.3); give = s.ease(3.6, 4.3); face = tuple(mix((13.3, 18.5), (13.2, 18.3), give)); hd = S.toward(W(*at), W(*face)); V.place(s, "saul", W(*at), hd); scoop = s.ease(1.1, 1.7); dn = s.ease(.7, 1.1) * (1 - s.ease(1.3, 1.9))
    lv = mix(0, .72, scoop) + .86 * up - .10 * give; fwd = mix(.30, .42, scoop) - .20 * up + .12 * give; c = L(s, "saul", .02, fwd, 0); V.place(s, "merab", c[:2], hd + 180, lv); back = hd + 180; sd = P.Rz(-hd) @ A(1, 0, 0); hz = A(c[0], c[1], lv + .55)
    hang = [(-.07, .05 + .03 * math.sin(t * 9), -.02, 24), (.07, -.03 + .04 * math.sin(t * 9 + 2), .03, 30)]; m_ = dict(feet=hang, mouth=.95 * s.ease(2.1, 2.4) * (1 - s.ease(3.4, 3.8)) + .1) if scoop > .1 else dict(left=(L(s, "saul", -.04, .13, .62), .8, None), right=(L(s, "saul", .06, .12, .60), .8, None)); arms = {} if scoop < .3 else dict(left=(hz + sd * (.26 + .10 * up) + A(0, 0, .10 + .22 * up), .1, None), right=(hz - sd * (.26 + .10 * up) + A(0, 0, .10 + .22 * up), .1, None))
    S.act(m, s, "merab", tuple(c[:2]), face=back, look="saul", level=lv, lean=14 * up, **m_, **arms); hold = grab * (t < 4.6); S.act(m, s, "saul", W(*at), face=hd, look="merab" if t > .6 else "ahinoam", lean=44 * dn - 5 * up, bob=-.22 * dn, mouth=.35 * up, brow=.4, left=(mix(L(s, "saul", -.26, .1, .92), hz - sd * .085, hold), .25, (sd * .5 + V._turn("saul", s, (0, .8, 0)), sd) if hold > .5 else None), right=(mix(L(s, "saul", .26, .1, .92), hz + sd * .085, hold), .25, (-sd * .5 + V._turn("saul", s, (0, .8, 0)), -sd) if hold > .5 else None))
    aw = (13.25, 18.62); V.place(s, "ahinoam", W(*aw), W(*at)); g = s.ease(3.5, 4.3); ahin(m, s, aw, at, look="merab", left=(mix(L(s, "ahinoam", -.12, .26, .95), hz + sd * .10 - A(0, 0, .12), g), .2, None), right=(mix(L(s, "ahinoam", .12, .26, .95), hz - sd * .10 - A(0, 0, .12), g), .2, None), mouth=.12 * up); servant(m, s, (15.5, 18.7), at, look="merab", bagged=1); jon(m, s, (15.3, 20.9), at, look="merab", jar=1)
def carried(m, s, at, face, look="saul"):             # Ahinoam with Merab on her hip
    V.place(s, "ahinoam", W(*at), W(*face)); c = L(s, "ahinoam", -.20, .10, 0); hd = s.at["ahinoam"][3]; S.act(m, s, "merab", tuple(c[:2]), face=hd + 55, look=look, level=.62, feet=[(-.13, .10, .05, 10), (.12, .06, .02, 10)]); ahin(m, s, at, face, look=look, lean=-4, twist=-6, left=(L(s, "ahinoam", -.22, .24, .92), .2, (V._turn("ahinoam", s, (.7, .5, 0)), V._turn("ahinoam", s, (0, -1, 0)))), right=(L(s, "ahinoam", .06, .26, .88), .1, None))
def d12(m, s): fire(m, s); saul(m, s, (14.3, 19.9), "ahinoam", look="ahinoam", nod=2); carried(m, s, (13.3, 18.4), (14.3, 19.9)); servant(m, s, (15.7, 21.6), (18.7, 26), look="saul" if s.t > 1 else (18.7, 26, 1), bagged=1)
OUT_ = [(15.4, 21.0), (18.2, 24.6), (18.75, 26.3), (17.6, 28.0), (8, 28.2)]
def d13(m, s):
    fire(m, s); k = dict(t0=-.9, v=1.25); saul(m, s, (8, 28.2), (0, 28), look="ahinoam" if .5 < s.t < 1.5 else None, walk=dict(path=path(*OUT_), **k)); w = dict(path=path((16.3, 20.9), (18.6, 24.4), (18.95, 26.3), (18.0, 28.2), (9, 28.4)), t0=-.1, v=1.2); S.act(m, s, "servant", W(9, 28.4), face=W(0, 28), walk=w, right=None); V.bag(m, s, "servant"); V.skin(m, s, "servant"); h = L(s, "servant", .24, .22, 1.0); P.rod(m, h - V._turn("servant", s, (0, .05, .95)), h + A(0, 0, .5), .014)
    carried(m, s, (13.75, 18.95), (18, 25)); jon(m, s, (15.35, 18.55), (18, 25.5), look="saul", jar=1); boys(m, s, "saul", 1)
def d14(m, s): fire(m, s); swing(s); kish(m, s, look=(4.6, 12, .2), lean=5)

# ================================================================ Night 2
def k1(m, s):                                        # Jonathan, a full jar in both arms, sets it down by his mother
    oven(m, s); lamp(m, s); end = (14.05, 18.65); wt = 2.0; w = dict(path=path((16.9, 20.6), end), v=1.75); d = s.ease(2.1, 3.1); arr = s.t > 2.0; S.act(m, s, "ahinoam", W(*AH), face=W(*OVEN), look="jonathan" if 1.2 < s.t < 3.6 else W(*OVEN, .8), right=(A(*W(12.95, 17.75), .98), .4, None))
    if not arr: pos, hd = S.along(w["path"], 1.75 * s.t); V.place(s, "jonathan", pos, hd)
    else: hd = S.toward(W(*end), W(13.5, 18.2)); V.place(s, "jonathan", W(*end), hd)
    c = mix(L(s, "jonathan", 0, .30, .86), A(*W(13.62, 18.32), .0), d); u = s.ease(3.2, 3.8); sd = V._turn("jonathan", s, (1, 0, 0)); P.jar(m, c, P.Rz(-60), 1.2); h = dict(left=(mix(c + A(0, 0, .16) - sd * .12, L(s, "jonathan", -.24, .08, .85), u), .2, (V._turn("jonathan", s, (.4, .7, -.3)), sd) if u < .5 else None), right=(mix(c + A(0, 0, .12) + sd * .12, L(s, "jonathan", .24, .08, .85), u), .2, (V._turn("jonathan", s, (-.4, .7, -.3)), -sd) if u < .5 else None))
    S.act(m, s, "jonathan", W(*end), face=hd, look="ahinoam" if s.t > 3.5 else None, nod=0 if s.t > 3.5 else 14, lean=(54 * d * (1 - u)) if arr else 5, bob=-.17 * d * (1 - u) if arr else 0, **(dict(walk=w) if not arr else {}), **h)
def k2(m, s):
    lamp(m, s); oven(m, s); P.jar(m, A(*W(13.62, 18.32), 0), P.Rz(-60), 1.2); q = s.ease(.6, 1.0) * (1 - s.ease(3.0, 3.8)); r = s.ease(3.6, 4.4); hd = S.toward(W(*AH), W(*mix(OVEN, (17.5, 25), q * .55))); V.place(s, "ahinoam", W(*AH), hd); o = A(*W(12.72, 17.88), .84 - .06 * r); ahin(m, s, face=tuple(mix(OVEN, (17.5, 25), q * .55)), look=(18.6, 27.5, 1.4) if q > .4 else (*OVEN, .75), brow=.7 * q, lean=5 + 13 * r, right=(o + A(0, 0, .10 * (1 - r)), .5, None), left=(L(s, "ahinoam", -.02, .24, .90), .1, None))
    V.loaf(m, o + A(0, 0, .02), .13, tilt=(math.sin(r * 2.6), .1, math.cos(r * 2.6)))
    S.act(m, s, "jonathan", W(15.3, 18.9), face=W(18.4, 26), look=W(18.6, 27.5, 1.3) if q > .3 else "ahinoam")


def Q(id, light, cam, play, secs=0, say=(), **k):
    def p(m, s): P.SPEC["saul"]["cloak"] = V.MANTLE if id.startswith("32b") else None; play(m, s)      # he puts his mantle on to leave
    return dict(id=id, light=light, cam=cam if callable(cam) else CAM(*cam), play=p, secs=secs, say=list(say), **k)


DK, NT, DN = dict(exposure=2.9), dict(exposure=2.1, sun=228), dict(sun=78, exposure=.95)
SHOTS = [  # ids: scene of the shot list, then the order
    Q("32-01", "dusk", ((2.6, 25.0, 1.75), (10.2, 15.6, 1.75), 24), s1, 5, **DK), Q("32-02", "dusk", ((6.55, 11.4, .85), (6.95, 16.2, .92), 34), s2, 4, **DK),
    Q("32-03", "dusk", ((6.0, 13.6, 1.42), (6.95, 16.85, 1.50), 48), s3, 0, [("kish", "Saul!", 1.2)], wait=1.6, **DK), Q("32-04", "dusk", ((14.5, 20.1, 1.57), (14.0, 16.2, 1.45), 32), s4, 4.6, **DK),
    Q("32-05", "dusk", ((3.4, 20.7, 1.60), (7.9, 17.0, 1.30), 35), s5, 5.6, **DK), Q("32-06", "dusk", ((3.7, 12.7, 1.25), (6.9, 15.35, 1.00), 30), s6, 3.4, **DK), Q("32-07", "dusk", ((7.5, 15.95, 1.50), (6.5, 14.15, .55), 28), s7, 3.6, **DK),
    Q("32-08", "dusk", ((7.15, 15.95, 1.08), (6.45, 14.0, .92), 42), s8, 0, [("saul", "Was the grey one first?", .8)], **DK), Q("32-09", "dusk", ((6.3, 14.9, 1.15), (7.52, 16.95, 1.45), 48), s9, 0, [("kish", "Does it matter?", .8)], **DK),
    Q("32-10", "dusk", ((7.15, 15.95, 1.08), (6.45, 14.0, .92), 42), s10, 0, [("saul", "She always comes back for the barley.", .9)], **DK), Q("32-11", "dusk", ((6.3, 14.9, 1.15), (7.52, 16.95, 1.45), 48), s11, 0, [("kish", "She has eaten it.", 1.2)], **DK), Q("32-12", "dusk", ((9.6, 19.7, 1.68), (6.0, 15.5, 1.55), 34), s12, 4.2, **DK),
    Q("32a-01", "night", ((8.5, 22.0, 1.65), (13.0, 19.6, .72), 30), n1, 5, **NT), Q("32a-02", "night", ((13.55, 19.05, .95), (11.4, 20.2, .55), 32), n2, 3.6, **NT), Q("32a-03", "night", ((9.9, 18.5, 1.40), (12.9, 20.6, .80), 30), n3, 4.8, **NT),
    Q("32a-04", "night", ((12.15, 20.25, .80), (13.8, 18.8, .60), 42), n4, 0, [("ahinoam", "Shall I take your supper to the gate?", .9)], **NT), Q("32a-05", "night", ((13.1, 20.6, 1.10), (9.4, 19.4, 1.25), 38), n5, 2.6, **NT), Q("32a-06", "night", ((12.5, 19.1, .85), (14.25, 19.95, .84), 45), n6, 2.8, **NT),
    Q("32a-07", "night", ((9.0, 19.0, 1.50), (7.1, 16.95, 1.52), 50), n7, 0, [("kish", "Half of Israel is on the road to Ramah. / By noon those tracks will be trampled.", .7)], **dict(NT, exposure=3.0, sun=165)), Q("32a-08", "night", ((13.3, 19.5, .92), (11.9, 21.0, .78), 45), n8, 0, [("jonathan", "I can be ready before it is light.", .5)], **NT),
    Q("32a-09", "night", ((12.5, 19.1, .85), (14.25, 19.95, .86), 45), n9, 0, [("saul", "Your grandfather will want you here.", .5)], **NT), Q("32a-10", "night", ((13.3, 19.5, .92), (11.9, 21.0, .78), 45), n8, 0, [("jonathan", "He will want you here.", .6)], **NT), Q("32a-11", "night", ((15.55, 21.05, 1.20), (9.6, 18.2, .95), 34), n11, 3.8, **NT),
    Q("32a-12", "night", ((2.9, 19.4, 1.55), (8.4, 17.6, 1.35), 34), p1, 5.4, **dict(NT, exposure=2.4)), Q("32a-13", "night", ((4.7, 15.35, 1.98), (6.9, 17.1, 1.56), 38), p2, 0, [("saul", "Come and sit, my father. / We can look for them at first light.", 1.0)], wait=2.2, **dict(NT, exposure=2.6)), Q("32a-14", "night", ((2.3, 20.4, 1.60), (8.2, 17.0, 1.35), 35), p3, 4, **dict(NT, exposure=2.4)),
    Q("32b-01", "dawn", ((2.0, 20.9, 1.60), (7.5, 16.6, 1.35), 38), d1, 4, **DN), Q("32b-02", "dawn", ((8.45, 20.1, 1.62), (7.55, 17.1, 1.46), 45), d2, 0, [("kish", "Take one of the servants with you. / Get up, / and go look for the donkeys.", .8)], **DN), Q("32b-03", "dawn", ((9.0, 21.9, 1.35), (11.25, 20.6, 1.22), 48), d3b, 3.8, **DN),
    Q("32b-04", "dawn", ((15.9, 21.6, 1.55), (13.95, 16.9, 1.25), 32), d4, 4, **DN), Q("32b-05", "dawn", ((15.35, 18.95, 1.62), (13.75, 20.05, 1.74), 48), d5, 0, [("saul", "Who will help your grandfather?", .4)], **DN), Q("32b-06", "dawn", ((12.75, 19.55, 1.62), (14.55, 18.55, 1.60), 46), d6, 0, [("jonathan", "He has servants.", .4)], **DN),
    Q("32b-07", "dawn", ((15.35, 18.95, 1.62), (13.75, 20.05, 1.74), 48), d5, 0, [("saul", "He has you.", .9)], **DN), Q("32b-08", "dawn", ((16.3, 21.2, 1.50), (13.9, 19.1, 1.08), 34), d8, 4.4, **DN), Q("32b-09", "dawn", ((11.0, 19.9, 1.45), (13.4, 17.7, 1.02), 38), d9, 5.2, **DN),
    Q("32b-10", "dawn", ((15.0, 18.9, 1.60), (13.55, 17.40, 1.32), 37), d10, 0, [("ahinoam", "Three loaves. / Two days.", 1.5), ("ahinoam", "You divide them.", 1.0)], **DN), Q("32b-11", "dawn", ((10.6, 21.6, 1.50), (13.7, 19.1, 1.52), 25), d11, 5, **DN), Q("32b-12", "dawn", ((12.55, 19.05, 1.62), (14.3, 19.9, 1.78), 45), d12, 0, [("saul", "We will be home by tomorrow night.", .7)], **DN),
    Q("32b-13", "dawn", ((13.25, 16.6, 1.70), (17.5, 24.5, 1.15), 28), d13, 5.8, **DN), Q("32b-14", "dawn", ((13.4, 19.6, 1.55), (7.4, 16.7, 1.20), 50), d14, 3, **DN),
    Q("32c-01", "night", ((12.0, 21.7, 1.45), (13.65, 18.2, .92), 36), k1, 4.2, **NT), Q("32c-02", "night", ((11.35, 19.75, 1.40), (13.4, 17.5, 1.30), 44), k2, 5, **NT)]
for q in SHOTS: q["at"] = q.get("at") or {'32-01': 'Gibeah. The same evening.', '32a-01': 'Laughter here too, for a different reason', '32a-12': 'Kish at the gate in the dark', '32b-01': 'Gibeah. Dawn.', '32c-01': 'Jonathan brings the water jar, full'}.get(q["id"])      # where the silent openings belong in the script (episode.py)
if __name__ == "__main__": S.run("gibeah", SHOTS)
