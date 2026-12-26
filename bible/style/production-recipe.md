# Production recipe (how every scene is made)

This is filled in by the slice (`seasons/season-1/ep01-slice-v1.md`). Every scene after the slice follows this file and nothing else. If a scene needs something that isn't here, add it here first, with the reason, and then make the scene. Rules: `CLAUDE.md`, "How we build".

Each step records the tool and model, the exact settings, what failed and why, the time and cost per shot, and how it was checked.

## 1. Voices
*In progress (2026-12-20). The accent A/B is with Cody; no voice is locked until he picks.*

**The plan (levant-culture.md §21, Cody 2026-12-17):** one locked voice per speaking character, made once and reused for every line. Accents are a light flavour of the character's group (Southern, Ephraimite...), never an imitation. Narrator and GOD (V.O.) are Cody himself. Tool: `tools/voices/voices.py` (cast briefs, sample texts, line directions, all commands).

**Steps, per character:** `design` makes 3 candidates from the cast brief (Qwen3-TTS VoiceDesign, about 15 s of in-character text) → Cody picks by ear → `lock` cuts it to the locked voice (10-20 s, `cast/<id>.wav`) → `perform` speaks each line from it (Chatterbox clone; exaggeration 0.4/0.7/1.0 × cfg 0.3/0.5, 2 seeds = 12 takes a line) and `direct` adds VoiceDesign takes with the line's direction → `screen` keeps takes whose words Whisper hears exactly and whose voice matches the locked one (cosine 0.80) → Cody picks by ear. **The human-guided route:** Cody (or someone he picks) acts the line on his phone (`seasons/season-1/ep01-guide-reads.md`, drop folder `OneDrive\Kings voice drop`), and `convert` turns it into the character's voice (ChatterboxVC), keeping the timing and feeling. Compare blind with the AI takes.

**Accent A/B (Cody asked, 2026-12-19):** A = §21's English group texture, B = a light Levantine flavour, same lines, `abtest` (5 characters: Samuel, the Ephraim elder, the farmer, the girl at the well, the landowner's man). Every clip had exactly the right words (Whisper). Files: `tests/slice-01/voices-ab/`; candidates `tests/slice-01/voices-cast-candidates/` (c0 of each). The acting-test voices (Dec 18) used a Levantine accent wording that §21 rules out; they are superseded whichever way Cody picks.

**Where it runs, and what failed:**
- **The laptop (RTX 5060, 8 GB)** runs both tools on the GPU. Torch: the cu128 wheel download crawled (one 2 GB wheel at 0.6 MB/s), so copy torch 2.13.0+cu130 and torchaudio 2.11 from `ai-toolkit\venv` into each venv's site-packages (works on the 5060; Python 3.12), then pip the rest. Two venvs under `KingsData\voices\`: `tts-qwen` (transformers 4.57.3) and `tts-cb` (transformers 5.2.0, chatterbox-tts 0.1.7 `--no-deps`).
- **The laptop's internet is the bottleneck.** About 0.75 MB/s alone, about 0.1 MB/s while another session uploads to a pod. The models are about 8 GB (Qwen 4.3 GB, Chatterbox's English files about 3 GB, Whisper small 0.5 GB). Download them once and keep `~/.cache/huggingface`; never start them while uploads run.
- **On a pod it takes minutes:** venvs with `--system-site-packages` reuse the image's torch; downloads about 1 min; 30 design candidates plus 10 A/B clips in about 15 min on a 5090 (under 10 GB of VRAM, so it can share a training card between jobs). Cost: nothing extra on a card already paid for.
- **Chatterbox needs `setuptools<81`:** its watermarker (resemble-perth) imports `pkg_resources`; without it `PerthImplicitWatermarker` is None and every generate fails.
- **`hf download ResembleAI/chatterbox` pulls 13 GB** (multilingual models). Keep only `ve.*`, `t3_cfg.*`, `s3gen.safetensors`/`.pt`, `tokenizer.json`, `conds.pt`; on a shared pod it filled the disk to 96 % until pruned.
- **Claude can't listen.** Takes are screened by Whisper words, duration and speaker similarity only; Cody picks every voice and take by ear.

## 2. Cameras and blocking
*(not yet proven)*

## 3. Animatic
*Built for the whole of Ep 1 (v1, 2026-12-20, Q-009, decision E01-47); the slice is cut from it. Cody's approval of the slice animatic is still to come.*

**Tool.** `tools/animatic/build_animatic.py`. It is Python with PyAV (H.264 and AAC encoders bundled; there is no system ffmpeg on the laptop), Pillow and numpy. It runs on the CPU only, so it can run while the GPU trains.
- Whole episode: `python tools/animatic/build_animatic.py`. It writes `KingsData\animatic\ep01-v1.mp4` and `ep01-v1-timeline.csv` (every shot's start, length and picture, and every music cue) in about 13 minutes for 30 minutes of film.
- A plan only (the timeline CSV, no video): add `--plan`. It takes a few seconds. Run it first and read the timeline before spending the encode.
- One scene: `--only 01-122 01-135 ep01-slice-v1` writes `KingsData\animatic\ep01-slice-v1.mp4` with the same timing, voices and music as in the full cut, in about a minute.
- Output: 1280×720, 24 fps, CRF 23. The file is about 36 MB for 30 minutes.

**Voices.** Use the newest guide read that matches the script.
- The Ep 1 opening and hearing play the v6 rehearsal as recorded.
- From Act 1 on, the build uses the draft 7 table read (Kokoro, `KingsData\tableread\ep01`).
- The table read gives its silent action paragraphs a rule-of-thumb time: 3.5 s, plus 2 s per extra sentence. That is not picture time. The animatic drops it.
- Shots are grouped behind the line that opens them. Each group lasts the longer of its shot-list durations and its spoken lines plus 0.8 s. Lines within a group are 0.25 s apart.
- Shots are matched to lines by the first four words of each fragment of the shot list's `script_beat`, searching at most 30 cues ahead. That matched 90 % of Ep 1. The rest join the group before them, with their share of its time set by their shot-list durations.
- When the final voices exist, swap the table read for them. Nothing else changes.

**Pictures, in order of preference:**
1. The lit light study (`blender/previews/light/`).
2. A fresh CPU still from the shot's camera (`tools/animatic/render_stills.py`: Cycles on the CPU, 16 samples, denoised, 960×540, about 4 s a frame).
3. The blocking preview.

A shot with no camera borrows the nearest still of its own scene **and set**, dimmed, with its description on it. A shot with no set at all is a plain card. Night, dusk and dawn shots that have no lit study are tinted. Memories get a warm, desaturated tint and the illustrations a cold one. Moves come from the shot list's `camera_move`: push and drift push in 8 % over the shot; follow, track and pan pan across; handheld sways a little; everything else holds still.

**Failures, and the fixes now in the tools:**
- **Timeline markers bind cameras to frames.** Beersheba binds 01-005 at frame 1, and every camera rendered as 01-005. `render_stills.py` renders each camera at its own marker frame, with the bindings cleared (also Q-008).
- **The sets store their flat palette only as `diffuse_color`.** Cycles rendered them white. Copy it into the Principled BSDF's base colour, as `_light_studies.py` does.
- **The sets' world is near-black.** Day stills came out with a night sky. Set a pale sky (0.55, 0.62, 0.72; strength 0.8) and tint night shots later.
- **One camera, Aphek `A2_044_elders`, renders solid black** (Q-010). Check every fresh still by eye on a contact sheet before building.
- **`np.convolve` over 42 million audio samples never finishes.** Use a running-sum moving average for the speech envelope and the ducking.
- **Shot IDs are not ordered strings.** The copy-7 rows `01-O01…` sort after `01-020`. Select shots by their position in the CSV, never by comparing IDs.

**Temp music.** Synthesized in the script from the spotting draft (`seasons/season-1/ep01-music-spotting-v1.md`), never downloaded.
- One mood per cue: grief, warm, tension, awe, cold, journey, lamp, lonely, golden, calm or sting. Each has a fixed chord or plucked figure, with 2.5 s fades.
- The music sits at 0.16 of full scale and ducks to 40 % under speech.
- Each cue shows a gold note at the top right naming the real cue ("music: grief, low strings"). Write the spotting draft before the build; the music list in the script follows it.

**On screen.** The shot number and a short caption sit bottom left. Sound effects are written top left ("sound: jackal, far off"), not played. Cards and titles appear lower centre for 3 s.

**Checks.**
- Read the timeline CSV first: total length, which picture each shot got, music in and out times.
- After the encode, pull six to eight frames into a contact sheet and look at them.
- Then write the pacing notes (`seasons/season-1/ep01-pacing-notes-v1.md`): drags, early cuts, what plays.

**Cost.** CPU time only: about 2 minutes of stills and 13 minutes of encoding for the episode. No GPU, no money.

**Lesson for the next scene.** An animatic is only as useful as its cameras. In v1 the slice (01-122 to 01-135) shows just two real angles, because only `R4_back_of_crowd` and `R5_samuel_face` exist for it, plus the gate camera for 01-122. Finish step 2 (cameras and blocking) for a scene before cutting its animatic for approval, then re-run `--only` for that scene.

## 4. Stills: lead with a face model, carried-over face, crowd with no model
*In progress (slice Part A, 01-001 / 163 / 164, 2026-12-19). Not yet approved by Cody.*

**Set first, whole scope (Cody, 2026-12-20, E01-56). Before any picture of a place:** (1) its set file holds the plan of record: the evidence-based numbers (households, people per house, spread, tracks, signs of age) and where every scene there happens; (2) the whole place is built in Blender on the real terrain (DEM, compass-true), not just the patch one camera sees, with cameras for every shot there and life placed where the scene puts it; (3) each image is made over that camera's render (Codex reviews the brief first), so the land and layout never drift. Nothing is worked on alone: a change to a shot, set or still is checked against the whole place, the terrain, the history, the culture and the Bible text, and everything it touches is updated in the same commit. Reference build: `blender/sets/beersheba_village_v12.py`; labelled plans with `tools/label_plan.py`.

**Codex judges the finished pictures, and check 6 includes what each person knows (Cody, 2026-12-20, E01-68):** "it's all of that needs to be taken into context. And maybe have Codex go through and judge them as well." After a batch is generated, Codex reviews the finished images themselves against their briefs and the six checks, in one batch (`concept-art/ep01/prologue/briefs/RESULT-REVIEW-PROMPT.txt`), before anything goes to Cody; only passes are sent. Check 6 (real human life) always answers, for every person in frame: who they know and who is a stranger to them, what they can see at that moment, and what they would feel and do (Joseph's household had never seen him: only the brothers would be moved; the rest would hang back, unsure of an Egyptian lord).

**A set is locked like a character (Cody, 2026-12-20, E01-66):** "The sets should follow the same rule as the characters. We build out a set that's going to be used in different shots. So when we are filming in it, it is always the same and universal. So Codex does not make things up or invent things when working on scenes." A set is one textured Blender build, the way a face is one trained model: every building, wall, fold, tree and prop has its fixed shape and surface (per-object materials and wear), and every shot of the place, aerial, drone orbit, establishing or close, is rendered from that build. The AI pass only refines light, dust, cloth and skin on top of the render and is held to it (depth and edges, low strength); it may not add, remove or repaint any part of the set. Separate Codex paint-overs per camera are no longer allowed for sets: they reinvent the surfaces, so two shots of one place stop matching. If a shot needs something the set doesn't have, the set is changed first, then every shot uses the change. Reference: `blender/sets/beersheba_look_v14.py`.

**A day in the life, everywhere (Cody, 2026-12-20, E01-63):** "everything needs to be done as a day in the life." Every set file names the season, the day and the hour of each scene there, and lists what is happening across the whole place at that moment: what each household is doing, where the animals are (penned, out with the flocks, at the water, tethered, working), and the tools and work in hand (querns, looms, jars, ovens, ploughs, sickles, threshing, fuel). That life is built into the Blender model with the set, not added in the prompt afterwards, so every shot of the place, near or far, shows the same day going on. Reference: `blender/sets/beersheba_village_v13.py` (Beersheba at midday on a hearing day in the barley harvest: 241 animals, reapers, threshers, women at querns and looms, donkeys carrying sheaves and water).

**The pre-generation checklist (Cody, 2026-12-20). Nothing is generated until its prompt passes all six, in this order.** Write the answers, one or two lines each with sources, in the prompt file (`# CHECK` lines above the prompt) or the shot's notes, then build the prompt from them:
1. **The set.** It matches the set as built: the Blender plan, terrain and cameras, and the place's `bible/sets/` file (copy its look line and avoid list). If no set exists, the era or kit file (`opening-story-v1/eras-v1.md`, `bible/kit/`).
2. **The Bible.** What the text actually says, verse by verse, and nothing it doesn't.
3. **Historians.** The historical reading of the period and place.
4. **Archaeology.** What the digs show for that period: stratum, house type (`kit/pillared-house`, `kit/hill-village`), tools, dress.
5. **Context.** Who lived there and how; what else was happening; how old and lived-in the place is (worn paths, repairs, layers of use).
6. **Real human life.** Natural, not staged: people doing ordinary things for real reasons, placed where they would really be, nothing haphazard or random, nothing posed for the camera.
**Fill the gaps (Cody, 2026-12-20):** "we take what we know, we base it off that, and then fill in the rest of the details." Where the evidence is silent or patchy, show the fullest picture it allows (ask the reviewer for the largest defensible size), not the bare excavated minimum; fill gaps with what is typical of that period and place, tagged [DRAMA, bounded by PLAUS]. **Codex reviews the brief before any image** (text only, cheap): brief in `…/briefs/<shot>.md`, reviewer prompt `concept-art/ep01/prologue/briefs/REVIEW-PROMPT.txt`, review saved beside it as `<shot>.codex-review.md`; its FIXes go into the prompt. The result is checked against the same six (plus the still gate below) before it goes to Cody. Why: Beersheba came out walled (an Iron II town, not Samuel's) and then as isolated box huts (not the pillared courtyard houses of the period), both because the prompt was written from memory instead of from the research and the set.

**Which route makes a final (Cody, 2026-12-20).** A trained character's final shots always use that character's face model. A reference-only character is made from their fixed portrait by reference edit. Codex-only stills of a trained character (Samuel, the farmer) are tests, never finals. Tell Cody which route made every still you send him.

**The gate: every still passes all of these before it goes to Cody.** Check at full size, side by side with the approved Look v2 references (`KingsData\codex\saul-chosen\finished-v2\`) and the character's reference portrait. One fail means regenerate.
1. **Hair and beard:** soft, real hair with flyaways, thinning where the character is old (Samuel: thinning hair, a sparse beard). Fail: crisp, wiry, over-defined strands, a crunchy or too-thick beard. (Cody on 01-164: "the hair in his beard and hair on top of his head and just his skin... not the way it was done when we made the critiques to Saul".)
2. **Skin:** matte and dry, natural unevenness, a faint haze, like a frame of video of a real actor. Fail: crispy or over-sharpened texture, a rash of dark spots, shine, or a render-like level of detail.
3. **Cloth:** plain, loosely woven, undyed wool or linen with visible single threads. Fail: embossed, jacquard or patterned weave, terry towelling, fleece.
4. **Surfaces:** stone, plaster and lichen irregular and natural. Fail: repeating scales, "popcorn", sequins, ringed or spiral hollows.
5. **Props and set:** small open saucer clay lamps only, belts tied or knotted leather, wooden shutters on small square openings, flat clay roofs. Fail: a glass or metal lantern, a metal buckle, bars or glass in a window, tiled roofs, arches.
6. **Hands:** one thumb and four fingers, and the character's hand marks where there is a hand sheet.
7. **Less perfect (the standing rule, Cody 2026-12-20 on Saul v2: "a little too perfect... dirt, sweat, whatever, without retraining"):** the shot's wear from `continuity-wear.md`, plus visible pores, uneven sun-darkened skin, chapped lips, dust in the beard and neck creases, sweat-damp hair with frizz and broken strands, dirt under the nails, sweat-stained and dusty cloth; nothing clean or polished. Face model at about 0.7, flat and unflattering light, off-centre framing. Do not retrain for it.
8. **Identity:** `tools/face_match.py` against the character's reference passes (0.45 or more), and no one else in the frame shares the face.
9. **Finish:** `tools/film_finish.py` (v2) on every still before it is sent or animated. `tools/look.py` does it automatically; Codex stills get it by hand: `python tools/film_finish.py in.png --out DIR` (same file name in DIR; without --out it writes `<name>_film.png` beside the input).

**Route 1: Codex image generation (no GPU, no rental).** `codex exec -m gpt-6.3-astra` with the images attached by `-i`, one run per folder, prompts in `tests/slice-01/codex-prompts/`. About 1 to 2 minutes per image; four run in parallel. Cost: Codex plan usage only (about 20 k tokens per image), no rental.
- **What to attach:** the Look v2 style still (`style-v2.png`, style only), the character's locked reference (`concept-art/ep01/samuel-ref-v8.png`) and the Blender camera preview (`blender/previews/light/<set>_<camera>.jpg`) as a layout guide. Say in words what each image is for. The grey blockout steers the angle and placement well enough; it does not have to look like anything.
- **Face:** Codex holds Samuel from the v8 reference without a LoRA: face_match 0.65 to 0.71 against v8 on four 01-164 stills (pass is 0.45).
- **Start every prompt with:** "Use ONLY your built-in image generation (image_gen). Do NOT edit, composite, patch or retouch pixels with code or any script; if a result is wrong, generate again." Without it, asked to change one thing in an image, Codex patched pixels in PowerShell and left a seam and a pasted block of sky (164 v2, rejected).
- **To change one thing, regenerate the whole frame** with the old frame attached as the reference and a list of what to keep. That worked (164 v3: the stone made 1.6 m and narrow, the face kept).
- **Scale:** say the size of props against the actor ("its top level with his eyes, no wider than his shoulders"). Left alone, Codex made the 1.6 m standing stone a 2.5 m menhir.
- **Hands (Cody, 2026-12-19: "the hand almost looks too uniform and perfect"):** AI hands come out like a hand model's, even and clean. Give each lead a **hand sheet** of fixed marks (Samuel's: `tests/slice-01/samuel-hand-sheet.txt`: arthritic knuckles, a crooked little finger, a split thumbnail, earth under the nails, an old scar, a raised vein) and paste it into every prompt that shows the hand. Make the macro first and attach it to the wider shots, so the marks carry over. Written as a list of marks, it can overshoot into a deformity (001 v2a); ask for "a real old farmer's hand, not a medical deformity".
- **Texture faults to check at full size:** repeating scales or "popcorn" on stone and lichen, and ringed or spiral hollows. Name the fault in the prompt ("no repeating texture, no scales") when regenerating.
- **Which hand:** "the back of the right hand to camera puts the thumb on the left". State the hand and the side of the thumb, and keep it the same in every shot of the match.


## 5. Motion and lip sync
*On trial (2026-12-25, E01-76). Proven only when Cody keeps the clips from the two-shot test. Lip sync is not tested yet.*

**Tool:** `tools/shots/shot.py` (its header lists the commands). **Model:** Meta Muse Video 2, $0.08 a second with sound, 4 to 30 seconds, 1280x720 at 24 fps ([price](https://dev.meta.ai/docs/pricing-rate-limits), [guide](https://dev.meta.ai/docs/muse-video), [prompting](https://dev.meta.ai/docs/skills/muse-video-2-guide.md), read 2026-12-25).

**How a shot file is written** (`seasons/season-1/shots/<id>.toml`):
- The approved still is `@Image1` and the clip opens directly on it.
- The camera is in numbers: lens, height, how far it travels and in how many seconds. It always moves (E01-75).
- The action is in timed beats that fill the clip. About 8 to 10 seconds a clip works best.
- Say what should be seen, not what shouldn't: naming an unwanted thing can make it appear. What must never happen goes in `never`, which only the judge reads.
- All six pre-generation checks (§4) are answered in the file, or the tool refuses to run.
- Never send a rough 3D draft as the look. Take the camera numbers from Blender and write them in the shot file.

**Checks, in order.** Measured: 720p, 24 fps, no stutter, no heavy grain or shake, a camera that moves. Then Codex compares eight frames of each take with the approved still. Only its best passing take goes to `KingsData\shots\for-cody\`. Eight still frames can't show everything about movement, so the session also watches for what the measurements say.

**What the two-shot test showed (2026-12-25, six takes, $3.84; waiting on Cody):**
- Two usable shots from six takes. The start is the weak part: a one-frame glitch, or a limb that moves oddly while the clip settles. Plan 8 seconds and expect to keep 6 to 7.
- Look closely at the first 1.5 seconds frame by frame. Eight evenly spaced frames missed the odd arm in the Jabbok take.
- A big camera rise changes the background (the far town grew). Fine in one shot; don't cut it next to a shot that shows the same town.
- Trimmed picks are in `KingsData\shots\picks\`; full takes stay in each shot's folder.

**Why the laptop stopped:** Wan 2.2 on 8 GB took about half an hour a clip and gave 832x480 at 16 fps. Cody rejected both clips (E01-75), and both fail the measured checks.

## 6. Picture lock
*(not yet proven)*

## 7. Music
*(not yet proven)*

## 8. Sound and mix
*(not yet proven)*

## 9. Grade
*(not yet proven)*
