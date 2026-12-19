# Hand-over: character work (for Codex or any next session), 2026-12-18

Cody ran out of Claude usage mid-task. This note is enough to continue. Read first: `README.md` (working rules), `STATUS.md`, `bible/style/character-pipeline.md` (the one process for every character).

## Rules you must keep
- **Nothing deleted, overwritten, terminated, published or paid for without Cody's explicit go in that moment (working-branch pushes are fine without asking since 2026-12-19; `main` still needs his go).** Show results first; never answer your own question to him. New files get new names (v2, v3...), never overwrite.
- One GPU job at a time on the laptop (8 GB card).
- Commit locally with messages ending `Co-Authored-By: ...` as the repo does; **do not push** without Cody's go.
- Cody's bar: **"like a professional studio, real actors and real scenes."** If it reads as AI (glossy, airbrushed, HDR, symmetrical model faces, sculpted beards), say so plainly; he would rather stop than ship slop.

## Where things stand
- **Approved and locked:** Saul `concept-art/ep01/saul-ref-v6.png` (athletic, not a giant; slightly lean face; slim neck). Kish `kish-ref-v1.png`, servant `servant-ref-v1.png`, Jonathan `jonathan-ref-v7.png` (dark natural hair, quiet smile; "route 2"), David `david-option-b2.png` look (copper curls, green-hazel eyes, no freckles, no streak). Cast files in `bible/cast/` record all of this.
- **Saul's aging:** latest `saul-aging-v6.png` (realistic style; jaw still drifts between 37 and 45). Agreed fix: build each age as its own portrait from `saul-ref-v6.png`, not a multi-panel lineup. Not started.
- **Decision (Cody, 2026-12-18):** Codex may make the **training set** (about 20 images) of a locked face, because local tools drift from the face. This relaxes the old rule "paid model = one reference only"; Cody accepted the OpenAI-terms concern.
- **In progress: Saul's Codex training set.** Folder `C:\Users\baerc\KingsData\codex\saul-chosen\` (outside the repo). Prompts `b1.txt`–`b4.txt` there (5 images each; shared instructions at the top of each). Cody asked to **run batch 1 alone and show him before the others.** Batch 1 (01–05) was running when this note was written; 06 and 16 exist from an earlier stopped run.
  - Command, run inside that folder, one batch at a time:
    `codex exec -m gpt-6.3-astra -s workspace-write --skip-git-repo-check -C . -i saul-ref-v6.png -i saul-aging-v6.png < b1.txt`

## Next steps, in order
1. Show Cody batch 1 (01–05) as a contact sheet (`tools/contact_sheet.py` or a simple PIL grid). Say honestly whether each is the same man and whether it reads as a real photograph. **Wait for his go** before batches 2–4.
2. Run batches 2, 3, 4 one at a time, showing him each.
3. Screening: `tools/face_match.py` needs two OpenCV Zoo model files in `C:\Users\baerc\KingsData\models\` (`face_detection_yunet_2023mar.onnx`, ~0.3 MB, MIT; `face_recognition_sface_2021dec.onnx`, ~37 MB, Apache-2.0, from github.com/opencv/opencv_zoo). **Not downloaded yet: ask Cody first.** Then: `python tools/face_match.py concept-art/ep01/saul-ref-v6.png C:\Users\baerc\KingsData\codex\saul-chosen --csv screen.csv`. Drop FAILs; keep profiles/backs by eye.
4. Film finish on the survivors: `python tools/film_finish.py <files> --out <dir>`.
5. Cody approves the contact sheet.
6. Train Saul's face model on the laptop (about 2 h): copy and adapt `C:\Users\baerc\ai-toolkit\config\samuel-old.yaml` (caption encoding on CPU via `te_on_cpu`, `layer_offloading` 0.35), dataset folder with one caption `.txt` per image, trigger word `sml_saul`. Captions: short identity + framing + costume + background + light, **no face details** (template `training/saul-chosen/captions.txt`).
7. Test sheet with the trained model: `python tools/look.py <shots.txt> <outname> --lora <saul file>.safetensors` (Look v1: Z-Image Turbo bf16, 12 steps, strength 0.7, realism block, positive wording only, film finish). Show Cody.
8. Then the same process for Samuel (redo in Look v1), Jonathan, David, Kish, servant.

## Things learned (don't repeat mistakes)
- **Positive wording only** in local prompts: Z-Image runs at cfg 1, so "no tiled roofs" ADDS tiles.
- Multi-panel lineups make the model re-guess the face per panel (jaw drift). One portrait per image.
- Edits of an image keep its flaws (Jonathan's arms); for a body/shape change, generate fresh with the good image as the guide.
- Codex keeps getting heights wrong in two-person images (Jonathan too short beside Saul); fix heights later in shot composition, not by repeated Codex runs.
- ComfyUI: `C:\Users\baerc\ComfyUI\ComfyUI_windows_portable\` (start with `python_embeded\python.exe -s ComfyUI\main.py --windows-standalone-build --disable-auto-launch`). It may still be running from this session.

## Open questions for Cody
- Lock Saul's aging (one portrait per age) - not yet built.
- David's training reference `concept-art/ep01/david-ref-v1.png` - approval pending.
- Look v1 (`training/look-v1b-proposal.jpg`) - not approved; Saul's row there has no face model, so judge the look only.
- A first real-scene test (Blender Gibeah doorway camera, repainted as a real house, with Saul) - proposed, not started. Sets beyond grey-box have no owner yet.
