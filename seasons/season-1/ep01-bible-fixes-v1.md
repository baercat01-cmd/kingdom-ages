# Episode 1 • Bible, set and continuity fixes (v1)

2026-12-19 • Applies the cast and set audit in [REVISIONS-claude-v1.md](ep01-review-v6/REVISIONS-claude-v1.md) §5 (C3–C10, S1–S10, T1, H1–H3), the §3 set note and the E01-31 geography to the reference files. Cody approved all of them on 2026-12-19 (E01-28). Branch `claude/ep01-bible-fixes-f03ecd`.

**Not touched (other sessions own them):** `ep01-review-v6/`, `ep01-shots.csv`, the episode scripts, `blender/`. Shot-note changes the audit asks for (for example "the 005 notes", "fix the 164/166 notes") are left for the reading copy 7 and shot list session.
**C1 and C2:** decided 2026-12-19 by Claude at Cody's request, choosing the recommended option each time. See §5. Both can be reversed.

Line numbers are for this branch after the edits.

## 1. Item by item

### Cast

| # | Fix | Where |
|---|---|---|
| C3 | Abiah sits beside Joel on the stone bench, asks the first questions, then goes quiet once the silver passes. Nervous voice kept | `bible/cast/abiah-son-of-samuel.md:51` (bearing), `:66` (wants/voice), `:82` (prompt), `:88` (log) |
| C4 | Both sons carry Samuel's narrow dark-red woven band at the hem (replaces Joel's fringed border; Abiah had none) | `abiah-son-of-samuel.md:62`; `joel-son-of-samuel.md:68`, `:101` (prompt) |
| C5 | "Rope locks" → "long combed hair tied at the nape" | `bible/cast/saul.md:86`, `kish.md:45`, `eli.md:41`; also `joel-son-of-samuel.md:41` ("long-locked") |
| C6 | Jonathan's eyes about level with Saul's mouth (182 / 198 cm), not his head at Saul's shoulder | `seasons/season-1/ep01-continuity.md:222` |
| C7 | Self bow in Ep 1–2; the composite bow from 1 Sam 13–14 on. Note added | `bible/cast/jonathan-son-of-saul.md:102` |
| C8 | Malchishua (~15), Abinadab (~13), Ish-bosheth (~12) in the background at supper (Night 0) and at the farewell. No lines. New cast files (§2) | `ep01-continuity.md:15`, `:212`, `:223`; `ahinoam-wife-of-saul.md:14`, `:38` |
| C9 | The farmer wears `crowd-villager` everywhere, never `crowd-elder` | `ep01-continuity.md:138` (the camp row), `:120`; `bible/costumes/crowd.md:35`, `:61` |
| C10 | Manasseh elder about 60 (21 at Aphek). At Mizpah "the Ephraim elder among them, his beard still dark". Elder extras now 45–65, none older-looking than him | `ep01-continuity.md:141`, `:99`, `:120`; `crowd.md:34`, `:47`, `:99`; `timeline/master-timeline.md:144–151`; new `manasseh-elder.md`, `ephraim-elder.md` |

### Sets and props

| # | Fix | Where |
|---|---|---|
| S1 | One stone bench, one cushion under Joel only | `joel-son-of-samuel.md:69`, `:101`; `ep01-continuity.md:101` |
| S2 | The bribe is a small leather pouch, handed over by the landowner's servant (Joel's prompt no longer shows "a farmer") | `ep01-continuity.md:321` (prop), `:101`; `joel-son-of-samuel.md:70`, `:101`; new `southern-landowner-servant.md` |
| S3 | The landowner wears an undyed brown mantle with an ochre-yellow border. No red. The madder-red border stays only for the montage vineyard man | `crowd.md:80`, `:87`; `ep01-continuity.md:101`; new `southern-landowner.md` |
| S4 | "Wind across the open place" | `ep01-continuity.md:101` (Sc 15) |
| S5 | Night 2: elders asleep in the courtyard and the lane below the roof | `bible/sets/ramah-samuel-house.md:113`, `:202` (open question settled); `ep01-continuity.md:186` |
| S6 | The cold-open stone hand is retired. The gesture is anchored to the Mizpah memory (hand stays) and Day 2 (he lets go) | `ramah-samuel-house.md:7`, `:118` (§6.1), and the night-room wording at `:81`, `:90`, `:121`, `:156`, `:169`; `ep01-continuity.md:33`, `:99`, `:152` |
| S7 | The Gibeah farewell and departure are at dawn. The set is relit | `bible/sets/gibeah-kish-compound.md:188`, `:225` (prompt); `ep01-continuity.md:208` |
| S8 | The empty pen is at dusk on Night 0. The set is relit | `gibeah-kish-compound.md:187`, `:199`; `ep01-continuity.md:203` |
| S9 | Stale farewell lines are replaced with V6: "Three loaves. / Two days." … "You divide them."; "Who will help your grandfather?" / the water jar | `ep01-continuity.md:219`, `:222` |
| S10 | The stone is "eighteen years older" | `ep01-continuity.md:148` |
| §3 note | Iron I Beersheba is a small unwalled settlement: no Iron II gate, four-room-house grid or horned altar | `joel-son-of-samuel.md:69`; `ep01-continuity.md:101` |
| E01-23 | The spring below the town is the elders' camp spring. One set is used twice, and there is no town wall | `ramah-samuel-house.md:145` (§6.7), `:163`; `ep01-continuity.md:133`, `:248`, `:252` |
| E01-31 | The farmer's village is about a day's walk north of Beersheba. The walk is south to the hearing, then about four days north to Ramah ("Some days later"). The farmer sits beside the Judah elder | `ep01-continuity.md:5–19`, `:61`, `:133`, `:138`; `southern-farmer.md` |

### Timeline and the Ep 1 → Ep 2 handoff

| # | Fix | Where |
|---|---|---|
| T1 | The old clock with "a gap of unknown length" is deleted. The master calendar is the clock: the Ramah and Gibeah days run together | `ep01-continuity.md:61` |
| H1 | Saul carries the bag from Day 2 to the gate and into Ep 2 | `ep01-continuity.md:232`, `:240`, `:264`, `:265`, `:313`; `ep02-continuity.md:80`, `:81`, `:111`, `:112`, `:122` |
| H2 | Ep 2 Sc 02 matches Ep 1: Samuel in his mantle (W1–W2), midday, on the road just outside Ramah. He is not travelling | `ep02-continuity.md:38`, `:62`, `:92`, `:97` |
| H3 | At the farewell the servant has only his staff and water skin. Ahinoam packs the loaves in her own patched bag and hands it over. On Day 2 a thorn scratches Saul's left forearm as he takes the bag | `ep01-continuity.md:15`, `:219`, `:223`, `:232`; `bible/props/ahinoam-travelling-bag.md:36`; `ep02-continuity.md:80` |

## 2. New cast files (template: `bible/_templates.md` Person)

| File | Who | Visual anchors (none shared with a lead) |
|---|---|---|
| `bible/cast/southern-farmer.md` | The farmer, ~44 (alias: the southern elder) | Notch in the left ear rim; heavy level brows and a long upper lip (shared with his daughter); the patched brown mantle with an oatmeal patch on the left shoulder |
| `southern-farmer-daughter.md` | His daughter, ~10 | Gap between the upper front teeth; one dark stone bead; a single braid; a let-down hem band |
| `southern-landowner.md` | The landowner, ~50 | Close-cropped iron-grey hair and a square-trimmed beard; thick creased neck; burn scar on the right hand; brown and ochre, no gold, no red |
| `southern-landowner-servant.md` | His servant, ~28 | Nose healed bent to the right; tall and narrow (the opposite of Saul's servant); dark belt with the pouch |
| `malchishua.md` | ~15 | Saul's cleft chin (Jonathan has none); cropped hair; big hands and feet |
| `abinadab-son-of-saul.md` | ~13 | Tight cropped curls; left-handed, sling on the left wrist; Ahinoam's near-meeting brows |
| `ish-bosheth.md` | ~12 | Ahinoam's white temple lock and long neck; large anxious eyes; pointed chin |
| `ephraim-elder.md` | ~55 (37 at Mizpah) | Bald domed crown, hair long at the back; bronze ring in the left ear; a few dyed bands on his mantle |
| `judah-elder.md` | ~57 | Missing lower front tooth; bite scar on the left hand; goat-hair cloak, sheepskin, shearing knife |
| `benjamin-elder.md` | ~50 | Long pointed salt-and-pepper beard; cloth headband; sling in his sash |
| `manasseh-elder.md` | ~60 (21 at Aphek) | Full white beard; left index finger missing its last joint (also visible at Aphek); both hands on his staff |

No images were made.

## 3. Judgment calls and the evidence behind them

1. **Ochre-yellow border (S3).** Weld (*Reseda luteola*) grows in the Levant. Safflower yellow is known from Egyptian textiles of the second millennium BCE. Pomegranate rind gives a yellow-brown. I found no Iron I Levantine yellow textile to cite, so it is tagged `(verify)` in `crowd.md:87` and `southern-landowner.md`. The colour is kept a dull, uneven ochre (`show-look` §4.4: natural dyes, never synthetic).
2. **The family band on dyed mantles (C4).** A dark-red band would barely show on Joel's madder red or Abiah's indigo. Each son's band therefore has a thread-thin undyed edge on both sides. The band itself is the same as Samuel's, so it still marks the family (`show-look` §4.4: bands woven into the cloth, Timna).
3. **"Darned corner" vs the patch (H3).** `bible/props/ahinoam-travelling-bag.md` already locks a dark goat-hair patch, and Ep 2's shots use it. The patch wins.
4. **Elder ages (C10).** "Elder" is a standing in the clan, not an age (`levant-culture` §8), and an Iron I village has few very old men (`israelites-iron-i` §2). Extras are now 45–65, so the 60-year-old Manasseh elder reads as the oldest. The other three are placed below him: Ephraim 55 (37 and dark-bearded at Mizpah), Judah 57, Benjamin 50.
5. **IDs.** The new IDs are `person/southern-farmer`, `-daughter`, `southern-landowner`, `southern-landowner-servant`, `ephraim-elder`, `judah-elder`, `benjamin-elder` and `manasseh-elder`. They use "southern", not "beersheba", because the village is a day north of Beersheba (E01-31). The sons keep the IDs `saul.md` already uses (`person/malchishua`, `person/abinadab-son-of-saul`, `person/ish-bosheth`).
6. **Ahinoam as the sons' mother.** This is `[DRAMA]`, as she already is for Jonathan. The text names no mother. Each boy carries a marker from one parent so the family reads as a family:
   - Malchishua: Saul's amber eyes and cleft chin.
   - Abinadab: Ahinoam's brows.
   - Ish-bosheth: Ahinoam's white lock and long neck. A white forelock is inherited, which is `[PLAUS]`.
7. **Abinadab left-handed.** Benjamin's left-handers are `[DOC]` (Judg 3:15; 20:16). Giving him that trait is `[DRAMA]`. It gives a background boy an anchor you can read at a distance.
8. **Ish-bosheth's spoken name.** His real name was probably Eshbaal (1 Chr 8:33). On screen he is "Ish-bosheth", the form English Bibles use in 2 Sam 2–4, and a What's Real chip in Season 3 explains it. He has no lines in Ep 1, so nothing is spoken yet.
9. **Men's earring (Ephraim elder).** Exod 32:2 names earrings "in the ears of your wives, of your sons", which is `[DOC]`. One plain bronze ring keeps it modest.
10. **Gibeah light (S7, S8).** Sun times are for solar declination +13° at 31.8° N:
    - sunrise about 05:27 solar, azimuth about 75°;
    - sunset about 18:33 solar, azimuth about 285°.

    These match `ramah-samuel-house` §7. Both scenes stay short of golden hour, because Ep 1's one golden-hour sequence is the Ramah gate on Day 3 (`show-look` §3.2).
11. **Beersheba (§3 note).** Iron I Beersheba (strata IX–VII) had pits, small houses and at most a ring of joined houses, with no fortification wall (Herzog's excavations; `kit/hill-village` §2 already cites the stratum VII ring). The wording therefore bans the Iron II gate, the four-room-house street grid and the horned altar. It does not ban every house form.
12. **H2 and "came to day to the city" (9:12).** With Samuel staying in Ramah, the girls' line is covered by his errand on Day 3: he goes out early for the sacrificial animal and comes back in (E01-22).

## 4. Left for other sessions

- **Shot notes the audit names:** 005 (Abiah's bearing), 164/166 (re-anchor the stone hand to 085), 001 (retire), 111/117/185 (bag and scratch). These belong to the reading copy 7 and shot list session.
- **New sets:** the farmer's village and well, the Beersheba open place, and the shared spring below Ramah (`ramah-samuel-house` §6.7 records the rule). These belong to the sets session.

## 5. Decided at Cody's request (2026-12-19): C1 and C2

Cody asked Claude to choose the recommended option for both and record each choice here so it can be changed later. **To reverse either, edit this section and the files listed under it.**

### C1 • The name: **"Abiah"** (decided)

- **Choice:** "Abiah" everywhere, in the script, on screen, in the voice and in the bible. The ID `person/abiah-son-of-samuel` stays, with `person/abijah-son-of-samuel` as an alias.
- **Why:**
  - It is the spelling in 1 Sam 8:2 KJV, and C2 below makes KJV the only on-screen translation, so card and dialogue spell him the same.
  - It honours Cody's own recorded decision (2026-12-18).
  - Changing it would touch every Ep 1 file for no gain.
  - "Abijah" (1 Chr 6:28 in most modern versions) is the same Hebrew name, *Aviyah*, so nothing about the history changes.
- **Files:** `bible/cast/abiah-son-of-samuel.md:88`; `REVIEW-QUEUE.md` (struck through). Reading copy 6 says "Abijah": the reading copy 7 session reverts it (not my file). `ep01-review-v6/DECISIONS.md` E01-04 / E01-28 still lists C1 as open; that file belongs to the review session.
- **To reverse:** set the name in the abiah file's `names:` and §12, then search and replace in the scripts and the shot CSV.

### C2 • The translation rule: **KJV cards, our own close rendering in the voice** (decided)

- **Choice (the recommended exception):**
  - On-screen scripture cards are **KJV only**.
  - Voiced lines (dialogue, God's words, narration quotes) may use **our own close rendering**, under the README dialogue rule. The famous lines keep their KJV wording.
  - The divine name is **"the LORD"** everywhere, never "Yahweh".
  - When a verse is on screen, any voice reading that verse reads the card's words.
  - Name glosses such as "Stone of Help" are labels, not cards.
  - **The 8:3 card is split in two** (the ~15-word cap): "And his sons walked not in his ways, but turned aside after lucre," / "and took bribes, and perverted judgment."
- **Why:**
  - KJV cards are part of the brand (REVISIONS §5 C2).
  - The README already lets dialogue and God's words use a close modern rendering (Cody, 2026-12-18), so the old "KJV or WEB, never mixed" rule contradicted it.
  - One divine name avoids the WEB's "Yahweh" sitting next to KJV's "the LORD".
- **Files:**
  - `bible/style/show-look.md:503–513` (§8.4) and `:680` (§10.3);
  - `README.md:17` (charter Translation row);
  - `REVIEW-QUEUE.md` (struck through).
  - `ep01-review-v6/DECISIONS.md` E01-29 still says "Cody to decide"; that file belongs to the review session. The split 8:3 card goes into reading copy 7 and the shot list.
- **To reverse (cards in the voiced wording instead):** restore "never different wording on screen and in the voice" in §8.4 and README row 17, and re-render the cards.

## 6. Other bible work done on this pass (2026-12-19, second commit)

- **New `bible/places/beersheba.md`**, which `place/beersheba` (7 references) pointed to but which didn't exist. It covers:
  - the text (Gen 21, 26, 46; Josh 15, 19; 1 Sam 8:2);
  - Tel Beer Sheva's strata: Iron I unwalled (IX–VII), the gate, four-room grid and horned altar all Iron II;
  - Tel Masos as the bigger Iron I site;
  - the loess basin, about 77 km to Ramah, the Ep 1 open place and bench, and a prompt block.

  Elevation and rainfall are marked `(verify)`.
- **Set open questions settled from research or the script:**
  - `gibeah-kish-compound.md` §12:
    - facade kept at about 150° (Faust 2001: Iron Age entrances face east and almost never west);
    - late April;
    - the second house is Saul's own;
    - four she-asses, one grey.
  - `ramah-samuel-house.md` §11:
    - an unnamed older woman at the tannur (reading copy 6 already shows her);
    - 40 and then 100 elders;
    - the simple gap-and-door town gate, with no wall.
  - Still open: Gibeah Q6 (the Ep 4–6 household), not needed for Ep 1.
