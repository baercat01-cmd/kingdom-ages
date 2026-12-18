# Acting test 01: results (2026-12-18)

Render: `C:\Users\baerc\KingsData\renders\acting-test-01\acting-test-01.mp4`: 33.6 s, 1280×720, 6 shots, H.264/AAC. Raw clips, stills and frame sheets are in the same folder (outside OneDrive; not committed).
Plan: `plan.md`. Codex reviewed the scripts after the run; its fixes are applied (setup now fails loudly, a two-venv voice flow with a `pick` step, integer chunk math, the edit takes the newest render). **`pod_setup.sh` is not yet tested on a fresh pod.** Scripts: `pod_setup.sh` (saved setup), `voices.py`, `audio_check.py`, `comfy_run.py`, `build_audio.py`, `edit.sh`.

## What was made

| # | Shot | Still | Driving audio | S2V time (RTX 5090, 720p, 4 steps) |
|---|---|---|---|---|
| 1 | Wide, "Here, then." | Klein edit (v8 + Ephraim), mirrored for screen direction | 4.8 s, 1 chunk | 128 s |
| 2 | OTS on the Ephraim elder, the demand | Klein edit (v8 + Ephraim) | 9.6 s, 2 chunks | 264 s |
| 3 | CU Samuel listening, silent | Klein edit (v8) | 4.8 s silence, 1 chunk | 125 s |
| 4 | CU Samuel, "My sons." | same still | 4.8 s, 1 chunk | 138 s (incl. first model load) |
| 5 | MCU Southern elder; Samuel's "Where are they?" off screen | Z-Image Turbo | 9.6 s, 2 chunks (elder's lines only) | 264 s |
| 6 | CU Samuel, "Stay tonight." | same still as 3 and 4 | 4.8 s, 1 chunk | 126 s |

S2V total: 1,045 s (17.4 min) of GPU time for 33.6 s of cut scene, which is **about 130 s per 4.8 s chunk** (~27 s of GPU per second of footage). Stills: 2–4 s each (about 25 generated, 5 used). Voices: VoiceDesign about 1 min for 6 candidates; Chatterbox 209 s for 24 takes (8 lines × 3).

## Voices

- Designed with **Qwen3-TTS VoiceDesign** (Apache-2.0) from text briefs (in `voices.py`); 2 candidates each; refs in `voices/ref_*.wav` (Samuel 10.5 s, Ephraim 8.2 s, Southern 10.6 s).
  - Samuel c0: median pitch 81 Hz, 2.0 words/s (slowest, deepest of the six). Ephraim c0: 115 Hz, controlled. Southern c0: 94 Hz, low and plain.
- Performed with **Chatterbox** 0.1.7 (MIT), exaggeration and cfg per line (in `voices.py`), 3 takes per line (`voices/takes/`).
- **Takes were picked without listening** (the pod has no speakers): by Whisper transcript (right words), pace and pitch spread. Picks: s1 t1, e1 t0, s2 t0, f1 t0, s3 t1, f2 t0, f3 t1, s4 t2. Rejected, for example: s4 t1 says "Stay the night"; s3 t0 has a pitch glitch; s2 t2 is unvoiced. **Cody should re-pick by ear.**

## Honest assessment (from frame sheets: Claude can't watch the clip in real time)

**Works**
- Faces hold steady within each shot: no melting or identity drift across 77-frame chunks or the chunk join.
- The OTS (2) and Southern elder (5) shots read as real film frames: photographic skin, cloth, depth, crowd.
- Small natural motion: head turns, blinks, a breath, one hand rising in shot 2. Shot 5's off-screen trick works: his mouth stays shut while Samuel's question plays.
- Voice timbre and pace fit (old, slow Samuel; formal Ephraim; plain farmer). Words are correct in every picked take.

**Doesn't (yet)**
- **Bodies are under-acted.** It plays as "living portraits": shoulders and hands barely move, with no shifts of weight and no step forward (the script's "steps forward" doesn't happen). Prompting asks for it; the 4-step lightning LoRA damps motion. Next: try 20 steps / cfg 6 without the LoRA on one shot (about 5× the time), and Wan I2V for movement-heavy beats.
- **Lip sync not verified by eye.** Mouths open and close in the speech windows, but real-time sync, mouth shapes on vowels and teeth need Cody's viewing.
- **Samuel's face drifts from v8 in the edit stills:** thinner, whiter beard, less weathered, eyes less deep-set. His identity holds within the clips, but the face is a cousin of v8, not v8. His face LoRA (training now) is the fix: generate his stills with Z-Image + LoRA instead of Klein edit.
- **The wide (1) is weak:** two grey-haired men (Klein copied Samuel's look onto another figure), a line-up crowd, little motion, and the face is too small for lip sync. Wides should be I2V with no dialogue, or carry the line off screen.
- **Set errors that slipped through:** a tiled roof at the left edge of the Samuel close-ups (breaks the rule), the Ephraim elder's mantle bands read like braces, and the Samuel close-ups are over-exposed and washed out by S2V. Needs a per-still checklist pass and a grade.
- **Voice emotion is narrow.** Chatterbox exaggeration gives intensity, not specific feeling: "My sons." is slow and low, but not audibly hurt. No accent control beyond the reference; English pronunciation is clean but neutral.
- **Sound is thin:** brown-noise air plus three CC0 bulbul calls (Wikimedia Commons, `Pycnonotus_sinensis_call.ogg`, CC0). No footsteps, cloth or crowd murmur. Hard cuts only, no J/L cuts, no grade.

## Cost

- Pod (RTX 5090 community, $0.69/hr) ran 19:20–20:27 UTC, about 1.1 h. Balance **$20.00 → $19.24 (about $0.76)**. Of that, about $0.20 was actual S2V rendering; the rest was setup (image pull, ~50 GB of downloads, voice-tool installs). `pod_setup.sh` now does the setup in parallel, and the volume keeps everything.
- **Stopped pod volume: $0.033/hr (about $24/month)** for the 120 GB volume. Terminate it, or move it to a smaller network volume, if the next test isn't soon.
- **Per 25-minute episode (projection):** S2V at ~27 GPU-s per second of footage. If about 15 min of the episode is lip-sync dialogue, that's about 900 s of footage, 187 chunks and 6.8 GPU-h per take: about **$4.70 for one pass, about $9–12 with 2–2.5 takes on average** to pick from. Add about $1 for stills and voices on the pod (or $0 on the laptop) and about $1–2 for I2V movement shots. **Total about $10–15 per episode in GPU rent at this quality.** Without the lightning LoRA (20 steps), multiply S2V by about 5×: $50–60.

## What to change next

1. **Samuel's stills from his LoRA** (Z-Image + `training/samuel-old`), not Klein edit, to fix the face drift. Same idea for recurring elders.
2. **A motion test:** the same shot 2 at 20 steps without the lightning LoRA, plus InfiniteTalk (comparison, not yet downloaded), to see whether bodies come alive.
3. **Voices: Cody picks takes by ear;** try Chatterbox exaggeration 0.8–1.0 on the emotional lines, and record a 10 s human guide read of one line to see whether a real performance reference beats the designed voices.
4. **Stills checklist before S2V:** no tiles, one Samuel, 180° line, exposure; then a light film grade in the edit.
5. **Wides without lip sync.**
6. **Run voices, stills and the edit locally** once training is done; rent the GPU only for S2V batches.

## Licences (commercial use)

| Model | Licence | Commercial |
|---|---|---|
| Wan 2.2 S2V 14B, Wan 2.1 VAE, lightx2v LoRA (Comfy-Org repackage) | Apache-2.0 | yes |
| umt5-xxl text encoder | Apache-2.0 | yes |
| wav2vec2-large English (Comfy-Org repackage) | Apache-2.0 | yes |
| Z-Image Turbo | Apache-2.0 | yes |
| FLUX.2 klein **4B** (used) | Apache-2.0 | yes. **The 9B is FLUX non-commercial: not used.** |
| Qwen3-TTS 12Hz 1.7B VoiceDesign | Apache-2.0 | yes |
| Chatterbox 0.1.7 (Resemble AI) | MIT | yes. Outputs carry Resemble's Perth watermark (inaudible). |
| Bulbul call (Wikimedia Commons) | CC0 | yes |
| F5-TTS, OmniVoice | non-commercial | **avoided** |
