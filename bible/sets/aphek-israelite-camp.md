---
id: set/aphek-israelite-camp
type: set
place: "place/ebenezer (ʿIzbet Sartah, the camp) facing place/aphek (Tel Aphek / Tell Ras el-ʿAin, the Philistine camp), atlas/places.json"
built_from: [kit/tents-and-camps (Israelite camp, ma'gal ring; Philistine camp), terrain (the western edge of the Samaria hills above the Sharon plain)]
episodes: [S1E1 the Manasseh elder's memory, shots 01-043 to 01-051 (card "Near Aphek. Decades earlier.", E01-16)]
scale: "camp on a hill spur about 120 × 80 m; Aphek about 3 km west and about 90 m lower"
status: approved (Cody, 2026-12-19, E01-34, as proposed)
---

# Set: the Israelite camp near Aphek (1 Samuel 4)

The Manasseh elder's memory, about 1077 BCE (39 years before Ep 1, `timeline`). A defeated army camped on the last hill above the coastal plain, looking down at the Philistine camp beside the springs of Aphek. The point of the set is **the view**: from the camp you can see where you are going to die. The plain is wide, green in spring, and the enemy's fires are in plain sight.

The card says "Near Aphek" and the dialogue says "near Aphek" (E01-16): the name Ebenezer is kept for Samuel's stone. The set is still built where 4:1 puts the camp, beside Ebenezer.

## 1. What the text gives us

- Israel camps "beside Ebenezer"; the Philistines camp "in Aphek" [DOC: 1 Sam 4:1].
- First battle: Israel is beaten "in the field"; about **four thousand** men killed [DOC: 4:2].
- The people come back **into the camp**; the elders ask why, and send to Shiloh for the Ark [DOC: 4:3–4].
- The Ark comes "into the camp" with Hophni and Phinehas; Israel shouts "so that the earth rang again" [DOC: 4:4–5].
- The Philistines **hear** the shout and learn the Ark has come into the camp [DOC: 4:6–7]: the camps are within earshot of a great noise, or of news [PLAUS].
- Second battle: Israel flees "every man into his tent"; **thirty thousand** footmen fall; the Ark is taken; Hophni and Phinehas die [DOC: 4:10–11].
- How the Ark travels: covered, carried on poles by bearers [DOC: Num 4:5–6, 4:15; 7:9]; on top of its coverings "a cloth wholly of blue" [DOC: Num 4:6]. Never glowing (show-look §6.2).

## 2. What we build on

- **Ebenezer = ʿIzbet Sartah** (working identification, `atlas/places.json`): a small Iron I site on the western edge of the hills, about 3 km east of Aphek, overlooking the plain; excavated 1976–78 by Kochavi and Finkelstein [PLAUS: Kochavi, *Tel Aviv* 4 (1977); Finkelstein, *ʿIzbet Ṣarṭah* (1986)]. The identification is widely proposed and disputed; Majdal Yaba, a little north-east, is the alternative [PLAUS].
- **Aphek = Tel Aphek** at the springs of the Yarkon (Ras el-ʿAin), a big mound beside the water at the coastal plain's narrowest point between the hills and the sea marshes: the natural place to bar the coastal road [PLAUS: Kochavi, Tel Aphek excavations]. In Iron I it had a Philistine-related settlement (Philistine pottery in the Iron I strata) [PLAUS: Gadot, *BASOR* 341 (2006), "Aphek in the Sharon and the Philistine Northern Frontier"].
- **Distance and drop:** ʿIzbet Sartah to Tel Aphek about 3 km; ʿIzbet Sartah stands about 120 m above sea level on the hill edge, Aphek's surroundings at about 30 m [PLAUS: modern maps; verify with GLO-30]. From the hill edge the plain, the springs and the mound are all in view.
- **No Ottoman fort.** The Binar Bashi fortress on top of Tel Aphek today is 16th-century. The Iron I mound is a bare, grassy hill with a settlement on it [PLAUS].
- **The camp itself:** `kit/tents-and-camps` §3 Israelite camp. A tribal muster, not a standing army: men in their own clothes, sleeping on the ground round fires; a few tents for elders and priests; baggage, donkeys, water skins; a rough ring of baggage and brush as the *ma'gal* (decided 2026-12-18) [DRAMA, bounded by PLAUS].
- **The village beside the camp:** ʿIzbet Sartah's own houses are left **out of frame**. Its Stratum III enclosure seems to have been abandoned in the 11th century and Stratum II's large house is the model for Kish's house at Gibeah (`gibeah-kish-compound` §2). Showing it here would put Kish's house on the battlefield. [PLAUS: the site's phasing is debated]

## 3. Plan (top-down)

North up, x east, y south (page down). Origin (0, 0) = the centre of the camp on the spur top (z 0). The ground falls west to the plain at z −90 about 250 m out, then runs flat to Aphek.

```
     x:  -3000 ................ -300   -200   -100     0      +60
         APHEK mound (r 200)            \
         Philistine camp (tents,         \  slope (west face)
         fires) round its east foot       \       +--- ma'gal ring r 45 ----+
         SPRINGS / marsh (green)           \     |  fires, men, baggage    |
         y -200 to +200                     \    |   (A) ark place (5,0)   |
                     battlefield (plain)     \   |   elders' tents (20,-15)|
                     x -1500 to -600          \  +--- way in from the E (45,0)
```

| Element | Position (x, y in m) | Size | Notes |
|---|---|---|---|
| Camp | Centre (0, 0), spur top z 0 | *Ma'gal* ring radius about 45 m | Baggage, packs, brush, a few carts' worth of stuff; gaps to the west (toward the battle) and east (the way in) |
| Fires | About 20 inside the ring | 1 m stone rings | Smoke columns visible from the plain |
| Wounded | Under brush shelters along the west edge, x −40 to −30 | Mats on the ground | Carried up the slope from the west gap (shots 043–047) |
| Elders' tents | (20, −15) | Two dark goat-hair tents about 6 × 4 m | `kit/tents-and-camps` §3 |
| Ark place | (5, 0), in the open middle | A cleared patch; the Ark set down on two stones so it never touches the ground [DRAMA] | Where the camp crowds round it (048) |
| East gap | (45, 0) | 6 m opening | The Ark arrives from Shiloh by the hill track from the east |
| Slope | x −50 to −250 | Falls 90 m | Scrub, limestone outcrops, a few oaks; the path the wounded come up |
| Plain / battlefield | x −250 to −2800 | Flat, green barley and pasture in spring | 049: the second battle, 200 mm from the hill |
| Springs of the Yarkon | x −3000, y −200 to +200 | A green marsh strip with reeds | West of the mound |
| Aphek mound | (−3000, 100) | About 400 m across, 20–25 m high | Grassy, a few buildings on top; Philistine tents and fires at its foot |

## 4. The Ark in transport (a prop note)

- **Size:** 2.5 × 1.5 × 1.5 cubits [DOC: Exod 25:10] = **1.13 × 0.68 × 0.68 m** at 0.45 m to the cubit (`kit/_index` §2.1); 1.30 × 0.78 × 0.78 m at the long cubit.
- **Covered:** veil, then a skin covering, then **a cloth wholly of blue** on top [DOC: Num 4:5–6]. On screen we see only the blue cloth, dusty and stained from the road, roped down; never gold, never the cherubim.
- **Poles:** two wooden poles through rings on the sides [DOC: Exod 25:13–15]; on the shoulders of four bearers [DRAMA: the number]; about 4.5 m long so two men front and back walk without stepping on each other [DRAMA]. Hophni and Phinehas walk beside it, seen from behind (046).

## 5. Dressing (spring, the evening after the first defeat)

- Men grey with dust, bandaged with strips of their own tunics; spears stuck upright in the ground, a few bows; slings everywhere; **almost no swords and no armour** [PLAUS: 1 Sam 13:19–22 for Israel's lack of iron weapons later; `people/israelites-iron-i`].
- Bread baked on stones, water skins, donkeys tethered inside the ring.
- The dead are not in camp: they lie on the plain where they fell [DOC: 4:2 "in the field"]. Keep bodies far and small (`[YT]` grammar, show-look §7).
- **The Philistine camp** at Aphek: more tents, tidy rows of fires, horses and a few chariots picketed [DRAMA, bounded by PLAUS: `kit/tents-and-camps` §3; Philistine chariots, DOC: 1 Sam 13:5, a later battle].

## 6. Light and time of day

Season **spring** ("the time when kings go forth to battle", DOC: 2 Sam 11:1, later) [DRAMA]. The memory is "warmer, softer: the past" (script). **Late afternoon, looking west**: the sun about 20° high over the Philistine camp and the sea haze beyond [PLAUS: solar geometry, azimuth about 280° in April at 32.1° N]. The camp is backlit; dust from the wounded's feet and the cooking smoke glow; the plain is a bright haze with Aphek's mound as a soft dark shape. For the second battle (049–051), the same light a day later [DRAMA].

## 7. Camera angles

| Shot | Picture | Lens | Camera | Notes |
|---|---|---|---|---|
| 043 A1 | The defeated camp, men carrying the wounded up the slope; Aphek beyond | 135 mm | Just outside the ring on the west edge (inside it, the baggage fills the frame), raised 4 m on a rock at the brow (from eye level the convex top of the slope hides the men),  looking down the slope at the wounded being carried up; the plain and the Philistine tents along the top of frame | Long lens compresses the plain and the enemy into the background |
| 044 A2 | Elders talking: "Why has the LORD struck us down?" | 50 mm | Inside the ring by the elders' tents | Backlit faces, the plain bright behind |
| 045 A3 | The Ark carried in through the east gap | 28 mm | Inside the ring looking east, **backing up 9 m ahead of the Ark** (keyed, frames 1–360) | The procession walks 1.1 m/s from 4.8 m outside the gap; the blue covering, the poles, the crowd parting |
| 046 A4 | Hophni and Phinehas from behind, walking beside the Ark | 35 mm | 5.5 m behind them, **following** (keyed, frames 361–432), looking west into the camp and the sun | Silhouettes. The Ark arrives at its rest pose on the last frame |
| 047 A5 | A young man of Manasseh shouting; a wounded man on a mat tries to stand | 50 mm | West edge, near the shelters | |
| 048 A6 | The whole camp's shout | 24 mm | Raised, from a rock on the spur's north edge | All arms up, dust |
| 049 A7 | The second battle on the plain; Israel breaking | 200 mm | From the spur edge, looking west down onto the plain | Tiny figures, dust lines, the mound behind |
| 050–051 A8 | The Ark tipping as its bearers fall; foreign hands on the poles | 35 mm / 85 mm | On the plain, x about −1200 | Built as a separate small set piece on the plain |

## 8. Blender build note

**Built (2026-12-19):** `blender/sets/aphek_israelite_camp.py` → `aphek_israelite_camp.blend`. Spur-and-slope heightfield, the plain as a flat plane to x −3400, Aphek mound with the springs' marsh strip and a Philistine tent proxy ring, the *ma'gal* ring, fires, elders' tents, wounded shelters, the Ark (with poles and four bearers, Hophni and Phinehas), a crowd of 60 scale figures, cameras A1–A9 and a top view, a late-afternoon sun; the procession and the 045/046 follow cameras keyed over frames 1–432 (markers `01-045`, `01-046`). Checks: the camp-to-Aphek distance and drop, a sight line from the spur edge to the top of the mound, the Ark's size in both cubits, and whether the ring holds the crowd. Workbench previews only.

## 9. AI prompt block (stills)

> An Iron Age Israelite tribal army camp c. 1077 BCE on the last rocky hill above a wide green coastal plain, late afternoon, the low sun behind a haze to the west. Men in undyed and dusty wool tunics, no armour, carrying wounded men on cloaks up a scrubby limestone slope; a rough ring of packs, baggage and thorn brush round the hilltop; small cooking fires with smoke; two dark goat-hair tents; donkeys. Far below and three kilometres away across the plain, a low grassy mound beside green reed marshes and springs, with rows of tents and fires at its foot. Long lens, dust in the air.

**Avoid:** Ottoman fort on the mound, castles, Roman camp, armour, crested helmets on the Israelites, swords in every hand, banners, the Ark glowing or uncovered, gold showing.

## 10. Open questions for Cody

**Settled 2026-12-19 (E01-34, approved as proposed):** the first defeat only as its aftermath in the camp; the blue cloth stands.

1. **How much of the battle to show.** The script shows the Ark falling (050–051); the plain set piece is a separate small build. Do you want the first defeat (4:2) shown too, or only its aftermath in the camp (current)?
2. **The blue cloth** on the Ark: Num 4:6 gives it, and it makes the Ark readable from 3 km in 049. Approve the colour.

## Decisions

- 2026-12-19: The camp is built on the hill spur at ʿIzbet Sartah, looking west down to Tel Aphek 3 km away across the plain. Reason: the working identifications in `atlas/places.json`; the drop and the view make 4:6 (the Philistines hearing the shout) and the long-lens shots work. Runner-up: Majdal Yaba, a little north-east, which gives the same view.
- 2026-12-19: ʿIzbet Sartah's own village is kept out of frame. Reason: its phasing in 1077 is uncertain, and its big house is already the model for Kish's house at Gibeah.
- 2026-12-19: The Ark travels under a blue cloth on poles, four bearers, two priests walking beside it. Reason: Num 4:5–6, 4:15, 7:9; never uncovered or glowing (show-look §6.2). Number of bearers and pole length are [DRAMA].
- 2026-12-19: Late afternoon, looking west, backlit. Reason: the script's "warmer, softer" memory and long-lens dust; it also hides faces in silhouette for 046 (Hophni and Phinehas from behind).
- 2026-12-19: Tel Aphek is a bare grassy mound with a settlement on top, no fort. Reason: the visible fortress is Ottoman.
