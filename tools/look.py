"""Render stills in Look v1 (bible/style/character-pipeline.md) with the local ComfyUI.

Look v2 = Z-Image Turbo bf16 base (fp8_e4m3fn), 12 steps, 1344x768 (or WxH per line), the realism block,
the set rules, optional face model at 0.7, then tools/film_finish.py (v2). Look v1 = the same with the v1 wording and finish.

Shot file: one shot per line, "WxH | subject and action" or just "subject and action"; '#' lines are comments.
The script appends the costume line (--costume), the realism block and the set rules to every shot.

Usage:
  python tools/look.py shots.txt OUTNAME [--lora file.safetensors] [--strength 0.7] [--costume "..."] [--seeds 1] [--seed N]
  [--init render.jpg --denoise 0.4]  refine a set render instead of starting from noise (E01-66: the render is held;
                                     low denoise keeps every building, only light and surface realism change)
Raw renders land in ComfyUI/output/kings/<OUTNAME>/; finished copies in KingsData/look/<OUTNAME>/ (outside the repo).
"""
import argparse, io, json, os, random, time, urllib.parse, urllib.request
from pathlib import Path

from film_finish import finish
from PIL import Image

API = os.environ.get("COMFY_API", "http://127.0.0.1:8188")  # a rented pod: tunnel its ComfyUI and set COMFY_API
ROOT = Path(__file__).resolve().parent.parent
WF = json.loads((ROOT / "tools/comfy/look_v1_api.json").read_text(encoding="utf-8"))
COMFY_OUT = Path(r"C:/Users/baerc/ComfyUI/ComfyUI_windows_portable/ComfyUI/output")
FINISHED = Path(r"C:/Users/baerc/KingsData/look")

# ponytail: positive wording only. Z-Image runs at cfg 1 (no negative guidance), so "no tiled roofs" ADDS tiles.
# Say what IS there; keep the reject list (show-look.md 9.3) for screening, not for the prompt.
REALISM = ("candid documentary photograph, caught mid-moment, off-centre framing, natural light, sharp clear frame "
           "from a film, matte dry skin, dry matte hair, real weathered skin with sun damage and age spots, unretouched, flat natural light, "
           "ordinary and imperfect, slightly asymmetric face, natural uneven hair")
# Night (show-look.md 3.4): fire is the only key, most of the frame is black, never a blue grade.
# ponytail: a shot line containing "night" swaps the light words; add a flag only if a day shot ever says "night".
REALISM_NIGHT = ("candid documentary photograph, caught mid-moment, off-centre framing, sharp clear frame from a film, "
                 "lit only by the small warm flame of a clay oil lamp, warm firelight on one side of the face, "
                 "the rest of the frame falls into deep black shadow, matte dry skin, dry matte hair, real weathered skin with "
                 "sun damage and age spots, unretouched, ordinary and imperfect, slightly asymmetric face, natural uneven hair")
SET_RULES = ("ancient Iron Age hill-country village of rough mud-plastered houses with flat roofs made of wooden beams "
             "covered with packed clay and a low mud parapet, small square openings with wooden shutters, "
             "lamps are small open saucer-shaped clay oil lamps; clothing is coarse hand-woven matte wool and linen, "
             "a knee-length tunic with bare legs below the knee and plain leather sandals or bare feet")


def call(path, data=None):
    req = urllib.request.Request(API + path, data=json.dumps(data).encode() if data else None,
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=30))


def upload(path):
    """Put a local image into ComfyUI's input folder (works for a local or tunnelled ComfyUI)."""
    b = "----kings"; data = Path(path).read_bytes()
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{Path(path).name}\"\r\n"
            f"Content-Type: application/octet-stream\r\n\r\n").encode() + data + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request(API + "/upload/image", data=body, headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    return json.load(urllib.request.urlopen(req, timeout=60))["name"]


def build(text, w, h, seed, prefix, lora, strength, init=None, denoise=1.0):
    wf = json.loads(json.dumps(WF))
    if init:  # img2img: encode the set render instead of an empty latent
        wf["50"] = {"class_type": "LoadImage", "inputs": {"image": init}}
        wf["51"] = {"class_type": "ImageScale", "inputs": {"image": ["50", 0], "upscale_method": "lanczos", "width": w, "height": h, "crop": "center"}}
        wf["52"] = {"class_type": "VAEEncode", "inputs": {"pixels": ["51", 0], "vae": ["29", 0]}}
        wf["3"]["inputs"]["latent_image"] = ["52", 0]; wf["3"]["inputs"]["denoise"] = denoise
        del wf["13"]
    wf["27"]["inputs"]["text"] = text
    if "13" in wf:
        wf["13"]["inputs"].update(width=w, height=h)
    wf["3"]["inputs"]["seed"] = seed
    wf["9"]["inputs"]["filename_prefix"] = prefix
    if lora:
        wf["40"]["inputs"].update(lora_name=lora, strength_model=strength)
    else:  # no face model: sampler takes the base model directly
        wf["11"]["inputs"]["model"] = ["28", 0]
        del wf["40"]
    return wf


def run(wf):
    pid = call("/prompt", {"prompt": wf})["prompt_id"]
    while True:
        h = call(f"/history/{pid}").get(pid, {})
        st = h.get("status", {})
        if st.get("status_str") == "error":
            raise RuntimeError(json.dumps(st.get("messages", []))[:500])
        if st.get("completed"):
            return [i for o in h["outputs"].values() for i in o.get("images", [])]
        time.sleep(1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("shots"); ap.add_argument("outname")
    ap.add_argument("--lora"); ap.add_argument("--strength", type=float, default=0.7)
    ap.add_argument("--costume", default="")
    ap.add_argument("--seeds", type=int, default=1); ap.add_argument("--seed", type=int)
    ap.add_argument("--init", help="refine this image (a set render) instead of generating from noise")
    ap.add_argument("--denoise", type=float, default=0.4)
    ap.add_argument("--raw", action="store_true", help="the shot line is the whole prompt (no realism block or set rules), e.g. a macro insert")
    a = ap.parse_args()
    lines = [l.strip() for l in Path(a.shots).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    dst = FINISHED / a.outname
    dst.mkdir(parents=True, exist_ok=True)
    init = upload(a.init) if a.init else None
    for n, line in enumerate(lines, 1):
        w, h, text = 1344, 768, line
        if "|" in line and "x" in line.split("|", 1)[0]:
            size, text = [x.strip() for x in line.split("|", 1)]
            w, h = map(int, size.split("x"))
        prompt = text if a.raw else ", ".join(x for x in (text, a.costume, REALISM_NIGHT if "night" in text.lower() else REALISM) if x) + "; " + SET_RULES
        for _ in range(a.seeds):
            seed = a.seed if a.seed is not None else random.randrange(2**31)
            t0 = time.time()
            imgs = run(build(prompt, w, h, seed, f"kings/{a.outname}/{n:02d}_{seed}", a.lora, a.strength, init, a.denoise))
            for i in imgs:
                src = COMFY_OUT / i.get("subfolder", "") / i["filename"]
                if not src.exists():  # remote ComfyUI: fetch the raw render over the API
                    q = urllib.parse.urlencode({"filename": i["filename"], "subfolder": i.get("subfolder", ""), "type": "output"})
                    src = io.BytesIO(urllib.request.urlopen(f"{API}/view?{q}", timeout=60).read())
                finish(Image.open(src).convert("RGB"), seed).save(dst / i["filename"])
            print(f"{n:02d} seed {seed}: {time.time() - t0:.1f} s", flush=True)
