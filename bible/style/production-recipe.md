# Production recipe (how every scene is made)

This is filled in by the slice (`seasons/season-1/ep01-slice-v1.md`). Every scene after the slice follows this file and nothing else. If a scene needs something that isn't here, add it here first, with the reason, and then make the scene. Rules: `CLAUDE.md`, "How we build".

Each step records the tool and model, the exact settings, what failed and why, the time and cost per shot, and how it was checked.

## 1. Voices
*(not yet proven)*

## 2. Cameras and blocking
*(not yet proven)*

## 3. Animatic
*(not yet proven)*

## 4. Stills: lead with a face model, carried-over face, crowd with no model
*In progress (slice Part A, 01-001 / 163 / 164, 2026-12-19). Not yet approved by Cody.*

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
*(not yet proven)*

## 6. Picture lock
*(not yet proven)*

## 7. Music
*(not yet proven)*

## 8. Sound and mix
*(not yet proven)*

## 9. Grade
*(not yet proven)*
