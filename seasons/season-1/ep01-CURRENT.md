# Episode 1 · What is current (read this first)

Every Claude and Codex session reads this file before doing any Episode 1 work. It names the one file of record for each thing. Anything not listed here, or listed as superseded, is history. Don't build from it. When a decision changes something here, update this file **in the same commit** (rules: `CLAUDE.md`, "Keep decisions in one place").

Last updated 2026-12-25 (E01-88, the Nolan-style opening is in use).

## Story
- **Script of record:** `seasons/season-1/ep01-review-v8/script.md` (reading copy 8). Reading copy 7 plus the new opening (E01-52).
  - Superseded: `ep01-review-v7/script.md` (reading copy 7), `seasons/season-1/ep01-script.md` (draft 7) and `ep01-review-v6/script.md` (reading copy 6).
- **Decisions log:** `seasons/season-1/ep01-review-v6/DECISIONS.md`. Every decision goes here, with a date and who made it.
- **Opening pictures and clips (E01-82, 83):** looks, props, places and light are locked in `opening-sheet.toml`; pictures come only from `tools/shots/still.py`, clips only from `tools/shots/shot.py`. The Bible start is `P01-book`, the verse page and the ink road (E01-86; `P01-ink` is superseded); the clips are muted under the narration and music (E01-84).
- **THE OPENING (E01-85, Cody, 2026-12-25): the 66-second version; its cut is now the one in E01-88, below.** Bible, ink road, Abraham walking, the well taken and the seven lambs, black ("About a thousand years later"), old Samuel, the well at Beersheba; then a hard cut to the girl at the well. Cut: `tools/opening_short.py` → `KingsData\prologue\cut\opening-short-v2.mp4`. The verse page is made by `tools/opening_page.py` and the ink road by `tools/opening_road.py` over the clip `P01-road`; the land is always the dry, brown, stony hills of `P03-abraham-walk`, never green (E01-86). Voice: Cody's take of 2026-12-20; no new recording. Still needs: music (licensed library music, no AI music), mix, grade, 4K. Clips not in it (stars, Isaac, Jacob to Gideon) stay in `KingsData\shots\for-cody\` for flashbacks or a separate backstory video; no more of them are made. **Where the lines below differ, this wins.**
  - **IN USE FOR NOW (E01-88): the Nolan-style cut of the same story,** `tools/opening_nolan.py` → `KingsData\prologue\cut\opening-nolan-v1.mp4` (67.5 s, temporary score). It replaces the cut `opening-short-v2.mp4` named above. Clips: `P04-well-drive-v2`, `P04-king-v1`, `P11-samuel-v2`, `P03-wide-v1`, `P01-page-v6`.
- **Older, superseded in length and content by E01-85: the opening (E01-52, Cody, 2026-12-20):** a history prologue of about 3 to 3½ minutes (a Bible on a table, the ink of Genesis 12 drawing the road into Canaan, then moving snapshots from Abraham to Samuel, ending "here at Beersheba, where Abraham dug his well"), then a hard cut to the girl at the well (O1–O2), then the road south with music only (O3), then Beersheba (O15–O16).
  - Source: `opening-story-v1/prologue-plan-v2.md` (beats, narration, Codex review). The book shot is generated first, not filmed. The eras' look: `opening-story-v1/eras-v1.md` (E01-38), except its rule 6 (no maps) for the one ink-map moment.
  - **Set first, whole scope (E01-56):** every place is one locked plan and Blender build on the real terrain with its scenes placed; images are made over its renders (`production-recipe.md` §4).
  - **Sets are locked like characters (E01-66):** one textured build per place, every shot rendered from it; the AI pass refines on top and never invents or repaints the set. Beersheba: `blender/sets/beersheba_look_v14.py`.
  - **Opening starts today (E01-58):** a modern, slightly worn Bible on a stand, then back in time.
  - **Pre-generation checklist (Cody, 2026-12-20):** every prompt passes the six checks in `bible/style/production-recipe.md` §4 (set, Bible, historians, archaeology, context, real human life), written beside the prompt, before anything is generated.
- **Top priority (Cody, 2026-12-20): the opening plus a 60–90 s trailer.** Narration page for Cody to read: `ep01-prologue-read.md` (his read is the voice track; no synthetic voices). Stills in Look v2: `concept-art/ep01/prologue/` (Codex, prompts beside them; ancestors wide, from behind or silhouetted, only Samuel close and from his model). First six sent 2026-12-20: P01 book and page, P02 land, P03 Abraham walking and the stars, P07 brick fields. Then P04 Ishmael, Isaac, the lambs at the well; P05 the Jabbok, the family camp; P06 the pit; P08 Passover, the sea; P09 manna, Sinai, the Jordan (v2), the boundary stone; P06 the embrace (v2); P10 Deborah, Midian, Gideon; P12 Beersheba from above. Samuel (beat 11) from his model: v1 (`samuel-model-shots.txt`) failed the gate (set clutter by the road, trimmed beard, sash band), v2 queued (`samuel-model-shots-v2.txt`, q012). P12 Beersheba v1 is REJECTED by Cody (walled town; Ep 1 Beersheba is unwalled Stratum VIII, `bible/sets/beersheba-open-place.md`); v2 and v3 superseded; v1–v6 are superseded by E01-57: **every Beersheba image is now made from the whole-village build** `blender/sets/beersheba_village_v12.blend` (plan of record `bible/sets/beersheba-open-place.md` §7, labelled plan `blender/previews/beersheba_v12_Plan-village-labelled.jpg`: ~20 households, wells in the wadi, scenes placed; O15 opens on a cinematic establishing shot). P12 is regenerated over the `P12-aerial-a/b` renders after Codex reviews the brief. Motion sample (free, laptop, Cody's rule f51b8bb): book, Abraham, Jabbok as ~5 s Wan 2.2 I2V clips at 832x480 in Look v2, `tests/prologue-sample/`, q011, after the servant training; no credit ask until Cody approves it.
  - Superseded: REVISIONS-claude-v1 §1's era sequence (O4–O14) and `opening-story-v1/narration-v1.md`.
  - **Timed opening cut v1 (E01-72):** Cody's take 1 cleaned (`KingsData\voices\narration\clean\`), stills cut to it by `seasons/season-1/opening-story-v1/opening-cut-v1.cues.txt` with `tools/opening_cut.py`; recut by editing the cue list. Samuel and Beersheba are stand-ins.
  - **The Ark (E01-71):** every Ark shot uses the locked prop `blender/props/ark_v1.blend` (covered, winged profile, gold poles; renders in `blender/previews/ark_v1/`). Never uncovered.
  - **The hand on the standing stone is NOT the opening.** It is shots 01-163 and 01-164 only.
- **Shot list:** `seasons/season-1/ep01-shots.csv`. The well and the road are the `01-O01…O03` rows; O04–O14 are superseded by the prologue, whose rows are added after Cody's timed scratch read. Rows 01-001 to 01-004 are superseded by O1–O16.
  - `ep01-production-order-v1.md` is a draft 7 snapshot. Its opening section is superseded.

## Look and faces
- **Look:** Look v2 (`bible/style/show-look.md` §9.8): sharp and clear, matte dry skin, natural hair and beard (not wiry rendered strands), a faint haze, no grain. Approved references: `KingsData\codex\saul-chosen\finished-v2\`.
- **Faces:** `concept-art/ep01/*-ref-v1.png`, plus `face-screen.csv`. Who gets a face model and who stays reference-only: E01-43 to E01-45 (rule: ten or more shots of their own across the season).
  - Joel and Abiah were redone as brothers dressed as judges.
  - The farmer, the landowner, the old witness and the Ephraim elder are carried over from the casting and the acting test.
- **Trained face models:** `KingsData\trained\`. Samuel `samuel_old_v8_20_v1` (step 1250; approved in Look v2 by Cody, E01-48, no retrain), Saul `saul_chosen_L24_v1`, Jonathan `jonathan_youth_v7_24_v1`, Kish `ai-toolkit\output\kish_elder_v1`.
  - **Saul's servant (E01-53, 2026-12-20): about 28, not 17.** New portrait `concept-art/ep01/servant-ref-v2.png` (screened clear: closest Kish 0.31, Saul 0.28, every elder and the farmer under 0.25), approved by Cody 2026-12-20; set of 20 screened clear in `training/saul-servant-v2/` and model `saul_servant_v2` (trigger `sml_servant`) trained on the laptop and in `KingsData/trained/saul_servant_v2/`; its four test pictures (own six-check shots, `training/saul-servant-v2/test-shots.txt`) all match the portrait (0.47–0.77, none closer to another cast member) and were sent to Cody 2026-12-20. Seen in the tests, write against them in shot prompts: no buttons on the tunic, no wall lamps, open scrub hills (not a village) on the road. Superseded: `servant-ref-v1.png`, `training/saul-servant/`, `saul_servant_v1` (the 17-year-old). Never build the servant from them.
  - Training on the rented card tonight: Saul (Look v2), the servant, the eight Episode 2 faces, then the Ephraim, Judah and Manasseh elders and the farmer.

- **Every still passes the gate in `production-recipe.md` §4 before Cody sees it** (hair and beard soft, skin matte, plain cloth, natural surfaces, period props, hands, the "less perfect" rule, face_match, film_finish v2). **Less perfect** is a standing rule for every character (Cody, 2026-12-20): wear, dust, sweat and dirt in the prompt, face model at about 0.7, flat light; never a retrain for it.
- **Every final shot of a trained character uses that character's face model** (Cody, 2026-12-20). A reference-only character is made from their fixed portrait by reference edit. Codex-only stills of a trained character are tests, never finals.

## Motion (E01-76, Cody, 2026-12-25)
- **Method of record:** `tools/shots/shot.py` with the shot files in `seasons/season-1/shots/`; `production-recipe.md` §5. A paid online model makes the clips, not the laptop.
- **Now:** the two-shot test is done and both clips are kept (E01-79), in `KingsData\shots\picks\`. Look targets: *The Revenant* and *The Nativity Story* (E01-78). The opening was made on fal under a $20 cap (E01-80) and is settled at 66 seconds (E01-85); narration v2 is dropped.
- **Talking (E01-89):** the first test, `O01-well-talk` v1, is kept (E01-90). Voices come with the clip; voices are matched to a person's first kept clip with ChatterboxVC on the laptop when they drift (E01-91).
- **The well scene (O1–O2, E01-91 to E01-95):** one built set, `blender/sets/farmer_valley_v2.py`; every shot there starts from one of its cameras. Rehearsal with animated characters: `blender/sets/well_rehearsal.py` → `KingsData\sets\farmer-valley\well-rehearsal-v1.mp4`. `well-scene-v3.mp4` and the talking clip `O01-well-talk` v1 show the well inside the village and are superseded, but their voices and timing stand. Next: Cody's word on the rehearsal, then set pictures for talk, walk, pay and draw, then his yes to film them (about $1.08).
- **Before an episode is paid for (E01-77, Cody, 2026-12-25):** he has seen the finished quality, talking faces included, and the episode has a believable way to pay for itself: "I will need it to pay off".
- Superseded: remaking P03 and P05 on the laptop (E01-75's last line) and the Wan TI2V-5B and frame-interpolation downloads. The quality bar in E01-75 stands.
- **On hold until the test is judged:** the Samuel voice pick (test 3). The same model takes voice samples, so his voice may be tried there next.

## Spending rule (Cody, 2026-12-20)
"I am not going to render anything, spend that much money on anything until, uh, like, I know what I'm getting, and that is verified, and, like, it's what I deem correct." No rented card, paid service or big render batch is proposed until Cody has seen and approved a finished sample of exactly that output, made for free on the laptop first where possible. Ask for spend only with that approved sample in hand.

## Voices
- **APPROACH (E01-61, 2026-12-20):** human performances changed into each character's voice by voice conversion on the laptop. Cody records the narrator, God and a first Samuel test line; nothing paid until he approves a finished sample. Voice work may resume on this approach only.
- **REJECTED (E01-54, Cody 2026-12-20):** every voice so far (Qwen3-TTS VoiceDesign, Chatterbox, both A and B accents) "do not sound like people". Do not use, cut or send them. The accent question waits until we have voices that sound human.
- **Accents:** `bible/peoples/levant-culture.md` §21. Samuel is Ephraimite. **No voice is locked.**
- **Tools and samples:** `tools/voices/`, `KingsData\voices\`. Cody is the narrator and the voice of God. Guide reads: `seasons/season-1/ep01-guide-reads.md`.
- **Samuel test 1 (E01-67, 2026-12-20):** Cody's prologue section 10 converted with ChatterboxVC to John Greenman (LibriVox, public domain), `KingsData\voices\samuel-test\Samuel test 1 - converted voice.wav` beside `Samuel test 1 - Cody original.wav`. **Rejected by Cody (E01-68): "does not sound like Samuel at all."** Next targets are older and hoarser, tried on his in-character 8:11 line.
- **Samuel test 2 (E01-70):** Cody's in-character take (18:14) converted; A (Wales), B (Smalley), C (Nelson) in `KingsData\voices\samuel-test\t2\`, waiting on his pick. **Rejected by Cody (E01-73): "I do not like any one of those"; the voice must match the face.** Do not use A, B or C.
- **Samuel test 3 (E01-74):** aged delivery + Seed-VC, Seed-VC v2 style, and clones of public-domain old men; outputs in `KingsData\voices\samuel-test\t3\`, waiting on Cody's ear.

## How we make it
- **Rules:** `CLAUDE.md`: deep first, Episode 1 only.
- **The slice:** `seasons/season-1/ep01-slice-v1.md`. Part A is the girl at the well (O1–O2), which now follows the prologue, finished for Cody to judge. Part B is the elders at Samuel's door (01-122 to 01-135), together with the hand payoff (01-163/164).
- **Recipe:** `bible/style/production-recipe.md`. Every scene follows it.
- **Lead session:** "Ep 1 slice lead" (see `STATUS.md`).

## How Cody works
- He judges finished-looking stills, clips, voices and scenes. Animatics and blocking are internal tools, not things he approves.
- He listens more than he reads: write to him in plain prose with no tables, and send images individually, phone-size.
- He makes decisions in chat. The session that hears one writes it into DECISIONS.md and this file the same hour.
