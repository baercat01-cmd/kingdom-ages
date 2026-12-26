"""Episode 1: the pictures inside Samuel's "He will take" (script lines 700-722): the young man running ahead of the chariot, and the official at the edge of the farmer's own strip, above the well. The woman at the royal trough is in royal_kitchen.py."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets"))
import stage as S, people as P, animals as N, math, numpy as np
from people import A
S.load("farmer_valley_v2.blend", ground=("Ground", "Ground_near", "Land"), scatter=(), looks=False); RUNNER = "son"; P.SPEC["son"] = dict(P.SPEC["young_man"], cloth=(.40, .29, .14))      # dressed as in Ramah's yard (ramah_play.py)


def chariot(m, s, path, v, d0=0.):
    """A light two-wheeled chariot, two small horses and a driver, d0 + v t metres along the path."""
    d = d0 + v * s.t; q, hd = S.along(path, d); B = P.Rz(-hd); g = S.z(*q); L = lambda r, f, u: A(*q, g) + B @ A(r, f, u); wood, hide = (.20, .125, .07), (.36, .22, .13); jolt = .018 * math.sin(s.t * 23)
    for sd in (-1, 1):
        c = L(sd * .62, 0, .47); a = [d / .47 + i * math.pi / 3 for i in range(6)]; ring = [c + B @ A(0, .45 * math.cos(x), .45 * math.sin(x)) for x in [i * 6.2832 / 30 for i in range(31)]]
        m.loft(ring, [.024] * 31, wood, 1, B[:, 0], 8, 1); m.loft([c - B @ A(.07, 0, 0), c + B @ A(.07, 0, 0)], [.055, .055], wood, 1, (0, 0, 1), 12, 2); [P.rod(m, c, c + B @ A(0, .44 * math.cos(x), -.44 * math.sin(x)), .013, wood) for x in a]
    P.rod(m, L(-.66, 0, .47), L(.66, 0, .47), .026, wood); arc = [(math.sin(x) * .47, .02 + math.cos(x) * .50) for x in [math.radians(-100 + i * 20) for i in range(11)]]
    m.loft([L(0, -.05, .53 + jolt), L(0, -.05, .57 + jolt)], [(.47, .44)] * 2, wood, 1, B[:, 0], 24, 2)
    V = [L(x, y, h + jolt) for h in (.56, .82, 1.14) for x, y in arc]; F = [(j * 11 + i, j * 11 + i + 1, j * 11 + i + 12, j * 11 + i + 11) for j in range(2) for i in range(10)]; m.add(np.array(V + [p + B @ A(0, -.02, 0) for p in V]), F + [tuple(33 + k for k in f[::-1]) for f in F], hide, 1); m.loft([L(x, y, 1.15 + jolt) for x, y in arc], [.019] * 11, wood, 1, (0, 0, 1), 8, 2)
    m.loft([L(0, .1, .50), L(0, 1.2, .56), L(0, 2.3, 1.08)], [.034, .032, .028], wood, 1, B[:, 0], 10, 5); P.rod(m, L(-.62, 2.42, 1.33), L(.62, 2.42, 1.33), .026, wood)
    for i, sd in enumerate((-1, 1)):
        o = L(sd * .44, 2.12, 0); r = N.donkey(m, o[:2], hd, S.z(*o[:2]) + .03 * abs(math.sin(d * 2.6 + i)), walk=d + .5 * i, size=1.3, horse=True, gait=1.25, coat=("bay", "black")[i], look=sd * 4, sway=s.t * 5, ears=28); P.rope(m, [r["muzzle"], L(sd * .30, 1.3, 1.45), L(sd * .10, .50, 1.22 + jolt)], .008)
    S.act(m, s, "soldier#5", tuple(L(0, -.02, 0)[:2]), face=hd, level=g + .57 + jolt, lean=9, look=0, left=(L(-.10, .46, 1.20 + jolt), .9), right=(L(.10, .46, 1.20 + jolt), .9), feet=[(-.13, .10, 0, 0), (.13, -.12, 0, 0)])


ROAD = [(-52, -13.5), (0, -11.5), (52, -14)]; V_ = 4.6
def run(m, s):
    d = 14.8 + V_ * s.t; q, hd = S.along(ROAD, d); w = 2 * math.pi * d / 2.2; loc = lambda r, f, u: A(*q, S.z(*q)) + P.Rz(-hd) @ A(r, f, u); L = 2.2; f = []
    for sd, o in ((-1, 0), (1, .5)):               # a running step: off the ground between footfalls
        p = (d / L + o) % 1
        if p < .32: u = p / .32; f.append((sd * .07, .36 - .72 * u, .05 * u * u, 40 * u * u))
        else: u = (p - .32) / .68; f.append((sd * .07, -.36 + .72 * S.ez(u, .1, .95), .05 + .34 * math.sin(math.pi * u), 60 * (1 - u) ** 2 - 12 * u))
    S.act(m, s, RUNNER, q, face=hd, lean=13, nod=-14 + 3 * math.sin(w * 2), yaw=5 * math.sin(s.t * 2.1), feet=f, bob=-.05 + .035 * math.sin(w * 2 + .6), mouth=.55 + .3 * math.sin(s.t * 9), brow=-.4, left=(loc(-.20, .16 + .20 * math.sin(w), 1.02 + .07 * math.sin(w)), .8), right=(loc(.20, .16 - .20 * math.sin(w), 1.02 - .07 * math.sin(w)), .8)); chariot(m, s, ROAD, V_, d0=9.2)


EDGE = [(-21.5, 27.5), (-13.5, 19.5)]
def official(m, s):                                  # he walks the edge of the strip, the scribe a step behind marking a potsherd; past them, the well
    S.act(m, s, "elder#71", walk=dict(path=EDGE, v=.75), face=165, look=tuple(S.mix((-22, 32, .2), (0, 0, .9), s.ease(2.6, 4.0)))); b = [(x - .5, y + 1.25) for x, y in EDGE]; c, hd = S.along(b, .75 * s.t); L = lambda r, f, u: A(*c, S.z(*c)) + P.Rz(-hd) @ A(r, f, u); st = .02 * math.sin(s.t * 11)
    S.act(m, s, "young_man#72", walk=dict(path=b, v=.75), face=165, nod=20, left=(L(-.09, .32, 1.05), .5), right=(L(.06 + st, .28, 1.14), .6)); m.ball(L(-.02, .34, 1.08), A(.075, .055, .012), (.42, .24, .14), 1); P.rod(m, L(.01 + st, .33, 1.10), L(.07 + st, .27, 1.21), .004, (.12, .09, .05))


SHOTS = [dict(id="T1-runs-ahead", light="grey", exposure=.8, cam=lambda s: ((-52 + 14.8 + V_ * s.t + 4.4, -9.9 + .3 * s.u, 1.25), (-52 + 14.8 + V_ * s.t - 1.6, -13.1, 1.2), 32), play=run, say=[("samuel", "Some will run ahead of his chariots.", .8)], secs=4),
         dict(id="T2-the-official", light="noon", cam=lambda s: ((-25.6 + 1.2 * s.u, 32.6 - 1.2 * s.u, 1.9), (-12.0, 16.0, 1.0), 35), play=official, say=[("samuel", "He will take a tenth of your grain / and of the yield of your vineyards, / and give it to his officials and his servants.", .8)])]
S.run("taking", SHOTS)
