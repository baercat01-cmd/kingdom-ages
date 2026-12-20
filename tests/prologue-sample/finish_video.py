"""Look v2 on a clip: film_finish.finish_v2 on every frame, re-encoded H.264 (CRF 18). Run with ComfyUI's python (has PyAV).
  finish_video.py in.mp4 out.mp4
ponytail: no audio track (the I2V clips have none)."""
import sys
from pathlib import Path
import av
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from film_finish import finish_v2

src, dst = av.open(sys.argv[1]), av.open(sys.argv[2], "w")
vin = src.streams.video[0]
out = dst.add_stream("libx264", rate=vin.average_rate)
out.width, out.height, out.pix_fmt, out.options = vin.width, vin.height, "yuv420p", {"crf": "18"}
for f in src.decode(vin):
    for p in out.encode(av.VideoFrame.from_image(finish_v2(f.to_image()))):
        dst.mux(p)
for p in out.encode():
    dst.mux(p)
dst.close()
