> SUPERSEDED by `training/saul-servant-v2/` and `saul_servant_v2` (2026-12-20, E01-53: the servant is about 28, not 17). Do not train or build from this set.

# saul-servant: face-model training set

- **Candidates:** `contact-sheet-candidates-v1.jpg`, all 20 Codex images as screened and approved (`face-match.csv`; scores on that sheet were printed at full size and differ slightly from the 480 px screening run).
- **Selected for training:** `contact-sheet-selected-v1.jpg`, the 19 images in `ai-toolkit/datasets/saul-servant`, labelled with the identity-run scores from `face-match.csv` (character-pipeline.md steps 5–6).
- **Excluded:** 13-medium-speaking: six fingers on the open hand (moved to `_excluded/saul-servant`).
- **For the next regeneration or finish (visual review B, Q-703):** 15: the brow ridge and nose read sweaty, not dusty (keep W3 travel dirt distinct from the wet study). Reduce the specular peaks locally; keep pores, age spots and flyaway hair; no blur or added grain (show-look §9.8, portrait-realism-v1). The current model is being trained on the images as they are; the selection is not changed mid-run.

