# kish-elder: face-model training set

- **Candidates:** `contact-sheet-candidates-v1.jpg`, all 20 Codex images as screened and approved (`face-match.csv`; scores on that sheet were printed at full size and differ slightly from the 480 px screening run).
- **Selected for training:** `contact-sheet-selected-v1.jpg`, the 19 images in `ai-toolkit/datasets/kish-elder`, labelled with the identity-run scores from `face-match.csv` (character-pipeline.md steps 5–6).
- **Excluded:** 16-night-lamp: a modern-looking candle cup, not an open clay saucer lamp (Cody approved the drop).
- **For the next regeneration or finish (visual review B, Q-703):** 06 and 15: small hard highlights on scalp, brow and nose against dry skin, worst in dusty 15. Reduce the specular peaks locally; keep pores, age spots and flyaway hair; no blur or added grain (show-look §9.8, portrait-realism-v1). The current model was trained on the images as they are; the selection is not changed mid-run.
- `face-match.csv`'s last line (03, 0.411 FAIL) is from a separate run, not the identity screen.
