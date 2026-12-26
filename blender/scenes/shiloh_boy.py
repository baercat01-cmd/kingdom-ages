"""Episode 1: the boy Samuel in the sanctuary at Shiloh (script lines 618-628): the lamp, the voice, his eyes open. The old man's eyes that match it are in Ramah's scene."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets"))
import stage as S, people as P, math
from people import A
S.load("shiloh_sanctuary_night.blend", hide=("Boy_body", "Boy_head", "ARK_behind", "Lamp_flame"), ground=("Floor",), scatter=())
def boy(m, s, wake=None):
    S.flame(m, s, -5.36, -1.62, 1.25, .085, 7, "lamp"); o = 1 - (s.ease(wake, wake + .22) if wake else 0); S.laid(m, (-3.12, -1.60, 0), S.fall(90, -90), lambda q: S.act(q, s, "samuel_boy", (-3.12, -1.60), face=90, level=0., blink=o, still=.1, yaw=-24, left=(A(-3.0, -1.44, .62), .3), right=(A(-3.0, -1.78, .62), .3)), shift=(0, 0, .15))
I = dict(fill=[(-4.9, -.6, 1.5, 24, .12, (1, .56, .24))], light="inside", top=2.5, exposure=1.5)
SHOTS = [dict(id="B1-lamp", cam=lambda s: ((-4.45, -.72, 1.34), (-5.36, -1.62, 1.30), 85 - 10 * s.u), play=boy, secs=2.5, **I),
         dict(id="B2-boy-by-the-lamp", cam=lambda s: ((-3.05, .75, 1.15), (-4.55, -1.6, .50), 32), play=boy, say=[("god", "Samuel, / Samuel.", 1.0)], wait=1.5, **I),
         dict(id="B3-eyes-open", cam=((-4.62, -.86, .46), (-4.40, -1.58, .24), 80), play=lambda m, s: boy(m, s, .9), secs=2.5, **I)]
S.run("shiloh-boy", SHOTS)
