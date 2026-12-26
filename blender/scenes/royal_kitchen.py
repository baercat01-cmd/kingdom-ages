"""Episode 1: the woman of Samuel's household kneading at the king's trough among strangers, inside "He will take your daughters" (script lines 712-716). Her cold oven at home is in Ramah's scene."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets"))
import stage as S, people as P, math
from people import A
S.load("royal_kitchen_illustration.blend", hide=("PEOPLE", "Kneader", "W2_HER", "Grinder", "Overseer", "Scribe", "Oven_woman", "Tannur0_glow"), ground=("Floor",), scatter=()); HER = "her"; P.SPEC["her"] = dict(P.SPEC["woman"], cloth=(.165, .10, .075), veil=(.40, .32, .22))      # dressed as in Ramah's yard (ramah_play.py)


def knead(m, s, w, x, side, k):
    y, hd = (-.78, 0) if side < 0 else (.78, 180); u = math.sin(s.t * 3.1 + k * 1.7); f = 1 if side < 0 else -1; a = y + f * (.40 + .05 * u); look = (x, 0, .5)
    if w == HER: look = tuple(S.mix((x, 0, .5), (x + .1, 2.4, 1.45), s.ease(3.2, 4.2) * (1 - s.ease(5.4, 6.2))))
    S.act(m, s, w, (x, y), face=hd, sit=.26, lean=20 + 7 * u, look=look, feet=[(-.13, .12, 0, 0), (.13, .12, 0, 0)], left=(A(x - .12 * f, a, .55 - .02 * u), .3), right=(A(x + .12 * f, a, .55 - .02 * u), .3)); m.ball((x, a + f * .06, .50), A(.20, .14 + .02 * u, .09), (.62, .54, .40), 1)


def play(m, s):
    for i, x in enumerate((-2.4, -1.6, -.8, 0, .8, 1.6, 2.4)): knead(m, s, HER if i == 3 else f"{('maiden', 'woman')[i % 2]}#{20 + i}", x, -1, i)
    for i, x in enumerate((-2.0, -1.2, 1.2, 2.0)): knead(m, s, f"{('woman', 'maiden')[i % 2]}#{30 + i}", x, 1, i + 9)
    S.act(m, s, "elder#73", walk=dict(path=[(4.6, -1.9), (-4, -1.9)], v=.5), look=(0, -.8, .8))


SHOTS = [dict(id="K1-kings-trough", light="morning", sun=160, top=2.6, exposure=1.3, fill=[(0, 1.6, 2.3, 70, .8, (1, .88, .74))], cam=lambda s: ((-1.5 + 1.5 * S.ez(s.u, 0, .9), 2.35, 1.35), (-1.1 + 1.1 * S.ez(s.u, 0, .9), -.75, .80), 30 + 6 * s.u), play=play, say=[("samuel", "He will take your daughters / to be his perfumers, / his cooks, / and his bakers.", .8)], secs=7)]
S.run("royal-kitchen", SHOTS)
