# Character pipeline: one process for every face

**Owner:** the cast session (all character work, Samuel included), from 2026-12-18.
**Why:** an image model has no stored person; every picture redraws the face from words and a reference, so angle and expression make the jaw, nose and build drift. The fix is to **train each face into the model** (a face model, LoRA), from one approved reference per age, in one shared look, and to **measure** every image against the reference instead of trusting the eye alone.

**Rules for every step:** nothing deleted, overwritten, terminated, published or paid for without Cody's go in that moment; show results first (README working rules). One GPU job at a time on the laptop.

## The nine steps

| # | Step | Who | Tool / file | Output |
|---|---|---|---|---|
| 1 | **Character file**: identity lock, age stages, costumes | Claude, fact-checked by Codex | `bible/cast/<id>.md` | §3 lock, §4 stages, §5 costumes |
| 2 | **One approved reference per stage.** Codex/Gemini make **one solo portrait per age, each from the same base face** (never a multi-panel lineup, which re-guesses the face per panel). Knees-up, face large and evenly lit, in costume, no scars (scars are a later effects overlay) | Claude → **Cody approves** | `concept-art/<ep>/<char>-<stage>-ref-vN.png`, prompt in `codex-img-*.txt` | one image per stage |
| 3 | **Look v1**: the shared preset every image uses (below) | Cody approves once, then locked in `show-look.md` | `tools/look.py`, `tools/film_finish.py`, `tools/comfy/look_v1_api.json` | — |
| 4 | **Training set**: 28 shots × 2 seeds ≈ 56 images, made locally from the stage reference (FLUX.2 klein edit), then finished in Look v1 | Claude | `training/<char>-<stage>/shots.txt`, `tools/turnaround.py`, `tools/film_finish.py` | raw set outside the repo |
| 5 | **Automatic screening**: face-match score against the reference (drop below threshold), plus the rule checklist (below). Rejects never reach Cody | Claude | `tools/face_match.py` (CPU) | `screen.csv` |
| 6 | **Cody approves** the contact sheet of survivors | Cody | `tools/contact_sheet.py` | `training/<char>-<stage>/contact-sheet.jpg` |
| 7 | **Train** the face model: one character at a time on the laptop (≈ 2 h), or a batch on Runpod **only with Cody's go** | Claude | ai-toolkit config `C:\Users\baerc\ai-toolkit\config\<char>-<stage>.yaml`, captions from `captions.txt` | `C:\Users\baerc\ai-toolkit\output\<char>_<stage>_v1\` |
| 8 | **Standard test sheet**: 4 scenes × expressions × grooming/dirt states (below) plus a face-match report per image | Claude | `tools/look.py` with `--lora`, `tools/face_match.py` | `training/<char>-<stage>/test-sheet.jpg` + `test-screen.csv` |
| 9 | **Cody signs off**; the character file §11 records the face model file, checkpoint, strength and trigger word | Cody → Claude | `bible/cast/<id>.md` §11 | — |

Large files (raw sets, checkpoints) stay out of the repo (disk is tight); only shot lists, captions, sheets and reports are committed.

## Look v2 (Cody's go, 2026-12-19; `show-look.md` §9.8)

Look v1 below, with three changes:
- a sharp, matte finish with no grain (`tools/film_finish.py`, the default);
- *sharp clear frame from a film, matte dry skin, dry matte hair* in the realism block;
- no grain in the night block.

## Look v1 (locked 2026-12-19, Cody's go; summary in `show-look.md` §9.7)

Built from what worked on Samuel (realism tests, `training/samuel-old/realism-*.jpg`).

- **Base model:** Z-Image Turbo **bf16** (`z_image_turbo_bf16.safetensors`, weight_dtype `fp8_e4m3fn`). Not the nvfp4 file: on nvfp4 the face model barely takes.
- **Settings:** 12 steps, res_multistep / simple, cfg 1, shift 3, 1344×768 (16:9) unless a shot says otherwise.
- **Face model:** `LoraLoaderModelOnly` between the base and ModelSamplingAuraFlow, **strength 0.7**.
- **Realism block** (appended to every prompt): *candid documentary photograph, caught mid-moment, off-centre framing, natural light, 35mm film, slightly soft lens, real weathered skin with sun damage and age spots, unretouched, flat natural light, ordinary and imperfect, slightly asymmetric face, natural uneven hair.* The exact text lives in `tools/look.py`.
- **Night block** (any shot line containing "night"; `show-look.md` §3.4): the light words become *lit only by the small warm flame of a clay oil lamp, warm firelight on one side of the face, the rest of the frame falls into deep black shadow, coarse film grain.* Fire is the only key; never a blue grade.
- **Costume named in full** in every prompt, with the material: *coarse hand-woven wool with a matte, visible weave.*
- **Set rules** (appended): rough mud-plastered houses with flat roofs of wooden beams under packed clay and a low mud parapet; small square openings with wooden shutters; open saucer clay lamps; coarse hand-woven matte wool and linen; knee-length tunic, bare legs below the knee, plain sandals or bare feet.
- **Positive wording only.** Z-Image runs at cfg 1, with no negative guidance, so a phrase like "no tiled roofs" *adds* tiles (first Look v1 test, `training/look-v1-proposal.jpg`). Prompts say what is there; the reject list is for screening, never for the prompt.
- **Film finish** (`tools/film_finish.py`, after every render): blacks lifted to 4%; 35% blend with a 1.1 px blur; faint warm halation on highlights; luminance grain σ 0.035.
- **Reject list:** `show-look.md` §9.3.

## Screening (step 5)

**Face match:** OpenCV YuNet detector (MIT) + SFace recogniser (Apache-2.0), CPU. **Not InsightFace** (non-commercial licence). Cosine similarity of each image's face to the stage reference. Starting threshold 0.45 (SFace's own same-person line is 0.363); calibrate per character on the first approved sheet and record the number in the character file. Profiles and backs of heads score low or NOFACE by nature: those shots are judged by the checklist only.

**First calibration (2026-12-19; Saul, Kish, the servant).** Same person: 0.65–0.91 for front and three-quarter shots, 0.50–0.55 for profiles. Different people: 0.17–0.41, **except relatives:** Kish against Saul's reference scores 0.50, above the threshold. So always screen with `--others` (the references of relatives and the other leads in the same scenes): an image that scores at least as high against another reference is marked `CLOSER` and rejected. Detection runs on a 640 px copy (YuNet misses faces that fill a large frame). Reports: `training/<char>/face-match.csv`.

**Rule checklist** (each image; any fail = reject):
1. One person in frame (unless the shot is a pair test).
2. Costume as the character file (no trousers, buttons, buckles, metal fittings, towelling cloth, shirtless frames).
3. Set rules (no glass windows, window frames, tiled roofs, arches).
4. No scars, fresh cuts or marks that the file does not list.
5. Hair and beard as the stage says (length, colour, grey; never dreadlocks unless the file says so).
6. No extra fingers, melted hands or doubled features.
7. Not glossy, plastic or airbrushed (the reject list).

## Standard test sheet (step 8)

Same 16 prompts for every character, rendered with the trained face model, then scored:

- **4 scenes:** inside by lamplight; village courtyard, overcast; terraced hills, low sun; open country, harsh noon.
- **Expressions:** calm; laughing; angry; grieving/weeping; afraid; speaking.
- **Grooming/dirt:** clean and groomed; dusty and sweaty; wet hair after rain; blood-free battle grime (the `[UNCUT]` blood pass is separate).
- **Framing:** close-up, medium, full body, profile.

Pass: Cody sees one person in all 16, and the face-match report has no FAIL on frontal and three-quarter shots.

## Ages (one face model per stage)

- Each stage has its own reference (step 2), **made from the same base face**, and its own face model.
- Stage references are checked against the base with `face_match.py` before Cody sees them; a drop beyond normal ageing means the bones moved.
- Aging lineups (`*-aging-*.png`) are design sketches of the direction only, not references.
- **3D head** (MetaHuman, or a photo-to-head tool in Blender) only for a lead whose face model still drifts after training: the skull is then fixed and renders become shape guides. Not the default.

## Crowds and extras

- **Never load a lead's face model for a crowd shot.** Extras are rendered without any face model; leads are added afterwards.
- **Two leads in one frame:** stacking two face models blends the faces. Render with one lead's model, then add the second by a masked edit (inpaint or reference-edit) with the second model only on that region.
- **Lead in a crowd:** render the crowd plain, then edit the lead in, masked.
- **Extras must not look like a lead:** screen crowd shots with `face_match.py` against every lead in the scene; an extra scoring above the threshold for a lead is regenerated.
- Extras get variety on purpose: age, weight, skin tone within `israelites-iron-i.md`, hair, beard, missing teeth, scars on extras are allowed only as old, faded marks.

## Order

1. Look v1 approved (Samuel and Saul side by side).
2. **Saul, chosen stage**: steps 4–9, the first full pass.
3. **Samuel, old stage**: redo steps 4–9 in Look v1 (the current face model was trained before Look v1).
4. Then Jonathan, David, Kish, the servant, the elders.

## First portrait and close-up review

Use the [portrait realism guide](portrait-realism-v1.md) when writing the first prompt in step 2 and reviewing images in steps 4 and 5. Adapt skin, hair and garment wear to the individual before starting a batch.

## Cast continuity across years

At steps 1–2 and 8, use [the story-time continuity procedure](continuity-wear.md#9-following-the-cast-across-years) for all returning characters. Record each transition in the existing episode log. Use the cast file for identity and age stages, and the log for changes within a stage.

For each stage, test a familiar angle and expression with the usual grooming and one plausible variation. If the model reproduces a fixed hairstyle regardless of direction, add a small number of approved same-stage examples with specific grooming captions. Vary only what that character could change. Keep age stages separate. Check identity across grooming changes and test motion before approving a scene. A still-image similarity score alone cannot verify a performance.
