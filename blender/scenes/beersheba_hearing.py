"""Episode 1, Beersheba: the farmer's party arrives, Samuel's sons take the bench, the hearing, the bribe, the road home (script "The road south" from the narrator on, and "The hearing"). Every spoken line is the script's.
Played on beersheba_village_v15.blend (blender/sets/beersheba_v15.py --save). Where people sit and stand is the approved v10 blocking, changed only where reading copy 8 asks for it (bible/sets/beersheba-open-place.md, section 8).
North is +Y; the judges sit at the origin facing south; the farmer's side is east (+X), the landowner's west; the road home leaves to the south-west and bends north."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from beersheba import *
import animals, json
if "list" not in sys.argv: S.load("beersheba_village_v15.blend", ground=("Ground_near", "Ground_mid", "Ground • DEM"), scatter=())
K = dict(light="late", sun=250, exposure=-.1)      # late in the day after a day's walk: low sun from the judges' right, long shadows, people half in the dark (E01-101)
BELT = A(-.71, -.09, .67)                           # the red fold at Joel's belt, on his right, the landowner's side
STEP = .165                                         # top of the witness stone at Abiah's end of the bench


def villagers():                                   # the day going on around the hearing, too far off to act: made once
    m = P.Mesh(); W = json.load(open(S.HERE + "/beersheba_village_folk.json"))
    for i, (n, (x, y, _)) in enumerate(W.items()):
        if math.hypot(x, y) > 125: continue
        kind = "child" if n[:5] in ("Child", "Boy m") else "man" if n[:5] in ("Thres", "Winno", "Build", "Drive", "Man l") else "woman"; q = "Quern" in n; hd = (i * 77) % 360
        P.person(m, f"{kind}#{i}", (x, y), hd, S.z(x, y), sit=.14 if q else None, lean=28 if q or "oven" in n else 3, nod=14)
    P.show(m, "Village folk")


J = dict(joel=dict(at=(-.52, .03), face=180, sit=.47, lean=1), abiah=dict(at=(.52, .03), face=180, sit=.42, lean=6))
EDGE = {"woman#2": dict(at=(-5.5, 2.1), face=(0, -1), look=(0, 0, 1)), "child": dict(at=(-5.0, 1.85), face=(0, -2), look=(-1, -2, 1)), "man#3": dict(at=(-4.95, -8.5), face=300, look=(-5.7, -7.6, .9))}
WAIT = dict(petitioner=dict(at=(3.75, -5.3), face=(0, 0)), petitioner2=dict(at=(4.55, -5.95), face=(0, 0)))
HOME = dict(woman=dict(at=(-3.85, -5.15), face=(0, 0), carry="jar"), neighbour=dict(at=(-3.1, -5.6), face=(0, 0)))
BACK = dict(**J, farmer=dict(at=(1.73, -5.0), face=(.2, 0)), landowner=dict(at=(-1.2, -4.75), face=(0, 0)), landowner_man=dict(at=(-1.85, -5.35), face=(0, 0), carry="cloak"), old_witness=dict(at=(2.35, -5.6), face=(0, 0), lean=6), witness=dict(at=(1.35, -6.1), face=(0, 0)), witness2=dict(at=(2.05, -6.55), face=(0, 0)), **HOME, **WAIT, **EDGE,
            _staff=((1.98, -4.95), (2.14, -3.45)), _pouch="belt")
FRONT = {**BACK, "woman": dict(at=(-3.85, -5.15), face=(0, 0)), "_jar": (-4.08, -4.82), "farmer": dict(at=(1.45, -3.1), face=(.1, 0)), "landowner": dict(at=(-1.5, -3.1), face=(.1, 0)), "landowner_man": dict(at=(-2.15, -3.65), face=(0, 0), carry="cloak"), "old_witness": dict(at=(2.2, -3.75), face=(.3, 0), lean=6), "witness": dict(at=(1.15, -4.4), face=(.1, 0)), "witness2": dict(at=(.62, -4.9), face=(.1, 0))}
SIDE = {**FRONT, "landowner": dict(at=(.62, -3.32), face=(.2, 0))}                                   # still walking beside him, before he goes over to his own side
UP = {**FRONT, "old_witness": dict(at=(1.34, -.30), face=(-.6, -.1), lean=5, level=STEP), "neighbour": dict(at=(-3.42, -5.6), face=(0, 0)), "_staff": ((1.55, -4.78), (1.71, -3.28))}
PAID = {**UP, "landowner_man": dict(at=(-2.15, -3.65), face=(0, 0), carry="cloak_right"), "_pouch": None}
GONE = {k: v for k, v in PAID.items() if k not in ("woman", "neighbour", "_jar")}
SITTING = dict(joel=J["joel"], abiah=J["abiah"], **WAIT, **EDGE)


def arm(s, who, side, to, k, d=(0, 1, .1), p=(0, 0, 1), grip=.12):
    """A hand on its way from rest to `to` (k = 0..1). side -1 left, 1 right."""
    sit = "sit" in s.shot["ph"].get(who, {}); r0, d0, p0 = ((side * .15, .40, .60), (0, .85, -.45), (0, 0, -1)) if sit else ((side * .20, .09, .84), (0, .25, -1), (-side, 0, 0)); k = float(k)
    return H(tuple(mix(r0, to, k)), .3 + (grip - .3) * k, (tuple(mix(d0, d, k) + A(0, .02, 0)), tuple(mix(p0, p, k) + A(-side * .7 * math.sin(math.pi * k), 0, 0))))
FINGER = dict(to=(.29, .32, 1.17), d=(0, .15, 1), p=(0, 1, 0), grip=-1); OPEN_R = dict(to=(.33, .50, .93), d=(.45, .9, .05), p=(0, 0, 1), grip=.05); OPEN_L = dict(to=(-.33, .50, .93), d=(-.45, .9, .05), p=(0, 0, 1), grip=.05)
inout = lambda s, a, b, w=.45: s.ease(a, a + w) * (1 - s.ease(b, b + w))
pts = lambda s, *q: (lambda e: tuple(e))(q[0]) if len(q) == 1 else None
def head(s, who): x, y, g, _, e = where(s, who); return A(x, y, e)
def turn(s, *seq):                                 # looks that change: (time, somebody or a point), ...
    f = lambda q: head(s, q) if isinstance(q, str) else A(*q); p = f(seq[0][1])
    for t, q in seq[1:]: p = mix(p, f(q), s.ease(t, t + .45))
    return tuple(p)


def play(m, s):
    ph, q = s.shot["ph"], s.shot; g = S.z(0, 0)
    jx = (q["ov"](s).get("joel") or {}).get("at", (-.52, .03))[0] if q.get("ov") else -.52; m.ball((jx, .02, g + .455), (.25, .21, .045), (.34, .25, .16), 1)       # the one cushion, under Joel
    st = q["staff"](s) if "staff" in q else ph.get("_staff")
    if st is not None: a, b = st; P.rod(m, A(*a[:2], S.z(*a[:2]) + (a[2] if len(a) > 2 else .018)), A(*b[:2], S.z(*b[:2]) + (b[2] if len(b) > 2 else .018)), .016)
    jr = q["jar"](s) if "jar" in q else ph.get("_jar")
    if jr is not None: P.jar(m, A(*jr[:2], S.z(*jr[:2]) + (jr[2] if len(jr) > 2 else -.005)), Rz(40), 1.17)
    po = q["pouch"](s) if "pouch" in q else ph.get("_pouch")
    if isinstance(po, str): pouch(m, loc(s, "landowner_man", -.045, .145, .85))
    elif po is not None: pouch(m, po)
    if q.get("ass", 1): animals.donkey(m, (-5.7, -7.75), 20, S.z(-5.7, -7.75), load="bags", coat="brown", graze=.5 + .4 * math.sin(s.t * .5), sway=math.sin(s.t * 2))
    room(m, s)


ARR = [(-62, 40), (-51, 15), (-44, 6), (-36, 2), (-33, -6), (-30, -14), (-14, -15.5), (-5, -8.5), (1.5, -5.4)]        # the road north, round the west family's yard
OFF = [(1.45, -3.1), (-1.6, -6.7), (-6.2, -10.4), (-14, -15.5), (-30, -14), (-33, -6), (-36, 2), (-44, 6), (-51, 15), (-62, 40)]
def line(path, v, start, who=(("farmer", 0, 0), ("old_witness", 1.2, .62), ("witness", 2.6, -.35), ("witness2", 3.4, .45), ("neighbour", 5.0, -.30), ("woman", 5.7, .42))):
    r = {w: dict(walk=dict(path=[(x + side * .55, y + side * .8) for x, y in path], v=v, t0=-(start - back) / v), look=None) for w, back, side in who}; r["farmer"].update(staff=1); r["old_witness"].update(lean=7, nod=6)
    if "woman" in r: r["woman"].update(carry="jar")
    return r
def follow(path, v, start, off, tgt, mm): return lambda s: ((lambda p: (p[0] + off[0], p[1] + off[1], off[2]))(S.along(path, start + v * s.t)[0]), (lambda p: (p[0] + tgt[0], p[1] + tgt[1], tgt[2]))(S.along(path, start + v * s.t)[0]), mm)


def lay_staff(s, t=None, at=A(1.98, -4.95)):       # he goes down on one knee's depth, sets it on the ground, stands. Played backwards (t = time left) he takes it up again
    t = s.t if t is None else t; at = A(*at); at2 = at + A(.16, 1.50); k = ez(t, .7, 1.6) * (1 - ez(t, 2.3, 3.2)); d = ez(t, .7, 1.6); held = t < 1.75; e = ez(t, .2, 1.7)
    a = mix(loc(s, "farmer", .27, .30, .02), A(*at, S.z(*at) + .018), e); b = mix(loc(s, "farmer", .24, .27, 1.5), A(*at2, S.z(*at2) + .018), ez(t, .5, 1.75)); return a, b, a + (b - a) * (.62 - .47 * d), k, held
def staff_line(q): a, b, *_ = q; return (a[0], a[1], a[2] - S.z(*a[:2])), (b[0], b[1], b[2] - S.z(*b[:2]))
def lay_body(s, q):
    a, b, grip, k, held = q; f = dict(lean=46 * k, bob=-.36 * k, nod=12 * k, feet=[(-.10, .16 * k, 0, 0), (.10, -.12 * k, .05 * k, 30 * k)])
    if held: f["right"] = (grip, .85, (way(s, "farmer", (-.4, .8, -.2)), way(s, "farmer", (-.7, -.3, -.4))))
    return f
staff_down = lambda s: staff_line(lay_staff(s))
def ov_lay(s): return dict(farmer=dict(lay_body(s, lay_staff(s)), look=turn(s, (0, (2.05, -4.2, .1)), (2.7, "joel"))))
take_up = lambda s: lay_staff(s, s.D - .4 - s.t, UP["_staff"][0])


def in_fist(s): return loc(s, "landowner_man", *mix((-.045, .145, .85), (-.14, .24, .87), s.ease(.8, 1.4)))
def ov_pay(s):                                     # the servant's few paces along the side of the bench, the old man finding his footing meanwhile
    w = dict(path=[(-2.15, -3.65), (-2.0, -1.7), (-1.42, -.72)], v=.95, t0=1.3); up = s.ease(1.6, 2.6)
    return dict(landowner_man=dict(walk=w, face=52, look=(-1.0, -.2, .8), carry="cloak_right" if s.t > .8 else "cloak", nod=6, left=(in_fist(s) + A(0, 0, .03), .8, None) if s.t > .3 else None),
                old_witness=dict(at=tuple(mix((1.55, -.95), (1.34, -.30), up)), level=S.z(1.6, -.95) + (STEP - S.z(1.6, -.95)) * s.ease(1.5, 2.2), face=-20 - 60 * s.ease(2.2, 3.2), look=(1.4, -.2, .2) if s.t < 2 else turn(s, (0, (1.4, -.2, .3)), (2.4, "joel")), lean=16 - 11 * up, feet=[(-.07, .0, .0, 0), (.07, .20 * inout(s, .9, 2.0), .13 * inout(s, .9, 1.7), 0)]),
                abiah=dict(left=arm(s, "abiah", -1, (-.50, .28, 1.02), inout(s, .3, 3.2), (-.9, .3, .1), (0, 0, 1)), look="old_witness", twist=-10), farmer=dict(look=turn(s, (0, "old_witness"), (3.4, "joel"))), landowner=dict(look=turn(s, (0, "joel"), (2.0, "old_witness"))), joel=dict(look="old_witness"))


def moved(s):                                      # the staff in shot 24: knocked by the sandal, lifted by its near end, drawn in to the farmer's feet
    e = s.ease(2.8, 3.8); k = .03 * inout(s, 1.15, 1.35, .12); return tuple(tuple(mix((*a, .018), (*b, .018), e) + A(k, k, up * inout(s, 2.4, 3.8, .35))) for a, b, up in zip(FRONT["_staff"], UP["_staff"], (0, .20)))
def grip_on(s): a, b = moved(s); p = mix(a, b, .90); return A(p[0], p[1], S.z(p[0], p[1]) + p[2] + .02)


def unturn(s, who, p): x, y, g, hd, _ = where(s, who); return Rz(hd) @ (A(*p) - A(x, y, g))                    # a point in the world, as its owner sees it
def under_elbow(s, k): to = loc(s, "old_witness", .20, .06, 1.03); return (tuple(mix(loc(s, "abiah", -.15, .40, .60), to, k)), .3 + .25 * k, (way(s, "abiah", (-.95, .2, .1)), A(0, 0, 1)))


def slip(s):                                       # the pouch: servant's hand to the red fold, and away empty. The same few seconds run on from shot 27 into shot 28 ("late")
    t = s.t + s.shot["late"]; e = lambda a, b: ez(t, a, b); into = e(1.6, 2.2)
    return mix(mix(mix((-1.12, -.28, .95), BELT + A(-.13, -.17, .10), e(.5, 1.3)), BELT + A(-.04, -.05, .02), into), (-1.12, -.30, .92), e(2.7, 3.5)), into, e(.3, 1.1), e(-.6, .4), e(2.1, 2.5)
def ov_slip(s):
    h, into, elbow, here, let_go = slip(s)
    return dict(landowner_man=dict(at=tuple(mix((-1.42, -.72), (-1.18, -.50), here)), face=58, bob=-.05 * here, carry="cloak_right", lean=6 + 21 * here, look=(-.8, -.2, .7), left=(h, .75 - .6 * let_go, (A(.75, .6, -.25), A(-.2, .3, -.9)))),
                joel=dict(right=H(tuple(mix((.15, .40, .60), (.29, .38, .95), elbow)), .4), look="old_witness"), abiah=dict(look="old_witness"), old_witness=dict(mouth=.3 * (s.ease(1.9, 2.4) if s.shot["late"] < 0 else 1)))
def in_hand(s): h, into, *_ = slip(s); return h + A(.02, .02, -.045) if into < 1 else None


def held_cloak(s): return mix(loc(s, "landowner", -.22, .18, 1.12), loc(s, "landowner_man", -.185, .20, 1.03), s.ease(1.0, 1.9))
def hand_over(m, s): .7 <= s.t <= 1.9 and drape(m, held_cloak(s), way(s, "landowner_man", (0, 1, 0)))


def ov_go(s):                                      # the woman and the neighbour give up
    out = s.t > 3.4; g1, g2 = [(-3.85, -5.15), (-6.6, -6.3), (-12, -10)], [(-3.42, -5.6), (-6.2, -5.9), (-12, -9.2)]; up = s.ease(.5, 1.5); palm = inout(s, 1.9, 3.2)
    w = dict(lean=38 * inout(s, .1, .8, .5), nod=10 * inout(s, .1, .8, .5), look=turn(s, (0, "joel"), (.2, (-4.0, -4.8, .2)), (1.4, "neighbour"))); n = dict(look=turn(s, (0, "joel"), (.9, (-14, -13, 1.2)), (1.9, "woman")), face=250 if s.t > 3 else 40)
    w.update(dict(carry="jar") if up >= 1 else dict(left=(loc(s, "woman", -.16, .40, .42 + .2 * up), .3, None))); w.update(dict(walk=dict(path=g1, t0=3.4, v=1.0), look=None) if out else dict(right=arm(s, "woman", 1, (.16, .42, 1.0), palm, (0, .9, .1), (0, 0, 1), .05)))
    if s.t > 3.7: n.update(walk=dict(path=g2, t0=3.7, v=1.0), look=None)
    return dict(woman=w, neighbour=n)


SHOTS = [
    # ---------------- arrival
    dict(id="A1-road-in", ph=line(ARR, 1.15, 44.0), secs=6, cam=lambda s: ((-52, 11.5, 1.9), (-23.8, 1.2, 1.0), 35), feel="A day and a night of walking. The place they have pinned everything on is a few mud houses."),
    dict(id="A2-dusty", ph={**line(ARR, 1.0, 74.0), **EDGE}, secs=5, wait=1.6, say=[("narrator", "Samuel’s sons.", 1.0)], cam=follow(ARR, 1.0, 74, (3.4, .5, 1.45), (.0, -.05, 1.25), 40), feel="Grey with dust. The farmer is running over his opening words; the others look about for where to stand.",
         ov=lambda s: dict(farmer=dict(yaw=-5, nod=2), witness=dict(yaw=25 * inout(s, 1, 3)), woman=dict(yaw=-30 * inout(s, 2, 4)))),
    dict(id="A3-brothers", ph={**J, **EDGE}, say=[("narrator", "Joel, his firstborn, / and Abiah.", 1.6)], wait=.5, cam=lambda s: ((-.10, -4.7 + .5 * s.u, 1.35), (0, 0, .80), 45), feel="Joel gives up the middle of the bench without giving up the cushion. Abiah takes the edge he is given.",
         ov=lambda s: dict(joel=dict(at=(float(-.16 - .36 * s.ease(.5, 1.9)), .03), lean=8 - 7 * s.ease(1.2, 2.2), twist=8 * inout(s, .3, 1.6), look=turn(s, (0, "abiah"), (2.4, (-1.5, -5, 1.5)))), abiah=dict(at=(float(.98 - .46 * s.ease(1.3, 2.6)), .03), sit=float(.50 - .08 * s.ease(1.6, 2.8)), lean=26 - 18 * s.ease(1.7, 3), look=turn(s, (0, (.5, .1, .5)), (2.6, "joel"), (3.8, (1.4, -5, 1.5)))))),
    dict(id="A4-one-ear", ph={**J, **EDGE, "petitioner3": dict(at=(.05, -1.75), face=0, lean=7, nod=8), "petitioner2": WAIT["petitioner2"]}, secs=4.5, cam=((.95, -2.75, 1.52), (-.02, 0, 1.02), 50), feel="Samuel's own habit: an ear turned to the one who speaks softly. In the father it is patience. In the sons it is only the shape of it.",
         ov=lambda s: {w: dict(look=None, yaw=y * s.ease(a, a + .9), twist=y * .25 * s.ease(a, a + .9), lean=5 + 9 * s.ease(a, a + .9), nod=9 * s.ease(a, a + .9)) for w, y, a in (("joel", 38, .5), ("abiah", 44, 1.1))}),
    dict(id="A5-staff-down", ph={**BACK, "landowner": None or dict(at=(-1.2, -4.75), face=(0, 0))}, secs=4.5, first="joel", staff=staff_down, cam=((3.7, -2.9, 1.30), (1.80, -4.45, .55), 32), ov=lambda s: {**ov_lay(s), "petitioner": None, "petitioner2": None, "landowner": None, "landowner_cloaked": dict(BACK["landowner"], look=turn(s, (0, "joel"), (1.7, "farmer"))), "landowner_man": dict(carry=None)},
         feel="You do not stand before a judge with a stick in your hand. He sets it down as carefully as if it could break."),
    dict(id="A6-beckon", ph=BACK, secs=3.6, first="abiah", cam=((.62, -5.9, 1.62), (.25, 0, .92), 48), feel="Next. Abiah does this forty times a day.",
         ov=lambda s: dict(abiah=dict(left=arm(s, "abiah", -1, (-.22, .42 - .14 * math.sin(s.t * 7) * inout(s, 1.0, 2.4), 1.10), inout(s, .7, 2.5), (-.1, .7, .6), (0, -.6, .8), .25), look="farmer"), landowner=None, landowner_cloaked=dict(BACK["landowner"]), landowner_man=dict(carry=None), witness=None, witness2=None)),
    # ---------------- the hearing
    dict(id="01-cloak-off", ph=BACK, secs=5, first="joel", cam=((0, 1.35, .98), (.1, -4.9, 1.02), 26), feel="The open place, the bench from behind. The landowner sheds his cloak the way a man does in his own house.",
         props=hand_over, ov=lambda s: dict(**({"landowner": None, "landowner_cloaked": dict(BACK["landowner"], look="landowner_man", left=H((-.10, .17, 1.38), .8), right=H((.10, .17, 1.38), .8))} if s.t < .7 else dict(landowner=dict(look=turn(s, (0, "landowner_man"), (2.8, "joel")), left=(tuple(held_cloak(s) + A(0, 0, .04)), .7, None) if s.t < 1.9 else None))), landowner_man=dict(carry="cloak" if s.t > 1.9 else None, left=(tuple(held_cloak(s) + A(-.05, 0, 0)), .5, None) if s.t < 1.9 else None, look=turn(s, (0, "landowner"), (2.4, (-1.7, -5.0, .8)), (3.6, "joel")), right=(loc(s, "landowner_man", -.02, .36, 1.10 - .06 * math.sin(s.t * 4)), .4, None) if 1.9 < s.t < 3.4 else None))),
    dict(id="02-pouch", ph=BACK, secs=3.2, first="landowner", cam=((-3.35, -4.15, 1.15), (-1.9, -5.3, .98), 60), feel="He folds the cloak once, twice, over the arm on the pouch's side. Tidy hands.",
         ov=lambda s: dict(landowner_man=dict(face=-35, look=(-1.9, -4.9, .9), nod=6, right=(loc(s, "landowner_man", -.05 + .12 * math.cos(s.t * 3), .34, 1.08), .35, None)), woman=None, neighbour=None)),
    dict(id="03-jar-down", ph=BACK, secs=4.6, first="neighbour", cam=((-3.4, -2.05, 1.45), (-3.50, -5.3, .66), 31), feel="She has carried it a day and a night. If the ruling goes their way, it goes home full.", jar=lambda s: tuple(mix((*loc(s, "woman", -.18, .30, .62)[:2], .55 * (1 - s.ease(1.0, 2.0))), (-4.08, -4.82, -.005), s.ease(1.0, 2.0))) if s.t > .9 else None,
         ov=lambda s: dict(woman=dict(look=turn(s, (0, (-4, -4.8, .3)), (3.0, "joel")), **(dict(carry="jar") if s.t <= .9 else dict(carry=None, lean=42 * inout(s, .9, 2.2, .7), bob=-.12 * inout(s, .9, 2.2, .7), left=(A(*mix(loc(s, "woman", -.18, .36, .85), (-4.10, -4.72, S.z(-4, -4.8) + .30), s.ease(1, 2))), .3, None) if s.t < 2.5 else None, right=(A(*mix(loc(s, "woman", .10, .36, .85), (-3.96, -4.90, S.z(-4, -4.8) + .30), s.ease(1, 2))), .3, None) if s.t < 2.5 else None))), neighbour=dict(look=turn(s, (0, "woman"), (2.8, "joel"))), landowner_man=dict(look=(0, 0, 1)))),
    dict(id="04-falls-into-step", ph=SIDE, wait=.9, say=[("landowner", "Drop this, and your daughter draws free. As much as she can carry.", .5)], to=["farmer"], first="joel", cam=lambda s: ((1.15, -.95 + .1 * s.u, 1.55), (1.0, -4.0 + .7 * s.u, 1.28), 45), feel="Quietly, almost kindly: one neighbour to another. The farmer keeps his eyes on the bench and keeps walking.",
         ov=lambda s: dict(joel=None, abiah=None, farmer=dict(walk=dict(path=[(1.73, -5.0), (1.45, -3.1)], v=.36, t0=.2), face=0, look=(0, 0, 1.1)), landowner=dict(walk=dict(path=[(-.35, -4.95), (.62, -4.55), (.62, -3.32)], v=.42, t0=0), face=20, look="farmer", twist=10), old_witness=dict(at=(2.3, -5.3)), witness=dict(at=(1.35, -5.9)), witness2=dict(at=(2.05, -6.3)), landowner_man=dict(at=(-1.5, -4.9)))),
    dict(id="05-and-the-others", ph=SIDE, wait=1.0, say=[("farmer", "And the others?", .7), ("landowner", "The others pay.", 1.1)], to=["landowner", "farmer"], first="joel", cam=((-.35, -2.0, 1.60), (1.18, -3.29, 1.42), 44), feel="He never looks straight at anyone. Now he does. The landowner answers as if it were obvious.",
         ov=lambda s: dict(farmer=dict(look=turn(s, (0, (.2, 0, 1.0)), (.35, "landowner")), twist=-18 * s.ease(.35, 1), brow=.5), landowner=dict(look="farmer", twist=12))),
    dict(id="06-they-stay", ph=SIDE, secs=3.8, first="farmer", cam=((-3.4, -2.2, 1.50), (-3.45, -5.3, 1.30), 55), feel="She has heard 'the others pay' and it means her. He nods: we hear it out.", ov=lambda s: dict(woman=dict(look=turn(s, (0, "farmer"), (.7, "neighbour"), (2.8, "joel"))), neighbour=dict(look=turn(s, (0, "farmer"), (1.1, "woman"), (3.0, "joel")), nod=9 * max(0, math.sin((s.t - 1.8) * 5.2)) * inout(s, 1.8, 2.6, .2)))),
    dict(id="07-all-of-us", ph=FRONT, say=[("farmer", "He wants all of us to pay him for water from my father’s well.", .5), ("landowner", "It’s on my land.", .9)], to=["abiah", "joel"], first="joel", cam=((.10, 1.55, 1.50), (.05, -3.1, 1.18), 32), feel="The farmer says it to the bench, not to him. The landowner states a fact.",
         ov=lambda s: dict(landowner=dict(walk=dict(path=[(.62, -3.32), (-.5, -3.45), (-1.5, -3.1)], v=.9, t0=-.2), face=(.1, 0)), abiah=dict(right=arm(s, "abiah", 1, k=s.ease(s.said(1) + 1.5, s.said(1) + 2.0), **FINGER)))),
    dict(id="08-abiah-asks", ph=FRONT, wait=.9, say=[("abiah", "How long has he been taking payment?", .6)], to=["farmer"], first="landowner", cam=((.92, -1.95, 1.22), (.44, 0, 1.13), 60), feel="One finger, and two grown men are quiet. He has the right questions; he learned them at home.", ov=lambda s: dict(abiah=dict(right=arm(s, "abiah", 1, k=1 - s.ease(1.6, 2.3), **FINGER)))),
    dict(id="09-a-week", ph=FRONT, say=[("farmer", "A week. My daughter came home with an empty jar. She’d never had to pay before. His men had rolled a stone over the mouth of the well. I went back with her.", .7)], to=["abiah"], first="abiah", cam=lambda s: ((.52, -1.55, 1.50), (1.45, -3.1, 1.47), 50 + 5 * s.u), feel="He has practised this. It goes well until the empty jar, and then he is seeing it.",
         ov=lambda s: dict(joel=None, abiah=None, farmer=dict(left=arm(s, "farmer", -1, (-.05, .30, 1.0), inout(s, 3.2, 5.6), (.6, .7, 0), (0, 0, 1)), right=arm(s, "farmer", 1, (.10 + .18 * s.ease(9.0, 9.8), .36, .98), inout(s, 8.2, 11.2), (-.4, .9, 0), (0, 0, -1)), nod=6 * inout(s, 3, 5)), landowner=dict(look=(0, 0, 1.1)))),
    dict(id="10-did-you-pay", ph=FRONT, wait=.5, say=[("abiah", "Did you pay him?", .5)], to=["farmer"], first="farmer", cam=((2.60, -4.0, 1.62), (.20, -.5, 1.14), 46), feel="Not an accusation, which makes it worse.", ov=lambda s: dict(old_witness=None, witness2=None, witness=None, petitioner=None, petitioner2=None)),
    dict(id="10b-every-day-since", ph=FRONT, wait=.6, say=[("farmer", "I did. We needed the water. Every day since.", .9)], to=["abiah"], first="abiah", cam=((.80, -1.62, 1.50), (1.45, -3.1, 1.48), 60), feel="He is ashamed of the answer and gives all of it.", ov=lambda s: dict(joel=None, abiah=None, farmer=dict(look=turn(s, (0, "abiah"), (.8, (1.0, -1.6, .5)), (3.0, "abiah"))))),
    dict(id="11-joel-asks", ph=FRONT, say=[("joel", "You called it your father’s well. How did it come to be his?", .6)], to=["farmer"], first="farmer", cam=((.35, -2.05, 1.20), (-.50, 0, 1.14), 60), feel="Warm, unhurried, listening. If you had to be judged you would want it to be by him.", ov=lambda s: dict(joel=dict(right=arm(s, "joel", 1, (.12, .46, .90), inout(s, 1.4, 4.2), (-.2, 1, .1), (0, 0, 1))))),
    dict(id="12-piece-of-ground", ph=FRONT, say=[("farmer", "His father gave mine that piece of ground. My father dug the well.", .5)], to=["joel"], first="joel", cam=((.52, -1.55, 1.50), (1.45, -3.1, 1.47), 50), feel="The whole case in two sentences. He believes it is enough.", ov=lambda s: dict(joel=None, abiah=None, farmer=dict(left=arm(s, "farmer", -1, (-.32, .34, .98), inout(s, .7, 2.6), (-.7, .7, 0), (0, 0, 1))))),
    dict(id="13-let-him-finish", ph=FRONT, wait=1.3, say=[("joel", "Let him finish.", .7)], to=["landowner"], first="farmer", cam=((-2.55, -3.95, 1.62), (-1.43, -2.29, 1.36), 40), feel="The same finger, the same angle as his brother. The landowner lets his breath out again. He can wait.",
         ov=lambda s: dict(landowner_man=None, neighbour=None, landowner=dict(mouth=.35 * inout(s, .3, 1.0, .2), lean=-3 * inout(s, .2, 1.1), look=turn(s, (0, "farmer"), (.2, "joel"))), joel=dict(right=arm(s, "joel", 1, k=inout(s, .7, 2.6), **FINGER), look=turn(s, (0, "farmer"), (.6, "landowner"), (s.D - .8, "farmer"))))),
    dict(id="14-baskets", ph=FRONT, say=[("farmer", "I was a boy. I used to empty the baskets for him. By the time I got back down the hill, he’d have another one waiting.", 1.0)], to=["joel"], first="joel", cam=lambda s: ((.62, -1.75, 1.50), (1.45, -3.1, 1.50), 65 + 6 * s.u), feel="Not evidence at all. He is ten, his arms ache, his father is alive at the bottom of the hole.",
         ov=lambda s: dict(joel=None, abiah=None, farmer=dict(look=turn(s, (0, (-.5, 0, 1.1)), (2.4, (.9, -1.2, .75)), (7.2, (-.5, 0, 1.1))), left=arm(s, "farmer", -1, (-.16, .34, .92), inout(s, 2.2, 5.2), (.2, .95, 0), (.9, 0, .3)), right=arm(s, "farmer", 1, (.16, .34, .92), inout(s, 2.2, 5.2), (-.2, .95, 0), (-.9, 0, .3))))),
    dict(id="15-open-hand", ph=FRONT, secs=2.4, first="farmer", cam=((.35, -2.05, 1.20), (-.52, -.05, 1.05), 50), feel="And you? Perfect manners.", ov=lambda s: dict(joel=dict(right=arm(s, "joel", 1, k=s.ease(.5, 1.1), **OPEN_R), look=turn(s, (0, "farmer"), (.3, "landowner"))))),
    dict(id="16-leave-to-dig", ph=FRONT, say=[("landowner", "His father asked mine for leave to dig. He gave him leave to dig. The land stayed with us.", .7)], to=["joel"], first="joel", cam=((-.72, -1.50, 1.54), (-1.50, -3.1, 1.50), 50), feel="It may even be what he was told. He speaks to the bench as to an equal.", ov=lambda s: dict(joel=None, abiah=None, landowner=dict(right=arm(s, "landowner", 1, (.18, .36, 1.0), inout(s, 3.9, 6.0), (0, 1, 0), (0, 0, -1))))),
    dict(id="17-in-return", ph=FRONT, say=[("abiah", "And what was your father to have in return?", .5), ("landowner", "Water for his flock. As much as he needed.", .7)], to=["landowner", "abiah"], first="landowner", cam=((-2.55, -3.95, 1.62), (-1.43, -2.29, 1.36), 42), feel="Abiah is still doing the job. The landowner sees no harm in the answer.", ov=lambda s: dict(landowner_man=None, neighbour=None)),
    dict(id="18-thats-right", ph=FRONT, wait=.35, say=[("farmer", "That’s right.", 1.9)], to=["landowner"], first="landowner", cam=((2.60, -4.0, 1.62), (.05, -.6, 1.16), 42), feel="He agrees with the man who is robbing him, because it is true. Neither brother is used to that.", ov=lambda s: dict(old_witness=None, witness2=None, witness=None, joel=dict(look=turn(s, (0, "landowner"), (1.0, "farmer"))), abiah=dict(look=turn(s, (0, "landowner"), (.8, "farmer")), brow=.6))),
    dict(id="19-fig-tree", ph=FRONT, say=[("farmer", "From where the fig tree stands now, down to the stones. That was the ground he gave us.", .4)], to=["joel"], first="landowner", cam=((.62, -1.35, 1.52), (1.42, -3.1, 1.36), 42), feel="He draws the boundary in the air. He could walk it blind.",
         ov=lambda s: dict(joel=None, abiah=None, farmer=dict(look=turn(s, (0, "landowner"), (.5, "joel"), (1.6, (2.4, -1.0, 1.0)), (3.4, (-.2, -1.0, .8)), (5.0, "joel")), right=arm(s, "farmer", 1, (.40 - .5 * s.ease(1.8, 3.4), .44, 1.30 - .06 * s.ease(1.8, 3.4)), inout(s, .6, 5.0), (.1, 1, 0), (0, 0, -1), .2)))),
    dict(id="19b-between-our-fathers", ph=FRONT, say=[("farmer", "And your father’s sheep drank first. Even in a dry year.", .6), ("landowner", "That was between our fathers.", 1.0)], to=["landowner", "farmer"], first="joel", cam=lambda s: ((.0, 1.35 - .2 * s.u, 1.62), (.0, -3.2, 1.22), 33), feel="He turns and says it to the man himself. The landowner has no answer, so he closes a door.", ov=lambda s: dict(farmer=dict(twist=-14 * s.ease(.2, .9)))),
    dict(id="20-who-heard", ph=FRONT, say=[("joel", "Who heard him give you the ground?", .7)], to=["farmer"], first="landowner", cam=((.35, -2.05, 1.20), (-.50, 0, 1.14), 60), feel="The right question again. This is the one that wins the farmer's case, and Joel asks it."),
    dict(id="21-these-three", ph=FRONT, wait=.5, say=[("farmer", "These three. They were there when the two of them walked the boundary.", .9), ("farmer", "This one planted the fig tree.", 1.0)], to=["joel", "joel"], first="joel", cam=((.75, -.80, 1.58), (1.70, -3.75, 1.26), 35), feel="He is proud of them. A hand on the oldest man's shoulder, as the old man's was on his in the dark.",
         ov=lambda s: dict(joel=None, abiah=None, farmer=dict(face=22, look=turn(s, (0, "joel"), (.4, "old_witness"), (2.6, "joel"), (5.6, "old_witness"), (6.8, "joel")), right=(tuple(mix(loc(s, "farmer", .25, .1, .85), loc(s, "old_witness", -.10, .03, 1.385), s.ease(4.4, 5.4))), .3 - .1 * s.ease(4.4, 5.4), (A(.75, -.55, -.1), A(0, 0, -1))) if s.t > 4.4 else None), old_witness=dict(look=turn(s, (0, "joel"), (5.6, "farmer"), (6.8, "joel")), nod=5 * inout(s, 6.0, 6.8)), petitioner=None, petitioner2=None)),
    dict(id="22-half-a-step", ph=FRONT, secs=3.6, first="old_witness", cam=lambda s: ((-3.62 + .06 * s.u, -6.55, 1.60), (-.9, -1.4, 1.05), 35), feel="He only wants to see the old man's face. From where he stands the servant is in the way of the other thing worth seeing.", ov=lambda s: dict(woman=None, neighbour=dict(at=(float(-3.1 - .32 * s.ease(1.0, 1.7)), -5.6), look="old_witness", feet=[(-.09, 0, .05 * inout(s, 1.0, 1.4, .3), 0), (.09, .02, .04 * inout(s, 1.3, 1.6, .3), 0)]))),
    dict(id="23-room-by-me", ph=FRONT, say=[("abiah", "Come up here, then. There’s room by me.", .9)], to=["old_witness"], first="old_witness", cam=((.98, -2.10, 1.24), (.62, 0, 1.02), 50), feel="He means it. For one moment this is a court.", ov=lambda s: dict(abiah=dict(left=arm(s, "abiah", -1, (-.45, .32, .78), inout(s, .7, 3.4), (-.85, .4, -.2), (0, 0, 1)), lean=9))),
    dict(id="24-sandal-and-staff", ph=FRONT, secs=5.6, first="old_witness", cam=((3.95, -1.65, .92), (1.85, -3.35, .55), 35), feel="The old man will not be hurried and will not be helped, until the staff. The farmer is quick, and gentle, and sorry.",
         staff=moved, ov=lambda s: dict(old_witness=dict(look=turn(s, (0, "abiah"), (1.2, (2.1, -3.4, .1)), (4.6, "abiah")), lean=8 + 14 * inout(s, 1.1, 1.8, .25), **(dict(walk=dict(path=[(2.2, -3.75), (2.10, -3.40)], v=.35, t0=.2)) if s.t < 4.2 else dict(walk=dict(path=[(2.10, -3.40), (1.95, -2.2), (1.55, -.95)], v=.7, t0=4.2)))),
                           farmer=dict(at=tuple(mix(mix((1.45, -3.1), (1.62, -3.12), s.ease(1.5, 2.2)), (1.45, -3.1), s.ease(2.9, 3.8))), face=float(5 + 122 * inout(s, 1.4, 4.2, .6)), look=turn(s, (0, "old_witness"), (1.5, (2.1, -3.5, .1)), (4.2, "old_witness")), lean=64 * inout(s, 1.7, 3.9, .7), bob=-.42 * inout(s, 1.7, 3.9, .7), **(dict(right=(tuple(grip_on(s)), .85, (A(.6, .2, -.7), A(-.5, .5, -.5)))) if 1.8 < s.t < 4.1 else {})), petitioner=None, petitioner2=None)),
    dict(id="25-the-silver", ph=FRONT, wait=.8, say=[("landowner", "The silver. Give it to Joel.", .6)], to=["landowner_man"], first="old_witness", cam=((-.95, -1.50, 1.52), (-1.76, -3.28, 1.45), 46), feel="Not a whisper, not a plot. He might be asking for water. His eyes stay on the bench until the last word.",
         ov=lambda s: dict(landowner=dict(look=turn(s, (0, (.8, -.3, 1.2)), (2.2, "landowner_man"), (3.4, "joel")), lean=9 * inout(s, .3, 3.0), twist=-34 * inout(s, .3, 3.0), at=(-1.55, -3.14)), **{w: dict(look="old_witness") for w in ("farmer", "joel", "abiah", "witness", "witness2", "petitioner", "petitioner2")}, landowner_man=dict(at=(-1.98, -3.46), look=turn(s, (0, "landowner"), (3.0, (-.6, 0, .8))), lean=11, nod=4), woman=None, neighbour=None)),
    dict(id="26-few-paces", ph=UP, secs=5.6, first="old_witness", ov=ov_pay, pouch=in_fist, cam=((-1.0, -7.3, 2.15), (-.22, -.6, .82), 35), feel="Everyone is watching an old man climb a step. The servant walks past all of them with it in his hand."),
    dict(id="27-you-remember", ph=UP, late=-2.2, say=[("joel", "You remember the day?", 1.3)], to=["old_witness"], first="old_witness", wait=.5, ov=ov_slip, pouch=in_hand, cam=lambda s: ((.10, -2.05, 1.18), tuple(mix((-.34, 0, 1.13), (-.70, -.08, .84), s.ease(2.3, 3.4))), 60), feel="The kindest question of the day, and his arm is already lifting."),
    dict(id="28-the-red-fold", ph=UP, late=1.3, secs=3.0, first="old_witness", ov=ov_slip, pouch=in_hand, cam=((-2.05, -.10, .80), (-.3, -.24, .98), 28), feel="Wool over leather. The hand comes away empty. Nobody has looked down."),
    dict(id="29-abiah-sees", ph=PAID, secs=4.8, first="old_witness", cam=((.12, -2.15, 1.20), (.10, 0, 1.06), 45), feel="He follows the hand back to the man who sent it. He looks at his brother. He says nothing, and that is his answer.",
         ov=lambda s: dict(landowner_man=dict(walk=dict(path=[(-1.18, -.50), (-2.0, -1.7), (-2.15, -3.65)], v=1.0, t0=0), face=(0, 0), look=None), abiah=dict(look=turn(s, (0, (-1.0, -.4, .8)), (.6, "landowner_man"), (1.7, "landowner"), (3.0, "joel")), nod=2), joel=dict(look="old_witness", right=H(tuple(mix((.29, .38, .95), (.17, .36, .61), s.ease(3.5, 4.2))), .4)), old_witness=dict(mouth=.3))),
    dict(id="30-thats-enough", ph=PAID, wait=.4, say=[("joel", "That’s enough.", .6)], to=["old_witness"], first="old_witness", cam=((.35, -2.05, 1.20), (-.50, 0, 1.14), 60), feel="Said as if sparing him the trouble."),
    dict(id="31-mouth-open", ph=PAID, secs=2.8, first="joel", cam=((.38, -1.35, 1.50), (1.40, -.31, 1.55), 54), feel="He walked a day and a night to say one thing, and he was about to say it.", ov=lambda s: dict(old_witness=dict(mouth=.42 - .1 * s.u, look="joel", brow=.7), joel=None, abiah=None)),
    dict(id="32-the-ruling", ph=PAID, say=[("joel", "The ground is his. The well goes with the ground.", 1.0)], to=["farmer"], first="old_witness", cam=lambda s: ((.30, -1.95 + .15 * s.u, 1.20), (-.50, 0, 1.14), 60), feel="The same pleasant voice as before. That is what is terrible about it.", ov=lambda s: dict(joel=dict(right=arm(s, "joel", 1, k=inout(s, .5, 2.0), **OPEN_R), look=turn(s, (0, "old_witness"), (.3, "landowner"), (2.4, "farmer"))))),
    dict(id="33-empty-palm", ph=PAID, secs=5.6, first="joel", ov=ov_go, jar=lambda s: None if s.ease(.5, 1.5) >= 1 else (*mix((-4.08, -4.82), loc(s, "woman", -.24, .16, 0)[:2], s.ease(.5, 1.5)), .62 * s.ease(.5, 1.5)), cam=((-3.4, -2.05, 1.45), (-3.50, -5.3, .66), 31), feel="She shows him her hand: there is nothing left to pay with. They do not wait for the rest."),
    dict(id="34-hasnt-answered", ph=GONE, wait=.5, say=[("farmer", "He hasn’t answered you.", .5), ("joel", "I heard you. You had leave to dig.", .4)], to=["joel", "farmer"], first="joel", cam=((2.60, -4.0, 1.62), (.05, -.6, 1.16), 40), feel="He thinks a step has been missed out. He is trying to help. Joel is as courteous as before.", ov=lambda s: dict(witness=None, witness2=None, farmer=dict(right=arm(s, "farmer", 1, (.40, .46, 1.30), inout(s, .3, 3.6), (.15, 1, .2), (-.4, 0, .9), .1), lean=4))),
    dict(id="35-gave-us-the-ground", ph=GONE, say=[("farmer", "I said he gave us the ground.", 1.2)], to=["joel"], first="joel", cam=((-.1, 1.1, 1.50), (.02, -3.0, 1.16), 35), feel="Joel has already turned to the landowner's side, to the next thing. The farmer is speaking to the side of his head.", ov=lambda s: dict(joel=dict(look=turn(s, (0, "farmer"), (.2, (-3.5, -2.5, 1.2))), twist=20 * s.ease(.2, 1)), abiah=dict(look=turn(s, (0, "farmer"), (1.8, (1.0, -2, .4)))))),
    dict(id="36-abiah", ph=GONE, wait=1.0, say=[("farmer", "Abiah. You asked him to come up here.", .9)], to=["abiah"], first="joel", cam=((.80, -1.62, 1.50), (1.45, -3.1, 1.48), 60), feel="A real question, to a man by his name. There is still a chance in it.", ov=lambda s: dict(joel=None, abiah=None, farmer=dict(look=turn(s, (0, "joel"), (.3, "abiah")), brow=.5))),
    dict(id="37-leans-in", ph=GONE, wait=2.2, say=[("abiah", "Mind the step.", .6)], to=["old_witness"], first="farmer", cam=((.92, -2.10, 1.24), (.60, -.05, 1.10), 60), feel="He has heard it. He leans in as if to answer. Then he turns to the old man instead.", ov=lambda s: dict(abiah=dict(lean=6 + 12 * s.ease(.3, 1.3), look=turn(s, (0, "farmer"), (1.9, "old_witness")), twist=-14 * s.ease(2.0, 2.8), left=under_elbow(s, s.ease(2.2, 3.0))), old_witness=dict(right=H(tuple(mix((.20, .09, .84), (.13, .28, 1.0), s.ease(1.9, 2.7))), .3) if s.t > 1.9 else None))),
    dict(id="38-your-case", ph=GONE, wait=2.8, say=[("abiah", "Your case.", .9)], to=["petitioner"], first="old_witness", cam=((1.95, -3.40, 1.50), (.62, -.10, .92), 38), feel="Down he goes, held politely by the elbow. The hand that held him opens to the next man.",
         ov=lambda s: dict(farmer=None, witness=None, witness2=None, old_witness=dict(at=tuple(mix((1.34, -.30), (1.55, -1.0), s.ease(.9, 2.3))), level=float(STEP + (S.z(1.5, -1) - STEP) * s.ease(1.0, 1.6)), face=float(-80 + 240 * s.ease(.1, 1.2)), look=turn(s, (0, (1.45, -.9, .1)), (2.0, "farmer")), lean=10, right=H((.17, .26, 1.0), .3) if s.t < 1.8 else None, feet=[(-.07, .12 * inout(s, .9, 1.6), .08 * inout(s, .9, 1.4, .25), 0), (.07, .0, .0, 0)]),
                           abiah=dict(lean=18 - 11 * s.ease(1.8, 2.8), twist=-14 * (1 - s.ease(1.8, 2.8)), look=turn(s, (0, "old_witness"), (2.2, "petitioner")), left=under_elbow(s, 1) if s.t < 1.7 else H(tuple(mix(unturn(s, "abiah", under_elbow(s, 1)[0]), OPEN_L["to"], s.ease(1.7, 2.5))), .1, (OPEN_L["d"], OPEN_L["p"]))), petitioner=dict(look="abiah"))),
    dict(id="39-goes-around-him", ph={**GONE, "old_witness": dict(walk=dict(path=[(1.6, -1.2), (1.9, -2.5), (2.1, -3.5)], v=.7, t0=0), lean=7)}, secs=5.0, first="abiah", cam=((.55, 1.75, 1.72), (1.55, -3.2, 1.05), 35), feel="The farmer has not understood that it is over. The next man steps round him with a small apology of the shoulders.",
         ov=lambda s: dict(petitioner=dict(walk=dict(path=[(3.75, -5.0), (3.25, -3.6), (2.7, -2.3), (1.6, -1.85), (.55, -1.95)], v=.95, t0=0), face=(.5, 0), look="abiah"), farmer=dict(look=turn(s, (0, "abiah"), (2.6, "petitioner"), (3.7, "joel"))), witness=dict(look="farmer"), witness2=dict(look="farmer"), old_witness=dict(look="farmer"))),
    dict(id="39b-takes-up-his-staff", ph={**{k: v for k, v in GONE.items() if k not in ("petitioner", "landowner", "landowner_man", "joel", "abiah")}, "farmer": dict(at=(1.30, -4.83), face=(-.23, .17)), "old_witness": dict(at=(-.1, -6.3), face=(1.1, -4.8), lean=7), "witness": dict(at=(-.75, -6.75), face=(1.1, -4.8)), "witness2": dict(at=(-.15, -7.2), face=(1.1, -4.8))}, secs=3.8, first="farmer", staff=lambda s: staff_line(take_up(s)), cam=((3.45, -2.55, 1.35), (1.10, -4.65, .74), 28),
         feel="The thing he laid down so carefully. The old men wait for him and look somewhere else.", ov=lambda s: dict(farmer=dict(lay_body(s, take_up(s)), look=(1.6, -4.0, .1) if s.t < 2 else turn(s, (0, (1.6, -4.0, .1)), (2.2, "old_witness"))), witness=dict(look=(-6, -10, 1.2)), petitioner2=None)),
    dict(id="40-they-leave", ph={**line(OFF, .8, 2.6, (("farmer", 0, 0), ("old_witness", 1.1, .55), ("witness", 2.2, -.4), ("witness2", 2.9, .4))), **J, "petitioner": dict(at=(.45, -1.95), face=(.4, 0)), "petitioner2": WAIT["petitioner2"], **EDGE, "landowner": dict(at=(-1.9, 1.6), face=300, look="landowner_man"), "landowner_man": dict(at=(-2.6, 2.1), face=120, look="landowner", carry="cloak_right")}, secs=7, ass=0, cam=lambda s: ((-10.5, -6.0, 1.62), (-10.5 + 10 * math.sin(math.radians(76 + 10 * s.u)), -6.0 + 10 * math.cos(math.radians(76 + 10 * s.u)), 1.05), 32), card="And his sons walked not in his ways, but turned aside after lucre,",
         feel="Nobody speaks. Behind them the brothers lean in, each with one ear, to the next man.", ov=lambda s: {"man#3": None, "farmer": dict(nod=9), "witness": dict(nod=7, yaw=-60 * inout(s, 1.5, 3)), "witness2": dict(nod=5), "joel": dict(lean=12, look="petitioner"), "abiah": dict(lean=14, look="petitioner")}),
    dict(id="41-road-north", ph=line(OFF, 1.05, 37.0, (("farmer", 0, 0), ("old_witness", 1.1, .55), ("witness", 2.2, -.4), ("witness2", 2.9, .4))), secs=7, cam=lambda s: ((-18.5, -15.6, 1.75), (-37.3, -8.8, 1.10), 38), card="and took bribes, and perverted judgment.", ref="1 SAMUEL 8:3", feel="The way they came. The old man's hand is not on anyone's shoulder now; the farmer has his by the arm.",
         ov=lambda s: dict(old_witness=dict(look=None, nod=9), farmer=dict(nod=8))),
    dict(id="42-title", ph=line(OFF, 1.05, 62.0, (("farmer", 0, 0), ("old_witness", 1.1, .55), ("witness", 2.2, -.4), ("witness2", 2.9, .4))), secs=6, cam=lambda s: ((-34, -34, 11 + 1.5 * s.u), (-50, 14, 0), 32), title=("KINGS OF ISRAEL", "Season 1 · Give Us a King"), feel="Four men on a pale road, and a great deal of country."),
]
C["petitioner3"] = dict(C["man"], H=1.66, cloth=(.30, .24, .17), cloak=(.21, .16, .11), wrap=None)
_txt = " " + " ".join(S.norm(open(S.SCRIPT, encoding="utf-8").read()).split()) + " "
for q in SHOTS: q.update({k: v for k, v in K.items() if k not in q}, play=play); [None for x in [q.get("card"), q.get("ref"), *q.get("title", ())] if x and not (" ".join(S.norm(x).split()) in _txt) and sys.exit("not in the script: " + x)]; assert len(q.get("to", ())) == len([x for x in q.get("say", ()) if x[0] != "narrator"]), ("who is each line said to?", q["id"])
if "list" not in sys.argv: villagers()
S.run("beersheba/hearing", SHOTS)
