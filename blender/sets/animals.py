"""Animals for the rehearsals, drawn with the same mesh as the people (E01-93): one believable donkey.
donkey(m, (x, y), heading, ground height, ...) adds one donkey to a people.Mesh for one frame. Metres; heading in degrees, 0 = facing +Y, 90 = facing +X.
A small Levantine house donkey, 1.05 m at the withers: pale muzzle, eye rings and belly, dark line down the back and across the shoulders.
  walk=metres walked so far (None = standing)   graze=0..1 head down to the ground   look=degrees turned left -/right +   ears=degrees swung back   sway=tail
  horse=True: a small chariot horse (withers about 1.37 m at size 1.3): short ears, long tail, no stripes or pale nose; gait=longer steps when it runs (1.1)
  load="bags" | "jars" | None   coat="grey" (the one that leads) | "brown" | "dark"   legs hobbled: hobble=True
Check: blender -b --factory-startup --python blender/sets/animals.py -- OUT.png"""
import math, os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import people as P
from people import A, Rx, Rz, ik, unit
COAT = {"grey": (.30, .275, .245), "brown": (.17, .115, .075), "dark": (.085, .062, .048), "bay": (.135, .062, .032), "black": (.040, .030, .026)}


def donkey(m, pos, heading, g, walk=None, graze=0., look=0., ears=0., sway=0., load=None, coat="grey", hobble=False, size=1., horse=False, gait=.62):
    c, dark, pale = A(*COAT[coat]), A(*COAT[coat]) * .30, A(.50, .455, .39); B = Rz(-heading) * size; o = A(pos[0], pos[1], g); side = Rz(-heading)[:, 0]
    d = walk or 0.; bob = .012 * math.cos(4 * math.pi * d / .8) if walk is not None else 0.; at = lambda *v: o + B @ A(v[0], v[1], v[2] + bob)

    def coat_loft(P_, R_, n=20, per=5, tint=None, col=c, sd=side):      # tint(local points) -> 0..1 towards (dark, pale)
        m.loft(P_, np.asarray(R_, float) * size, col, 1, sd, n, per); V = (m.V[-1] - o) @ B / size ** 2; C = np.array(m.C[-1])
        if tint: dk, pl = tint(V); C = C * (1 - dk[:, None]) + dark * dk[:, None]; C = C * (1 - pl[:, None]) + pale * pl[:, None]
        C *= (1 + .10 * np.sin(V[:, 1] * 41 + 3 * np.sin(V[:, 2] * 29)) * np.sin(V[:, 0] * 37 + 2))[:, None]; m.C[-1] = C
    s_ = P.smooth
    def body(V):
        x, y, z = V.T; top = s_(z, .86, .92); return (np.zeros(len(V)), np.zeros(len(V))) if horse else (top * (1 - s_(np.abs(x), .015, .035)) + (1 - s_(np.abs(y - .30), .014, .034)) * s_(z, .62, .72) * (1 - top * 0) * .9, 1 - s_(z, .50, .60))
    coat_loft([at(0, -.545, .80), at(0, -.50, .79), at(0, -.36, .775), at(0, -.12, .745), at(0, .12, .74), at(0, .32, .765), at(0, .45, .79), at(0, .50, .80)],
              [(.05, .07), (.125, .15), (.175, .205), (.205, .225), (.20, .225), (.165, .225), (.115, .17), (.05, .08)], 28, 6, lambda V: tuple(np.clip(q, 0, 1) for q in body(V)))
    # neck and head: the head swings down to graze
    low = lambda a, b: A(*a) * (1 - graze) + A(*b) * graze; L = lambda v: at(*v); turn = lambda v: (Rz(-look * .9) @ (v - A(0, .42, .9))) + A(0, .42, .9)
    poll = turn(low((0, .74, 1.20), (0, .98, .50))); mid = turn(low((0, .60, 1.05), (0, .78, .72))); nose = turn(low((0, 1.04, .90), (0, 1.10, .09))); hd = unit(nose - poll); hs = Rz(-look * .9) @ A(1, 0, 0); hu = np.cross(hs, hd)
    crest = lambda V: (np.zeros(len(V)), np.zeros(len(V)))
    coat_loft([L((0, .34, .84)), L((0, .47, .95)), L(mid), L(poll)], [(.10, .19), (.085, .15), (.066, .115), (.058, .085)], 20, 5, crest)
    q = lambda f, u=0., s=0.: poll + hd * f + hu * u + hs * s
    def face(V): f = (V - poll) @ hd; return .75 * s_(f, .36, .40) * s_((V - poll) @ hu * -1, -.01, .03) * 0, s_(f, .24, .31) * (not horse)
    coat_loft([L(q(-.045)), L(q(.03)), L(q(.13, -.008)), L(q(.24, .002)), L(q(.34, .008)), L(q(.40, .006))], [(.045, .055), (.072, .092), (.070, .092), (.050, .066), (.047, .055), (.026, .032)], 20, 6, face, sd=B @ hs / size)
    for s in (-1, 1):
        e = q(.115, .035, s * .060); m.ball(L(e), A(.013, .021, .019) * size, (c * .8 if horse else pale * .95), 1, B / size @ Rz(-look * .9), 10); m.ball(L(q(.115, .035, s * .066)), A(.011, .014, .013) * size, (.012, .008, .006), 2, B / size @ Rz(-look * .9), 10)
        m.ball(L(q(.385, .012, s * .020)), A(.008, .008, .008) * size, (.03, .022, .02), 1, n=6)
        back = math.radians(ears); r = q(-.01, .055, s * .040); up = unit(hu * math.cos(back) - hd * (.35 + math.sin(back)) + hs * s * .38) * (.55 if horse else 1); m.loft([L(r), L(r + up * .08), L(r + up * .17), L(r + up * .245)], np.array([(.020, .014), (.034, .014), (.030, .011), (.005, .004)]) * size, c * .9, 1, B @ np.cross(up, hd) / size, 12, 4)
        inner = r + unit(np.cross(hs, up)) * 0 + hd * .010; m.loft([L(inner + up * .03), L(inner + up * .09), L(inner + up * .19)], np.array([(.010, .006), (.022, .007), (.012, .005)]) * size, dark, 1, B @ np.cross(up, hd) / size, 10, 4)
    for t in np.linspace(0, 1, 15):                          # short upright mane
        a = (A(0, .40, 1.03) * (1 - t) + mid * t + hu * 0) if t < .5 else None; b0, b1, b2 = A(0, .40, 1.02), mid + unit(np.cross(hs, poll - mid)) * .112, poll + unit(np.cross(hs, poll - mid)) * .075
        c0 = (1 - t) ** 2 * b0 + 2 * t * (1 - t) * (b1 * 2 - (b0 + b2) / 2) + t * t * b2; n_ = unit(np.cross(hs, poll - A(0, .4, 1.02))); m.loft([L(c0 - n_ * .03), L(c0 + n_ * .018), L(c0 + n_ * .042)], np.array([(.012, .024), (.010, .022), (.003, .010)]) * size, dark, 1, side, 8, 2)
    # legs: walk = four beats, each foot three fifths of the time on the ground, never sliding
    S = gait
    for k, (fx, fy, ph) in enumerate(((-.095, .34, .25), (.095, .34, .75), (-.105, -.40, 0.), (.105, -.40, .5))):
        fore = k < 2; y, z = 0., 0.
        if walk is not None:
            p = (d / (S / .6) + ph) % 1
            if p < .6: y = S * (.5 - p / .6)
            else: u = (p - .6) / .4; y = S * (-.5 + float(s_(u, 0, 1))); z = .085 * math.sin(math.pi * u)
        elif k == 3: y = .05
        if hobble and fore: fx *= .8
        hip = o + B @ A(fx * (1.05 if fore else 1.1), fy + (0 if fore else -.02), .66 + bob); foot = o + B @ A(fx, fy + y + (.015 if fore else -.05), .075 + z)
        if fore: kn, foot = ik(hip, foot, .285, .305, B @ A(0, 1, .0)); pts, rr = [hip + B @ A(-fx * .55, -.01, .17), hip + B @ A(-fx * .15, 0, .07), hip - A(0, 0, .03), (hip + kn) / 2, kn, (kn + foot) / 2, foot], [.03, .092, .066, .044, .037, .025, .029]
        else: st, foot = ik(hip, foot, .30, .33, B @ A(0, -1, 0)); pts, rr = [hip + B @ A(-fx * .6, .03, .20), hip + B @ A(-fx * .2, .045, .08), hip + B @ A(0, .045, -.05), (hip + st) / 2 + B @ A(0, .025, 0), st, (st + foot) / 2, foot], [.03, .135, .10, .064, .042, .027, .030]
        zf = lambda V: (np.zeros(len(V)), .55 * (not horse) * (1 - s_(V[:, 2], .20, .42))); coat_loft(pts, [(r * (.66 if j < 4 else .85), r) for j, r in enumerate(rr)], 14, 5, zf)
        lift = Rx(-38 * min(1, z / .06)); f = B @ lift / size; m.loft([foot, foot + f @ A(0, .018, -.040) * size, foot + f @ A(0, .026, -.074) * size], np.array([(.027, .031), (.031, .036), (.037, .043)]) * size, (.045, .038, .032), 1, side, 12, 3)
        if hobble and fore: P.rope(m, [foot + B @ A(.034 * math.cos(a), .034 * math.sin(a), .05) for a in np.linspace(0, 6.5, 9)], .008)
    if hobble: P.rope(m, [o + B @ A(-.05, .355, .13), o + B @ A(0, .36, .11), o + B @ A(.05, .355, .13)], .008)
    t0 = A(0, -.54, .86); sw = math.sin(sway) * .10; m.loft([at(*t0), at(sw * .2, -.60, .74), at(sw * .7, -.61, .56), at(sw, -.595, .44)], np.array([.026, .019, .013, .013]) * size, c * .9, 1, side, 10, 4); m.loft([at(sw, -.595, .45), at(sw * 1.15, -.59, .34), at(sw * 1.25, -.585, .22)], np.array([.013, .028, .004]) * size, dark, 1, side, 10, 4)
    if horse: m.loft([at(*t0), at(sw * .3, -.68, .80), at(sw * .8, -.74, .60), at(sw * 1.2, -.75, .36), at(sw * 1.3, -.74, .20)], np.array([.030, .048, .055, .044, .006]) * size, dark, 1, side, 12, 4, fold=lambda th, u: 1 + .12 * np.sin(7 * th + 9 * u))
    if load:                                                 # a folded pad, a girth rope, and goat-hair bags or two jars in a net
        m.loft([at(0, -.22, .775), at(0, .0, .765), at(0, .20, .765)], np.array([(.215, .235), (.226, .245), (.212, .240)]) * size, (.20, .145, .10), 1, side, 26, 5)
        P.rope(m, [at(.235 * math.cos(a), .02, .755 + .255 * math.sin(a)) for a in np.linspace(0, 6.4, 22)], .010 * size)
        for s in (-1, 1):
            if load == "bags": m.loft([at(s * .17, .0, 1.0), at(s * .275, .0, .92), at(s * .325, .0, .76), at(s * .31, .0, .58), at(s * .27, .0, .53)], np.array([(.17, .05), (.21, .085), (.23, .115), (.21, .10), (.13, .05)]) * size, (.105, .075, .055), 1, Rz(-heading)[:, 1], 20, 5, lambda th, u: 1 + .05 * np.sin(4 * th + 9 * u))
            else: P.jar(m, at(s * .315, .0, .50), Rz(-heading), 1.45 * size); P.rope(m, [at(s * .10, .0, 1.03), at(s * .30, .10, .90), at(s * .43, .0, .66), at(s * .32, -.10, .52), at(s * .22, 0, .60)], .009 * size)
    return dict(muzzle=L(q(.40)), back=at(0, 0, 1.0))


if __name__ == "__main__":
    import bpy; from mathutils import Vector
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; m = P.Mesh()
    donkey(m, (0, 0), 78, 0, coat="grey"); donkey(m, (.2, 1.7), 82, 0, walk=.33, coat="brown", load="bags", look=-25); donkey(m, (2.0, 1.2), 110, 0, graze=1, coat="dark", hobble=True, ears=30); donkey(m, (-1.75, .6), 20, 0, walk=.1, load="jars"); P.show(m)
    bpy.ops.mesh.primitive_plane_add(size=30); q = bpy.data.materials.new("g"); q.diffuse_color = (.3, .25, .17, 1); q.use_nodes = True; q.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.3, .25, .17, 1); bpy.context.object.data.materials.append(q)
    sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[0].default_value = (.6, .68, .85, 1); s = bpy.data.objects.new("s", bpy.data.lights.new("s", "SUN")); s.data.energy = 3; s.rotation_euler = (.8, .3, .5); sc.collection.objects.link(s)
    cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); cam.data.lens = 45; cam.location = (.3, -5.2, 1.5); cam.rotation_euler = (Vector((.2, .7, .6)) - cam.location).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(cam); sc.camera = cam
    sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices(); [setattr(x, "use", x.type == "OPTIX") for x in pr.devices]; sc.cycles.device = "GPU"; sc.cycles.samples = 32; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 1280, 720; sc.view_settings.view_transform = "AgX"; sc.view_settings.exposure = .3
    sc.render.filepath = sys.argv[-1]; bpy.ops.render.render(write_still=True)
