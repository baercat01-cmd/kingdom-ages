# Acting test 01: Samuel's courtyard (Ep 1 draft 7)

**Question:** can open models give us a scene that plays like actors on film: natural voices, lip-synced faces, natural bodies?
**Scene:** `seasons/season-1/ep01-script.md`, EXT. RAMAH – SAMUEL'S COURTYARD – MORNING (DAY 1), 1 Sam 8:4–6. Lines exactly as in draft 7.
**Target:** about 35 s, 6 shots, 720p, morning light from the east onto the house front (`bible/sets/ramah-samuel-house.md` §3, §7).

## Cast for the test

| Role | Look | Voice brief |
|---|---|---|
| SAMUEL | `concept-art/ep01/samuel-ref-v8.png`: long, combed grey hair tied at the nape, no dreadlocks; full grey-white beard; cream wool mantle with a red band; long lean face, deep-set dark eyes (`bible/cast/samuel.md` §3). No scar wording in prompts. | Old (the brief says about 75; the bible makes him 61 in Ep 1 but `stage/samuel-old` reads older: flagged, not changed), worn, steady, slight rasp, dry and quiet but carries; few words, pauses before a verdict; a light accent that is not modern American. |
| EPHRAIM ELDER | No cast file. **Designed here [DRAMA]:** about 60, careful and formal; trimmed grey-black beard, short greying hair under a plain cream head cloth; olive-brown skin; a good undyed wool mantle with a few narrow dyed bands (madder red, indigo) (script line 84; `bible/peoples/tribes-of-israel.md` §3: a little more dyed cloth). | Measured, formal, a man who expects to answer for the group; mid-low, a little tight with what he is carrying up the hill. |
| SOUTHERN ELDER (the farmer from Beersheba) | No cast file. **Designed here [DRAMA]:** about 50, sunburnt, deep sun lines, short black-grey beard, a patched brown wool mantle, a field worker's hands (script lines 41, 88). | Plain, steady, tired; a farmer's voice, rougher and lower in class than the Ephraim elder. |

Rules for every still: mud-plastered walls, flat roofs, beaten-earth yard; no buckles, no trousers, no tiled roofs; no scars in prompts; show-look §1 (no glossy HDR, no orange-and-teal, "35mm film still, fine natural grain").

## Shots

| # | Shot | Lens | Who speaks | Line (draft 7) | Method | Est. |
|---|---|---|---|---|---|---|
| 1 | **WIDE.** Samuel on his threshold step, the mud-plastered house front behind him, elders filling the yard with their backs partly to camera; the Ephraim elder nearest him. | 35 mm | Samuel | "Here, then." | S2V (image + line) | 3 s |
| 2 | **OVER-THE-SHOULDER** on the Ephraim elder: Samuel's shoulder and grey hair soft in the near foreground, frame left; the elder faces camera. | 50 mm | Ephraim elder | "Look, you have grown old, and your sons have not walked in your ways. Now appoint a king for us to judge us, like all the nations." | S2V | 10–11 s |
| 3 | **CLOSE-UP, Samuel, the listener.** His face takes it in: "the thing displeased Samuel" (8:6). Silent. | 85 mm | none | (4 seconds) | Wan 2.2 I2V, or S2V on room tone for breathing | 4 s |
| 4 | **CLOSE-UP, Samuel.** Same set-up, a beat later. | 85 mm | Samuel | "My sons." *(slowly)* | S2V | 3 s |
| 5 | **MEDIUM CLOSE-UP, the Southern elder**, stepping forward into the sun, elders soft behind him. Samuel's question comes from off screen in the gap. | 50 mm | Southern elder (+ Samuel O.S.) | "They would not hear my witnesses." / SAMUEL (O.S.): "Where are they?" / "At home." *(a beat)* "I could not ask them to walk again." | S2V driven by the elder's track only (silence under Samuel's O.S. line, so his lips stay shut while he listens); Samuel's line mixed in the edit | 9 s |
| 6 | **CLOSE-UP, Samuel**, quieter, the remedy already spent. | 85 mm | Samuel | "Stay tonight." *(quiet)* | S2V | 3 s |

Total about 33–35 s plus handles. Cut on the 180° line: Samuel screen right looking left, elders screen left looking right, kept in every shot.

## Pipeline

1. **Voices.** Qwen3-TTS VoiceDesign (Apache-2.0) designs each voice from the brief → a 10 s reference clip per character (`voices/`). Chatterbox (MIT) performs each line from that reference, exaggeration and CFG set per line from the parentheticals; 2–3 takes per line, best one picked by ear-proxy (duration, pacing, no artefacts) and noted.
2. **Stills.** Z-Image Turbo for the set and the elders, FLUX.2 klein edit with `samuel-ref-v8.png` as the face reference for every Samuel shot. On the pod (the laptop GPU is training Samuel's LoRA).
3. **Acting.** Wan 2.2 S2V 14B (official ComfyUI template files, fp8) per speaking shot; Wan 2.2 I2V for shot 3 if S2V on silence goes dead. Time per clip noted.
4. **Edit.** ffmpeg: cut, 2–4 frame audio overlaps, room tone and courtyard ambience under everything, 1280×720 H.264. Output to `C:\Users\baerc\KingsData\renders\acting-test-01\` (not OneDrive).

## Licences (commercial use)

Checked at download; see `notes.md`.
