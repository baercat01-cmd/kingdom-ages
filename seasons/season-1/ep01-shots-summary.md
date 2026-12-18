# S1 Ep 1: shot list summary

Shot list: `ep01-shots.csv` (UTF-8, one row per shot). **Rebuilt 2026-12-18 for script draft 5**, the screenplay (commit 8dc9b11), from `ep01-continuity.md` (the Draft 5 order table and the scene logs), `bible/style/show-look.md`, the cast files and the Blender sets. Shot IDs are renumbered from scratch: draft 4 IDs no longer apply. Status: **draft for Cody's review**.

- **Rows:** 246. That is 242 shots in the YT cut, plus 4 UNCUT alternates (01-030U, 031U, 037U, 043U). Each alternate is the same length as the YT shot it replaces.
- **Runtime in the plan: 23:42.** The script's target is about 26:00 (23:30 of drama plus 2:30 of What's Real).
- **New column `lip_sync`:**
  - `Y (NAME)` marks a shot where that character speaks on camera. There are **70 lip-sync shots**.
  - `N` covers everything else: (V.O.) lines (the narrator, GOD, the elders over their flashbacks), cutaways played "under the line", and silent shots.
- **Scene numbers** follow the continuity log's Sc numbers:
  - 15 is Beersheba;
  - 17 is the ridge roads and 17a the camp;
  - 04–13 are the flashbacks;
  - 19 is Night 1 (the old Sc 01 room);
  - 02 is the Shiloh flash;
  - 19a is the stone;
  - 20–31, 32 to 32b and 33–38 are as logged.

## Shots per act (YT cut)

| Act | Shots | Plan | Script target |
|---|---|---|---|
| Cold open: map, then Beersheba | 21 | 2:03 | 2:30 |
| Act 1: the road to Ramah (the camp and its flashbacks) | 54 | 5:25 | 5:30 |
| Act 2: the demand | 74 | 7:13 | 7:30 |
| Act 3: the donkeys | 78 | 6:21 | 7:30 |
| End hook | 6 | 0:30 | 0:30 |
| What's Real | 9 | 2:10 | 2:30 |
| **Total** | **242** | **23:42** | **26:00** |

**Pacing:**
- Every spoken shot is at least as long as its line, at about 150 wpm plus the script's `/` and `//` pauses. Narration is timed about 10% slower.
- Every hold the script asks for is at its stated length.
- The plan is about 2 minutes short of the target, mostly in Act 3. Act 3's quick exchanges are timed tight, with no air after the lines.
- The table read sets the final timing. Give the short dialogue shots their reaction air from it rather than padding them here.

## Shots per source type (all 246 rows)

| Source | Rows | Notes |
|---|---|---|
| still→i2v | 206 | 202 YT, plus 4 UNCUT. Each needs an approved still, then Wan 2.2 image-to-video. The 70 lip-sync shots need a lip-sync pass on top |
| blender→vace | 11 | Hero-set cameras R1, R2, R3, R6 (twice), R7, R8, R9, R10, G1 and G2. 17 VACE windows |
| title card | 16 | Scripture cards, title, black, What's Real cards, end card |
| map | 11 | Context opening, Beersheba, the search line, What's Real |
| archival photo | 2 | Tel Shiloh and its burn layer; hacksilver and weights |

- **V-safe:** 146 shots are marked V-safe.
- **Short candidates:** 74 shots, covering the five shorts the script names:
  - the bribe at Beersheba;
  - Dagon told round the fire;
  - "what a king will take";
  - the servant had the money;
  - the girls.

## GPU estimate (laptop; no GPU work until Samuel's training finishes)

- **Stills:** 206 shots × 4 candidates × about 8 s is about **1.8 hours**. Allow 2.5 hours for the keyframe chains (G4's doorway, for example).
- **Video:** 217 shots need motion, which is **320 clip windows** of 81 frames at 16 fps: 303 image-to-video and 17 VACE. **The time per clip is not benchmarked yet**; plan about 1.5× for retakes.
- **Lip-sync:** 70 shots, about 8.5 minutes of shot time (the lines plus the faces around them). This is a new pass the earlier lists didn't have, so the tool and its cost are still to be chosen and benchmarked.
- **Finish:** frame interpolation to 24 fps, then the SeedVR2 upscale on about 20 minutes of footage. UNCUT passes render on the laptop only.

## What we don't have yet

### Faces with no face model (prompted from text only)

These are the recurring speaking faces. Each needs a fixed reference image or a small face model before stills.

| Who | Shots | Note |
|---|---|---|
| **The farmer / southern elder** | 16 | One actor: Beersheba, the road, the camp, the courtyard, the last man at the gate |
| Ephraim elder | 11 | Speaks in the camp, the courtyard and at the gate |
| Judah elder | 8 | |
| Manasseh elder | 7 | Speaks 3 long lines on camera, the longest lip-sync in the episode |
| Benjamin elder | 3 | Listens only |
| Joel | 6 | |
| Abiah | 3 | |
| The rich man | 2 | |
| Ahinoam (visibly pregnant) | 7 | |
| Merab (about 2) | 4 | |
| Eli | 4 (+1 UNCUT) | |
| Samuel, judge stage | 3 | Mizpah, speaking 7:12. Age down the old-stage model, or train this stage |
| Boy Samuel | 1 | The Shiloh flash |
| Village girls (crowd) | 8 | Two girls have their own lip-sync lines at the spring |
| Elders (crowd) | 15 | |

### Sets and places not built

| Place | Shots | Note |
|---|---|---|
| Beersheba open meeting place | 14 | Not the Iron II gate |
| **The spring below Ramah (night camp)** | 24 | The biggest unbuilt set. One build can serve the girls' spring too (7 shots) |
| Ebenezer battlefield | 9 | Terrain |
| Shiloh (gate, road, sanctuary flash) | 8 | |
| Ashdod temple | 5 | `kit/philistine-temple` exists as a spec only |
| Mizpah | 7 | |
| Palace kitchen (montage) | 2 | |

The draft 4 Shiloh smoke, cart and cows, Beth-shemesh and circuit scenes are cut, and so are their sets.

### Blender cameras to add
- **R11:** courtyard side.
- **R8b:** reverse of the mounting stone.
- **R10 reverse:** from the street looking at Saul just inside the gate.
- G3 relit for night (the gate with the height pair), and G5 reversed for Saul's first line.

## Rules applied in the prompts
- **Trigger words:** `sml_samuel`, `sml_saul`, `sml_kish`, `sml_servant`, `sml_jonathan`. Faces without a model get no trigger word (checked by script).
- **Banned words:** no scars, buckles, trousers or tiled roofs in any prompt (checked by script). Scars are overlays or come from the face model, and the negative notes say so.
- **Saul** follows reference v5: a strong, square-ish face, slightly lean, and an athletic build. He has no staff at home on Day 0 and Night 0. Nobody's head goes above his shoulder line.
- **Ahinoam** is visibly pregnant with Michal in every shot.
- **The Ark** stays covered whenever it is carried (Cody, 2026-12-18).
- **God is never seen.** God's lines play over Samuel's locked-off face or the still lamp flame.
- **Golden hour** is used only at the Day 3 gate. The Ebenezer stone is shot in blue-grey light, and the sun reaches the side of Samuel's face as he walks south.
- **No uniform tribal costume** (tribes §11): the elders differ by wealth, work and region.
- **YT/UNCUT:** the Ebenezer rout, the Ark taken and Eli's fall have YT shots with UNCUT alternates.
