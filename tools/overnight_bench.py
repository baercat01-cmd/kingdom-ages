"""Overnight benchmark for the laptop: queues Z-Image Turbo stills in ComfyUI and logs
seconds per image plus GPU temperature, clocks and power, so we get real numbers
for this RTX 5060 Laptop instead of estimates.

Usage (ComfyUI must be running on 127.0.0.1:8188):
  python tools/overnight_bench.py --hours 7          # the overnight run
  python tools/overnight_bench.py --images 2         # quick check

Writes runs/bench-<timestamp>/log.csv and gpu.csv; images go to ComfyUI/output/kings/.
Pauses if the GPU passes --max-temp (default 87 C) until it cools to 80 C.

ponytail: stills only. Video (Wan 2.2) gets its own benchmark once its models fit on disk.
"""
import argparse, csv, json, random, subprocess, threading, time, urllib.request
from datetime import datetime
from pathlib import Path

API = "http://127.0.0.1:8188"
ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = json.loads((ROOT / "tools/comfy/zimage_turbo_api.json").read_text(encoding="utf-8"))

STYLE = ("documentary realism, natural light, Iron Age southern Levant c. 1070 BCE, "
         "shot on a cinema camera with a spherical prime lens, soft filmic image, fine grain, "
         "no marble, no columns, no modern clothing")

# Prompts taken from the bible's AI prompt blocks (bible/cast/samuel.md, bible/places/shiloh.md, bible/peoples/).
SUBJECTS = [
    "Samuel, Iron Age Israelite man about fifty, long lean narrow face, high cheekbones, deep-set very dark brown eyes, "
    "thick straight dark brows with a small scar notch through the outer left eyebrow, long slightly aquiline nose, "
    "never-cut hair in long rope-like locks tied back with a cord, full beard with first grey at the chin, "
    "cream undyed wool mantle with a narrow dark-red woven hem band, standing on a hillside at dawn",
    "boy of about seven asleep on a mat in a dark tent sanctuary, a single oil lamp burning on a stand, woven curtains, "
    "simple undyed linen ephod, long uncut dark hair",
    "Shiloh, rounded hill at the north end of a green valley of vineyards and olives, stone-walled sanctuary enclosure "
    "on the summit with curtains above, smoke rising from the altar, small flat-roofed stone and mudbrick houses on the slopes",
    "Iron Age hill-country Israelite village, flat-roofed four-room houses joined in a ring, women grinding grain at saddle "
    "querns in a courtyard, goats, hand-woven undyed wool tunics, dusty and lived-in",
    "Philistine elite warrior, clean-shaven, tall upright reed-and-feather headdress on a decorated band, tasselled kilt, "
    "banded leather corselet, round bronze-rimmed shield, mudbrick city wall behind",
    "lean bearded Israelite farmer about 35 ploughing a terraced field with two oxen at sunset, belted wool tunic, "
    "limestone outcrops, olive trees",
]
SIZES = [(1344, 768), (1920, 1088)]  # 16:9 draft and near-1080p


def post(path, data):
    req = urllib.request.Request(API + path, data=json.dumps(data).encode(), headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=30))


def get(path):
    return json.load(urllib.request.urlopen(API + path, timeout=30))


def gpu_now():
    q = "temperature.gpu,clocks.sm,power.draw,memory.used,utilization.gpu"
    out = subprocess.run(["nvidia-smi", f"--query-gpu={q}", "--format=csv,noheader,nounits"],
                         capture_output=True, text=True).stdout.strip()
    return [x.strip() for x in out.split(",")] if out else ["", "", "", "", ""]


def watch_gpu(path, stop):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["time", "temp_c", "sm_clock_mhz", "power_w", "vram_used_mib", "util_pct"])
        while not stop.is_set():
            w.writerow([datetime.now().isoformat(timespec="seconds"), *gpu_now()])
            f.flush()
            stop.wait(15)


def run_one(prompt, w, h, seed):
    wf = json.loads(json.dumps(WORKFLOW))
    wf["27"]["inputs"]["text"] = f"{prompt}, {STYLE}"
    wf["13"]["inputs"].update(width=w, height=h)
    wf["3"]["inputs"]["seed"] = seed
    wf["9"]["inputs"]["filename_prefix"] = f"kings/bench_{w}x{h}"
    pid = post("/prompt", {"prompt": wf})["prompt_id"]
    t0 = time.time()
    while True:
        hist = get(f"/history/{pid}")
        if pid in hist:
            status = hist[pid].get("status", {})
            if status.get("status_str") == "error":
                raise RuntimeError(json.dumps(status.get("messages", []))[:500])
            if status.get("completed"):
                return time.time() - t0
        time.sleep(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=0)
    ap.add_argument("--images", type=int, default=0)
    ap.add_argument("--max-temp", type=int, default=87)
    a = ap.parse_args()
    if not (a.hours or a.images):
        ap.error("give --hours or --images")

    out = ROOT / "runs" / f"bench-{datetime.now():%Y%m%d-%H%M}"
    out.mkdir(parents=True)
    stop = threading.Event()
    threading.Thread(target=watch_gpu, args=(out / "gpu.csv", stop), daemon=True).start()

    end = time.time() + a.hours * 3600 if a.hours else float("inf")
    n, times = 0, []
    with open(out / "log.csv", "w", newline="") as f:
        log = csv.writer(f)
        log.writerow(["time", "n", "width", "height", "seconds", "temp_after_c", "subject"])
        while time.time() < end and (not a.images or n < a.images):
            temp = gpu_now()[0]
            if temp.isdigit() and int(temp) >= a.max_temp:
                print(f"GPU at {temp} C, cooling...", flush=True)
                while gpu_now()[0].isdigit() and int(gpu_now()[0]) > 80:
                    time.sleep(30)
            w, h = SIZES[n % len(SIZES)]
            subj = SUBJECTS[n % len(SUBJECTS)]
            try:
                secs = run_one(subj, w, h, random.randint(1, 2**31))
            except Exception as e:  # keep the night going; log the failure
                print("job failed:", e, flush=True)
                log.writerow([datetime.now().isoformat(timespec="seconds"), n, w, h, "FAILED", gpu_now()[0], str(e)[:120]])
                time.sleep(10)
                n += 1
                continue
            n += 1
            times.append((w, secs))
            log.writerow([datetime.now().isoformat(timespec="seconds"), n, w, h, f"{secs:.1f}", gpu_now()[0], subj[:60]])
            f.flush()
            print(f"#{n} {w}x{h} {secs:.1f}s", flush=True)
    stop.set()

    for w, _ in SIZES:
        s = [t for ww, t in times if ww == w]
        if s:
            print(f"{w}px: {len(s)} images, median {sorted(s)[len(s)//2]:.1f}s "
                  f"(first {s[0]:.1f}s includes model load)")
    print("logs:", out)


if __name__ == "__main__":
    main()
