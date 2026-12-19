# Reusing the cast training setup

This is a record of the December 2026 test. Confirm rental, spending, termination and actor approvals before a new run. The commands below only prepare an existing pod and train a single approved archive. They do not rent or release hardware.

## Before renting

Prepare one ZIP per reviewed actor. Place actor.yaml at the root and matching numbered PNG and UTF-8 TXT files under actor/, replacing actor with the short name throughout. Keep one age stage per archive. Use a unique job name per run. Save the ZIP checksum with Get-FileHash. Keep all source images locally.

The three cloud-v1 folders contain the exact training recipes and local archives for this run.

| Actor | Source folder under training | Trigger |
| --- | --- | --- |
| Saul | saul-chosen/L-v1/review-24-v1 | sml_saul |
| Samuel | samuel-old/v8-daylight-v1 | sml_samuel |
| Jonathan | jonathan-youth/v7-daylight-v1 | sml_jonathan |

## Once per fresh rental

The tested configuration used one RTX 5090 with 32 GB VRAM, the ostris/aitoolkit:0.14.3 image, 65 GB of container disk and SSH. The disk is temporary. Reuse the same model cache for sequential actors. The initial text embedding batch of 16 ran out of memory before training. This private working directory reduces it to two while keeping the installed toolkit intact.

```bash
set -eu
mkdir -p /workspace/kings
cd /workspace/kings
grep -n 'TEXT_EMBED_CACHE_BATCH' /app/ai-toolkit/toolkit/dataloader_mixins.py
mkdir trainer2
cd trainer2
for item in /app/ai-toolkit/*; do if [ "$item" != /app/ai-toolkit/toolkit ]; then ln -s "$item" .; fi; done
mkdir toolkit
for item in /app/ai-toolkit/toolkit/*; do if [ "$item" != /app/ai-toolkit/toolkit/dataloader_mixins.py ]; then ln -s "$item" toolkit/; fi; done
sed -e 's/^TEXT_EMBED_CACHE_BATCH = 16/TEXT_EMBED_CACHE_BATCH = 2/' /app/ai-toolkit/toolkit/dataloader_mixins.py > toolkit/dataloader_mixins.py
grep '^TEXT_EMBED_CACHE_BATCH = 2' toolkit/dataloader_mixins.py

```

## Once per approved actor

Send the ZIP over SSH to /root using a new filename. Verify the SHA-256 against the local copy. Run the following in Bash with the short actor name and expected digest set in the environment. Use a fresh process for each actor. Wait for SUCCESS and check the final weights before starting another job. Upload the next approved archive while the current job runs.

```bash
set -eu
cd /workspace/kings
[[ "$actor" =~ ^[a-z0-9_]+$ ]]
[[ "$digest" =~ ^[a-fA-F0-9]{64}$ ]]
test ! -e "$actor.yaml"
test ! -e "$actor"
echo "$digest  /root/$actor.zip" | sha256sum -c -
unzip -qn "/root/$actor.zip"
cd trainer2
export HF_HOME=/workspace/kings/hf HF_HUB_DISABLE_XET=1 HF_XET_HIGH_PERFORMANCE=0
export PYTHONUNBUFFERED=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
python3 -m run "/workspace/kings/$actor.yaml"
echo SUCCESS
```

The 1,500-step recipe uses rank 16, batch size one, 512 and 768 resolution buckets, AdamW8bit and a learning rate of 0.0001. Three fixed prompts at strength 0.7 run every 250 steps. Review the full sequence before choosing a checkpoint.

## Before release

Download from /workspace/kings/output/JOB into KingsData/trained/JOB. Verify SHA-256 on both ends for all six weights, 18 sample images, config.yaml and the final optimizer.pt. Check that downloads have finished and no approved jobs remain. Release the authorized pod by exact ID and confirm billing has stopped. Run the [16-shot review](../bible/style/character-pipeline.md#standard-test-sheet-step-8) locally with tools/look.py and score it with tools/face_match.py. Keep the visual review separate from the similarity results.
