#!/bin/bash
# Slice 01 additions to tests/acting-test-01/pod_setup.sh (run that first, on the runpod/comfyui template):
# Wan 2.2 I2V A14B (both experts) + its 4-step LoRAs, LTX-Video 13B 0.9.8 distilled + T5-XXL, and the
# fp8 text-encoder name look_v1_api.json expects. Idempotent, parallel, fails loudly.  bash pod_setup_extra.sh
set -u
M=/workspace/runpod-slim/ComfyUI/models
get(){ local d=$M/$1 f; mkdir -p $d; f=$d/$(basename "$2"); [ -s "$f" ] && return 0
       curl -sSfL --retry 3 -o "$f.part" "$2" && mv "$f.part" "$f"; }
W=https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files
pids=(); rc=0
get diffusion_models $W/diffusion_models/wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors & pids+=($!)
get diffusion_models $W/diffusion_models/wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors & pids+=($!)
get loras $W/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors & pids+=($!)
get loras $W/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors & pids+=($!)
get checkpoints https://huggingface.co/Lightricks/LTX-Video/resolve/main/ltxv-13b-0.9.8-distilled.safetensors & pids+=($!)
get text_encoders https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp16.safetensors & pids+=($!)
for p in "${pids[@]}"; do wait $p || rc=1; done
# ponytail: look_v1_api.json names the fp8 Qwen encoder; the pod has the bf16 one (same weights, higher precision).
ln -sf $M/text_encoders/qwen_3_4b.safetensors $M/text_encoders/qwen_3_4b_fp8_mixed.safetensors
[ $rc = 0 ] && echo "ok   extra models" || echo "FAIL extra models"; exit $rc
