"""Episode 1: Dagon on his face, the Judah elder's story (script lines 361-370). Only what the servants find in the morning is shown, never the falling (show-look 6.2)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets"))
import stage as S, people as P, math, numpy as np
from people import A
S.load("ashdod_dagon_temple.blend", hide=("SET_ark", "DAGON_", "MORNING", "Dagon_standing", "Dagon_fallen", "Dagon_head", "Dagon_palm", "Dagon_stump", "Servant"), ground=("Floor",), scatter=())
S.prop("ark_v1.blend", ("Ark hidden form (chest + cherubim)", "Ark cloth", "Ark pole S", "Ark pole N", "Torus", "Torus.001", "Torus.002", "Torus.003"), "Holy Ark"); V = "judah (telling it)"; BRONZE = (.23, .20, .165)
c, k = math.cos(math.radians(10)), math.sin(math.radians(10)); W = lambda x, y, *h: (x * c - y * k, x * k + y * c, *h)      # along the hall (doors at +), across it; the hall is turned ten degrees

P.SPEC["dagon"] = dict(P.SPEC["philistine"], H=1.9, wide=1.12, beard=.030, blen=.07, hem=.08)      # the statue: a bearded man in a long robe, all bronze
HEAD = dict(P.SPEC["dagon"], skin=BRONZE, hair=tuple(.8 * x for x in BRONZE), iris=tuple(.6 * x for x in BRONZE), blen=.04, wrap=None)

def dagon(m, s, broken=False):
    p = W(-8.15, 0); st = lambda q: S.act(q, s, "dagon", p, face=80, level=0., blink=0, mouth=0, still=0, left=(A(*W(-7.95, .34), 1.02), 0), right=(A(*W(-7.95, -.34), 1.02), 0))
    H = 1.9; neck = 1.60; S.laid(m, (*p, 0), S.fall(80, 90), st, shift=(0, 0, .17), tint=BRONZE, cut=neck if broken else None)
    if broken:                                     # head and both palms, on the threshold
        f = P.unit(A(*W(-1, .22), .22) - A(*W(0, 0), 0)); up = P.unit(A(*W(.22, 1), 0)); side = np.cross(f, up); up = np.cross(side, f); c = A(*W(.50, .05), .145)      # on its ear, the face to the hall
        P.head(m, HEAD, c, np.array([side, f, up]).T, dict(blink=1.)); m.loft([c - up * .10 - f * .03, c - up * .155 - f * .03, c - up * .16 - f * .03], [.062, .066, .02], BRONZE, 0, side, 16, 3)
        for x, y, a in ((.66, -.34, 20), (.30, .56, -40)):
            u = P.Rz(a) @ A(1, 0, 0); P.hand(m, A(*W(x, y), .135), u, A(0, 0, -1), A(*BRONZE), .5, 1.12)


def servants(m, s, x0=9.2, stop=5.3, laugh=False, t0=0.):
    S.put("Holy Ark", *W(-6.0, -1.35), .92, -10); L = s.ease(.2, 1.0) if laugh else 0
    for i, y in enumerate((-.55, .55)):
        n = f"philistine#{1 + i}"; w = dict(path=[W(x0 + i * .5, y), W(stop + i * .35, y)], v=1.05, t0=t0); done = s.ease(t0 + (x0 - stop) / 1.05 - .1, t0 + (x0 - stop) / 1.05 + .5); jolt = -9 * math.sin(math.pi * s.ease(t0 + 3.6, t0 + 4.4)); lk = W(.5, 0, .1) if laugh and i == 0 and done > .5 else W(-7, 0, .3)
        up = {}
        if laugh and i == 0: g = A(*W(stop + .0 - .16, y + .02), 1.44); up = dict(left=(S.mix(A(*W(stop - .25, y - .2), .85), g, s.ease(3.6, 4.2)), .35), brow=.6, mouth=.35 * s.ease(3.0, 3.6))
        S.act(m, s, n, walk=w, face=260, look=lk, lean=jolt, **up)


def m1(m, s): dagon(m, s); servants(m, s)
def m1b(m, s): dagon(m, s); servants(m, s, x0=5.3, stop=5.299)
def m2(m, s): dagon(m, s, True); servants(m, s, x0=9.0, laugh=True)
def m2b(m, s): dagon(m, s, True); servants(m, s, x0=5.3, stop=5.299, laugh=True)


WARM = (1, .84, .66); IN = [(*W(-1.6, .1), 2.3, 130, .6, WARM), (*W(-4.0, 0), 3.2, 110, .6, WARM)]      # morning bounced in through the two doorways
R_ = dict(light="early", sun=80, top=3., exposure=1.1)
SHOTS = [dict(id="D1-doors-first-morning", cam=lambda s: (W(11.6 - .8 * s.u, .25, 1.65), W(-7, 0, .75), 38), play=m1, secs=5, fill=IN, **{**R_, "exposure": .6}),
         dict(id="D2-on-his-face", cam=lambda s: (W(-.6 - .7 * s.u, .9, 1.35), W(-7.0, -.25, .40), 35), play=m1b, say=[(V, "So they stood him up again.", 1.0)], secs=3, fill=IN, **R_),
         dict(id="D3-next-morning", cam=(W(-3.4, .25, 1.15), W(5.6, 0, 1.0), 40), play=m2, say=[(V, "Next morning, / there he was on his face again.", .5)], secs=5, fill=IN, **R_),
         dict(id="D4-threshold", cam=lambda s: (W(-1.35 + .15 * s.u, .75, .62), W(.48, .08, .16), 45), play=m2b, say=[(V, "His head and the palms of both his hands / had been cut off, / and there they lay on the threshold.", 1.0)], fill=IN, **R_),
         dict(id="D5-servant-sees", cam=(W(2.2, .35, 1.45), W(5.3, -.45, 1.45), 70), play=m2b, secs=2.5, fill=[(*W(2.2, .6), 2.0, 110, .5, WARM)], **R_)]
S.run("ashdod", SHOTS)
