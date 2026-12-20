# Phone-size copy of the pitch reel (960x540, ~25 MB): python tools/pitch/phone_copy.py <src.mp4> <dst.mp4>
import av, sys
src, dst = sys.argv[1], sys.argv[2]
i = av.open(src); o = av.open(dst, "w")
vs = o.add_stream("libx264", rate=24); vs.width, vs.height, vs.pix_fmt = 960, 540, "yuv420p"
vs.bit_rate = 700_000; vs.options = {"preset": "slow"}
as_ = o.add_stream("aac", rate=48000); as_.layout = "stereo"; as_.bit_rate = 128_000
rs = av.AudioResampler(format="fltp", layout="stereo", rate=48000)
for f in i.decode(audio=0):
    for g in rs.resample(f):
        g.pts = None; o.mux(as_.encode(g))
o.mux(as_.encode())
i.seek(0)
for f in i.decode(video=0):
    o.mux(vs.encode(f.reformat(960, 540)))
o.mux(vs.encode()); o.close()
