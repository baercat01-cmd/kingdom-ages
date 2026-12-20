# Episode 2 decision log

Started 2026-12-19 by the Ep 2 sets session (branch `claude/ep02-sets`). Same rules as Ep 1's log (`ep01-review-v6/DECISIONS.md`): script, cast, set and bible questions are decided against the project's criteria (the Bible text, archaeology and research, the culture of the period, natural human behaviour and movement, the show's rules) and logged here, **decided on those criteria and reversible**. Cody reverses what he wants.

## Sets (E02-01 to E02-05)

| ID | Decision | State |
| --- | --- | --- |
| E02-01 | **Mizpah, 1 Sam 10:17–25** ([mizpah-assembly-ep02](../../bible/sets/mizpah-assembly-ep02.md), `blender/sets/mizpah_assembly_ep02.py`). Built on Ep 1's Mizpah: the same hill, unwalled village and altar. The tribes camp round the hill below the village, each toward home (Benjamin west, Judah beside it, Judah's fire the "next fire" 11 m across); baggage lines at the camp's edge, donkeys beyond. The people stand by tribes on the open west slope below the altar, Samuel on the brow 2.2–2.6 m above them; Benjamin by families with a gap where Saul should be. Saul's nook in Benjamin's baggage, 147 m from his family's place: at night he sits up on a pack and sees Samuel's fire; by day he sits on the ground and the packs hide him from Samuel, his family and the Judah block. No moon on Night M−1. The scroll written on a stone by the altar and laid at its foot. | **Decided 2026-12-19 by Claude on the criteria; reversible.** Runner-up for the assembly: everyone on the flat summit (too small, no "rise above"). |
| E02-02 | **Gibeah as "the hill of God"** ([gibeah-hill-of-god](../../bible/sets/gibeah-hill-of-god.md), `blender/sets/gibeah_hill_of_god.py`). Built round the existing compound. A knoll 6.5 m above the village, 85 m NNW of the compound, carries the high place (from it the oven smoke of Kish's courtyard is in sight). The road comes up from the north past the Philistine post (a wall, a lookout heap, spears; a checkpoint, not a fort) 6.4 m below the top of the road. On Saul's roof both sit: seated, his crown is within her reach; the match with Samuel's roof is kept in composition, the camera 0.5 m lower. The uncle waits at his own gate across the lane. | **Decided 2026-12-19 by Claude; reversible.** Runner-up for the high place: a spur below the village (rejected: the band comes "down" from it into the town). |
| E02-03 | **Ramah's high place hall, the fold, the dawn path and the fork** ([ramah-high-place-and-path](../../bible/sets/ramah-high-place-and-path.md), `blender/sets/ramah_high_place_and_path.py`). The hall (10 × 5 m inside, 36 bench places) stands east of the altar with its door facing it 10 m away; the chief place is the middle of the far (east) bench. Samuel blesses at the altar's north-east corner, his back to the hall. At the anointing Samuel stands downhill of Saul and Saul bows about 55° at the hips to bring his crown under the flask. The servant waits at the fork 64 m below. | **Decided 2026-12-19 by Claude; reversible.** |
| E02-04 | **The road stations** ([benjamin-road-stations](../../bible/sets/benjamin-road-stations.md), `blender/sets/benjamin_road_stations.py`): Rachel's pillar (2.2 m, a heap of stones, no building), the Gen 35 roadside (its own ground, a caravan with two camels), the oak of Tabor (a single Palestine oak about 12 m high; its shade on the road at late morning), the terrace wall, the road home (the three at the wall 3.2 m from Saul's line). Generic plateau ground, not mapped sites: Zelzah and the oak are unknown, and What's Real says where we drew them. | **Decided 2026-12-19 by Claude; reversible.** Runner-up for the oak: a terebinth. |
| E02-05 | **The end hook beyond the Jordan** ([gilead-jabesh-hook](../../bible/sets/gilead-jabesh-hook.md), `blender/sets/gilead_jabesh_hook.py`): a Gadite village at dusk (the witnesses 48 m off; nothing shown but movement toward the line), and Jabesh at Tell el-Maqlub, about 1 ha inside a 2.5 m wall, its gate on the south-east toward the wadi path; Nahash's tent on the slope across the side valley to the east, 34 m below the town, the dawn sun behind it. | **Decided 2026-12-19 by Claude; reversible.** Ep 3 can open the same file. |

## Visual review fixes (Q-208, 2026-12-19; `reviews/visual-2026-12-19.md` on main)

Each fix now has a check printed on build.
- **Blocks:**
  - 02-004/007: A3 aims at Saul's bowed head (the old aim assumed he stood upright).
  - 02-067: H11 looks at the board from the north, clear of the cook.
  - 02-110: the man eating now sits beside the man tying the load, 0.65 m apart, and R5 comes round the pillar from the north-east; R6 follows.
- **Fixes:**
  - 02-240: **Saul's empty place is now in the front row, at his father's side** (decided on the criteria, reversible: it is where a grown son stands with his father, and the gap reads); the rear rank is kept off A10's line through it.
  - 02-249: Jonathan's eye is higher, so Saul's eyes clear the pack; concealment from the assembly still holds.
  - 02-119: the three bearers are staggered, and O2 looks past Saul's shoulder.
  - 02-140: the spear is a level shaft across the road at 1.05 m, and P2 looks up the road behind Saul.
  - 02-061: H8 moved to the south side, clear of the posts.
  - 02-259: an open scroll across his knees, two rolls and a reed.
  - 02-275/276: a new `dusk` light mode (warm low rim, dark sky, the fire as key).

## Shot list (Q-202, done 2026-12-19 on this branch)

- `blender_camera` filled for 190 shots from `blender/sets/ep02-sets-cameras.md`; `set_id` set to the new set for the 163 rows that said "not built", terrain or land; each row's `notes` gains a `BLENDER:` line (file, collections to show, the decision ID), as Ep 1's Q-004. Every named camera was checked to exist in its `.blend`.
- 02-281: `time_of_day` changed from "Night" to "Dawn, about a month later" (the script: "Dawn. From Jabesh's wall…"); noted in the row.

## Retime (Q-206, done 2026-12-19 on this branch)

- **Decided on the criteria, reversible:** the draft 7 table read (27:16) is not stretched onto the picture. The TTS read spends 16:57 reading stage directions; only the spoken cues (10:19) time anything, and the planned spoken shots (12:00) already hold them, apart from six one-word or short lines lengthened by a second (02-006, 186, 204, 210, 220, 250). The plan goes from 22:28 to 22:34. Runner-up: scale every scene to its read time (27:56), rejected because it squeezed the planned holds (the drum stopping, 02-233; the long reaction shots) to fit the read of their stage directions.

## Faces (Q-105, 2026-12-19; approved, training queued)

One Codex portrait per character (pipeline step 2), finished in Look v2, in `concept-art/ep02/<id>-ref-v1.png`, with the prompt beside each one. Scores against the five leads are in `face-screen.csv` there. Attempts that were dropped stay outside the repo in `KingsData\codex\ep02-faces\first|second|third\`.
- **The extras' faces were decided on the criteria** (speaking extras get a fixed face, `ep02-shots-summary.md`; variety is on purpose, `character-pipeline.md` "Crowds and extras"; `israelites-iron-i` §1 range; no extra scores ≥ 0.45 against a lead). Each one is built to differ from the others in age, build and hair:
  - the cook: heavy, about 55, round jowly face;
  - the tomb speaker: wiry, about 55, flat nose, iron-grey hair;
  - the second tomb man: plump, about 38, a moon face;
  - the bread man: stocky, about 40, short greying hair;
  - the man at the wall: gaunt, about 30, cropped hair, a broken nose.
- **Redone for being too close to a lead.** The first pass gave long dark hair and a beard to four of the extras, and SFace put them near Saul or Jonathan (0.45–0.53). The second tomb man was near the servant, and then near Jonathan. The fix was short or cropped hair and different face shapes, not a different style.
- **Nahash v1 stayed at 0.46 against Saul and Kish** on every try (0.59, 0.48, 0.46): a heavy-bearded big man lands near Saul for SFace, much as Kish and Saul score 0.50.
- **Nahash v2 (redo asked for on 2026-12-19): `nahash-ref-v2.png`, 0.275 against Saul, max 0.362 against a lead.** Four variants were tried, all inside the §3 lock (wide heavy face, small pale-brown eyes, hair in a tail, square grizzled beard, huge build); the pear-shaped, mostly grey-bearded one was furthest from Saul. Two others came near Kish (0.48, 0.46). The v1 background had a castle-like walled town; a Codex edit replaced it with a low mud-brick town with no battlements (face unchanged, 0.995 against the unedited image). He scores 0.51 against the cook: kept, because the cook is a Ramah extra who never shares a scene with him. v1 stays in the folder; v2 is the reference.
- **The uncle's missing upper-left canine** was added by a Codex edit (a 9×10 px retouch) after the generation showed full teeth.
- Codex's style reference was `servant-ref-v1.png` finished in v2, with an instruction not to copy his face. No local GPU was used.

- **Training sets (Cody approved training on 2026-12-19, nothing held for sign-off).** Codex made 20 images per face from its reference, on the Kish/servant pattern (4 batches of 5: angles, expressions, light, dust, wet hair, night lamp), in Look v2 wording, finished with `film_finish.py --look v2`. Prompts, captions, screens and contact sheets are in `training/<id>/`; the generator is `training/ep02-sets-tools/gen.py`.
  - **Screened with `face_match.py --others`** against the five leads and the other Ep 2 references (Nahash v1 left out). All 160 matched their own reference (lowest 0.54); none scored closer to another face. Back views (08) give NOFACE and were judged by eye.
  - **By eye:** five fingers on every open hand; loose-weave wool; flat beam-and-clay roofs; no terraces, battlements or castle walls. The men's belts are leather straps, following the Q-107 belt fix, even where the extras' portraits had a cloth sash or cord. Ahinoam keeps her soft wool sash, as her costume says.
  - **Excluded:** two of the wall man's frames (02, 06) that pushed his face toward caricature. They are kept in `datasets\_excluded\extra-wall-man\`, so his set has 18 images. Every other set has 20.
  - **Trigger words:** `sml_ahinoam`, `sml_uncle`, `sml_nahash`, `sml_cook`, `sml_tombman1`, `sml_tombman2`, `sml_breadman`, `sml_wallman`. Configs are copies of `saul-chosen-v2.yaml`.
  - **Queue order** (priority 13–19, after Saul v2): Ahinoam, uncle, Nahash, tomb speaker, cook, bread man, wall man, second tomb man. Leads come first, then the extras with the most lines.

## Still open

- 02-010 to 02-013 reuse Ep 1's Day B road recipe; no camera here.
- 02-001 to 02-008 now have cameras (the dawn path below the Ramah gate) although the CSV lists that set as built.
- 02-059 to 02-070 are "early afternoon" in the CSV and "late afternoon" in continuity Sc 05–07; the set uses the CSV.
