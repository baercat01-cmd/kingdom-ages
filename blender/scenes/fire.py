"""Episode 1, "Two fires": the elders round the fire at the spring below Ramah, dusk and night (script lines 246-497). The memories between are in aphek.py, shiloh_gate.py, ashdod.py and mizpah.py."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets"))
import stage as S, people as P, animals as N
from people import A
S.load("ramah_spring_v1.blend", hide=("06 •", "07 •", "08 •", "Fire tongue", "Barrel", "Belly", "Cannon", "Hoof", "Soft hobble", "Slack", "Neck", "Head", "Muzzle", "Ear", "Eye", "Tail"), ground=("Slope • al-Ram working location",), scatter=((0, 0, 14),))
P.SPEC["father"].update(cloak=(.23, .165, .11), wrap=(.42, .36, .27))      # the farmer as he is dressed at Ramah (ramah_play.py)
SEAT = {"ephraim": (-1.52, .43), "judah": (1.48, .35), "manasseh": (0, 1.62), "benjamin": (-1.05, 1.42), "father": (1.72, 1.72)}; F = (0, 0)
FAR = [(-6, 2, 5), (6, 3.2, 4)]                                   # the other fires: x, y, how many men


def council(m, s, look={}, lean={}, cup=False, **k):
    """All five round the fire. They turn to whoever is speaking, a moment after he starts, and back to the fire when it goes quiet; look overrides that for one man."""
    S.flame(m, s, 0, 0, 0, 1., 95, logs=False); S.flame(m, s, *FAR[0][:2], 0, .7, 45, "far1", logs=False); S.flame(m, s, *FAR[1][:2], 0, .65, 40, "far2", logs=False)
    fire, tgt = A(0, .1, .35), A(0, .1, .35)
    for w, a, b, _ in s.shot["_say"]:
        if w in SEAT: tgt = S.mix(tgt, A(*SEAT[w], 1.2), S.ez(s.t, a, a + .55))
    for i, (w, p) in enumerate(SEAT.items()):
        m.ball(A(*p, .17), A(.33, .28, .19), (.36, .32, .26), 1, n=9)
        me = next((q for q, a, *_ in reversed(s.shot["_say"]) if a - .3 < s.t), "") == w; q = tgt if not me else A(*SEAT[next((o for o, *_ in reversed(s.shot["_say"]) if o != w and o in SEAT), "ephraim" if w != "ephraim" else "judah")], 1.2)
        base = fire if w == "manasseh" else q; tw = look.get(w); tw = base if tw is None else fire if tw == "fire" else A(*SEAT[tw], 1.2) if isinstance(tw, str) else tw(s) if callable(tw) else A(*tw); hd = S.toward(p, F); kw = dict(sit=.33, face=hd, look=tuple(tw), lean=lean.get(w, {"manasseh": 13, "father": 10, "judah": 7}.get(w, 4)))
        st = lambda r, f, z: A(p[0], p[1], 0) + P.Rz(-hd) @ A(r, f, z)
        if w == "manasseh": a, b = st(.0, .52, .0), st(.0, .42, .86); P.rod(m, a, b, .016); kw.update(left=(st(-.035, .40, .80), .8, None), right=(st(.035, .41, .70), .8, None))
        if w == "ephraim": a, b = st(.33, .30, 0), st(.27, .22, 1.35); P.rod(m, a, b); kw.update(right=(st(.27, .27, .80), .8, None))
        if w == "judah" and not cup: a, b = st(.36, .30, 0), st(.33, .12, 1.45); P.rod(m, a, b, .019); kw.update(right=(st(.31, .25, .74), .8, None))
        if w == "father": kw.update(left=(st(-.05, .36, .60), .6, None), right=(st(.06, .38, .59), .6, None))
        if cup and w in ("judah", "father"):
            u = s.ease(.8, 2.0); g = s.ease(2.2, 2.7); back = s.ease(3.0, 4.2); c = S.mix(A(1.35, .72, .72), A(1.55, 1.05, .86), u); c2 = S.mix(c, A(1.52, 1.38, .84), back); P.bowl(m, c2, .055, full=(.10, .03, .02)) if w == "father" else None
            if w == "judah": kw.update(right=(S.mix(c, A(1.30, .70, .62), back) - A(0, 0, .01), .7, None), look=SEAT["father"] + (1.1,))
            else: kw.update(left=(S.mix(A(1.50, 1.45, .62), c2 + A(.03, .05, -.01), S.ez(s.t, 1.4, 2.3)), .7, None), right=(A(1.62, 1.32, .60), .5, None), look=SEAT["judah"] + (1.1,), nod=10 * back)
        S.act(m, s, w, p, **kw, **k)
    for i, (x, hd, c) in enumerate(((-5, 200, "brown"), (-3, 160, "grey"))): N.donkey(m, (x, 6), hd, S.z(x, 6), graze=(0, s.ease(1, 3))[i] * .9, look=-18 + 10 * s.u, sway=s.t * 1.3, coat=c, hobble=True)
    for j, (x, y, n) in enumerate(FAR):
        for i in range(n): a = 1.1 + i * 6.283 / n + j; q = (x + 1.35 * S.math.cos(a), y + 1.35 * S.math.sin(a)); S.act(m, s, f"elder#{10 + j * 10 + i}", q, face=(x, y), sit=.22, lean=8, look=(x, y, .3))


def shot(id, cam, say=(), light="night", **k): cc = {q: k.pop(q) for q in ("secs", "wait", "exposure", "at") if q in k}; return dict(id=id, light=light, cam=cam, say=list(say), play=lambda m, s: council(m, s, **k), **cc)
def push(e, l, mm, d=.12): return lambda s: (tuple(S.mix(e, S.mix(e, l, d), s.u)), l, mm)            # a slow move in


W = dict(dusk=dict(light="dusk"), night={})
EPH, JUD, MAN, BEN, FAR_ = ((.35, -1.35, 1.12), (-1.52, .43, 1.03), 50), ((-.40, -1.30, 1.12), (1.48, .35, 1.03), 50), ((.25, -1.25, 1.10), (0, 1.62, 1.02), 58), ((.35, -1.10, 1.12), (-1.05, 1.42, 1.02), 58), ((-.45, -.95, 1.12), (1.72, 1.72, 1.03), 62)
near = lambda c, k: (tuple(S.mix(c[0], c[1], k)), (*c[1][:2], c[1][2] + .22 * k), c[2])      # the same angle, closer: the talk tightens toward "I will ask him"
OVER_J, OVER_E = ((2.05, -.35, 1.38), (-1.52, .43, .95), 42), ((-2.10, -.35, 1.38), (1.48, .35, .95), 42)      # past Judah's shoulder to Ephraim, and back
WIDE = ((-.9, -4.6, 1.55), (.35, 1.0, .85), 35)
SHOTS = [
    shot("F01-camp", lambda s: ((1.5 - .8 * s.u, -13 + .6 * s.u, 2.7), (.2, 2.4, 1.6), 28), light="dusk", secs=6, at="The last light in a valley"),
    shot("F02-cup", push((-.6, -3.3, 1.35), (1.3, 1.0, .9), 45), light="dusk", secs=5, cup=True),
    shot("F03-ephraim", EPH, [("ephraim", "I will speak to him about his sons.", .6)], light="dusk"),
    shot("F04-judah", JUD, [("judah", "And when he has heard you?", .6)], light="dusk"),
    shot("F05-ephraim", EPH, [("ephraim", "He will judge the matter.", .5)], light="dusk"),
    shot("F06-judah", JUD, [("judah", "And when he is dead?", 1.0)], light="dusk", look=dict(ephraim="fire")),
    shot("F07-nobody", WIDE, light="dusk", secs=3.5, look={w: "fire" for w in SEAT}),
    shot("F08-manasseh", push(*MAN), [("manasseh", "The last time I heard elders talk so sure of themselves, / we sent to Shiloh for the Ark.", 2.0)], light="dusk", look=dict(manasseh="fire")),
    shot("N01-young-man", push(*MAN), [("manasseh", "I was a young man. / We camped near Aphek; / the Philistines were at Aphek. / The first day, I helped carry a man back. / He was from my village.", 1.2)], look=dict(manasseh="fire")),
    shot("N02-stop-there", WIDE, [("judah", "You always stop there.", 1.6)], wait=2.5, look=dict(manasseh=lambda s: S.mix((0, .1, .35), (*SEAT["judah"], 1.2), s.ease(s.said(0) + 1.4, s.said(0) + 2.2)), judah="manasseh", ephraim="fire", benjamin="fire", father="fire")),
    shot("N03-dagon", push(*JUD), [("judah", "And the Philistines put the Ark in their god's house, / in Ashdod. / Right beside Dagon. // In the morning, / Dagon was lying on his face before it.", .6)], look=dict(judah="manasseh")),
    shot("N04-farmer-not-laughing", push(*FAR_), secs=4, look=dict(father="fire"), at="Laughter round the fire"),
    shot("N05-smile", MAN, secs=3, look=dict(manasseh=lambda s: S.mix((*SEAT["judah"], 1.2), (0, .1, .35), s.ease(1.6, 2.4)))),
    shot("N06-i-saw", OVER_J, [("ephraim", "I saw Samuel at Mizpah.", .5)]),
    shot("N07-so-did-i", OVER_E, [("judah", "So did I.", .6)]),
    shot("N08-remember", push(*EPH), [("ephraim", "Then you remember what we asked him to do.", 1.0)]),
    shot("N09-how-long", JUD, [("judah", "And how long shall we give him / to put his house in order?", .5)]),
    shot("N10-as-long", near(EPH, .12), [("ephraim", "As long as he needs.", .5)]),
    shot("N11-nahash", push(*near(JUD, .15)), [("judah", "Will the Philistines give him as long? / Will Nahash the Ammonite?", 1.0)]),
    shot("N12-benjamin", push(*BEN), [("benjamin", "You can see the road from my roof. / When men come up it, / I have time to shut the gate. // Once.", 1.5)]),
    shot("N13-gideon", push(*MAN), [("manasseh", "What did Gideon say, / when our fathers asked him, / his son and his grandson / to rule over them, / because he had saved them from Midian?", 1.0)], look=dict(manasseh="fire")),
    shot("N14-they-know", WIDE, secs=3, look={w: "fire" for w in SEAT}),
    shot("N15-gideon-said", near(MAN, .3), [("manasseh", "I will not rule over you. / Neither will my son. / The LORD shall rule over you.", 1.0)], look=dict(manasseh="fire")),
    shot("N16-abimelech", push((.75, -1.05, 1.10), (0, 1.62, 1.02), 58), [("manasseh", "Gideon's son Abimelech killed seventy of his brothers / on one stone. / The youngest, Jotham, hid and escaped. // Then all the men of Shechem / and all the house of Millo / gathered, / and made Abimelech king.", 1.5)], look=dict(manasseh="judah")),
    shot("N17-three-men", ((-1.3, -3.6, 1.4), (1.0, 1.0, .9), 42), [("father", "I took three men to Beersheba.", 1.2)], wait=2.2, look=dict(father="fire")),
    shot("N18-heard-none", push(*FAR_), [("father", "They walked two days, / there and back, / to speak for me. / His sons heard none of them.", 1.0)], look=dict(father="ephraim")),
    shot("N19-his-place", near(JUD, .25), [("judah", "Who will take his place?", 1.2)]),
    shot("N20-the-men-he-chose", near(FAR_, .3), [("father", "I have stood before the men he chose.", 1.2)], wait=1.5, look=dict(father="ephraim")),
    shot("N21-who-calls", push(*near(JUD, .3)), [("judah", "When the Philistines come, / who calls our men together?", 2.4), ("judah", "Then ask him for a king.", 1.0)]),
    shot("N22-you-ask", near(EPH, .3), [("ephraim", "You ask him.", .6)]),
    shot("N23-from-you", near(JUD, .42), [("judah", "He will hear it from you.", .8)]),
    shot("N24-i-will", push(*near(EPH, .35), .2), [("ephraim", "I will ask him.", 1.8)], wait=4.0, look=dict(ephraim="fire"))]
S.run("fire", SHOTS)
