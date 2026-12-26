"""What the two Beersheba scenes share: how a crowd listens, how a staff walks, the cast as they are dressed for this journey, and the props.
Used by beersheba_road.py (the night walk, on the farmer's valley) and beersheba_hearing.py (arrival, hearing, leaving, on beersheba_village_v15.blend).

A shot here is data. Besides stage.py's id, cam, light, say, secs:
  ph    = where everybody is: a dict who -> how they stand (S.act's words)
  ov    = function of the moment -> dict who -> what that person does differently in this shot (None = out of this shot, e.g. standing where the camera is)
  to    = who each spoken line is said to (one per line); first = who people are already looking at when the shot opens
  props = function (m, s) for things only this shot needs;  feel = what is going on in them, for whoever films it"""
import sys, os, math, numpy as np; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets"))
import stage as S, people as P
from people import A, Rx, Rz
C = P.SPEC
# dressed for the road, from bible/cast (the farmer's head cloth and patched mantle; the landowner before and after he hands over his travelling cloak; a cream servant)
C["farmer"] = dict(C["father"], cloak=(.20, .135, .085), wrap=(.44, .37, .27), hem=.24)
C["landowner"] = dict(C["landowner"], cloth=(.50, .43, .32), cloak=(.20, .135, .085), stripe=None); C["landowner_cloaked"] = dict(C["landowner"], cloak=(.045, .036, .03))
C["joel"] = dict(C["joel"], cloth=(.52, .45, .34), cloak=(.131, .040, .037)); C["abiah"] = dict(C["abiah"], wide=1.0, cloth=(.52, .45, .34), cloak=(.034, .039, .067))
C["neighbour"] = dict(C["man"], H=1.71, cloth=(.38, .30, .20), cloak=(.17, .13, .09), wrap=None); C["witness2"] = dict(C["witness"], H=1.65, cloth=(.30, .225, .15), hair=(.10, .09, .085), beard=.028, cloak=(.155, .115, .08), wrap=(.36, .29, .2))
C["petitioner"] = dict(C["man"], H=1.70, wide=1.06, cloth=(.33, .23, .145), wrap=(.30, .22, .15), cloak=None); C["petitioner2"] = dict(C["elder"], cloth=(.40, .33, .24), cloak=(.13, .10, .075))
C["old_witness"] = dict(C["old_witness"], wide=1.02)                         # the narrow men's sleeves came through their mantles
ez, mix = S.ez, S.mix


class H(tuple):                                    # a hand given from where its owner stands: H((right, forward, up), grip[, (finger direction, palm)])
    def __new__(c, p, grip=.35, ori=None): return tuple.__new__(c, (p, grip, ori))


_hand = P.hand
def hand(m, w, d, palm, sk, s, k, grip=0.):         # a grip below zero is one raised finger over a closed hand ("raises a finger")
    _hand(m, w, d, palm, sk, s, k, .9 if grip < 0 else grip)
    if grip < 0: d = P.unit(d); q = P.unit(palm - d * (palm @ d)); a = np.cross(d, q) * s; b = w + d * .080 * k + a * .027 * k; m.loft([b, b + d * .028 * k, b + d * .055 * k + q * .002, b + d * .080 * k + q * .005], [.0100 * k, .0094 * k, .0084 * k, .005 * k], sk, 0, a, 8, 3)
P.hand = hand


def where(s, who):                                 # x, y, ground, heading, eye height of somebody at this moment
    if who in s.before: return s.before[who]
    if who in s.at: return s.at[who]
    b = s.shot["ph"].get(who) or {}; at = b.get("at") or b.get("walk", dict(path=[(0, -3)]))["path"][-1]; f = b.get("face", 0); return at[0], at[1], S.z(*at), f if isinstance(f, (int, float)) else 0, 1.55
def loc(s, who, *v): x, y, g, hd, _ = where(s, who); return A(x, y, g) + Rz(-hd) @ A(*v)
def way(s, who, v): return Rz(-where(s, who)[3]) @ A(*v)
def put_hand(s, who, h): return h if not isinstance(h, H) else (loc(s, who, *h[0]), h[1], None if h[2] is None else (way(s, who, h[2][0]), way(s, who, h[2][1])))


def gaze(s, who):
    """Where a listener is looking: at whoever speaks, a beat late and not all at once; the one speaking looks at the one he speaks to."""
    q = s.shot; late = .12 + (sum(map(ord, who)) * 37 % 100) / 260; eye = lambda n: A(*where(s, n)[:2], where(s, n)[4]); f = q.get("first") or (q["_say"][0][0] if q["_say"] and q["_say"][0][0] in q["ph"] else None)
    if f is None or (f == who and not q["_say"]): return None
    p = eye(f) if f != who else eye(q["to"][0])
    for i, (w, a, b, _) in enumerate(q["_say"]):
        if w not in q["ph"]: continue
        n = q["to"][i] if w == who else w; t0 = a + (-.25 if w == who else late); p = mix(p, eye(n), ez(s.t, t0, t0 + .5))
    return tuple(p)


def room(m, s):
    """Everybody in the shot, where the scene's plan has them, changed by what this shot asks for."""
    o = s.shot["ov"](s) if s.shot.get("ov") else {}
    for who in [*(w for w in s.shot["ph"] if w[0] != "_"), *(w for w in o if w not in s.shot["ph"])]:
        k = {**s.shot["ph"].get(who, {}), **(o.get(who) or {})}
        if (who in o and o[who] is None) or not k: continue
        for h in ("left", "right"):
            if k.get(h): k[h] = put_hand(s, who, k[h])
        if "look" not in k: k["look"] = gaze(s, who)
        if isinstance(k["look"], str): w = where(s, k["look"]); k["look"] = (w[0], w[1], w[4])         # also when they are out of this shot, behind the camera
        carry, st = k.pop("carry", None), k.pop("staff", None)
        if st and k.get("walk"): k["right"] = stride_staff(m, s, who, k["walk"])
        elif st: a = loc(s, who, .27, .30, .0); b = loc(s, who, .24, .27, 1.52); P.rod(m, a, b, .016); k["right"] = (loc(s, who, .255, .245, 1.02), .85, (way(s, who, (-.55, .8, .15)), way(s, who, (-.75, -.6, 0))))
        if carry == "jar": q = C[who]["H"] / 1.55; P.jar(m, loc(s, who, -.265 * q, .055, .74 * q), Rz(-where(s, who)[3] - 100) @ Rx(6), 1.17); k["left"] = (loc(s, who, -.225 * q, .235, .96 * q), .25, (way(s, who, (-.7, -.3, -.5)), way(s, who, (-.2, -1, 0))))
        if carry == "cloak": cloak(m, s, who, -1); k["left"] = put_hand(s, who, H((-.13, .33, 1.0), .5, ((.3, .9, .1), (0, 0, 1))))
        if carry == "cloak_right": cloak(m, s, who, 1); k["right"] = put_hand(s, who, H((.13, .33, 1.0), .5, ((-.3, .9, .1), (0, 0, 1))))
        S.act(m, s, who, **k)
    if s.shot.get("props"): s.shot["props"](m, s)


def stride_staff(m, s, who, w):                    # the staff is set down every second step and stands still while its owner walks past it
    d = max(0, w.get("v", 1.1) * (s.t - w.get("t0", 0))); L = 1.24; p = (d / L) % 1; f = .52 - L * p if p < .62 else -.249 + .769 * ez(p, .62, 1); lift = .10 * math.sin(math.pi * max(0, (p - .62) / .38)); tip = loc(s, who, .30, f, lift); h = loc(s, who, .27, .27 + .28 * f, 1.04 + lift * .4)
    P.rod(m, tip, tip + (h - tip) * 1.45, .016); return h, .85, (way(s, who, (-.55, .8, .15)), way(s, who, (-.75, -.6, 0)))


def cloak(m, s, who, side): drape(m, loc(s, who, side * .185, .20, 1.03), way(s, who, (0, 1, 0)))
def drape(m, c, a): m.loft([c + A(0, 0, .055), c + A(0, 0, .035), c + A(0, 0, -.12), c + A(0, 0, -.30), c + A(0, 0, -.44)], [(.09, .035), (.125, .070), (.135, .062), (.145, .052), (.14, .042)], (.045, .036, .03), 1, a, 28, 5, lambda th, u: 1 + .07 * np.sin(5 * th + 4 * u))
def pouch(m, c, k=1.): c = np.asarray(c, float); m.ball(c, A(.036, .030, .044) * k, (.085, .048, .028), 1); m.ball(c + A(0, 0, .044) * k, A(.014, .014, .020) * k, (.085, .048, .028), 1, n=8); m.ball(c + A(0, 0, .032) * k, A(.017, .017, .005) * k, (.03, .02, .014), 1, n=8)
