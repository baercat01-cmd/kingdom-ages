"""Cut the Copernicus GLO-90 window around Tel Beer-sheba for the village set (only the 3" tile covers E034).

python tools/terrain/beersheba_dem.py -> blender/terrain/beersheba_dem.npy (+ .json): metres, rows north->south.
"""
import json
from pathlib import Path
import numpy as np, tifffile
from numpy.lib.stride_tricks import sliding_window_view as swv

ROOT = Path(__file__).resolve().parents[2]
TELL = (31.2456, 34.8408)  # Tel Beer-sheba (Tel Sheva), the hearing set's site
z = tifffile.imread("C:/Users/baerc/KingsData/dem/Copernicus_DSM_COG_30_N31_00_E034_00_DEM.tif").astype(np.float32)
n = z.shape[0]  # 1200 px per degree; top-left pixel centre is (32 N, 34 E)
r, c = round((32 - TELL[0]) * n), round((TELL[1] - 34) * n)
win = np.median(swv(z[r - 41:r + 42, c - 41:c + 42], (3, 3)), axis=(2, 3))  # DSM: knock down single-pixel modern buildings
dy = 111_320 / n
dx = dy * np.cos(np.radians(TELL[0]))
out = ROOT / "blender" / "terrain" / "beersheba_dem"
np.save(out.with_suffix(".npy"), win)
out.with_suffix(".json").write_text(json.dumps({"centre": TELL, "px_east_m": dx, "px_north_m": dy, "size": win.shape[0],
                                                "source": "Copernicus GLO-90 DSM, 3x3 median"}, indent=1))
print(win.shape, round(dx, 1), round(dy, 1), win.min(), win.max())
