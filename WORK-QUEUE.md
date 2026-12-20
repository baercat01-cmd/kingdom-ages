# Work queue

The shared list of open work toward production, so the laptop never sits idle. Every session reads it, claims, works and updates it (README, Working rules: "Keep the queue moving"). Items that need Cody are in `REVIEW-QUEUE.md`; here they are only marked **Cody**.

**How to use it**
- **Claim:** put your owner name (your branch, or `Codex`) in *Owner*, set *Status* to `claimed`, commit and push before you start, so two sessions never take the same item.
- **Finish:** set *Status* to `done (date, commit or branch)` and take the next `open` item from the top that you can do.
- **Add:** append new tasks you find at the bottom of their section with the next free ID; never renumber.
- **GPU items:** *Needs* = `GPU`. One GPU job runs at a time on the laptop: check `nvidia-smi` and the *Status* column; only claim a GPU item when no other GPU item is `in progress`. CPU items never wait for the GPU.
- **Status values:** `open`, `claimed`, `in progress`, `waiting (reason)`, `done (…)`.

## Episode 1
| Q-008 | Visual review 2026-12-19 (`reviews/visual-2026-12-19.md`), Ep 1 previews: Beersheba 01-006 reverse and plan export the same pixels as 01-005; Shiloh S4 ground ends above white space; Aphek A7 battle unreadable at delivery size; village V6 hides the landowner's yard | CPU | claude/determined-saha-64051e | done (2026-12-19, branch `claude/determined-saha-64051e`, E01-42: Beersheba previews render each camera at its marker frame, 005/006/plan hashes differ; Shiloh ground past S4; Aphek A7 battle blocked; V6 raised 5 m with a yard gate; CPU Cycles light studies redone for Aphek, village and Shiloh gate. Eevee versions of the changed studies (Q-002 jobs) are now stale) |

| ID | Task | Needs | Owner | Status |
|---|---|---|---|---|
| Q-001 | Kish and servant face-model training (ai-toolkit) | GPU | Ep 1 script review session | Kish done (2026-12-19, `kish_elder_v1.safetensors`); servant in progress (about 60 s a step on this laptop, done about 2026-12-20 evening); both test sheets queued after it (render-queue: q001-*-test-sheet, `tools/test_sheet.sh`) |
| Q-002 | Eevee pass of the 34 light-study frames for the seven new Ep 1 sets (command in `blender/previews/light/README.md`, branch `claude/ep01-new-sets-d220c5`; CPU Cycles versions exist) | GPU | Ep 1 script review session | queued (render-queue: q002-eevee-*, 7 jobs; runs after the q001 jobs) |
| Q-003 | Merge branch `claude/ep01-new-sets-d220c5` (Ep 1 sets E01-32–41, cameras, light studies) into main | Cody | render-queue session | done (2026-12-19, merged by default) |
| Q-004 | Ep 1 shot list: fill `blender_camera` from `blender/sets/ep01-new-sets-cameras.md`; apply E01-39 staging changes (01-079 at 135 mm, 01-146 at 35 mm, 01-043 raised camera, O1b barley shaft in the store room); 01-177 now has a set | CPU | `claude/look-v1-saul` | done (2026-12-19: 51 rows get set, camera, lens and a BLENDER note; the cold-open rows O1–O3, including O1b, are not in the CSV yet, so their cameras wait in the table) |
| Q-005 | Gibeah test shots 01-029–040 | GPU | | waiting (laptop disk space) |
| Q-006 | Screen the Kish and servant training sets with `tools/face_match.py` (models downloaded 2026-12-19 to `C:\Users\baerc\KingsData\models\`) | CPU | `claude/look-v1-saul` | done (2026-12-19: every face passes, none closer to Saul; backs and one profile judged by eye; `training/*/face-match.csv`) |
| Q-007 | Ep 1 audio rehearsal: retime after the V6 blocking and the approved cold open | CPU | `claude/look-v1-saul` | done (2026-12-19: cold open 5:04, hearing 4:09 against V5's 2:36, `ep01-review-v6/rehearsal-v6/`) |

## Cast and look
| Q-107 | Visual review 2026-12-19, training images: Saul 11–15 and 19 show a cloth sash where the cast file says leather belt; Kish 08 and 13 mantle reads as towelling; Kish and servant 10–11 dense parallel terraces (show-look §5.5). Fix in the next regeneration; servant 13 (six fingers) already moved out of the training set | CPU | | open |

| ID | Task | Needs | Owner | Status |
|---|---|---|---|---|
| Q-101 | Lock Look v1 (preset plus film-finish script, in show-look) | Cody | `claude/look-v1-saul` | done (2026-12-19, f1e276e; show-look §9.7) |
| Q-102 | Saul's aging: one portrait per age from `saul-ref-v6.png` | GPU | | open |
| Q-103 | Candidate looks for the new and uncast characters (from the cast entries) | GPU | | open |
| Q-104 | Retrain face models on Look v1 images, then cast LoRAs: Saul, Jonathan, David, the four elders | GPU | | open (Saul first: Q-106) |
| Q-106 | Saul training set: Codex images 01–20 from `saul-ref-v6.png`, screen, film finish, contact sheet for Cody | CPU | `claude/look-v1-saul` | queued (render-queue: q106-saul-chosen-v2-training, after the servant; Look v2 set in `ai-toolkit\datasets\saul-chosen-v2`; Cody approved training 2026-12-19; 15 images, 01–04 dropped: Cody chose the looser waves) |
| Q-105 | Ep 2 faces with no model: Ahinoam (pregnant), Saul's uncle, Nahash (scar is an overlay); fixed references for the speaking extras (cook, men at the tomb, man with the bread, man at the wall) | Codex (no GPU) | `claude/ep02-faces` | approved, training queued (2026-12-19: Nahash redone as `nahash-ref-v2.png`, 0.275 vs Saul; 8 Codex sets of 20 in `ai-toolkit\datasets\<id>`, shot lists and sheets in `training/<id>/`; jobs `q105-*-training` at priority 13–19 in the render queue) |

## Episode 2
| Q-208 | Visual review 2026-12-19, Ep 2 cameras. **Blocks:** Ramah 02-004 oil insert shows only sky (A3 aims at standing head height while Saul bends); Ramah 02-067 portion insert loses the board; Rachel's tomb 02-110 two men 2.98 m apart, only one reads. **Fixes:** Mizpah 02-240 gap filled by rear rank, 02-249 pack hides Saul's eyes; road 02-119 three bearers hidden by Saul's back; Gibeah 02-140 spear does not read; Ramah 02-061 post hides the servant; 02-259 no open scroll for the reed; Jabesh 02-275/276 still reads as day | CPU | `claude/ep02-sets` | done (2026-12-19, d9c4bae: all 10, each with a build check; CPU light studies re-rendered; the Q-204 Eevee worktree moved to d9c4bae) |

| ID | Task | Needs | Owner | Status |
|---|---|---|---|---|
| Q-201 | Ep 2 sets: build every unbuilt place in `ep02-shots-summary.md` "Sets and places not built" (feast hall, Gibeah street + high place + Philistine post, oak of Tabor, Rachel's tomb road, Mizpah 1 Sam 10 assembly and baggage lines, Gilead village and Jabesh, Saul's roof, the roads) | CPU | `claude/ep02-sets` | done (2026-12-19, d2127b3: five sets, E02-01–05 in `seasons/season-1/ep02-DECISIONS.md`; cameras for every shot in `blender/sets/ep02-sets-cameras.md`; waiting on Q-207 to reach main) |
| Q-202 | Ep 2 shot list: fill `blender_camera` from the Q-201 camera table | CPU | `claude/ep02-sets` | done (2026-12-19, d61afe4: 190 shots, every camera checked in its .blend; 02-281 set to dawn) |
| Q-203 | CPU light studies of the Ep 2 sets | CPU | `claude/ep02-sets` | done (2026-12-19: 43 frames, `blender/previews/light/README.md` on the branch) |
| Q-204 | Eevee pass of the Ep 2 light studies | GPU | `claude/ep02-sets` | queued (render-queue: q204-eevee-*, 5 jobs in the detached worktree `KingsData\wt-ep02-sets`; output stays there until someone commits it) |
| Q-205 | Ep 2 table read retime against draft 7 | CPU | `claude/look-v1-saul` | done (2026-12-19: 27:16, plan says 22:28; `ep02-shots-summary.md`) |
| Q-206 | Ep 2 shot list: stretch shot durations to the draft 7 table read (27:16; cue sheet in `KingsData\tableread\ep02-d7\cues.md`). The CSV's 32 scene IDs (02a, 28c…) do not map one-to-one to the script's 29 sluglines, so map scenes by hand first; best done by the CSV's owner | CPU | `claude/ep02-sets` | done (2026-12-19, 85475e3: 22:34, not 27:16: the read's extra time is the voice reading stage directions; six short lines lengthened; `ep02-shots-summary.md`) |
| Q-207 | Merge branch `claude/ep02-sets` (Ep 2 sets E02-01–05, cameras, light studies) into main | Cody | render-queue session | done (2026-12-19, merged by default on Cody's word) |

## Episode 3 and later

| ID | Task | Needs | Owner | Status |
|---|---|---|---|---|
| Q-301 | Ep 3 "Jabesh" (1 Sam 11–12): beats, continuity and script draft from `outline.md` | CPU | `claude/ep03-script` | done (2026-12-19, eb71ad4: `ep03-script.md` draft 1, beats, continuity, E03-01–10 in `ep03-DECISIONS.md`) |
| Q-302 | Ep 3 sets: Bezek, the Jordan ford at night, Gilgal with its ring of stones, an Ephraim village threshing floor (`ep03-continuity.md` Sets); then the shot list | CPU | `claude/ep03-script` (sets), `claude/ep03-fact-pass` (shot list) | done (sets d2d4161; shot list 854d56e on `claude/ep03-fact-pass`: 324 shots, 24:37, `ep03-shots-summary.md`) |
| Q-303 | Ep 3 fact pass and script-doctor pass (`writing.md` §7) on `ep03-script.md` draft 1 (branch `claude/ep03-script`) | CPU | `claude/ep03-fact-pass` (script-review session) | done (2026-12-19, 238db23: `seasons/season-1/ep03-review-d1.md`) |
| Q-304 | Ep 3 table read of draft 1 (`tools/tableread/`; new roles NAHASH, ELDER OF JABESH, MESSENGER OF JABESH, MAN OF ISRAEL fall back to one voice) | CPU | `claude/ep03-script` | done (2026-12-19: 19:20, likely under 22 on screen; E03-13; `KingsData\tableread\ep03-d1\`) |
| Q-305 | Merge branch `claude/ep03-script` into main | merge | Ep 3 sets session | done (2026-12-19, 834c7a7: merged `claude/ep03-cameras`, which carries `claude/ep03-script` and `claude/ep03-fact-pass`; Cody's go) |
| Q-306 | Ep 3 draft 2: grow the story to the 22–30 range where the text leaves room (E03-13: the night inside Jabesh, Nahash's reason, the first hours at Bezek, Saul and Ahinoam at the basin), then a new table read; no padding | CPU | `claude/ep03-fact-pass` (script-review session) | done (2026-12-19, 811cca9: draft 2, table read 23:34; E03-14–22) |
| Q-307 | Ep 3 cameras: build or dress the cameras the Ep 3 shot list still needs (`ep03-shots-summary.md` "Sets and Blender cameras"): Gibeah lane, gate and basin reverses; Jabesh relit for the hook, Nahash's stool on the gate path, the rope, wall, camp and fork angles; Bezek, the second ford, Gilgal's meal and rain inserts; then fill `blender_camera` | CPU | `claude/ep03-cameras` (Ep 3 sets session) | done (2026-12-19, 6685a43: 234/234 shots, one rule-placed camera each, checked; E03-23; branch cut from `claude/ep03-fact-pass`, so merge it after or instead of that one) |
| Q-308 | Ep 3 light studies (CPU Cycles, `_light_studies.py`): Jabesh relit for its day scenes, plus one frame per Ep 3 scene light (Bezek fires, ford at night, Gilgal day and rain, threshing floor); Eevee versions later as a GPU item | CPU | `claude/ep03-light` (Ep 3 sets session) | done (2026-12-19, 42ce93d, merged 3831ee6: 29 frames, E03-24) |
| Q-401 | Ep 4 "Seven Days" (1 Sam 13): beats, continuity and script draft from `outline.md` | CPU | `claude/ep04-script` (Ep 1 script review session) | done (2026-12-19, 4d448b7: draft 1, beats, continuity, E04-01–13; guide read 20:55) |
| Q-405 | Ep 4 fact pass and script-doctor pass (`writing.md` §7) on `ep04-script.md` draft 1, then draft 2 (branch `claude/ep04-script`) | CPU | `claude/ep04-script` (Ep 1 script review session) | done (2026-12-20: review `ep04-review-d1.md`; draft 2 on main, guide read 20:56, E04-15–24) |
| Q-406 | Ep 4 set additions after the script (the sets themselves are Q-402): the standing stone between the Geba post's huts; Saul's phase of the Michmash camp (A4) and the empty camp (G−2); palms and sea haze at the smithy; the Beth-horon road view west from the ridge (`ep04-continuity.md` Sets) | CPU | `claude/ep04-sets` (Ep 3 sets session) | done (2026-12-19, merged: stone upright and fallen, Saul's camp full and empty, palms, Beth-horon station R; set decision 5: from Michmash the post is hidden, its smoke shows; sea haze left to light and AI pass; `bible/sets/ep04-michmash-pass.md` §8) |
| Q-404 | Ep 4 shot list, after Q-405's draft 2 | CPU | `claude/ep04-script` (Ep 1 script review session) | done (387 shots, 22:50 including What’s Real, E04-25, `ep04-shots.csv` and `ep04-shots-summary.md`) |
| Q-407 | Ep 4 cameras: build or dress the cameras the Ep 4 shot list still needs (317 of 387 shots; `ep04-shots-summary.md` lists them), as Q-307 did for Ep 3 | CPU | `claude/ep04-cameras` (Ep 3 sets session) | done (2026-12-20, merged: 285/285 picture shots, one rule-placed camera each, checked; E04-26; the 32 rows left blank are graphics and atlas) |
| Q-501 | Ep 5 "The Cliff": beats, continuity and script draft, carrying Ep 4's hook | CPU | `claude/ep05-script` (Ep 1 script review session) | done (2026-12-20, on main: 1 Sam 14:1–15:3a, the outline's Ep 5 and Ep 6 rejoined (14:1–23 alone read 12:31), guide read 22:36, E05-01–14; "To Obey" is now Ep 6) |
| Q-502 | Ep 5 fact pass and script-doctor pass (`writing.md` §7) on `ep05-script.md` draft 1, then draft 2 | CPU | `claude/ep05-script` (Ep 1 script review session) | claimed |
| Q-503 | Ep 5 shot list, after Q-502's draft 2 | CPU | | open (after Q-502) |
| Q-309 | Eevee pass of the 29 Ep 3 light studies (command in `blender/previews/light/README.md`, Episode 3) | GPU | | queued (render-queue: q309-eevee-*, 3 jobs in the detached worktree `KingsData\wt-ep03-light`) |
| Q-402 | Ep 4–5 sets fixed by the text, ahead of the Ep 4 script: Geba and its Philistine garrison (13:3), the Michmash pass with the crags Bozez and Seneh (14:4–5), the Philistine camp at Michmash (13:16–23); Gilgal reused from Ep 3. Cameras wait for the Ep 4 shot list | CPU | `claude/ep04-sets` (Ep 3 sets session) | done (2026-12-19, merged: `bible/sets/ep04-michmash-pass.md`, `blender/sets/ep04_michmash_pass.blend`, 8 checks pass; set decisions 1–4 in the set file for the Ep 4 DECISIONS file; gorge depth and Michmash height flagged for the fact pass) |
| Q-403 | Ep 5–6 sets (renumbered 2026-12-20: the honey wood and the great stone are now Ep 5, Amalek and Carmel Ep 6) fixed by the text (outline Ep 6–7): the wood with honey on the ground (14:25–27), the great stone where the people slaughter and Saul builds his first altar (14:33–35), the city of Amalek and the valley (15:5), Carmel and Saul's monument (15:12), Gilgal for Agag (Ep 3 file). Same method as Q-402 (`bible/sets/ep04-michmash-pass.md`) | CPU | `claude/ep05-sets` (Ep 3 sets session) | claimed |
