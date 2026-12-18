# Renting cloud GPUs for AI image/video generation and LoRA training (as of 17 Dec 2026)

All prices were read on 2026-12-17 unless a different date is given. Prices change often, so check the live page before renting. Hourly figures are per GPU, in USD.

## 1. Hourly GPU prices: raw rental (RunPod, Vast.ai, Lambda, Modal, TensorDock, Salad, Hyperbolic, Replicate, fal)

### Takeaway
The cheapest workable options for ComfyUI + Wan are a community or marketplace RTX 4090/5090: about $0.27–0.69/hr on Vast.ai and RunPod Community, against $0.89 (4090) and $1.39 (5090) on RunPod Secure Cloud. An H100 runs about $1.73–1.93/hr on the Vast marketplace and $2.89–4.89/hr at the main clouds. Managed serverless (Modal, Replicate, fal) costs about 1.5–3x raw pod prices.

### Cited Findings
**RunPod (official pricing page, read 2026-12-17, labelled Secure Cloud):**
- On-demand pods: RTX 4090 $0.89/hr; RTX 5090 $1.39/hr; L40S $1.09/hr; A100 80GB PCIe $2.09/hr; A100 80GB SXM $2.19/hr; H100 PCIe $2.89/hr; H100 SXM $4.39/hr — [RunPod pricing](https://www.runpod.io/pricing)
- Serverless (hourly equivalent): RTX 4090 $1.34; RTX 5090 $1.89; L40S/L40/6000 Ada $1.89; A100 $2.99; H100 $5.89 — [RunPod pricing](https://www.runpod.io/pricing)
- Storage: network volume $0.09/GB/mo (standard), $0.14/GB/mo (high-performance); container disk $0.10/GB/mo; volume disk $0.10/GB/mo while running and **$0.20/GB/mo while idle (stopped)** — [RunPod pricing](https://www.runpod.io/pricing)
- Community Cloud: the RTX 4090 model page (updated 2026-12-09) shows a range of $0.34–$0.89/hr across two offers. The page does not say outright that $0.34 is the Community rate. Search snippets from RunPod pages give Community RTX 4090 at $0.34 (other pages say "from $0.69") and Community RTX 5090 at $0.69 or $0.99. These pages are undated and conflict with each other — [RunPod RTX 4090 page](https://www.runpod.io/gpu-models/rtx-4090); [RunPod 5090 page](https://www.runpod.io/gpu/5090)
- Billing is per second. When the account balance reaches $0, RunPod stops all running pods — [RunPod docs: manage pods](https://docs.runpod.io/pods/manage-pods.md)

**Vast.ai (marketplace; hosts set the prices):**
- Snapshot dated 2026-11-16 (lowest offer / median): RTX 4090 $0.27 / $0.50; RTX 5090 $0.37 / $0.63; L40S $0.47 / $0.80; A100 SXM4 $0.35 / $0.84; A100 PCIe $0.39 / $0.73; H100 SXM $1.73 / $1.93; H100 NVL $2.33 / $2.87. For budgeting, use the median, not the lowest offer — [Markaicode Vast.ai pricing, Nov 2026](https://markaicode.com/pricing/vast-ai-pricing/)
- Storage is billed for as long as an instance exists, running or stopped ("Stopping an instance does not avoid storage costs"). To end storage charges you must destroy the instance. Interruptible instances are described as "50%+ cheaper" — [Markaicode Vast.ai pricing](https://markaicode.com/pricing/vast-ai-pricing/)
- Vast's own pricing page loads its prices dynamically, so the fetch returned no numbers. It says prices are "set by the market" and billed per second — [Vast.ai pricing](https://vast.ai/pricing)
- Other RTX 5090 snapshots on Vast: from $0.40–0.45/hr ([GPUPerHour](https://www.gpuperhour.com/rent/rtx-5090)) and $0.41/hr cheapest in stock ([Flopper](https://flopper.io/pricing/nvidia-geforce-rtx-5090-32gb)). Across 19 providers the median RTX 5090 price was $0.72/hr as of 2026-12-03 ([GetDeploying](https://getdeploying.com/gpus/nvidia-rtx-5090))

**Lambda (official, read 2026-12-17; single-GPU on-demand):**
- H100 SXM $4.89; H100 PCIe $3.79; GH200 96GB $2.59; B200 $7.99; A100 40GB (SXM or PCIe) $1.99; A10 $1.29; A6000 $1.09; Quadro RTX 6000 $0.69. A100 80GB appears only in 8-GPU configurations, at $3.19/GPU/hr. Lambda offers no consumer RTX 4090/5090 — [Lambda pricing](https://lambda.com/pricing)

**Modal (official; serverless, billed per second):**
- H100 $0.001192/s (≈$4.29/hr); A100 80GB ≈$2.69/hr; L40S ≈$1.99/hr; A10 ≈$0.99/hr; L4 ≈$0.74/hr; H200 ≈$4.99/hr; B200 ≈$7.49/hr. The free Starter plan includes **$30 of compute per month** — [Modal pricing](https://modal.com/pricing)

**Replicate (official):** H100 $5.49/hr; A100 80GB $5.04/hr; L40S $3.51/hr — [Replicate pricing](https://replicate.com/pricing)

**fal (official):** H100 serverless $4.50/hr list, "as low as" $2.49/hr — [fal pricing](https://fal.ai/pricing)

**TensorDock / Salad / Hyperbolic (mostly third-party sources, dated Apr–Sep 2026):**
- TensorDock official page: RTX 4090 $0.35/hr; H100 SXM5 from $2.25/hr — [TensorDock](https://tensordock.com/cloud-gpus.html). RTX 5090 listed at $0.56/hr (date unclear) — [deploybase](https://deploybase.ai/articles/tensordock-gpu-pricing)
- SaladCloud (Sep 2026 report): RTX 4090 $0.33/hr high priority, $0.16/hr batch; RTX 5090 $0.50 high, $0.25 batch. Salad runs on consumer PCs and its batch tier can be interrupted — [Spheron on Salad pricing](https://www.spheron.network/blog/saladcloud-pricing-2026-gpu-cost-vs-spheron/)
- Hyperbolic (2026 guide): RTX 4090 $0.50; A100 $1.80; H100 $3.20 — [CostBench Hyperbolic](https://www.costbench.com/software/ai-gpu-cloud/hyperbolic/)

**Paperspace:** not researched; no current price found.

### Inferences
- For a budget-minded creator, the realistic choice is between **RunPod Community 4090/5090** (easy, with templates and network volumes) and **Vast.ai** (often cheapest, but hosts vary in quality and stopped instances keep billing for storage).
- Lambda, Modal and Replicate cost more per hour. Modal's free $30/month of compute is worth using for small experiments (≈7 H100-hours or ≈15 L40S-hours a month).

### Gaps
- No verified, dated RunPod Community Cloud price table; the RunPod pages conflict.
- Paperspace and current Hyperbolic RTX 5090 pricing were not found.

## 2. Subscription and managed ComfyUI options

### Takeaway
Comfy Cloud (official) and RunComfy are the easiest no-setup options. Both support custom models, LoRAs and custom nodes, but cost about $2–7.50 per GPU-hour, several times RunPod Community rates. They suit learning and testing, not 100+ hours a month of video rendering.

### Cited Findings
- **Comfy Cloud** (official, read 2026-12-17): Standard $20/mo ($16/mo billed yearly), Creator $35/mo ($28), Pro $100/mo ($80). The page lists credits **per year**: 50,400 / 88,800 / 253,200. The managed build runs on RTX PRO 6000 (96 GB) at 736.39 credits/hr. That works out to roughly 68 / 121 / 344 GPU-hours **per year**, or about **5.7 / 10 / 29 GPU-hours a month** (my calculation). Maximum run time per job is 30 minutes (Standard, Creator) or 1 hour (Pro). Custom model import is not on Standard and is included on Creator and Pro. Plans include 5 or 10 "Custom Builds" (custom nodes). Custom-Build network storage is $0.20/GB/mo. Imports come from CivitAI or Hugging Face. Custom Builds can also run on H100/H200/B200, billed per second — [Comfy Cloud pricing](https://www.comfy.org/cloud/pricing)
- **RunComfy** (official, read 2026-12-17): pay-as-you-go, or Pro at $19.99/mo (≈$239.92/yr). Hourly prices (pay-as-you-go / Pro): A10G/A5000 24GB $1.75 / $1.39; A6000 48GB $2.50 / $1.99; L40S $2.99 / $2.15; A100 80GB $4.99 / $3.99; H100 $7.49 / $5.99; H200 $9.59 / $7.66. Pro adds 200 GB of permanent storage (pay-as-you-go gets 10 GB, cleared after 90 days), a $10 monthly credit and 20 free CPU hours. Its FAQ says you can "Upload your own models/LoRAs and install any custom nodes." The LoRA trainer runs on H100 at $4.49 / $3.59 per hour — [RunComfy pricing](https://www.runcomfy.com/pricing)
- **ThinkDiffusion:** the official page shows hardware tiers on dedicated machines. A third-party listing gives pay-as-you-go from $0.65/hr (Turbo) and subscriptions from $39/mo; this is unverified — [ThinkDiffusion pricing](https://thinkdiffusion.com/pricing); [Wireflow comparison](https://www.wireflow.ai/blog/best-comfyui-cloud-pricing-tools-in-2026)
- **RunDiffusion:** free tier of up to 100 daily tokens, ComfyUI access, and 10 GB of storage kept for 72 hours. Paid plan prices were not visible — [RunDiffusion pricing](https://rundiffusion.com/pricing)
- **MimicPC:** sources conflict. One gives from $0.49/hr with L40S at $1.99/hr; another says plans start at $6.98/mo. It is reportedly non-refundable — [aimojo](https://aimojo.io/tools/mimicpc/); [aisotools](https://aisotools.com/pricing/mimicpc)
- **Per-call APIs:** Replicate wan-2.1-i2v-480p costs $0.09 per second of output and 720p costs $0.25 per second, so a 5 s 720p clip is about $1.25 ([Replicate pricing](https://replicate.com/pricing)). fal's Wan 3.0 image-to-video and reference-to-video cost $0.05 per second, so a 5 s clip is about $0.25 ([fal pricing](https://fal.ai/pricing)). Neither pricing page lists per-call prices for Wan 2.2.

### Inferences
- Comfy Cloud Pro's roughly 29 GPU-hours a month for $100 (about $3.45/hr) is far less compute than the same money buys on RunPod Community (100+ 4090 hours). Its 30- to 60-minute job limit also rules it out for long unattended overnight queues.
- fal's Wan 3.0 at about $0.25 per 5 s clip is competitive with self-hosting per clip, with no setup. But it is a closed API: content filters apply, it cannot use custom character LoRAs the way ComfyUI can, and pricing may change.

### Gaps
- Official ThinkDiffusion, RunDiffusion and MimicPC prices could not be verified.
- No flat-rate "unlimited GPU" subscription was found.

## 3. Ease of setup: templates, persistent storage, overnight queues, auto-shutdown

### Takeaway
RunPod is the easiest path. Start an official or community ComfyUI pod template on a network volume, which keeps models and LoRAs between sessions at $0.09/GB/mo. Queue jobs in ComfyUI, and have the pod stop itself when the queue finishes, either with `runpodctl` or with a ComfyUI idle-timer extension.

### Cited Findings
- Stopping a pod releases the GPU and keeps the data in `/workspace`. With a network volume, `/workspace` is kept whether the pod is stopped or terminated — [RunPod pod lifecycle docs](https://docs.runpod.io/pods/pod-lifecycle.md)
- To stop a pod from the command line: `runpodctl pod stop POD_ID`. For a timed stop from inside the pod: `sleep 2h; runpodctl pod stop $RUNPOD_POD_ID &`. Pods can also be given a `stopAt` time when created — [RunPod docs: manage pods](https://docs.runpod.io/pods/manage-pods.md); [RunPod automatic stop](https://docs.runpod.io/docs/automatic-stop)
- The **ComfyUI-RunPod-Control** extension has an idle timer (default 30 minutes) that starts once the ComfyUI queue is empty, then runs a `runpodctl` remove or stop command. Check which one is set, because "remove" deletes the pod — [comfy.icu RunPod Control](https://comfy.icu/extension/jnxmx__ComfyUI-RunPod-Control)
- **Comfy-Runpod-Freind** can stop or terminate the pod after outputs have been uploaded to Hugging Face and verified — [comfy.icu](https://comfy.icu/extension/TharindaMarasingha__Comfy-Runpod-Freind)
- One forum user reported pods on network storage being terminated rather than stopped, which conflicts with the official docs — [AnswerOverflow](https://www.answeroverflow.com/m/1217941314323087400)
- Ready-made Wan 2.2 + ComfyUI on RunPod guides and templates exist — [DEV guide](https://dev.to/shahtab_mohtasin_a5e8388d/complete-guide-comfyui-wan-22-on-runpod-5ge7); [HF blog](https://huggingface.co/blog/content-and-code/comfyui-runpod). The AI-Toolkit setup for LoRA training recommends RunPod's PyTorch 2.8 template with a 100 GB disk — [unpkg skill note](https://unpkg.com/comfyui-mcp@0.49.0/plugin/skills/ai-toolkit-trainer/SKILL.md)
- The RunPod Serverless ComfyUI worker (`worker-comfyui`) uses an idle timeout of about 5 s, so you pay only while a job runs, but per-hour rates are higher — [worker-comfyui](https://github.com/runpod-workers/worker-comfyui/pull/193); [RunPod pricing](https://www.runpod.io/pricing)

### Inferences
- Simplest safe overnight setup: 1) keep a modest prepaid RunPod balance as a hard spending cap, since pods stop at $0; 2) use a network volume of about 100–200 GB for models and LoRAs (about $9–18/mo); 3) queue the night's jobs in ComfyUI; 4) use the RunPod-Control idle timer set to **stop**, not remove. This avoids paying for idle GPU time.
- Vast.ai is cheaper per hour but harder: there are no network volumes like RunPod's, and you pay for storage until you destroy the instance.

### Gaps
- I did not test any template myself. Whether network-volume pods can be "stopped" or only terminated should be confirmed in the RunPod console.

## 4. Cost estimates: per clip, per LoRA, per month

### Takeaway
At default quality (20 steps, 720p, 5 s, no speed-up LoRAs), a Wan 2.2 14B clip takes about **11 minutes on an H100 SXM and 22–26 minutes on a 5090/4090**. That is roughly **$0.15–0.40 per clip on a community 4090/5090** and **$0.35–0.80 on an H100**. A character LoRA costs roughly **$3–7** on a rented 4090. Producing 150–300 *finished* clips a month, at about 3 attempts per keeper, is roughly **$70–320 of GPU time plus $10–20 of storage**.

### Cited Findings
- RunPod benchmark (2026-10-12; ComfyUI official Wan 2.2 template, 1280×704, 81 frames, 5.06 s, 20 steps). Seconds per clip: RTX 4090 fp8 1,546; RTX 5090 fp16 1,297; L40S fp16 1,464; A100 SXM fp8 1,246; H100 PCIe fp8 978; H100 SXM fp8 616 / fp16 652. RunPod's own cost-per-clip figures: 4090 $0.32; 5090 $0.36; L40S $0.44; A100 SXM $0.55; H100 SXM $0.60–0.63; H100 PCIe $0.79–0.85. Cards with less than 80 GB stream model weights from system RAM; the 4090 peaked at only 6.1 GB of VRAM — [RunPod: best GPU for AI video](https://www.runpod.io/articles/guides/best-gpu-for-ai-video)
- The official Wan 2.2 repo puts a 5 s 720p clip at about 1,240 s at the default 40 steps on an RTX 5090, about the same as an H100 — [Wan2.2 repo mirror](https://github.com/ac4k/Wan2.2)
- One guide claims a 14B model at 720p needs 65–80 GB of VRAM, which conflicts with RunPod's measured offloading runs on 24–32 GB cards — [Spheron Wan 2.5 guide](https://www.spheron.network/blog/deploy-wan-2-5-gpu-cloud/); contradicted by [RunPod benchmark](https://www.runpod.io/articles/guides/best-gpu-for-ai-video)
- Character LoRA (Wan 2.2) on a rented 4090: one guide gives about 8–10 hours at $0.69/hr ($5.50–6.90); another gives 4–10 hours, or $2.70–3.40 for 200 samples at 512×512. A third guide claims 24–72 hours for a person LoRA (an outlier). Civitai's recipe gives 20–60 minutes for 2,000 steps on a tiny dataset. Wan 2.2 trains two experts, about doubling the time of Wan 2.1 — [Apatero timing](https://www.apatero.com/blog/wan-22-video-lora-training-time-complete-analysis-2025); [Apatero person guide](https://apatero.com/blog/wan-2-2-lora-training-person-method-guide-2025); [Civitai](https://developer.civitai.com/orchestration/recipes/training-wan)
- Managed trainers: WaveSpeed lists a Wan 2.2 LoRA trainer at $3 per run ([WaveSpeed](https://wavespeed.ai/models/wavespeed-ai/wan-2.2-image-lora-trainer)). RunComfy's trainer costs $3.59–4.49/hr on H100 ([RunComfy pricing](https://www.runcomfy.com/pricing)).

### Inferences (my calculations from the figures above)
- **Per clip at default settings** (time × hourly rate):
  - 4090: 25.8 min × $0.34 (RunPod Community, unconfirmed) ≈ **$0.15**; × $0.50 (Vast median) ≈ $0.21; × $0.89 (RunPod Secure) ≈ $0.38.
  - 5090: 21.6 min × $0.63 (Vast median) ≈ **$0.23**; × $1.39 (RunPod Secure) ≈ $0.50.
  - H100 SXM: 10.9 min × $1.93 (Vast median) ≈ **$0.35**; × $4.39 (RunPod) ≈ $0.80.
- **Monthly**, assuming about 3 generations per keeper: 150 keepers is about 450 generations, and 300 keepers about 900.
  - 4090 at $0.34–0.50/hr: 450 gens ≈ 194 GPU-hr ≈ **$66–97**; 900 gens ≈ 387 GPU-hr ≈ **$132–194**.
  - H100 SXM at Vast median $1.93: 450 gens ≈ 82 hr ≈ $158; 900 gens ≈ 164 hr ≈ **$316**.
  - Add network storage (100–200 GB ≈ $9–18/mo) and about 3–5 character LoRAs a month (≈$15–35).
- **Overnight capacity:** 10 hours a night × 30 nights = 300 GPU-hours a month per pod. That covers about 700 4090 generations, or about 1,650 H100 generations. 900 gens a month at default settings therefore needs either two 4090 pods running in parallel or an H100.
- Common speed-up techniques (step-distillation LoRAs such as lightx2v at 4–8 steps, TeaCache, 480p drafts then upscale) could cut these times several-fold. I did **not** verify their speeds in this research, so the estimates above are upper bounds.
- **Laptop (RTX 5060, 8 GB):** the 4090 run peaked at about 6 GB of VRAM with offloading, so Wan 2.2 at 720p may *run* on 8 GB with enough system RAM. A laptop 5060 is much slower than a 4090, though, so one clip could take well over an hour. Practical use: image generation (FLUX/Qwen-Image quantized), 480p drafts and testing workflows; heavy 720p video goes to rented GPUs. *This is inference only; no laptop 5060 benchmark was found.*

### Gaps
- No verified benchmarks for distilled or fast Wan 2.2 workflows, or for the RTX 5060 laptop GPU.
- LoRA training times vary 10x between sources.

## 5. Content policies for violent 18+ material

### Takeaway
Raw GPU rentals (RunPod, Vast) put responsibility for content on the user and do not filter outputs. RunPod's terms still contain broad wording against "violent… or otherwise objectionable" content "as determined by us", so a historical battle-violence version carries some risk of account action. Closed per-call APIs and managed services are more likely to filter prompts and outputs.

### Cited Findings
- RunPod's terms say the user is "entirely responsible" for all content. A third-party summary of the content clause lists content that must not be "obscene, lewd, lascivious, filthy, violent, harassing… or otherwise objectionable (as determined by us)". Violations can lead to suspension or termination — [RunPod terms of service](https://www.runpod.io/legal/terms-of-service); [ConductAtlas summary](https://conductatlas.com/platform/runpod/runpod-terms-of-service/user-content-must-not-threaten-or-promote-violence/)
- RunPod "may, but have no obligation to, access, store, process, and use" user content — [RunPod terms of service](https://www.runpod.io/legal/terms-of-service)
- No Comfy Cloud content or acceptable-use policy was found. Its Enterprise MSA says Partner Nodes (third-party APIs) follow the third-party provider's own policies — [Comfy enterprise MSA](https://comfy.org/enterprise-msa.md). The Comfy Cloud pricing page has no content-policy section — [Comfy Cloud pricing](https://www.comfy.org/cloud/pricing)
- RunComfy's pricing page has no content-policy section. It says sessions "run in isolated instances dedicated to your account" — [RunComfy pricing](https://www.runcomfy.com/pricing)

### Inferences
- For a gorier director's cut, self-hosted ComfyUI on rented pods (or the local laptop) is the lowest-friction route, because nothing filters prompts or outputs. "Violent" in RunPod's terms is a stated restriction, however, and I found no clear rule separating historical or dramatic violence from prohibited violence. Read the full acceptable-use policy, or ask RunPod or Vast, before producing the 18+ cut there.

### Gaps
- Vast.ai, Comfy Cloud, fal and Replicate content policies were not read in full.

## 6. Data privacy and ownership of outputs

### Takeaway
None of the sources I checked contained clear language on who owns outputs. Rental providers' terms put responsibility for content on the user, and RunComfy says sessions are isolated and outputs private. Comfy Cloud says its available models can be used commercially.

### Cited Findings
- RunPod's terms reserve a right to access and use user content, with no obligation to do so; I found no statement on output ownership — [RunPod terms](https://www.runpod.io/legal/terms-of-service)
- RunComfy: sessions and API deployments "run in isolated instances dedicated to your account", and data and outputs stay private — [RunComfy pricing](https://www.runcomfy.com/pricing)
- Comfy Cloud: all available models can be used commercially — [Comfy Cloud pricing](https://www.comfy.org/cloud/pricing)
- Vast.ai community hosts are third-party machines — [Markaicode Vast.ai pricing](https://markaicode.com/pricing/vast-ai-pricing/). *(Inference: the host operator could in principle reach the disk, so keep unreleased master files on RunPod Secure Cloud or locally.)*

### Inferences
- Rights to outputs depend mostly on each **model's licence** (e.g. Wan is Apache-2.0; FLUX.1-dev is non-commercial unless a licence is bought) more than on the GPU host. This was not verified here and should be checked per model.

### Gaps
- Output-ownership clauses for RunPod, Vast, fal, Replicate and Comfy Cloud were not found in the sources checked.
