# S1 Ep 2: shot list summary

Shot list: `ep02-shots.csv` (UTF-8, one row per shot; the same columns as Ep 1, including `lip_sync`). Built 2026-12-18 from `ep02-script.md` **draft 6** (commit 34b07bf), `ep02-continuity.md` ("Draft 5" and the scene logs), the shared master calendar (`ep01-continuity.md` "Draft 7"), the cast files and the Blender sets. Status: **draft for Cody's review**.

**Scope:** Ep 2 as written, from the anointing to the summons. **There are no Mizpah shots.** The Mizpah material is in `ep03-script.md`, and its shot list waits for Cody to decide between keeping Ep 3 separate and folding Mizpah back into Ep 2.

- **Rows:** 205 shots. There is no UNCUT alternate: Ep 2 has no violent beat.
- **Runtime in the plan: 16:14.** Draft 6 sets no runtime target, so the table read sets the timing. Each spoken shot is at least as long as its line, at about 150 wpm plus the script's pauses.
- **`lip_sync`:** `Y (NAME)` on **74 shots** (about 5.8 minutes of shot time). These are not lip-synced:
  - GOD and the narrator (V.O.);
  - Samuel's blessing at the altar, which is seen but out of earshot;
  - the roof talk after the pull-back, which goes out of earshot;
  - the prophets' voices, which are lost under the instruments;
  - Saul prophesying: his voice is in the mix but the words are unintelligible, so his mouth movement needs to be loose, not word-synced.
- **Place and time cards:** 11 shots carry the card text in `notes`. The Rachel flash is marked `MEMORY GRADE`.

## Shots per act

| Act | Shots | Plan |
|---|---|---|
| Cold open: the anointing, the oil in his eye | 9 | 0:39 |
| Act 1: The Guest (Day B road, the donkeys home, Day C to the feast) | 61 | 4:42 |
| Act 2: Another Man (the roof, the signs, the high place above Gibeah) | 86 | 6:37 |
| Act 3: Home (the uncle, the homecoming, Ahinoam's roof, the summons) | 42 | 2:13 |
| What's Real | 7 | 2:03 |
| **Total** | **205** | **16:14** |

## Sources and GPU

- **Sources:** 197 still→i2v; 6 title cards; 2 maps.
  - There are no Blender→VACE moves. The hero-set cameras are listed as framing references for the stills: R7, R8 and R10 reversed, and G2, G6 and G8.
  - The 1 SAMUEL 10:9, 10:12 and 10:16 cards sit over picture shots, noted in `notes`.
- **V-safe:** 137 shots are marked V-safe.
- **Short candidates:** 62 shots, covering the script's five shorts:
  - the oil in his eye;
  - the donkeys come home;
  - asking Samuel for directions to Samuel;
  - "Is Saul also among the prophets?";
  - "There were two."
- **Stills:** 197 shots × 4 candidates × about 8 s is about **1.75 hours**.
- **Video:** **244 clip windows** of 5 s. The time per clip is not benchmarked yet.
- **Lip-sync:** 74 shots.
- **Upscale:** about 14 minutes of footage.

## Shots that must match Ep 1 (reuse Ep 1's saved recipes)

| Ep 2 | Matches Ep 1 | Note |
|---|---|---|
| 02-010–011 | The Day 2 road outside Ramah | **The same still, seed, framing, midday light and costume** (mantle W1–W2, not travelling clothes). Ep 2 continues the exact shot, then plays 9:16 |
| 02-014 | Night 2 at Gibeah: Ahinoam hears the footsteps | Then the new part: the she-asses come home, grey one first. Kish is without his mantle, and counts them |
| 02-026–031 | The Day 3 dawn gate | Ep 1's set-ups reversed, seen from behind the Ephraim elder; Ep 1's audio for "And the king?"; the fork shot matched |
| 02-041–058 | The Day 3 midday gate (Ep 1's ending) | Seen from Samuel's side: the two sidesteps and the wall-mender. **Samuel W1, washed and oiled, as Ep 1** |
| 02-072, 02-183 | Samuel's roof and Ahinoam's roof | Two roofs framed to match: the camera pulls away on Samuel's and stays close on Ahinoam's |
| 02-076–077 | Ep 1's Night A, Saul's feet past his mantle | Rhymed by his heels off the mat; Samuel puts a cloth under them |
| 02-172 | Ep 1's farewell | Reversed: Saul takes the jar, and Jonathan takes the bag |

## What we don't have yet

### Faces with no face model

| Who | Shots | Note |
|---|---|---|
| Ahinoam (visibly pregnant) | 15 | Speaks on Night B, at the homecoming and on the roof |
| Saul's uncle | 5 | He has a cast file and prompt block, but no face model |
| The cook | 4 | Also recurs at the feast |
| The men at the tomb, the man with the bread | 3 each | |
| The neighbour, the old man, townsmen 1 and 2, the soldier, the messenger, the displaced guest | 1–2 each | Speaking extras: one fixed reference each |
| The Ephraim elder | 2 | The reference from Ep 1 |
| Merab | 1 | |
| Silent recurring extras | | The wall-mender, the shepherd boy, the household boy, the prophet band (costume/crowd-prophet), the three Bethel worshippers. Animals: the grey she-ass and three brown-grey she-asses with dark shoulder crosses, and the three kids |

### Sets and places not built

| Place | Shots | Note |
|---|---|---|
| The feast hall at the high place (`kit/sanctuary`) | 18 | The Ramah Blender set has the high place but not the hall |
| Gibeah's street, its high place and the Philistine post (`place/gibeath-elohim` = Gibeah) | 18 | Built so it reads as the top of Gibeah's own hill |
| The oak of Tabor | 9 | |
| Rachel's tomb (`prop/rachel-pillar`) on the plateau road | 15 | Terrain plus one standing stone: no dome, no building |
| The roof of Saul's house at Gibeah | 10 | The Gibeah set has the house but no roof dressing |
| The fold below Ramah, the fork, the terrace wall | | Terrain |

### Blender cameras to add
- **R13c:** Samuel's view into the town gate. This is the reverse of Ep 1's R13 and R13b.
- **R8 reversed:** from behind the Ephraim elder.
- **G2 reversed at night:** the gate as the donkeys come in.
- **A roof two-shot** on the R7 roof, matched on the Gibeah roof.

## Rules applied
- **Trigger words** go only on the five face models. No scars, buckles, trousers or tiled roofs in any prompt (checked by script).
- **Saul's oil** follows the continuity log: O1 (wet) in the morning of Day D, and O2 (dull, with dust in it) from the oak onward. That is what Ahinoam sees. On Night D he is washed, but the crown of his head is still darker.
- **Ahinoam** is pregnant in every shot.
- **God is never seen** (9:16 and 9:17 are voice-over on Samuel's still face).
- **The Spirit at Gibeah:** no gust, no glow, no light effects. It is shown only in Saul's performance, on a locked-off camera.
- **The kinnor** is a small lyre, never a triangular harp.
- **Golden hour** is used only for the anointing.
- **The bag:** packed by Ahinoam in Ep 1, then carried by Saul, searched by the soldier, caught by the servant, and opened by Jonathan. In the last shot she takes it down from its peg.
