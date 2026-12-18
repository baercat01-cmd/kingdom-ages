"""Add Samuel's old scar to training images with FLUX.2 klein, using two references: the image itself and the scar close-up.

Usage: python tools/scar_pass.py <scar_reference.png> <prompt.txt> <img1.png> [img2.png ...]
Output keeps each image's size; written to ComfyUI/output/kings/scarpass/<stem>_*.png.
"""
import json, random, sys, time
from pathlib import Path
from PIL import Image  # noqa: only for size; run with ComfyUI's python if system python lacks PIL
sys.path.insert(0, str(Path(__file__).parent))
from turnaround import call, upload, ROOT

WF = json.loads((ROOT / "tools/comfy/flux2_klein_edit2_api.json").read_text(encoding="utf-8"))

if __name__ == "__main__":
    scar, prompt_file, *imgs = sys.argv[1:]
    text = Path(prompt_file).read_text(encoding="utf-8").strip()
    ref2 = upload(Path(scar))
    for img in imgs:
        p = Path(img); w, h = Image.open(p).size
        w, h = w // 16 * 16, h // 16 * 16
        wf = json.loads(json.dumps(WF))
        wf["4"]["inputs"]["image"] = upload(p); wf["20"]["inputs"]["image"] = ref2
        wf["7"]["inputs"]["text"] = text
        wf["12"]["inputs"].update(width=w, height=h); wf["13"]["inputs"].update(width=w, height=h)
        wf["15"]["inputs"]["noise_seed"] = random.randrange(2**31)
        wf["18"]["inputs"]["filename_prefix"] = f"kings/scarpass/{p.stem}"
        pid = call("/prompt", {"prompt": wf})["prompt_id"]
        while True:
            st = call(f"/history/{pid}").get(pid, {}).get("status", {})
            if st.get("status_str") == "error": raise RuntimeError(str(st)[:400])
            if st.get("completed"): break
            time.sleep(1)
        print("done", p.name, flush=True)
