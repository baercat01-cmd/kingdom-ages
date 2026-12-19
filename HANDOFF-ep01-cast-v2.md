# Episode 1 · Cast review and session index

Start with the [shot book](seasons/season-1/ep01-shot-book-v1.html) and [production order](seasons/season-1/ep01-production-order-v1.md). These are snapshots of draft 7. Check the source CSV for later revisions.

## Sessions

- Cast stays here. The three other Codex sessions own sets and blocking, extras and daily life, and edit and sound. See their new files for subsequent revisions.
- Sets started with [v6](blender/sets/beersheba_hearing_v6.blend), which supersedes the early study in the [opening notes](HANDOFF-ep01-sets-v1.md). It contains 15 markers over 1,368 frames. Closest horizontal distance between standing marks was 0.557 m. That check does not validate limbs, seated actors, props or sightlines.
- The next petitioner moves around the witness after the verdict. The caregiver and child stay beside the west dwelling. The pack animal and handler are beyond the hearing area, outside the initial frames. These are proposals. Every action and prop needs an owner, location and reason to appear. Keep the pouch handoff clear.
- [Beersheba actors](concept-art/ep01/beersheba-cast-v2.png) are concept portraits. Keep Joel’s small subtle mole and the farmer’s discreet shoulder mend. The [repair study](concept-art/ep01/beersheba-casting-v1/shots/farmer-repair-study-v1.png) shows the intended scale. Match the farmer again as southern elder. The rich man’s attendant and Saul’s travelling servant are separate roles.

## Training review

The December rental is closed. All three jobs finished at 1,500 steps. Each job under ~/KingsData/trained has six verified checkpoints, 18 samples, its config and final optimizer. Preserve all versions. See the [reusable recipe](training/cloud-cast-v1.md). Do not start a new rental without authorization.

| Actor | Local test | Decision |
| --- | --- | --- |
| Saul | saul_chosen_L24_v1 at 1,000 | [Selected sheet](training/saul-chosen/L-v1/review-24-v1/saul-L24-1000-scenes-v2-review.png). 15/16 initially, all 16 after retrying 11 at strength 0.85. Check trim and lamp before scene use. |
| Samuel | samuel_old_v8_20_v1 at 1,250 | [Test](training/samuel-old/v8-daylight-v1/samuel-v8-1250-scenes-v1-16.png). 14/16 initially. Retry 14 passed, 11 remains unresolved. Specify tied long grey hair and full beard on every shot. |
| Jonathan | jonathan_youth_v7_24_v1 at 1,000 | [Original test](training/jonathan-youth/v7-daylight-v1/jonathan-v7-1000-scenes-v1-16.png). 13/16 against v7. Hold for visual drift. The rows in all-steps-sheet are training checkpoints, all for age 18. |

Jonathan’s current direction is [A with loose waves](training/jonathan-youth/v7-daylight-v1/Jonathan-A-loose-v1.png), faint moustache and sparse chin growth. No bun. Watch for overly uniform lift at the temples. The dataset used tied hair, so verify hairstyle separately. Keep the original lighting test manifests in KingsData/look. The current review prompt uses loose hair. Defer older stages. Check against the chosen portrait, then compare expressions and profiles directly before approval. A similarity score alone cannot certify the face.
