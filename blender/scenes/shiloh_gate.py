"""Episode 1: Eli hears the news at Shiloh, as the old man heard it told (script lines 338-345). Eli falls once, seen from the road; no close view of it (E01 decisions)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets"))
import stage as S, people as P, math
from people import A
S.load("shiloh_by_the_gate.blend", hide=("Eli_body", "Eli_head", "Eli_thigh", "Eli_shin", "Eli_staff", "S_runner", "Runner", "Townswoman", "Road", "Seat_flat"), ground=("Tell_and_slope",), scatter=((-2, -9, 13), (0, -24, 12)))
E_ = (-3.2, -7.0)


def eli(m, s, tip=0., turn=0.):
    def draw(q):
        g = S.z(*E_); a, b = A(E_[0] - .36, E_[1] - .30, g), A(E_[0] - .24, E_[1] - .24, g + 1.4); P.rod(q, a, b, .018)
        S.act(q, s, "eli", E_, face=180, sit=.50, lean=6, look=turn, nod=6 - 14 * s.ease(.6, 1.6), left=(S.mix(a, b, .62), .8), right=(A(E_[0] - .02, E_[1] - .42, g + .68), .3))
    if tip: S.laid(m, (E_[0], E_[1] + .26, S.z(*E_) + .30), S.fall(180, -tip), draw)
    else: draw(m)


def mourners(m, s, k=1.):
    for i, (x, y) in enumerate(((1.2, -2.2), (2.1, -3.0), (.2, -1.6), (3.0, -2.4))):
        w = f"woman#{40 + i}"; S.act(m, s, w, (x, y), face=(-1.0, -9), look=(-1.4, -8.6, 1.4), lean=8 * k); g = S.z(x, y)
        if i % 2 == 0: m_ = S.local(w, -.07, .13, 1.50, s), S.local(w, .07, .13, 1.50, s)      # hands to the face is drawn on the second pass, from where she stands


def runner(m, s, at=None, walk=None, **k): S.act(m, s, "young_man#77", at, walk=walk, **k)


def g1(m, s): eli(m, s); runner(m, s, walk=dict(path=[(.7, -40), (.2, -20)], v=2.9), lean=14)
def g2(m, s): eli(m, s); runner(m, s, walk=dict(path=[(.6, -31), (.2, -17), (-1.6, -9)], v=3.1), lean=16, nod=-6, mouth=.4)
def g3(m, s): eli(m, s, turn=-14 * s.ease(.8, 1.8)); runner(m, s, (-1.75, -8.35), face="eli", look="eli", lean=12, mouth=.5 * abs(math.sin(s.t * 6)))
def g4(m, s): eli(m, s, tip=82 * s.ease(1.9, 2.75) ** 1.6); runner(m, s, (-1.75, -8.35), face="eli", look="eli", lean=14 - 10 * s.ease(1.9, 2.3), mouth=.6 * abs(math.sin(s.t * 6)) * (s.t < 1.8)); mourners(m, s)


SHOTS = [dict(id="G1-eli-from-behind", light="late", cam=lambda s: ((-4.0, -5.25, 1.55 + .1 * s.u), (-1.9, -14, .9), 28), play=g1, say=[("manasseh (telling it)", "We heard afterwards / how their father Eli / took the news.", .8)], secs=4.5),
         dict(id="G2-runner", light="late", cam=((1.9, -15.4, .95), (.1, -28, .8), 50), play=g2, secs=3),
         dict(id="G3-eli-listening", light="late", cam=lambda s: ((-1.5, -9.6, 1.25), (-3.2, -7.0, 1.16), 78 + 8 * s.u), play=g3, secs=4),
         dict(id="G4-he-falls", light="late", cam=((-9.4, -12.6, 1.5), (-2.4, -6.6, .85), 40), play=g4, secs=3)]
S.run("shiloh-gate", SHOTS)
