# S1 Ep 1: shot list summary

Shot list: `ep01-shots.csv` (UTF-8, one row per shot). Built 2026-12-18 from `ep01-script.md` (draft 3), `ep01-continuity.md` (Sc 01–38), `bible/style/show-look.md`, the cast files and the Blender sets. Status: **draft for Cody's review**.

**Runtime: 25:00 in each cut** (1,500 s). **274 rows:** 270 shots in the YT cut, plus 4 UNCUT alternates. Each alternate has the same length as the YT shot it replaces, so both cuts come off one edit.

## Shots per act (YT cut)

| Act | Script slot | Shots | Time | Narration at 140 wpm |
|---|---|---|---|---|
| Cold open (Sc 01–02) | 0:00–1:30 | 14 | 1:31 | (God's line only) |
| Act 1: How we got here (Sc 03–17) | 1:30–7:00 | 81 | 6:16 | 683 words ≈ 4:53 |
| Act 2: The demand (Sc 18–31) | 7:00–15:00 | 70 | 7:07 | 272 words ≈ 1:57, plus elder, Samuel, crowd and God |
| Act 3: The donkeys (Sc 32–36) | 15:00–22:30 | 82 | 6:42 | 339 words ≈ 2:25, plus dialogue |
| End hook (Sc 37–38) | 22:30–23:00 | 7 | 0:36 | |
| What's Real | 23:00–25:30 | 16 | 2:48 | 377 words ≈ 2:42 |
| **Total** | | **270** | **25:00** | |

**Pacing note:**
- Act 1 runs about 45 s over the script's slot because its narration alone is nearly 5 minutes. As the script says, time it on the first recording and trim Act 1 if it runs over.
- Acts 2 and 3 are under their slots by about the same amount.
- Spoken lines and locked-off holds keep their full length. Narration shots average about 5.5 s, cut on phrase breaks. The holds the script asks for are kept:
  - Samuel's 4-second face;
  - God's lines;
  - the empty seat;
  - the empty courtyard (15 s, locked off);
  - the 3-second look in the street.

## Shots per source type (all 274 rows)

| Source | Rows | Notes |
|---|---|---|
| still→i2v | 218 | 214 YT, plus 4 UNCUT alternates. Each needs an approved still, then Wan 2.2 image-to-video |
| blender→vace | 14 | Hero-set moves and wides: R1, R2, R3, R6, R7, R8, R9, R10 and G1, G2. 27 VACE windows of 81 frames |
| title card | 20 | Title, scripture cards, black, What's Real list and end cards (HyperFrames) |
| map | 17 | Atlas animations (HyperFrames over the terrain) |
| archival photo | 5 | Tel Shiloh today and its burn layer, hacksilber, a scale and weights (all to license, open access first) |

- **V-safe:** 131 shots are marked V-safe.
- **Short candidates:** 58 shots. They are the four shorts the script names (cold open, the king montage, the servant's silver, Dagon twice), plus the end hook.

## GPU estimate (laptop; no GPU work until Samuel's training finishes)

- **Stills:** 218 shots at about 8 s each is about 30 minutes for one image per shot. At 4 candidates per shot to choose from, it is about **2 hours**. Keyframe chains add stills (for example, G4's doorway chain A→B→C), so allow 2.5 hours.
- **Video:** 232 shots need motion, which is **321 clip windows** of 81 frames at 16 fps (5 s each): 294 image-to-video and 27 VACE. **Time per clip is not benchmarked yet.** Multiply 321 by the benchmark time once it is measured, and plan about 1.5× for retakes.
- **Finish:** frame interpolation to 24 fps, then the SeedVR2 upscale on about 20 minutes of footage. This also needs benchmarking. UNCUT passes render on the laptop only.

## What we don't have yet

### Characters with no face model (prompted from the cast file's text only)

| Who | Shots |
|---|---|
| Boy Samuel (child stage) | 01-009 |
| Samuel, judge stage (about 50–55) | 01-070, 076, 077, 080, 081 (the old-stage model plus age-down words: test it, or train a judge-stage set) |
| Eli | 01-038, 039, 042, 043, 043U |
| Joel | 01-084, 085, 087, 089, 090 |
| Abiah | 01-084, 086, 087, 091 |
| Ahinoam | 01-181, 182, 186, 187, 194, 195 |
| Merab (about 2) | 01-183, 192 |
| The speaking elder | 01-100 (one face recurs: worth a small model or a fixed reference) |
| Elders (crowd) | 26 shots: Sc 05, 13, 17, 18–30 |
| Village girls (the spring trio and the montage kitchen) | 01-127, 129, 232–241 |

### Sets and places not built

| Place | Shots | Note |
|---|---|---|
| Shiloh (sanctuary night, gate, road) | 01-009, 037–044 | Needed again in Season 1 |
| Ebenezer/Aphek battlefield | 01-025–028 (+ U alternates) | Terrain only; Aphek region not in the terrain set |
| Philistine coastal plain | 01-023 | Terrain |
| Ashdod temple | 01-048–056 | `kit/philistine-temple` exists as a spec, with no Blender model |
| Ekron/Philistine city gate | 01-058 | Kit `walls-and-gates` |
| Sorek valley road (the cart) | 01-059–062 | Terrain |
| Beth-shemesh | 01-063–066 | |
| Kirjath-jearim | 01-067–068 | Kit pillared house + terrain |
| Mizpah | 01-069–078 | Needed again for Saul's choosing (Ep 2–3) |
| Beersheba (settlement entrance) | 01-084–092 | Not the Iron II gate |
| Palace kitchen (montage) | 01-127–129 | |
| The spring below Ramah | 01-232–242 | Not in the Ramah Blender set; `kit/water-and-storage` §3 |

### Blender cameras to add
- **R11:** courtyard side (01-104).
- **R12:** reverse from Samuel's doorway (01-151).
- **R8b:** reverse of the mounting stone (01-157).
- A closer variant of R3 for the town gate seen from the path (01-251).

### Other gaps
- **Voices:** Ahinoam and Jonathan now have AI voices (added to the script's voice list, 2026-12-18). Both still need voice design from their cast files' §7.
- **Continuity log conflict:** `ep01-continuity.md` Sc 32 still calls Ahinoam "Silent", but in draft 3 she speaks one line (01-187).
- **Costumes:** the crowd costume IDs are still to be written (continuity costume list).

## Rules applied in the prompts
- **Trigger words:** `sml_samuel`, `sml_saul`, `sml_kish`, `sml_servant`, `sml_jonathan`. Characters without a face model get no trigger word.
- **Banned words:** no scars, buckles, trousers or tiled roofs in any prompt (checked by script). The scars are handled as follows:
  - Samuel's eyebrow cut comes from his face model.
  - Saul's cheekbone scar is a later overlay.
  - Saul's Day B thorn scratch is an overlay too. Both are noted in negative_notes.
- **Wear states** follow the continuity log:
  - Saul and the servant go from W1 on Day A to W3 from Day B.
  - Joel is at W0.
  - Samuel is W1 freshly washed in Sc 37.
- **God never has a face or figure.** Every God beat is a locked-off face or the still lamp flame, and its negative_notes say so.
- **YT/UNCUT:** violent beats (the Ebenezer rout, the Ark taken, Eli's fall) have a YT shot and an UNCUT alternate (shot IDs ending U).
- **Prompt format:** the global style suffix (§9.2) ends every prompt. V-safe shots ask for the subject in the centre third. Saul's height rule is in every Saul shot's negative notes.

## Updates (2026-12-18)
- **Ahinoam is visibly pregnant with Michal** in every farewell shot (01-181, 182, 186, 187, 194, 195), following timeline fix #10. Her prompt, notes and negative notes now say so.
- **Saul's prompts** (39 rows) are synced to reference v5: a strong, square-ish face, slightly lean at the cheekbones and jaw, and an athletic build that is never bulky or giant.

## Problems found in the source files (now resolved)
1. Samuel's hem: torn only from Ep 7. Fixed in `cast/samuel.md` (70c2c1e).
2. Kish is not tall (168 cm). Fixed in `cast/kish.md` (70c2c1e).
3. Saul is not "king", and not behind the oxen, in Ep 1. Fixed in `cast/saul.md` (70c2c1e).
4. **The Ark in the camp (Sc 05):** decided (Cody, 2026-12-18): it stays covered whenever it is carried (Num 4:5–6). The shot list is unchanged.
