"""Demo music for the composer pitch reel: Stable Audio 3 Small Music (same graph as ComfyUI's SA3 blueprint) through the running ComfyUI (its own queue keeps it to one GPU job).

  python tools/pitch/make_music.py [cue ...]
Writes KingsData/pitch/music/<cue>_<seed>.flac. The cues follow seasons/season-1/ep01-music-spotting-v1.md.
ponytail: these are AI sketches to talk over with a composer, not the score; the real cues are written to picture lock.
"""
import json, os, shutil, sys, time, urllib.request

URL = "http://127.0.0.1:8188"
COMFY_OUT = "C:/Users/baerc/ComfyUI/ComfyUI_windows_portable/ComfyUI/output"
OUT = "C:/Users/baerc/KingsData/pitch/music"
MODEL = "stable_audio_3_small_music.safetensors"  # ACE-Step 1.5 was too big for the connection (15 GB)
BASE = "cinematic film score, instrumental, no vocals, no choir, no drum kit, no synth, ancient Near East, "

# cue: (seconds, bpm, key, tags)
CUES = {
    "journey": (36, 96, "D major", BASE + "light plucked oud and lyre walking figure, soft frame drum, warm, forward, hopeful, "
                "two travellers setting out at dawn, gentle strings underneath"),
    "lamp": (20, 60, "A minor", BASE + "one high sustained violin note, ethereal, very quiet, night, a lamp flame, minimal, still, "
             "almost silence"),
    "golden": (36, 66, "F major", BASE + "warm strings and a soft oud, golden hour, bittersweet, slow, tender but unresolved, "
               "ends on an open suspended chord"),
    "stone_theme": (30, 66, "D major", BASE + "solo cello alone, quiet simple hymn-like melody, dawn, memory, tender, "
                    "nostalgic, unaccompanied"),
}
SEEDS = (11, 23)


def prompt(cue, seed):
    sec, bpm, key, tags = CUES[cue]
    text = "%s, %s, %d BPM" % (tags, key, bpm)
    return {
        "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": MODEL}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "t5gemma_b_b_ul2.safetensors", "type": "stable_audio", "device": "default"}},
        "3": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": text}},
        "4": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": ""}},
        "5": {"class_type": "EmptyLatentAudio", "inputs": {"seconds": float(sec), "batch_size": 1}},
        "6": {"class_type": "KSampler", "inputs": {"model": ["1", 0], "positive": ["3", 0], "negative": ["4", 0], "latent_image": ["5", 0],
                                                   "seed": seed, "steps": 8, "cfg": 1.0, "sampler_name": "lcm",
                                                   "scheduler": "simple", "denoise": 1.0}},
        "7": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["6", 0], "vae": ["1", 2]}},
        "8": {"class_type": "SaveAudio", "inputs": {"audio": ["7", 0], "filename_prefix": "kings-pitch/%s_%d" % (cue, seed)}},
    }


def post(path, body=None):
    req = urllib.request.Request(URL + path, data=json.dumps(body).encode() if body else None,
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req))


os.makedirs(OUT, exist_ok=True)
todo = [(c, s) for c in (sys.argv[1:] or CUES) for s in SEEDS]
ids = {post("/prompt", {"prompt": prompt(c, s)})["prompt_id"]: (c, s) for c, s in todo}
print("queued", len(ids), flush=True)
while ids:
    time.sleep(10)
    for pid in list(ids):
        h = post("/history/" + pid).get(pid)
        if not h:
            continue
        c, s = ids.pop(pid)
        files = [a for o in h.get("outputs", {}).values() for a in o.get("audio", [])]
        if not files:
            print("FAILED", c, s, json.dumps(h.get("status"))[:400], flush=True)
            continue
        f = files[0]
        shutil.copy(os.path.join(COMFY_OUT, f["subfolder"], f["filename"]), os.path.join(OUT, "%s_%d.flac" % (c, s)))
        print("done", c, s, flush=True)
