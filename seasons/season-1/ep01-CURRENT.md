# Episode 1 · What is current (read this first)

Every Claude and Codex session reads this file before doing any Episode 1 work. It names the one file of record for each thing. Anything not listed here, or listed as superseded, is history. Don't build from it. When a decision changes something here, update this file **in the same commit** (rules: `CLAUDE.md`, "Keep decisions in one place").

Last updated 2026-12-20 by the Ep 1 slice lead.

## Story
- **Script of record:** `seasons/season-1/ep01-review-v7/script.md` (reading copy 7). It applies every approved revision up to E01-31.
  - Superseded: `seasons/season-1/ep01-script.md` (draft 7) and `ep01-review-v6/script.md` (reading copy 6).
- **Decisions log:** `seasons/season-1/ep01-review-v6/DECISIONS.md`. Every decision goes here, with a date and who made it.
- **Opening under review (E01-52, 2026-12-20):** Cody wants a history prologue instead of the girl at the well. Proposal: `opening-story-v1/prologue-plan-v2.md`. Until he approves it, the line below stands, but do not start new work on O1–O3.
- **The opening:** the cold open at the farmer's village well (O1–O2), then the night walk south where the narration starts (O3), then the eras from Abraham to Deborah (O4–O13), then Samuel (O14), then Beersheba (O15–O16).
  - Source: `ep01-review-v6/REVISIONS-claude-v1.md` §1 (E01-13, E01-30, E01-31). The eras' look: `seasons/season-1/opening-story-v1/eras-v1.md` (E01-38). Each era's images still need Cody's review.
  - **The hand on the standing stone is NOT the opening.** It is shots 01-163 and 01-164 only.
- **Shot list:** `seasons/season-1/ep01-shots.csv`. The opening is the `01-O01…` rows (scene CO). Rows 01-001 to 01-004 are superseded by O1–O16.
  - `ep01-production-order-v1.md` is a draft 7 snapshot. Its opening section is superseded.

## Look and faces
- **Look:** Look v2 (`bible/style/show-look.md` §9.8): sharp and clear, matte dry skin, natural hair and beard (not wiry rendered strands), a faint haze, no grain. Approved references: `KingsData\codex\saul-chosen\finished-v2\`.
- **Faces:** `concept-art/ep01/*-ref-v1.png`, plus `face-screen.csv`. Who gets a face model and who stays reference-only: E01-43 to E01-45 (rule: ten or more shots of their own across the season).
  - Joel and Abiah were redone as brothers dressed as judges.
  - The farmer, the landowner, the old witness and the Ephraim elder are carried over from the casting and the acting test.
- **Trained face models:** `KingsData\trained\`. Samuel `samuel_old_v8_20_v1` (step 1250; approved in Look v2 by Cody, E01-48, no retrain), Saul `saul_chosen_L24_v1`, Jonathan `jonathan_youth_v7_24_v1`, Kish `ai-toolkit\output\kish_elder_v1`.
  - Training on the rented card tonight: Saul (Look v2), the servant, the eight Episode 2 faces, then the Ephraim, Judah and Manasseh elders and the farmer.

- **Every still passes the gate in `production-recipe.md` §4 before Cody sees it** (hair and beard soft, skin matte, plain cloth, natural surfaces, period props, hands, the "less perfect" rule, face_match, film_finish v2). **Less perfect** is a standing rule for every character (Cody, 2026-12-20): wear, dust, sweat and dirt in the prompt, face model at about 0.7, flat light; never a retrain for it.
- **Every final shot of a trained character uses that character's face model** (Cody, 2026-12-20). A reference-only character is made from their fixed portrait by reference edit. Codex-only stills of a trained character are tests, never finals.

## Voices
- **Accents:** `bible/peoples/levant-culture.md` §21. Samuel is Ephraimite. An A/B test (bible plan vs a light Levantine accent) for Samuel, the Ephraim elder and the farmer is waiting on Cody. **No voice is locked until he picks.**
- **Tools and samples:** `tools/voices/`, `KingsData\voices\`. Cody is the narrator and the voice of God. Guide reads: `seasons/season-1/ep01-guide-reads.md`.

## How we make it
- **Rules:** `CLAUDE.md`: deep first, Episode 1 only.
- **The slice:** `seasons/season-1/ep01-slice-v1.md`. Part A is the cold open at the well (O1–O2), finished for Cody to judge. Part B is the elders at Samuel's door (01-122 to 01-135), together with the hand payoff (01-163/164).
- **Recipe:** `bible/style/production-recipe.md`. Every scene follows it.
- **Lead session:** "Ep 1 slice lead" (see `STATUS.md`).

## How Cody works
- He judges finished-looking stills, clips, voices and scenes. Animatics and blocking are internal tools, not things he approves.
- He listens more than he reads: write to him in plain prose with no tables, and send images individually, phone-size.
- He makes decisions in chat. The session that hears one writes it into DECISIONS.md and this file the same hour.
