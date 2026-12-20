"""Slice 01 motion tests: one still -> one 5 s clip, two tools, run against the pod's ComfyUI.

  python i2v.py wan   <name> <image> <seed> "<prompt>" [--fast]   # Wan 2.2 I2V A14B, 1280x720, 81 frames @16 fps
  python i2v.py ltxv  <name> <image> <seed> "<prompt>"            # LTX-Video 13B 0.9.8 distilled, 1216x704, 121 frames @24 fps

wan: 20 steps, cfg 3.5, two experts split 10/10 (ComfyUI template video_wan2_2_14B_i2v without the lightning LoRA);
--fast adds the lightx2v 4-step LoRAs (cfg 1, 2+2 steps): the acting test found it damps motion, so it is the
comparison, not the default. Outputs land in ComfyUI/output/kings/. Run on the pod (API on 127.0.0.1:18188), or on the laptop with COMFY_API/COMFY_DIR and I2V_W/I2V_H/I2V_LEN set (8 GB card: 832x480).
ponytail: no retries and no frame interpolation; a failed job prints the node error and exits. Interpolate
16 -> 24 fps in the edit only if the chosen tool is Wan.
"""
import os, sys
from pathlib import Path
sys.path.insert(0, "/workspace/kings")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "acting-test-01"))  # laptop: the repo copy
from comfy_run import run, inp, NEG_VIDEO  # acting-test-01/comfy_run.py, copied beside this file on the pod


def wan(name, image, seed, prompt, fast=False):
    steps, cfg, split = (4, 1, 2) if fast else (20, 3.5, 10)
    g = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors", "weight_dtype": "default"}},
        "4": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan", "device": "default"}},
        "5": {"class_type": "VAELoader", "inputs": {"vae_name": "wan_2.1_vae.safetensors"}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 0], "text": prompt}},
        "7": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 0], "text": NEG_VIDEO}},
        "8": {"class_type": "LoadImage", "inputs": {"image": inp(image)}},
        "9": {"class_type": "WanImageToVideo", "inputs": {"positive": ["6", 0], "negative": ["7", 0], "vae": ["5", 0],
              "width": int(os.environ.get("I2V_W", 1280)), "height": int(os.environ.get("I2V_H", 720)), "length": int(os.environ.get("I2V_LEN", 81)), "batch_size": 1, "start_image": ["8", 0]}},
    }
    hi, lo = ["1", 0], ["2", 0]
    if fast:
        g["10"] = {"class_type": "LoraLoaderModelOnly", "inputs": {"model": hi, "lora_name": "wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors", "strength_model": 1}}
        g["11"] = {"class_type": "LoraLoaderModelOnly", "inputs": {"model": lo, "lora_name": "wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors", "strength_model": 1}}
        hi, lo = ["10", 0], ["11", 0]
    g.update({
        "12": {"class_type": "ModelSamplingSD3", "inputs": {"model": hi, "shift": 8}},
        "13": {"class_type": "ModelSamplingSD3", "inputs": {"model": lo, "shift": 8}},
        "14": {"class_type": "KSamplerAdvanced", "inputs": {"model": ["12", 0], "add_noise": "enable", "noise_seed": seed, "steps": steps,
               "cfg": cfg, "sampler_name": "euler", "scheduler": "simple", "positive": ["9", 0], "negative": ["9", 1],
               "latent_image": ["9", 2], "start_at_step": 0, "end_at_step": split, "return_with_leftover_noise": "enable"}},
        "15": {"class_type": "KSamplerAdvanced", "inputs": {"model": ["13", 0], "add_noise": "disable", "noise_seed": seed, "steps": steps,
               "cfg": cfg, "sampler_name": "euler", "scheduler": "simple", "positive": ["9", 0], "negative": ["9", 1],
               "latent_image": ["14", 0], "start_at_step": split, "end_at_step": 10000, "return_with_leftover_noise": "disable"}},
        "16": {"class_type": "VAEDecode", "inputs": {"samples": ["15", 0], "vae": ["5", 0]}},
        "17": {"class_type": "CreateVideo", "inputs": {"images": ["16", 0], "fps": 16}},
        "18": {"class_type": "SaveVideo", "inputs": {"video": ["17", 0], "filename_prefix": f"kings/{name}", "format": "auto", "codec": "auto"}},
    })
    run(g)


def ltxv(name, image, seed, prompt):
    run({
        "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": "ltxv-13b-0.9.8-distilled.safetensors"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "t5xxl_fp16.safetensors", "type": "ltxv", "device": "default"}},
        "3": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": prompt}},
        "4": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": NEG_VIDEO}},
        "5": {"class_type": "LoadImage", "inputs": {"image": inp(image)}},
        "6": {"class_type": "LTXVImgToVideo", "inputs": {"positive": ["3", 0], "negative": ["4", 0], "vae": ["1", 2], "image": ["5", 0],
              "width": 1216, "height": 704, "length": 121, "batch_size": 1, "strength": 1.0}},
        "7": {"class_type": "LTXVConditioning", "inputs": {"positive": ["6", 0], "negative": ["6", 1], "frame_rate": 24}},
        "8": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler_ancestral"}},
        "9": {"class_type": "LTXVScheduler", "inputs": {"steps": 8, "max_shift": 2.05, "base_shift": 0.95, "stretch": True,
              "terminal": 0.1, "latent": ["6", 2]}},
        "10": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "11": {"class_type": "CFGGuider", "inputs": {"model": ["1", 0], "positive": ["7", 0], "negative": ["7", 1], "cfg": 1}},
        "12": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["10", 0], "guider": ["11", 0], "sampler": ["8", 0],
               "sigmas": ["9", 0], "latent_image": ["6", 2]}},
        "13": {"class_type": "VAEDecode", "inputs": {"samples": ["12", 0], "vae": ["1", 2]}},
        "14": {"class_type": "CreateVideo", "inputs": {"images": ["13", 0], "fps": 24}},
        "15": {"class_type": "SaveVideo", "inputs": {"video": ["14", 0], "filename_prefix": f"kings/{name}", "format": "auto", "codec": "auto"}},
    })


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "wan":
        wan(a[2], a[3], int(a[4]), a[5], "--fast" in a)
    elif a[1] == "ltxv":
        ltxv(a[2], a[3], int(a[4]), a[5])
