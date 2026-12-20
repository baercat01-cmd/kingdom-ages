---
id: set/ep05-ep06-sets
type: set
place: "a wood on the western slopes of Benjamin (unlocated); near Aijalon, at the foot of the hills (unlocated); the city of Amalek (unlocated, Negev); Carmel (Kh. el-Kirmil, south of Hebron)"
built_from: [kit/tents-and-camps, kit/hill-village, kit/sanctuary (field altar)]
residents: [Saul, Jonathan, the armour-bearer, Ahiah, the elder of Bezek, the men of Israel, the Amalekites, the Kenites]
episodes: [S1E5 "The Cliff" (1 Sam 14, after E05-01): the wood, near Aijalon; S1E6 "To Obey" (1 Sam 15): the city of Amalek, the wadi, the Kenites, Carmel]
scale: "the wood 280 x 220 m; the great stone 2.0 x 1.3 x 1.25 m; the city a ring of houses about 96 x 68 m; the wadi 6 m deep; Carmel's rise 25 m"
status: proposed (2026-12-20, Q-403)
---

# Set: the honey wood, the great stone, Amalek and Carmel (1 Samuel 14:25–35; 15:4–12)

Four stations in one Blender file (`blender/sets/ep05_ep06_sets.py`) for the places Eps 5 and 6 add. Everything else is built already:
- Geba, the pass and the camp are `ep04_michmash_pass`.
- Gilgal, with the bleating sheep and Agag (15:12–35), is `ep03_new_sets` station G.

## 1. What the text gives us

- "All they of the land came to a wood; and there was honey upon the ground… the honey dropped; but no man put his hand to his mouth"; Jonathan "put forth the end of the rod that was in his hand, and dipped it in an honeycomb" [DOC: 14:25–27].
- "From Michmash to Aijalon"; the people "flew upon the spoil… and slew them on the ground: and the people did eat them with the blood" [DOC: 14:31–32].
- "Roll a great stone unto me this day… slay them here… And Saul built an altar unto the LORD: the same was the first altar that he built" [DOC: 14:33–35].
- "Saul came to a city of Amalek, and laid wait in the valley"; the Kenites depart from among the Amalekites [DOC: 15:5–6].
- "Saul came to Carmel, and, behold, he set him up a place [*yad*: a monument]" [DOC: 15:12].

## 2. Plan

| Station | What is there |
|---|---|
| **W**, the wood (y 0) | 134 oaks and terebinths on a west-facing slope, about 1 in 5; the pursuit path down a shallow fold; the **low oak** at the path's edge, its hollow 1.35 m up facing the path, the comb in it, honey running down the bark and pooling on the leaf litter (`W_wood`); 14 men and Jonathan with his staff (`W_pursuit`) |
| **A**, near Aijalon (y 5000) | the road on a shelf at the foot of the hills; westward the ground falls 239 m over 3 km toward the valley. **Evening:** four carts, a flock, oxen, men on the spoil (`A_spoil_evening`). **Night:** Saul's fire; the **great stone** 3 m from it, an ox on it and the blood-dark ground below; Saul's **first altar**, a cairn of unhewn fieldstones 3.5 m beside the stone; Saul, Ahiah, the elder, ten men round the stone; Jonathan's fire off to one side, the armour-bearer asleep against him; camp fires (`A_great_stone_night`) |
| **K**, the city of Amalek (y 10000) | a ring of 22 houses and pens round an open centre of tents, with flocks to the west, on the loess north of a dry wadi 6 m deep and 30 m wide, with acacias (`K_amalek_city`). Saul's men lying in the wadi (`K_ambush_in_wadi`). The Kenites with their tents struck and loaded, moving out east (`K_kenites_leaving`) |
| **C**, Carmel (y 15000) | a rounded rise 25 m above the fields; the **monument** on top: a fieldstone base and a limestone stele 2.5 m high; Saul and 16 men; the spared flocks below (`C_carmel_monument`) |

## 3. Build note

`blender -b --factory-startup --python blender/sets/ep05_ep06_sets.py -- --previews`: eight checks, all pass.
- **The comb (14:26–27):** it is within reach of a staff's end, and the men on the path can see it.
- **The wood (14:25):** it is a wood, not a few trees.
- **The great stone (14:33):** it is great, and it sits in the firelight.
- **The altar (14:35):** it stands beside the stone.
- **The road (14:31):** the hills fall away west toward Aijalon.
- **The ambush (15:5):** the men in the wadi are hidden from the city.
- **The monument (15:12):** it stands against the sky from the approach.

Previews are in `blender/previews/ep05_*.jpg`.

## Decisions (2026-12-20)

| # | Decision | Why |
|---|---|---|
| Set decision 1 | **The honey at chest height in a low oak's hollow, dripping to the ground,** at the path's edge. | "Honey upon the ground" and "the honey dropped" [DOC: 14:25–26] both show; a staff's end reaches it (14:27); every man passing sees it, which the scene needs. |
| Set decision 2 | **The great stone is a roadside boulder, 2 × 1.3 × 1.25 m, rolled into the firelight,** with the altar a separate cairn of unhewn stones beside it. | The text has two things: the stone for slaughter (14:33–34) and "the first altar that he built" (14:35). Unhewn stone follows Exod 20:25 [DOC]; the size is what a group of men can roll [DRAMA]. |
| Set decision 3 | **The city of Amalek is a ring of houses, pens and tents on a wadi bank**, not a walled town. The wadi is deep enough to hide men lying in it. | The city is unlocated, and the Amalekites appear in the text as herders and raiders [DOC: 15:3 "ox and sheep, camel and ass"; 30:16–17]. "Laid wait in the valley" [*nachal*, a wadi; DOC: 15:5] needs a wadi that hides the ambush, and the build checks that it does. |
| Set decision 4 | **Saul's *yad* is a stele on a fieldstone base on the rise above Carmel,** in sight from the approach. | *Yad* ("hand") means a monument in 2 Sam 18:18 (Absalom's pillar) [DOC]; a standing stone on a high point fits the word. Its form is our staging [DRAMA]. |
