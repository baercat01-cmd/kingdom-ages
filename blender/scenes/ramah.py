"""Episode 1, every scene at Ramah and on its ridge road, played on the built sets by the animated characters (E01-93).
Script of record: seasons/season-1/ep01-review-v8/script.md. Every line below is word for word from it, slashes included
(/ = a breath, // = a longer stop). Shot numbers are the rows of ep01-shots.csv.

This file is only data. Places are in the set sheet's own plan metres: x east, y SOUTH (down the page), heights above the ground
at that spot. Samuel's door is (9, 5.7), the lane runs from his gate (18, 7.8) down to the town gate (58, 7.8), the path from
there by (68, 15.5) and (90, 22) to the fork (128, 34). At the stone: x, y from the stone's own foot, his side is +x (the road).

S(shot, what happens, light, camera, cast, say=..., ...)
  camera    (eye, look-at, lens mm), or two of them = the camera moves from the first to the second
  who(...)  at = a spot, or a list of spots he walks through from `go` seconds at `v` m/s; face = what his body faces;
            look = [(second, what his eyes go to)]; R, L = right and left hand [(second, where)]; the other words are poses:
            lean, nod, brow, bob, z (stands on something), sit, wide (eyes). `feel` says what he is feeling: the pose serves it.
  say       (who, line, pause after it)
  under     this picture is cut in over the line of that shot, not after it
"""

D1, D2, D3 = "day1", "day2", "day3"          # the lights: 08:30 sun behind the elders; 11:00 high and hard; just after sunrise, golden
SHOTS = []


def S(shot, beat, light, cam, cast=(), **k):
    SHOTS.append(dict(shot=shot, beat=beat, light=light, cam=cam if isinstance(cam[0][0], tuple) else (cam, cam), cast=list(cast), scene=SCENE, place=PLACE, **k))


def who(name, at, face, feel="", **k): return dict(name=name, at=at, face=face, feel=feel, **k)
def gap(shot, what, owner="lead"): SHOTS.append(dict(shot=shot, beat=what, gap=owner, scene=SCENE, place=None))


DOOR, STEP = (9.0, 5.7), (9.12, 5.7)
# hands, as places on his own body: (across + right, forward, up) in metres, grip 0 open .. 1 fist
HANG, STAFF = None, "staff"
FOLDED = (.03, .27, .98, .5)

# ====================================================================== 1. The road up to Ramah, and in at the gate (Day 1)
SCENE, PLACE = "road up to Ramah", "ramah"
CLIMB = [(68, 15.5), (62.5, 11.0), (58, 7.8), (52, 7.7)]
FILE = [("judah", 5.0, .5), ("manasseh", 8.0, -.4), ("benjamin", 6.6, -.7), ("elder1", 9.6, .6), ("elder2", 11.4, -.3), ("elder3", 13.0, .5), ("elder4", 14.4, -.7), ("elder5", 16.4, .2), ("elder6", 18.3, -.5), ("elder7", 19.8, .7), ("elder8", 21.5, .0)]


def file(start, v=.95, first=0):              # the men strung out behind on the path: metres back from the front man, metres off its middle
    path = [(58, 7.8), (68, 15.5), (90, 22), (109, 28)]
    return [who(n, "trail", None, "tired; looking up at the town", trail=(path, start + back, off, v), R=[(0, STAFF)]) for n, back, off in FILE[first:]]


S("01-122a", "The elders climbing toward the hill town, strung out along the path, the houses above them.", D1, (((93.5, 26.5, 2.6), (67, 12.2, 1.9), 35), ((92.4, 26.0, 2.6), (66, 11.8, 1.9), 35)),
  [who("ephraim", "trail", None, "carrying the words he has to say; he walks ahead because he can't talk yet", trail=([(58, 7.8), (68, 15.5), (90, 22), (109, 28)], 15.0, 0, .95), R=[(0, STAFF)]),
   who("farmer", "trail", None, "footsore after five days; keeps his eyes on the ground", trail=([(58, 7.8), (68, 15.5), (90, 22), (109, 28)], 18.6, .5, .95), R=[(0, STAFF)], nod=8)] + file(17.5, first=0),
  script="The elders climbing toward the hill town", dur=5, card="Ramah.", sound="sandals and staffs on stone, a donkey, a dog up in the town")
S("01-122b", "The Ephraim elder, ahead, hears the farmer behind him. He slows until the farmer catches up.", D1, (((60.6, 10.6, 1.55), (66.5, 14.6, 1.25), 50), ((60.3, 10.2, 1.55), (65.6, 13.9, 1.25), 50)),
  [who("ephraim", "trail", None, "he won't go in without the man whose case it is", trail=([(58, 7.8), (68, 15.5), (90, 22)], 11.0, -.35, [(0, .95), (1.4, .25), (3.4, .85)]), look=[(1.3, "farmer"), (3.6, (58, 7.8, 1.4))], R=[(0, STAFF)]),
   who("farmer", "trail", None, "surprised to be waited for; straightens", trail=([(58, 7.8), (68, 15.5), (90, 22)], 14.1, .45, [(0, 1.05), (3.2, .85)]), look=[(0, (64, 12.5, .2)), (2.0, "ephraim"), (3.8, (58, 7.8, 1.4))], R=[(0, STAFF)], nod=5)] + file(14.4),
  dur=5.5)
S("01-122c", "They go in at the gate together.", D1, ((64.2, 8.5, 1.65), (54.0, 7.7, 1.2), 40),
  [who("ephraim", [(61.2, 10.0), (58.6, 7.45), (49, 7.35)], (50, 7.4), "braced", go=0, v=.95, R=[(0, STAFF)], look=[(0, (40, 7.6, 1.6)), (2.6, "farmer"), (3.6, (30, 7.6, 1.6))]),
   who("farmer", [(61.9, 10.9), (59.0, 8.15), (49, 8.2)], (50, 8.2), "looks up at the gate and the street as he goes under it", go=0, v=.98, R=[(0, STAFF)], look=[(0, (57, 8, 2.4)), (2.8, (40, 7.8, 1.5))])],
  dur=5, sound="the footsteps change as they come off the path into the lane")

# ====================================================================== 2. Samuel's courtyard, Day 1: the demand
SCENE = "courtyard, Day 1"
E1, F1, F1B, J1, M1, B1, SAM = (11.95, 6.3), (12.75, 7.1), (12.1, 7.05), (13.1, 7.9), (12.05, 8.15), (13.85, 7.1), (11.3, 5.9)


def yard1(ephraim=None, farmer=None, eyes="samuel", drop=()):
    c = [who("ephraim", E1, SAM, "formal, sorry, not moving", R=[(0, STAFF)], look=[(0, eyes)]), who("farmer", F1, SAM, "keeps behind the elder's shoulder", R=[(0, STAFF)], look=[(0, eyes)], nod=4),
         who("judah", J1, SAM, "impatient", R=[(0, STAFF)], look=[(0, eyes)]), who("manasseh", M1, SAM, "watching, still", R=[(0, "staff2")], L=[(0, "staff2")], look=[(0, eyes)]), who("benjamin", B1, SAM, "glances at the lane, then back", R=[(0, STAFF)], look=[(0, eyes)]),
         who("woman", (10.02, 6.32), (10.6, 7.0), "goes on baking; she has fed judges' guests for years, but she is listening", sit=.10, R=[(0, (.10, .42, .62, .4))], L=[(0, (-.12, .40, .58, .3))], look=[(0, (10.6, 7.0, .7))])]
    for x in c:
        if x["name"] == "ephraim": x.update(ephraim or {})
        if x["name"] == "farmer": x.update(farmer or {})
    return [x for x in c if x["name"] not in drop]


S("01-123", "The elders fill the yard and the lane. The door opens and Samuel comes out.", D1, ((16.9, 7.9, 2.75), (9.6, 5.75, 1.1), 45),
  yard1() + [who("samuel", [(7.9, 5.7), (9.75, 5.7)], (12, 6), "he heard them come; doesn't yet know why so many", go=1.4, v=.7, look=[(0, (11, 5.9, 1.4)), (3.4, (14, 8, 1.5))])],
  crowd="day1", dur=5.5, door=[(.5, 0), (1.5, 1)], sound="murmur, a goat; the door bar; the murmur stops")
S("01-124", "His face opens. He goes straight to the Ephraim elder, touches his arm, starts to draw him toward the house. The elder stays where he is.", D1, (((11.7, 8.75, 1.6), (11.05, 5.95, 1.22), 32), ((11.75, 8.45, 1.6), (11.3, 5.95, 1.25), 35)),
  yard1(ephraim=dict(look=[(0, "samuel"), (4.1, (10.9, 6.2, .9))], lean=[(0, 0), (3.2, 0), (3.7, -2)]), drop=("benjamin", "farmer", "judah", "manasseh")) + [who("samuel", [(9.75, 5.7), SAM], "ephraim", "gladness: an old friend at his door; then the arm under his hand does not give", go=.1, v=.85, look=[(0, "ephraim")], brow=[(0, .8), (3.6, .8), (4.6, -.2)],
       R=[(0, HANG), (1.5, ("on", "ephraim", -.24, .13, 1.08, .45))], twist=[(0, 0), (2.5, 0), (3.2, -16), (4.3, -4)], lean=[(0, 3), (2.4, 4), (3.2, -3), (4.3, 2)])],
  crowd="day1", dur=5.5)
S("01-125", "Samuel looks past him at the men filling the lane.", D1, ((12.55, 7.2, 1.58), (11.0, 5.75, 1.46), 55),
  yard1(drop=("farmer", "manasseh", "judah")) + [who("samuel", SAM, "ephraim", "counting them, and understanding this is no visit", look=[(0, "ephraim"), (.7, (15, 8.0, 1.5)), (1.6, (20, 7.8, 1.3))], R=[(0, ("on", "ephraim", -.24, .13, 1.08, .3)), (1.3, HANG)], brow=[(0, .3), (1.8, -.3)])],
  crowd="day1", dur=2.8)
S("01-126", "\"Here, then.\" The visit is over; the hearing has begun.", D1, ((12.4, 7.0, 1.58), (11.0, 5.75, 1.5), 65),
  yard1(drop=("farmer", "manasseh", "judah")) + [who("samuel", SAM, "ephraim", "a judge again: he will hear it where it stands", look=[(0, (15, 8, 1.5)), (.3, "ephraim")], brow=-.2, nod=[(0, 0), (.6, 3), (1.6, 0)])],
  crowd="day1", say=[("samuel", "Here, then.", .8)])
S("01-127", "The Ephraim elder says it: careful, he has carried this up the hill.", D1, (((10.3, 5.95, 1.55), (11.95, 6.3, 1.5), 45), ((10.42, 5.98, 1.55), (11.95, 6.3, 1.5), 50)),
  yard1(ephraim=dict(feel="dread and duty; he makes himself look at his friend for the first half, and can't for 'your sons'", look=[(0, (11.2, 6.1, .9)), (.5, "samuel"), (4.0, (11.3, 6.2, 1.0)), (6.6, "samuel")], nod=[(0, 6), (.8, 0), (4.0, 5), (6.6, 0)], brow=.4),
        farmer=dict(look=[(0, "samuel"), (4.4, (12, 6.3, .4)), (8.5, "samuel")])) + [who("samuel", SAM, "ephraim", "listens without moving", look=[(0, "ephraim")])],
  crowd="day1", say=[("ephraim", "Look, / you have grown old, / and your sons have not walked in your ways. // Now appoint a king for us / to judge us, / like all the nations.", 1.0)], ref="8:5")
S("01-128", "Samuel's face.", D1, (((12.05, 7.2, 1.56), (11.0, 5.75, 1.5), 85), ((12.03, 7.17, 1.56), (11.0, 5.75, 1.5), 85)),
  yard1(drop=("farmer", "manasseh", "judah", "ephraim")) + [who("samuel", SAM, E1, "struck. Old age he could answer; not his sons", look=[(0, (11.95, 6.3, 1.5)), (1.6, (11.8, 6.6, 1.0)), (3.2, (11.95, 6.3, 1.45))], brow=[(0, -.1), (1.5, .5)], nod=[(0, 0), (1.6, 4), (3.4, 1)])],
  crowd="day1", dur=4, hold=True)
S("01-129", "\"My sons.\"", D1, ((12.03, 7.17, 1.56), (11.0, 5.75, 1.5), 85),
  yard1(drop=("farmer", "manasseh", "judah", "ephraim")) + [who("samuel", SAM, E1, "says it to himself; it is not a question", look=[(0, (11.95, 6.3, 1.45)), (1.2, (11.6, 6.6, .8))], brow=.4, nod=2)],
  crowd="day1", say=[("samuel", "My sons.", 1.0)], slow=1.4)
S("01-130", "The farmer steps forward.", D1, ((10.35, 5.75, 1.55), (12.1, 6.85, 1.35), 42),
  yard1(farmer=dict(at=[F1, F1B], go=.2, v=.55, feel="terrified of the crowd, but it is his case; for once he looks straight at a man", look=[(0, (11.6, 6.4, .6)), (1.0, "samuel")], face=SAM, nod=0),
        ephraim=dict(look=[(0, "samuel"), (.6, "farmer")])) + [who("samuel", SAM, "farmer", "turns to the voice", look=[(0, "farmer")])],
  crowd="day1", say=[("farmer", "They would not hear my witnesses.", .7)], lead_in=1.3)
S("01-131", "A judge, at once.", D1, ((12.75, 6.75, 1.55), (11.0, 5.72, 1.48), 60),
  yard1(farmer=dict(at=F1B, face=SAM), drop=("manasseh", "judah", "benjamin", "ephraim")) + [who("samuel", SAM, F1B, "here is something he can do: call them, hear them", look=[(0, "farmer")], brow=-.3, lean=[(0, 0), (.5, 5)])],
  crowd="day1", say=[("samuel", "Where are they?", .5)], lead_in=.2)
S("01-132", "\"At home.\" A beat. He could not ask them again.", D1, ((10.6, 5.95, 1.53), (12.1, 7.05, 1.47), 55),
  yard1(farmer=dict(at=F1B, face=SAM, feel="ashamed, not for himself: for having spent their goodwill", look=[(0, "samuel"), (1.3, (11.5, 6.3, .3)), (3.0, "samuel")], nod=[(0, 0), (1.4, 8), (3.0, 1)], brow=.4)) + [who("samuel", SAM, F1B, look=[(0, "farmer")])],
  crowd="day1", say=[("farmer", "At home.", 1.6), ("farmer", "I could not ask them to walk again.", .8)])
S("01-133", "Samuel takes that in: the remedy he reached for is already spent.", D1, ((12.05, 7.2, 1.56), (11.0, 5.75, 1.5), 85),
  yard1(farmer=dict(at=F1B, face=SAM), drop=("farmer", "manasseh", "judah", "ephraim")) + [who("samuel", SAM, F1B, "he sees four days' walk each way, for nothing, and whose sons did it", look=[(0, (12.1, 7.05, 1.4)), (1.2, (12.4, 7.6, .4)), (2.4, (12.0, 7.0, 1.4))], brow=[(0, -.2), (1.4, .6)], nod=[(0, 1), (1.5, 6), (2.6, 2)])],
  crowd="day1", dur=3.2, hold=True)
S("01-134", "\"Stay tonight.\"", D1, ((12.75, 6.75, 1.55), (11.0, 5.72, 1.48), 60),
  yard1(farmer=dict(at=F1B, face=SAM), drop=("manasseh", "judah", "benjamin", "ephraim")) + [who("samuel", SAM, F1B, "gentle; he has no answer and won't pretend to one", look=[(0, "farmer"), (1.5, "ephraim")], nod=2, brow=.2)],
  crowd="day1", say=[("samuel", "Stay tonight.", .9)], slow=1.2)
S("01-135", "He starts inside, notices the farmer still standing in the sun, steps aside and gestures him into the shade of the house.", D1, ((13.35, 7.3, 1.65), (10.2, 5.65, 1.1), 35),
  yard1(farmer=dict(at=[F1B, (11.75, 5.95), (9.5, 5.7)], go=4.0, v=.6, face=DOOR, look=[(0, "samuel"), (3.2, (9.0, 5.7, 1.0)), (4.4, "samuel")], nod=[(0, 2), (4, 6)], feel="doesn't think it can be meant for him"), ephraim=dict(at=(12.95, 6.1), look=[(0, "samuel"), (4.4, "farmer")]), drop=("judah", "benjamin")) +
  [who("samuel", [(10.7, 5.7), (9.85, 5.45), (9.72, 5.1)], F1B, "a small courtesy when there is nothing else to give", go=.1, v=.6, look=[(0, (9, 5.7, 1.3)), (1.6, (12.1, 7.05, 1.4)), (4.6, "farmer")], turn=(1.4, 2.4), R=[(0, HANG), (2.5, (.30, .46, 1.02, 0)), (3.3, (-.18, .50, .98, 0))], brow=.3)],
  crowd="day1", dur=6.0)

# ====================================================================== 3. Samuel's house, Night 1
SCENE, N1 = "Samuel's house, Night 1", "lamp"
MAT, LAMP, LAMP_Z = (5.78, 3.92), (6.24, 4.40), .40           # the lamp stands on a low stone at his left hand, its flame level with his chest


def sat(feel, **k): return who("samuel", MAT, (5.72, 6.0), feel, **{**dict(sit=.06, against=True, lean=-7, feet="ground", R=[(0, (.20, .40, .47, .3))], L=[(0, (-.20, .38, .47, .3))], look=[(0, (*LAMP, LAMP_Z + .05))]), **k})


S("01-143", "One clay lamp. Samuel on a mat, his back against the pillar. He looks at the flame a long time.", N1, (((4.0, 6.8, 1.0), (6.5, 4.4, .72), 35), ((4.25, 6.45, .98), (6.35, 4.35, .72), 35)),
  [sat("emptied out; he is listening for a voice and hearing his own")], script="One clay lamp. Samuel on a mat", dur=6, card="Ramah. Night.", sound="insects, a dog a long way off, the small sound of the flame")
S("01-144", "The flame.", N1, ((5.80, 5.22, .50), (*LAMP, LAMP_Z + .05), 100), [sat("")], dur=3, match="Shiloh lamp bowl: flame in the middle of the frame, the same height")
gap("01-145", "MATCH CUT. Shiloh, when Samuel was a boy: the lamp of God, the boy on his mat, GOD (V.O.) \"Samuel, / Samuel.\" [3:10], the boy's eyes open (01-145 to 01-147)")
S("01-148", "The old man's eyes, in the same place in the frame. Ordinary night sounds come back.", N1, ((5.92, 4.86, .80), (5.84, 4.02, .785), 85),
  [sat("coming back from fifty years ago", look=[(0, (*LAMP, LAMP_Z + .05))], blinkless=True, wide=.3)], script="MATCH CUT to the old man's eyes", dur=3, sound="insects, a dog", match="the boy's eyes in shiloh_boy.py B3: 55 % across, half-way down, the same size")
S("01-149", "A long time before he speaks.", N1, ((5.25, 5.28, .82), (5.77, 3.98, .79), 85),
  [sat("the worst thing he knows about himself", look=[(0, (*LAMP, LAMP_Z + .05)), (1.7, (5.6, 5.6, .5))], brow=.4)], say=[("samuel", "I made them judges.", 1.0)], lead_in=2.2, slow=1.3)
S("01-150", "He rubs the heel of his hand against his eyes.", N1, ((4.95, 5.75, .85), (5.76, 4.0, .62), 50),
  [sat("sixty-one and not slept", nod=[(0, 6), (.6, 14), (2.2, 14), (2.9, 4)], blink=[(0, 0), (.5, 1), (2.4, 1), (2.8, 0)], R=[(0, (.20, .40, .47, .3)), (.2, ("eyes",)), (2.3, (.20, .40, .47, .3))])], dur=3.2)
S("01-151", "\"They have asked me for a king.\"", N1, ((5.25, 5.28, .82), (5.77, 3.98, .79), 85),
  [sat("a report, to someone who already knows", look=[(0, (5.6, 5.6, .5)), (.9, (5.4, 6.8, 2.2))], brow=.2, nod=[(0, 2), (1, -5)])], say=[("samuel", "They have asked me for a king.", 1.0)], lead_in=.8, slow=1.2)
S("01-152", "Everything drops out. The whole speech plays on Samuel's face. Nothing else.", N1, (((5.28, 5.42, .84), (5.77, 3.98, .76), 70), ((5.42, 5.10, .82), (5.77, 3.98, .81), 85)),
  [sat("he knows the voice before the first word is over. 'Not you': it should be a comfort and it is worse. 'Now listen to their voice': he would rather have been told no", brow=[(0, .2), (1.5, .6), (9, .1), (22, -.2), (34, .5)],
       look=[(0, (5.4, 6.8, 2.2)), (2.2, (5.3, 6.6, 1.1)), (9, (*LAMP, LAMP_Z + .05)), (20, (5.2, 6.4, .8)), (33, (*LAMP, LAMP_Z + .05)), (41, (5.4, 6.8, 1.6))], nod=[(0, -5), (2.2, 0), (9, 6), (20, 1), (33, 7), (41, -2)])],
  say=[("god", "Listen to the voice of the people / in all that they say to you. // For it is not you they have rejected, / but me they have rejected / from being king over them. // According to all the deeds they have done / from the day I brought them up out of Egypt / to this day, / in that they have forsaken me / and served other gods, / so they are doing to you also. // Now listen to their voice. / Only, you must solemnly warn them, / and declare to them the ways of the king / who will reign over them.", 4.0)],
  lead_in=2.0, sound="SILENCE: insects, dog and flame all stop, 2 s before the voice and until the lamp goes out", ref="8:7-9")
S("01-153", "He reaches out and pinches out the lamp. Black.", N1, ((5.55, 5.60, .62), (6.12, 4.40, .44), 60),
  [sat("he has his orders", L=[(0, (-.20, .38, .47, .3)), (.4, ("world", LAMP[0] - .02, LAMP[1] - .04, LAMP_Z + .07, .55)), (1.45, ("world", LAMP[0] - .02, LAMP[1] - .04, LAMP_Z + .05, .95))], lean=[(0, -7), (.4, -7), (1.5, 8)], look=[(0, (*LAMP, LAMP_Z + .05))])], dur=3, out=1.9, sound="the wick; then nothing")

# ====================================================================== 4. The ridge road and the standing stone, first light (Day 2)
SCENE, PLACE, FL = "standing stone, first light", "stone", "firstlight"
S("01-163", "Samuel walking alone, his mantle pulled round him. The stone ahead of him, off the road.", FL, (((6.1, 16.6, 1.6), (2.6, 2.2, 1.1), 35), ((5.2, 12.8, 1.6), (2.0, .6, 1.05), 35)),
  [who("samuel", [(4.3, 10.6), (3.7, 7.2), (3.1, 5.4)], (.6, 0), "cold, no sleep, walking because lying there was worse", go=-1, v=1.0, look=[(0, (0, 0, 1.1))], R=[(0, STAFF)], L=[(0, (.06, .20, 1.18, .8))], lean=5)],
  script="Samuel walking alone, his mantle pulled round him", dur=4.6, card="Between Mizpah and Shen. First light.", sound="wind in dry grass, one lark, his staff on the stones")
S("01-164", "He puts his hand on it; his thumb finds the hollow. Now we see his face.", FL, ((.02, -1.72, 1.50), (.42, .04, 1.30), 38),
  [who("samuel", (.66, .10), (0, .02), "he has not been here for years and his hand still knows the place", R=[(0, (.12, .30, 1.0, .2)), (.5, ("stone", .03, .06)), (1.4, ("stone", -.01, -.03)), (2.1, ("stone", 0, 0))], L=[(0, STAFF)], look=[(0, (.17, .05, 1.2)), (2.8, (-3, .4, 1.4))], nod=[(0, 8), (2.8, 0)], brow=[(0, 0), (2.6, .4)])], dur=4.4)
S("01-165", "\"Hitherto.\" Barely aloud.", FL, ((-.02, -1.12, 1.52), (.60, .09, 1.50), 75),
  [who("samuel", (.66, .10), (0, .02), "the word he gave the stone; tonight it sounds like the end of something", R=[(0, ("stone", 0, 0))], L=[(0, STAFF)], look=[(0, (-3, .4, 1.4)), (1.8, (.17, .05, 1.2))], brow=.4, whisper=True)],
  say=[("samuel", "Hitherto.", 1.2)], lead_in=1.0, slow=1.6)
S("01-166", "He waits. Wind. This time he takes his hand away.", FL, ((.80, -.62, 1.30), (.18, .06, 1.20), 70),
  [who("samuel", (.66, .10), (0, .02), "no answer comes", R=[(0, ("stone", 0, 0)), (2.7, ("stone", .05, -.02)), (3.2, (.17, .22, .92, .15))], L=[(0, STAFF)], look=[(0, (-8, 2, 1.0)), (2.4, (.17, .05, 1.2))], nod=[(0, 0), (2.4, 8)])], dur=4.8, hold=True, sound="wind")
SCENE, PLACE = "standing stone, first light", "ramah"
S("01-167", "CUT TO: his hand on his own doorpost at Ramah.", D2 + "early", ((10.2, 5.6, 1.42), (9.02, 6.2, 1.24), 55),
  [who("samuel", (9.52, 6.52), (8.6, 6.45), "the same hand, the same height; a house he has to go into and come out of", R=[(0, ("world", 9.0, 6.27, 1.24, .05))], L=[(0, STAFF)], look=[(0, (9.0, 6.2, 1.2))], nod=8)], script="his hand on his own doorpost at Ramah", dur=2.4, match="the hand on the stone: same size, same place in the frame")

# ====================================================================== 5. The courtyard and lane, Day 2: the ways of the king, and the answer
SCENE = "courtyard, Day 2"
E2, F2, J2, B2, M2, SON, DAD = (12.0, 6.55), (13.75, 7.15), (13.0, 8.35), (12.35, 8.85), (11.55, 8.95), (15.55, 7.75), (15.98, 8.22)
CS, CSCLOSE = ((11.55, 5.88, 1.62), (9.12, 5.7, 1.56), 50), ((11.3, 5.88, 1.62), (9.12, 5.7, 1.62), 100)      # Samuel on his step, from where the elder stands; and close. Over the speech the camera comes in with the list (170 wide, 174, 179, 187, 189 closest), then drops back to its widest at 191
WOMAN = dict(sit=.10, R=[(0, (.10, .42, .60, .4))], L=[(0, (-.12, .40, .56, .3))])


def step(feel, **k): return who("samuel", STEP, (12, 6.6), feel, z=.15, **{**dict(look=[(0, "ephraim")], R=[(0, HANG)], brow=-.1), **k})


GRIP = {}                                      # from 172 to 190 the father keeps hold of his son in every shot
def yard2(**over):
    over = {**over, **{n: {**g, **over[n]} if n in over and over[n] is not None else over.get(n, g) for n, g in GRIP.items()}}
    c = [who("ephraim", E2, STEP, "holds still under it; he asked for this", R=[(0, STAFF)], look=[(0, "samuel")]), who("farmer", F2, STEP, "listening for his own field in it", R=[(0, STAFF)], look=[(0, "samuel")], nod=2), who("judah", J2, STEP, "jaw set; has decided already", R=[(0, STAFF)], look=[(0, "samuel")]),
         who("benjamin", B2, STEP, "weighing it", R=[(0, STAFF)], look=[(0, "samuel")]), who("manasseh", M2, STEP, "he has heard a camp shout before", R=[(0, "staff2")], L=[(0, "staff2")], look=[(0, "samuel")]),
         who("son", SON, STEP, "bored until 'chariots'", look=[(0, "samuel")]), who("dad", DAD, STEP, "hears every word as about his boy", look=[(0, "samuel")]),
         who("woman", (10.02, 6.32), (10.6, 7.0), "baking since dawn", **WOMAN, look=[(0, (10.6, 7.0, .7))])]
    return [{**x, **over.get(x["name"], {})} for x in c if over.get(x["name"], 1) is not None]


WRIST = ("on", "son", -.29, -.06, .92, .85)      # the father's hand round his son's left wrist
HELD = dict(L=[(0, (-.27, -.06, .92, .2, "down"))])
S("01-168", "Hard high light. The yard and the lane packed. Samuel on his threshold step.", D2, (((14.3, 4.75, 4.15), (11.3, 7.9, .7), 26), ((14.0, 4.75, 4.1), (11.0, 7.7, .75), 26)),
  yard2() + [step("he has said it all once to himself on the road back")], crowd="day2", say=[("narrator", "Samuel told the people who had asked him for a king / everything the LORD had said.", .6)], ref="8:10", lead_in=.6, sound="a hundred men being quiet; the oven; a donkey in the lane")
S("01-169", "Samuel finds the Ephraim elder in the crowd and speaks to him first.", D2, ((14.6, 8.0, 1.85), (9.4, 5.75, 1.5), 55),
  yard2(judah=None, farmer=None) + [step("looks for the one man who will understand it", look=[(0, (15, 9, 1.4)), (.9, (13, 7, 1.4)), (1.5, "ephraim")])], crowd="day2", dur=2.6)
S("01-170", "Not shouting; a judge reading out terms.", D2, (((13.7, 6.05, 1.78), (9.3, 5.8, 1.30), 35), ((13.35, 6.05, 1.76), (9.3, 5.8, 1.32), 35)), yard2(farmer=None) + [step("steady: this is a contract and he will read all of it", look=[(0, (12, 6.55, 1.5)), (3.6, (14.5, 8, 1.4))])],
  crowd="day2", say=[("samuel", "These will be the ways of the king / who will reign over you.", .8)], ref="8:11")
S("01-171", "Sons.", D2, (((12.5, 5.65, 1.60), (9.12, 5.75, 1.32), 45), ((12.25, 5.65, 1.60), (9.12, 5.75, 1.34), 45)), yard2(ephraim=None, farmer=None) + [step("goes along the faces, one at a time", look=[(0, (14.5, 8, 1.4)), (3.0, (15.6, 7.8, 1.4)), (6.2, (13, 8.4, 1.4))], R=[(0, HANG), (1.2, (.24, .34, 1.02, .1)), (5.2, (.30, .30, .96, .1)), (7.6, HANG)])],
  crowd="day2", say=[("samuel", "He will take your sons / and put them in his own service: / some with his chariots, / some as his horsemen. / Some will run ahead of his chariots.", .6)], ref="8:11")
S("01-172", "At \"chariots\" a young man at the back leans forward. His father follows his gaze, then closes a hand round his son's wrist.", D2, (((13.8, 8.4, 1.5), (15.85, 7.98, 1.22), 45), ((13.95, 8.4, 1.5), (15.85, 7.98, 1.2), 45)),
  yard2(farmer=None, judah=None, benjamin=None, son=dict(feel="he has never seen a chariot and wants to", look=[(0, (14.5, 9, 1.2)), (.6, "samuel")], lean=[(0, 0), (.7, 9)], brow=.7, L=[(0, HANG), (2.6, (-.27, -.06, .92, .2, "down"))]),
        dad=dict(look=[(0, "samuel"), (1.4, "son"), (2.2, "samuel"), (3.0, "son")], R=[(0, HANG), (2.6, WRIST)], brow=[(0, 0), (1.6, .5)], face=(12.5, 6.4))) + [step("")], crowd="day2", under="01-171", dur=5.2)
GRIP.update(son=HELD, dad=dict(R=[(0, WRIST)]))
gap("01-173", "Illustration under the line: the same young man runs ahead of a chariot, the horses close behind him, his breath failing")
S("01-174", "Captains, ploughing, harvest, weapons.", D2, (CS, ((11.1, 5.85, 1.62), (9.12, 5.7, 1.6), 50)), yard2(ephraim=None, farmer=None) + [step("the list gets longer and he does not hurry it", look=[(0, (13, 8.4, 1.4)), (4, (12.3, 8.8, 1.4)), (8, (13.7, 7.2, 1.4)), (12, (16, 8, 1.4))], L=[(0, HANG), (4.2, (-.22, .33, 1.0, .1)), (10, HANG)])],
  crowd="day2", say=[("samuel", "He will make some captains over thousands, / others over fifties. / He will put men to plough his ground, / and reap his harvest, / and make his weapons / and the fittings for his chariots.", .8)], ref="8:12")
S("01-175", "Daughters.", D2, ((12.4, 7.0, 1.46), (9.6, 6.0, 1.08), 37), yard2(ephraim=None, farmer=None) + [step("his eyes go down to the woman at the oven beside him, and stay there", look=[(0, (13, 8, 1.4)), (1.4, (10.02, 6.32, .8))], nod=[(0, 0), (1.5, 9)], brow=.2)],
  crowd="day2", say=[("samuel", "He will take your daughters / to be his perfumers, / his cooks, / and his bakers.", .6)], ref="8:13")
S("01-176", "The woman of Samuel's household, who has been baking for the visitors since dawn.", D2, ((11.5, 6.3, 1.1), (10.12, 6.45, .62), 40),
  yard2(ephraim=None, woman=dict(stops=(1.0, 3.0), look=[(0, (10.6, 7.0, .7)), (1.0, (12.5, 7.2, 1.4)), (3.0, (10.6, 7.0, .7))], feel="her hands stop at 'bakers'; she looks up at the men she has fed, then goes back to the dough")) + [step("")], crowd="day2", under="01-175", dur=4)
gap("01-177", "Illustration under the line: she kneads at a long royal trough among strangers; her own oven at home stands cold (01-177, 01-178)")
S("01-179", "Fields, vineyards, olives; a tenth.", D2, (((11.55, 6.2, 1.60), (9.12, 5.7, 1.50), 72), ((11.35, 6.15, 1.60), (9.12, 5.7, 1.51), 72)), yard2(ephraim=None, farmer=None) + [step("he finds the farmer for 'the best of them'", look=[(0, (12, 6.5, 1.4)), (3.2, (13.75, 7.15, 1.45)), (8.5, (12.35, 8.85, 1.4)), (12, (13.0, 8.35, 1.4))], R=[(0, HANG), (3.0, (.22, .36, 1.0, .3)), (7, HANG)])],
  crowd="day2", say=[("samuel", "He will take your fields, / your vineyards, / your olive groves, / the best of them, / and give them to his servants. // He will take a tenth of your grain / and of the yield of your vineyards, / and give it to his officials and his servants.", .7)], ref="8:14-15")
gap("01-180", "Illustration under the line: an official walks a field with a scribe marking a potsherd; at the edge of the field, a well-head")
S("01-181", "The farmer from Beersheba, in the yard, watching Samuel.", D2, ((11.7, 6.05, 1.55), (13.75, 7.15, 1.42), 60),
  yard2(ephraim=None, farmer=dict(feel="his father's well has already gone to another man on a judge's word; he knows what taking is, and he goes on watching Samuel", brow=.3)) + [step("")], crowd="day2", under="01-179", dur=3.2)
S("01-182", "The Judah elder, to the man beside him, not quietly enough.", D2, ((11.75, 7.35, 1.52), (12.85, 8.5, 1.42), 45),
  yard2(judah=dict(feel="contempt for a tenth, against what they already lose", look=[(0, "samuel"), (.4, "benjamin"), (5.3, "samuel")], lean=[(0, 0), (.5, 5)], twist=[(0, 0), (.5, 14)]), benjamin=dict(look=[(0, "samuel"), (1.0, "judah"), (4.4, "samuel")], brow=[(0, 0), (1, .5)], nod=[(0, 0), (4.4, 6)])) + [step("")],
  crowd="day2", say=[("judah", "A tenth. // What did the Philistines leave your father?", .8)], lead_in=.4)
S("01-183", "Samuel waits until Judah looks at him. Then goes on.", D2, ((13.75, 9.15, 1.66), (9.5, 5.95, 1.42), 50), yard2(ephraim=None, farmer=None, judah=dict(look=[(0, "benjamin"), (1.7, "samuel")])) + [step("not angry. He has all day", look=[(0, (13.0, 8.35, 1.45))], brow=-.3)], crowd="day2", dur=3, hold=True)
S("01-184", "Servants, men and women.", D2, ((10.75, 8.0, 1.18), (9.4, 5.8, 1.18), 33), yard2(ephraim=None, farmer=None) + [step("", look=[(0, (13.0, 8.35, 1.45)), (1.8, (14.5, 7.8, 1.4))])], crowd="day2", say=[("samuel", "He will take your servants, / men and women…", .2)], ref="8:16")
gap("01-185", "CUT TO the hills, the same hour: hoofprints, the raw heel, Saul takes the bag, the thorn (01-185, 01-186), under SAMUEL (V.O.) \"…your finest young men, / and your donkeys, / and put them to work for himself.\" [8:16]", "the search session")
S("01-187", "Back in the yard: a tenth of your flocks.", D2, ((11.2, 6.3, 1.60), (9.12, 5.7, 1.60), 85), yard2(ephraim=None, farmer=None) + [step("", look=[(0, (13.0, 8.35, 1.45)), (1.6, (15.8, 7.9, 1.4))])], crowd="day2", say=[("samuel", "He will take a tenth of your flocks.", .8)], ref="8:17")
S("01-188", "The young man's father still has his son's wrist.", D2, ((14.75, 8.75, 1.10), (15.6, 8.02, .92), 45), yard2(farmer=None, judah=None, son=dict(HELD, look=[(0, "samuel")]), dad=dict(R=[(0, WRIST)], look=[(0, "samuel")], face=(12.5, 6.4))) + [step("")], crowd="day2", dur=2.2)
S("01-189", "\"And you, / you will be his servants.\"", D2, (CSCLOSE, ((11.2, 5.88, 1.62), (9.12, 5.7, 1.62), 110)), yard2(ephraim=None, farmer=None) + [step("the first line he says as himself", look=[(0, (12.6, 7.3, 1.45))], brow=.3)], crowd="day2", say=[("samuel", "And you, / you will be his servants.", 1.0)], ref="8:17", slow=1.2)
S("01-190", "At \"his servants\" the son gently works his wrist free.", D2, ((14.75, 8.75, 1.10), (15.6, 8.02, .92), 45),
  yard2(farmer=None, judah=None, son=dict(L=[(0, (-.27, -.06, .92, .2, "down")), (.5, (-.13, .24, .92, .35)), (1.3, (-.08, .20, .98, .4))], look=[(0, "samuel"), (.6, (15.7, 8, .9)), (1.6, "samuel")], feel="not a quarrel; he has already gone"), dad=dict(R=[(0, WRIST), (.9, (.20, .34, .90, .25))], look=[(0, "samuel"), (.7, (15.7, 8, .9))], face=(12.5, 6.4))) + [step("")], crowd="day2", dur=2.4)
GRIP.clear()
S("01-191", "Quiet. The last of it.", D2, (((15.3, 6.6, 1.88), (9.6, 5.95, 1.15), 35), ((14.8, 6.55, 1.86), (9.6, 5.95, 1.17), 35)), yard2() + [step("he would give anything to be wrong", look=[(0, (13, 8.3, 1.4)), (4.2, (14.5, 7.8, 1.4)), (8.0, (12.0, 6.55, 1.45))], brow=[(0, 0), (6.5, .5)], nod=[(0, 0), (9.5, 3)])],
  crowd="day2", say=[("samuel", "And on that day you will cry out / because of the king you chose for yourselves. // And the LORD / will not answer you / on that day.", 1.4)], ref="8:18", slow=1.15)
S("01-192", "Silence in the yard.", D2, ((16.75, 8.55, 1.95), (9.4, 5.75, 1.25), 45), yard2() + [step("")], crowd="day2", dur=2.4, hold=True, sound="nothing at all")
S("01-193", "\"No!\"", D2, ((11.6, 7.05, 1.55), (13.0, 8.35, 1.46), 55), yard2(judah=dict(feel="it bursts out of him; he is as startled as anyone, and stands by it", lean=[(0, 0), (.5, 7)], brow=-.8, look=[(0, "samuel")]), benjamin=dict(look=[(0, "samuel"), (.8, "judah")]), manasseh=dict(look=[(0, "samuel"), (1.0, "judah")])) + [step("")], crowd="day2", say=[("judah", "No!", .9)], lead_in=.5, ref="8:19", loud=True)
S("01-194a", "A silence long enough for Samuel to find the speaker. Then he looks at the Ephraim elder.", D2, ((12.2, 7.45, 1.58), (9.12, 5.7, 1.52), 65), yard2(ephraim=None, farmer=None) + [step("asking his friend to be the one who stops it", look=[(0, (14.5, 7.8, 1.4)), (.7, (13.0, 8.35, 1.45)), (2.2, (12.0, 6.55, 1.48))], brow=[(0, -.2), (2.4, .4)])], crowd="day2", dur=3.4)
S("01-194b", "The Ephraim elder holds his look.", D2, ((10.35, 5.75, 1.6), (12.0, 6.55, 1.5), 60), yard2(ephraim=dict(feel="he understood every word. He doesn't look away", brow=.3)) + [step("")], crowd="day2", dur=2.4, hold=True)
S("01-195", "\"But we will have a king over us.\"", D2, ((10.35, 5.75, 1.6), (12.0, 6.55, 1.53), 95), yard2(ephraim=dict(feel="quietly, to one man, in front of a hundred", brow=.3, nod=[(0, 0), (1.6, 3), (2.6, 0)])) + [step("")], crowd="day2", say=[("ephraim", "But we will have a king over us.", .8)], lead_in=.5, ref="8:19")
S("01-196", "The farmer.", D2, ((11.75, 6.1, 1.55), (13.75, 7.15, 1.48), 90), yard2(ephraim=None, farmer=dict(feel="it isn't glory he wants; it's one judge who can be found", brow=.4, look=[(0, "ephraim"), (.6, "samuel")])) + [step("")], crowd="day2", say=[("farmer", "Then we too will be like all the nations.", .6)], lead_in=.4, ref="8:20")
S("01-197", "Voices, several, joining.", D2, ((11.35, 6.2, 1.7), (15.0, 7.7, 1.3), 35), yard2(ephraim=None, benjamin=dict(brow=.3), judah=dict(brow=-.3)) + [step("")], crowd="day2", say=[("voices", "Our king will judge us…", .2)], ref="8:20", loud=True, mood="voices")
S("01-198", "The Judah elder takes it over.", D2, ((11.6, 7.05, 1.55), (13.0, 8.35, 1.38), 38), yard2(judah=dict(feel="sees it catch", brow=-.4, R=[(0, STAFF)], L=[(0, HANG), (.2, (-.30, .42, 1.18, .7))], lean=4)) + [step("")], crowd="day2", say=[("judah", "…go out ahead of us…", .2)], ref="8:20", loud=True)
S("01-199", "The yard draws breath, the same sound as the camp near Aphek. The old Manasseh elder is the only man whose mouth is closed.", D2, ((10.75, 7.95, 1.62), (11.85, 9.05, 1.42), 38), yard2(manasseh=dict(feel="he knows this breath. He was twenty-one", brow=.6, look=[(0, "samuel"), (.8, (11.9, 6.6, 1.5)), (1.8, "samuel")])) + [step("")], crowd="day2", mood="breath", dur=2.6, sound="a hundred men breathing in")
S("01-200", "\"…and fight our battles!\" The roar.", D2, ((14.3, 4.75, 4.15), (11.3, 7.9, .7), 26), yard2(judah=dict(L=[(0, (-.30, .30, 1.72, .9))]), son=dict(R=[(0, (.28, .22, 1.80, .9))])) + [step("alone in the noise", look=[(0, (13, 8, 1.4)), (1.5, (11, 6.4, .2))], nod=[(0, 0), (1.6, 10)])], crowd="day2", mood="roar", say=[("crowd", "…and fight our battles!", 1.6)], ref="8:20", loud=True)
S("01-201", "The Manasseh elder stands in it. Then he opens his mouth and joins them.", D2, ((10.85, 8.05, 1.55), (11.55, 8.95, 1.47), 70), yard2(manasseh=dict(feel="grief, then the old hunger under it, and it wins", brow=[(0, .6), (2.0, .2)], open=[(0, 0), (1.9, 0), (2.5, .9)], nod=[(0, 4), (2.2, -4)], look=[(0, (12, 7, .8)), (1.9, "samuel")])) + [step("")], crowd="day2", mood="roar", dur=4.2)

# ====================================================================== 6. A road outside Ramah, midday (Day 2)
SCENE, NOON = "road outside Ramah", "noon"
S("01-202", "The crowd's noise fading behind him, Samuel walks alone out along a road beyond the town, staff in hand. Wind in the grass.", NOON, (((92.5, 23.6, 1.55), (74, 15.4, 1.5), 45), ((93.2, 23.8, 1.55), (77, 16.4, 1.45), 45)),
  [who("samuel", [(76, 17.86), (90, 22.0)], (90, 22), "he walks to get the sound out of his ears", go=-1, v=1.05, R=[(0, STAFF)], look=[(0, (92, 22.6, .3))], nod=9, lean=4)], script="The crowd's noise fading behind him", dur=6, sound="the roar far off behind, thinning into wind")
S("01-203", "Everything drops out. Samuel stops.", NOON, ((89.6, 23.0, 1.55), (86.0, 20.8, 1.36), 55),
  [who("samuel", [(84.6, 20.4), (86.1, 20.85)], (90, 22), "between one step and the next: he is being spoken to", go=0, v=1.05, R=[(0, STAFF)], look=[(0, (92, 22.6, .3)), (1.6, (95, 23, 1.9))], nod=[(0, 9), (1.6, -2)], brow=[(0, 0), (1.8, .5)])], dur=3.6, hold=True, sound="SILENCE from the first frame; then he stops. No voice: Episode 2 plays the words of 9:15-16")

# ====================================================================== 7. Samuel's roof, Night 2
SCENE, MOON, RS = "Samuel's roof, Night 2", "moon", (8.30, 2.75)


def roof(feel, **k): return who("samuel", RS, (20, 5.5), feel, **{**dict(z=2.5, look=[(0, (14, 8, 0))], R=[(0, ("world", 8.80, 2.98, 3.08, .3))], L=[(0, ("world", 8.80, 2.46, 3.08, .3))], lean=9), **k})


S("01-208", "Samuel alone at the parapet in the moonlight. Below, men asleep in the courtyard and the lane.", MOON, (((6.5, .85, 5.9), (12.1, 8.4, .2), 28), ((6.65, 1.0, 5.8), (12.1, 8.4, .2), 28)), [roof("he can't come down until he has said it")], sleepers=True, script="Samuel alone at the parapet in the moonlight", dur=5, sound="sleep: breath, a cough, a donkey shifting")
S("01-209", "Low; giving back their words, in the rhythms of the men who said them.", MOON, ((10.75, 3.95, 4.12), (8.42, 2.78, 3.98), 85),
  [roof("careful, like a witness: he will not make it better or worse than it was", look=[(0, (14, 8, 0)), (1.6, (20, 2, 6)), (5.5, (12, 7, 0)), (9.0, (20, 2, 6))], nod=[(0, 8), (1.6, -6), (5.5, 6), (9.0, -4)], lean=4)], sleepers=True,
  say=[("samuel", "They said, / \"No. / But we will have a king over us. // Then we too will be like all the nations. // Our king will judge us…\"", .8)], slow=1.15)
S("01-210", "He stops. Below him, someone turns over on a mat.", MOON, ((8.95, 4.6, 3.6), (11.9, 8.3, .05), 50), [roof("")], sleepers="turn", dur=2.6, sound="straw, a sigh")
S("01-211", "Samuel finishes.", MOON, ((10.75, 3.95, 4.12), (8.42, 2.78, 3.98), 85), [roof("he says the last of it to the end", look=[(0, (11.9, 8.3, 0)), (.8, (20, 2, 6))], nod=[(0, 8), (.8, -5)], lean=4)], sleepers="turned", say=[("samuel", "\"…go out ahead of us, / and fight our battles.\"", .8)], lead_in=.9, slow=1.15, ref="8:21")
S("01-212", "Silence. God answers. Hold on Samuel. Black.", MOON, ((10.75, 3.95, 4.12), (8.42, 2.78, 3.98), 85), [roof("he hoped, in spite of everything, to be told something else", look=[(0, (20, 2, 6)), (5.4, (16, 6, 1.5))], nod=[(0, -5), (5.4, 2)], brow=[(0, .2), (3, .7)], lean=4)], sleepers="turned", say=[("god", "Listen to their voice, / and make them a king.", 3.0)], lead_in=1.8, hold=True, sound="SILENCE, 1.8 s, before the voice; none of the sleepers' sounds", ref="8:22")

# ====================================================================== 8. Samuel's gate, dawn (Day 3)
SCENE = "Samuel's gate, Day 3"
MS, E3, F3, J3, M3, B3 = (18.45, 8.86), (20.35, 8.05), (22.3, 8.45), (22.9, 7.25), (24.2, 8.2), (24.6, 7.15)


def lane3(**over):
    c = [who("ephraim", E3, MS, "has to have an answer to carry down that lane", R=[(0, STAFF)], look=[(0, "samuel")]), who("farmer", F3, MS, "waits", R=[(0, STAFF)], look=[(0, "samuel")]), who("judah", J3, MS, "tying down a pack; stops when the elder asks", R=[(0, (.30, .34, 1.02, .8))], look=[(0, "samuel")]),
         who("manasseh", M3, MS, "", R=[(0, "staff2")], L=[(0, "staff2")], look=[(0, "samuel")]), who("benjamin", B3, MS, "", R=[(0, STAFF)], look=[(0, "samuel")])]
    return [{**x, **over.get(x["name"], {})} for x in c if over.get(x["name"], 1) is not None]


def stone(feel, **k): return who("samuel", MS, (24, 7.9), feel, **{**dict(z=.35, look=[(0, "ephraim")], R=[(0, HANG)]), **k})


S("01-213", "Samuel on the mounting stone by his gate. The elders below, their donkeys loaded.", D3, (((27.2, 7.35, 1.75), (18.6, 8.5, 1.55), 45), ((26.7, 7.4, 1.75), (18.6, 8.5, 1.55), 45)), lane3(benjamin=None, manasseh=None, judah=dict(R=[(0, (.30, .34, 1.02, .8)), (.4, (.34, .20, 1.10, .8)), (1.4, (.30, .36, .98, .8)), (2.4, (.34, .20, 1.10, .8))], look=[(0, (23.6, 8.3, 1.0)), (3.4, "samuel")])) + [stone("he has not slept for two nights", look=[(0, (26, 7.8, .8))])], crowd="day3", donkeys=True, script="Samuel on the mounting stone by his gate", dur=5, card="Ramah. The third morning.", sound="pack ropes, donkeys, low talk that dies away")
S("01-214", "\"Go home.\"", D3, ((21.35, 7.35, 1.75), (18.45, 8.86, 1.78), 65), lane3(ephraim=None) + [stone("he says less than he knows", look=[(0, (24, 7.9, 1.0)), (1.8, (21, 8, 1.2))])], crowd="day3", donkeys=True, say=[("samuel", "Go home. / Every man, to his own town.", 1.2)], lead_in=.5, slow=1.15, ref="8:22")
S("01-215", "They wait for more. There isn't any.", D3, ((17.55, 9.35, 2.35), (24.0, 7.7, 1.1), 40), lane3() + [stone("lets them look")], crowd="day3", donkeys=True, dur=3.2, hold=True)
S("01-216", "\"And the king?\"", D3, ((19.1, 8.35, 1.8), (20.35, 8.05, 1.52), 45), lane3(ephraim=dict(feel="he asks it for them, and he is afraid of the answer", brow=.4, lean=3)) + [stone("")], crowd="day3", donkeys=True, say=[("ephraim", "And the king?", .8)], lead_in=.4)
S("01-217", "Behind him the others have stopped loading. They're waiting for him to bring them an answer.", D3, ((18.95, 7.6, 1.85), (24.5, 7.95, 1.1), 32), lane3(ephraim=dict(at=(20.35, 8.2)), judah=dict(R=[(0, (.34, .20, 1.10, .8)), (.7, HANG)], look=[(0, (23.6, 8.3, 1.0)), (.6, "ephraim")]), benjamin=dict(look=[(0, (26.3, 7.2, .9)), (1.0, "ephraim")]), farmer=dict(look=[(0, "samuel"), (1.2, "ephraim")]), manasseh=dict(look=[(0, "ephraim")])) + [stone("")], crowd="day3", donkeys=True, dur=3.2, hold=True)
S("01-218", "He puts his hand on the elder's arm, as he did when he first received him. This time the elder draws his arm away.", D3, ((21.2, 8.86, 1.62), (19.68, 8.27, 1.38), 34),
  lane3(ephraim=dict(at=(20.08, 8.2), face="samuel", look=[(0, "samuel"), (2.7, (19.6, 8.3, .9)), (3.3, (22, 8, 1.3))], L=[(0, HANG), (2.9, (-.10, -.02, .86, .4))], twist=[(0, 0), (2.7, 0), (3.3, 18)], feel="it would be easier if Samuel were angry"), farmer=None, judah=None, benjamin=None, manasseh=None) +
  [who("samuel", [(18.95, 8.45), (19.42, 8.34)], "ephraim", "the only answer he can give; it is refused", go=0, v=.4, look=[(0, "ephraim"), (.2, (23, 7.8, 1.2)), (1.2, "ephraim")], R=[(0, HANG), (1.5, ("on", "ephraim", -.24, .13, 1.08, .45)), (3.2, (.18, .42, 1.02, .15))], brow=[(0, .1), (3.0, .5)])], crowd="day3", donkeys=True, dur=4.8, match="01-124: same hand, same arm")
S("01-219", "He turns to the men. He has nothing to tell them.", D3, ((22.75, 7.75, 1.55), (20.35, 8.05, 1.46), 50), lane3(ephraim=dict(face=(26, 7.8), look=[(0, (24, 8, 1.2)), (1.4, (22.6, 7.3, 1.4)), (2.3, (21.6, 8, .2))], nod=[(0, 0), (2.2, 9)], brow=.4, turn=(0, .9), start_face=MS, feel="forty men, and no answer to carry"), farmer=None, judah=None, manasseh=None, benjamin=None) + [who("samuel", (19.2, 8.4), (22, 8), "", look=[(0, "ephraim")])], crowd="day3", donkeys=True, dur=3.4)
FK = (128.0, 34.0)
S("01-220", "The elders go. At the fork below the town they turn toward their own country; Samuel, staff in hand, goes down the other road with a servant leading a young animal for the sacrifice.", D3, (((97.0, 19.8, 3.1), (131.5, 33.6, .7), 60), ((97.4, 19.9, 3.1), (131.8, 33.4, .7), 60)),
  [who("samuel", [(130.2, 30.1), (139, 18.0)], (150, -6), "doesn't look back at them", go=-1, v=.95, R=[(0, STAFF)], look=[(0, (150, -6, 1))], nod=5), who("helper", [(129.6, 31.6), (138.6, 19.2)], (150, -6), "coaxing the animal along", go=-1, v=.95, R=[(0, (.16, .30, .92, .7))], look=[(0, (135, 24, .5))], leads="kid")] +
  [who(n, "trail", None, "", trail=([(150, 90), (128, 34), (112, 28.9)], 60.17 - past, off, .95), R=[(0, STAFF)], nod=6) for n, past, off in
   (("ephraim", 3.6, -.5), ("farmer", 2.2, .5), ("judah", .6, -.5), ("manasseh", -1.4, .4), ("benjamin", -3.0, -.5), ("elder1", 5.8, .5), ("elder3", -4.8, .5), ("elder5", -6.6, -.4))], donkeys="fork", dur=6.5, sound="hooves going away on two roads; wind")

if __name__ == "__main__":                 # blender -b --factory-startup --python blender/scenes/ramah.py -- check | list | film (see stage.py)
    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ramah_play
    ramah_play.main()
