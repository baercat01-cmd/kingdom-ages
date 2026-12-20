# S1 Ep 6: shot list summary

Shot list: `ep06-shots.csv` (UTF-8, one row per shot, the same 20 columns as Eps 2?5). **To Obey, season finale, script Draft 2, 2026-12-20.** Based on `ep06-script.md`, `ep06-continuity.md`, E06-01?22, the cast files and the Blender sets. Draft for Cody?s review (Q-603).

- **Scope.** 1 Samuel 15:2?35, picking up the interrupted command from Ep 5, with 16:1 over black. The first dawn at Gilgal returns after the robe tears. What?s Real and the Season 2 end card close the episode.
- **Rows.** 358 consecutive IDs, 06-001 through 06-358. **357 shots in either cut.** Use 293 for YT or 294 for UNCUT. Both last four seconds and rejoin on black at 295.
- **Runtime in the plan is 20:50.** Both cuts reach **20:00** with 50 seconds to spare. Neither reaches **22:00**. The gap is **1:10**. Drama with title runs **18:13**. What?s Real adds **2:37** including the ten-second end card.
- **Draft 2 guide read.** E06-22 reports 18:54, with action timed as silent beats. The plan runs **1:56 longer**. Act 1 adds 1:30 for the household, the last knot, the boys clearing the bank, the ewe and the changing watch. Act 2 saves 17 seconds with Carmel under the messenger. The five guide sections add to 18:52, two seconds below the reported total.
- **Dialogue.** All 53 cues in script order. Allow 150 wpm plus 0.35 s per `/` and 0.9 s per `//`, rounding up each fragment. Carry delivery across edits and check against the performances at lock.
- **`lip_sync`.** 93 rows, 6:12, covering 38 on-camera cues. Keep the messenger?s full 16-second sync take at Ramah from 182 under the three Carmel inserts at 183?185. Their prompts describe the covering picture. Agag enters on the pickup at 290. Cody voices narration and both words from God. Drop all other sound at 168?170 and 322?324. Keep the speaker unseen and bring in each KJV card only after the voice ends.
- **Cards.** Twenty small bottom-left cards at 001, 012, 025, 039, 056, 067, 094, 119, 145, 165, 177, 180, 183, 188, 193, 286, 296, 307, 311 and 321. Title at 011. KJV at 022, 171, 258 and 325. What?s Real at 327, reconstruction cards at 353?355, end card at 358.

## Shots per act

| Act | Shot IDs | Rows | Shots per cut | Plan | Guide read |
|---|---|---:|---:|---:|---:|
| Cold open and title | 06-001?011 | 11 | 11 | 0:43 | 0:42 |
| Act 1, Telaim | 06-012?164 | 153 | 153 | 7:46 | 6:16 |
| Act 2, The Bleating of the Sheep | 06-165?220 | 56 | 56 | 3:07 | 3:24 |
| Act 3, The Robe | 06-221?326 | 106 | 105 | 6:37 | 5:58 |
| What?s Real and end card | 06-327?358 | 32 | 32 | 2:37 | 2:32 |
| **Total** | | **358** | **357** | **20:50** | **18:54** |

## The voice, the rope and the robe

- Start a step warmer on the Ep 5 kerb at 012. Restore the present grade at 193. Follow Draft 2 where the continuity sheet differs. The elder ties one last knot and puts the cord away. The farmer keeps the borrowed knife. Match his short cloak knot to 04-230 and 05-341. He meets Saul?s eye on ?the people? at 239.
- Show ordinary life in the city through 100. At 101 move six metres down into the wadi. Stay below the lip through 115, even for 15:8. Hear the destruction through the boy?s hands. Cut to other days on the road only after ?sword.? Show no killing, wound detail or animal slaughter.
- Keep Agag?s hands bound from capture onward. The rope changes keepers at the fire and again at the palm. Jonathan opens a way out at night and offers to take him to Samuel at Gilgal. Saul chooses to keep him in sight both times.
- Samuel?s cream robe is intact until Saul catches the corner at 263. Tear through the narrow dark-red woven band at 264. Match 003 and 287. Keep one side torn and unrepaired thereafter. Saul holds the strip against the altar, tucks it away at the fork and has it in his fist again on the roof.
- Hand Samuel the same borrowed sword twice. End YT on Agag?s face in silence. Cut UNCUT on the first stroke at human distance, before contact. Both men later climb west together, far apart. Samuel takes the northern track. From Gibeah look north 3.5 km to a single light at Ramah.

## Sources and GPU

- **315 still?i2v**, 38 title cards or graphics including black holds, 5 maps. 276 V-safe rows. Use Look v2, sharp and matte with faint haze and no grain.
- **54 Short candidates** in six cuts. ?Surely the bitterness of death is past? (001?010), ?She has two? (121?138), ?Then what is this bleating of sheep?? (208?213), ?To obey is better than sacrifice? (242?246), the tear (262?270) and 16:1 (321?326). Reframe wide rows for vertical delivery.
- Before reuse, four candidates per still at eight seconds each give 2.8 GPU hours. Video takes 325 five-second windows. Reuse two seconds of 02-004 at 177. Match Samuel?s empty hand on either side. No renders queued.

## Sets and Blender cameras

**109 picture rows use 40 named cameras.** The other **206** leave `blender_camera` blank. The Blender notes give Q-604 the place, lens, framing and action. Counts include both alternates. Reuse angles between takes and clear earlier blocking.

| Place | Rows | Existing cameras used | Rows needing cameras | Coverage to build or dress |
|---|---:|---|---:|---|
| Gilgal G and descent | 116 | G1?G3, 03-208, 218, 223, 225, 243, 245, 04-195, 221, 266, 270, 271, 273, 274, 277, 287, 290, 309 | 37 | Staff and rest on descent, pens, palm, rope, farmer in depth, hem, altar, captive and guards |
| Gibeah hill | 12 | 05-386, 387, 395?399 | 0 | Match the west kerb and reset the choosing line |
| Saul?s inner room and roof | 24 | R1, R2, R4, R5, R6 | 17 | SaulH threshold, lamp, basket, cloth and locked north view |
| Telaim | 28 | ? | 28 | Build dry bed, rise, counting rock and file fire. Borrow the Bezek counting layout |
| K, Amalek and Kenites | 49 | K1, K2 | 46 | Standing tents, anvil, departure, households and low angles in bed |
| Negev | 49 | ? | 49 | White road, well, flock lanes, hillside camp and fire |
| Ramah and path | 21 | R1, R2, R8, R8b, A3 | 14 | Lamp, knees, hand, robe and messenger single at the house gate |
| C, Carmel | 5 | C1 | 4 | Rollers, ropes, road check and lift |
| Ridge fork | 11 | ? | 11 | Continue the western climb into two tracks and cover both departures |

Use `ep03_new_sets.blend` station G with numbered coverage in `ep03_new_sets_ep03.blend` and `ep03_new_sets_ep04.blend`. Reverse the walk in 04-309. Draft 2 has no ford crossing. Keep station F out.

Match `gibeah_hill_of_god_ep05.blend` at the opening command. Use `gibeah_kish_compound.blend` for the house and the roof coverage in `gibeah_hill_of_god.blend`. Replace the lamp at R6 with the strip. Use `ramah_samuel_house.blend` for Samuel?s room and compound gate and `ramah_high_place_and_path.blend` for the oil.

In `ep05_ep06_sets.blend`, K1 is on the bank. Use K2 down in the bed. Hide `K_kenites_leaving` until the tents come down. Keep the stele horizontal until 186. C1 sees the finished 2.5 m stone on its fieldstone base.

## New faces (Q-103/Q-105)

| Who | Rows | Match |
|---|---:|---|
| Elder of Bezek | 7 | Lean old counter from Ep 5, empty hands at Gilgal |
| Farmer of Gibeah and son | 15 and 17 | Broad sunburnt father with spear, wiry boy of sixteen with short curls |
| Scribe and soldier | 1 each | Young ink-stained hand with a reed, stocky spearman in russet |
| Kenite elder and two boys | 4 and 2 | Forked white beard, taller and shorter herdboys with goats |
| People of Amalek | 1 each | Eight-year-old milker, old herdsman by the fire, woman with the mat |
| Messenger | 5 | Dusty, cheerful southern runner, including three covered fragments |
| Servant?s infant | 3 | Same swaddle and basket throughout |

Agag has a cast file and 15 rows across both versions. Lock reference stills for his pointed beard, right mouth mark, gold earrings and indigo bands. He is bare-headed with a milk cup before capture. Give Saul first grey throughout the war-king stage, fresh tunic and mantle at Gilgal. Keep Jonathan?s fuller Michmash beard and Abner?s bent nose and right ear notch. Ahinoam is **not pregnant**. Match sleeping Michal to the Ep 5 toddler.

## What?s Real

Keep 15:3 readable through the answer. Source and credit the Mesha Stele photograph (Louvre AO 5066). Highlight lines 14?18 for eight seconds as a later Moabite comparison. Leave Havilah uncertain and Telaim approximate, with no route arrows. Pair *yad* with 2 Samuel 18:18 and separate the later Jewish reading from Esther?s own wording. Hold each reconstruction card for four seconds.
