# Open-source image generation and character consistency for "Kings of Israel" (target: Windows 11 laptop, RTX 5060 Laptop 8 GB, 32 GB RAM), as of 2026-12-17

Research method note: about 20 web searches and fetches. Most speed and VRAM numbers come from community blogs and third-party guides, not official benchmarks. **No benchmark specific to the RTX 5060 Laptop GPU was found.** The laptop chip is power-limited, so expect it to be slower than the desktop 8 GB cards cited below. All figures below are labeled as official, measured by a tester, or claimed.

## 1. Which open-weight image models are best for photoreal stills in late 2026, and which run on 8 GB?

### Takeaway
The 2026 field has moved well past FLUX.1. The relevant open-weight models are FLUX.2 [klein] 4B (Apache-2.0), FLUX 3 Image Klein 5.6B (Oct 2026, free commercial use under $5M revenue), Z-Image Turbo (Apache-2.0), Qwen-Image-2512 (Apache-2.0), Qwen-Image 2.1 (Sept 2026, research-only), Krea 2 (12B, community license) and Ideogram 4 (open weights, restrictive license). For an 8 GB laptop doing commercial work, the realistic short list is **FLUX.2 klein 4B (quantized)**, **Z-Image Turbo (FP8/GGUF)** and **FLUX 3 Image Klein (INT8/FP8, if the license terms are confirmed)**. Expect roughly 10–60+ s per 1024² image on this laptop, not the 1–4 s quoted for big GPUs.

### Cited Findings
**Model landscape (2026)**
- FLUX 3 Image Klein: released Oct 15, 2026, 5.6B parameters. It does text-to-image, editing and multi-reference generation with up to 10 reference images. — [VentureBeat](https://venturebeat.com/technology/black-forest-labs-opens-flux-3-image-klein-weights-with-free-commercial-use-limited-to-smaller-businesses); [braindetox summary](https://braindetox.kr/en/posts/flux_3_image_klein_open_weights_2026.html)
- FLUX 3 Image Klein weights: BF16 11.2 GB, FP8 5.6 GB (generator only, text encoder not counted). NVIDIA claims "as little as 8GB" with the INT8 build in ComfyUI. Claimed speeds (NVIDIA figures): about 4 s per 1MP on an RTX 5090 and under 9 s on an RTX 4070 with the distilled INT8 build (16 steps). One reference image roughly doubles generation time. — [braindetox](https://braindetox.kr/en/posts/flux_3_image_klein_open_weights_2026.html)
- FLUX.2 [klein] 4B: Apache-2.0. Text-to-image, image editing and multi-reference editing in one model. Distilled, 4 steps. The official model card says "~13GB VRAM" (RTX 3090/4070 and up). — [Hugging Face model card](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B). The GitHub repo says it fits in ~8 GB. — [BFL flux2 GitHub](https://github.com/black-forest-labs/flux2)
- FLUX.2 klein 4B as GGUF Q4_K_M is claimed to be ~2.6 GB, which one guide calls "the most comfortable 8GB option" (not timed). — [localaimaster](https://localaimaster.com/vram/best-flux-model-8gb-vram)
- FLUX.2 [klein] 9B and FLUX.2 [dev] use the FLUX Non-Commercial License. — [BFL docs](https://docs.bfl.ml/flux_2/flux2_overview); FLUX.2 [dev] needs roughly 32 GB with FP8 per one source. — [thundercompute](https://www.thundercompute.com/blog/best-open-source-image-generation-models)
- Qwen-Image 2.1 (7B DiT, native 2048², RGBA, editing with up to 10 images): released Sept 20, 2026 under the Qwen Research License, a research-only license. This drops Apache-2.0, and commercial use needs a separate paid license. — [aiweekly](https://aiweekly.co/alerts/alibaba-ships-qwen-image-21-7b-dit-with-native-2048x2048-and-rgba-drops-apache); [alternativeto](https://alternativeto.net/news/2026/9/alibaba-launches-qwen-image-2-1-a-7b-ai-model-with-native-transparency-and-a-license-change/)
- Qwen-Image-2512 is Apache-2.0, and one source calls it the strongest open model on Alibaba's own arena, with realistic humans and textures. — [presenc.ai](https://presenc.ai/research/best-open-weight-image-generation-models-2026)
- Krea 2 (12B, Raw and Turbo, June 2026) ships under the "Krea 2 Community License". Sources conflict on the commercial threshold: more than 50 seats per one report, $1M ARR per another. The license reportedly requires deployers to implement content moderation. — [VentureBeat](https://venturebeat.com/technology/enterprise-grade-ai-image-generation-in-2-seconds-is-here-krea-2-raw-and-turbo-available-as-open-weights-under-custom-license); [AlphaSignal](https://alphasignal.ai/news/krea-opens-krea-2-s-12b-image-model-so-anyone-can-train-and-deploy.md); [Medium](https://medium.com/@computeleap/krea-2-open-weights-image-model-that-caught-the-frontier-73d102dab053)
- Ideogram 4.0 is claimed (by a promotional source) to top the Artificial Analysis open-weight arena. Another listing shows it under a non-commercial license. — [MindStudio](https://www.mindstudio.ai/blog/ideogram-4-open-weight-image-model-fine-tune); [presenc.ai](https://presenc.ai/research/best-open-weight-image-generation-models-2026)
- Z-Image Turbo (6B, Tongyi/Alibaba): Apache-2.0. The official claim is under 16 GB VRAM. — [arXiv 2511.22699](https://arxiv.org/html/2511.22699v1). Community claims for 8 GB cards: FP8 on an RTX 4060 takes ~15–20 s per 1024² image (one guide), 10–40 s per image (a tensor.art listing), and 34 s on a 6 GB RTX 2060 laptop (Decrypt). None independently verified. — [search summary of dev.to/tensor.art/Decrypt](https://decrypt.co/350572)

**Measured 8 GB data point (older model)**
- RTX 3070 Ti 8 GB running FLUX.1-dev GGUF Q4_K_S at 1024²: 51 s sampling, 61 s wall-clock, 7,160 MiB peak. The tester found GGUF is a disk and RAM saver on this card, not a speed-up. — [alexanderharte.com](https://www.alexanderharte.com/comfyui-gguf-guide/)
- One guide claims ComfyUI "Dynamic VRAM" runs Flux 2 Dev on 8 GB at 15–30 s per 1024² image. This is unverified. — [apatero](https://apatero.com/blog/comfyui-dynamic-vram-guide-flux-2-8gb)

**Blackwell-only speedup: NVFP4**
- On an RTX 5090, NVFP4 versus GGUF Q8: FLUX.1 Dev 118% faster, FLUX.2 Dev 100% faster, Z-Image Turbo 87% faster. The tester recommends a CUDA 13 ComfyUI build. These are 5090 results, so they are an upper bound for a 5060. — [Furkan Gözükara, dev.to](https://dev.to/furkangozukara/bf16-vs-gguf-fp8-scaled-nvfp4-speed-quality-compared-comfyui-cuda-13-gains-flux-2-klein-9b-59k7); [dev.to NVFP4 guide](https://dev.to/jovan_chan_9500711396d4e6/comfyui-nvfp4-in-2026-3x-faster-image-generation-on-rtx-50-series-and-the-right-format-for-rtx-2i8b)

### Inferences
- The RTX 5060 is Blackwell, so it supports NVFP4. That is the biggest local speed lever. Use NVFP4 builds where they exist (FLUX 3 Image Klein ships one; Z-Image and FLUX.2 have community NVFP4 builds).
- A realistic expectation for photoreal 1024² stills on this laptop is **about 15–60 s per image** with distilled models (klein 4B, Z-Image Turbo, FLUX 3 klein distilled), and more with reference images. Overnight, that means a few hundred to roughly a thousand candidate stills. This is an extrapolation, not a measurement.
- 32 GB of system RAM is the second bottleneck, because offloading text encoders and blocks to RAM is how 8 GB works. Close other apps during overnight runs.
- Default pick for commercial work: **Z-Image Turbo or FLUX.2 klein 4B** (both Apache-2.0). **FLUX 3 Image Klein** is probably the highest quality that still fits, and its 10-reference input suits this project, if the "Kommunity" license terms check out.

### Gaps
- No RTX 5060 Laptop benchmark for any model. The user should time it himself in the first week.
- No head-to-head photoreal quality ranking from a neutral source dated December 2026. Arena claims came from vendor-adjacent sources.
- FLUX 3 Image Klein's full license text sits behind a Hugging Face login and was not read.

## 2. Character consistency: LoRA training, zero-shot identity, edit models, multi-character, costume and aging

### Takeaway
Lock each main character with a **trained character LoRA** (identity), then use a **multi-reference edit model** (FLUX.2/3 klein, Qwen-Image-Edit-2511) to place characters in scenes and swap costumes. Zero-shot face tools (PuLID, InstantID, InfiniteYou) are good for quick drafts, but they drift on profiles and full-body shots, and several carry non-commercial licenses. LoRA training on 8 GB is now feasible for most 2026 models with block swap. Expect slow runs, but they fit overnight.

### Cited Findings
**LoRA training on 8 GB**
- AcademiaSD LoRAlab-TrainerStudio (MIT; Windows, Linux and RunPod) trains LoRAs on 4–8 GB cards. Measured peaks the author reports: FLUX.2 Klein 9B 6.0 GB at 768²; Krea 2 4.2 GB at 1024²; Qwen-Image 2512/Edit 2511 ~4 GB at 512²; FLUX.1 Dev 5.0 GB at 512² with block swap. It lists Z-Image, FLUX 3 Image Klein and Qwen-Image 2.1 at 8 GB. FLUX.1 Dev takes about 16 min for 800 steps at 512² on an RTX 5080. The changelog's ~10 GB figure for FLUX.1 Dev conflicts with the 5.0 GB table entry. Requires NVIDIA driver 580 or newer. — [GitHub: AcademiaSD LoRAlab](https://github.com/AcademiaSD/AcademiaSD_LoRAlab-TrainerStudio)
- The same repo notes that the InsightFace face-likeness models it uses are for **non-commercial research only**. — [same](https://github.com/AcademiaSD/AcademiaSD_LoRAlab-TrainerStudio)
- Ostris ai-toolkit supports FLUX.2 klein, Z-Image and others. Z-Image VRAM claims range from 6–8 GB (community) to 12–16 GB (attributed to the ai-toolkit guide). FLUX.1-dev training on 8 GB needs block swap (`--blocks_to_swap 28`). One comparison says SDXL and FLUX.2 are not practical at 8 GB on any of the three main tools (ai-toolkit, Kohya, FluxGym). — [sanj.dev](https://sanj.dev/post/lora-training-2025-ultimate-guide/); [earngenix](https://www.earngenix.com/blog/ai-toolkit-vs-kohya-vs-fluxgym); [RunComfy](https://www.runcomfy.com/trainer/ai-toolkit/getting-started)
- FLUX 3 Image Klein LoRA training is supported through Diffusers, AI Toolkit and NeMo AutoModel. — [braindetox](https://braindetox.kr/en/posts/flux_3_image_klein_open_weights_2026.html)

**Zero-shot and reference methods**
- InfiniteYou (ByteDance) claims better identity than PuLID-FLUX, and says PuLID shows a face "copy-paste" problem. It is **CC-BY-NC-4.0 (non-commercial)**. — [InfiniteYou model card](https://huggingface.co/ByteDance/InfiniteYou/blob/refs%2Fpr%2F19/README.md)
- PuLID is the default Flux identity tool. It shows roughly 80–85% face consistency (guide claim), cannot carry body or outfit, and reference methods drift on profile and full-body shots. Consensus: train a LoRA for long-running characters, and stack face LoRA plus PuLID for hero shots. — [aiofm](https://aiofm.info/en/guides/consistent-ai-character); [ComfyUI-Expert skill](https://github.com/mckruz/comfyui-expert/blob/master/skills/comfyui-character-gen/SKILL.md)
- Qwen-Image-Edit-2511 improves multi-image consistency, multi-person identity in group shots and face identity preservation over 2509. The ComfyUI node takes up to 3 images. It is not realistic on 8 GB: GGUF Q4 is about 12–13 GB, and Q2_K (7.7 GB) on 8 GB is "possible but poor" and slow. — [localaimaster](https://localaimaster.com/blog/qwen-image-edit-local-guide); [comfyuitemplates](https://comfyuitemplates.com/listings/qwen-image-edit-2511-multi-reference-photo-edits/); [localaiimage](https://localaiimage.com/blog/qwen-image-edit-local-gguf-comfyui)
- FLUX.2 and FLUX 3 klein accept up to 10 reference images, which makes them usable for character, costume and set references in a single pass. — [aiofm](https://aiofm.info/en/guides/consistent-ai-character); [VentureBeat](https://venturebeat.com/technology/black-forest-labs-opens-flux-3-image-klein-weights-with-free-commercial-use-limited-to-smaller-businesses)

### Inferences
- Recommended workflow per main character:
  1. Design the face in any tool and pick one "canonical" face.
  2. Generate a 20–40 image dataset from it (angles, lighting, expressions) using the edit model.
  3. Hand-curate the dataset.
  4. Train a LoRA overnight on the same base model used for production.
  5. Store the LoRA, the reference sheet and the trigger word in a character bible.
- Costumes: keep them in **reference images** (artifact-based costume plates) rather than baking them into the identity LoRA, so one face LoRA works with many garments. Optionally train small costume LoRAs per era.
- Aging: train a separate LoRA per age stage (for example young David, king David, old David), each built from aged edits of the canonical face. Alternatively, caption age into one LoRA's dataset. This is general best practice; no 2026 study was found.
- Multi-character scenes: stacking two identity LoRAs bleeds faces together. The usual fix is to generate the scene with one character, then inpaint or edit the second in with a regional mask or a reference-edit pass. Multi-reference models such as FLUX 3 klein (up to 10 references) may reduce this, but none of this was verified on 8 GB.
- Avoid InsightFace-based pipelines (InstantID, IP-Adapter FaceID, the face-likeness scoring in trainers) for commercial final output, or check their licenses. InsightFace models are non-commercial research only.

### Gaps
- No verified LoRA training times on an 8 GB laptop for Z-Image, FLUX.2 klein 4B or FLUX 3 klein.
- No published multi-character benchmark for 2026 open models.
- PuLID, InstantID and ACE++ licenses were not individually checked in this session. ACE++ was not researched.

## 3. ComfyUI as the hub: Windows install, RTX 50-series status, overnight queue

### Takeaway
RTX 50-series support is solved in late 2026. The official **ComfyUI Windows Portable (NVIDIA, CUDA 13.0, Python 3.13)** build is the starting point, with NVIDIA driver 580 or newer. Watch out for custom nodes that silently downgrade PyTorch.

### Cited Findings
- The official portable build is labeled "Nvidia GPU (CUDA 13.0, Python 3.13)" and recommended for modern RTX cards. — [ComfyUI docs](https://docs.comfy.org/de/installation/comfyui_portable_windows.md)
- Community Blackwell Windows setups use cu130 PyTorch. Installing xformers or custom-node dependencies can pull PyTorch back to an incompatible build. Driver 580 or newer is needed. — [ComfyUI-Win-Blackwell](https://github.com/hiroki-abe-58/ComfyUI-Win-Blackwell)
- A Windows 11 RTX 5070 Ti **laptop** with PyTorch 2.11+cu130 reported `torch.cuda.is_available()` returning False. Check that CUDA is visible after install. — [search result, ComfyUI issue](https://github.com/Comfy-Org/ComfyUI/issues/13695)
- SageAttention on the RTX 50 series reportedly runs about 30% faster on native Windows. — [ComfyUI discussion #11583](https://github.com/Comfy-Org/ComfyUI/discussions/11583)
- The official ComfyUI Blackwell support thread is still up. — [ComfyUI discussion #6643](https://github.com/Comfy-Org/ComfyUI/discussions/6643)
- Key low-VRAM node: city96 ComfyUI-GGUF loader. — [localaiimage](https://localaiimage.com/blog/qwen-image-edit-local-gguf-comfyui)

### Inferences
- For overnight runs: ComfyUI has a built-in prompt queue and a local HTTP API (POST workflow JSON to `/prompt`). A small Python script, or Claude Code, can loop through a shot list and queue hundreds of jobs before bed. This comes from general knowledge of ComfyUI and was not re-verified in this session.
- Install order to avoid breakage: portable build, confirm CUDA works, install ComfyUI-Manager, GGUF loader and model-specific nodes, then (optionally) SageAttention. Do not install xformers.
- Laptop practicalities: plug in, set the Windows power plan to performance, and keep the lid open or use external cooling. Thermal throttling will lengthen overnight runs. This is general advice, not sourced.

### Gaps
- No RTX 5060 Laptop-specific ComfyUI reports were found.

## 4. ChatGPT image generation (GPT Image 2 / 2.5) for reference sheets

### Takeaway
GPT Image 2 is a good companion tool for designing faces and costume and character turnaround sheets fast. Its outputs can then seed LoRA datasets. It is not a reliable engine for hundreds of locked-identity shots, and its content policy rules out the uncut violent version.

### Cited Findings
- API snapshot gpt-image-2-2026-04-21. — [OpenAI docs](https://developers.openai.com/api/docs/models/gpt-image-2)
- Reference-image limits conflict across third-party sources: up to 10 (Scenario, imagine.art), up to 4 (Luma), up to 16 for the GPT-Image-2.5 Flare variant (Runware). No official ChatGPT figure was found. — [Scenario](https://help.scenario.com/articles/8473821828-gpt-image-2-the-essentials); [Luma](https://lumalabs.ai/learning-center/articles/gpt-image-2-complete-guide); [Runware](https://runware.ai/docs/models/openai-gpt-image-2-5-flare/guides/subject-consistency)
- Consistency depends on re-uploading the reference image each time and restating traits. One reviewer still regenerates about 1 in 10 images (anecdote). The model can make a grid of up to 8 poses of one character in one prompt (anecdote). — [rewarx](https://www.rewarx.com/blogs/create-same-character-across-images-gpt-image-2); [elser.ai](https://www.elser.ai/blog/how-to-create-consistent-characters-with-gpt-image-2)
- OpenAI usage policies (effective Nov 20, 2026 per the page) prohibit violent content in some categories, protect minors from graphic violent content, and restrict photoreal likeness of real people without consent. — [OpenAI usage policies](https://openai.com/policies/usage-policies/)

### Inferences
- Use ChatGPT for 8-pose turnaround grids per character and costume, then feed the curated images into local LoRA training. Cross-session memory isn't a dependable consistency mechanism, so always attach the reference sheet.

### Gaps
- OpenAI's specific image-generation rules on historical battle gore were not found. Assume realistic gore will be refused.

## 5. Upscaling and restoration on 8 GB

### Takeaway
**SeedVR2 v2.5** (Apache-2.0 weights) is the current top open upscaler, and with GGUF Q4_K_M plus BlockSwap plus VAE tiling, even the 7B model runs on 8 GB. It works on both stills and video.

### Cited Findings
- SeedVR2 v2.5 redesign: the 7B model, which previously needed 24 GB, runs on 8 GB with Q4_K_M GGUF, BlockSwap and VAE tiling. — [AInVFX](https://www.ainvfx.com/blog/seedvr2-v2-5-the-complete-redesign-that-makes-7b-models-run-on-8gb-gpus/)
- The numz ComfyUI node's BlockSwap range is 0–32 (3B model) and 0–36 (7B model). AInVFX says the numz node is no longer maintained and points to its own repository. Weights are Apache-2.0, and code licenses vary (MIT or Apache) by repo. — [numz GitHub](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler); [numz HF README](https://huggingface.co/numz/SeedVR2_comfyUI/blob/b77d5dd95dba3f25e3a28064b76e6028a5152368/README.md)
- ComfyUI has an official SeedVR2 tutorial page. — [docs.comfy.org](https://docs.comfy.org/ru/tutorials/utility/seedvr2.md)

### Inferences
- Generate at about 1MP, then upscale the selected keepers to 4K with SeedVR2 overnight. Use the 3B model for speed and 7B for hero frames.

### Gaps
- No timings for SeedVR2 on 8 GB. Real-ESRGAN and SUPIR were not researched this session; Real-ESRGAN is a well-known lightweight fallback (unverified here).

## 6. Licenses for a monetized channel

### Takeaway
For clean commercial use, build on **Apache-2.0** models: FLUX.2 klein 4B, Z-Image Turbo, Qwen-Image-2512 and Qwen-Image-Edit 2511 (verify 2511's license), and SeedVR2. FLUX 3 Image Klein and Krea 2 are usable while the channel is small, but they have revenue or seat thresholds. Avoid FLUX.1-dev, FLUX.2 dev and klein 9B, Qwen-Image 2.1, InfiniteYou and InsightFace-based tools for monetized output.

### Cited Findings
| Model or tool | License | Commercial OK for a small creator? | Source |
|---|---|---|---|
| FLUX.2 klein 4B | Apache-2.0 | Yes | [HF](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) |
| FLUX.2 klein 9B, FLUX.2 dev | FLUX Non-Commercial | No (paid license needed) | [BFL docs](https://docs.bfl.ml/flux_2/flux2_overview) |
| FLUX.1 dev | FLUX.1 [dev] Non-Commercial | No | [LoRAlab table](https://github.com/AcademiaSD/AcademiaSD_LoRAlab-TrainerStudio) |
| FLUX 3 Image Klein | "FLUX Kommunity License" | Yes under $5M revenue (per reporting; full text not read) | [VentureBeat](https://venturebeat.com/technology/black-forest-labs-opens-flux-3-image-klein-weights-with-free-commercial-use-limited-to-smaller-businesses) |
| Z-Image Turbo | Apache-2.0 | Yes | [arXiv / guides](https://arxiv.org/html/2511.22699v1) |
| Qwen-Image-2512 | Apache-2.0 | Yes | [presenc.ai](https://presenc.ai/research/best-open-weight-image-generation-models-2026) |
| Qwen-Image 2.1 | Qwen Research License | No (research only) | [aiweekly](https://aiweekly.co/alerts/alibaba-ships-qwen-image-21-7b-dit-with-native-2048x2048-and-rgba-drops-apache) |
| Krea 2 | Krea 2 Community License | Probably yes for small creators; thresholds conflict | [VentureBeat](https://venturebeat.com/technology/enterprise-grade-ai-image-generation-in-2-seconds-is-here-krea-2-raw-and-turbo-available-as-open-weights-under-custom-license) |
| Ideogram 4 | Ideogram license (non-commercial per one listing) | Unclear | [presenc.ai](https://presenc.ai/research/best-open-weight-image-generation-models-2026) |
| Fibo 2.0 | CC BY-NC 4.0 | No | [LoRAlab](https://github.com/AcademiaSD/AcademiaSD_LoRAlab-TrainerStudio) |
| InfiniteYou | CC-BY-NC-4.0 | No | [HF](https://huggingface.co/ByteDance/InfiniteYou/blob/refs%2Fpr%2F19/README.md) |
| InsightFace models | Non-commercial research | No | [LoRAlab](https://github.com/AcademiaSD/AcademiaSD_LoRAlab-TrainerStudio) |
| SeedVR2 | Apache-2.0 (weights) | Yes | [numz HF](https://huggingface.co/numz/SeedVR2_comfyUI/blob/b77d5dd95dba3f25e3a28064b76e6028a5152368/README.md) |

### Inferences
- A LoRA trained on a base model inherits that base's license in practice. Train characters on the model you will monetize with, because switching later means retraining every character.

### Gaps
- Qwen-Image-Edit-2511's license and the PuLID weights' license were not confirmed in this session.

## 7. Uncut 18+ violent versions: which open models can render realistic injuries locally?

### Takeaway
Running locally, Apache-2.0 models (Z-Image, FLUX.2 klein 4B, Qwen-Image-2512) carry no built-in content filter in ComfyUI, so whether they can render battle wounds is a matter of model knowledge and LoRAs, not policy. Krea 2's license reportedly *requires* content moderation by deployers, and ChatGPT will not be usable for this.

### Cited Findings
- The Krea 2 license reportedly binds deployers to implement content moderation. — [Medium](https://medium.com/@computeleap/krea-2-open-weights-image-model-that-caught-the-frontier-73d102dab053)
- OpenAI policies restrict violent content. — [OpenAI usage policies](https://openai.com/policies/usage-policies/)

### Inferences
- Plan a separate "uncut" pass. Render the YouTube-safe frame, then use inpainting or editing with an Apache-2.0 model, plus an injury or blood LoRA trained on reference material if needed, to add wounds. This keeps identity and composition identical across both versions.

### Gaps
- No source evaluated how realistically each 2026 open model renders wounds or gore, and no license acceptable-use clauses on violence were checked for FLUX 3 klein or Z-Image. Test this directly.
