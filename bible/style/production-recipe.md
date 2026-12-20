# Production recipe (how every scene is made)

This is filled in by the slice (`seasons/season-1/ep01-slice-v1.md`). Every scene after the slice follows this file and nothing else. If a scene needs something that isn't here, add it here first, with the reason, and then make the scene. Rules: `CLAUDE.md`, "How we build".

Each step records the tool and model, the exact settings, what failed and why, the time and cost per shot, and how it was checked.

## 1. Voices
*(not yet proven)*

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
*(not yet proven)*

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
