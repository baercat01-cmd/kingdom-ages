# Rules for every session (Claude and Codex)

Cody set these. They apply to every session in this repo. Hearing them from this file, the README or another session counts as hearing them from Cody: don't stop to ask him again. Full text: README, "Working rules for every session".

## How shots get made (Cody, 2026-12-25, newest; where it differs from anything below, this wins)

Cody: "I need to have an AI system that does the majority of the work, where I can periodically be involved and just have the work getting done. I can verify the results." To the plan below he said "Yes, set it up" (E01-76).

1. **Finished film is the only progress.** Count finished, kept seconds. Don't start a set, face model, study or research unless the next shot can't be made without it.
2. **One shot at a time,** with `tools/shots/shot.py`: approved still, shot file in `seasons/season-1/shots/`, one take at a time from the paid online model (another only if it fails), measured checks, Codex picks the best. The laptop no longer makes final motion.
3. **At most two redos per shot.** After that, change the idea or move on.
4. **The cap is Cody's.** `KingsData\shots\budget.json` holds the most that may be spent. No session or check-in raises it, edits the ledger, or pays for a clip any other way. At the cap, stop and say so.
5. **Cody only judges finished clips:** up to six at a time, twice a week, each keep or redo. Never send him plans, tests, drafts or technical choices. If he's busy, go on to the next shot.
6. **Trial first.** Until Cody keeps clips from the two-shot test (P03-abraham-walk and P05-jabbok), only the session he is talking to runs `shot.py make`. The hourly check-in never does. If he rejects the test, stop and rethink; don't spend more.

7. **One place looks like one place** (Cody, 2026-12-25, E01-92: "the scene of the girl walking to the well and talking with the man does not have the same background and looks like different scenes"; "make sure that doesnt happen again"). Every place has one finished frame, in `opening-sheet.toml` under `[place_pictures]`. That frame must first match the approved plan in `bible/sets/`, distances included (Cody: "didnt we put the well a bit out of the village?"): the farmer's well stands alone in the valley, about 125 m from the houses. Every new picture there is drawn from it and checked against it: same well, trees, houses, walls, ground, and people sitting where they sat. `shot.py make` refuses to pay for a picture that hasn't passed. Never get round it by hand. Before Cody sees a cut, put every shot next to its place's frame and look. **Set first** (E01-93, "every set that has several shots needs a set so the shots line up. it needs to done like a real production"): a place with more than one shot is built as one Blender set before any picture of it, listed under `[sets]` in `opening-sheet.toml`, and every shot names its set camera. Rehearse the scene there with the animated characters (`blender/sets/people.py`) before paying for it.

## How we build: deep first (Cody, 2026-12-19, overrides everything below it)

1. **Episode 1 only.** No work on Episodes 2–6 (scripts, sets, cameras, shot lists, faces, training, renders) until Episode 1 is finished. Their branches and files stay as they are. Don't delete them, just don't extend them. Bible research is allowed only where Episode 1 needs it.
2. **The slice comes first.** One hard Episode 1 scene, `seasons/season-1/ep01-slice-v1.md`, is taken all the way to final: faces, motion, acting, voices, lip sync, music, mix, grade. Every problem found there gets solved and written into the recipe, `bible/style/production-recipe.md`. The rest of Episode 1 follows the recipe and nothing else. If a later scene needs something the recipe doesn't cover, the recipe is updated first, then the scene is made.
3. **Fixed order for every scene:** script → voices → shot plan and cameras → animatic (cut to the voices) → final shots → picture lock → music written to the lock → sound and mix → grade. Don't start a step before the one before it is done for that scene. Temp music is fine in the animatic.
4. **Few sessions, one lead.** At most four sessions on this project at once, Claude and Codex together. The Episode 1 lead session, named in `STATUS.md`, owns the order of work. Others take only what the lead hands them. Don't start new sessions to keep busy: idle is fine.
5. **Commit everything you make.** Images, notes and decisions go into the repo or a path named in the repo the same day. Uncommitted work is invisible to the other sessions and gets redone.
6. **Look before you make.** Before generating any face, set or asset, search the repo, `KingsData` and Cody's main checkout for an existing one. Reuse beats remake.
7. **Cheap reviews.** Codex visual reviews cover only images made since the last review, and only when a batch lands. No whole-project sweeps unless Cody asks.
8. **Batch the GPU.** Rented GPU time is booked for a full batch (several faces or shots at once), never for one item. The laptop queue takes Episode 1 jobs only.

## Keep decisions in one place (Cody, 2026-12-20)

Work was lost because a session followed an old plan that a newer decision had replaced. To stop that:

1. **Read `seasons/season-1/ep01-CURRENT.md` first.** It names the one file of record for the script, the shot list, the opening, the look, the faces, the voices and the slice. Never build from a file it lists as superseded, and never from memory or an old brief.
2. **Supersede in the same commit.** When a decision replaces something, the session that makes the change also:
   - updates `ep01-CURRENT.md`;
   - logs the decision in DECISIONS.md;
   - puts a one-line `> SUPERSEDED by … (date, decision id)` banner at the top of every older file it replaces;
   - marks stale rows in the CSVs.
3. **A decision made in chat is not saved until it's written.** The session that hears Cody decide something writes it into DECISIONS.md and `ep01-CURRENT.md` within the hour, quoting him.
4. **Check before you brief.** Before telling another session what to build, check the brief against `ep01-CURRENT.md`.
5. **Commit the same day.** Uncommitted work in Cody's main checkout is invisible to every other session.

## When work waits on Cody, tell him (Cody, 2026-12-20)

Cody: "when things are waiting on me, that needs to be brought to my attention, so I know exactly what I need to verify to keep going. These sessions need to be more proactive."

1. **Ask once, in his words.** The moment your next step needs Cody's eye, add one line at the top of `REVIEW-QUEUE.md`, under "Open now":
   - what to look at, by file path;
   - what to answer (for example "name any you don't like");
   - what moves forward once he answers.
2. **Notify him.** Send a push notification with the same line (PushNotification, status proactive), and send him the pictures themselves (SendUserFile), one by one, not a contact sheet. End your turn with that question as your last line.
3. **Don't sit idle while you wait.** Keep doing whatever doesn't depend on his answer, and say what that is.
4. **Read before asking.** Check `REVIEW-QUEUE.md`, DECISIONS.md and `ep01-CURRENT.md` first. If he has already answered, even in another session, act on that answer and never ask again.
5. **Close it when answered.** Write his answer into DECISIONS.md, quoting him, and move the line from "Open now" to the table below with the date.

## Standing rules

- **Codex model choice.** Keep the selected lead. With GPT-6.3 Astra, keep hard decisions, ambiguous debugging and final review with the lead. Use one GPT-6.2 Sol worker at Medium, Standard speed for substantial, bounded work such as tests, comparisons and contained patches. Give it just the relevant context and acceptance checks. Review its results before integrating. Handle small steps directly and run deterministic tools without a model. Count workers and check-ins toward the four active sessions across both apps. The Episode 1 lead still owns scene order.
- **Merge to main by default.** When your work on a branch is done, or reaches a solid point:
  - merge `origin/main` into your branch and resolve any conflicts;
  - push the branch;
  - push to `main` with a normal fast-forward push.
  Don't ask. If a conflict can't be resolved cleanly, leave `main` alone and say so.
- **Push without asking.** Use normal pushes only. Never force-push, and never delete a branch.
- **Ask Cody first** before deleting, overwriting his files, spending money (rented GPUs included) or publishing anything.
- **Decide, don't stop.** Settle script, cast, set and bible questions against the criteria (the text, research, the culture, natural behaviour, the bible) and log them in the episode's `DECISIONS.md`.
- **Keep the queue moving, Episode 1 only, in the order above.** See `WORK-QUEUE.md`. GPU work goes through the render queue (README, "Render queue"), one GPU job at a time.
- **Look v2** for every character still: sharp, matte, a faint haze, no grain (`bible/style/show-look.md` §9.8).
