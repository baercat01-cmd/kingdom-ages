---
id: set/ep03-new-sets
type: set
place: "place/bezek (Kh. Ibziq); the Jordan fords; place/gilgal (our reconstruction near Kh. el-Mafjir); a hill village of Ephraim (unlocated)"
built_from: [terrain (`land/gilead-and-jabesh`, `land/jordan-valley-gilgal-jericho`), kit/threshing-floor, kit/hill-village, kit/sanctuary (field altar)]
residents: [Saul, Samuel, Jonathan, the messengers of Jabesh, the men of Israel and Judah, an old man of Ephraim, Joel and Abiah]
episodes: [S1E3 (script draft 1): Bezek Day J5–J6, the ford Night J6, the threshing floor Day J4, Gilgal Day J9]
scale: "Bezek hilltop about 700 × 550 m (38 ha); the ford 24 m wide, 1.2 m at the deepest; Gilgal's ring 18 m across; the threshing floor 12 m"
status: proposed (2026-12-19, E03-12)
---

# Set: Episode 3's new places (1 Samuel 11:7–12:25)

Four stations in one Blender file for the places Ep 3 adds; Gibeah and Jabesh are Ep 2's files. The script is draft 1 (`seasons/season-1/ep03-script.md`); cameras here are layout cameras for its key moments, and the full shot list comes after the table read and the draft 2 pass (`WORK-QUEUE.md` Q-302, Q-306).

## 1. What the text gives us

- "He numbered them in Bezek; and the children of Israel were three hundred thousand, and the men of Judah thirty thousand" [DOC: 11:8].
- The march and the attack "in the morning watch" from three companies [DOC: 11:11]; the crossing is implied by the geography (Bezek west of the Jordan, Jabesh east) [PLAUS].
- The oxen pieces sent "throughout all the coasts of Israel by the hands of messengers" [DOC: 11:7].
- "Let us go to Gilgal, and renew the kingdom there… and there they sacrificed sacrifices of peace offerings before the LORD"; Samuel's farewell; "Is it not wheat harvest to day?"; thunder and rain [DOC: 11:14–12:25].

## 2. What we build on

- **Bezek = Khirbet Ibziq**, ~460 m, on the west-bank hills above the Jordan valley opposite the Wadi Yabis; about 27 km straight to Maqlub [PLAUS: `land/gilead-and-jabesh`]. A broad hilltop with a steep eastern fall; across the valley, the wall of the Gilead hills.
- **The numbers:** the hilltop (38 ha) could hold 330,000 men standing at 1 m² each [check]; What's Real raises *'elef* as a unit [PLAUS]. The set shows groups by tribe and town, not a carpet of men.
- **The ford:** fords ("passages") were used at low water [DOC: Judg 3:28; 12:5–6; PLAUS: easier at low water]; in June the river is well below the spring flood. Our ford: 24 m across, chest-deep (1.2 m) at the deepest: an average man (1.65 m) is chest-deep, a short man's shoulders stay out, Saul stands there [check]. Tamarisk and poplar thicket on both banks, open at the landing [PLAUS: the Zor].
- **Gilgal:** as `land/jordan-valley-gilgal-jericho` §Our Gilgal: an open assembly ground on the Ghor, **a ring of twelve shoulder-sized stones** (Josh 4:20; their survival and the ring are our reconstruction), an altar, palms by a spring, the marl badlands, the wall of Moab across the river [PLAUS/DRAMA]. In June the valley fields are stubble (E03-11).
- **Samuel's rise:** a low earth rise (0.8 m) at the ring's east edge, so the crowd west of the ring can see him [DRAMA; check from 74 m]. The storm comes up behind him over Moab.
- **The threshing floor:** a round beaten floor 12 m across with a stone kerb, on the edge of a hill village [PLAUS: `kit/threshing-floor`]; the old man's house 13 m away.

## 3. Plan

Sheet coordinates: x east, y south; stations 5 km apart down the page.

| Station | Origin | Pieces | Stand-ins |
|---|---|---|---|
| B: Bezek | (0, 0) | Hilltop 700 × 550 m; the brow at x 345 facing east; the Gilead hills 25 km east | 13 groups of men; an elder counting men past him by tens; Saul; Samuel on a donkey; on the brow, Saul, Samuel and the two messengers |
| F: the ford | (0, 5000) | River 24 m wide along y; bed 1.2 m below the water at the centre; thickets on both banks | A chain of 15 men across at 2.2 m; Saul at the deepest point; Jonathan on the far bank pulling men out |
| G: Gilgal | (0, 10000) | Ring of 12 stones (0.7 × 0.6 m, 0.75–1.0 m high) 18 m across; altar 16 m east; palms and spring 150–260 m west; marl knolls east; the Moab wall 15 km east | Samuel on his rise at the ring's east edge facing west; Saul among his men; Joel and Abiah; 220 people |
| T: threshing floor | (0, 15000) | Floor 12 m across with a kerb; the old man's house; four other houses | Jonathan bending over the bundle; the messenger; the old man; seven villagers |

## 4. Light

| Scene | Light |
|---|---|
| Bezek, Day J5 | Hot, hazy midday (az 180°, el 70°) |
| Bezek brow, Day J6 morning | Early light from the east over Gilead (az 75°, el 15°) |
| The ford, Night J6 | No torches: a half moon low in the west (az 250°, el 25°) [DRAMA: the march needs some light; the script's "no torches" stands] |
| Gilgal before the storm | Valley afternoon (az 250°, el 40°) |
| Gilgal in the storm | Overcast from the east, dark over Moab |
| The threshing floor, Day J4 | Mid-morning (az 110°, el 50°) |

## 5. Cameras (layout)

| Camera | Scene | Lens |
|---|---|---|
| B1_bezek_muster_ws | The muster | 35 |
| B2_counting_by_tens | The counting | 35 |
| B3_samuel_arrives | Samuel arrives; "You sent my name with the oxen" | 50 |
| B4_brow_answer_toward_gilead | "Tomorrow, by the time the sun is hot" | 35 |
| F1_chain_across_the_ford / F2_saul_in_the_deepest | The crossing | 28 / 50 |
| G1_gilgal_ring_ws / G2_samuel_from_the_people / G3_whose_ox_saul / G4_sky_over_moab_behind_samuel | Gilgal | 35 / 85 / 50 / 28 |
| T1_threshing_floor_faces / T2_old_man_from_gibeah | "From Gibeah?" | 35 / 50 |

## 6. Blender build note

`blender/sets/ep03_new_sets.py` builds `ep03_new_sets.blend`. Collections: `SET_ground` (always on), `B_bezek_muster`, `B_brow_answer`, `F_ford_chain`, `G_gilgal_farewell`, `T_threshing_floor`. Checks: Bezek's area against the text's number; the brow's view to Gilead; the ford's depth against chest and shoulder heights; Samuel in sight from the back at Gilgal; the old man's house near the floor. Previews `blender/previews/ep03_*.jpg`; CPU light studies in `blender/previews/light/`.

## 7. AI prompt block (stills)

> Gilgal in the Jordan valley below sea level, Iron Age I, c. 1038 BCE, early summer afternoon: a wide open ground of dry stubble, a ring of twelve weathered shoulder-high fieldstones, a field altar of rough stones with smoke going straight up, thousands of Israelite men and women in undyed wool round it, date palms by a spring behind them, pale grey marl badlands, and across the valley the high wall of the Moab hills under a darkening storm sky. An old man in a cream mantle stands on a low rise at the edge of the stones. {GLOBAL SUFFIX}

**Avoid:** a temple, a stone circle like Stonehenge (lintels, huge stones), green fields at Gilgal in June, lightning bolts, light beams.

## Decisions (2026-12-19)

- **E03-12: the four new Ep 3 places as above** (decided on the criteria, reversible): Bezek a broad hilltop with a steep eastern fall; the ford chest-deep at 1.2 m in June; Gilgal's twelve stones in a ring 18 m across with Samuel on a low rise at its east edge, the storm coming over Moab behind him; the threshing floor 12 m across. Runner-up for Samuel's place: on the altar's platform; rejected because the altar stands for the peace offerings and he speaks to the people, not over the sacrifice.
- **A half moon over the night crossing** (decided, reversible): the text gives the morning watch, not the light; with no torches, men crossing a river need some moon.
