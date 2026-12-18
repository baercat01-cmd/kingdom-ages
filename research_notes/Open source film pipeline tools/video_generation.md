# AI Video Generation for "Kings of Israel" (as of 2026-12-17)

Scope: open-weight video models first, commercial tools for comparison. Target hardware: Windows 11 laptop, RTX 5060 Laptop GPU 8 GB VRAM (Blackwell), Core Ultra 9 285H, 32 GB RAM; optional rented cloud GPUs.

Source quality warning: almost all speed figures below are single-user anecdotes from blogs or forum posts, not controlled benchmarks. Several "best of 2026" pages are vendor or SEO content and contradict each other (especially on Wan 2.7). Where sources conflict this is noted. No benchmark on an RTX 5060 *Laptop* GPU specifically was found.

## Which open-weight video models are best in late 2026, and what are their licenses?

### Takeaway
The open-weight tier that is actually downloadable today is Wan 2.2 (Apache 2.0, fully commercial, best image quality, huge LoRA/tooling ecosystem), LTX-2.x / LTX-2.5 (free under $10M annual revenue, best camera moves and synchronized audio), and HunyuanVideo 1.5 (Tencent community license with territory exclusions). Newer Wan versions (2.5, 2.6, 2.7, 3.0) are API-only; claims that Wan 2.7 is open-weight appear to be false. For a small US creator, Wan 2.2 is the safest license, LTX-2.5 is also fine until revenue reaches $10M.

### Cited Findings
- Wan 2.1 (Feb 2025) and Wan 2.2 (released 28 July 2025) are downloadable under Apache 2.0; Wan 2.5-Preview, 2.6, 2.7 (April 2026) and 3.0 (August 2026) have no published weights. A Hugging Face hub search for "Wan2.7" returns empty; the Wan-AI org's 27 repos are all 2.1/2.2/auxiliary. Article dated 6 Sept 2026. — [HowAIWorks](https://howaiworks.ai/alibaba-wan-open-weights-stopped-at-2-2/)
- Contradiction: several sites (e.g., wan27.org, localaimaster) claim Wan 2.7 is open under Apache 2.0 with weights on Hugging Face; these look like SEO pages and name unverifiable repos. — [wan27.org](https://www.wan27.org/blog/wan-2-7-open-source-guide); contradicted by [HowAIWorks](https://howaiworks.ai/alibaba-wan-open-weights-stopped-at-2-2/)
- Wan-Animate-2 and Wan-Dancer-14B (mid-2026) are Apache 2.0 with weights and are built on the Wan 2.2 base; Wan2.2-S2V-14B (audio-driven) also exists. — [HowAIWorks](https://howaiworks.ai/alibaba-wan-open-weights-stopped-at-2-2/)
- Comparison test (clips generated 28–29 Sept 2026, licenses verified 23 Oct 2026): Wan 2.2 A14B (27B total / 14B active MoE, Apache 2.0, no revenue or territory limits) had the best image quality but weakest camera direction; Wan 2.2 5B TI2V is "clean but flatter"; LTX-2.5 (released 11 Aug 2026, 22B dev + distilled, synchronized audio) had best camera moves and best image-to-video fidelity to the source image; MiniMax H3 (33B, native stereo audio) was strongest for dialogue and sound. — [Fuser](https://fuser.studio/articles/best-open-source-video-models)
- LTX-2.x Community License: worldwide and royalty-free, but entities with annual revenue of at least $10M need a paid license. — [Fuser](https://fuser.studio/articles/best-open-source-video-models); [ComfyUI docs](https://docs.comfy.org/catalog/models/ltxv/ltx-2.md)
- MiniMax H3 Community License excludes the US, EU, UK and South Korea, requires written authorisation above $20M revenue, and requires displaying "MiniMax H3"; reference deployment uses 4 GPUs (one source says ~124 GB VRAM). — [Fuser](https://fuser.studio/articles/best-open-source-video-models); [videodubber](https://videodubber.ai/blogs/best-opensource-ai-video-generator-2026/)
- FLUX 3 Video is API-only; an open FLUX 3 Dev backbone was announced but not released (as of Oct 2026). — [Fuser](https://fuser.studio/articles/best-open-source-video-models)
- HunyuanVideo 1.5 is an 8.3B open model; its 480p image-to-video step-distilled checkpoint runs in 8 or 12 steps with up to 75% speedup on an RTX 4090. License is the Tencent Hunyuan Community license; the HF README sets `extra_gated_eu_disallowed: true` and summaries say it excludes EU, UK and South Korea. — [Hugging Face: tencent/HunyuanVideo-1.5](https://huggingface.co/tencent/HunyuanVideo-1.5)
- LightX2V's 4-step distilled HunyuanVideo 1.5 checkpoints claim Apache 2.0 "same as the original," which is inaccurate for the official Tencent weights. — [Hugging Face: lightx2v/Hy1.5-Distill-Models](https://huggingface.co/lightx2v/Hy1.5-Distill-Models)
- Kandinsky 6.0 is MIT-licensed with a 3B Lite variant (single secondary source, unverified). — [videodubber](https://videodubber.ai/blogs/best-opensource-ai-video-generator-2026/)

### Inferences
- For a US-based commercial YouTube/Patreon/app project, MiniMax H3 is ruled out by its territory exclusion, and HunyuanVideo 1.5 is usable in the US but its community license should be read before relying on it.
- Primary stack recommendation: Wan 2.2 (14B I2V for hero shots, 5B for speed) plus Wan-based tools (VACE, Animate, InfiniteTalk). Secondary: LTX-2.5 for camera-heavy shots and native-audio tests on rented GPUs.
- Because no open Wan release has followed 2.2 in ~17 months, the Wan 2.2 ecosystem (LoRAs, distillations, ComfyUI workflows) is mature and stable, which favors it for a multi-year series with locked looks.

### Gaps
- Could not verify Kandinsky 6.0, SkyReels, Mochi, CogVideoX status in late 2026; no 2026 source ranked them. Older models (CogVideoX, Mochi) are probably superseded but this is unconfirmed.
- No independent leaderboard (e.g., Artificial Analysis video arena) was fetched; quality ranking here is from one comparison article plus anecdote.
- Exact HunyuanVideo 1.5 license territory text was not read directly.

## What runs on 8 GB VRAM, how fast, and how many clips per night?

### Takeaway
Wan 2.2 image-to-video does run on 8 GB cards using GGUF quantization or a distilled "Rapid" checkpoint, 4–6 step speed LoRAs (Lightx2v), CPU/RAM offloading and 32 GB system RAM, but realistically at 480p and short lengths. Reported times range from about 2 minutes to 30 minutes per clip depending on model size and settings. 720p on 8 GB is marginal. LTX-2.5 officially needs 16 GB+; HunyuanVideo 1.5 needs ~14–24 GB. A laptop is a good overnight draft/previs machine; final 720p hero shots are better done on a rented RTX 4090/5090.

### Cited Findings
- RTX 4060 8 GB desktop, 32 GB RAM, Windows 11, ComfyUI `--lowvram`, Phr00t WAN2.2-14B-Rapid-AllInOne (~22 GB file, distilled, text encoder + VAE built in): 480×480, 33 frames, 4 steps, CFG 1 = 111 s total per clip; ~4.6 GB stayed in VRAM, ~11 GB offloaded to system RAM. Motion was subtle; a detailed motion prompt was not followed; 5B fp8 attempts (95–179 s) were distorted or low-motion. Single tester, few runs. (Dated Mar/May 2026.) — [lilting.ch](https://lilting.ch/en/articles/wan22-comfyui-rtx4060-i2v)
- 8 GB low-VRAM Wan 2.2 setup uses high-noise and low-noise GGUFs + Lightx2v I2V LoRA + text encoder + VAE; the LoRA cuts ~20 steps to ~6; one guide reports 181 s for a 5 s 480p clip (≈23 s/step × 6). — [DEV Community](https://dev.to/aitechtutorials/run-wan-22-in-comfyui-with-just-8gb-vram-full-image-to-video-ai-workflow-2gb6)
- 3070 Ti Laptop 8 GB at 1280×704 (720p): ~72 s per sampling step for 21 frames, ~49 s/step for 13 frames (Wan 2.2 I2V A14B FP8). — [Hugging Face: nalexand/Wan2.2-I2V-A14B-FP8](https://huggingface.co/nalexand/Wan2.2-I2V-A14B-FP8)
- 2026 GPU guide: Wan 1.3B ≈ 8.19 GB, 4–6 min per 5 s 480p clip on RTX 4060 8 GB; Wan 14B with aggressive offloading 20–30 min per 5 s 480p clip on 8 GB; 14B GGUF + T5 CPU offload needs ~6–8 GB at 480p, ~12–16 GB at 720p; recommends 5B for 8 GB. RTX 4090: Wan 2.2 ~5 min at 480p, 3–5 min at 720p; Wan 2.1 14B full precision took 281 s at 480p and OOM at 720p. H100 SXM (Wan 2.1 14B full precision): 85 s at 480p, 284 s at 720p. Setups not directly comparable. — [DEV Community (Jovan Chan, June 2026)](https://dev.to/jovan_chan_9500711396d4e6/wan-21-22-and-27-for-local-ai-video-generation-which-gpu-can-actually-run-it-2026-guide-12ka)
- LTX-2 22B documents 32 GB VRAM; FP8 ≈16 GB; NVFP4 ≈10 GB; 8 GB only via community GGUF quantizations at lower resolution/length and needs ≥32 GB system RAM ("8GB vram is very low, so no promises"). LTX-2.5 needs a minimum of 16 GB VRAM. — [ComfyUI docs](https://docs.comfy.org/catalog/models/ltxv/ltx-2.md); [Hugging Face discussion](https://huggingface.co/Kijai/LTXV2_comfy/discussions/32); [VentureBeat](https://venturebeat.com/technology/ltx-2-5-can-generate-a-10-second-ai-video-from-an-image-in-just-6-8-seconds-on-nvidia-superchips-and-its-open-weights)
- NVIDIA publishes an official quick-start for LTX-2 in ComfyUI on RTX GPUs. — [NVIDIA](https://www.nvidia.com/en-gb/geforce/news/rtx-ai-video-generation-guide)
- HunyuanVideo 1.5: one source says 14 GB with offload (8.3B at bf16 ≈16.6 GB before buffers); ComfyUI guide says consumer GPUs with 24 GB. — [AlphaSignal](https://alphasignal.ai/news/tencent-s-hunyuanvideo-1-5-shrinks-open-video-ai-to-fit-14-gb-gpus?lid=8BGOljkLWmnQCRAV); [ComfyUI docs](https://docs.comfy.org/tutorials/video/hunyuan/hunyuan-video-1-5)
- Cloud GPU rates: RTX 5090 on Vast.ai median ~$0.78/hr (range $0.49–$1.12, 16 US/CA hosts, 10 Nov 2026); RunPod RTX 5090 ~$1.19/hr (one tracker) or ~$0.69/hr Community Cloud; H100 PCIe on RunPod $2.89/hr Secure / from $1.99/hr Community, billed per second; H100 SXM on Vast.ai ~$0.90–$2.21/hr depending on host. — [getdeploying](https://getdeploying.com/reference/cloud-gpu/nvidia-rtx-5090); [Spheron](https://www.spheron.network/blog/gpu-cloud-pricing-comparison-runpod-vs-vastai-2026/); [RunPod pricing](https://www.runpod.io/pricing)

### Inferences
- Rough overnight throughput on the laptop (8 h ≈ 28,800 s), assuming Wan 2.2 14B distilled/Lightx2v at 480p and ~2–3 min per clip: on the order of 100–200 short 480p clips per night *in theory*. A laptop RTX 5060 runs at a lower power limit than a desktop RTX 4060, and Windows offloading to RAM is slow, so plan on perhaps half that (roughly 50–100) until benchmarked. At 720p with the 14B model, per-step times of ~50–70 s suggest ~5–10+ min per clip, i.e., roughly 40–90 per night. These are extrapolations, not measurements.
- Practical split: laptop overnight = drafts, blocking, previs, 480p takes to pick from, plus image generation; rented RTX 5090 (~$0.70–$1.20/hr) = final 720p Wan 2.2 14B takes and LTX-2.5. Using the 4090 figure of 3–5 min per 720p clip, a 5090 hour would yield very roughly 12–20 final clips, i.e., about $0.05–$0.10 per 5 s clip in GPU time (inference, excludes setup/storage time and rejected takes).
- A 25-minute episode at ~5 s per shot needs ~300 shots; with a 3–5× reject rate that is ~1,000–1,500 generations per episode, i.e., several laptop nights of drafts plus maybe 50–100 rented GPU hours for finals (inference).
- Blackwell (RTX 50-series) needs recent PyTorch/CUDA builds; current ComfyUI portable builds should be used. (General knowledge, not verified by a source in this research; confirm on install.)
- One search summary claimed NVFP4 is "RTX 40-series only"; NVFP4 is a Blackwell feature, so this is likely an error in the source summary and the RTX 5060 may in fact benefit from NVFP4 checkpoints. Unverified.

### Gaps
- No benchmark exists for the RTX 5060 Laptop GPU specifically; the user should run a one-night test with a fixed workflow and log seconds per clip.
- No source quantified FramePack speed on 8 GB in 2026 (it was not covered by any result found).
- Laptop thermal/stability data for 8-hour sustained GPU loads was not found; no sourced guidance on fan profiles, power limits, or failure rates.

## How to keep characters consistent, add lip-sync, control camera and restyle Blender renders?

### Takeaway
The open workflow is: lock characters as still images (image model + character LoRA), animate with Wan 2.2 image-to-video (optionally first/last-frame), use Wan VACE for reference-to-video and depth/pose-controlled video-to-video (e.g., Blender depth passes to photoreal), and InfiniteTalk (Wan 2.1-based, native in ComfyUI, low-VRAM mode) for the few lip-synced lines. Wan 2.2 S2V exists but users report face deformation.

### Cited Findings
- ComfyUI has an official Wan2.1 VACE Control Video template that takes a preprocessed depth video as control input; a 1.3B VACE model (~7 GB) is the lighter option vs 14B. — [ComfyUI docs: VACE](https://docs.comfy.org/tutorials/video/wan/vace)
- VACE preprocessors can be swapped (Canny, Lineart, Depth) to change how strictly structure is preserved; VACE also supports reference-to-video (reference image of a character/object guiding the clip). — [Stable Diffusion Art: VACE v2v](https://stable-diffusion-art.com/wan-vace-v2v/); [Stable Diffusion Art: VACE ref](https://stable-diffusion-art.com/wan-vace-ref/)
- A community VACE depth/OpenPose/Canny workflow claims to run on 6 GB VRAM but warns control "sometimes fail[s]." — [Civitai](https://civitai.com/models/1719791)
- InfiniteTalk (audio-driven lip-sync built on Wan 2.1) has built-in ComfyUI support with single- and multi-speaker model files; developers claim fewer hand/body distortions and better lip-sync than MultiTalk (developer claim, not independent); low-VRAM operation via Wan2GP or a persistent-parameter flag set to 0. — [ComfyUI docs: InfiniteTalk](https://docs.comfy.org/tutorials/video/wan/wan-infinitetalk); [lilting.ch](https://lilting.ch/en/articles/infinitetalk-comfyui-lipsync)
- A hands-on tester on a 12 GB RTX 4070 found Wan 2.2 S2V deformed faces and was harder to stabilize than InfiniteTalk. — [lilting.ch](https://lilting.ch/en/articles/infinitetalk-comfyui-lipsync)
- Wan-Animate-2 (Apache 2.0, Wan 2.2 base) is available for character animation/replacement. — [HowAIWorks](https://howaiworks.ai/alibaba-wan-open-weights-stopped-at-2-2/)
- LTX-2.5 scored best on image-to-video source fidelity and camera direction in a 2026 test; MiniMax H3 supports first/last-frame and reference-to-video (but is territory-restricted). — [Fuser](https://fuser.studio/articles/best-open-source-video-models)
- Commercial equivalent: Kling's Omni reference workflow reportedly accepts up to 15 reference assets (character images, scenes, motion, voices) and its Elements system holds characters across shots, though speaker confusion still occurs in complex multi-character scenes. — [Photutorial](https://photutorial.com/kling-ai-review/); [Genra](https://genra.ai/blog/kling-3-0-complete-guide)

### Inferences
- Rendering rough blocking in Blender and exporting depth (Z) passes to drive VACE depth control is a plausible way to get accurate sets/scale and camera moves with photoreal output; no source covered this exact Blender pipeline, so it needs a test.
- Character identity in video will drift less if each shot starts from an approved still (image-to-video) than from text-to-video; training Wan video LoRAs for the 5–10 main characters is the next step for consistency but VRAM for training on 8 GB is unverified (likely a rented-GPU job).

### Gaps
- No 2026 source found on Wan 2.2 character LoRA training requirements (VRAM, dataset size, time) or Phantom subject-to-video status.
- No independent lip-sync quality benchmark comparing InfiniteTalk, MultiTalk, LatentSync and S2V.
- FramePack was not covered by any 2026 result.

## How to automate overnight runs on the laptop?

### Takeaway
ComfyUI is the standard host for all of the above (Wan, LTX-2, HunyuanVideo 1.5, VACE, InfiniteTalk are in core or official templates) and its queue can be filled in advance; Wan2GP is a low-VRAM alternative front end. Sourced data on 8-hour laptop thermal stability was not found.

### Cited Findings
- LTX-2 is built into ComfyUI core; Lightricks' ComfyUI-LTXVideo repo adds nodes/workflows. — [ComfyUI docs](https://docs.comfy.org/catalog/models/ltxv/ltx-2.md); [GitHub: Lightricks/ComfyUI-LTXVideo](https://github.com/Lightricks/ComfyUI-LTXVideo)
- Official ComfyUI tutorials exist for Wan VACE, Wan InfiniteTalk and HunyuanVideo 1.5. — [VACE](https://docs.comfy.org/tutorials/video/wan/vace); [InfiniteTalk](https://docs.comfy.org/tutorials/video/wan/wan-infinitetalk); [HunyuanVideo 1.5](https://docs.comfy.org/tutorials/video/hunyuan/hunyuan-video-1-5)
- Wan2GP is a low-VRAM-optimized runner that integrates InfiniteTalk and Wan models. — [lilting.ch](https://lilting.ch/en/articles/infinitetalk-comfyui-lipsync); [Hugging Face discussion](https://discuss.huggingface.co/t/wan2gp-best-setting-for-fasteste-generation/190559)
- The 8 GB Wan run offloaded ~11 GB to system RAM, so 32 GB RAM is effectively required. — [lilting.ch](https://lilting.ch/en/articles/wan22-comfyui-rtx4060-i2v)

### Inferences
- Overnight pattern: export each workflow in ComfyUI "API format," then a small Python script posts a list of jobs (shot ID, input still, prompt, seed) to the local ComfyUI server and writes outputs with shot-ID filenames for morning review. This is a standard ComfyUI capability but no source in this research documented it; confirm in ComfyUI docs.
- Laptop care (not sourced): plug in, use a cooling pad, cap power/clock if temps sit near limits, disable sleep, and keep the model set small enough to avoid swapping to disk.

### Gaps
- No source on laptop GPU thermal degradation or reliability under nightly 8-hour loads.
- No source with a measured ComfyUI queue/API batch example for 2026.

## How do commercial tools compare on cost, features and content policy?

### Takeaway
Commercial tools are cheaper per usable second than many assume (roughly $0.03–$0.15/s for Veo 3.1 Lite/Fast, Seedance, Kling, Runway Gen-4 Turbo; $0.40/s for Veo 3.1 Standard with audio) and Kling has strong character-reference features, but prices conflict across aggregators. Sora is effectively gone: OpenAI announced on 24 March 2026 it is discontinuing Sora in the consumer app and API, so ChatGPT Plus/Pro should not be counted on for video. Content policies on graphic violence were not verified; plan for the 18+ cut to be made with open models.

### Cited Findings
- Per-second API prices (aggregators, conflicting): Veo 3.1 Lite ~$0.05/s silent 720p–1080p (CometAPI lists $0.03 at 720p); Veo 3.1 Standard with audio ~$0.40/s; Veo Fast $0.09–$0.15/s; Seedance ~$0.036–$0.047/s; Kling ~$0.07–$0.10/s (~$0.14/s at 1080p); Runway Gen-4.5 ~$0.12/s, Gen-4 Turbo ~$0.05/s; Sora 2 ~$0.10/s standard, $0.30–$0.70/s Pro. — [rangy.ai](https://rangy.ai/blog/ai-video-generators-compared-2026/); [CometAPI](https://www.cometapi.com/ai-video-api-pricing/); [FluxNote](https://fluxnote.io/guides/ai-video-model-pricing-comparison-2026); [Atlas Cloud](https://www.atlascloud.ai/blog/guides/seedance-vs-kling-vs-sora-vs-veo); [ivipid](https://ivipid.com/sora-alternatives-2026/); [toolindex](https://toolindex.net/blog/ai-video-generators-price-per-second-2026)
- Kling subscription: Kling's own llms.txt lists Standard at $6.99 first month then $8.80 with 660 monthly credits, Ultra with 26,000 credits; another Kling page lists $25.99 for 3,000 credits renewing at $32.56 (inconsistent). Top-ups last two years; 4K costs 30 credits/second; failed generations refunded but bad-looking clips are charged. — [kling.ai/llms.txt](https://kling.ai/llms.txt); [Kling blog](https://kling.ai/blog/kling-video-3-0-credit-cost-guide); [Photutorial](https://photutorial.com/kling-ai-review/)
- OpenAI announced 24 March 2026: "We've decided to discontinue Sora in the consumer app and API"; reasons cited were refocusing resources and declining usage; Disney reportedly pulled a planned $1B investment. — [Axios](https://www.axios.com/2026/03/24/openai-discontinue-sora-video-app); [CBS News](https://www.cbsnews.com/news/sora-ai-openai-discontinues); [Engadget](https://engadget.com/ai/openai-is-shutting-down-its-sora-video-generation-app-211023358.html)
- Blogs report the Sora app shut down 26 April 2026 and the sora-2 Videos API removal on 24 Sept 2026 (not confirmed from OpenAI). Earlier, Plus had 1,000 and Pro 10,000 monthly Sora credits. — [rangy.ai](https://rangy.ai/blog/ai-video-generators-compared-2026/); [flowith](https://flowith.io/blog/sora-2-pricing-how-much-ai-video-cost)
- Wan 2.6/2.7/3.0 (Alibaba) are available only via API (Wan 3.0: single takes up to 30 s with sound). — [Fuser](https://fuser.studio/articles/best-open-source-video-models)

### Inferences
- At ~$0.05–$0.10/s, a 25-min episode (1,500 s) with a 4× reject rate (~6,000 generated seconds) would cost roughly $300–$600 on Kling/Veo Fast/Seedance-class APIs, versus maybe $50–$150 in rented GPU time for open models (inference from figures above, excluding labor). Commercial tools may need fewer rejects, narrowing the gap.
- A hybrid is reasonable: open models for most shots and the uncut version; a commercial tool (Kling or Veo) for a few hard hero shots in the YouTube-safe cut.
- ChatGPT Plus/Pro should be treated as not including usable video generation as of Dec 2026.

### Gaps
- Official current pricing pages for Veo/Google Flow (Google AI Pro/Ultra plans), Runway, Luma, Hailuo/MiniMax and Seedance were not fetched; figures above are from aggregators and may be stale.
- Content policies on battle violence/gore for Kling, Veo, Runway, Seedance, Luma were not found in this research; must be read from each provider's terms before use. Policies on depicting real people are likewise unverified (less relevant for ancient biblical figures).
- Whether OpenAI still offers any video generation inside ChatGPT after the Sora discontinuation is unconfirmed (one source said video would remain elsewhere; WSJ reportedly said efforts end across the board).
