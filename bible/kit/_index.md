---
id: kit/_index
type: kit-index
scope: Samuel–Saul era first (Iron Age I into early Iron IIA, c. 1100–1000 BCE); later eras add their own pieces
status: draft (Codex fact-check applied 2026-12-17: research/reviews/2026-12-17-codex-building-kit.md)
---

# The building kit

The standing sets the series is built from. Places (`bible/places/`) are **assembled** from these pieces on real terrain: Shiloh is terrain + sanctuary + pillared houses + storage; Gath is terrain + walls and gates + Philistine town houses + temple. Every piece is built once, in metres, in Blender, and reused everywhere, so a house in Ramah and a house in Gibeah obviously belong to the same world (`reports/Open source film pipeline tools.md`).

How a piece *looks on camera* follows `bible/style/show-look.md`. Who lives in it follows `bible/peoples/`. This layer says what was built, how big, of what, and how it ages.

## 1. The pieces (Samuel–Saul era)

| ID | Piece | Used by | Key scenes |
|---|---|---|---|
| `kit/pillared-house` | The pillared ("four-room") house, with oven, quern and loom | Israelites; also neighbours | Every village; Michal lets David down through a window (1 Sam 19:12) |
| `kit/hill-village` | How houses, courtyards, silos and paths make a village | Israelites | Ramah, Gibeah, Bethlehem, Michmash villages |
| `kit/threshing-floor` | The threshing floor and its tools | Everyone | Keilah raided (1 Sam 23:1); Ruth and Boaz (prelude) |
| `kit/water-and-storage` | Springs, cisterns, silos, storerooms, storage jars | Everyone | Saul meets the girls drawing water (1 Sam 9:11); hiding in pits (1 Sam 13:6) |
| `kit/presses` | Rock-cut wine presses and olive installations | Everyone | Gideon threshing in the winepress (Judg 6:11) |
| `kit/sanctuary` | High place, altar, standing stone, feasting hall, tent-shrine elements | Israelites | Samuel at the high place (1 Sam 9); Saul's first altar (1 Sam 14:35); Shiloh |
| `kit/walls-and-gates` | Town walls, casemates, gates, doors and bars | Canaanite and Philistine towns; fortified hill sites | David at the gate of Gath (1 Sam 21:13); Keilah (1 Sam 23:7) |
| `kit/philistine-town-house` | The Philistine urban house and street, with its hearth | Philistines | Gath, Ashdod, Ekron scenes |
| `kit/philistine-temple` | The Philistine temple | Philistines | Dagon at Ashdod (1 Sam 5); Saul's armour (1 Sam 31:10) |
| `kit/tents-and-camps` | Goat-hair tents, herders' camps, army camps | Herders, Amalekites, armies | Saul asleep in the camp (1 Sam 26:7); the Amalekite feast (1 Sam 30:16) |
| `kit/smithy` | Forge, bellows, anvil, whetstones | Philistines; travelling smiths | No smith in Israel (1 Sam 13:19–21) |
| `kit/graves` | Pit graves, cave tombs, the family tomb | Everyone | Samuel buried at Ramah (1 Sam 25:1); Saul's bones under the tree at Jabesh (1 Sam 31:13) |

Place-specific buildings (Shiloh's sanctuary compound, Saul's house at Gibeah, Dagon's temple at Ashdod) live in their place files and are built *from* these pieces.

## 2. Shared rules

### 2.1 Units and scale
- **Everything in metres.** The text's **cubit** is about 0.45 m for the common cubit [PLAUS: standard reconstruction; a longer "royal" cubit of about 0.52 m also existed; Exodus doesn't say which applies]. When a verse gives cubits, the file gives both.
- **Scale figure:** every Blender scene has a 1.65 m figure in it (the working adult male height in `bible/style/show-look.md` §5.1), and a donkey (about 1.0–1.2 m at the shoulder [DRAMA: no Saul-era sample]). Doors, ceilings and room widths are checked against them.
- **Measured vs chosen.** A dimension is only a measurement when it names an excavated site. Every other number (door sizes, ceiling heights, roof build-up, tents, graves) is a **production choice** `[DRAMA]` kept inside what excavations allow. A place file picks its own values and records them.
- **Bare `[PLAUS]` tags** in kit files rest on the excavation evidence listed in that file's §2 ("What archaeology says").

### 2.2 The materials library (one Blender material each)

| Material | Where | Look |
|---|---|---|
| **Fieldstone** (local limestone in the hills; **kurkar** sandstone on the coast; unshaped or roughly shaped) | Foundations, walls, terraces, silo linings | Grey-cream, weathered, lichen on old exposed faces, mud mortar in the joints [PLAUS] |
| **Mudbrick** | Upper walls in the hills; whole walls on the coast and in towns | Sun-dried, straw-tempered, the colour of the local earth (red-brown in the hills, sandy-brown on the coast), plastered over; brick sizes vary by site [PLAUS] |
| **Mud plaster** | Wall faces inside and out | Smoothed by hand, cracked, re-plastered in patches; soot-darkened near hearths |
| **Lime plaster** | Cistern linings, some floors, better buildings | Harder, whiter, smoother [PLAUS] |
| **Packed earth** | Most floors, the roof's top layer | Trodden smooth, darker where wet |
| **Cobbles and flagstones** | Aisles where animals stand, some courtyards | Rough, uneven, dung-stained [PLAUS] |
| **Timber** | Roof beams, door leaves, posts | Local oak, terebinth, pine in the hills; sycomore grows in the lowlands [DOC: 1 Kgs 10:27] and its use for beams is inferred [PLAUS]. **Cedar is imported and elite:** charred cedar from the Philistine temple at Tell Qasile [PLAUS: A. Mazar]; Hiram sends David cedar [DOC: 2 Sam 5:11]; Solomon's buildings [DOC: 1 Kgs 5:6]. Never in hill-village houses |
| **Reeds, branches, brushwood** | Roof layers, fences, animal pens | Visible from inside the ceiling between beams |

### 2.3 Ageing states (every piece has all five)
1. **New**: crisp edges, fresh plaster, pale timber. Rare in a village; use for a new altar [DOC: 1 Sam 14:35 Saul's first altar] or a new cart.
2. **Lived-in** (default): patched plaster, worn thresholds, soot, a dung-smeared aisle, things stored everywhere.
3. **Old**: sagging roofs propped up, stones shifted, plaster gone in patches, weeds on the roof.
4. **Burned**: the destruction look: blackened mudbrick turned red and hard by the heat, collapsed roofs, smashed jars spilling grain [PLAUS: destruction layers, e.g. Shiloh]. Only where the story burns a place.
5. **Ruined**: years after: walls standing to knee or waist height, filled with soil and stones, grass and thistles. For places the narrator visits "today" use **real photographs**, not this state (show-look §2.6).

### 2.4 Building in Blender
- **Modular:** each piece is built as parts (wall runs, corners, pillars, doorways, roof sections) so a place can vary the plan without new modelling.
- **One origin and orientation rule:** pieces are modelled with the main doorway facing −Y (south in the place's terrain) so they drop into place files consistently; the place file rotates them to their real orientation.
- **Render passes:** depth and line passes for Wan VACE; a clay pass for checking scale (show-look §2.7, §9.5).
- **Reference stills:** each piece gets approved photoreal stills in each ageing state, fed to VACE with the passes, so surfaces stay consistent from shot to shot.

### 2.5 Era rule
These pieces are right for **Iron I into the early Iron IIA**. The Iron I/IIA boundary is debated, so David's early years use the same kit, changing gradually [PLAUS: era-context §1.3]. Solomon's cedar, ashlar and monumental gates belong to later kit pieces, written when production gets there.

### 2.6 Shared prompt language
Add to the global suffix (show-look §9.2) whenever a building is in frame:

> rough fieldstone foundations and lower walls, sun-dried mudbrick upper walls with cracked mud plaster, flat roofs of wooden beams, brushwood and packed clay, small dark doorways, packed earth underfoot

Never in a positive prompt: marble, columns as decoration, arches, domes, glass windows, tiled roofs, chimneys (show-look §9.1, §9.3). (Mudbrick arches did exist in Canaan centuries earlier, e.g. the Middle Bronze gate at Tel Dan [PLAUS], but none of our Iron I sets uses one; Roman, Gothic and monumental arches are always wrong.)

## 3. Open questions
- Decided (Cody, 2026-12-18): Gibeah (Tell el-Ful) is a modest hilltop village with one large pillared house for Saul's family. No fortress.
- Decided (Cody, 2026-12-18): a potter's workshop and kiln piece for the Philistine cities is built later, only if a scene needs it.
