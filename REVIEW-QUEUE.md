# Waiting for Cody

The one list of things that need Cody's eye. Everything else keeps moving on research-based decisions, logged in `seasons/season-1/ep01-review-v6/DECISIONS.md`. Newest at the bottom. Strike items through when done.

| Added | Item | Where | Why it needs you |
|---|---|---|---|
| 2026-12-19 | Abiah or Abijah (C1) | `seasons/season-1/ep01-review-v6/REVISIONS-claude-v1.md` §5 | Your 12-18 decision says Abiah; reading copy 6 says Abijah. Reading copy 7 uses Abiah until you say otherwise. |
| 2026-12-19 | Translation rule (C2, E01-29) | same file, §5 | Changing the charter is your call. Recommendation: allow our own close rendering in voiced lines, with KJV only on screen. |
| 2026-12-19 | ~~**Kish training set** (20 Codex images, scores 0.53–0.87)~~ **Approved by Cody; training started on 19 images (16 dropped)** | `training/kish-elder/contact-sheet-codex-v1.jpg` | Approve before face training. Proposed: drop 16 (a modern-looking candle cup, not an open clay saucer lamp). Hair runs fuller than “thinning” in 03, 07; keep unless you object. |
| 2026-12-19 | Set calls from the sets session (branch `claude/ep01-new-sets-d220c5`), each with a default already chosen: (1) Ashdod temple pillars side by side, not in line as at Tell Qasile, so the statue is visible from the doors; (2) the Ark at Ashdod showing gold through a torn covering, or fully covered; (3) Mizpah battle in late autumn, with the stone 1.2 km north toward Jeshanah; (4) Beersheba as scattered houses, or the Stratum VII ring; (5) the opening has no camels in the patriarch shots | `bible/sets/ashdod-dagon-temple.md`, `mizpah-and-the-stone.md`, `beersheba-open-place.md`, `seasons/season-1/opening-story-v1/eras-v1.md` on that branch | Each was decided from evidence, but the evidence is split. The defaults stand unless you object. |
| 2026-12-19 | Ish-bosheth's name: “Ish-bosheth” on screen, though his name was probably Eshbaal (1 Chr 8:33). A What's Real chip can explain it later. | `bible/cast/` on branch `claude/ep01-bible-fixes-f03ecd` | Naming convention. The default stands unless you object. |
| 2026-12-19 | **Servant training set** (20 Codex images; the 19 that can be scored range 0.47–0.90) | `training/saul-servant/contact-sheet-codex-v1.jpg` | **Approved by Cody; training queued on all 20, locally (Cody chose the laptop over Runpod).** It starts automatically when Kish's finishes. |

## In progress (no action needed yet)

- Kish face model: training locally (`C:\Users\baerc\ai-toolkit\output\kish_elder_v1`, 1500 steps on the laptop by Cody's choice; about 15 s a step, so it should finish about 5 h after 12:15). A test sheet follows.
- Gibeah test shots 029–040: disk space is now free. The GPU runs one job at a time, so the empty-pen dusk still comes after Kish's training, and Cody sees it before any video is made.
- Candidate looks for the new and uncast characters: queued after the cast entries are written.
- GPU queue (one job at a time): Kish training (running) → servant training → Gibeah dusk still for Cody → the sets session's Eevee light studies (34 frames, a few minutes; the command is in `blender/previews/light/README.md` on branch `claude/ep01-new-sets-d220c5`).
