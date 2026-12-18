"""Build a character turnaround set locally with FLUX.2 klein 4B (Apache-2.0) from one approved reference image.

Usage: python tools/turnaround.py <reference.png> <shotlist.txt> <out_name> [--seeds 1]
shotlist.txt: one line per shot, "WxH | instruction" (e.g. "832x1216 | Same man, left profile view, full body").
Outputs land in ComfyUI/output/kings/<out_name>/NN_<seed>_*.png.
"""
import argparse, json, random, time, urllib.request, uuid
from pathlib import Path

API = "http://127.0.0.1:8188"
ROOT = Path(__file__).resolve().parent.parent
WF = json.loads((ROOT / "tools/comfy/flux2_klein_edit_api.json").read_text(encoding="utf-8"))


def call(path, data=None):
    req = urllib.request.Request(API + path, data=json.dumps(data).encode() if data else None,
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=30))


def upload(img):
    b = "----kings" + uuid.uuid4().hex
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{img.name}\"\r\n"
            f"Content-Type: image/png\r\n\r\n").encode() + img.read_bytes() + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request(API + "/upload/image", data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    return json.load(urllib.request.urlopen(req, timeout=60))["name"]


def run(ref, text, w, h, seed, prefix):
    wf = json.loads(json.dumps(WF))
    wf["4"]["inputs"]["image"] = ref
    wf["7"]["inputs"]["text"] = text
    wf["12"]["inputs"].update(width=w, height=h)
    wf["13"]["inputs"].update(width=w, height=h)
    wf["15"]["inputs"]["noise_seed"] = seed
    wf["18"]["inputs"]["filename_prefix"] = prefix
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
    ap.add_argument("reference"); ap.add_argument("shotlist"); ap.add_argument("out_name")
    ap.add_argument("--seeds", type=int, default=1)
    a = ap.parse_args()
    ref = upload(Path(a.reference))
    lines = [l for l in Path(a.shotlist).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    for i, line in enumerate(lines, 1):
        size, text = [x.strip() for x in line.split("|", 1)]
        w, h = map(int, size.split("x"))
        for _ in range(a.seeds):
            seed = random.randrange(2**31)
            t = run(ref, text, w, h, seed, f"kings/{a.out_name}/{i:02d}_{seed}")
            print(f"{i:02d} {t:5.1f}s  {text[:70]}", flush=True)
