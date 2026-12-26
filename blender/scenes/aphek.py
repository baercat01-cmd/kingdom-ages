"""Episode 1: the old man's memory, the camp near Aphek (script lines 320-336). He tells it; nobody in it speaks. The Ark is the locked covered prop, never uncovered, never glowing."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets"))
import stage as S, people as P, random, math, numpy as np
from people import A
S.load("aphek_israelite_camp.blend", hide=("CROWD_camp", "ARK_arrives", "PLAIN_", "Wounded", "Man", "Carrier"), ground=("Plain", "Spur_and_slope"), scatter=((-60, -14, 24), (26, 0, 30), (-1200, 0, 25)))
S.prop("ark_v1.blend", ("Ark hidden form (chest + cherubim)", "Ark cloth", "Ark pole S", "Ark pole N", "Torus", "Torus.001", "Torus.002", "Torus.003"), "Ark"); V = "manasseh (telling it)"
WM = (-34.4, -8.2)                                                 # the wounded man's mat


def ark(m, s, x, y=0., carried=True, tip=(0, 0), g=None):
    g = S.z(x, y) if g is None else g; S.put("Ark", x, y, g + (1.02 if carried else .92), 0, tip)


PITS = [tuple(o.matrix_world.translation[:2]) if max(abs(v) for v in o.location) > 1 else tuple(np.mean([(o.matrix_world @ v.co)[:2] for v in o.data.vertices], 0)) for o in S.sc.objects if o.type == "MESH" and "ire" in o.name and "Phil" not in o.name]
def clear(c): return all(math.dist(c, f) > .95 for f in PITS)          # nobody stands in a fire


def crowd(m, s, pts, look, shout=0., seed=0, kinds=("man", "soldier", "young_man")):
    for i, (x, y) in enumerate(pts):
        n = f"{kinds[(i + seed) % len(kinds)]}#{i + 1 + seed}"; up = shout * (.7 + .3 * S.math.sin(i * 7.7)); hd = S.toward((x, y), look); g = S.z(x, y); arms = {}
        if up > .05 and i % 3 != 1: w = .06 * S.math.sin(s.t * 6 + i); r = A(x, y, g) + P.Rz(-hd) @ A(.26, .16, .8 + (1.15 + w) * up); arms["right"] = (r, .8 * (i % 2), (A(0, 0, 1), P.Rz(-hd) @ A(0, 1, 0)))
        if up > .05 and i % 3 != 0: l = A(x, y, g) + P.Rz(-hd) @ A(-.26, .16, .8 + 1.1 * up); arms["left"] = (l, .8 * (i % 2), (A(0, 0, 1), P.Rz(-hd) @ A(0, 1, 0)))
        S.act(m, s, n, (x, y), face=hd, look=(*look, 1.3), mouth=.9 * up, nod=-10 * up, **arms)


def carry(m, s):                                                   # two men bringing a third up the slope between them
    p, v = [(-66, 8.6), (-56, 11.6)], .55
    for i, (n, o) in enumerate((("manasseh_young", -.42), ("man#3", .42))): S.act(m, s, n, walk=dict(path=[(p[0][0] + o * -.25, p[0][1] + o), (p[1][0] + o * -.25, p[1][1] + o)], v=v), lean=12, nod=8)
    d = v * s.t; q, hd = S.along(p, d); g = S.z(*q); a, b = (A(*s.at["manasseh_young"][:2], 0), A(*s.at["man#3"][:2], 0)); up = lambda c: A(c[0], c[1], S.z(c[0], c[1]) + 1.36)
    S.act(m, s, "soldier#9", q, face=hd, lean=20, nod=34, feet=S.steps(d * .8, .4, .03), left=(up(a), .4), right=(up(b), .4), bob=-.10, mouth=0)
    for i, (x, y, w) in enumerate(((-68.5, 12.4, .4), (-72, 7.2, .5))): S.act(m, s, f"soldier#{20 + i}", walk=dict(path=[(x, y), (x + 12, y + 2)], v=w), lean=14, nod=20)
    S.put("Ark", 0, 0, -500)


def elders(m, s):
    P5 = [(17.0, 12.0), (15.6, 13.0), (16.2, 10.6), (18.4, 13.2), (18.2, 10.7)]; N = ["elder#31", "elder#32", "elder#33", "elder#34", "elder#35"]; k = int(s.t / 2.6) % 3
    for i, (n, q) in enumerate(zip(N, P5)):
        c = (17, 12) if i else (16, 10.6); tk = (k == i); hd = S.toward(q, c); g = S.z(*q); kw = {}
        if tk: h = .10 * S.math.sin(s.t * 3); kw = dict(right=(A(*q, g) + P.Rz(-hd) @ A(.22, .42, 1.05 + h), .1, (P.Rz(-hd) @ A(0, 1, .2), A(0, 0, 1))), mouth=max(0, S.math.sin(s.t * 13)) * .6)
        S.act(m, s, n, q, face=hd, look=(*P5[k], 1.5) if k != i else (*c, 1.4), **kw)
    S.put("Ark", 0, 0, -500)


def arrive(behind=False):
    def play(m, s):
        v = .85; x = (40 if not behind else 36) - v * s.t; ark(m, s, x)
        for i, (dx, sd) in enumerate(((-1.2, -1), (-1.2, 1), (1.2, -1), (1.2, 1))):
            n, y = f"man#{60 + i}", sd * .62; px = x + dx; g = S.z(px, y); h = (A(px - .10, sd * .42, g + 1.50), .9, (A(-1, 0, .1), A(0, 0, -1)))     # walking west, so south is on the left
            S.act(m, s, n, walk=dict(path=[(x + dx + v * s.t, y), (x + dx - 40, y)], v=v), **({"right" if sd < 0 else "left": h}))
        for i, sd in enumerate((-1, 1)): S.act(m, s, f"priest#{1 + i}", walk=dict(path=[(x + .4 + v * s.t, sd * 1.75), (x - 40, sd * 1.75)], v=v), nod=-3)
        q = random.Random(4); pts = [(x_ + q.uniform(-.4, .4), sd * (3.5 + r * 1.0 + q.uniform(-.2, .2))) for sd in (-1, 1) for r in range(2) for x_ in range(22 if not behind else 12, 44 if not behind else 36, 3)]; pts = [c for c in pts if clear(c)]; crowd(m, s, pts, (x, 0), s.ease(1.5, 4) * .8)
    return play


def shout(wide=False):
    def play(m, s):
        x = 22.; ark(m, s, x, 0) if wide else S.put("Ark", 0, 0, -500); up = s.ease(.8, 1.6); q = random.Random(9)
        if wide:
            pts = [(x + r * S.math.cos(a), r * S.math.sin(a)) for r in (4.2, 5.4, 6.6, 8.0, 9.6) for a in [i * 6.283 / int(r * 2.6) + r for i in range(int(r * 2.6))] if not (abs(a % 6.283 - 1.571) < .16 * 5 / r)]; pts = [c for c in pts if clear(c)]; crowd(m, s, pts, (x, 0), up)
            for i, (dx, sd) in enumerate(((-1.2, -1), (-1.2, 1), (1.2, -1), (1.2, 1))): S.act(m, s, f"man#{60 + i}", (x + dx, sd * .62), face=270)
            return
        # the young man, and beside him a wounded man trying to get up off his mat
        S.act(m, s, "manasseh_young", (-32.7, -7.7), face=108, look=(0, 0, 1.5), mouth=.9 * up, nod=-8 * up, left=(A(-32.45, -7.42, S.z(-32, -7) + .9 + 1.0 * up), .7), right=(A(-32.55, -7.98, S.z(-32, -7) + .9 + 1.05 * up), .7))
        u = s.ease(1.6, 4.5); g = S.z(*WM); S.act(m, s, "soldier#9", WM, face=80, sit=.02 + .22 * u, lean=-34 + 50 * u, look=(0, 0, 1.4), nod=-10, feet=[(-.12, .72 - .34 * u, 0, 0), (.15, .80, 0, 0)], left=(A(WM[0] - .15, WM[1] + .42, g + .06), .1), right=(A(WM[0] + .45 + .3 * u, WM[1] - .25, g + .35 + .75 * u), .1))
        crowd(m, s, [(-38.2 - i * .7, -5.0 - (i % 4) * 1.35) for i in range(9)], (0, 0), up, 40)
    return play


def left_behind(m, s):                                             # the same wounded man when the army breaks: they run past him, and nobody stops
    g = S.z(*WM); S.put("Ark", 0, 0, -500); r = s.ease(.5, 2.0); S.act(m, s, "soldier#9", WM, face=186, sit=.10, lean=10 - 6 * r, look=(-33.2 + 2 * s.u, -13, 1.5), feet=[(-.12, .62, 0, 0), (.15, .78, 0, 0)], left=(A(WM[0] + .38, WM[1] - .10, g + .06), .1), right=(A(WM[0] - .22, WM[1] - .60, g + .45 + .50 * r), 0.), mouth=.5 * r)
    for i in range(11): y = -9.6 - (i % 3) * 1.05 - .3 * (i % 2); x = -47 - i * 1.9; S.act(m, s, f"soldier#{50 + i}", walk=dict(path=[(x, y), (x + 60, y + .5)], v=3.4 + .25 * (i % 3)), lean=16, nod=-4)


def taken(m, s):                                                   # it tips as the men under it fall; then other hands take the poles
    X = -1200.; g = S.z(X, 0); u = s.ease(.4, 1.5); lift = s.ease(3.6, 5.4); S.put("Ark", X, 0, g + 1.02 - .50 * u + .52 * lift, 0, (24 * u * (1 - lift), 9 * u * (1 - lift)))
    for i, (dx, sd) in enumerate(((-1.2, -1), (1.2, -1), (-1.2, 1), (1.2, 1))):
        fall = s.ease(.1 + .3 * i, 1.0 + .3 * i); p = (X + dx, sd * .62); S.laid(m, (p[0], p[1], g), P.Rx(-sd * 84 * fall) if sd > 0 else P.Rx(-84 * sd * fall), lambda q, i=i, p=p: S.act(q, s, f"man#{60 + i}", p, face=270, nod=20 * fall, blink=fall), shift=(0, sd * .5 * fall, .12 * fall))
    c = s.ease(2.0, 3.4)
    for i, (dx, sd) in enumerate(((-1.35, -1), (1.35, -1), (-1.35, 1), (1.35, 1))):
        y = sd * (3.4 - 2.55 * c); S.act(m, s, f"philistine#{1 + i}", walk=dict(path=[(X + dx, sd * 3.4), (X + dx, sd * .85)], t0=2.0, v=1.6), face=180 if sd > 0 else 0, lean=26 * s.ease(3.0, 3.6) * (1 - .8 * lift), look=(X, 0, .8), left=(A(X + dx - .12, sd * .42, g + .92 + .52 * lift), .9) if s.t > 3.4 else None, right=(A(X + dx + .12, sd * .42, g + .92 + .52 * lift), .9) if s.t > 3.4 else None)


SHOTS = [
    dict(id="A1-carried", light="late", cam=((-54.2, 13.6, 1.45), (-64.5, 9.0, 1.05), 45), play=carry, say=[(V, "We lost about four thousand men.", 1.0)], secs=5),
    dict(id="A2-elders", light="late", cam=lambda s: ((12.6 + .4 * s.u, 7.2, 1.55), (16.9, 11.9, 1.3), 38), play=elders, say=[(V, "And the elders said, / \"Why has the LORD struck us down today / before the Philistines?", .5)]),
    dict(id="A3-ark-comes", light="late", cam=lambda s: ((29.5 - .85 * s.t, -1.1, 1.55), (40 - .85 * s.t, 0, 1.3), 35), play=arrive(), say=[(V, "Let us bring the Ark of the covenant of the LORD / to us from Shiloh, / so that it may come among us / and save us from the hand of our enemies.", .6)]),
    dict(id="A4-behind-the-priests", light="late", cam=lambda s: ((41.5 - .85 * s.t, -.5, 1.75), (30 - .85 * s.t, .1, 1.3), 35), play=arrive(True), secs=4.5),
    dict(id="A5-young-man", light="late", cam=((-29.4, -9.3, 1.3), (-33.3, -7.85, 1.12), 34), play=shout(), secs=5, exposure=.6),
    dict(id="A6-shout", light="late", cam=lambda s: ((22 - 1.2 * s.u, -15.5, 4.4), (22, 0, 1.0), 30), play=shout(True), say=[(V, "We shouted so loud / the ground rang.", 1.0)]),
    dict(id="A7-left-behind", light="grey", cam=((-33.5, -13.4, 1.15), (-34.5, -8.2, .72), 38), play=left_behind, say=[(V, "When the Philistines fought us again, / thirty thousand of our foot soldiers fell.", .5)], secs=5.5, exposure=.7),
    dict(id="A8-taken", light="grey", cam=lambda s: ((-1194.6, 3.9, 1.35), (-1200, 0, .85), 40), play=taken, say=[(V, "Both Eli's sons were killed, / Hophni and Phinehas. / And the Philistines took the Ark.", 1.0)], secs=6.5)]
S.run("aphek", SHOTS)
