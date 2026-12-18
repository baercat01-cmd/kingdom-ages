# Episode 1 map sequences

Five animated maps for S1 Ep 1 (`seasons/season-1/ep01-script.md`, Act 1 and the Act 3 walking montage).
Each is 1920×1080 at 30 fps, H.264 at CRF 23, with no audio.

| Clip | Length | Script beat |
|---|---|---|
| `01_land_1050bc` | 15 s | Act 1 opening: drift east from the five Philistine cities into the hill country; Ammon and Moab as regions; Egypt off map |
| `02_ark_journey` | 15 s | Shiloh → Ebenezer/Aphek (1 Sam 4), then Ashdod → Gath → Ekron → Beth-shemesh → Kirjath-jearim (5:1–7:1) |
| `03_samuel_circuit` | 13 s | Ramah → Bethel → Gilgal → Mizpeh → Ramah (7:16–17); after it is drawn, a marker keeps going round |
| `04_beersheba` | 10 s | Pan from Ramah to Beersheba, "the far south end of the land" (8:2) |
| `05_saul_search` | 15 s | Gibeah → mount Ephraim → Shalisha → Shalim → Benjamin → Zuph (9:4–5), dashed and labelled as our reconstruction |

- **Video files:** `C:\Users\baerc\KingsData\renders\maps\ep01_map_*.mp4`, kept outside OneDrive.
- **Poster frames and 9:16 centre crops:** `maps/posters/`.

## Build

```
python -W ignore maps/build_maps.py                  # all maps; or name some: 03_samuel_circuit
python -W ignore maps/build_maps.py --poster         # stills only (about 20 s for all five)
```

How a clip is made:
- `build_maps.py` builds a shaded-relief base for each map and draws every frame with PIL. It also prints a **9:16 check**: whether each key place stays inside the centre third of the frame (x 640–1280) while it matters.
- `encode.py` runs in Blender (CPU, background) and encodes the frames with its built-in ffmpeg. The frames are deleted afterwards.
- Everything is CPU only; nothing touches the GPU.

**Why not HyperFrames (show-look §8.3):** this machine has no ffmpeg or headless Chromium, and the disk is tight. The map specs in `MAPS` are plain data (camera keys, places, routes, timings), so a HyperFrames port can reuse them and the base images unchanged.

## Data and decisions

- **Terrain:**
  - Copernicus DEM GLO-90 tiles N31–N32 × E034–E036, with GLO-30 N31/N32 E035 used where a map is fine enough (under 60 m per pixel). The tiles are in `C:\Users\baerc\KingsData\dem\`.
  - The credit line is on every frame.
  - At map scale, modern roads and towns don't show in the relief, and no modern borders, roads or towns are drawn.
- **Dead Sea:** water up to **−408 m**, our working early Iron Age level (`bible/land/jordan-valley-gilgal-jericho.md`, after Kagan et al. 2015), instead of today's −441 m. The southern basin follows the DEM and is not hand-corrected. [PLAUS]
- **Coastline:** the modern line is used. Change since the Iron Age is small at this scale.
- **Ground colour:**
  - Elevation tint plus a rain-shadow blend: pale ochre east of the watershed and in the south, with steppe returning on the Transjordan plateau.
  - Valley floors are a touch greener.
  - Muted, matching show-look §4 and §8.3.
- **Dots:** solid means high confidence (atlas score 800 or more), hollow means medium (500–799), and hollow with "?" means low (under 500). The scores come from `atlas/places.json`, and the modern site name is set small and italic under each place.
- **Village dots on map 1 are schematic,** not real sites. They are ridge-top highs in the hill country, placed more densely in Ephraim than in Judah, following the Iron I settlement pattern (Finkelstein, *The Archaeology of the Israelite Settlement*, 1988). [PLAUS]
- **Routes:** least-cost paths over the terrain (Tobler's hiking function, about 220 m cells, no crossing water), then smoothed. They follow passes and valleys instead of straight lines. For example, Ekron → Beth-shemesh runs up the Sorek, and Bethel → Gilgal goes down to the Jordan valley. [PLAUS]
- **Labels** use KJV names: Mizpeh (7:16), Kirjath-jearim, Beth-shemesh, Ashkelon (Josh 13:3), "the great sea", "salt sea" and "the south".
- **Saul's loop** (Cody's decision, 2026-12-18: drawn as a loop and labelled as a reconstruction):
  - *Shalisha:* a ring of about 5 km around Kafr Thulth (32.16 N, 35.045 E). That is where the name Baal-shalishah (2 Kgs 4:42) is usually thought to survive. Eusebius' Baithsarisa (Khirbet Sirisya) is about 5.6 km south, and Kallai proposed Khirbet Marjameh instead. OpenBible rates the region around Kafr Thulth about 60%. Sources: [Wikipedia, Baal-shalisha](https://en.wikipedia.org/wiki/Baal-shalisha); [OpenBible, Shalishah](https://openbible.info/geo/ancient/a25f8e2/shalishah).
  - *Shalim:* a ring toward Ophrah (et-Taiyibeh), following the common link with "the land of Shual" (1 Sam 13:17). This one is weaker. [PLAUS]
  - *Zuph:* a ring around Ramah, since Samuel's family were Zuphites of Ramathaim-zophim (1:1). The atlas places Ramah at er-Ram.
  - *Unlabelled waypoints:* one in mount Ephraim (north along the ridge) and one on the western slopes, so that the line reads as a loop.
