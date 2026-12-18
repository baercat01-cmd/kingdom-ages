# S1 Ep 1: shot list summary

Shot list: `ep01-shots.csv` (UTF-8, one row per shot). **Rebuilt 2026-12-18 for script draft 7** (commit f00b669), from `ep01-continuity.md` ("Draft 7": the master calendar and the list of new shots, plus the scene logs), `bible/style/writing.md` §6, `bible/style/show-look.md`, the cast files and the Blender sets. Shot IDs are renumbered from scratch: draft 5 IDs no longer apply. Status: **draft for Cody's review**.

- **Rows:** 260. That is 258 shots in the YT cut, plus 2 UNCUT alternates:
  - 01-043U, the wounded carried into the Ebenezer camp;
  - 01-050U, the Ark tipping.
  - Each alternate is the same length as the YT shot it replaces. Eli's fall is sound only in both cuts (draft 7).
- **Runtime in the plan: 20:50.** Draft 7 sets no runtime target ("depth first: no runtime trims"), so the table read sets the timing.
- **`lip_sync`:** `Y (NAME)` on **99 shots** where a character speaks on camera. `N` covers the (V.O.) lines (narrator, GOD, the elders over their memories, Samuel over the hills), cutaways and silent shots. The Mizpah plea is lip-synced inside the memory, as the script says.
- **Place and time cards:** on the first shot of every new place, time or memory: 19 shots, noted in `notes` as `PLACE CARD (small, bottom left): '…'`.
- **Memories:** 29 shots are marked `MEMORY GRADE` (warmer and softer, less contrast, slight vignette, no grain change). They cover Ebenezer and the Ark, Shiloh, Dagon, Mizpah and the boy at Shiloh.
- **Scene numbers:** the continuity log's Sc numbers. 17a is the camp; 32 and 32a are Gibeah on Night 0; 32b is the farewell on Day 1; 33 is the hills (all three days); 19 is Ramah on Night 1; 19a is the stone (both the cold open and Day 2); 20 also covers the Day 2 road outside Ramah.

## Shots per act (YT cut)

| Act | Shots | Plan |
|---|---|---|
| Cold open: the hand on the stone, the map, Beersheba | 20 | 1:38 |
| Act 1: two fires (the camp and Kish's yard, with memories) | 88 | 6:33 |
| Act 2: the demand (Day 1 to Night 2, both journeys) | 104 | 7:55 |
| Act 3: the donkeys (Day 3: the gate, the fork, Zuph, the girls) | 33 | 2:46 |
| End hook: the town gate | 6 | 0:20 |
| What's Real | 7 | 1:38 |
| **Total** | **258** | **20:50** |

**Pacing:**
- Each spoken shot is at least as long as its line, at about 150 wpm plus the script's pauses. Narration is timed about 10% slower.
- The holds the script still marks are at their stated lengths.
- God's speech at 8:7–9 is one continuous 46-second shot on Samuel's face, built from chained clips (show-look §2.7).

## Shots per source type (all 260 rows)

| Source | Rows | Notes |
|---|---|---|
| still→i2v | 239 | 237 YT, plus 2 UNCUT. 99 of them also need lip-sync |
| blender→vace | 7 | G2, R1, R6 (twice), R7, R8, and a new town-gate camera R13. 9 VACE windows |
| map | 8 | The context opening, the hills, Zuph, What's Real |
| title card | 5 | Title, What's Real cards, end card. Scripture and place cards sit over picture shots, noted in `notes` |
| archival photo | 1 | Hacksilver and weights |

- **V-safe:** 169 shots are marked V-safe.
- **Short candidates:** 70 shots, covering the script's five shorts:
  - the bribe at Beersheba;
  - Dagon, told round the fire;
  - "what a king will take", against Saul carrying the bag;
  - the servant's silver;
  - the girls.

## GPU estimate (laptop; no GPU work until Samuel's training finishes)

- **Stills:** 239 shots × 4 candidates × about 8 s is about **2.1 hours**. Allow 2.5–3 hours for match-cut pairs and keyframe chains.
- **Video:** 246 shots need motion, which is **312 clip windows** of 81 frames at 16 fps: 303 image-to-video and 9 VACE. **The time per clip is not benchmarked yet**; plan about 1.5× for retakes.
- **Lip-sync:** 99 shots, about 8.5 minutes of shot time. The tool and its cost are still to be chosen and benchmarked.
- **Finish:** frame interpolation to 24 fps, then the SeedVR2 upscale on about 18.5 minutes of footage.

## What we don't have yet

### Faces with no face model (prompted from text only)

| Who | Shots | Note |
|---|---|---|
| **Ephraim elder** | 19 | The camp, the road, the courtyard, the roar, the gate. A younger Ephraim elder (same actor) appears at Mizpah |
| **Judah elder** | 18 | |
| **The farmer / southern elder** | 17 | One actor, from Beersheba to the gate |
| **Manasseh elder** | 13 | Plus 1 shot aged down to about 20 at Ebenezer: same actor, same bone structure |
| Benjamin elder | 4 | Now speaks once |
| The three girls | 12 | Three distinct faces, each with lip-sync |
| Joel, Abiah | 4, 5 | Abiah now speaks |
| The rich man | 2 | |
| Ahinoam (visibly pregnant), Merab | 7, 3 | |
| Samuel, judge stage | 4 | Mizpah: age down the old-stage model, or train this stage |
| Boy Samuel | 2 | The match-cut pair at Shiloh |
| Eli | 2 | |
| Recurring extras | | The young man and his father (yard, illustration, wrist), and the baking woman (yard and illustration) each need one fixed reference |

### Sets and places not built

| Place | Shots | Note |
|---|---|---|
| **The spring below Ramah (the camp)** | 38 | The biggest set in the episode. One build can serve the girls' spring too (10 shots) |
| Beersheba open meeting place | 15 | |
| Ebenezer camp and battlefield | 11 | Terrain + `kit/tents-and-camps` |
| Mizpah | 9 | Figurines, fasting, water poured, the altar, the stone |
| Ashdod temple | 5 | `kit/philistine-temple` exists as a spec only |
| Shiloh (gate, sanctuary) | 6 | |
| Palace kitchen | 1 | |
| Roads and hills (terrain/benjamin) | | The two-track fork, the Day 2 road outside Ramah (**save its full recipe: Ep 2 resumes this exact shot**), the fork below Ramah on Day 3, the Zuph rise |

### Blender cameras (added 2026-12-18; Workbench previews in `blender/previews/`)
- `R8b_reverse_over_crowd`, `R13_gate_up_street`, `R13b_gate_side_on` (Ramah); `G3n_gate_pair_from_yard` (Gibeah).
- The Ramah set has a new staging collection, `EP01_d7_gate_meeting`: Saul just inside the town gate, and Samuel stopped in front of him.

**Costumes and props:**
- The crowd costume IDs are now written up in `bible/costumes/crowd.md`.
- The servant's bag is now `prop/ahinoam-travelling-bag` (`bible/props/`), with its repair in every bag prompt.

## Rules applied in the prompts
- **Trigger words** for the five face models only, and no scars, buckles, trousers or tiled roofs (both checked by script).
- **Saul:** reference v5. At home on Night 0 he has no staff. He carries the bag from Day 2.
- **The servant:** the sandal strap goes on his right foot, the raw heel from Day 2, retied on Day 3. The silver is hidden in a knot, then shown on an open palm.
- **Ahinoam** is pregnant in every shot.
- **The Ark** is covered whenever carried.
- **God is never seen.**
- **Golden hour** appears only at the Day 3 gate. The stone is shot at blue-grey first light.
- **No uniform tribal costume.**
- **Match cuts:** the flame to the flame, and the boy's eyes to the old man's eyes, at the same frame position. The cold-open hand on the stone matches the Day 2 hand.
