---
id: set/beersheba-open-place
type: set
place: place/beersheba   # Tel Beer-sheba (Tell es-Sebaʿ), atlas/places.json; alternative Bir es-Sebaʿ
built_from: [kit/pillared-house (small houses), kit/water-and-storage (pits and silos), kit/tents-and-camps (fold)]
episodes: [S1E1 hearing 01-005 to 01-019; opening O15–O16]
scale: "open place about 30 × 30 m around the bench; the whole Iron I settlement under about 1 ha"
status: approved (Cody, 2026-12-19, E01-33, as proposed)
---

# Set: Beersheba, the open place (review of v10)

The hearing set already exists as a chain of blocking studies (`blender/sets/beersheba_hearing_v1`…`v10`, latest `v10_final.blend`, with `v10.md`). This file checks that set against what Beersheba looked like **in Samuel's day (c. 1038 BCE, `timeline/master-timeline.md`)** and lists the corrections. The hearing blocking, cameras, sight-line checks and timing are not touched.

**Verdict: v10 is already right on the big things.** It has no wall, no gate, no street grid, no four-room houses in rows, no horned altar and no well. It is missing the one thing that marks Iron I Beersheba on the ground: **pits and silos**. `beersheba_hearing_v11.blend` adds them, and a few other background pieces, at least 10 m from the bench and out of every camera-to-face line.

## 1. What the text gives us

- Samuel's sons Joel and Abiah are judges **in Beersheba**; they take bribes and pervert judgment [DOC: 1 Sam 8:1–3].
- Beersheba is the southern limit of Israel ("from Dan even to Beer-sheba") [DOC: 1 Sam 3:20].
- Abraham planted a **tamarisk** at Beersheba [DOC: Gen 21:33]; the wells of Abraham and Isaac are there [DOC: Gen 21:25–31; 26:23–33].
- Nothing about the town's form in Samuel's time. Hearings "in the gate" are the normal biblical picture [DOC: Ruth 4:1–11], but Iron I Beersheba had no gate (§2), so our hearing is in the **open place** of a small settlement (Joel's costume note, `cast/joel-son-of-samuel.md` line 67: "a simple settlement entrance or open meeting place"; REVISIONS §3).

## 2. What archaeology says (Tel Beer-sheba, early Iron Age)

- **Stratum IX** (12th–early 11th c.): no houses; large **pits**, some 6–10 m across, used as granaries and as dwellings (pit houses); abandoned, not destroyed [PLAUS: Herzog, *Beer-sheba II: The Early Iron Age Settlements* (1984); Herzog, *BAR* 6:6 (1980)].
- **Stratum VIII** (11th c.): **the first houses**, mudbrick walls on stone foundations; the pit dwellings still in use with raised floors [PLAUS: same]. **This is Samuel's Beersheba on the conventional dates.**
- **Stratum VII** (late 11th c.): a planned **ring of houses** whose back walls form a continuous outer line, Herzog's "first fortified settlement" (the enclosure is hedged in some summaries) [PLAUS: Herzog; `kit/hill-village` §2]. Its exact date relative to 1038 is uncertain: it may be just after our hearing, or around it.
- **Later (Iron II, Strata V–II):** the walled town with the gate, the planned oval street, four-room houses in rows, storehouses, the well outside the gate and the dismantled **horned altar** [PLAUS: the Tel Beer-sheba National Park guide (Herzog), `HANDOFF-ep01-sets-v1.md`]. **None of this belongs in Ep 1.**
- **Region:** Tel Masos, 12 km east, is the large Iron I site of the Beersheba valley (pillared houses, copper and coastal trade) [PLAUS: Fritz and Kempinski, *Tel Masos* (1983)]. Some argue it, not Tel Beer-sheba, was the region's centre then. Beersheba itself was a small place.
- **Identification:** Tel Beer-sheba is our working site (`atlas/places.json`); Bir es-Sebaʿ, by the wells in the old city of modern Beersheba, is the listed alternative. Either way the look is a small Iron I settlement on loess above the wadis, so the choice doesn't change the set.

## 3. v10 against the evidence

| Element in v10 | Verdict | Correction |
|---|---|---|
| Flat loess ground, low horizon | **Keep.** The site is a low rise above the junction of Nahal Beersheba and Nahal Hebron in a wide, flat basin | None. Don't add hills behind the bench |
| Stone bench, 2.44 × 0.51 × 0.44 m, free-standing | **Keep** [DRAMA]. No gate, so no gate benches; a bench at the edge of the open place is a fair stand-in | Joel's cushion only (REVISIONS S1) is a costume/prop change, not a set change |
| Two small houses (3.8 × 3.0 m, walls 0.34 m, fieldstone socle 0.45 m, mud plaster to 2.2 m, flat roofs) | **Keep.** Mudbrick on a stone foundation is exactly Stratum VIII | Optional, later: thicker walls (0.5 m) read better in close shots. Not done in v11 because it would move geometry the sight-line checks use |
| No wall, gate, street, altar, well | **Correct.** | Keep it that way in every AI pass (prompt negatives below) |
| No pits or silos | **Missing** | **v11 adds** three big pit hollows (6–8 m across, rims of earth and stone), five small stone-lined silos with lids, an ash patch from an outdoor hearth |
| No animals' place for petitioners who walked a day | **Missing** [DRAMA] | **v11 adds** a dry-stone fold 12 m across at the edge of the open place (the landowner's and the farmer's donkeys) |
| No trees | **Missing** | **v11 adds** three tamarisks on the wadi side, well behind the bench [DOC: Gen 21:33 for the tree at Beersheba; PLAUS: tamarisk is native to the basin]. First placement read as a dome on the west house from 01-005; moved |
| Sun 158° / 68°, "provisional" | **Keep.** Late April at 31.25° N, that is about 11:30 solar time (noon elevation about 72°) [PLAUS: solar geometry]. Honest noon suits the scene. **Changed 2026-12-26 (E01-101):** late sun, bearing 250°, 18° high | None |
| Ring of houses (Stratum VII) | **Not in v10. Runner-up, not added** | See Decisions |

## 4. What v11 does

`blender/sets/beersheba_hearing_v11.py`, run on `v10_final.blend` in background Blender, adds one collection, **"v11 • Iron I dressing (Strata IX–VIII)"**, and saves `beersheba_hearing_v11.blend`. Nothing in v10 is moved, deleted or re-keyed. Two checks run and must pass:

- nearest new object to the bench centre: **10.6 m** (limit 9.5 m);
- ray casts from all 15 `01-` cameras to all 12 heads at 8 frames across the take: **0** blocked by a v11 object.

Previews: `blender/previews/beersheba_v11_*.jpg` (Workbench, 960 × 540). The pits and silos are flat and barely read at eye level, which is right: they are ground texture for wide shots and the AI pass, not set pieces.

## 5. Prompt language for the AI pass

> A small open meeting place in an unwalled Iron Age I settlement at Beersheba c. 1040 BCE, flat pale loess ground, a few small flat-roofed houses of mudbrick on low rough stone foundations, wide shallow pits and small stone-lined grain silos with stone lids in the trodden ground, a dry-stone animal fold, a few feathery tamarisk trees, a low flat horizon, high noon sun

**Avoid:** city wall, gate, gate towers, paved street, rows of four-room houses, ashlar, horned altar, stone well-head, plaza, colonnade, dome.

## 6. Open questions for Cody

**Settled 2026-12-19 (E01-33, approved as proposed):** scattered Stratum VIII houses. (2026-12-20: v12, the whole village, now built: §7, E01-57.)

1. **Ring of houses (Stratum VII) or scattered houses (VIII)?** We keep VIII (scattered houses and pits). If you'd like a stronger silhouette behind the bench, a curved line of joined house backs is defensible but its date is uncertain.
2. **Thicker house walls** for close shots: a geometry change for whoever owns the hearing study next (v12), with the sight-line checks re-run.

## 7. The whole village (v12, Cody 2026-12-20): the plan of record

Cody: "we need to have the whole set layout and then where each of the scenes take place in the overall set and village ... when we zoom in on it ... there's stuff happening. It's recognizable." Everything Beersheba in Ep 1 (P12 from above, O15 arrival, the hearing, the four men leaving) is now made from **one** build: `blender/sets/beersheba_village_v12.py` → `beersheba_village_v12.blend`. Labelled plan: `blender/previews/beersheba_v12_Plan-village-labelled.jpg`. The hearing set (v11) inside it is unchanged; both checks pass (nearest new object 10.3 m from the bench; 0 of 15 cameras × 12 heads × 8 frames blocked).

**The numbers (what the evidence supports, gaps filled to its ceiling):**
- **Size:** about 20 households, roughly 120–200 people [PLAUS: ~200–250 people per built hectare (Broshi and Gophna's coefficient); Iron I remains on part of a ~1 ha rise; most Stratum IX pits stored grain (one documented pit dwelling with an oven), VIII brings the first houses, and the estimate of about twenty dwellings belongs to VII (Herzog, Tel Beer Sheva park guide); Codex review 2026-12-20: "twenty mixed households is the furthest I'd extrapolate"].
- **People per house:** 5–8 in a room-house (couple, children, perhaps a widowed parent); families of 2–3 houses around one yard, 10–20 people [PLAUS: Stager, "The Archaeology of the Family in Ancient Israel" (1985); the *bêt ʾāb*].
- **Spread:** family groups 10–30 m apart with pens, pits, ovens and threshing floors between; the lived-in area ~150–200 m across; barley fields and pasture beyond, out a kilometre and more.
- **Tracks:** no streets. Beaten earth 2–4 m wide; the road north (to the farmer's village, the Hebron valley) on the west; a track down to the wells in the wadi (south); a track east to the fields; desire lines between doors, ovens, folds and neighbours. **Flock bands** 8–20 m wide, braided, trampled bare, where flocks go out each morning and back each evening — the clearest sign of an old, long-settled place.
- **Established, not big:** walls patched over generations, old pits filled in beside new ones, rubbish heaps downwind, dung-cake fuel stacks, older pit dwellings still lived in on the windy north-west; visitors' donkeys and petitioners on hearing days (1 Sam 8:1–3); five farmsteads on rises 1–2.5 km out (the valley was settled: Tel Masos, Tel Esdar).

**Layout (grown, not planned):** the old core (pits and silos, the courtyard house of ~13.7 × 7.7 m, the open place with the bench) is highest; families built on down the south-east slope toward the wadi and the fields, adding rooms onto rooms (chains sharing walls), so groups are uneven in size and spacing. 23 rooms in 10 family groups + the courtyard house + the two v11 families (now rooms beside yards, each with a second room) + 3 pit dwellings. Rooms and pits are not a count of families: households share compounds and some rooms are stores (Codex review v7). Five folds (the v11 pen north of the hearing, and west, south, south-east and north-east), two threshing floors on the windy western rise, fourteen irregular barley strips on the lower ground south and east.

**Terrain:** the real ground (Copernicus GLO-90 DSM, `tools/terrain/beersheba_dem.py`), compass-true (Blender +Y north; the v11 sun at 158° stays right). Flat under the hearing set, easing to the DEM by 260 m. The bench sits on the tell's south-east slope; the low ground and wadi lie south and west, the Hebron valley road comes down the west side.

**Where each scene happens (cameras in the .blend):**
- **P12** (prologue, "here at Beersheba"): `P12-aerial-a` (high, from the south-west) descending to `P12-aerial-b` (over the south-west families, the open place at centre).
- **O15** (the farmer's party arrives dusty): on the road north, west of the open place, camera `O15-arrival` behind them looking down the road to the bench.
- **Scene 15, the hearing:** the open place, cameras `01-005` … `01-019` (unchanged).
- **The four men leave** "by the road north, toward home": the same road, reversed.
- Life on the hearing day, midday, as placed: women on the track to the wells, threshers on the western floors, a builder on a roof, women at ovens, children, shepherds with the flocks out.
- Wide establishing: `V-wide-from-fields` (from the barley strips to the south-east).

**The wells:** three dug wells in the dry wadi gravel ~300 m south, low rough rims, troughs, splash mud only where water spills [DRAMA, bounded by PLAUS: Gen 24:11–20 for watering practice]. Genesis places Abraham's well at Beersheba (21:25–33) but not these shafts: they stay unnamed. The deep well by the later gate may itself date to Stratum IX (Herzog); leaving it out is a set choice.

**Daily life, v13 (E01-63):** midday on a hearing day in the barley harvest, built in `blender/sets/beersheba_village_v13.blend` on top of v12. 241 animals: the main flocks out on the north-east and south bands with shepherds and dogs; ewes with young lambs and goats in milk penned at home; goats and sheep at the well troughs; five petitioners' donkeys tethered at the old fold by the open place with a boy minding them; a donkey or two tethered in most yards; kids and lambs in the yards; village dogs; two oxen treading sheaves on the west floor (Deut 25:4) and winnowers on the other. Work: women at saddle querns in seven yards, two upright looms, storage jars and baskets in every yard, grain drying on roofs; eight reapers with sickles and two gleaners in the barley strips, sheaves stacked, three donkeys carrying sheaves in; women drawing at the wells and a girl leading a donkey with water skins up the track. No chickens (not attested in Iron I Judah).

**Folds kept in repair (Cody, 2026-12-20: "not broken down at all ... up fairly high to keep goats in"):** all five folds are complete rings of dry stone about 1.4 m high with thorn brush piled along the top to about 2 m, one closed woven-hurdle gate each [PLAUS: Num 32:16; 1 Sam 24:3; traditional Levantine folds]. v12's folds had open arcs from a script error; v13 replaces them.

**How images are made from it:** render the shot's camera; Codex reviews the brief (six checks, E01-55); Codex generates over the render keeping its land, layout and camera; check the result against the brief. Same land and layout every time; only the surface changes.

## 8. The filming set (v15) and the played scenes (2026-12-25)

**Set of record for filming: `blender/sets/beersheba_village_v15.blend`**, made by `blender/sets/beersheba_v15.py --save` from v14 (kept as it was). Same land, houses, bench, tracks and trees; only the surfaces change, so the place is the same place.
- Real ground: loess with worn tracks, stones, straw, dry grass and low shrubs, on the same terrain. Plastered walls uneven and patched, fieldstone at the foot, beam ends on the two houses at the open place.
- v13 mistakes removed: fold stones, jars, looms and goats that had landed on roofs; the drying grain is back on the ground.
- The block-out villagers are gone from the file. `beersheba_village_folk.json` keeps where they were; the scene puts the rehearsal cast there, doing the same work.
- **The step.** Abiah says "Come up here" and "Mind the step", so there is one: a flat fieldstone, 0.86 × 0.74 m, 0.16 m high, at Abiah's end of the bench, where a witness stands to be heard. [DRAMA: no source describes one; a stone to stand on is within what an unwalled village of this date had.]

**The scenes, in code, every shot with its people, light, camera and lines:** `blender/scenes/beersheba_road.py` (the night road out of the farmer's valley) and `blender/scenes/beersheba_hearing.py` (arrival, hearing, the road home). Shared people and helpers: `blender/scenes/beersheba.py`. Check pictures: `KingsData/scenes/beersheba/`.

**Where v10's blocking changed, because reading copy 8 asks for it:**
- The three witnesses stand **behind the farmer** (script), not across the front. That leaves the servant's way to Joel open.
- The woman with the jar and her neighbour stand at the south-west edge, behind the landowner's servant. From there the servant's back hides Joel's belt, which is why nobody on the farmer's side sees the pouch. The neighbour's half step sideways is to see the old man's face; it does not clear the view.
- The farmer and the landowner start about 2 m farther back and walk up, so the offer ("Drop this, and your daughter draws free") is made on the way to the bench.
- The road home bends **round the east side of the west family's yard** (from (−30, −14) by (−33, −6) and (−36, 2) to (−44, 6)). v12's line for the road ran straight through that yard's walls.
- The staff lies along the farmer's right, on the old man's line to the step, so that his sandal catches it. The farmer lifts it by its near end and draws it in to his own feet; it stays there until he takes it up again to leave.
- On the step the old man stands at (1.34, −0.30), close enough for Abiah to hold his elbow without getting up.
- The woman carries the jar on her hip until she sets it down in shot 03.
- Everyone else keeps the v10 marks: brothers at ±0.52 m, farmer (1.45, −3.1), landowner (−1.5, −3.1), next man on the east side.

**Light (E01-101, 2026-12-26):** one time of day for the whole hearing, late in the day: sun bearing 250°, 18° high, from the judges' right, long shadows. The party has walked since the night before. The arrival uses the same light; no shot jumps the clock. (Was: midday, 158°, high.)

## Decisions

- 2026-12-19: Beersheba in Ep 1 is **Stratum VIII**: a few houses of mudbrick on stone foundations, pits and silos, no enclosure. Reason: Herzog dates VIII to the 11th century and VII to its end; 1038 BCE sits in VIII on the conventional dating, and the scattered look keeps "the open place" literal. Runner-up: the Stratum VII ring of houses, whose date may overlap Ep 1.
- 2026-12-19: v10's geometry is kept unchanged. Corrections are additive (v11 dressing collection) so the hearing's sight-line, bribe-visibility and footstep checks stay valid. Reason: the v10 set has no Iron II features to remove.
- 2026-12-19: The Tel Beer-sheba well, the gate and the horned altar never appear in Ep 1. Reason: Iron II (REVISIONS §3; Herzog's guide). Abraham's well (O4–O5) is a different, open-steppe place (`opening-story-v1/eras-v1.md`).
- 2026-12-19: Tamarisks are the trees of the Beersheba set. Reason: Gen 21:33 and the native vegetation of the basin; they also keep the hearing visually distinct from the farmer's village (fig) and from Deborah's palm.
- 2026-12-20 (Cody): the whole village is built (v12) and every Beersheba shot is made from it. About 20 households in grown family groups on the real terrain, tracks and flock bands, scenes placed. Supersedes the text-only P12 stills v1–v6 and §6.1's "no v12 scheduled".
- 2026-12-25: the hearing is filmed on **v15** (§8). The witnesses stand behind the farmer and a witness stone gives Abiah's "Mind the step" something to mean. Reason: reading copy 8's stage directions and lines. v10's marks stand for everyone else.
