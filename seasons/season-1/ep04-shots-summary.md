# S1 Ep 4: shot list summary

Shot list: `ep04-shots.csv` (UTF-8, one row per shot, same 20 columns as Eps 2 and 3). **Seven Days, script Draft 2, 2026-12-20.** Based on `ep04-script.md`, `ep04-continuity.md`, E04-01–24, the cast files, the earlier shot lists and the Blender sets through Q-406. Draft for Cody’s review (Q-404).

- **Scope.** 1 Samuel 13:1–23, from Saul’s hand on the bull at Gilgal to the shield set down opposite Bozez, then What’s Real. The climb belongs to Ep 5.
- **Rows.** 387, 04-001 through 04-387. All play in both cuts. No UNCUT alternate.
- **Runtime in the plan is 22:50.** The whole episode clears 22:00 by 50 seconds. The drama including the title runs **20:13**. What’s Real including the ten-second end card adds **2:37**.
- **Draft 2 guide read.** E04-24 reports 20:56. The plan runs **1:54 longer**. The read timed action as silent beats. Here the watch changes hands, the farmer rolls his cloak twice, the mantle slips and the cord comes back to the elder in separate shots. The two scripture overlays have reading time. The five guide sections total 20:54, two seconds short of the reported read. Both figures are preserved below.
- **Dialogue.** All 68 cues in script order. Each spoken shot allows at least 150-wpm reading time plus 0.35 s per `/` and 0.9 s per `//`, rounded up to whole seconds. Run each voice continuously across cuts within a line. Check against the recorded performances before locking picture.
- **`lip_sync`.** 68 shots, 3:54 of picture. The road voice at 04-100–102 stays O.S. Samuel’s 10:8 at 04-163–166 is the Ep 2 recording over Saul at Gilgal. No Ramah picture. Samuel speaks the verdict himself.
- **Cards.** 26 place and time cards, small at bottom left in the first shot’s notes. The title is 04-012. Hold 13:8 over the empty road at 04-251 for 10 seconds and 13:22 across 04-333–334 for 20 seconds. The reconstruction cards are 04-383–385 and the end card is 04-387.

## Shots per act

| Act | Shot IDs | Shots | Plan | Guide read |
|---|---|---:|---:|---:|
| Cold open and title | 04-001–012 | 12 | 0:45 | 0:48 |
| Act 1, The Post | 04-013–132 | 120 | 6:05 | 6:08 |
| Act 2, As the Sand | 04-133–251 | 119 | 6:41 | 5:52 |
| Act 3, The Offering | 04-252–356 | 105 | 6:42 | 5:57 |
| What’s Real and end card | 04-357–387 | 31 | 2:37 | 2:09 |
| **Total** | | **387** | **22:50** | **20:56** |

## The count and the watch

- At 04-024 the elder knots one long cord for every ten chosen. Add groups at 160. Jonathan steps out of the file at 181. Undo knots at 182, 184 and 247. Tie off at 300. Saul winds the cord once and closes the elder’s fingers on it at 308. The elder rides last with it at 315.
- Keep the farmer’s short cloak tie separate. Saul holds the roll at 205, then ties it himself at 230. The mattock goes from dull to sharp to nicked. The entire file leaves. Keep the farmer out of the supper group.
- The deserter gives Jonathan the sling at 174. Jonathan picks it up again at 192, hands it to Saul at 219 and leaves it on the rock at 249. Its return to Jonathan between watches happens off screen. Match Kish’s larger waterskin at 130–132 and 312–313.
- At Geba keep 077–082 at real speed, close on Jonathan’s face and the youth’s back. One shout, the fire kicked over, no music or wound insert. Bind Jonathan’s right hand before the road cry. Both fleeing men keep their spears. Only Saul and Jonathan carry swords. The smith’s short sword stays on the rack.
- Cut straight from hand to smoke at 002–003 and 261–262. Never show the killing. Return to the opening grade on the hand in Act 3. The hiss gives way to hooves. Jonathan hears them first. Match Saul’s bow before Samuel dismounts. The mantle slips at 280 and stays on the second try at 291–292.

## Sources and GPU

- **355 still→i2v**, 25 title cards or graphics and 7 maps. 261 V-safe shots. Blender supplies layout references. Use the Ep 3 realism block with the Look v2 finish from show-look §9.8, sharp and matte with faint haze and no grain.
- **73 Short candidates** across six cuts. “What have you done?” (001–011), “Still light.” (049–058), “Carry it for me” (068–086), “Who is binding your sheaves?” (201–214), “Near six hundred, my lord” (298–308) and two swords (327–334). Reframe the wider setups for vertical delivery.
- At four candidates per still and eight seconds each, allow about 3.2 GPU hours for stills before reuse. Video needs 370 five-second windows before reuse. No renders queued by this list.

## Sets and Blender cameras

**70 shots use 34 named cameras.** The other **285 picture rows** leave `blender_camera` blank and specify the set and coverage to build in `notes`. Repeated reverses and inserts can share setups. Counts below are shots. Use the full object names in the CSV.

| Place | Shots | Existing cameras used | Shots needing cameras | Coverage to build or dress |
|---|---:|---|---:|---|
| Gibeah hill, roof and lane | 35 | P1 town, R1 roof, L1 lane | 32 | Kerb, choosing line, cord, mattock, roof reverse, camp fires and northeast sight line to Geba |
| Kish’s compound and gate | 10 | G6, G8 and 03-006, 010, 011, 018 | 4 | Sleeping child, kiss, weighing the skin and matching straps |
| M, Geba, pass, Benjamin and Michmash | 110 | G1 post, M1 stone, A1 rim, A2 camp, E1 officer, P1 across, P2 between crags, K1 host | 98 | Coping and yard, shield, cave and cistern, runner and horn, crossing reverses, scout, supper, both belts, north rim, torch line, boots and shield slot |
| S, smith’s yard | 20 | S1 waiting, S2 palms | 18 | Bellows, stone, rack, balance, purse and face reverses. Add sea haze in light |
| R, Beth-horon road | 5 | R1 west | 3 | Files, carts and teams at road level, compressed dust column |
| Jordan ford | 5 | F1 chain, F2 channel, 03-161 | 1 | Wife’s grip on belt. Relight eastward crossing for day |
| Gilgal | 163 | G1 ring, G2 Samuel, G3 Saul, 03-210, 212, 222, 223, 225, 226, 230, 232 | 122 | West road, watch rock, counting stone, file, cloak, altar reverse, donkey, mantle, close verdict and hand inserts. Thin camp daily |
| Ascent from Gilgal | 7 | Benjamin terrain | 7 | White switchback, walking pair, skin and rear donkey |

Gibeah uses `gibeah_hill_of_god.blend` and `gibeah_kish_compound.blend` with the numbered gate coverage in `gibeah_hill_of_god_ep03.blend`. The ford and ring use `ep03_new_sets.blend` and the numbered coverage in `ep03_new_sets_ep03.blend`. Clear the earlier blocking and weather before reuse.

Use the Q-406 build of `ep04_michmash_pass.blend` for M, S and R. It includes the palms, both stone positions and Saul’s occupied and empty camp. Hold the real terrain separation. At 090 the post is hidden and smoke clears the skyline. Looking west at 109, bright Bozez is right and shaded Seneh left. Keep the pomegranate watch for Ep 5. The torches stop on Bozez, below the camp in Jonathan’s view.

## New faces (Q-103/Q-105)

| Who | Shots | Match |
|---|---:|---|
| Elder of Bezek | 15 | Ep 3’s lean old counter, one coil |
| Farmer of Gibeah | 20 | Broad and sunburnt, mattock and purse |
| Philistine smith | 6 | Clean-shaven, leather apron |
| Bellows boy | 1 | Short kilt, two hide sacks |
| Philistine sentry | 2 | By the fire with the round shield |
| Philistine officer | 8 | Upright reed strips on a band, peg to pass |
| Philistine scout | 4 | Dusty kilt, round shield |
| Runner from Geba | 2 | Sweating after the climb |
| Straggler | 4 | First to kneel at Gilgal, road-grey cloak |
| Israelite scout | 6 | Winded on the north ridge, reports three bands |
| Man of Israel | 3 | Match 03-161, same sling wrist, son on shoulders |

Use Saul’s war-king and Jonathan’s Michmash stages at the start of their age ranges. Keep the armourbearer’s right-cheek mole and stocky build. Ahinoam wears household wool and is **not pregnant**. Michal needs a two-year-old reference using the family eyes and hair. Her cast file gives the age but only older portrait stages. Keep the toddler on the hip at the roof and asleep at the gate.

## What’s Real

Keep the Hebrew intact, retain the question mark at Gilgal and distinguish the post reading from the invented stone. Show both chariot readings. Source and credit the later PYM weight and both blades with verified museum dates and sites. The yard uses an unmarked weight.
