"""Per-shot driving audio for S2V (on the pod, /workspace/kings). Each track is padded with silence to a whole number
of 77-frame chunks at 16 fps so the clip length matches. Samuel's off-screen line in shot 5 is NOT in the elder's
driving track (so the elder's lips stay shut); it's written separately with its offset for the edit.
"""
import json, math, numpy as np, soundfile as sf

L = "voices/lines/"
PICK = {"s1": "s1_here_then_t1", "e1": "e1_demand_t0", "s2": "s2_my_sons_t0", "f1": "f1_witnesses_t0",
        "s3": "s3_where_t1", "f2": "f2_at_home_t0", "f3": "f3_walk_again_t1", "s4": "s4_stay_t2"}
SR = 24000
CHUNK = 77 / 16
CHUNK_SAMPLES = 115500  # 77 frames / 16 fps * 24000 Hz, integer so comfy_run.py counts the same chunks


def load(k):
    y, sr = sf.read(L + PICK[k] + ".wav")
    assert sr == SR
    return y


def sil(s):
    return np.zeros(int(s * SR))


# shot -> list of segments (seconds of silence or a line key)
SHOTS = {
    "sh1_wide": [1.6, "s1", 0.8],
    "sh2_ots_ephraim": [0.4, "e1", 0.5],
    "sh3_samuel_listens": [4.0],
    "sh4_samuel_my_sons": [0.8, "s2", 1.0],
    "sh5_southern": [0.3, "f1", 0.35, ("gap", "s3"), 0.35, "f2", 0.9, "f3", 0.5],
    "sh6_samuel_stay": [0.6, "s4", 1.2],
}
meta = {}
for name, segs in SHOTS.items():
    parts, os_lines, t = [], [], 0.0
    for s in segs:
        if isinstance(s, tuple):  # off-screen line: silence in the driving track
            y = load(s[1]); os_lines.append({"line": PICK[s[1]], "at": round(t, 3)}); parts.append(sil(len(y) / SR))
        elif isinstance(s, str):
            parts.append(load(s))
        else:
            parts.append(sil(s))
        t += len(parts[-1]) / SR
    y = np.concatenate(parts)
    n = max(1, -(-len(y) // CHUNK_SAMPLES))
    y = np.concatenate([y, np.zeros(n * CHUNK_SAMPLES - len(y))])
    sf.write(f"audio/{name}.wav", y, SR)
    meta[name] = {"speech_s": round(t, 2), "chunks": n, "clip_s": round(n * CHUNK, 2), "offscreen": os_lines}
    print(name, meta[name])
json.dump(meta, open("audio/shots.json", "w"), indent=1)
