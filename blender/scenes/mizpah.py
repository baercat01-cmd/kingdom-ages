"""Episode 1: Mizpah, twenty years after the Ark was taken (script lines 415-433). The offering is seen from behind Samuel; the lamb is never shown in detail."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets"))
import stage as S, people as P, math
from people import A
import random
S.load("mizpah_and_the_stone.blend", hide=("Samuel", "Raiser", "Israelite", "Lamb", "Ephraim_elder", "Philistine", "DAY2", "STONE_1038", "Altar_fire"), keep=("STONE_1056_new", "SET_the_stone"), ground=("Mizpah_hill", "Summit_bedrock", "Stone_ridge"), scatter=((-38, 0, 24), (4, -72, 10), (-3, 1200, 14)))
AL = (-42., 0.); ST = (-4., 1200.); KN = ["man", "elder", "young_man", "woman", "man", "maiden", "soldier"]


def crowd(m, s, n=34, x0=-37.6, look=None, seed=3, arms=0., sit=False, kneel=0):
    q = random.Random(seed); pts = [(x0 + 1.05 * r + q.uniform(-.25, .25), -5.2 + 1.15 * i + .5 * (r % 2) + q.uniform(-.2, .2)) for r in range(9) for i in range(10)][:n]
    for i, (x, y) in enumerate(pts):
        w = f"{KN[i % len(KN)]}#{100 + i}"; lk = look or (*AL, 1.6); up = arms * (i % 3 == 0); hd = S.toward((x, y), lk); g = S.z(x, y); kw = {}
        if up: kw = {k: (A(x, y, g) + P.Rz(-hd) @ A(sd * .27, .34, .8 + .72 * up + .04 * math.sin(s.t * 3 + i)), .05, (A(0, 0, 1), P.Rz(-hd) @ A(0, 1, 0))) for k, sd in (("left", -1), ("right", 1))}
        S.act(m, s, w, (x, y), face=hd, look=lk, sit=.08 if sit else None, feet=[(-.14, .55, 0, 0), (.16, .62, 0, 0)] if sit else None, mouth=(.5 + .5 * math.sin(s.t * 7 + i)) * .7 * (arms > 0), **kw) if sit else S.act(m, s, w, (x, y), face=hd, look=lk, mouth=(.5 + .5 * math.sin(s.t * 7 + i)) * .7 * (arms > 0), **kw)


def figurines(m, s):
    p = (1.0, -73.2); g = S.z(*p); hit = s.t - 2.1; h = 1.25 - 4.9 * max(0, s.t - 1.6) ** 2
    S.act(m, s, "woman#61", p, face=200, look=(.75, -73.9, max(.1, h)), nod=8, left=(A(.90, -73.55, g + 1.18), .6 - .5 * s.ease(1.5, 1.7)), right=(A(.72, -73.55, g + 1.18), .6 - .5 * s.ease(1.5, 1.7)))
    S.act(m, s, "man#62", (-.7, -74.3), face=60, look=(.75, -73.9, .1), right=(S.local("man#62", .18, .3, .95, s) if "man#62" in s.at else None, .8) if 0 else None)
    S.act(m, s, "child#63", (1.9, -73.4), face=230, look=(.75, -73.9, .1)); S.act(m, s, "old_witness", walk=dict(path=[(-3.2, -78), (-1.4, -75.6)], v=.7), look=(.75, -73.9, .4))
    c = (.33, .19, .11); g2 = S.z(.81, -73.7)
    if hit < 0: b = A(.81, -73.7, g2 + max(.10, h if s.t > 1.6 else 1.25)); m.loft([b - A(0, 0, .09), b - A(0, 0, .02), b + A(0, 0, .03), b + A(0, 0, .06)], [.030, .022, .030, .018], c, 1); m.ball(b + A(0, 0, .085), A(.02, .02, .025), c, 1)      # a clay figure a hand long
    for i in range(9): a = i * 2.4; d = .05 + .035 * i * (min(1, max(0, hit) * 4)); m.ball((.81 + d * math.cos(a), -73.7 + d * math.sin(a), g2 + .015), A(.028, .018, .012), c, 1, n=6) if hit >= 0 or i > 4 and i < 0 else None


def fast(m, s):
    crowd(m, s, 30, x0=-24, look=(-29, 0, .6), seed=8, sit=True); u = s.ease(.6, 2.0); p = (-29, .6); g = S.z(*p); S.act(m, s, "samuel_prime", p, face=100, look=(-28.4, .4, .2), nod=8, left=(A(-28.62, .42, g + 1.02), .4), right=(A(-28.62, .66, g + 1.0), .4)); tilt = P.Rz(0) @ A([math.cos(1.6 * u), 0, math.sin(1.6 * u)], [0, 1, 0], [-math.sin(1.6 * u), 0, math.cos(1.6 * u)])
    P.jar(m, A(-28.60, .54, g + 1.0), tilt, .62)
    if u > .6: w = [A(-28.40 + .25 * q - .0 * q, .54, g + 1.02 - 1.02 * q * q) for q in (0, .3, .6, .85, 1)]; m.loft(w, [.012, .016, .014, .012, .02], (.30, .34, .36), 1); m.ball((-28.15, .54, g + .005), A(.34, .26, .008) * s.ease(1.6, 4), (.10, .08, .06), 1)


def pressing(m, s): crowd(m, s, 40, arms=.6 + .4 * s.u, look=(-40.2, .2, 1.5)); S.act(m, s, "ephraim_prime", (-38.7, .15), face=270, look=(-40.4, .3, 1.55), lean=10, left=(A(-39.05, -.12, S.z(-39, 0) + 1.15), .1), right=(A(-39.08, .40, S.z(-39, 0) + 1.12), .1)); S.act(m, s, "samuel_prime", (-40.4, .3), face=90, look=(-38.7, .15, 1.5))
def line(m, s):
    for i in range(30): x, y = -500 + 4.2 * (i % 3) + 1.2 * math.sin(i * 5.1), -20 + 1.45 * i; P_ = [(x, y), (x + 60, y)]; S.act(m, s, f"philistine#{20 + i}", walk=dict(path=P_, v=1.3)); a = S.local(f"philistine#{20 + i}", .24, .18, 0, s); P.rod(m, a + A(0, 0, .2), a + A(.05, 0, 2.15), .02)


def offering(m, s):
    g = S.z(*AL); [P.rod(m, A(AL[0] + a, AL[1] - .55, .86 + .06 * j), A(AL[0] + a + .04, AL[1] + .55, .88 + .06 * j), .05) for j in range(2) for a in (-.45, -.15, .15, .45)]; [m.ball(A(AL[0] + x, AL[1] + y, z), A(*r), (.60, .55, .46), 1, n=14) for x, y, z, r in ((.02, -.02, 1.06, (.15, .33, .13)), (.03, -.40, 1.05, (.075, .12, .075)))]      # the lamb, whole, small on the wood; the fire is just taking
    S.flame(m, s, *AL, .95, .7 + .7 * s.u, 200, "altar", logs=False); p = (-40.35, 0); w = .05 * math.sin(s.t * 1.7)
    S.act(m, s, "samuel_prime", p, face=270, nod=-20 - 4 * s.u, lean=-4, mouth=.6, left=(A(-40.62, -.46, 1.86 + w), 0., (A(0, 0, 1), A(-1, 0, 0))), right=(A(-40.62, .46, 1.88 + w), 0., (A(0, 0, 1), A(-1, 0, 0)))); crowd(m, s, 20, x0=-38.6, look=(*AL, 1.4), seed=5)


def thunder(m, s): u = s.ease(1.0, 1.7); crowd(m, s, 40, x0=-37.8, look=tuple(S.mix((-42, 0, 1.4), (-60, 0, 22), u)), arms=0); S.act(m, s, "ephraim_prime", (-38.8, .5), face=270, look=tuple(S.mix((-42, 0, 1.4), (-60, 0, 22), u)), mouth=.4 * u); S.flame(m, s, *AL, .95, 1.4, 220, "altar", logs=False)
def breaks(m, s):
    q = random.Random(2)
    for i in range(24): x, y, a = -470 + q.uniform(-14, 10), -18 + 1.6 * i + q.uniform(-.6, .6), q.uniform(-.35, .35); S.act(m, s, f"philistine#{20 + i}", walk=dict(path=[(x, y), (x - 60, y + 60 * a)], v=3.3 + q.uniform(0, 1.)), lean=16)
    for i in range(16): x, y = -448 + q.uniform(-6, 12), -16 + 2.2 * i; S.act(m, s, f"{'soldier' if i % 2 else 'man'}#{70 + i}", walk=dict(path=[(x, y), (x - 70, y)], v=3.7), lean=14, mouth=.8)


def stone(m, s, close=False):
    g = S.z(ST[0] + .8, ST[1]); hw = s.ease(.4, 1.4) if not close else 1.
    S.act(m, s, "samuel_prime", (ST[0] + .74, ST[1] - .05), face=270, look=(ST[0], ST[1], 1.0) if not close else tuple(S.mix((ST[0], ST[1], 1.0), (ST[0] - 1.5, ST[1] - 3, 1.7), s.ease(2.6, 3.6))), lean=4, right=(S.mix(A(ST[0] + .52, ST[1] + .18, g + .8), A(ST[0] + .20, ST[1] + .08, g + 1.12), hw), 0., (A(-.35, 0, .94), A(-1, 0, 0))))
    for i, (dx, dy) in enumerate(((-.62, -.55), (-.75, .45), (.15, -1.05))): S.act(m, s, f"man#{80 + i}", (ST[0] + dx, ST[1] + dy), face=(ST[0], ST[1]), look=(ST[0] + .7, ST[1], 1.5) if s.t > 1.2 else (ST[0], ST[1], .8), lean=8 * (1 - s.ease(1, 2)))
    if not close: [S.act(m, s, f"{KN[i % 7]}#{140 + i}", (ST[0] - 4.2 + .95 * i, ST[1] - 3.6 - .8 * (i % 3)), face=(ST[0], ST[1]), look=(ST[0], ST[1], 1.2)) for i in range(11)]


SHOTS = [dict(id="M1-figurines", light="grey", cam=((.2, -76.6, 1.15), (.9, -73.5, .85), 38), play=figurines, secs=4),
         dict(id="M2-fasting", light="grey", cam=lambda s: ((-32.4, -1.7 + .3 * s.u, 1.5), (-27.0, .8, .75), 32), play=fast, secs=4.5),
         dict(id="M3-do-not-stop", light="grey", cam=lambda s: ((-41.2, -1.35, 1.62), (-38.0, .35, 1.38), 32 + 5 * s.u), play=pressing, say=[("ephraim_prime", "Do not stop crying out / to the LORD our God for us, / that he may save us from the hand of the Philistines!", .5)]),
         dict(id="M4-the-line", light="grey", cam=((-60, 0, 2.2), (-500, 0, 1.0), 900), play=line, secs=3.5),
         dict(id="M5-offering", light="grey", cam=lambda s: ((-38.2 - .2 * s.u, 1.1, 1.7), (-41.3, .15, 1.5), 28), play=offering, secs=4.5),
         dict(id="M6-thunder", light="grey", cam=((-41.0, 2.6, .9), (-37.6, -.4, 1.65), 28), play=thunder, secs=4),
         dict(id="M7-line-breaks", light="grey", cam=((-60, 0, 2.2), (-468, 0, 1.0), 800), play=breaks, secs=4),
         dict(id="M8-stone", light="late", cam=lambda s: ((ST[0] + 5.6, ST[1] + 3.8 - .5 * s.u, 1.7), (ST[0] - .2, ST[1] - .3, .95), 35), play=stone, secs=3.5),
         dict(id="M9-hitherto", light="late", cam=lambda s: ((ST[0] - .55, ST[1] + 2.0, 1.42), (ST[0] + .52, ST[1] + .02, 1.32), 46), play=lambda m, s: stone(m, s, True), say=[("samuel_prime", "Hitherto hath the LORD helped us.", 1.8)])]
S.run("mizpah", SHOTS)
