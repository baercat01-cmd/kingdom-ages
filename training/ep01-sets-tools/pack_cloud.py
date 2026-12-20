# ponytail: pack one screened set for the overnight card (render-queue session's spec, 2026-12-19). Usage: python pack_cloud.py <id>
import hashlib, re, sys, zipfile
from pathlib import Path
i = sys.argv[1]; actor = i.replace("-", "_")
D = Path("C:/Users/baerc/KingsData/cloud-run-2026-12-19")
DS = Path(f"C:/Users/baerc/ai-toolkit/datasets/{i}")
t = Path(f"C:/Users/baerc/ai-toolkit/config/{i}.yaml").read_text(encoding="utf-8").replace("\r", "")
t = re.sub(r'training_folder: ".*?"', 'training_folder: "/workspace/kings/output"', t)
t = re.sub(r'folder_path: ".*?"', f'folder_path: "/workspace/kings/{actor}"', t)
for k in ("low_vram", "layer_offloading", "te_on_cpu"):
    t = re.sub(rf"(\b{k}:) true", r"\1 false", t)
t = re.sub(r'name: "[^"]*"', f'name: "{actor}_v1"', t)
assert "/workspace/kings/output" in t and f"/workspace/kings/{actor}" in t and "low_vram: false" in t and "te_on_cpu: false" in t
(D / f"{actor}.yaml").write_text(t, encoding="utf-8", newline="\n")
z = D / f"{actor}.zip"
files = sorted(p for p in DS.iterdir() if p.suffix in (".png", ".txt"))
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
    f.write(D / f"{actor}.yaml", f"{actor}.yaml")
    for p in files: f.write(p, f"{actor}/{p.name}")
(D / f"{actor}.sha256").write_text(hashlib.sha256(z.read_bytes()).hexdigest(), encoding="ascii", newline="")
with open(D / "extra.txt", "a", encoding="utf-8", newline="\n") as f: f.write(actor + "\n")
print(actor, len(files), "files", z)
