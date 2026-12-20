# Light studies of the new Ep 1 sets (2026-12-19)

34 frames, 960 × 540, made by `blender/sets/_light_studies.py` from each set's `.blend`. **Cycles on the CPU** (6 threads, 32 samples, denoised): the GPU was at 100 % with ComfyUI and 7.6 of 8.1 GB in use, so Eevee was refused by the script's GPU check (one GPU job at a time). Flat palette colours, real light only: the set's own sun, a moon, a predawn sky or one oil flame. They test light, shadow and sight lines, not looks; the look comes from the AI pass.

| Set | Frames | Light | What it shows |
|---|---|---|---|
| Farmer's village | V1–V10 (all but V8 by day) | V1 predawn; V5/V6 sunrise sun at 80° / 4°; V8 moon in the south-west | The girl's path from the gate in shadowless blue; the village above the well; the night walk past the well, chalk path pale in moonlight |
| Aphek camp | A1, A3 (frames 1 and 360), A4 (frame 400), A7, A9 | Late afternoon from the west (280° / 20°) | Wounded carried up the slope with the plain behind (A1 camera moved: see below); the Ark coming in; the battle 1.2 km out with Aphek beyond |
| Shiloh by the gate | S1, S3 | Late afternoon (255° / 18°) | Eli from behind facing the road; his face lit from his right, the old wall behind |
| Mizpah and the stone | M3, M4, M8, D1 (frames 1 and 96), M9, D2 | M3 overcast; D1/M9 predawn | Samuel and the Philistine line in one frame under a flat grey sky; the stone on the empty ridge road before sunrise |
| Dagon at Ashdod | T1, T2, T4, T5, T6, T7 | Early sun 82° / 10° down the axis | **The shaft from the doors lands on the fallen statue**, the servants' shadows thrown down the hall; the head and palms on the threshold against the bright doorway |
| Shiloh sanctuary | SH1, SH2 | One 6 W oil flame, sky almost black | The flame on the seven-spout bowl; the light dies within 3–4 m, the boy just readable |
| King's kitchen | K1 (frame 96) | Mid-morning 160° / 45° through the high openings | Her face between two backs at the end of the track. **The shafts don't read without haze**: the AI pass must ask for "dust and smoke in the light shafts" |

## Changes the studies forced

- **Aphek A1 (01-043):** inside the baggage ring the baggage fills the frame, and from eye level the convex top of the slope hides the men coming up. The camera now stands just outside the ring, 4 m up on a rock at the brow (`aphek_israelite_camp.py`, set file §7).
- **Village V1 (O1):** lit as predawn, matching the set file (the sun breaks as she reaches the well).

## Added later the same day

Cameras for six shots that had none (01-051, 01-060, 01-061, 01-063, 01-080, 01-165); the full shot-to-camera table is `blender/sets/ep01-new-sets-cameras.md`. The GPU was still at 100 % (ComfyUI), so these are CPU Cycles too.

## Follow moves and the cold open

The follow moves for 01-045/046 (the Ark's entry) and 01-163 (Samuel's walk) are keyed; frames are named `_f0001` etc. Village cameras V2–V10 added, including O1b: **the sunrise shaft through the east door lands on the barley jar** only after the jar was moved out of the broad room (the partition blocks it there; ray-checked).

## Full pass

All 34 frames re-rendered in one pass on 2026-12-19, CPU Cycles, 192 s in all, no errors. The GPU was at 100 % (training queued by the parent session), so no Eevee.

## Not done

- Eevee versions: **queued by the parent session, which owns the GPU queue** (no watcher of ours runs). Command, from the repo root: `for s in farmer_village_well aphek_israelite_camp shiloh_by_the_gate mizpah_and_the_stone ashdod_dagon_temple shiloh_sanctuary_night royal_kitchen_illustration; do "C:/Users/baerc/Blender/blender-5.3.1-windows-x64/blender.exe" -b blender/sets/$s.blend --python blender/sets/_light_studies.py -- eevee; done` (34 frames at 960 × 540 to `blender/previews/light_eevee/`, a few minutes in all; it refuses or stops itself if the GPU is busy).
- No haze or volumetrics, no textures, no final lighting.

## Episode 2 (branch `claude/ep02-sets`, 2026-12-19)

43 CPU Cycles frames for the five Ep 2 sets (GPU at 100 % with training): `mizpah_assembly_ep02_*` (11), `gibeah_hill_of_god_*` (9), `ramah_high_place_and_path_*` (9), `benjamin_road_stations_*` (9), `gilead_jabesh_hook_*` (5). New light modes in `_light_studies.py`: `day@AZ/EL` re-aims the sun per shot, `fires` is a night lit only by the visible `*flame` objects, and `+fires` adds them to any mode (the hall's hearth by day). What they show:

- Mizpah, 216: from Saul's seat in the nook, Samuel's fire is a single point of light up the dark hill; the rest is black. 201: the family fire lights four faces, Saul outside its reach.
- Gibeah, 183/192: from behind the pair the lamp is only a glow between them against the dark village; 192 is the lamp and her hand in its light (camera moved off the parapet after the first pass rendered black).
- Ramah, 001/008: the 4° sun comes straight up the path and throws long shadows uphill (no colour grade: the gold is the AI pass's job). The terrain has no eastern ridge, so the fork is not in shadow.
- Roads, 118: the oak's shade covers the servant at late morning (ray-checked in the build).
- Jabesh, 281: the slope opposite fills the frame; with the sun just up behind it the tents read dark against the lit grass. Ramah, 061: the hall lit by the door, the smoke hole and the hearth.

Eevee for Ep 2 (Q-204 in `WORK-QUEUE.md`), when the GPU is free: `for s in mizpah_assembly_ep02 gibeah_hill_of_god ramah_high_place_and_path benjamin_road_stations gilead_jabesh_hook; do "C:/Users/baerc/Blender/blender-5.3.1-windows-x64/blender.exe" -b blender/sets/$s.blend --python blender/sets/_light_studies.py -- eevee; done`

## Episode 3 (branch `claude/ep03-light`, 2026-12-19, Q-308)

29 CPU Cycles frames, one per scene and station, on the Q-307 coverage files (`gibeah_hill_of_god_ep03`, `gilead_jabesh_hook_ep03`, `ep03_new_sets_ep03`); named `<file>_<shot id>.jpg`. Sun angles come from the shot list's light column (E03-24).
- Jabesh by day (041, 186, 189, 194): day sun, Ep 2 night staging hidden; the gate road reads pale under the noon sun with short shadows.
- Nights (049, 056, 063, 069, 122, 163): moonlight only; 122 at the parapet is nearly black, so the still needs a moon key on the faces.
- Dusks (020, 120, 140, 148, 154): the warm rim is low and the figures go dark against the sky.
- Gilgal storm (278, 283): a flat grey sky only; the dark over Moab is left to the AI pass.

Eevee for Ep 3 (Q-309), when the GPU is free: `for s in gibeah_hill_of_god_ep03 gilead_jabesh_hook_ep03 ep03_new_sets_ep03; do "C:/Users/baerc/Blender/blender-5.3.1-windows-x64/blender.exe" -b blender/sets/$s.blend --python blender/sets/_light_studies.py -- eevee; done`

## Episodes 4–6 (branch `claude/ep04-light`, 2026-12-20, Q-408)

20 CPU Cycles frames of the hero cameras in `ep04_michmash_pass` (11) and `ep05_ep06_sets` (9), named `<file>_<camera>.jpg`; sun angles from the scripts' times of day.
- The pass: in morning sun Bozez's chalk face is bright and Seneh is in shade, as the set file says (P2).
- Night by the great stone (A2, A3): the fire lights the stone, the blood-dark ground and the faces round it; the altar sits at the edge of the light.
- **Haze** (`+haze`, new): a pale bright sky and a softer sun, for the smithy's sea haze (S1, S2) and the Beth-horon road (R1). A world volume was tried first and blacked out these kilometre-scale sets, so depth haze, which thickens with distance, is left to the AI pass.
- Weak: the dusk view toward Aijalon (A4) is a flat grey; the fall of the hills does not read in this light. The still needs a camera set higher, or the valley in the AI pass.

Eevee for these (when the GPU is free): `for s in ep04_michmash_pass ep05_ep06_sets; do "C:/Users/baerc/Blender/blender-5.3.1-windows-x64/blender.exe" -b blender/sets/$s.blend --python blender/sets/_light_studies.py -- eevee; done`
