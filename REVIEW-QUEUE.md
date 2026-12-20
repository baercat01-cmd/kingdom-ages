# Waiting for Cody

The one list of things that need Cody's eye. Everything else keeps moving on research-based decisions, logged in `seasons/season-1/ep01-review-v6/DECISIONS.md`. Newest at the bottom. Strike items through when done.

| Added | Item | Where | Why it needs you |
|---|---|---|---|
| ~~2026-12-19~~ | ~~Abiah or Abijah (C1)~~ **Done 2026-12-19: "Abiah"** (see `ep01-bible-fixes-v1.md` §5) | `seasons/season-1/ep01-review-v6/REVISIONS-claude-v1.md` §5 | Your 12-18 decision says Abiah; reading copy 6 says Abijah. Reading copy 7 uses Abiah until you say otherwise. |
| ~~2026-12-19~~ | ~~Translation rule (C2, E01-29)~~ **Done 2026-12-19: KJV cards, own rendering in the voice** (`show-look` §8.4) | same file, §5 | Changing the charter is your call. Recommendation: allow our own close rendering in voiced lines, with KJV only on screen. |
| 2026-12-19 | Saul's face-model training set (19 images). **Look v2 approved 2026-12-19**: the set is re-finished sharp and matte in `KingsData\codex\saul-chosen\finished-v2\`; train on those, not the grainy v1 copies | `training/saul-chosen/contact-sheet.jpg` | Training starts only on your approval (pipeline step 6). Shots 01–04 have tighter curls than the locked picture (Codex's first batch); 05–20 match it better. Drop 01–04, or keep them. **Done 2026-12-19: dropped (Cody: the looser waves); 15 images, queued after the servant.** |
| 2026-12-19 | Q-105 Ep 2 reference: Ahinoam (pregnant, `costume/ahinoam-household`) | `concept-art/ep02/ahinoam-wife-ref-v1.png` · `concept-art/ep02/faces-contact-sheet.jpg` | Face reference for her face model (pipeline step 2). White streak at her left temple, brows nearly meeting, about seven months pregnant. Clear of every lead (max 0.39, Jonathan). Training waits for your approval. |
| 2026-12-19 | Q-105 Ep 2 reference: Saul's uncle (Ner) | `concept-art/ep02/saul-uncle-ref-v1.png` · `concept-art/ep02/faces-contact-sheet.jpg` | Bald, hooded eyes, long grey beard, leather belt. The missing upper-left canine was added afterwards by Codex as a small pixel retouch (a dark gap), so check it at full size. 0.435 against Kish (his brother), under the line. Training waits for your approval. |
| 2026-12-19 | Q-105 Ep 2 reference: Nahash **v2** (scar comes later as an overlay) | `concept-art/ep02/nahash-ref-v2.png` (v1 kept beside it) | Redone so he no longer reads as Saul: **0.275 against Saul** (v1 was 0.463), max 0.362 against any lead (Kish). Heavier, pear-shaped face, mostly grey beard, small close-set eyes. The far-off town was swapped by a Codex edit for a low mud-brick town with no battlements. 0.51 against the cook, who never shares a scene with him. Training set and GPU training follow (Cody's go, 2026-12-19). |
| 2026-12-19 | Q-105 Ep 2 reference: The cook (Sc 03, 07) | `concept-art/ep02/extra-cook-ref-v1.png` · `concept-art/ep02/faces-contact-sheet.jpg` | Fixed extra face. Clear of the leads (max 0.34). Scores 0.52 against the bread man, but they never share a scene. Training waits for your approval. |
| 2026-12-19 | Q-105 Ep 2 reference: Man at the tomb, the speaker (Sc 17) | `concept-art/ep02/extra-tomb-man-1-ref-v1.png` · `concept-art/ep02/faces-contact-sheet.jpg` | Fixed extra face. Clear (max 0.435, Kish). Training waits for your approval. |
| 2026-12-19 | Q-105 Ep 2 reference: Second man at the tomb (Sc 17) | `concept-art/ep02/extra-tomb-man-2-ref-v1.png` · `concept-art/ep02/faces-contact-sheet.jpg` | Fixed extra face. Clear (max 0.25). Training waits for your approval. |
| 2026-12-19 | Q-105 Ep 2 reference: Man with the bread (Sc 19, oak road) | `concept-art/ep02/extra-bread-man-ref-v1.png` · `concept-art/ep02/faces-contact-sheet.jpg` | Fixed extra face. Clear (max 0.405, Kish). Training waits for your approval. |
| 2026-12-19 | Q-105 Ep 2 reference: Man at the wall (10:27) | `concept-art/ep02/extra-wall-man-ref-v1.png` · `concept-art/ep02/faces-contact-sheet.jpg` | Fixed extra face. Clear (max 0.36). Training waits for your approval. |

## In progress (no action needed yet)

- Kish and servant face-model training sets: screened 2026-12-19, every face passes (`training/kish-elder/face-match.csv`, `training/saul-servant/face-match.csv`); Kish is training now.
- Gibeah test shots 029–040: waiting for the laptop cleanup to free disk space.
- Candidate looks for the new and uncast characters: queued after the cast entries are written.
