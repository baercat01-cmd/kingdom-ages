"""The well scene played through on the built set with the rehearsal characters, on the finished cut's own timing and voices (E01-93). Free: nothing here is paid for.
  python blender/sets/well_rehearsal.py times CUT.mp4             mouth movement and shot times out of the cut's sound
  blender -b --factory-startup --python blender/sets/well_rehearsal.py -- START STEP [frame ...]    pictures (START STEP: every STEPth frame from START; or just the frames named)
  python blender/sets/well_rehearsal.py join CUT.mp4 OUT.mp4       film"""
import sys, os, math, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); W = "C:/Users/baerc/KingsData/sets/farmer-valley/rehearsal/"; sys.path[:0] = [HERE, HERE + "/../../tools"]
# each spoken line: who, from, to (seconds inside its shot in the cut)
SAY = {"talk": [("hired", .7, 3.2), ("girl", 4.0, 6.3), ("hired", 6.5, 8.4)], "girl": [("girl", .9, 3.1)], "pay": [("father", 1.6, 3.5)], "askhim": [("hired", .9, 1.7)]}

try: import bpy
except ImportError:
    import av, cv2, scene_well as C
    os.makedirs(W, exist_ok=True); L = [round(c[2] * 24) - round(c[1] * 24) for c in C.CUT[:-1]]; names = [c[0].split("/")[0].split("-")[-1] for c in C.CUT]
    snd = np.concatenate([f.to_ndarray().mean(0) for f in av.open(sys.argv[2]).decode(audio=0)]); sr = av.open(sys.argv[2]).streams.audio[0].rate; vid = av.open(sys.argv[2]); total = sum(1 for _ in vid.decode(video=0)); at = np.cumsum([0] + L).tolist() + [total - round(C.TAIL * 24)]
    if sys.argv[1] == "times":
        e = np.array([np.sqrt((snd[int(i * sr / 24):int((i + 1) * sr / 24)] ** 2).mean() + 1e-12) for i in range(total)]); e = np.clip((e - .012) / (np.percentile(e, 98) - .012), 0, 1) ** .7
        json.dump(dict(names=names, at=at, env=np.round(e, 3).tolist()), open(W + "times.json", "w")); print(dict(zip(names, np.round(np.array(at) / 24, 2))), total)
        for n, a, b in zip(names, at, at[1:]): print(n, "".join(" .:-=+*#%@"[int(x * 9.99)] for x in e[a:b]))
    else:
        o = av.open(sys.argv[3], "w", options={"movflags": "faststart"}); v = o.add_stream("libx264", rate=24); v.width, v.height, v.pix_fmt, v.bit_rate = 1280, 720, "yuv420p", 5_000_000; s = o.add_stream("aac", rate=sr, layout="mono"); last = None
        for i in range(total):
            f = W + f"{i:04d}.png"; last = cv2.imread(f) if i < at[-1] and os.path.exists(f) else last if i < at[-1] else np.zeros((720, 1280, 3), "uint8")
            for p in v.encode(av.VideoFrame.from_ndarray(cv2.resize(last, (1280, 720), interpolation=cv2.INTER_CUBIC), format="bgr24")): o.mux(p)
        for p in v.encode(): o.mux(p)
        for i in range(0, len(snd), 1024):
            f = av.AudioFrame.from_ndarray(snd[None, i:i + 1024].astype("float32").copy(), format="fltp", layout="mono"); f.sample_rate, f.pts = sr, i
            for p in s.encode(f): o.mux(p)
        for p in s.encode(): o.mux(p)
        o.close(); print(sys.argv[3], round(total / 24, 2), "s")
    sys.exit()

ARGS = [int(a) for a in sys.argv[sys.argv.index("--") + 1:]]; sys.argv = sys.argv[:1]
import farmer_valley_v2 as S, people as P
from mathutils import Vector
from people import A, Rx, Rz
T = json.load(open(W + "times.json")); ez = lambda t, a, b: float(P.smooth(t, a, b)); mix = lambda a, b, u: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * u
head_to = lambda a, b: math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))
MAN, OLDM, GIRL = (.70, -.34), (-2.25, 3.55), (-.80, 1.02)


def at(pos, hd, *v): return A(pos[0], pos[1], S.z(*pos)) + Rz(-hd) @ A(*v)        # a point given from where someone stands
def blink(t, k): x = (t + k * 1.7) % 3.3; return max(0, 1 - abs(x - .1) / .09) if x < .2 else 0
def mouth(who, shot, t, f):
    return next((T["env"][f] * .9 for w, a, b in SAY.get(shot, []) if w == who and a <= t < b), 0.)


def steps(d, L=.60, lift=.09, x=.07):              # feet after walking d metres: 60% of each step on the ground, never sliding
    out = []
    for s, o in ((-1, 0), (1, .5)):
        p = (d / (L / .6) + o) % 1
        if p < .6: u = p / .6; q = ez(u, .62, 1); out.append((s * x, L * (.5 - u), .045 * q, 28 * q - 14 * (1 - ez(u, 0, .15))))
        else: u = (p - .6) / .4; out.append((s * x, L * (-.5 + ez(u, 0, 1)), .045 * (1 - u) + lift * math.sin(math.pi * u), 34 * (1 - u) * (1 - u) - 14 * u * u))
    return out


def girl(m, pos, hd, shot, t, f, walk=None, jar="hip", **k):
    g = S.z(*pos); d = walk or 0; bob = -.022 + .012 * math.cos(4 * math.pi * d) if walk is not None else 0; k.setdefault("feet", steps(d, .56, .07, .06) if walk is not None else None); k.setdefault("sway", math.sin(2 * math.pi * d) if walk is not None else .15 * math.sin(t))
    if jar == "hip": c = at(pos, hd, -.235, .04, .60 + bob); h = [(at(pos, hd, -.20, .20, .80 + bob), .25, (A(*(Rz(-hd) @ A(-.7, -.3, -.5))), Rz(-hd) @ A(-.2, -1, 0))), k.pop("right", (at(pos, hd, .20, .04 + .16 * math.sin(2 * math.pi * d) * (walk is not None), .62 + bob), .3, None))]; P.jar(m, c, Rz(-hd - 100) @ Rx(6), 1.17)
    else: c = at(pos, hd, -.02, .185, .60); h = [(at(pos, hd, -.115, .24, .74), .3, (Rz(-hd) @ A(.75, .5, .1), Rz(-hd) @ A(.5, -1, 0))), (at(pos, hd, .10, .25, .68), .3, (Rz(-hd) @ A(-.75, .5, .1), Rz(-hd) @ A(-.5, -1, 0)))]; P.jar(m, c, Rz(-hd), 1.17)
    k.setdefault("hands", h); P.person(m, "girl", pos, hd, g, bob=bob, mouth=mouth("girl", shot, t, f), blink=blink(t, 1), **{"lean": .5 * math.sin(t * 1.6), **k})


def hired(m, shot, t, f, hand=0., look=(-1., 1.), shake=0., nod=0., hands=None, eyes=(0, 0)):
    hd = 28; r = (head_to(MAN, look) - hd + 180) % 360 - 180; tw = max(-28, r * .4); palm = at(MAN, 0, *(mix((-.34, .20, .74), (-.50, .40, .93), hand)))
    P.person(m, "hired", MAN, hd, S.z(*MAN), sit=.47, lean=5 + .8 * math.sin(t * 1.4), twist=tw, yaw=r - tw * .6 + shake, nod=nod, mouth=mouth("hired", shot, t, f), blink=blink(t, 0), eyes=eyes,
             hands=hands or [(palm, .55 - .45 * hand, (A(-.8, .6, .05), A(-.05, -.1, 1)) if hand > .3 else None), (at(MAN, hd, .16, .34, .62), .35, None)], feet=[(-.12, .40, 0, 0), (.16, .46, 0, 0)])


def old(m, t, look): r = head_to(OLDM, look) - 150; P.person(m, "old", OLDM, 150, S.z(*OLDM), sit=.36, lean=9 + .7 * math.sin(t * 1.3 + 1), yaw=(r + 180) % 360 - 180, nod=2, blink=blink(t, 2), mouth=0)


def bundle(m, c, s=1.): m.ball(c, A(.050, .046, .042) * s, (.50, .42, .30), 1); m.ball(np.asarray(c) + A(0, 0, .05 * s), A(.020, .020, .022) * s, (.50, .42, .30), 1, n=8); m.ball(np.asarray(c) + A(0, 0, .036 * s), A(.023, .023, .006) * s, (.10, .07, .04), 1, n=8)


YF, YG, SEAT = (-30.6, 110.4), (-31.7, 108.5), (-35.62, 109.78)                         # the farmer's yard: him, her, and by the grain jar


def play(shot, t, D, f):
    """One moment of one shot: the people go into the mesh, the camera comes back as (eye x y height, look-at point or (turn, tilt), lens)."""
    m = P.Mesh(); u = t / D
    if shot == "walk":
        a, b = A(-.28, 6.1), A(*GIRL); full = np.linalg.norm(b - a); v = .97; T1 = full / v - .45; d = v * t if t < T1 else v * T1 + (full - v * T1) * (1 - (1 - min((t - T1) / .95, 1)) ** 2); d = min(d, full); pos = tuple(a + (b - a) * d / full); hd = head_to(a, b); stop = ez(t, T1 + .3, T1 + 1.1)
        girl(m, pos, hd + stop * (head_to(GIRL, MAN) - hd), shot, t, f, walk=d if stop < 1 else None, yaw=(1 - stop) * -6 + 14 * ez(t, 3, 4) * (1 - stop), nod=-12 * ez(t, 2.8, 4) + 2, feet=None if stop >= 1 else [tuple(mix(p, q, stop)) for p, q in zip(steps(d, .56, .07, .06), [(-.085, 0, 0, 0), (.085, .025, 0, 0)])])
        hired(m, shot, t, f, look=mix((-.6, 5), pos, ez(t, .5, 2)), nod=8 - 8 * ez(t, 2.4, 3.4)); old(m, t, pos); e, l, mm = S.CAMS["walk"][:3]; return m, (e[0], e[1] + .5 * u, e[2]), l, mm - 2, "dawn", 1
    if shot == "talk":
        q = ez(t, 3.0, 3.4) * (1 - ez(t, 3.9, 4.2)); w = ez(t, 8.3, 9.0)
        girl(m, GIRL, head_to(GIRL, MAN) + 4, shot, t, f, jar="arms", nod=-1 + 15 * q + 20 * w, yaw=-4, brow=.3, eyes=(0, -4 - 10 * q))
        hired(m, shot, t, f, hand=ez(t, .3, 1.0), look=GIRL, shake=6 * math.sin((t - 6.5) * 7) * ez(t, 6.4, 6.7) * (1 - ez(t, 7.6, 8.0)), nod=-3); old(m, t, GIRL); e, l, mm = S.CAMS["talk"][:3]; return m, (e[0], e[1] + .4 * u, e[2] + .1), l, mm, "dawn", 1
    if shot == "home":
        a, b = A(-1.05, 2.4), A(-1.9, 13); d = .5 + .97 * t; pos = tuple(a + (b - a) * d / np.linalg.norm(b - a)); girl(m, pos, head_to(a, b), shot, t, f, walk=d, nod=9); hired(m, shot, t, f, look=pos, nod=2); old(m, t, pos); return m, (.55 + .3 * u, -2.7, 1.25), (-10, -1.5), 42, "dawn", 1
    if shot in ("father", "girl"):
        s = shot == "girl"; hd = 192; q = 1. if s else ez(t, 1.5, 2.2); tw = math.sin(t * 5) * .03 * (1 - q); r = head_to(YF, YG) - hd; h = [(at(YF, hd, -.13, .36, .62 + tw), .85, (Rz(-hd) @ A(.8, .5, 0), A(0, 0, -1))), (at(YF, hd, .13, .36, .62 - tw), .85, (Rz(-hd) @ A(-.8, .5, 0), A(0, 0, -1)))]
        P.person(m, "father", YF, hd, S.z(*YF), sit=.38, lean=12 - 6 * q, yaw=r * q, nod=30 * (1 - q) - 8 * q, hands=h, blink=blink(t, 1.5), brow=-.4 * q); a, b = h[0][0], h[1][0]; P.rope(m, [at(YF, hd, -.3, .55, .02), at(YF, hd, -.22, .42, .35), a + A(0, 0, .0), (a + b) / 2 + A(0, 0, .015), b, at(YF, hd, .24, .44, .33), at(YF, hd, .34, .6, .02)]); m.ball(at(YF, hd, 0, -.05, .17), (.25, .23, .22), (.34, .29, .22), 1)
        gh = head_to(YG, YF); girl(m, YG, gh, shot, t, f, jar="arms", yaw=0, nod=6, brow=.8)
        return (m, (-31.05 + .1 * u, 107.0 + .3 * u, 1.35), (-30.85, 110.4, .82), 38, "early", 1) if not s else (m, (-29.75 - .15 * u, 111.15 - .2 * u, 1.42), (-31.5, 108.7, .98), 40, "early", 1)
    if shot == "barley":
        hd = 172; k = ez(t, .1, .9) * (1 - ez(t, 1.1, 1.9)); tie = ez(t, 2.2, 3.0); j = A(-36.2, 109.5, S.z(-36.2, 109.5)); lap = at(SEAT, hd, .02, .40, .80); up = mix(lap + A(0, 0, .07), j + A(.10, .08, 1.13), k); Rw = lap + A(.05, .0, .06 + .03 * tie)
        P.person(m, "father", SEAT, hd, S.z(*SEAT), sit=.34, lean=15 + 8 * k, yaw=38 * k, nod=22 - 16 * k, hands=[(Rw, .5, (Rz(-hd) @ A(.7, .6, -.2), A(0, 0, 1))), (up + A(0, 0, .02) if tie == 0 else mix(up, lap + A(-.05, 0, .085), tie), .5, (Rz(-hd) @ A(-.2, .9, -.4), A(0, 0, -1 if k > .5 else 1)))], blink=blink(t, 1))
        bundle(m, lap, .6 + .5 * ez(t, 1.6, 2.4)); m.ball(at(SEAT, hd, 0, -.05, .15), (.25, .23, .2), (.34, .29, .22), 1)
        if k > .3 and t > 1: [m.ball(up + A(.02 * math.sin(i * 9), .02 * math.cos(i * 7), -.03 - .03 * i), (.006, .004, .004), (.62, .47, .22), 1, n=4) for i in range(6)]
        return m, (-34.75, 107.35 + .1 * u, 1.3), (-35.8, 109.6, .74), 42, "early", 1
    if shot == "pay":
        pos, hd = (.02, 1.85), 168; dn = ez(t, .1, 1.1); c = mix(at(pos, hd, .10, .36, 1.12), at(pos, hd, .16, .52, .86), dn); P.person(m, "father", pos, hd, S.z(*pos), lean=1 + 4 * dn + .5 * math.sin(t * 1.5), yaw=-14 * 0 + 4, nod=6 + 12 * dn, hands=[None or (None, .4, None), (c, .75, (Rz(-hd) @ A(-.2, 1, .1), A(0, 0, 1)))], mouth=mouth("father", shot, t, f), blink=blink(t, .5), brow=-.8); bundle(m, c + Rz(-hd) @ A(-.01, .07, .055), 1.1)
        girl(m, (-1.05, 2.9), 160, shot, t, f, jar="arms", nod=2); return m, (.75, -1.15 + .1 * u, 1.52), (-13, -4), 45, "early", 1
    if shot == "askhim":
        q = ez(t, .5, 1.0); c = at(MAN, 28, -.02, .34, .86 + .012 * math.sin(t * 6) * (1 - q)); hired(m, shot, t, f, look=mix((.3, 2.2), (-.6, 12), q), nod=22 * (1 - q) - 9 * q, hands=[(at(MAN, 28, -.17, .36, .62), .4, None), (c, .7, (Rz(-28) @ A(-.4, .9, .1), A(0, 0, 1)))]); bundle(m, c + Rz(-28) @ A(-.03, .07, .05), 1.1)
        return m, (-.28, 1.62 - .15 * u, 1.42), (.66, -.34, 1.08), 55, "early", 1
    pos, hd = (1.02, .30), -106.; w = 2 * math.pi * t / 1.7; rim = A(.30, .07, .60 + S.z(0, 0)); H = []; near, far = at(pos, hd, .03, .22, .82), at(pos, hd, .02, .47, .74)       # draw: hand over hand
    for i in (0, 1): p = ((t / 1.7) + i * .5) % 1; H.append(mix(far, near, p / .6) if p < .6 else mix(near, far, ez((p - .6) / .4, 0, 1)) + A(0, 0, .05 * math.sin(math.pi * (p - .6) / .4)))
    up = ez(t, .2, D * .8) * 1.14; jz = -.62 + up; out = ez(t, D * .72, D * .92); top = mix((.12, .03, S.z(0, 0) + jz + .33), (.50, .12, S.z(0, 0) + jz + .33), out); P.jar(m, top - A(0, 0, .33), Rz(20), 1.17); fr = max(H, key=lambda h: np.linalg.norm(h - near)); bk = min(H, key=lambda h: np.linalg.norm(h - near)); g = S.z(*pos)
    P.rope(m, ([top, A(.14, .035, rim[2] - .02), rim, (rim + fr) / 2 - A(0, 0, .01)] if jz < .15 else [top, (top + fr) / 2 - A(0, 0, .02)]) + [fr, bk, at(pos, hd, .17, .10, .55), at(pos, hd, .24, .05, .2), at(pos, hd, .30, .0, .02)]); P.rope(m, [at(pos, hd, .34 + .13 * math.cos(a), .02 + .13 * math.sin(a), .015 + a * .003) for a in np.linspace(0, 18, 40)])
    girl(m, pos, hd, shot, t, f, jar=None, lean=-9 + 5 * math.sin(2 * w), nod=16, sway=.2 * math.sin(w), hands=[(H[0], .9, (Rz(-hd) @ A(.3, .9, .1), Rz(-hd) @ A(.9, -.2, 0))), (H[1], .9, (Rz(-hd) @ A(-.3, .9, .1), Rz(-hd) @ A(-.9, -.2, 0)))], feet=[(-.09, .22, 0, 0), (.09, -.13, 0, 0)]) if 0 else P.person(m, "girl", pos, hd, g, lean=-9 + 4 * math.sin(2 * w), nod=16, sway=.2 * math.sin(w), blink=blink(t, 1), bob=-.03, feet=[(-.09, .24, 0, 0), (.09, -.15, 0, 0)], hands=[(H[i], .9, (Rz(-hd) @ A(s * -.3, .9, .1), Rz(-hd) @ A(s * -.9, -.2, 0))) for i, s in ((0, -1), (1, 1))])
    P.person(m, "father", (-.95, 1.35), 140, S.z(-.95, 1.35), yaw=-6, nod=14, blink=blink(t, 2)); return m, (.35, -2.75 + .3 * u, 1.35), (1, -9), 40, "early", 0


sc = S.sc; sc.cycles.samples = 14; sc.cycles.max_bounces = 3; sc.render.resolution_x, sc.render.resolution_y = 960, 540; lit = None
end = T["at"][-1]; todo = ARGS[2:] or sorted(set(range(ARGS[0], end, ARGS[1])) | (set(T["at"][:-1]) if ARGS[0] == 0 else set()))   # always the first frame of every shot
# scattered pebbles, tufts and scrub under two pixels wide from both the well and the yard only cost time
n0 = len(bpy.data.objects); bpy.context.view_layer.update()
def near(o): x, y, _ = o.matrix_world.translation; return max(.5, min(math.hypot(x, y), math.hypot(x + 32, y - 109)) - 6)
bpy.data.batch_remove([o for o in bpy.data.objects if o.type == "MESH" and max(abs(o.matrix_world.translation.x), abs(o.matrix_world.translation.y)) > .01 and max(o.dimensions) / near(o) < .005]); print("objects", n0, "->", len(bpy.data.objects), flush=True)
loose = [(o, o.matrix_world.translation.copy()) for o in bpy.data.objects if o.type == "MESH" and max(o.dimensions) < 2 and max(abs(o.matrix_world.translation.x), abs(o.matrix_world.translation.y)) > 1.5]
def cull(e, l, mm):                                # leave out what this shot's camera cannot see
    a = math.radians(-l[0]) if len(l) == 2 else -math.atan2(l[0] - e[0], l[1] - e[1]); w = math.atan(18 / mm) + .16; k = 0
    for o, p_ in loose:
        dx, dy = p_.x - e[0], p_.y - e[1]; d = math.hypot(dx, dy); off = abs((-math.atan2(dx, dy) - a + math.pi) % (2 * math.pi) - math.pi) if d > 5 else 0; h = off > w; k += h
        if o.hide_render != h: o.hide_render = o.hide_viewport = h
    print("shot hides", k, "of", len(loose), flush=True)
seen = None; t0 = time.time()
for f in todo:
    if not ARGS[2:] and os.path.exists(W + f"{f:04d}.png"): continue
    i = max(j for j in range(len(T["names"])) if T["at"][j] <= f); a, b = T["at"][i], T["at"][i + 1]; m, e, l, mm, li, closed = play(T["names"][i], (f - a) / 24, (b - a) / 24, f); P.show(m)
    if seen != i: cull(e, l, mm); seen = i
    if lit != li: S.light(li); lit = li
    c = S.cam; c.data.lens = mm; c.data.shift_y = 0; c.location = (e[0], e[1], S.z(*e[:2]) + e[2]); c.rotation_euler = (math.radians(90 + l[1]), 0, math.radians(-l[0])) if len(l) == 2 else (Vector((l[0], l[1], S.z(l[0], l[1]) + l[2])) - c.location).to_track_quat("-Z", "Y").to_euler()
    S.SL.location, S.SL.rotation_euler = ((0, 0, .6), (0, 0, .4)) if closed else ((-.83, .62, .46), Vector((-.69, .52, .5)).to_track_quat("Z", "Y").to_euler()); sc.render.filepath = W + f"{f:04d}.png"; bpy.ops.render.render(write_still=True)
print("DONE", len(todo), "pictures", round(time.time() - t0), "s", flush=True)
