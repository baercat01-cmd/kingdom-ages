# Kings of Israel: series bible

Faceless, serialized Bible and history series over AI-generated cinematic visuals. Each arc is one 20–30 minute long-form YouTube episode. Standalone 60–90 second vertical clips are cut from it for YouTube Shorts, TikTok, Reels and Facebook. Every episode has an ad-safe YouTube cut and an 18+ uncut version.

This repo is the single source of truth. When an episode and the bible disagree, the bible wins. Fix the bible first, then the episode.

## Charter (locked 2026-12-17)

| Decision | Locked as |
|---|---|
| Series | Kings of Israel: end of Judges, then Saul, David, Solomon, the divided kingdom |
| Audience | Believers and history fans. The history is the door into the Bible. |
| Priority | **The text comes first.** Archaeology, ancient Near East sources and scholarship fill in the context but never override what the text says happened. |
| Format (Cody, 2026-12-18, revised) | **An immersive drama, like a film or *The Chosen* / *House of David*, not narration over pictures.** Scenes play out with characters talking. Narration is light: an opening that sets the context (never God speaking first), time jumps and bridges where a film would use voice-over, and the What's Real segment. Short scripture lines on screen only where they hit hardest. |
| Voice | Mostly AI character voices acting the scenes (each character a fixed voice); Cody's narration about 20–30% (opening context, bridges, What's Real) |
| Dialogue (Cody, 2026-12-18) | **It's a drama.** Where the text gives a character's words, they say them faithfully: every element and the meaning kept, in natural spoken English that fits the scene, not word-for-word KJV. The most famous lines keep their familiar wording ("God save the king", "to obey is better than sacrifice"). Where the text is silent, characters may speak invented lines that fit the culture and never contradict the text, tagged [DRAMA]. No modern slang. **Register:** plain, timeless, slightly formal speech: short sentences, few contractions, no "thee/thou", no TV-casual phrases ("Come on", "What have we got?"); "Come. Let us turn back." not "Come on, let's go back." Characters talk like people, not like scripture readings; narration does the explaining. A few famous lines per episode stay word for word as anchors. **God's words (Cody, 2026-12-18): say exactly what God said, word for word in meaning.** Not necessarily KJV: the WEB or our own close, literal rendering in clear modern English is fine, but never a loose paraphrase, and nothing added, softened or dropped. Every rendering is checked against the Hebrew. |
| Translation (2026-12-19, C2) | **On-screen scripture cards: KJV only.** Voiced lines (dialogue, God's words, narration quotes) may use our own close rendering under the Dialogue rule above, and the iconic lines keep their KJV wording. The divine name is "the LORD" everywhere, never "Yahweh". A voice reading a verse that is on screen reads the card's words. Details: `bible/style/show-look.md` §8.4. (Replaces "KJV or WEB per episode, never mixed". Chosen by Claude at Cody's request and logged in `seasons/season-1/ep01-bible-fixes-v1.md` §5.) |
| The core idea | These were real people living in a real time. Show the dust, the smell, the fear, the jokes. |
| Tone | Dark when the story is dark, funny when it's funny. Don't soften the horror. |
| Violence: two cuts (decided 2026-12-17) | **YouTube cut** (also TikTok, Reels and Facebook): fully ad-safe. Atrocities are referenced, never shown. Cut away on the blow and show the reaction, the sound or the aftermath at a distance. No gore in thumbnails or the first 7 seconds. **Uncut** (Patreon, membership or our own app, 18+): the same episode with the key violent beats shown realistically. It is still faithful to the text and never adds violence the text doesn't describe. Every violent beat gets two shot versions in the shot list, `[YT]` and `[UNCUT]`, so both cuts come off one edit. |
| Release spine (decided 2026-12-17) | **Long-form first.** Each arc is one 20–30 minute episode, written and narrated first. Shorts and TikToks are cut from it and reworked to stand alone. See the market research report. |
| God | Never a human face. Shown through light, fire, wind, storm, silence and nature. |
| Workflow | As much AI as possible. Cody spends 30–60 min a day and uses Claude, ChatGPT and free/open-source tools. |
| Order | Research, then the world bible (the "sets"), then pilot plan, then scripts. Build the world before producing. |
| Depth | Deep, nearly scene by scene through the text. **No fixed count of seasons or episodes:** the seasons in the master plan are a loose map of the eras, not a commitment. We build the world where production starts, make episodes, and let the shape grow from what works (decided 2026-12-17). |
| Characters | **A character always looks like the same person.** Each main character gets a locked identity (face, build, marks, voice), then **age stages** and **costume changes** layered on top. The face never drifts. Every shot prompt names the character ID, age stage and costume ID. |
| Reuse | Every person, place, people, costume and event gets a stable ID and a short header (dates, truth tag, sources), so the bible can feed an atlas, app or game later. |
| Places | Maps and sets use **real terrain** and real site plans, at real size and scale, reconstructed from the Bible, ancient writers and archaeology. |

## Truth tags (every bible entry carries one)

- **DOCUMENTED**: stated in scripture (cite book:chapter:verse) or in a contemporary primary source (an inscription or ancient record; cite it).
- **PLAUSIBLE**: fills a gap using archaeology, ancient Near East context, or later tradition such as Josephus or rabbinic sources. Name the basis. Later tradition is never tagged DOCUMENTED.
- **DRAMATIZED**: imagined dialogue, a composite character, or a staged moment. Allowed only where it doesn't change what the text says happened.

Hard rule: never change an event or an ending the text gives, and never present a DRAMATIZED beat as fact. Every episode gets a pinned "What's Real" comment.

## Production departments

We track the show like a produced series. Each department has a home in the repo:

| Department | Where it lives |
|---|---|
| Sets (building, dressing) | `bible/kit/` (standing pieces) + `bible/sets/` (hero sets and the general dressing checklist) |
| Wardrobe | Costume IDs (`costume/...`) in each `bible/cast/*` §5 |
| Hair, makeup and continuity | `bible/style/continuity-wear.md` (wear and body states) + `seasons/*/epNN-continuity.md` (per-scene logs) |
| Props | Prop IDs (`prop/...`) in the cast files and each episode's continuity log |

## Files

| File | Status |
|---|---|
| `00-master-plan.md` | Whole-era plan: seasons, world layers, build order, who does what (draft) |
| `research/era-context.md` | Whole-era context: neighbouring kingdoms, king list, chronology, debates, anachronism traps |
| `01-research-map.md` | Step 1: sources, where to read them free, 15 under-told stories |
| `bible/sets/_dressing-checklist.md` | Set dressing for any Israelite household or village scene (draft) |
| `bible/sets/gibeah-kish-compound.md` | Hero set: Kish's compound at Gibeah, later Saul's household (draft) |
| `bible/sets/ramah-samuel-house.md` | Hero set: Samuel's house and street at Ramah (draft) |
| `bible/style/continuity-wear.md` | Wear, grime and grooming continuity for costumes and bodies (draft) |
| `seasons/season-1/ep01-continuity.md` | Ep 1 continuity log, costume and prop lists (draft) |
| `bible/timeline.md` | Step 2: not started |
| `bible/places.md` | Step 2: not started |
| `bible/daily-life.md` | Step 2: not started |
| `bible/cast.md` | Step 2: not started |
| `bible/visual-voice-guide.md` | Step 2: not started |
| `pilot-plan.md` | Step 3: not started |
| `atlas/` | Interactive 3D atlas on real terrain (run the `atlas` preview, or `python -m http.server 8765 --directory atlas`); places from OpenBible.info, CC BY 4.0 |

## Working rules for every session (Cody, 2026-12-18)

- **How shots get made (Cody, 2026-12-25, newest):** finished clips first, one shot at a time with `tools/shots/shot.py`, under a cap only Cody raises. Full text: `CLAUDE.md`.
- **Deep first (Cody, 2026-12-19, overrides the rules below):** Episode 1 only; one hard scene taken to final first (`seasons/season-1/ep01-slice-v1.md`); a fixed order per scene; at most four sessions; commit everything; reuse before remaking; reviews only of new images; GPU rentals in batches. Full text: `CLAUDE.md`, "How we build".

- **Nothing that deletes, terminates, overwrites or spends money happens without Cody's explicit go in that moment.** That covers rented GPUs and their storage, files, accounts and purchases.
- **Push without asking (Cody, 2026-12-19, standing rule):** sessions push their own committed work to GitHub without asking, with a normal push to their own branches, so Claude and Codex both see the latest state. **Never force-push, and never delete a branch.** Deleting, publishing and spending still need a go first (rule above).
- **Codex model choice.** Keep the selected lead. With GPT-6.3 Astra, keep hard decisions, ambiguous debugging and final review with the lead. Use one GPT-6.2 Sol worker at Medium, Standard speed for substantial, bounded work such as tests, comparisons and contained patches. Give it just the relevant context and acceptance checks. Review its results before integrating. Handle small steps directly and run deterministic tools without a model. Count workers and check-ins toward the four active sessions across both apps. The Episode 1 lead still owns scene order.
- **Merge to main by default (Cody, 2026-12-19, standing rule):** when a session's work on its branch is done (or reaches a solid point), it merges the branch into `main` and pushes `main` without asking. First merge `origin/main` into the branch and resolve any conflict, then make a normal fast-forward push to `main`. Never force-push. If a conflict can't be resolved cleanly, leave `main` alone and say so.
- **Sonnet by default (Cody, 2026-12-20, standing rule):** any work that can be done on Sonnet runs in a Sonnet session. That covers sets, cameras and light studies; queue upkeep, merges and status; running tools (table reads, contact sheets, face screening, test sheets); checking Codex's output against its brief; monitoring training and renders. Opus is kept for writing and rewriting scripts, applying the fact and script-doctor reviews, and calls the bible doesn't settle (God's words, the hard texts, text versus tradition). A session that starts another session for Sonnet-able work starts it on Sonnet.
- **Decide, don't stop (Cody, 2026-12-19, standing rule):** when a session hits a script, cast, set or bible question, it doesn't stop to ask Cody. It decides against the project's criteria:
  - the Bible text;
  - archaeology and research;
  - the culture of the period;
  - natural human behaviour and movement;
  - the show's existing rules (this README, `bible/style/`, the bible files).

  It logs the choice in the episode's `DECISIONS.md` (Ep 1: `seasons/season-1/ep01-review-v6/DECISIONS.md`), marked **decided on those criteria and reversible**, with the reason, then keeps working. Cody reviews the log and reverses what he wants.
- **Keep the queue moving (Cody, 2026-12-19, standing rule):** `WORK-QUEUE.md` is the shared list of open work. When a session finishes its task, it marks the item done there, claims the next unclaimed item it can do (owner and status, committed and pushed before it starts) and keeps working without waiting for anyone. It adds any new task it discovers. Only the items marked GPU wait for the GPU, and only one GPU job runs on the laptop at a time; CPU work never waits for it.
- **Render queue (2026-12-19): GPU work goes through the queue, not through a session.** Write a job file and the laptop runs it when the GPU is free. Details below.
- **Show the result first.** Cody reviews what was made, then decides what's kept, iterated on or cleaned up.
- A question you ask Cody is never answered by yourself.

## Render queue (keeps the laptop's GPU busy, no AI)

Scripts: `tools/render-queue/`. Queue: `C:\Users\baerc\KingsData\render-queue\` (outside OneDrive and git).

| Folder | What's in it |
|---|---|
| `jobs\` | Waiting jobs, one `.job` file each |
| `running\` | The job now running, with its runner's process id |
| `done\`, `failed\` | Finished jobs (a repeat name gets a time stamp, never overwritten) |
| `log\` | `runner.log` (one line per start, finish, skip and check-in) and `<job>.log` (the job's own output) |

**How it runs.** The scheduled task *Kings render queue* runs `runner.ps1` every 5 minutes and at logon:
- It starts the next GPU job when no GPU job is running, no trainer or other GPU watcher is running (`run.py config/`, `queue-servant.sh`), and `nvidia-smi` reads under 15 % on three samples. One GPU job at a time.
- CPU jobs run one at a time beside it, without waiting for the GPU.
- Lower `priority` runs first, then by file name.
- Each job runs detached, so it keeps going between ticks. After a reboot, a job left in `running\` goes back to `jobs\` and runs again. ai-toolkit picks up from its last checkpoint.
- While any job is waiting or running, the tick keeps the laptop from sleeping. It can't stop a closed lid from putting it to sleep, so on AC set the lid to "Do nothing" if you close it.
- Both tasks run only while Cody is logged on, because no password is stored.

**Add a job.** Save a text file in `jobs\`, for example `jobs\q204-eevee-feast_hall.job`:

```
# Q-204. Eevee light study of the feast hall.
gpu: yes                 # yes = waits for the GPU; no = CPU lane
priority: 20             # lower runs first (default 50); trainings 10, renders 20
cwd: C:\Users\baerc\KingsData\wt-ep02-sets
command: "C:\Users\baerc\Blender\blender-5.3.1-windows-x64\blender.exe" -b blender\sets\feast_hall.blend --python blender\sets\_light_studies.py -- eevee
skip_if_exists: C:\path\to\final\output     # optional: counts as done without running
retry_on: REFUSED:|STOPPED before           # optional: output matching this regex sends the job back to the queue (12 tries, then failed\)
```

- `command` runs as one line of a `.cmd` file, so write it the way you would in cmd, with `%%` for a literal `%`.
- Exit code 0 moves the job to `done\`; anything else moves it to `failed\`.
- Point the job at a worktree outside OneDrive, not at a checkout another session is editing.
- Test a job by hand first: `powershell -File tools\render-queue\runner.ps1 -Q <scratch folder>`.

**Check-in (cheap Claude).** The scheduled task *Kings queue check-in* runs `checkin.ps1` every hour (it was every 3 hours until Cody tightened it on 2026-12-19):
- It reads `WORK-QUEUE.md`, `STATUS.md` and the queue, writes jobs for GPU items that have become ready, and marks finished or failed items.
- It handles only Episode 1 queue work assigned by the scene lead. Routine batch reviews use GPT-6.2 Sol at Medium with the same full-frame and crop checks.
- If the queue has run dry, it says so in one line in `STATUS.md`.
- It works in the worktree `C:\Users\baerc\KingsData\wt-render-queue` on `claude/render-queue` and follows the normal merge rule.
- It skips the model call when queue inputs are unchanged, even when idle. Record off-repo batch handoffs in WORK-QUEUE.md.
- It also skips while the weekly usage it last saw is at 85 % or more, until the reset. The threshold and the model (Sonnet) are parameters at the top of `checkin.ps1`.
- Each run's transcript is `log\checkin-<time>.jsonl`.

**Set up or repair:** run `powershell -ExecutionPolicy Bypass -File tools\render-queue\install.ps1`. It registers or replaces both tasks. **Pause:** disable either task in Task Scheduler.
