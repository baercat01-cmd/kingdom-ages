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
| Sun 158° / 68°, "provisional" | **Keep.** Late April at 31.25° N, that is about 11:30 solar time (noon elevation about 72°) [PLAUS: solar geometry]. Honest noon suits the scene | None |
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

**Settled 2026-12-19 (E01-33, approved as proposed):** scattered Stratum VIII houses; no v12 scheduled.

1. **Ring of houses (Stratum VII) or scattered houses (VIII)?** We keep VIII (scattered houses and pits). If you'd like a stronger silhouette behind the bench, a curved line of joined house backs is defensible but its date is uncertain.
2. **Thicker house walls** for close shots: a geometry change for whoever owns the hearing study next (v12), with the sight-line checks re-run.

## Decisions

- 2026-12-19: Beersheba in Ep 1 is **Stratum VIII**: a few houses of mudbrick on stone foundations, pits and silos, no enclosure. Reason: Herzog dates VIII to the 11th century and VII to its end; 1038 BCE sits in VIII on the conventional dating, and the scattered look keeps "the open place" literal. Runner-up: the Stratum VII ring of houses, whose date may overlap Ep 1.
- 2026-12-19: v10's geometry is kept unchanged. Corrections are additive (v11 dressing collection) so the hearing's sight-line, bribe-visibility and footstep checks stay valid. Reason: the v10 set has no Iron II features to remove.
- 2026-12-19: The Tel Beer-sheba well, the gate and the horned altar never appear in Ep 1. Reason: Iron II (REVISIONS §3; Herzog's guide). Abraham's well (O4–O5) is a different, open-steppe place (`opening-story-v1/eras-v1.md`).
- 2026-12-19: Tamarisks are the trees of the Beersheba set. Reason: Gen 21:33 and the native vegetation of the basin; they also keep the hearing visually distinct from the farmer's village (fig) and from Deborah's palm.
