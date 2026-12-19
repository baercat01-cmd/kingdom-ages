# Ep 1 rehearsal, reading copy 6 (2026-12-19)

Synthetic guide voices (Kokoro, CPU) for the approved spoken cold open and the hearing with the V6 blocking. Voices are for timing only. Open `player.html`.

| Part | This read | 10% faster | V5 rehearsal |
|---|---|---|---|
| Before Israel had a king (cold open, narration) | 5:04 | 4:38 | not in V5 |
| The hearing (V6 blocking) | 4:09 | 4:00 | 2:36 |
| **Both** | **9:13** | **8:38** | |

- The hearing grew by about 1:30. That time is the V6 blocking: the action paragraphs play as silent picture time, 1.5 s each unless the line says "About N seconds". The dialogue itself is unchanged in length. Trimming action paragraphs, or overlapping them with lines, brings it back toward V5.
- Made with `tools/tableread/tableread.py` from lines 9–268 of `script.md`. The cue sheet's "Script line" numbers count from that extract: add 7 to find the line in `script.md`.
- Tool changes for this read: the parser now reads a `**NARRATOR • DIRECTION**` block (paragraphs with `>` picture notes between them); LANDOWNER and ABIJAH have their own voices (before, both fell back to Joel's). The Ep 1 Draft 7 and Ep 2 scripts parse exactly as before.
