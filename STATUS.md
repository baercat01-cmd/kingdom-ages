# Showrunner status / handoff (2026-12-18, evening)

> **Overnight 2026-12-19 → 20 (render-queue session):** rented RTX 5090 pod `9730apuuksxb3b` ($1.39/h, Cody's go) trains unattended via `KingsData\cloud-run-2026-12-19\overnight.sh` (no AI): Saul v2 and the servant done; the 8 Ep 2 faces and any Ep 1 sets in `extra.txt` follow. Models land in `KingsData\trained\`, test pictures in `KingsData\look\pod-tests\`, log in `overnight.log`. The pod is deleted when the queue is empty after 03:30, hard stop 06:30. Morning: check `overnight.log` says the pod was deleted (`runpodctl pod list` should be empty).

> **Focus (Cody, 2026-12-19): Episode 1 only, deep first.** Episodes 2–6 are paused. The slice, `seasons/season-1/ep01-slice-v1.md` (the elders come to Samuel, 01-122–135), is made to final quality first, and its recipe is written to `bible/style/production-recipe.md`. Rules: `CLAUDE.md`, "How we build". **Ep 1 lead (from 2026-12-19, late): the slice session** (Claude, worktree `zealous-raman-9547f2`, branch `claude/zealous-raman-9547f2`). It owns the order of work, the slice and `bible/style/production-recipe.md`. Others take only what it hands them: `ep01-faces` (missing faces), `ep01-animatic` (the animatic; gets the slice voices from the lead), the render-queue session (laptop GPU queue and tonight's training card).


## Where things stand
- **Format (locked):** immersive drama, light narration; dialogue is faithful everyday speech; God's words are a close literal rendering. See README charter, `bible/style/writing.md`.
- **Scripts:** Ep 1 draft 7 (about 25 min), Ep 2 draft 7 (about 27 min, includes Mizpah). Shot lists: `seasons/season-1/ep01-shots.csv` (258 shots, 99 lip-sync) and `ep02-shots.csv`. Table reads are in `C:\Users\baerc\KingsData\tableread\`. Depth over runtime; the season can grow beyond 7 episodes.
- **YouTube:** The Kingdom Ages (@thekingdomages), live, phone-verified. TikTok, Instagram and Facebook are not yet signed up (Cody).
- **Samuel face model:** trained (`C:\Users\baerc\ai-toolkit\output\samuel_old_v1\`). Use the step-1250 checkpoint on the **bf16** base (`z_image_turbo_bf16`, weight_dtype fp8_e4m3fn) at strength 0.7, 12 steps.
- **Realism:** the realism prompt, the candid/imperfect block and the film finish all help (`training/samuel-old/realism-*.jpg`). Cody's latest notes:
  - still too perfect;
  - hair too thick, so the latest test has thinning hair and a sparse beard;
  - remaining issues: a shirtless frame, the mantle reads like terrycloth, window frames.
- **Next:**
  1. Lock **Look v1** (one preset plus the film-finish script, documented in show-look) once Cody approves.
  2. Make the cast session use it.
  3. Retrain face models on Look v1 training images.
  4. Then the cast LoRAs (Saul, Kish, servant, Jonathan, David, the four elders).
- **GPU:** Runpod account connected (about $19 credit). Rebuild per rental with `tests/acting-test-01/pod_setup.sh`; no persistent storage (cheapest). Acting test 01: under-acted bodies, narrow voice emotion (`tests/acting-test-01/notes.md`).
- **Rules:**
  - No delete, terminate, overwrite, spend or publish without Cody's explicit go. Show results first.
  - Sessions push their own committed work to their own branches without asking: a normal push, never a force-push, never a branch delete. Finished work is merged into `main` by default, without asking (since 2026-12-19).
  - Script, cast, set and bible questions are decided against the project's criteria and logged in `DECISIONS.md` as reversible, without stopping to ask (README, Working rules; since 2026-12-19).
- **Waiting on Cody:**
  - Samuel realism sign-off;
  - Saul lineup v5 or reference (cast session);
  - David's reference;
  - release day.
