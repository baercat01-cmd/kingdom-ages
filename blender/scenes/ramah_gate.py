"""The end of Episode 1: the town gate at Ramah, midday of Day 3 (1 Sam 9:14, 18). No words. Set: ramah_high_place_and_path.blend, the same town, street and gate as ramah.py. Run as stage.py says.
Sheet metres like ramah.py: x east down the street, y SOUTH; the street runs from Samuel's gate (18, 7.8) down to the town gate (58, 7.8), 2.5 m wide."""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moves as V, stage as S, people as P
from people import A, unit
import bpy
_c, _s = math.cos(math.radians(10)), math.sin(math.radians(10)); W = lambda x, y, *h: (x * _c - y * _s, -x * _s - y * _c, *h); mix = S.mix; L = lambda s, w, *v: S.local(w, *v, s)
if __name__ == "__main__":
    HIDE = ("EP01_day", "EP01_night", "EP01_endhook", "EP01_d7", "EP02_hall", "EP02_altar", "EP02_fold", "EP02_anoint", "EP02_fork", "EP02_roof", "Donkey_standin", "Goat_standin", "Fold_thorn", "Sam_lamp")
    S.load("ramah_high_place_and_path.blend", ground=("Ground", "Courtyard", "Street_lane", "Path", "Path_to_high_place", "Path_south"), scatter=((*W(64, 11), 9), (*W(50, 7.8), 9), (*W(82, 20.5), 16)))
    def ramp(n=24):                                  # the street and the path outside are two sheets with a step and a dark gap between them: one trodden ramp joins them
        e = lambda v, a, b: S.ez(v, a, b); V_ = []
        for i in range(n + 1):
            for j in range(n + 1): x, y = 57.5 + 2.7 * i / n, 6.2 + 3.2 * j / n; X, Y = W(x, y); V_.append((X, Y, -3.955 - .085 * (x - 57.7) + .022 - .09 * (1 - e(x, 57.5, 57.9) * (1 - e(x, 59.6, 60.2)) * (1 - e(x, 59, 59.4) * (1 - e(y, 6.2, 6.9))))))
        F = [(a, a + 1, a + n + 2, a + n + 1) for i in range(n) for j in range(n) for a in [i * (n + 1) + j]]; me = bpy.data.meshes.new("ramp"); me.from_pydata(V_, [], F); me.materials.append(bpy.data.materials["trodden"]); me.shade_smooth(); S.sc.collection.objects.link(bpy.data.objects.new("Gate ramp", me)); S._g["t"].append(S.BVHTree.FromPolygons([S.Vector(v) for v in V_], F))
    ramp()
    for c in bpy.data.collections:
        if c.name.startswith(HIDE): [setattr(o, "hide_render", True) for o in list(c.all_objects)]
    for o in bpy.data.objects:
        if o.name.startswith(HIDE): o.hide_render = True
P.SPEC["saul"]["cloak"] = V.MANTLE
CAM = lambda e, l, mm: (W(*e), W(*l), mm)
IN, ASIDE, MORE, SV = (57.0, 7.75), (57.05, 8.22), (57.2, 8.52), (58.5, 8.25); STOP1, STOP2 = (52.9, 7.65), (55.95, 7.85)
def two(m, s, at, face=STOP1, look="samuel", sv=SV, **k): S.act(m, s, "saul", W(*at), face=W(*face) if isinstance(face, tuple) else face, look=W(*look) if isinstance(look, tuple) else look, **k); V.scratch(m); V.bag(m, s, "saul", 0., side=-1, lean=k.get("lean", 0)); servant(m, s, sv)
def servant(m, s, at, **k):
    V.place(s, "servant", W(*at), W(50, 7.8)); h = L(s, "servant", .23, .24, 1.05); k.setdefault("right", (h, .85, None)) if "walk" not in k else None; S.act(m, s, "servant", W(*at), face=W(50, 7.8), **{**dict(look="samuel"), **k}); V.skin(m, s, "servant"); V.staff(m, s, "servant", h if "walk" not in k else L(s, "servant", .16, .08, .76), top=.42)
def samuel(m, s, at, face=IN, look="saul", walk=None, **k):
    if walk: S.act(m, s, "samuel", W(*at), face=W(*face), look=look, walk=walk, **k); mv = 0
    else: V.place(s, "samuel", W(*at), W(*face)); h = L(s, "samuel", .25, .28, 1.08); S.act(m, s, "samuel", W(*at), face=W(*face), look=look, right=(h, .85, None), **k)
    V.staff(m, s, "samuel", L(s, "samuel", .15, .08, .78) if walk and s.t < .1 + sum(math.dist(a, b) for a, b in zip(walk["path"], walk["path"][1:])) / walk["v"] + walk.get("t0", 0) else L(s, "samuel", .25, .28, 1.08), top=.55)
def t1(m, s): S.act(m, s, "saul", W(*IN), face=W(50, 7.8), look=W(40, 7.8, 1.4), walk=dict(path=[W(63.0, 11.2), W(59.6, 8.0), W(*IN)], v=1.35)); V.scratch(m); V.bag(m, s, "saul", 0., side=-1); servant(m, s, SV, look=W(40, 7.8, 1.4), walk=dict(path=[W(64.4, 12.3), W(60.6, 8.8), W(*SV)], v=1.35))
def t2(m, s): two(m, s, IN); samuel(m, s, (52.9, 7.65), look=W(52, 7.8, 0) if s.t < 2 else "saul", walk=dict(path=[W(48.3, 7.7), W(52.9, 7.65)], v=1.05))
def t3(m, s): q = s.ease(1.0, 3.2); a = W(*IN); samuel(m, s, STOP1, look=(a[0], a[1], .25 + 1.60 * q), nod=-3 * q, brow=.35 * q); two(m, s, IN)
def t4(m, s):                                        # an old man in a narrow gate: Saul makes room, without thinking about it
    q = s.ease(.9, 1.7); at = tuple(mix(IN, ASIDE, q)); st = math.sin(math.pi * q); two(m, s, at, face=tuple(mix((50, 7.75), (53.5, 5.2), q)), look="samuel" if s.t < 1.9 or s.t > 2.7 else W(54, 8, 0), nod=7 * q, feet=[(-.09 - .10 * st, .0, .05 * st, 0), (.09, .02, 0, 0)], sv=tuple(mix(SV, (58.6, 8.55), q))); samuel(m, s, STOP1)
def t5(m, s): two(m, s, ASIDE, face=(53.5, 5.2), look="samuel", nod=5, sv=(58.6, 8.55)); samuel(m, s, STOP2, face=(56.9, 8.12), walk=dict(path=[W(*STOP1), W(*STOP2)], v=.85, t0=.3))
def t6(m, s): q = s.ease(1.0, 1.8); st = math.sin(math.pi * q); at = tuple(mix(ASIDE, MORE, q)); two(m, s, at, face=(55.6, 6.2), look="samuel" if s.t < .9 or s.t > 2. else W(55, 8.2, 0), nod=6, lean=4 * q, feet=[(-.09, 0, 0, 0), (.09 + .08 * st, .02, .05 * st, 0)], sv=(58.6, 8.55)); samuel(m, s, STOP2, face=at)
def t7(m, s): two(m, s, MORE, face=(55.6, 6.4), look="samuel", nod=6, sv=(58.6, 8.55)); samuel(m, s, STOP2, face=MORE, brow=.2, nod=-2, lean=-2, still=.2)
def t8(m, s): samuel(m, s, (86.1, 20.85), face=(90, 22), look=W(95, 23, 1.9), nod=-2, brow=.5, still=.15)      # the day before, where ramah.py's shot 203 left him
def t9(m, s): two(m, s, MORE, face=(55.6, 6.4), look="samuel", nod=6, sv=(58.6, 8.55)); samuel(m, s, STOP2, face=MORE, brow=.3, nod=-2, lean=-2, still=.15)
Q = lambda id, cam, play, secs, **k: dict(id=id, light="noon", cam=CAM(*cam), play=play, secs=secs, **k)
SHOTS = [Q("44-01", ((52.0, 7.1, 1.55), (58.8, 8.1, 1.35), 38), t1, 4.4, exposure=.3), Q("44-02", ((58.9, 6.95, 1.98), (46, 7.75, 1.35), 42), t2, 4.4), Q("44-03", ((55.3, 8.15, 1.48), (52.9, 7.65, 1.50), 55), t3, 4), Q("44-04", ((51.7, 6.95, 1.68), (57.0, 7.95, 1.45), 42), t4, 3.6, exposure=.4),
         Q("44-05", ((54.35, 6.72, 1.50), (56.6, 8.05, 1.45), 30), t5, 5, exposure=.4), Q("44-06", ((55.1, 6.75, 1.40), (57.1, 8.4, 1.62), 34), t6, 3.4, exposure=.4), Q("44-07", ((56.75, 8.62, 1.78), (55.95, 7.85, 1.55), 48), t7, 3), Q("44-08", ((92.5, 23.6, 1.55), (74, 15.4, 1.5), 45), t8, 2), Q("44-09", ((56.72, 8.32, 1.68), (55.95, 7.85, 1.60), 65), t9, 3)]
for q in SHOTS: q["at"] = q.get("at") or {'44-01': 'Saul and the servant step into the town gate', '44-08': 'Two seconds of the day before', '44-09': "Back to Samuel's eyes on Saul"}.get(q["id"])      # where the silent openings belong in the script (episode.py)
if __name__ == "__main__": S.run("ramah-gate", SHOTS)
