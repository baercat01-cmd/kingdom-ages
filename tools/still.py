"""Make stills from prompt files with the local ComfyUI (Z-Image Turbo).

Usage: python tools/still.py concept-art/ep01/prompt-samuel-lamp-v2.txt [more.txt ...] [--seeds 2]
Writes to ComfyUI/output/kings/<prompt-file-stem>_<seed>_*.png and prints the time per image.
"""
import argparse, json, random, time, urllib.request
from pathlib import Path

API = "http://127.0.0.1:8188"
ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = json.loads((ROOT / "tools/comfy/zimage_turbo_api.json").read_text(encoding="utf-8"))


def call(path, data=None):
    req = urllib.request.Request(API + path, data=json.dumps(data).encode() if data else None,
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=30))


def make(prompt, prefix, seed, w=1344, h=768):
    wf = json.loads(json.dumps(WORKFLOW))
    wf["27"]["inputs"]["text"] = prompt
    wf["13"]["inputs"].update(width=w, height=h)
    wf["3"]["inputs"]["seed"] = seed
    wf["9"]["inputs"]["filename_prefix"] = f"kings/{prefix}_{seed}"
    pid = call("/prompt", {"prompt": wf})["prompt_id"]
    t0 = time.time()
    while True:
        st = call(f"/history/{pid}").get(pid, {}).get("status", {})
        if st.get("status_str") == "error":
            raise RuntimeError(json.dumps(st.get("messages", []))[:500])
        if st.get("completed"):
            return time.time() - t0
        time.sleep(1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--seeds", type=int, default=2)
    a = ap.parse_args()
    for f in a.files:
        p = Path(f)
        for _ in range(a.seeds):
            seed = random.randrange(2**31)
            print(f"{p.stem} seed {seed}: {make(p.read_text(encoding='utf-8').strip(), p.stem, seed):.1f} s", flush=True)
