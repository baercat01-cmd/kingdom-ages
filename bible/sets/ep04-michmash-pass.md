---
id: set/ep04-michmash-pass
type: set
place: "place/geba (Jaba', 664 m); place/michmash (Mukhmas); the Wadi Suweinit between them; a Philistine town's edge (unlocated)"
built_from: [terrain (SWP 1883 descriptions, modern coordinates), kit/hill-village, kit/tents-and-camps, kit/smithy]
residents: [Saul, Jonathan, the armour-bearer, Ahiah with the ephod, Saul's 600, the Philistine post at Geba, the outpost above the pass, the Philistine camp, a Philistine smith and his boy, Israelite farmers]
episodes: [S1E4 "Seven Days" (1 Sam 13): Geba's post, the caves, the end-hook look across the gorge, the smithy; S1E5 "The Cliff" (1 Sam 14:1–23): the pomegranate, the pass, the climb, the camp]
scale: "Geba to Michmash 2.3 km; the gorge 150 m deep at the pass; the two crags' faces 19 m apart; the camp about 330 × 260 m; the smithy yard 9 × 7 m"
status: proposed (2026-12-19, Q-402; built before the Ep 4 script, so the script may move things)
---

# Set: Geba, the pass of Michmash, and the smithy (1 Samuel 13–14)

Two stations in one Blender file (`blender/sets/ep04_michmash_pass.py`): **M**, one piece of country from Geba across the Wadi Suweinit to Michmash, holding every Ep 4–5 place the text puts there; **S**, a Philistine smithy. Built ahead of the Ep 4 script (`WORK-QUEUE.md` Q-401) because the text fixes these places; the cameras here are layout cameras for the moments the outline names, and the shot list adds the rest. Gilgal (Ep 4's waiting and the sacrifice) is Ep 3's file (`ep03_new_sets`, station G); Gibeah's town is `gibeah_hill_of_god`.

## 1. What the text gives us

- Jonathan "smote the garrison of the Philistines that was in Geba" [DOC: 13:3]; the Philistines camp "in Michmash, eastward from Beth-aven" with chariots, horsemen and "people as the sand" [DOC: 13:5]; raiders go out in three companies [DOC: 13:17–18].
- The people hide "in caves, and in thickets, and in rocks, and in high places, and in pits" [DOC: 13:6].
- "There was no smith found throughout all the land of Israel"; the Israelites go down to the Philistines to sharpen share, coulter, axe and mattock, for a *pim* [DOC: 13:19–21]. Only Saul and Jonathan have sword and spear [DOC: 13:22].
- Saul "tarried in the uttermost part of Gibeah under a pomegranate tree which is in Migron", about 600 men with him, Ahiah wearing the ephod [DOC: 14:2–3].
- "Between the passages… there was a sharp rock on the one side, and a sharp rock on the other side: and the name of the one was Bozez, and the name of the other Seneh. The forefront of the one was situate northward over against Michmash, and the other southward over against Gibeah" [DOC: 14:4–5].
- The outpost sees them: "Behold, the Hebrews come forth out of the holes"; "Come up to us"; Jonathan climbs "upon his hands and upon his feet"; about twenty men fall "within as it were an half acre of land" [DOC: 14:11–14].
- "The watchmen of Saul in Gibeah of Benjamin looked; and, behold, the multitude melted away" [DOC: 14:16].

## 2. What we build on

- **Geba = Jaba'**, 664 m, "a rocky knoll"; "on the north is a deep valley (Wady Suweinit)", olives west, north and south, rock-cut cisterns and caves [DOC: SWP 1883, quoted in Wikipedia "Jaba'"].
- **Michmash = Mukhmas**, about 2.3 km north-east of Jaba' (computed from the two villages' coordinates); "on the south a steep slope leads down to the great valley, Wadi es-Suweinit"; rock-cut tombs, figs, cisterns [DOC: SWP 1883, quoted in Wikipedia "Mukhmas"]. Its height is not in the sources read; we use about 600 m [DRAMA, bounded: it sits below Geba's knoll].
- **The pass** is "a broad place in the canyon where passage is easy" [PLAUS: bibleplaces.com "Michmash"]. **Bozez**, read as "shining": the sun-dried chalk face of the northern side gleams in the light from the south [PLAUS: Wilson, *Picturesque Palestine* (1881)]; **Seneh**, "thorny" or "the acacia" [PLAUS (debated): bibleplaces; Wilson].
- The depth of the gorge and the height of the crags are not in the sources read; ours are production choices (set decisions 1 and 2).

## 3. Plan

Plan coordinates: x east, y south, metres; z is height above sea level minus 500.

| Place | Where | What is there |
|---|---|---|
| Geba | knoll at (−650, 950), 664 m | 16 houses round the top; the **Philistine post** on the knoll's north-east shoulder: a fieldstone enclosure 18 × 12 m, two huts, 7 men (`M_geba_garrison`) |
| The south rim, "the uttermost part of Gibeah" | (−160, ~250), 620 m | the **pomegranate** on the brow; Saul, Ahiah with the ephod; 36 stand-ins for the 600 behind; a watchman on the brow 30 m east (`M_pomegranate_600`) |
| The caves | the gorge's south wall, x −260 to 40 | five dark cave mouths 40 m above the floor (`M_caves`) |
| The gorge | the wadi winds west to east; floor 470 m at the pass, falling east | walls 260 m wide away from the pass, 60 m wide at it |
| The pass | x 250 | **Bozez** (north wall, chalk, its face looking south) and **Seneh** (south wall, grey rock, thorn scrub), their faces 19 m apart; each a stack of blocks stepping back as it rises, a scramble on hands and feet rather than a sheer wall |
| The outpost | on Bozez's top and the plateau behind it | 8 Philistines at the brow over the gorge; a ring of stones 14 m across on the plateau, 0.27 ha of near-level field round it (`M_outpost`) |
| Michmash | (650, −950) | 14 houses |
| The Philistine camp | centred (560, −420), between Michmash and the pass | 56 tents in rows, 24 chariots picketed on the north side, men (`M_philistine_camp`) |
| The smithy (station S) | (0, 6000) | a brushwood roof on four posts against a town wall; a bowl hearth with glowing coals and a clay tuyère, two hide sack bellows, an anvil stone, a quench pot, a grindstone, a balance; the smith and his bellows boy (Philistines); five Israelite farmers waiting outside, each with a share or mattock (`S_smithy`, from `kit/smithy`) |

## 4. Light

- **Bozez** faces south: in daylight its chalk face is lit and pale; **Seneh** faces north and stays in its own shade. A camera in the gorge looking west sees one bright crag (north, right) and one dark one (left). This is the text's "shining" and it should hold in every still of the pass.
- The gorge floor is in shade for most of the day; the climb is lit from behind the climbers when the sun is high in the south.
- The smithy: daylight outside, the coals' glow under the brushwood roof (material `glow` for the light studies' emission).

## 5. Cameras (layout)

| Camera | Shot |
|---|---|
| P1_across_the_gorge_to_michmash | Ep 4 end hook: from the south rim across the gorge to Michmash and the camp |
| P2_between_the_crags | Ep 5: up the gorge floor between Bozez (right, bright) and Seneh (left, dark) |
| P3_up_bozez | Ep 5: from the foot of Bozez up its face to the men at the brow |
| P4_come_up_to_us | Ep 5: from the brow down to the two in the gorge (14:12) |
| G1_geba_post | Ep 4: the Philistine post at Geba from the village (13:3) |
| K1_philistine_camp_ws | Ep 4–5: the camp on the plateau |
| T1_watch_under_the_pomegranate | Ep 5: beside the tree, the watchman on the brow, the camp across the gorge (14:16) |
| S1_smithy_farmers_wait | Ep 4 end hook: the farmers waiting with their tools |
| TOP_pass | plan |

## 6. Blender build note

`blender -b --factory-startup --python blender/sets/ep04_michmash_pass.py -- --previews`: eight checks at first (eleven after Q-406, section 8), all pass. The first eight cover:
- the distance;
- 14:5: Bozez is north of the gorge and Seneh south;
- the depth of the gorge;
- 14:11: the outpost sees the two below;
- 14:8: in the gorge the two are hidden from the camp, blocked by Bozez;
- 14:16: the watchmen see the camp, 987 m away;
- 14:14: half an acre on top;
- the camp's size.

Previews: `blender/previews/ep04_*.jpg`. Staging collections are hidden by default; each preview shows only its own.

## 7. AI prompt block (stills)

> The Wadi Suweinit gorge between Geba and Michmash, Iron Age Benjamin c. 1050 BCE: a deep dry limestone canyon about 150 m deep, two rock crags facing each other across a narrow floor, the northern crag pale chalk shining in the southern sun, the southern crag grey and in shade with thorn scrub in its ledges, terraced hill country above, olive trees on the southern plateau, a small mud-plastered village on a rocky knoll

## Decisions (2026-12-19)

| # | Decision | Why |
|---|---|---|
| Set decision 1 | **One terrain, real distances:** Geba and Michmash 2.3 km apart with the gorge between; Geba 664 m, Michmash about 600 m, the floor 470 m at the pass, so the gorge is 150 m deep there. | The episodes cut between Saul at Gibeah, the gorge and the camp, and two plot points depend on sight lines (14:8 hidden, 14:16 seen); one terrain lets the build check them. The depth and Michmash's height are not in the sources read: chosen to sit between the plateaus and to read as a canyon, and flagged for the fact pass. |
| Set decision 2 | **The crags step back as they rise** (blocks of 6–9 m), faces 19 m apart, Bozez the taller and chalk, Seneh grey with thorn. | "Upon his hands and upon his feet" is a scramble, not a rope climb; the names give the look (Bozez "shining" from its south-facing chalk, Seneh "thorny"), both readings marked debated. |
| Set decision 3 | **The pomegranate on the south rim**, west of the pass, with the 600 behind it. | 14:2 puts Saul at "the uttermost part of Gibeah… in Migron"; Migron's site is disputed, and the outline places the scene at Gibeah. We put the tree where the watchmen can see the camp (14:16), which the build checks. |
| Set decision 4 | **The Philistine post at Geba** is a small walled enclosure with two huts on the knoll's shoulder, not a fort. | The text gives a *netsiv* (post, or an officer) and nothing more [DOC: 13:3]; a small post is what Jonathan's thousand could strike, and it leaves the word's meaning open for What's Real. |

## 8. Added after the Ep 4 script (Q-406, 2026-12-19)

The script (`seasons/season-1/ep04-script.md`, branch `claude/ep04-script`) moves none of the places above; it adds these, all in the same file:

| Addition | Scenes | Collection | What is there |
|---|---|---|---|
| The standing stone at the Geba post | A4 (upright), M1 (fallen) | `M_geba_garrison` / `M_geba_post_taken` | Waist-high (1.0 m) limestone between the two huts, a red cloth over its top (the script's *netsiv*, E04-05); after: the stone lying in the dust, the cloth beside it, 30 stand-ins for the 600 in and round the post. The post's walls and huts now stand in every phase (`M_geba_village`). |
| Saul's camp at Michmash | A4 | `M_saul_camp_michmash` + `M_saul_camp_rings` | 30 fire rings round the village and down toward the rim, six men at each; Saul on the north rim; the runner kneeling, just up from the gorge path |
| The same ground empty | G−2 | `M_saul_camp_empty` + `M_saul_camp_rings` | cold ash in the rings, a broken jar, a sandal; the Philistine officer at a ring; twelve Philistines coming over the ridge behind (north). Saul's camp and the Philistine camp are the same ground (centres 212 m apart; 13:5 "pitched in Michmash") |
| Palms at the smithy | A2 | `S_smithy` | seven date palms round the yard. **The sea haze is not geometry:** it is the light's and the AI pass's job, as with Ep 3's storm |
| The Beth-horon road (station R, y 12000) | G−3 | `R_bethhoron_column` | the ridge (about 600 m) falling 450 m west over 6 km to the plain; the road on the spur's crest; the column in single file, close near the camera, sampled further out (1,032 men, 58 carts, 60 chariots as stand-ins) |

**Set decision 5:** from the rim at Michmash (about 585 m), Geba's higher plateau hides the post itself; what Saul sees at A4 is the smoke, which shows above the skyline once it is 42 m up. The build checks this (pass mark 60 m). If a still needs the post itself in sight, the camera goes to the rim further east, not the terrain.

New cameras: `A1_saul_at_the_rim_to_geba`, `A2_saul_camp_round_michmash`, `E1_empty_camp_officer`, `M1_stone_in_the_dust`, `S2_smithy_palms_west`, `R1_bethhoron_road_west`. The build now runs eleven checks, all pass.
