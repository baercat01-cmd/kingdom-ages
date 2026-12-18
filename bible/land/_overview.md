---
id: land/_overview
type: land-index
scope: the stage for the Samuel–Saul era (Iron I, c. 1100–1000 BCE, approaching the disputed Iron I–IIA transition); later eras add their own notes
feeds: [atlas/ (stage B, the ancient landscape), Blender film sets on Copernicus terrain, every establishing shot]
status: fact-checked (Codex, 2026-12-17)
---

# The land: the whole stage

This layer says what the ground looked like around 1050 BCE: the rock, the soil, the plants, the water, the roads and the weather, and what has changed since. The **show look** (`bible/style/show-look.md`) says how it is lit and graded; the **kit** (`bible/kit/`) says what was built on it; the **peoples** files say who lived where. Places (`bible/places/`) sit on top of a region file.

**Rule zero: real terrain, ancient surface.** The bones of the land (ridges, valleys, the rift, the coast) are almost the same as today, so we use real elevation data at real scale. The skin is not: the plants, the water, the soil, the coast and everything people built since have changed. Section 6 is the list of what to paint out.

## 0. How to use the region files

Eight region files cover Seasons 0–1 (1 Samuel 1–15) and the end of Saul (1 Sam 28–31):

| File | ID | Key places | Key scenes |
|---|---|---|---|
| `hill-country-of-ephraim.md` | `place/hill-country-of-ephraim` | Shiloh, Ramathaim-zophim (flashback), Bethel | Hannah; Samuel's call; the runner from Ebenezer; Saul's search for the asses |
| `benjamin-plateau-and-michmash.md` | `place/benjamin-plateau` | Gibeah, Geba, Michmash, Mizpah, Gibeon, Ramah (al-Ram), Nob | Mizpah; Saul chosen; Jonathan at the crags; the honey in the wood |
| `judah-hill-country.md` | `place/judah-hill-country` | Bethlehem, Hebron; the wilderness edge (Ziph, Maon, Carmel, En-gedi) | David anointed; the shepherd and the lion; David on the run |
| `shephelah-and-valleys.md` | `place/shephelah` | Beth-shemesh, Kiriath-jearim edge, Azekah, Socoh, Keilah, Adullam; the Elah, Sorek and Aijalon valleys | The Ark comes back; Goliath; Keilah |
| `philistine-coastal-plain.md` | `place/philistine-coastal-plain` | Ashdod, Ekron, Gath, Ashkelon, Gaza, Aphek, Ziklag | The Ark in Philistia; the Philistine muster at Aphek |
| `jordan-valley-gilgal-jericho.md` | `place/jordan-valley-jericho` | Gilgal, Jericho, the fords | Saul made king again at Gilgal; Saul's sacrifice; Agag |
| `gilead-and-jabesh.md` | `place/gilead` | Jabesh-gilead, Bezek (west bank), the Wadi Yabis | Jabesh saved; the night march for Saul's body |
| `jezreel-valley-and-gilboa.md` | `place/jezreel-valley` | Shunem, En-dor, Jezreel spring, Mount Gilboa, Beth-shan | En-dor; the battle of Gilboa; the wall of Beth-shan |

Every landscape verse in 1 Samuel is listed in `1-samuel-landscape-verses.md`.

**Region header** (a variant of the place template in `bible/_templates.md`):

```yaml
---
id: place/slug
type: region
names: [English, Hebrew/biblical, modern]
extent: rough bounding box (lat/lon) and what bounds it
elevation_m: range, with source
places: [place/...]
eras: [season-0, season-1, ...]
status: draft | fact-checked | locked
---
```

Sections in each region file: the text; terrain and geology; elevations; vegetation then; animals; water; roads and passes; settlements; by season and time of day; ground view vs aerial view; then vs now (region-specific additions to §6 here); AI prompt blocks; Blender notes; open questions.

**Elevations and distances.** Elevations in these files are point samples of the Copernicus DEM at 90 m (GLO-90, via the Open-Meteo elevation service, sampled 2026-12-17) at the OpenBible.info coordinates in `atlas/places.json`, rounded. Coarse resolution can smooth summits and gorges by tens of metres; check individual sites against finer terrain and survey data, and **re-sample from GLO-30 when building a set**. Distances are straight-line (great-circle) between those coordinates. A walked route is always longer; as a **production allowance only**, add a third or more in the hills, and model real routes (slope, passes, water, known tracks) when a scene depends on it [PLAUS].

## 1. The strips: how the land runs

The land runs in north–south strips, and many of Samuel's and Saul's journeys cross their borders [PLAUS: Aharoni, *The Land of the Bible* (2nd ed. 1979), ch. 1; Rainey & Notley, *The Sacred Bridge* (2006), ch. 3 "The Land Bridge", pp. 36–41; era-context §1.2].

West to east at the latitude of Jerusalem and Bethlehem (about 31.7–31.8° N):

| Strip | Width (approx.) | Height | Rock and soil | What it is in the story |
|---|---|---|---|---|
| **Coast and coastal plain** | about 20–40 km from the shore to the foothills at this latitude | 0–100 m (Ashdod ~50 m, Ekron ~100 m) | Sand along the shore; **kurkar** ridges (cemented dune sandstone) parallel to the coast; reddish sandy **hamra** soils; dark alluvium in the river valleys; marshy ground at blocked river mouths | Ashdod, Ashkelon, Gaza and Ekron; Gath stands at the plain–Shephelah boundary, a frontier city over the Elah corridor. Flat, open, good for chariots and grain [PLAUS] |
| **Shephelah** ("the lowland") | about 10–15 km | about 100–450 m (Beth-shemesh ~250 m, Azekah 347 m) | Soft **chalk** with a hard, grey-white surface crust (**nari**); brown and pale **rendzina** soils; broad valley floors of alluvium | The frontier. Wide east–west valleys (Aijalon, Sorek, Elah) lead from Philistia into the hills [PLAUS] |
| **Central hill country** (Judah, Benjamin, Ephraim) | about 15–25 km | about 600–1000 m on the ridge (Bethlehem ~750 m, Gibeah ~840 m, Bethel ~880 m, Hebron ~910 m) | Hard **limestone and dolomite**, grey on the surface, cracked and stepped by bedding; red **terra rossa** soil in the pockets; caves, karst, springs where water meets less permeable layers | Israel's heartland: villages on hilltops and spurs, the north–south ridge road [PLAUS] |
| **Eastern slope / wilderness** | about 15–20 km | falling from ~800 m to below −300 m | Soft white and grey **chalk with flint bands**; bare, rounded, gullied; thin pale soils | The wilderness of Judah and Benjamin: grazing, refuge, caves, almost no villages [PLAUS] |
| **Jordan rift** | about 10–20 km wide here | about −200 to −400 m (Jericho ~−210 m) | Pale grey-white **Lisan marl** badlands near the river; alluvial fans from the side wadis; the river's own flood plain (the *zor*) with a dense thicket | Hot, dry, low; Jericho's spring oasis; the fords to Gilead [PLAUS] |
| **Transjordan plateau** | rising in 10–20 km | to ~1000 m and over (Gilead's highest hills ~1200 m) | Limestone, with forest on the wetter heights of Gilead | Gilead, Ammon, Moab [PLAUS] |

**Across the grain.** Two great breaks cut across the strips: the **Kishon–Jezreel–Harod corridor**, which links the Mediterranean plain (north of the Carmel ridge) with the Beth-shan basin and the Jordan over a low drainage divide, and, much further south, the **Beersheba basin** [PLAUS: Aharoni 1979]. Jezreel is where the hill country of Ephraim and Manasseh ends; it is where Saul dies.

**The width of the stage.** At Jerusalem's latitude it is about 85 km from the sea to the Jordan, and about 55–60 km from the sea to Jerusalem [PLAUS: modern geography]. From Shiloh in the north to Hebron in the south is about 60 km [PLAUS: OpenBible coordinates]. Gibeah to Mount Gilboa is about 70 km; Gibeah to Jabesh-gilead about 77 km. The central theatre of Saul's reign runs about 100 km north–south; his campaigns and the text's horizon ("from Dan even to Beer-sheba", 1 Sam 3:20; Amalek "from Havilah until thou comest to Shur", 15:7) reach beyond it [DOC; PLAUS for the 100 km figure].

## 2. Distances in days of walking

How far people went in a day is never given in miles; the text gives elapsed time.

- **The calibration case:** David's men march from the Philistine muster at Aphek back to Ziklag and arrive "on the third day" [DOC: 1 Sam 30:1; 29:1, 29:11]. Aphek to the proposed Ziklag (Tell esh-Sharia) is about 83 km straight-line, covered over portions of three days, so at least roughly 28 km per travel day on the flat or in rolling country [PLAUS: OpenBible coordinates; "on the third day" need not mean three full days of walking; Ziklag's site is debated, so this is a rough figure].
- **A runner:** the Benjamite runs from the battle at Ebenezer to Shiloh "the same day" [DOC: 1 Sam 4:12]: about 31 km and a climb of ~600 m [PLAUS: OpenBible coordinates; Izbet Sartah as Ebenezer].
- **A night march:** the men of Jabesh "went all night", took the bodies from Beth-shan's wall and came back to Jabesh [DOC: 1 Sam 31:12]: ~20 km each way straight-line, with a descent to the Jordan and a river crossing [PLAUS]. The text doesn't say the return was also made by night.
- **Working rule (production estimate, pending route modelling)**: ~4–5 km/h on a path, 6–8 hours on the road; on the flat, 25–30 km a day for a walker, less with flocks or a loaded donkey; in the hills, 15–20 km; an army with baggage, less, unless the text shows it moving fast (as at Aphek–Ziklag) [DRAMA: our working figures, calibrated on the verses above].

| Route | Straight-line | On foot (our working figure) [PLAUS] |
|---|---|---|
| Ramah (al-Ram) → Gibeah (Tell el-Ful) | 3.5 km | under an hour |
| Gibeah → Geba → Michmash | 4.8 + 2.3 km | 2–3 hours, with a gorge in the middle |
| Gibeah → Mizpah (Tell en-Nasbeh) | 7 km | 2 hours |
| Gibeah → Bethlehem | 13 km | half a day |
| Shiloh → Ramah (al-Ram) | 23 km | a long day |
| Shiloh → Bethel | 15.5 km | half a day |
| Gibeah or Michmash → Gilgal | 17–23 km | a day, mostly downhill (~830–1,045 m net descent, with local climbs) |
| Bethlehem → Valley of Elah | 20 km | a day (David "rose up early", 1 Sam 17:20) |
| Valley of Elah → Gath (Tell es-Safi) | 14.5 km | half a day |
| Ekron → Beth-shemesh | 12 km | half a day for walkers; a full day for a cow-drawn cart [DOC: 1 Sam 6:12; pace PLAUS] |
| Gibeah → Kiriath-jearim | 12 km | half a day |
| Gibeah → Gath | 39 km | two days |
| Bezek → Jabesh-gilead | 27 km | muster at Bezek and a dawn attack the next morning [DOC: 1 Sam 11:8–11]; the overnight march and the Jordan crossing are reconstructed [PLAUS] |
| Gibeah → Mount Gilboa | 70 km | 3 days |
| Aphek → Shunem | 67 km | about 3 days for an army (the Philistine march north) [PLAUS: production estimate] |
| Shunem → En-dor | 6.7 km | 2 hours. Saul's night route: from a camp at Gilboa's north foot (the spring of Harod) to En-dor is ~11 km straight-line, more around the Philistine camp; the atlas "Mount Gilboa" point is at the ridge's southeast end, 23 km from En-dor, so the camp's position decides the distance [PLAUS] |

Straight-line figures are from `atlas/places.json` (OpenBible.info coordinates). Where a site is debated (Ramah, Gibeah, Gilgal, Ziklag, Jabesh, Ebenezer), the figure moves with it.

## 3. Climate and the year

### 3.1 The pattern
A Mediterranean climate: **a wet winter and a dry summer**, with almost all the rain falling between October and April [PLAUS: modern climatology]. The text knows the two rains: "the first rain and the latter rain" [DOC: Deut 11:14; also "both the former and the latter", Jer 5:24]: the early rains in autumn that soften the ground for ploughing, the latter rains in spring that fill the grain.

Rain generally **increases inland toward the windward highlands, then drops sharply** beyond the watershed into the rift's rain shadow, and declines **southward** overall [PLAUS: modern climatology]. Modern long-term means, rounded, as a guide to relative wetness [PLAUS: Israel Meteorological Service station averages (e.g. Jerusalem Centre ~520 mm, Ashdod Port ~420, Ashqelon Port ~380, Afula ~450, Megiddo ~590, Tel Yosef ~420); Jordanian figures (verify)]:

| Place | Annual rain (modern mean, approx.) |
|---|---|
| Jerusalem / the Benjamin plateau | ~500–600 mm |
| Coastal plain (Ashdod–Ashkelon) | ~380–500 mm, less toward Gaza |
| Jezreel valley | ~400–600 mm, wetter in the west |
| Beth-shan | ~300 mm |
| Jericho | ~150 mm |
| Dead Sea shore | under 100 mm |
| Gilead highlands (Ajloun) | ~500–600 mm and more on the heights |

### 3.2 Was it the same around 1050 BCE?
Roughly, and relatively **wet** compared with the dry interval at the end of the Late Bronze Age.
- Pollen cores from the Sea of Galilee and the Dead Sea show a dry spell at the end of the Late Bronze Age, then a recovery: a wetter phase from about 1100 BCE, with more Mediterranean trees and much more **olive** pollen, i.e. olive growing in the hills west of the lakes [PLAUS: Langgut, Finkelstein & Litt, "Climate and the Late Bronze Collapse", *Tel Aviv* 40 (2013); Langgut, Finkelstein, Litt, Neumann & Stein, "Vegetation and Climate Changes during the Bronze and Iron Ages (~3600–600 BCE) in the Southern Levant Based on Palynological Records", *Radiocarbon* 57 (2015); Finkelstein & Langgut, "Climate, Settlement History, and Olive Cultivation in the Iron Age Southern Levant", *BASOR* 379 (2018): Pollen Zone 1, c. 1100–950 BCE].
- The Dead Sea, a rain gauge for its whole catchment, rose from a Late Bronze low of below about −414 m to about **−408 m** around the Late Bronze–Iron transition [PLAUS: Kagan & Langgut et al., "Dead Sea Levels during the Bronze and Iron Ages", *Radiocarbon* 57 (2015); Bookman (Ken-Tor) et al., *GSA Bulletin* 116 (2004)].
- The Soreq Cave stalagmites (west of Jerusalem) give the long-term rainfall background for the Holocene; they do not change the picture of a land roughly like today's [PLAUS: Bar-Matthews, Ayalon & Kaufman, "Late Quaternary paleoclimate in the eastern Mediterranean region from stable isotope analysis of speleothems at Soreq Cave", *Quaternary Research* 47 (1997)].
- **What this means on screen (an art-direction choice):** the same seasons, the same crops, the same kind of summer drought as today, in a year with fairly good rains. We keep it restrained: not visibly lusher than today, except where people have since stripped the cover (§6). Pollen shows trends, not how dense the woodland looked at any one spot. Famine years are recorded [DOC: Ruth 1:1; 2 Sam 21:1]; drought stayed a recurring hazard [PLAUS].

### 3.3 The year in the land
The farming calendar (light, colour and the full table) is in show-look §3.3. What the land does:

| Months | The land |
|---|---|
| **Oct–Nov** (early rains) | First storms; dust turns to mud; dry wadis run for hours after a storm, then stop; ploughing and sowing; olive harvest [PLAUS] |
| **Dec–Feb** (winter) | Cold nights on the ridge, occasional frost on the high ridges and harder frost in cold valley hollows, rain for days at a time, grey cloud sitting on the hills, wadis running, springs at their strongest; the rift is mild [PLAUS]. **Snow** on the high hills some winters [DOC: 2 Sam 23:20 (a snow day); PLAUS: modern Jerusalem gets settling snow a few times a decade]. |
| **Mar–Apr** (latter rains, spring) | The green peak: grass, wildflowers (anemones, poppies, cyclamen on rocky slopes), almond blossom from late January; barley ripens first in the rift and on the coast, weeks later on the ridge [PLAUS] |
| **May–Jun** | Wheat harvest [DOC: 1 Sam 6:13; 12:17] and threshing; rain stops; the green goes straw-gold in a few weeks [PLAUS: months and colours from modern climatology] |
| **Jul–Sep** | Dry. Thistles, dust, stubble, dry golden grass broken by the green of woodland, evergreen scrub (oak, lentisk, carob), olive groves, vineyards and fig trees; grapes and figs ripen; springs at their lowest; the rift is very hot (40 °C+ days at Jericho and Beth-shan) [PLAUS] |
| **Sharav / khamsin** | In spring and autumn, a few days at a time: a hot, very dry wind off the desert (east or south), the air yellow-grey with dust, the sun a dull disc, temperature jumps 10 °C or more [PLAUS: modern climatology]. The text knows "a vehement east wind" [DOC: Jonah 4:8] and an east wind "from the wilderness" [DOC: Hos 13:15] |

**Dew.** Real and important for summer plants, especially on the coastal plain and west slopes; less on the east slopes [PLAUS: show-look §3.2].

## 4. Water

Reliable access to water is a major constraint on where a village sits, alongside farmland, defence and routes [PLAUS: highland settlement studies; era-context §6].

- **Springs.** The hill country's springs come out where water seeping down through the limestone meets a less permeable layer, often on a valley side or at the foot of a slope. Most are small (a trickle to a few litres a second), and a hilltop village walks down to them [PLAUS]. Saul meets girls "going out to draw water" as he climbs to the town [DOC: 1 Sam 9:11]; a spring lower on the slope is the plausible reading [PLAUS]. The big springs are in the valleys and the rift: Jericho's spring ('Ain es-Sultan), the spring of Harod under Gilboa, the many springs of the Beth-shan basin [PLAUS: modern hydrology; Judg 7:1 for Harod as a camp spring, DOC].
- **Cisterns.** Bell- or bottle-shaped pits cut into the rock and sealed with plaster, filled by winter runoff from roofs and slopes. They let villages live away from springs. An older idea made the plastered cistern the key that opened the hills to Iron I settlement; it is now seen as one factor among several, and cisterns are older than Iron I [PLAUS: survey archaeology; see `kit/water-and-storage`]. People hide "in pits" [DOC: 1 Sam 13:6], possibly empty cisterns (Hebrew *bor* covers both) [PLAUS].
- **Wadis.** Dry valleys most of the year. After a winter storm they flood fast and brown, roll stones, and stop within hours or days. Their beds are full of water-worn cobbles [PLAUS]; David takes "smooth stones out of the brook" at Elah [DOC: 1 Sam 17:40].
- **Historically perennial rivers and spring-fed reaches** in our area: the Jordan; the Yarmuk (east bank); the Yarkon from the Aphek springs; the Harod stream at Beth-shan; the Jabbok and spring-fed stretches of some Gilead wadis (the Yabis carries water for much of the year) [PLAUS: modern hydrology before diversions; seasonal flow varies]. Other named "brooks" in 1 Samuel are assessed one by one in the region files (most are wadis).
- **Marshes** at blocked river mouths on the coast and in parts of the valleys (§6).

## 5. Plants and animals in brief

The full lists are in the region files; the baseline [PLAUS: Zohary, *Plants of the Bible* (1982) and *Geobotanical Foundations of the Middle East* (1973); Langgut et al. 2015 pollen]:

- **Hill country, natural cover:** evergreen **Palestine oak** (*Quercus calliprinos*, a dense shrub or low tree), **terebinth** (*Pistacia palaestina*, deciduous, red in autumn) and **lentisk** (*Pistacia lentiscus*) as maquis and low woodland; **Greek strawberry tree** (*Arbutus andrachne*, red bark), **carob**, **storax**, hawthorn; on poorer and drier ground, low shrubland (thorny burnet *Sarcopoterium*, sage, thyme) called **garrigue** and **batha** [PLAUS]. Aleppo pine is native only in patches; **the big pine forests seen today are modern plantations** (§6).
- **The cultivated land:** olives, vines, figs, pomegranates, almonds; barley and wheat in the valleys and on cleared slopes; lentils, flax [PLAUS; DOC: 1 Sam 8:14 "your fields, and your vineyards, and your oliveyards"].
- **Lowlands:** **Tabor oak** (*Quercus ithaburensis*), a big spreading deciduous oak, in open park woodland on parts of the coastal plain (the Sharon) and the lower hills and valleys [PLAUS: Zohary 1973; historical records of the Sharon oak forest]; **sycomore figs** in the Shephelah [DOC: 1 Kgs 10:27, Solomon's day, "in the vale"] and on the coastal plain [PLAUS: frost-sensitive lowland tree]; Amos is a "gatherer of sycomore fruit" [DOC: Amos 7:14].
- **Jordan rift:** tamarisk, Euphrates poplar, willow, reeds and cane in the river thicket; acacia, Christ's thorn (*Ziziphus spina-christi*) and the desert date (*Balanites*) on the terraces; date palms at Jericho, "the city of palm trees" [DOC: Deut 34:3; Judg 3:13].
- **Wild animals in the text:** lion and bear [DOC: 1 Sam 17:34]; wild goats (ibex) [DOC: 1 Sam 24:2]; partridge [DOC: 1 Sam 26:20]; wild honey on the ground [DOC: 1 Sam 14:25–26] (bees and honey together: Judg 14:8); foxes [DOC: Judg 15:4, KJV], possibly jackals [PLAUS: the Hebrew *shu'al*]; "the fowls of the air, and … the beasts of the field" [DOC: 1 Sam 17:44] and "the wild beasts of the earth" [DOC: 17:46]; vultures are our reading of the carrion birds [PLAUS]. Also around: gazelle, wild boar, roe and fallow deer [PLAUS: Tsahar et al. 2009, ungulates]; wolf, leopard, hyena [PLAUS: general Levantine zooarchaeology (verify a specific faunal report per region)]. Iron Age hippopotamus remains at Tel Qasile on the Yarkon support substantial local river wetlands there [PLAUS: G. Haas, "On the Occurrence of Hippopotamus in the Iron Age of the Coastal Area of Israel (Tell Qasîleh)", *BASOR* 132 (1953): 30–34]. Aurochs and hippo were dying out in the Iron Age [PLAUS: Tsahar et al., *PLoS ONE* 4 (2009)].
- **Domestic:** sheep and goats everywhere; cattle for ploughing; donkeys [DOC: 1 Sam 9:3], ridden [DOC: 25:20] and loaded [DOC: 25:18]; dogs. **No ordinary chicken flocks** in Saul-era village sets (show-look; era rule): economic poultry keeping is later [PLAUS: Perry-Gal et al. 2015]. Camels appear with the Amalekites and other southern groups [DOC: 1 Sam 15:3; 27:9; 30:17]; domestic camels show up clearly in the Arabah's archaeology only in the late 10th century [PLAUS: Sapir-Hen & Ben-Yosef 2013]. Keep the text's camels; no routine background caravans.

## 6. Then vs now: the "paint it out" rulebook

The atlas (stage B) and every Blender set start from modern data. **Everything on this list must be removed or changed.** Each region file adds its own local items.

### 6.1 Built things (remove)
1. **Towns and cities**: Jerusalem, Ramallah–al-Bireh, Bethlehem, Hebron, Ashdod, Ashkelon, Afula, Beit She'an, Jericho, the West Bank towns and Israeli settlements, the kibbutzim and moshavim. On a 1050 BCE frame most highland settlements are villages of a few dozen houses (see `kit/hill-village`), while the big lowland cities (Ekron ~20 ha in Iron I) are much larger; fortifications are reconstructed site by site [PLAUS: excavation reports].
2. **Roads**: Highways 1, 6, 60, 90, 443, Route 6's cuts, all asphalt and gravel roads, bridges, interchanges, road cuts through hillsides. The ancient roads are mostly unpaved footpaths and donkey tracks, with wider worn highways where carts and chariots need them [DOC: 1 Sam 6:12 a highway for a cart]; no Roman-style paving, and no major engineered cuttings without site evidence [PLAUS: era-context §1.2 on "highways"].
3. **Quarries**: big modern limestone quarries scar the hill country (e.g. around Ramallah, Beit Fajjar south of Bethlehem, the western slopes). In the DEM they are flat-floored pits with vertical walls. Fill them back to the surrounding slope.
4. **Walls and fences**: the separation barrier, security roads, field fences, stone-wall terraces built in later periods (§6.3).
5. **Water works**: reservoirs and fish ponds (many in the Beth-shan and Harod valleys and the coastal plain), canals, the National Water Carrier, pumping stations, dams.
6. **Airports, ports, power**: Ben Gurion airport (about 11 km south-southwest of Tel Aphek), the ports of Ashdod and Ashkelon and their breakwaters, the coastal power stations and desalination plants, power lines and wind turbines (Gilboa, Golan).
7. **Modern buildings at ancient sites**: excavation dumps, visitor centres, reconstructed walls, Byzantine and later ruins at many tells (Shiloh, Beth-shan), mosques and churches at holy sites (Nabi Samwil, Rachel's Tomb). None of them existed.

### 6.2 Plants (change)
8. **Pine plantations**: most of today's pine forests are 20th-century plantations of Aleppo pine and other conifers by the KKL-JNF (in 1960 about 85% of the trees it planted were conifers). Examples on our stage: the Jerusalem corridor, the forests on the Gilboa (planted from the early 1960s), the Hill of Moreh, Yatir [PLAUS: KKL-JNF forest records]. **Replace them** with oak-terebinth maquis, open garrigue or fields, region by region.
9. **Introduced plants**: eucalyptus (planted from the late 19th century, often to drain marshes), **prickly pear** cactus (from the Americas), citrus groves, bananas, maize, tomatoes, cotton fields, jacaranda, bougainvillea, Washingtonia and other ornamental palms, agave, introduced American mesquite (the native dwarf *Prosopis farcta* is fine). None of these are in the Iron Age.
10. **Hill cover**: since 1050 BCE the hills have gone through cycles of clearing, terracing, abandonment and regrowth. Today's bare slopes are partly the result of later grazing and clearing; today's dense woodland patches are partly regrowth after the 20th century. **Default for 1050 BCE**: a patchwork. Villages with fields, olives and vines around them, grazed scrub between, and real maquis and oak woodland on the unsettled ridges and steep slopes [PLAUS: Langgut et al. 2015 pollen; Iron I survey density (Finkelstein, *The Archaeology of the Israelite Settlement*, 1988)]. The text puts a wood somewhere along the Michmash–Aijalon pursuit [DOC: 1 Sam 14:23–31].

### 6.3 Ground (change)
11. **Terraces**: the dense stone-terrace staircases on today's hills are mostly much later. OSL dating in the sampled Jerusalem highland settings puts the start of terracing in the late Persian to Hellenistic period (~2,200–2,400 years ago, about 400–200 BCE), with big waves of terracing mainly in the last 800 years; don't extend that to every terrace in the land [PLAUS: Gadot et al., *Journal of Archaeological Science: Reports* (2018); "The formation of a Mediterranean terraced landscape: Mount Eitan, Judean Highlands" (2016)]. **Show some local terraces near villages, not whole hillsides of them** (show-look §5.5).
12. **Soil**: hillsides have lost soil to erosion in later periods of clearing and grazing, and later terraces trapped and redistributed it. Where local geomorphology supports it, give unterraced slopes a little more soil between the rocks than a bare modern photograph shows; keep the rock: these hills were always rocky [PLAUS: site-dependent; Gadot et al. on terrace soils].

### 6.4 Water and coast (change)
13. **The Dead Sea**: about **−408 m** around the Late Bronze–Iron transition [PLAUS: Kagan & Langgut et al. 2015, a regional reconstruction with dating uncertainty]; **−441.6 m on 1 December 2026** (Water Authority measurement, as reported) and falling roughly a metre a year. So the ancient lake stood about **33 m higher**: its shore was hundreds of metres to kilometres further inland on the gentle slopes. At −408 m the surface is about 6 m **below** the sill between the basins (~−402 m), so the **southern basin was cut off**: salt flats and local spring-fed wetlands, not a continuous lake, and none of today's industrial evaporation ponds [PLAUS: Bookman et al. 2004 for the sill]. In the DEM, treat −408 m as a **provisional, adjustable** water surface and flood only terrain connected to the northern basin.
14. **The Jordan River**: today a trickle below the Sea of Galilee: about 97% of its historical flow of some 1,250 million m³ a year has been diverted by Israel, Syria and Jordan (EcoPeace's estimate in its rehabilitation roadmap); the Degania dam (1932) regulates the lake's outflow, and Israel's National Water Carrier has drawn on the lake since 1964 [PLAUS: EcoPeace, *Roadmap for the Rehabilitation of the Lower Jordan River*; IWMI Jordan basin history]. In 1050 BCE it is a real river, brown and fast in winter and spring, in a dense green thicket [PLAUS], that "overfloweth all his banks all the time of harvest" [DOC: Josh 3:15] and is crossed at fords, the "passages of Jordan" [DOC: Judg 12:5–6].
15. **Lake Hula** (north, outside our Season 0–1 regions but on the atlas): a lake of about 12–14 km² with papyrus swamps around it, up to ~60 km² in all, drained 1951–1958 [PLAUS: Hula drainage histories]. Restore a natural lake and wetland, using the 20th-century footprint as a provisional stand-in for 1050 BCE.
16. **Marshes**: coastal-plain marshes behind the kurkar ridges and at blocked river mouths, and parts of the Jezreel valley, were drained in the 20th century [PLAUS (verify the Jezreel extent for 1050 BCE)]. Iron I Tel Qasile has hippopotamus bones [PLAUS]. Restore wet ground at river mouths and low valley floors.
17. **The coast**: the shoreline itself has moved little in 3000 years compared with the inland change, but around **Ashdod** much of the inland sand is **recent**: it buries Byzantine remains [PLAUS: Marom & Fantalkin (2025) on Ashdod/Isdud]. Other dune systems along the coast have older Holocene phases [PLAUS: Roskin et al.], so limit this to dated sectors. Near Ashdod, show the coast as a strip of beach and lower dunes backed by kurkar ridges and farmland, not a wide sand sea. Remove the modern harbours and breakwaters; river mouths are seasonally open or blocked by sandbars, by flow and local landform.
18. **Sea of Galilee**: its level is managed today between red lines of about −208.8 m (upper) and −213 m (lower), with an extreme black line near −214.9 m [PLAUS: Water Authority]; evidence for its level around 1050 BCE is limited; use the natural range.

### 6.5 Animals (change)
19. Add back: lion, bear, leopard, wolf, hyena, gazelle, ibex, fallow and roe deer, wild boar, vultures in numbers [DOC/PLAUS as in §5]. Remove: cattle egrets in feedlots, modern breeds, chicken flocks, conspicuously modern pet behaviour (house cats lounging indoors; whether cats were kept as pets is an open question). Keep horses scarce in ordinary villages, reserving them for military and elite contexts [DOC: 1 Sam 8:11; 13:5].

### 6.6 Sky
20. No contrails, no light glow on the horizon at night, no haze from traffic; but smoke from hearths, kilns and field burning, and dust [show-look §5.4].

## 7. The atlas and the Blender sets: shared rules

### 7.1 The terrain data
- **Copernicus GLO-30 is a surface model (DSM), not a bare-earth model.** It includes the tops of buildings and tree canopy. Over Jerusalem, Ramallah, Bethlehem, Hebron and the coastal cities, and over the planted forests, the "ground" is roofs and treetops [PLAUS: Copernicus DEM product handbook]. Before using it for a set:
  1. Mask the modern built-up areas (OpenStreetMap building and landuse polygons) and the forest plantations.
  2. Fill them from the surrounding ground (inverse-distance or a smooth surface); hand-sculpt where a known hill shape matters (the City of David spur, a tell).
  3. Fill quarries and road cuts; remove road embankments and dams; flood reservoirs out.
  4. Lower the Dead Sea's modern exposed shore back under −408 m water.
- **Credit**: use the exact notice in the Copernicus DEM licence (Article 3) for modified data. The notice begins "produced using Copernicus WorldDEM-30 © DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018 provided under COPERNICUS by the European Union and ESA; all rights reserved" (copy it from the licence PDF before publishing; show-look §8.3).
- The atlas preview currently uses Mapzen/AWS terrain tiles; switch to a GLO-30 build when stage B starts.

### 7.2 Tells
A tell (a mound of earlier towns) **grows**, but also erodes, gets levelled and cut into, and is reshaped by excavation. In 1050 BCE it lacks its later layers and its excavation trenches. A single subtraction won't recover the old surface: reconstruct the occupation surface from the site's dated plans, sections and absolute elevations, area by area, and remove trenches and spoil heaps.

### 7.3 Vegetation scatter (Blender)
Three scatter sets, used in every region file:
- **Maquis**: Palestine oak (shrub form, 1.5–4 m, dense, dark green), lentisk, terebinth (5–8 m), strawberry tree; on north-facing slopes and unsettled ridges; density by slope and aspect.
- **Garrigue/batha**: low grey-green cushions (thorny burnet, sage, thyme), 0.3–0.8 m, between rocks, on grazed land near villages; straw-coloured from June.
- **Cultivated**: olive groves (grey-green; tree spacing a provisional visual choice, try 4–8 m), vineyards (low vines sprawling on the ground or propped on stones and forked sticks as the default; no modern wire trellises) [DRAMA: visual choices; PLAUS: ground-trained vines are plausible], fig and pomegranate near houses, grain fields as textured planes on valley floors and gentle slopes, with stone piles and field-edge walls.
Plus rock: limestone outcrop and scree assets in the hill colour (grey crust, cream fresh faces, red soil in the cracks).

### 7.4 Prompt language shared by all land shots
Add to the establishing template (show-look §9.4) for any hill-country shot:

> rocky limestone hills with grey weathered outcrops and red-brown soil between the rocks, dark green scrub oak and terebinth on the upper slopes, grey-green olive groves and small grain fields on the lower slopes and valley floor, a small hilltop village of flat-roofed stone houses, footpaths and worn dirt tracks on the hillside, no modern roads, no modern buildings

Never write "desert" for the hill country, and never write "forest" for more than a patch unless the region file says so.

## 8. Sources used across this layer

- Aharoni, Y. *The Land of the Bible: A Historical Geography*, 2nd ed., trans. A. F. Rainey (Westminster, 1979).
- Rainey, A. F. & Notley, R. S. *The Sacred Bridge: Carta's Atlas of the Biblical World* (Carta, 2006).
- Zohary, M. *Geobotanical Foundations of the Middle East* (1973); *Plants of the Bible* (Cambridge, 1982).
- Langgut, D., Finkelstein, I. & Litt, T. "Climate and the Late Bronze Collapse: New Evidence from the Southern Levant", *Tel Aviv* 40 (2013).
- Langgut, D. et al. "Vegetation and Climate Changes during the Bronze and Iron Ages (~3600–600 BCE) in the Southern Levant Based on Palynological Records", *Radiocarbon* 57 (2015).
- Finkelstein, I. & Langgut, D. "Climate, Settlement History, and Olive Cultivation in the Iron Age Southern Levant", *BASOR* 379 (2018).
- Kagan, E. J., Langgut, D. et al. "Dead Sea Levels during the Bronze and Iron Ages", *Radiocarbon* 57 (2015).
- Bookman (Ken-Tor), R. et al. "Late Holocene lake levels of the Dead Sea", *GSA Bulletin* 116 (2004).
- Gadot, Y. et al. "OSL dating of pre-terraced and terraced landscape: land transformation in Jerusalem's rural hinterland", *JAS: Reports* (2018).
- Tsahar, E. et al. "Distribution and Extinction of Ungulates during the Holocene of the Southern Levant", *PLoS ONE* 4 (2009).
- Finkelstein, I. *The Archaeology of the Israelite Settlement* (IES, 1988).
- Copernicus DEM (GLO-30/GLO-90), ESA/Airbus; sampled via the Open-Meteo elevation API.
- OpenBible.info geocoding (CC BY 4.0), as in `atlas/places.json`.

## 9. Open questions
- Decided (Cody, 2026-12-18): Samuel's Ramah is al-Ram in Benjamin; Ramathaim-zophim stays in Ephraim, flashback only. (See the Ephraim file.)
- Decided (Cody, 2026-12-18): Gibeah is Tell el-Ful, a modest village with one large pillared house for Saul's family, no fortress. (See the Benjamin file.)
- Rainfall table: replace the rounded figures with official normals before any on-screen use.
