"""Acting test 01: drive the pod's ComfyUI (direct port 18188, on the pod) for stills and S2V clips.

  python comfy_run.py still  <name> <w> <h> <seed> "<prompt>"                    # Z-Image Turbo text-to-image
  python comfy_run.py edit   <name> <w> <h> <seed> <ref1> [<ref2>] "<prompt>"     # FLUX.2 klein 4B edit from refs
  python comfy_run.py s2v    <name> <w> <h> <seed> <image> <audio.wav> "<prompt>" # Wan 2.2 S2V 14B, chunks sized to the audio

Graphs follow ComfyUI's own templates (image_z_image_turbo, image_flux2_klein_image_edit_4b_distilled,
video_wan2_2_14B_s2v with the lightx2v 4-step LoRA). Inputs are copied into ComfyUI/input; outputs land in
ComfyUI/output/kings/. Prints seconds per job.
ponytail: one script, no retries; a failed job prints the node error and exits.
"""
import json, math, os, shutil, sys, time, urllib.request, wave
from pathlib import Path

API = os.environ.get("COMFY_API", "http://127.0.0.1:18188")
COMFY = Path(os.environ.get("COMFY_DIR", "/workspace/runpod-slim/ComfyUI"))
NEG_STILL = ""
NEG_VIDEO = ("vivid saturated colours, overexposed, static, frozen, blurry details, subtitles, text, watermark, painting, "
             "illustration, CGI, plastic skin, grey cast, worst quality, low quality, JPEG artifacts, ugly, deformed, "
             "extra fingers, badly drawn hands, badly drawn face, fused fingers, still image, cluttered background, "
             "exaggerated mouth, puppet, mannequin, stiff")


def call(path, data=None):
    req = urllib.request.Request(API + path, data=json.dumps(data).encode() if data else None,
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=60))


def run(graph):
    r = call("/prompt", {"prompt": graph})
    if r.get("node_errors"):
        sys.exit(json.dumps(r["node_errors"], indent=1))
    pid, t0 = r["prompt_id"], time.time()
    while True:
        h = call(f"/history/{pid}").get(pid)
        if h and h.get("status", {}).get("completed"):
            break
        if h and h.get("status", {}).get("status_str") == "error":
            sys.exit(json.dumps(h["status"], indent=1)[:4000])
        time.sleep(2)
    files = [f["filename"] for o in h["outputs"].values() for k in ("images", "gifs", "videos", "audio")
             for f in o.get(k, [])]
    print(f"{time.time() - t0:.1f}s", files)


def inp(path):
    p = Path(path)
    shutil.copy(p, COMFY / "input" / p.name)
    return p.name


def still(name, w, h, seed, prompt):
    run({
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "z_image_turbo_bf16.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_3_4b.safetensors", "type": "lumina2", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "ae.safetensors"}},
        "4": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["2", 0]}},
        "5": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["4", 0]}},
        "6": {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["1", 0], "shift": 3}},
        "7": {"class_type": "EmptySD3LatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "8": {"class_type": "KSampler", "inputs": {"model": ["6", 0], "seed": seed, "steps": 8, "cfg": 1,
              "sampler_name": "res_multistep", "scheduler": "simple", "positive": ["4", 0], "negative": ["5", 0],
              "latent_image": ["7", 0], "denoise": 1}},
        "9": {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["3", 0]}},
        "10": {"class_type": "SaveImage", "inputs": {"images": ["9", 0], "filename_prefix": f"kings/{name}"}},
    })


def edit(name, w, h, seed, refs, prompt):
    g = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "flux-2-klein-4b-fp8.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_3_4b.safetensors", "type": "flux2"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae.safetensors"}},
        "7": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": prompt}},
        "8": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["7", 0]}},
        "12": {"class_type": "EmptyFlux2LatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "13": {"class_type": "Flux2Scheduler", "inputs": {"steps": 4, "width": w, "height": h}},
        "14": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}},
        "15": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
    }
    pos, neg = ["7", 0], ["8", 0]
    for i, r in enumerate(refs):
        b = 100 + 10 * i
        g[str(b)] = {"class_type": "LoadImage", "inputs": {"image": inp(r)}}
        g[str(b + 1)] = {"class_type": "ImageScaleToTotalPixels", "inputs": {"image": [str(b), 0],
                         "upscale_method": "lanczos", "megapixels": 1, "resolution_steps": 1}}
        g[str(b + 2)] = {"class_type": "VAEEncode", "inputs": {"pixels": [str(b + 1), 0], "vae": ["3", 0]}}
        g[str(b + 3)] = {"class_type": "ReferenceLatent", "inputs": {"conditioning": pos, "latent": [str(b + 2), 0]}}
        g[str(b + 4)] = {"class_type": "ReferenceLatent", "inputs": {"conditioning": neg, "latent": [str(b + 2), 0]}}
        pos, neg = [str(b + 3), 0], [str(b + 4), 0]
    g.update({
        "11": {"class_type": "CFGGuider", "inputs": {"model": ["1", 0], "positive": pos, "negative": neg, "cfg": 1}},
        "16": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["15", 0], "guider": ["11", 0],
               "sampler": ["14", 0], "sigmas": ["13", 0], "latent_image": ["12", 0]}},
        "17": {"class_type": "VAEDecode", "inputs": {"samples": ["16", 0], "vae": ["3", 0]}},
        "18": {"class_type": "SaveImage", "inputs": {"images": ["17", 0], "filename_prefix": f"kings/{name}"}},
    })
    run(g)


def s2v(name, w, h, seed, image, audio, prompt, chunk=77, fps=16):
    with wave.open(audio) as f:
        frames, rate = f.getnframes(), f.getframerate()
    secs = frames / rate
    n = max(1, -(-frames * fps // (chunk * rate)))  # integer ceil, same count as build_audio.py
    print(f"{secs:.2f}s audio -> {n} chunk(s) of {chunk} frames at {w}x{h}")
    g = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_s2v_14B_fp8_scaled.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": "wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors", "strength_model": 1}},
        "3": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["2", 0], "shift": 8}},
        "4": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan", "device": "default"}},
        "5": {"class_type": "VAELoader", "inputs": {"vae_name": "wan_2.1_vae.safetensors"}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 0], "text": prompt}},
        "7": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 0], "text": NEG_VIDEO}},
        "8": {"class_type": "AudioEncoderLoader", "inputs": {"audio_encoder_name": "wav2vec2_large_english_fp16.safetensors"}},
        "9": {"class_type": "LoadAudio", "inputs": {"audio": inp(audio)}},
        "10": {"class_type": "AudioEncoderEncode", "inputs": {"audio_encoder": ["8", 0], "audio": ["9", 0]}},
        "11": {"class_type": "LoadImage", "inputs": {"image": inp(image)}},
        "12": {"class_type": "WanSoundImageToVideo", "inputs": {"positive": ["6", 0], "negative": ["7", 0], "vae": ["5", 0],
               "width": w, "height": h, "length": chunk, "batch_size": 1, "audio_encoder_output": ["10", 0], "ref_image": ["11", 0]}},
        "13": {"class_type": "KSampler", "inputs": {"model": ["3", 0], "seed": seed, "steps": 4, "cfg": 1, "sampler_name": "uni_pc",
               "scheduler": "simple", "positive": ["12", 0], "negative": ["12", 1], "latent_image": ["12", 2], "denoise": 1}},
    }
    last = "13"
    for i in range(1, n):  # each extend adds `chunk` frames, as in the template's "Video S2V Extend" subgraph
        b = 20 + 10 * i
        g[str(b)] = {"class_type": "WanSoundImageToVideoExtend", "inputs": {"positive": ["6", 0], "negative": ["7", 0], "vae": ["5", 0],
                     "length": chunk, "video_latent": [last, 0], "audio_encoder_output": ["10", 0], "ref_image": ["11", 0]}}
        g[str(b + 1)] = {"class_type": "KSampler", "inputs": {"model": ["3", 0], "seed": seed + i, "steps": 4, "cfg": 1,
                         "sampler_name": "uni_pc", "scheduler": "simple", "positive": [str(b), 0], "negative": [str(b), 1],
                         "latent_image": [str(b), 2], "denoise": 1}}
        g[str(b + 2)] = {"class_type": "LatentConcat", "inputs": {"samples1": [last, 0], "samples2": [str(b + 1), 0], "dim": "t"}}
        last = str(b + 2)
    g.update({  # template's first-frame hack: double the first latent frame, drop n frames after decoding
        "90": {"class_type": "LatentCut", "inputs": {"samples": [last, 0], "dim": "t", "index": 0, "amount": 1}},
        "91": {"class_type": "LatentConcat", "inputs": {"samples1": ["90", 0], "samples2": [last, 0], "dim": "t"}},
        "92": {"class_type": "VAEDecode", "inputs": {"samples": ["91", 0], "vae": ["5", 0]}},
        # ponytail: as in the template, this leaves 80 frames per 1 chunk / 159 per 2 (a few frames past the audio);
        # harmless because edit.sh trims every shot, but cap here if clips are ever used untrimmed.
        "93": {"class_type": "ImageFromBatch", "inputs": {"image": ["92", 0], "batch_index": n, "length": 4096}},
        "94": {"class_type": "CreateVideo", "inputs": {"images": ["93", 0], "audio": ["9", 0], "fps": fps}},
        "95": {"class_type": "SaveVideo", "inputs": {"video": ["94", 0], "filename_prefix": f"kings/{name}", "format": "auto", "codec": "auto"}},
    })
    run(g)


if __name__ == "__main__":
    a = sys.argv
    mode, name, w, h, seed = a[1], a[2], int(a[3]), int(a[4]), int(a[5])
    if mode == "still":
        still(name, w, h, seed, a[6])
    elif mode == "edit":
        edit(name, w, h, seed, a[6:-1], a[-1])
    elif mode == "s2v":
        s2v(name, w, h, seed, a[6], a[7], a[8])
