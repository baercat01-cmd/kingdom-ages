# Free/Open-Source Toolchain: Terrain, Maps, 3D Sets, Atlas, Voices, Music, Editing (as of 2026-12-17)

Scope: "Kings of Israel" (Samuel/Saul, c. 1100-1000 BCE). Laptop: Windows 11, RTX 5060 Laptop 8 GB VRAM, 32 GB RAM. About 25 searches. Many results were search-engine summaries rather than fully fetched pages, so treat exact numbers as "verify before relying on them". Licenses are flagged because the channel is commercial (YouTube monetization, Patreon, a possible app).

## 1. Terrain elevation and satellite imagery for Israel/Palestine/Jordan

### Takeaway
Copernicus DEM GLO-30 (30 m, free worldwide, attribution required) is the best free base terrain. SRTM 1-arc-second (30 m) is the fallback. I found no confirmed free high-resolution national DTM from the Survey of Israel. Sentinel-2 imagery (10 m) is free for any use, including commercial, with attribution. It is useful for land-cover color reference, but at 10 m it is too coarse for close-up ground textures.

### Cited Findings
- Copernicus DEM GLO-30: worldwide free licence, rights "worldwide and without limitation in time". Distributing the data requires the credit "© DLR e.V.", and modified data needs a notice that it was "created using Copernicus WorldDEM-30 © DLR e.V." — [Copernicus DEM licence PDF](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf); [Copernicus DEM collection](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)
- GLO-30 is offered free to the general public under the licence terms. A small set of country tiles is unreleased. An older Earth Engine page lists Armenia and Azerbaijan as exceptions, and the newer 2024_1 page does not mention them. Israel, Palestine and Jordan are not named as exceptions in what I found — [AWS listing](https://aws.amazon.com/marketplace/pp/prodview-yl3hc4awgb5pu); [Earth Engine GLO-30 2024_1](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_DEM_GLO30_2024_1?hl=es-419)
- The search did not surface an explicit "commercial use" clause. The licence grants non-exclusive reproduction and other rights worldwide. Read the full PDF before commercial use — [Copernicus DEM licence PDF](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf)
- SRTM 1 arc-second (~30 m) covers Israel and can be downloaded from USGS EarthExplorer. Commercial Israeli DEMs (20-90 m nationally, 5-10 m for cities) are sold by distributors such as LandInfo — [LandInfo Israel](https://landinfo.com/country/israel-topographic-map-data-satellite-imagery); [GISGeography free DEMs](https://gisgeography.com/free-global-dem-data-sources/)
- The Survey of Israel is the national mapping agency. Israeli open data is published on data.gov.il, and licences vary per dataset. I could not confirm a free DTM there. OpenDEM Searcher lists free high-resolution DTMs by country, but Israel's coverage is unverified — [Survey of Israel (Wikipedia)](https://en.wikipedia.org/wiki/Survey_of_Israel); [data.gov.il portal](https://atlas.co/data-portals/data-gov-il/); [OpenDEM Searcher](https://www.opendem.info/opendemsearcher/)
- Sentinel-2: the Copernicus data policy makes all Copernicus data free for anyone to use for any reason. Use is governed by the EU Legal Notice on Copernicus Sentinel data. USGS calls it "public domain", which simplifies the actual terms — [Copernicus Sentinel data licence](https://ecds.ecmwf.int/licences/ec-sentinel); [EU: What is Copernicus](https://eu-space.europa.eu/programmes/earth-observation-copernicus/what-copernicus); [USGS Sentinel-2 T&C](https://www.usgs.gov/media/files/sentinel-2-terms-and-conditions)
- Derived mosaics have their own terms. EOX Sentinel-2 cloudless is described as commercially usable with attribution, but EOX also says its 2018-2021 data is non-commercial. These sources conflict — [OSM wiki Sentinel-2](https://wiki.openstreetmap.org/wiki/Sentinel-2); [OSM wiki EOX](https://wiki.osm.org/wiki/Eox.at)

### Inferences
- Practical pick: Copernicus GLO-30 as the master heightmap for the whole region, for the atlas and for wide establishing shots. For hero locations (Gibeah/Tell el-Ful, Michmash pass/Wadi Suwenit, Shiloh/Khirbet Seilun, Ramah, Philistine tells), hand-sculpt detail in Blender on top of the 30 m base, because 30 m cells are too coarse to show tell slopes, terraces and wadis at human eye level.
- Modern terrain is not ancient terrain: tells have grown, and modern quarrying, roads and settlements have changed the landscape. Remove modern features by hand, and treat Sentinel-2 color as a modern-vegetation reference only.
- Credit lines to keep in the video descriptions and the atlas: "Contains modified Copernicus Sentinel data [year]" (the common wording; verify it against the legal notice) and the DLR WorldDEM-30 notice.

### Gaps
- ALOS AW3D30 licence and its quality compared with GLO-30 over the Levant: not researched (call budget).
- Whether data.gov.il or the Survey of Israel offers a free DTM finer than 30 m: unconfirmed.
- Exact Sentinel attribution wording: not quoted directly from the legal notice.

## 2. Ancient geography data (biblical sites, gazetteers, roads)

### Takeaway
OpenBible.info's Bible Geocoding Data (CC BY, with a per-identification confidence score) is the best free starting layer for biblical place names. Pleiades (CC BY) adds scholarly ancient-place records. Itiner-e is a high-quality open roads dataset, but it covers Roman roads, which are later than the Iron Age. Iron Age routes would have to be drawn by hand from scholarship.

### Cited Findings
- OpenBible.info Bible Geocoding Data is on GitHub under Creative Commons Attribution, usable "for any purpose" with credit to OpenBible.info. Each identification carries confidence tags from confidence_yes ("no substantial doubt") through likely, possible and unlikely to confidence_no ("identification is wrong"). The tags are aggregated into a weighted score, for example yes = +30 and no = -20 — [Bible-Geocoding-Data repo](https://github.com/openbibleinfo/Bible-Geocoding-Data); [OpenBible geo](https://www.openbible.info/geo)
- A project that reuses this data (BYU "Scriptures, Mapped") warns that many geocoded biblical place names are "somewhat speculative" — [BYU Scriptures Mapped](https://scriptures.byu.edu/mapscrip/)
- Pleiades: all content is under a Creative Commons Attribution licence. The latest data is on GitHub (isawnyu/pleiades-datasets), with numbered releases on Zenodo and in NYU's archive. Older posts cite CC BY 3.0, and the current version was not confirmed — [Pleiades Datasets on Zenodo](https://zenodo.org/records/8206033/latest); [Pleiades blog](https://pleiades.stoa.org/news/blog/pleiades-datasets-version-1.1)
- Itiner-e: an open high-resolution dataset of Roman Empire roads, published in Scientific Data in 2025. Segments link to Pleiades places. The static 2024 version is on Zenodo as GeoJSON, GeoPackage and shapefile. The About page says CC BY 4.0, while DataHub lists the licence as unknown — [Zenodo Itiner-e](https://zenodo.org/records/17122148); [Scientific Data paper](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12592351/); [About Itiner-e](https://itiner-e.org/about)

### Inferences
- Build a site database (a spreadsheet or GeoJSON file) keyed on OpenBible IDs. Add fields for Pleiades ID, the preferred modern identification, its confidence, the excavation report citation and the "what it looked like c. 1050 BCE" notes. This one file can feed the Blender sets, the atlas and the show notes.
- Show the confidence levels in the atlas, for example solid pins for certain sites and dashed pins for disputed ones. That is honest and fits the "research app" idea.
- Itiner-e is useful as a guide to natural corridors, because many Roman roads follow older routes. Do not present them as Iron Age roads.

### Gaps
- Digital Atlas of the Roman Empire / Ancient World Mapping Center (AWMC) licences and layers: not researched.
- Open site plans for specific sites (Tell el-Ful, Shiloh, Khirbet Qeiyafa, Tel Miqne-Ekron, Ashkelon, Gath/Tell es-Safi): not researched. These mostly come from excavation reports and journal articles, and their copyrighted drawings should be redrawn, not copied.
- An open dataset of Iron Age routes (for example the Way of the Sea or the Ridge Route) as GIS: not found.

## 3. Blender workflow (real terrain, Iron Age architecture, assets, scatter, AI passes)

### Takeaway
Blender (free) plus a terrain importer such as BlenderGIS, Blosm or the newer SRTM Terrain Importer on extensions.blender.org brings in real ~30 m terrain. Poly Haven's CC0 assets are fully free for commercial use. Licence terms for BlenderKit's free tier were not confirmed.

### Cited Findings
- BlenderGIS can fetch NASA SRTM elevation or import a georeferenced DEM raster as a displacement texture. This is how Copernicus GLO-30 GeoTIFFs would be brought in — [BlenderGIS: Import DEM grid](https://github.com/domlysz/BlenderGIS/wiki/Import-DEM-grid)
- Blosm imports OpenStreetMap data and terrain (about 30 m resolution) with global coverage — [Blosm docs](https://github.com/vvoovv/blosm/wiki/Documentation)
- SRTM Terrain Importer, on Blender's official extensions site, imports SRTM 1-arc-second (30 m) terrain with real elevations and an adjustable vertical scale — [extensions.blender.org: SRTM Terrain Importer](https://extensions.blender.org/add-ons/srtm-terrain-importer/versions)
- Terrainmixer is procedural, not real-elevation, and supports Blender 4.2 LTS and later. TerrainLab, a paid tool, requires Blender 5.0 or later — [Terrainmixer](https://extensions.blender.org/add-ons/terrainmixer/); [TerrainLab](https://superhivemarket.com/products/terrainlab-realistic-terrain-generator?variant=26006)
- Poly Haven: every asset is CC0 and usable "for absolutely any purpose", including commercial work. You may not claim authorship or relicense the assets. Poly Haven's Blender add-on is a separate paid product — [Poly Haven license](https://polyhaven.com/license); [Poly Haven FAQ](https://polyhaven.com/faq)
- BlenderKit: the only evidence found is a forum comment saying assets are either "free" or "pro" (pro needs a subscription). Official terms for commercial use of free assets were not confirmed — [BlenderArtists thread](https://blenderartists.org/t/qestion-about-the-blendkit-asset-library-and-how-free-it-is/1656008)

### Inferences
- Beginner workflow: (1) download a GLO-30 tile as GeoTIFF; (2) import it with BlenderGIS (set the CRS to a UTM zone, for example UTM 36N for central Israel); (3) cut out the 2-5 km area around each site; (4) add a subdivided, hand-sculpted layer for tells, terraces and wadis; (5) model buildings at real metric scale (Blender units = meters); (6) scatter olive trees, rocks, shrubs and grass with Geometry Nodes, which are built in and free; (7) render the camera views with Mist/Z depth, normal and Freestyle/line passes for the AI restyle step.
- Build a reusable "Iron Age kit" once and reuse it everywhere: a four-room house, a pillared house, a casemate wall segment, a city-gate module (chambered gate), a threshing floor, a cistern, a tent, a high place or altar. A modular kit keeps sets consistent across episodes.
- Use Poly Haven for rocks, ground textures, HDRI skies and some vegetation. Avoid any asset whose licence is unclear.

### Gaps
- Free Blender scatter add-ons (for example the current state of Geo-Scatter) and their licences: not researched.
- Whether any CC0 or open Iron Age Levant architecture models exist (for example Sketchfab CC-BY): not researched.
- Exact current Blender version and whether BlenderGIS is maintained for it: not confirmed; a community fork exists ([VaclavC/BlenderGIS](https://github.com/VaclavC/BlenderGIS)).

## 4. Render-to-photoreal (ControlNet / VACE) and world-generation tools

### Takeaway
The proven route is: Blender render plus depth/line passes, then ComfyUI with Wan VACE control. On 8 GB the 1.3B VACE model is realistic, at about 480p. The 14B model needs quantized GGUF weights and offloading, which is slow, so rent a GPU for hero shots. "Generate a 3D world" tools (World Labs Marble, Tencent HunyuanWorld) produce good-looking but invented geography, so they do not satisfy the "real terrain, real scale" requirement. At most they are useful for filler backgrounds.

### Cited Findings
- A public Blender-to-ComfyUI workflow drives Wan VACE with Blender's depth, outline or pose passes. Depth Anything 3 is offered as a fallback when no Blender depth pass exists — [RunComfy Blender-to-ComfyUI 2.0](https://www.runcomfy.com/comfyui-workflows/blender-to-comfyui-ai-renderer-2-0-workflow-cinematic-video-output); [Civitai version](https://civitai.com/models/2507175/blender-to-comfyui-ai-renderer-20-workflow-or-cinematic-video-output)
- The official ComfyUI VACE tutorial lists the 1.3B model at about 7 GB, better suited to 480p, and offers an FP8 text encoder for lower VRAM. The 14B file is about 32 GB at fp16 — [ComfyUI docs: Wan VACE](https://docs.comfy.org/tutorials/video/wan/vace)
- With depth control, "the background will still be different but will have a similar geometry" to the control video. Wan2GP runs Wan on as little as 6 GB VRAM with offloading — [Wan2GP VACE notes](https://huggingface.co/vidfom/wan2gp/blob/main/docs/VACE.md); [Banodoco Wan KB](https://nathanshipley.github.io/banodoco-kb/kb/wan/index.html)
- One guide suggests Q4_K_S GGUF quantization for 14B under 12 GB VRAM. No verified 8 GB recipe for 14B was found — [Stable Diffusion Art: Wan VACE v2v](https://stable-diffusion-art.com/wan-vace-v2v/)
- World Labs Marble exports Gaussian splats (.spz/.ply) and meshes. The official docs say high-quality GLB mesh export and commercial rights need the Pro plan, reported at $35/month, and that the Free plan cannot export. Third-party sources disagree on some tier details — [Marble splat export docs](https://docs.worldlabs.ai/marble/export/gaussian-splat/index.md); [World Labs API pricing](https://docs.worldlabs.ai/api/pricing); [InVideo on Marble](https://invideo.io/blog/world-labs-marble-3d-worlds/)
- HunyuanWorld 1.0: "Community License", reported to allow commercial use worldwide except in the EU, UK and South Korea, with a separate licence needed above 1M monthly active users. Described as "source available" rather than open source. Supports mesh export. HY-World 2.0 was released on 2026-04-15 under its own community licence, with some components listed as "coming soon" — [CGWORLD](https://cgworld.jp/flashnews/01-202508-HunyuanWorld.html); [HF model card](https://huggingface.co/tencent/HunyuanWorld-1); [The Neuron](https://www.theneuron.ai/explainer-articles/tencent-just-open-sourced-a-3d-world-generator); [NYU Shanghai RITS on HY-World 2.0](https://rits.shanghai.nyu.edu/ai/tencent-open-sources-hy-world-2-0-a-multi-modal-3d-world-model/)

### Inferences
- Make Blender the source of truth for geography and scale, and let AI handle only the "photoreal skin". Lock each shot's depth and line passes so that repeat shots of the same location stay consistent.
- Laptop plan: do stills and image restyles (depth ControlNet on an image model) and 1.3B VACE previews overnight on the laptop. Rent a 24-48 GB GPU only for final 14B or 720p hero clips. (GPU rental costs belong to the companion research track.)
- Splat and world-model tools may later help the interactive atlas (walkable splats), but invented terrain must not replace the real-DEM sets.

### Gaps
- Open-source Gaussian splatting tools (for example Brush, Postshot free tier, gsplat) for turning Blender sets into web-viewable splats: not researched.
- Wan Fun Control specifics and newer 2026 video-control models: not researched in depth.

## 5. Interactive atlas (web and 3D)

### Takeaway
MapLibre GL JS (open source) plus free Mapterhorn terrain tiles (no API key) is the cheapest path to a 3D-terrain web atlas that can be hosted on Vercel. CesiumJS is Apache-2.0, but the Cesium ion free "Community" plan is for non-commercial use and evaluation only, so a monetized atlas on ion services needs a paid plan or self-hosted data.

### Cited Findings
- MapLibre GL JS builds a 3D terrain mesh from raster-DEM tiles; you enable it with `map.setTerrain()` and an exaggeration value. 3D terrain has been available since v2 — [MapLibre 3D terrain example](https://maplibre.org/maplibre-gl-js/docs/examples/3d-terrain/); [MapLibre terrain3d news](https://maplibre.org/news/2022-05-20-terrain3d/)
- Mapterhorn: an open terrain data project. Its tiles are free with no key, 512 px, global up to z12, Terrarium-encoded (which MapLibre supports), served at tiles.mapterhorn.com/tilejson.json and on Source Cooperative. Data licence terms were not confirmed — [Protomaps blog on Mapterhorn](https://protomaps.com/blog/mapterhorn-terrain/); [DEV tutorial](https://dev.to/mierune/building-a-3d-map-application-using-mapterhorn-terrain-data-elo); [Source Cooperative](https://source.coop/mapterhorn/mapterhorn)
- Cesium ion Community plan: free for individuals, personal and non-commercial use; 5 GB storage and 150 GB/month streaming. Staff say commercial use needs a paid plan "regardless of data usage". CesiumJS itself is Apache 2.0 — [Cesium ion pricing](https://cesium.com/platform/cesium-ion/pricing/); [Cesium forum: commercial terrain](https://community.cesium.com/t/terrain-data-if-the-monthly-data-usage-is-within-the-free-range-can-i-still-use-it-for-free-for-commercial-purposes/28585); [Cesium forum: CesiumJS commercial](https://community.cesium.com/t/are-cesiumjs-commercial-uses-paid/21212)

### Inferences
- Phase 1 atlas: MapLibre + Mapterhorn terrain (or self-hosted GLO-30 converted to Terrarium/PMTiles) + the site GeoJSON from section 2 + episode links. It can be a static site on Vercel, and per-site 3D views can use glTF models exported from Blender (for example through three.js or deck.gl layers).
- Phase 2 explorable world: Unreal Engine or Cesium for Unreal, or a web splat viewer, reusing the same Blender sets.

### Gaps
- deck.gl integration, Unreal/Cesium for Unreal licence terms and Vercel bandwidth limits for terrain tiles: not researched.
- Mapterhorn data licence and attribution requirements: not confirmed.

## 6. Voices (open-source TTS / cloning vs ElevenLabs)

### Takeaway
For commercial use on 8 GB, the safe open picks are Chatterbox (MIT, zero-shot cloning from about 5-10 s of clean audio, roughly 2-4 GB VRAM for TTS only) and Qwen3-TTS (Apache-2.0, 3-second cloning, natural-language emotion/style instructions). Avoid XTTS-v2 (non-commercial licence), Fish Audio S2 (research/non-commercial) and VibeVoice (Microsoft discourages commercial use; its code/weights were partly pulled). IndexTTS2 uses a custom bilibili licence with conflicting readings. ElevenLabs Creator (~$22/month) includes a Professional Voice Clone of your own voice.

### Cited Findings
- November 2026 roundup (licences verified 2026-11-18): Chatterbox Multilingual V3, 500M, MIT, zero-shot cloning, 23+ languages; the English model has "exaggeration"/CFG emotion controls. Qwen3-TTS 0.6B/1.7B, Apache-2.0, 3-second cloning (Base), style and emotion through natural-language instructions (CustomVoice). Kokoro-82M, Apache-2.0, no cloning, runs on CPU. VibeVoice-Realtime-0.5B, MIT, but its model card does not recommend commercial use. Kyutai TTS 1.6B, CC-BY-4.0. Fish Audio S2 Pro, research licence, non-commercial — [andrew.ooo, Best Open-Source TTS 2026](https://andrew.ooo/answers/best-open-source-text-to-speech-models-2026/)
- One source says Chatterbox became "retired research" in August 2026 but is still public under MIT. Another November 2026 roundup still calls it the strongest permissively licensed cloning engine. XTTS v2 is CPML (non-commercial). VibeVoice TTS code was removed in September 2025 — [Bitdoze roundup](https://www.bitdoze.com/md/best-open-source-tts.md); [Pinggy 2026](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/); [Modal blog](https://modal.com/blog/open-source-tts)
- Chatterbox VRAM (NVIDIA's packaged build): about 2.3 GB for Turbo TTS only and about 3.5 GB for Multilingual TTS only. The full ASR+LLM+TTS pipeline needs about 8.5 GB or more. Reference audio of about 5-10 s is enough; clean, single-speaker audio matters more than length — [NVIDIA Chatterbox model card](https://docs.nvidia.com/ace-for-games/chatterbox-tts/nvigi-chatterbox-model-card.html); [Clore.ai guide](https://docs.clore.ai/guides/audio-and-voice/chatterbox-tts); [Strix Halo writeup](https://medium.com/@bkpaine1/voice-cloning-on-amd-strix-halo-running-chatterbox-tts-with-native-gpu-acceleration-fa4a3db5e82c)
- IndexTTS2: bilibili "Model Use License Agreement" (custom). It grants a worldwide royalty-free limited licence, with a clause for products above 100M monthly users. One conversion card calls it non-commercial. The upstream repo directs commercial use to a bilibili contact. Sources conflict — [index-tts GitHub](https://github.com/index-tts/index-tts); [ScanCode licence DB](https://scancode-licensedb.aboutcode.org/bilibili-model-ula-2025-09-09.html); [MLX conversion card](https://huggingface.co/mlx-community/IndexTTS-2-MLX)
- ElevenLabs: Professional Voice Cloning starts at the Creator tier (~$22/month, about 121k credits/month, 1 PVC slot). PVC needs 30+ minutes of audio plus voice-captcha verification and can only clone your own voice. Pro is ~$99/month (about 600k credits, 44.1 kHz PCM API output). Sources disagree on Starter ($5 vs $6) and Scale prices — [eesel.ai ElevenLabs pricing](https://eesel.ai/blog/elevenlabs-pricing); [BIGVU 2026](https://bigvu.tv/blog/elevenlabs-pricing-2026-plans-credits-commercial-rights-api-costs/); [ElevenLabs API pricing](https://elevenlabs.io/sv/pricing/api)

### Inferences
- He narrates himself, so TTS is needed only for 1-2 character lines per episode, plus pickups later. Recommended setup: Chatterbox (exaggeration control suits dramatic lines) and Qwen3-TTS (instruction-based emotion), both run locally in ComfyUI or Gradio. Give each character a fixed reference clip saved in the character bible, so the "same character, same voice" rule holds.
- For his own pickup clone: record a clean 10-30 s reference for zero-shot use now. In parallel, archive all narration as dry WAV (no music, no reverb), so 30+ minutes exists later if he wants ElevenLabs PVC or fine-tuning.
- Recording practice: generic best practice not verified in this research is a quiet, soft-furnished room, a consistent mic distance, 48 kHz/24-bit WAV, no noise reduction baked in, and a varied emotional range.

### Gaps
- F5-TTS (code MIT, but its pretrained weights have historically been CC-BY-NC, which needs verification), Dia, OpenAudio and Higgs Audio: not verified this session.
- Formal side-by-side listening benchmarks: not found.

## 7. Music and sound effects

### Takeaway
ACE-Step 1.5 (MIT) is the leading open music model. Freesound is usable if you keep only CC0 and CC BY clips (credit CC BY) and skip CC BY-NC. YouTube is moving to exclude fully AI-generated music from subscription payouts, and AI tracks can still trigger Content ID through fingerprint collisions or other people registering AI output. Prefer music where a human has meaningfully shaped or arranged the AI material, keep the project files, and keep music secondary to narration.

### Cited Findings
- ACE-Step 1.5: the model card and README state the MIT licence. ACE-Step v1 was Apache 2.0. Commercial use of outputs is asserted only by an unofficial mirror — [ACE-Step 1.5 GitHub](https://github.com/ACE-Step/ACE-Step-1.5); [HF model card](https://huggingface.co/ACE-Step/acestep-v15-base/blob/main/README.md); [ACE-Step v1 card](https://huggingface.co/ACE-Step/ACE-Step-v1-3.5B)
- Freesound: the uploader chooses the licence per sound (CC0, CC BY or CC BY-NC). CC0 and CC BY allow commercial use, and CC BY requires attribution. CC BY-NC is non-commercial — [Freesound (Wikipedia)](https://en.wikipedia.org/wiki/Freesound); [Freesound forum](https://freesound.org/forum/legal-help-and-attribution-questions/38292)
- YouTube plans to exclude fully AI-generated tracks from subscription payouts. Suno's CEO backed the move publicly in December 2026. What counts as "fully" AI is unclear — [Music Business Worldwide](https://www.musicbusinessworldwide.com/plot-twist-suno-backs-youtube-move-to-demonetize-100-ai-music/); [Tubefilter 2026-12-07](https://www.tubefilter.com/2026/12/07/youtube-demonetizing-ai-music/)
- Content ID matches fingerprints and does not detect AI origin. Claims on AI music come from collisions, voice-likeness disputes, or AI providers and users registering outputs. In May 2026 YouTube let creators swap claimed music for royalty-free AI instrumentals — [Creative AI News](https://www.creativeainews.com/articles/ai-music-youtube-content-id-claims-2026/); [Complete Music Update](https://completemusicupdate.com/youtube-to-let-video-creators-swap-out-content-id-tracks-for-royalty-free-ai-substitutes); [YouTube Help: Content ID claims](https://support.google.com/youtube/answer/6013276?hl=en)

### Inferences
- The payout change seems aimed at music uploads (songs earning subscription revenue). Its effect on a narrated documentary with an AI underscore is unclear, which is a further reason to keep music as background and to add human editing or arrangement.
- Never use Suno or Udio "ambient" packs without reading the plan's commercial terms. Keep a licence log (track, source, licence, date).

### Gaps
- YouTube's official policy text on AI music in non-music videos: not located.
- YouTube Audio Library and other free SFX libraries: not researched.

## 8. Editing, subtitles and dual cuts

### Takeaway
DaVinci Resolve (free) is the recommended editor. It runs on a single RTX 50 GPU, but some GPU codec acceleration and AI features are Studio-only, and scripting was removed from the free version in v21.1. Avoid CapCut for this IP-heavy project because of its broad perpetual user-content licence. One project can hold a "YouTube" timeline and an "Uncut" timeline that share the same media.

### Cited Findings
- Resolve Free supports only one GPU. Puget Systems says that on Windows the free version is limited to native (CPU) encoding for H.264/HEVC, while macOS free has hardware encoding. Resolve Studio adds GPU decode/encode, full OpenFX and AI. RTX 50-series 4:2:2 hardware encode/decode is a Studio feature. Free-version scripting was removed starting in v21.1. Several of these sources date from 2024-2025 — [Puget Systems](https://www.pugetsystems.com/labs/articles/what-h-264-and-h-265-hardware-decoding-is-supported-in-davinci-resolve-studio-2122/); [NVIDIA blog on RTX Blackwell + Resolve](https://blogs.nvidia.com/blog/rtx-ai-garage-studio-adobe-premiere-davinci-resolve-blackwell/); [LTT forum](https://linustechtips.com/topic/1591210-resolve-free-version-gpu-support/)
- CapCut's June 2025 terms led to reports of an irrevocable, perpetual, royalty-free licence over user content, including name, image and voice, which survives account deletion. CapCut says the user-content section did not change — [TechRadar](https://www.techradar.com/pro/popular-video-editing-app-capcut-wants-to-use-any-content-you-produce-for-free-forever-heres-what-you-should-know); [Larry Jordan](https://larryjordan.com/articles/caution-capcut-changed-their-license-and-may-own-your-content/); [CapCut statement](https://capcut.com/resource/about-capcut-terms-of-service)

### Inferences
- Dual-cut method in Resolve: build the master "Uncut" timeline; duplicate it as "YouTube"; on the YouTube copy, swap gore shots for alternate angles, cutaways or implied-violence shots on a separate video track. Keep alternates on V2 in the master so swaps are quick, and render both from the same project.
- The Studio licence (a one-time purchase) may be worth it later for GPU encoding and AI tools. Verify the current price.
- Subtitles: Resolve has built-in transcription (verify whether it is free or Studio-only). Free alternatives are faster-whisper or Whisper to SRT, imported into Resolve.

### Gaps
- Kdenlive's current state and NVENC support, faster-whisper licence/VRAM, and whether Resolve Free transcription/subtitle generation is available in the current version: not verified this session.
- An official Blackmagic codec list for the free version on Windows with RTX 50 (H.265/AV1 GPU acceleration): not found.
