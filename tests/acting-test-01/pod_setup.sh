#!/bin/bash
# One-shot pod setup for acting tests (runpod/comfyui:4.2.1-comfyuiv0.48.0-cuda13.2 template, volume at /workspace).
# Model downloads and both voice venvs run IN PARALLEL; idempotent (skips what's already on the volume); exits
# nonzero if any part failed.   bash pod_setup.sh
# Known-good versions from acting test 01 (2026-12-18):
#  - the template sets PIP_CONSTRAINT / PIP_BUILD_CONSTRAINT (ComfyUI pins) and an extra cu132 index: our venvs must
#    unset the constraints, or qwen-tts/torchaudio can't resolve. torch resolves to 2.13.0+cu132 (works on the 5090).
#  - Qwen3-TTS needs transformers==4.57.3, Chatterbox 0.1.7 needs transformers==5.2.0 -> two venvs, not one.
#  - Chatterbox: install --no-deps (it pins torch 2.6, no Blackwell support), then s3tokenizer>=0.3 and ml_dtypes<0.6.
#  - faster-whisper (transcript check) runs on CPU: its CTranslate2 wants CUDA 12 libs the image doesn't have.
# Afterwards, in any shell that runs voices.py / audio_check.py:  export HF_HOME=/workspace/hf
set -u
K=/workspace/kings; M=/workspace/runpod-slim/ComfyUI/models
export HF_HOME=/workspace/hf
unset PIP_CONSTRAINT PIP_BUILD_CONSTRAINT
mkdir -p $K/{voices/lines,audio,sfx,cut}; cd $K
command -v hf >/dev/null || { echo "FAIL: hf CLI not on PATH"; exit 1; }

get(){ local d=$M/$1 f; mkdir -p $d; f=$d/$(basename "$2"); [ -s "$f" ] && return 0
       curl -sSfL --retry 3 -o "$f.part" "$2" && mv "$f.part" "$f"; }
models() {
  local W=https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files
  local Z=https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files
  local pids=() rc=0
  get diffusion_models $W/diffusion_models/wan2.2_s2v_14B_fp8_scaled.safetensors & pids+=($!)
  get audio_encoders   $W/audio_encoders/wav2vec2_large_english_fp16.safetensors & pids+=($!)
  get vae              $W/vae/wan_2.1_vae.safetensors & pids+=($!)
  get loras            $W/loras/wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors & pids+=($!)
  get text_encoders    https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors & pids+=($!)
  get diffusion_models https://huggingface.co/black-forest-labs/FLUX.2-klein-4b-fp8/resolve/main/flux-2-klein-4b-fp8.safetensors & pids+=($!)
  get vae              https://huggingface.co/Comfy-Org/flux2-dev/resolve/main/split_files/vae/flux2-vae.safetensors & pids+=($!)
  get text_encoders    $Z/text_encoders/qwen_3_4b.safetensors & pids+=($!)
  get vae              $Z/vae/ae.safetensors & pids+=($!)
  get diffusion_models $Z/diffusion_models/z_image_turbo_bf16.safetensors & pids+=($!)
  hf download Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign >/dev/null & pids+=($!)
  hf download ResembleAI/chatterbox >/dev/null & pids+=($!)
  for p in "${pids[@]}"; do wait $p || rc=1; done
  return $rc
}

venv() {  # $1 name, $2 python import that proves it works, rest = extra pip args
  local n=$1 probe=$2; shift 2
  $K/$n/bin/python -c "$probe" 2>/dev/null && return 0
  python3 -m venv $K/$n &&
  $K/$n/bin/pip install -q -U pip &&
  $K/$n/bin/pip install -q torch torchaudio "numpy<2" soundfile librosa &&
  $K/$n/bin/pip install -q "$@"
}
cb() {
  venv tts-cb "from chatterbox.tts import ChatterboxTTS; import faster_whisper" \
       "transformers==5.2.0" "s3tokenizer>=0.3" diffusers resemble-perth conformer omegaconf pykakasi pyloudnorm \
       "ml_dtypes<0.6" faster-whisper &&
  $K/tts-cb/bin/pip install -q --no-deps chatterbox-tts==0.1.7 &&
  $K/tts-cb/bin/python -c "from chatterbox.tts import ChatterboxTTS; import faster_whisper"
}
qwen() { venv tts-qwen "from qwen_tts import Qwen3TTSModel" qwen-tts "transformers==4.57.3" "ml_dtypes<0.6" &&
         $K/tts-qwen/bin/python -c "from qwen_tts import Qwen3TTSModel"; }

models > setup_models.log 2>&1 & pm=$!
qwen > setup_qwen.log 2>&1 & pq=$!
cb > setup_cb.log 2>&1 & pc=$!
curl -sSfL -A "kings-acting-test/0.1" -o sfx/bulbul_cc0.ogg \
  "https://upload.wikimedia.org/wikipedia/commons/a/a7/Pycnonotus_sinensis_call.ogg" & ps=$!
rc=0
for x in "models:$pm" "tts-qwen:$pq" "tts-cb:$pc" "sfx:$ps"; do
  if wait ${x#*:}; then echo "ok   ${x%%:*}"; else echo "FAIL ${x%%:*} (see setup_*.log)"; rc=1; fi
done
exit $rc
