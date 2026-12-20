"""AI table read (guide track) for a Kings of Israel episode script.

CPU only: Kokoro-82M through kokoro-onnx (onnxruntime, CPU provider forced).
Reads NARR, GOD and character (AI) lines; PICTURE / SOUND / ON SCREEN become pauses.
"/" = short pause, "//" = long pause. Tags in [ ] and *(directions)* are skipped.

Usage (from the venv at C:\\Users\\baerc\\tts):
    venv\\Scripts\\python tableread.py <script.md> <out_dir>

Writes <out_dir>/<name>.mp3, cues.json, cues.csv, cues.md (with runtime by act) and player.html.
ponytail: chunks are cached by hash in <out_dir>/../cache, so re-runs after script edits only
synthesize changed lines. Crowd/girls lines are simple layered mixes of 2-3 voices, not a real crowd.
"""
import csv, hashlib, json, os, re, sys
import numpy as np

TTS_DIR = os.environ.get("KOKORO_DIR", r"C:\Users\baerc\tts")
SR = 24000
SHORT, LONG = 0.35, 0.9          # "/" and "//"
PIC_DEFAULT, SOUND_DEFAULT, SCREEN_DEFAULT = 1.5, 1.0, 2.0
GOD_SPEED, GOD_GAP = 0.85, 1.0

NARRATOR = ("am_michael", 1.0)
# role -> list of (voice, speed); several voices = layered mix
VOICES = {
    "SAMUEL": [("bm_george", 0.92)], "SAUL": [("am_onyx", 0.98)], "SERVANT": [("am_puck", 1.08)],
    "KISH": [("bm_lewis", 0.95)], "ELDER": [("bm_daniel", 0.92)], "AHINOAM": [("bf_emma", 1.0)],
    "JONATHAN": [("am_liam", 1.05)], "UNCLE": [("bm_fable", 1.05)],
    "MAN AT THE TOMB": [("am_eric", 1.0)], "MAN WITH THE BREAD": [("am_echo", 1.0)],
    "TOWNSMAN": [("am_eric", 1.02)], "TOWNSMAN 2": [("am_adam", 1.0)], "OLD MAN": [("bm_daniel", 0.95)],
    "MAN": [("am_fenrir", 1.0)], "MESSENGER": [("am_echo", 1.08)], "GUEST": [("bm_daniel", 1.0)], "COOK": [("am_fenrir", 0.95)], "MAN AT THE WALL": [("am_santa", 1.0)], "ABIAH": [("am_liam", 0.95)], "ABIJAH": [("am_liam", 0.95)], "LANDOWNER": [("am_santa", 0.95)], "SECOND MAN AT THE TOMB": [("am_adam", 1.0)], "NEIGHBOUR": [("am_eric", 1.0)], "VOICES": [("am_adam", 1.0), ("am_eric", 0.97)], "ISRAELITES AT MIZPAH": [("am_adam", 1.0), ("am_eric", 0.97), ("am_fenrir", 1.03)], "YOUNG MAN": [("am_puck", 1.0)], "FIRST GIRL": [("af_bella", 1.05)], "SECOND GIRL": [("af_sky", 1.0)], "THIRD GIRL": [("af_nicole", 1.08)], "TOWNSWOMAN": [("bf_isabella", 1.05)], "PHILISTINE SOLDIER": [("am_santa", 1.0)], "NEIGHBOUR": [("am_eric", 1.0)],
    "JOEL": [("am_echo", 0.98)], "RICH MAN": [("am_santa", 0.95)], "FARMER": [("am_eric", 0.93)], "HILL FARMER": [("am_adam", 1.05)],
    "EPHRAIM ELDER": [("bm_daniel", 0.95)], "SOUTHERN ELDER": [("am_eric", 0.93)], "BENJAMIN ELDER": [("am_adam", 0.97)],
    "JUDAH ELDER": [("am_fenrir", 0.95)], "MANASSEH ELDER": [("bm_fable", 0.85)],
    "MESSENGER OF JABESH": [("am_echo", 1.05)], "ELDER OF JABESH": [("bm_daniel", 0.9)], "NAHASH": [("am_santa", 0.9)],
    "CAPTAIN": [("am_adam", 1.05)], "MAN OF GAD": [("am_fenrir", 0.97)], "MAN OF ISRAEL": [("am_eric", 1.0)],
    "ELDER OF BEZEK": [("bm_daniel", 0.9)], "FARMER OF GIBEAH": [("am_eric", 0.97)], "PHILISTINE SMITH": [("bm_lewis", 0.9)],
    "RUNNER": [("am_puck", 1.05)], "VOICE": [("am_adam", 1.0)], "ARMOURBEARER": [("am_liam", 1.1)],
    "PHILISTINE SCOUT": [("am_fenrir", 1.05)], "PHILISTINE OFFICER": [("am_santa", 0.95)],
    "STRAGGLER": [("am_puck", 1.0)], "SCOUT": [("am_echo", 1.05)],
    "WATCHMAN": [("am_adam", 0.95)], "PHILISTINE OF THE OUTPOST": [("am_santa", 1.05)],
    "SECOND PHILISTINE": [("am_fenrir", 1.05)], "AHIAH": [("am_liam", 0.95)],
    "THE FILE": [("am_adam", 1.0), ("am_eric", 0.97)],
    "AGAG": [("bm_george", 1.05)], "TRAVELLER": [("am_puck", 1.05)],
    "KENITE ELDER": [("bm_daniel", 0.9)], "FARMER'S SON": [("am_liam", 1.1)],
    "ABNER": [("am_fenrir", 0.95)], "SOLDIER": [("am_adam", 1.0)],
    "CROWD": [("am_adam", 1.0), ("am_eric", 0.97), ("am_fenrir", 1.03)],
    "GIRLS": [("af_bella", 1.08), ("af_sky", 1.05)],
}
LANG = {"b": "en-gb", "a": "en-us"}

_k = None
def kokoro():
    global _k
    if _k is None:
        import onnxruntime as ort
        from kokoro_onnx import Kokoro
        so = ort.SessionOptions()   # keep CPU use modest: other work (model training) shares the machine
        so.intra_op_num_threads = int(os.environ.get("TABLEREAD_THREADS", "2")); so.inter_op_num_threads = 1
        sess = ort.InferenceSession(os.path.join(TTS_DIR, "kokoro-v1.0.onnx"), so, providers=["CPUExecutionProvider"])
        _k = Kokoro.from_session(sess, os.path.join(TTS_DIR, "voices-v1.0.bin"))
    return _k

def clean(t):
    t = re.sub(r"\[[^\]]*\]", "", t)                 # tags
    t = re.sub(r"\*\([^)]*\)\*", "", t)              # *(delivery notes)*
    t = t.replace("*", "").replace("`", "")
    return re.sub(r"\s+", " ", t).strip()

def say(t):
    """Text as the engine should pronounce it."""
    for a, b in [("LORD", "Lord"), ("To morrow", "Tomorrow"), ("4QSam-a", "four Q Sam A"),
                 ("Sha'ul", "Shaool"), ("sha'al", "shaal"), ("Giv'at ha-Elohim", "Givat ha Elohim"),
                 ("…", ", "), ("BC", "B C"), ("’", "'"), ("“", '"'), ("”", '"')]:
        t = t.replace(a, b)
    return t.strip(" ,")

def trim(a, thr=0.01):
    idx = np.where(np.abs(a) > thr)[0]
    return a[max(idx[0] - 240, 0): idx[-1] + 480] if len(idx) else a[:0]

def synth(text, voice, speed, cache):
    key = hashlib.sha1(f"{voice}|{speed}|{text}".encode()).hexdigest()
    p = os.path.join(cache, key + ".npy")
    if os.path.exists(p):
        return np.load(p)
    a, sr = kokoro().create(text, voice=voice, speed=speed, lang=LANG[voice[0]])
    a = trim(np.asarray(a, dtype=np.float32))
    np.save(p, a)
    return a

def silence(s):
    return np.zeros(int(s * SR), dtype=np.float32)

def speak(text, voices, cache):
    """Synthesize text with "/" and "//" pauses; several voices are mixed (crowd)."""
    tracks = []
    for i, (v, sp) in enumerate(voices):
        out = []
        for part in re.split(r"(//|/)", text):
            if part == "//": out.append(silence(LONG))
            elif part == "/": out.append(silence(SHORT))
            elif say(part):
                out.append(synth(say(part), v, sp, cache))
        tr = np.concatenate(out) if out else silence(0)
        tracks.append(np.concatenate([silence(0.12 * i), tr]))  # small stagger for layering
    n = max(len(t) for t in tracks)
    mix = sum(np.pad(t, (0, n - len(t))) for t in tracks) / (len(tracks) ** 0.5)
    return np.clip(mix, -1, 1)

BEAT, BEAT_MORE = 3.5, 2.0   # screen time: first beat of an action paragraph, then each further detail in the same shot

def beat_time(t):
    """Screen time for an action/picture line: 3.5 s for its first sentence, 2 s per further sentence; an explicit
    "Hold for N seconds" / "(N seconds)" adds N for that beat; "About N seconds" at the start is the total."""
    m = re.match(r"\s*About (\d+) seconds", t)
    if m:
        return float(m.group(1))
    if "(under the line)" in t:          # pictures that play under speech add no screen time
        return 0.3
    sentences = [x for x in re.split(r"(?<=[.!?])\s+", t) if re.search(r"[A-Za-z]", x)]
    total = 0.0
    for i, x in enumerate(sentences):
        h = re.search(r"(\d+(?:\.\d+)?)\s*seconds", x)
        total += min(float(h.group(1)), 20.0) if h else (BEAT if i == 0 else BEAT_MORE)
    return max(total, 1.5)

def seconds_in(t, default):
    m = re.search(r"(\d+(?:\.\d+)?)\s*(?:seconds|s\b)", t)
    return min(float(m.group(1)), 20.0) if m else default

def parse(path):
    """-> list of events: [kind, role, text, lineno, act].

    Reads two formats: the narrated drafts (**NARR:** / **NAME (AI):** / **PICTURE:** lines) and the
    screenplay drafts (### SLUGLINE, plain action paragraphs, a **NAME** cue line followed by dialogue).
    """
    ev, act, cont, speaker, narr_block = [], "Start", None, None, False
    lines = open(path, encoding="utf-8").read().splitlines()
    for n, raw in enumerate(lines, 1):
        line = raw.strip()
        if line.startswith("## "):
            if "Notes for production" in line: break
            act = line[3:].strip(); cont = speaker = None; narr_block = False; continue
        if not act or act == "Start" or line == "---":
            cont = speaker = None; continue
        if line.startswith("### "):                       # screenplay slugline
            narr_block = False
            ev.append(["scene", "SCENE", line[4:].strip(), n, act]); cont = speaker = None; continue
        if line.startswith("#"):
            cont = speaker = None; continue
        if speaker is not None:                            # dialogue lines under a **NAME** cue
            if not line and speaker[0] == "narr" and not speaker[2]:
                narr_block = True; speaker = None; continue  # "**NARRATOR • DIRECTION**" then a blank: a narration block
            if line:
                if speaker[2]: speaker[2] += " "
                speaker[2] += clean(line); continue
            ev.append(speaker[:]); speaker = None; continue
        if narr_block:  # paragraphs are narration, "> " lines are the picture under it, until the next cue
            if line.startswith("**"):
                narr_block = False
            else:
                if line and not line.startswith((">", "-", "|")):
                    ev.append(["narr", "NARR", clean(line), n, act])
                continue
        cue = re.match(r"^\*\*([A-Z][A-Z0-9 '\-]*?)(?:\s*\((?:V\.O\.|O\.S\.)\))?(?:\s*•[^*]*)?\*\*(?:\s*\*\([^)]*\)\*)?\s*$", line)
        if cue:
            name = cue.group(1).strip()
            kind = "narr" if name in ("NARRATOR", "NARR") else "god" if name == "GOD" else "line"
            speaker = [kind, "NARR" if kind == "narr" else name, "", n, act]; cont = None; continue
        m = re.match(r"\*\*([A-Z][A-Z0-9 '\-]*?)(?:\s*\(([^)]*)\))?(?:\s*`[^`]*`)?\s*:?\*\*:?\s*(.*)", line)
        if m:
            label, paren, body = m.group(1).strip(), m.group(2) or "", m.group(3)
            body = re.sub(r"^\s*\([^)]*\):?\s*", "", body)   # "(over black): ..."
            if label.startswith("PICTURE") and "UNCUT" in line:
                cont = None; continue   # the table read follows the YouTube cut
            if label == "NARR":
                ev.append(["narr", "NARR", clean(body), n, act]); cont = ev[-1]
            elif label == "GOD":
                ev.append(["god", "GOD", clean(body), n, act]); cont = None
            elif "AI" in paren:
                ev.append(["line", label, clean(body), n, act]); cont = None
            elif label.startswith("PICTURE"):
                ev.append(["picture", "PICTURE", clean(body), n, act]); cont = None
            elif label == "SOUND":
                ev.append(["sound", "SOUND", clean(body), n, act]); cont = None
            elif label.startswith("ON SCREEN") or label in ("TITLE", "SUBTITLE", "END CARD", "CARD"):
                ev.append(["screen", label, clean(body), n, act]); cont = None
            else:
                cont = None  # section headings inside What's Real, etc.
            continue
        if cont is not None and line and not line.startswith(("-", "|", ">")):
            cont[2] = (cont[2] + " // " + clean(line)).strip(" /")   # narration paragraph break
        elif not line:
            pass
        elif not line.startswith(("-", "|", ">", "**")):   # screenplay action paragraph
            ev.append(["action", "ACTION", clean(line), n, act]); cont = None
        else:
            cont = None
    if speaker is not None:
        ev.append(speaker)
    return ev

def build(script, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    cache = os.path.join(os.path.dirname(os.path.abspath(out_dir)), "cache")
    os.makedirs(cache, exist_ok=True)
    name = os.path.splitext(os.path.basename(script))[0]
    audio, cues, t = [], [], 0.0
    for kind, role, text, n, act in parse(script):
        if kind in ("picture", "action"): a = silence(beat_time(text))
        elif kind == "scene": a = silence(0.6)
        elif kind == "sound": a = silence(seconds_in(text, SOUND_DEFAULT))
        elif kind == "screen": a = silence(SCREEN_DEFAULT if role.startswith("ON") else 1.5)
        elif kind == "narr": a = np.concatenate([speak(text, [NARRATOR], cache), silence(0.5)])
        elif kind == "god":
            a = np.concatenate([silence(GOD_GAP), speak(text, [(NARRATOR[0], GOD_SPEED)], cache), silence(GOD_GAP)])
        else:
            if " AND " in role:   # e.g. SAUL AND SERVANT: both voices together
                vs = [v for r_ in role.split(" AND ") for v in VOICES.get(r_.strip(), [])] or [("am_echo", 1.0)]
            else:
                key = role if role in VOICES else re.sub(r"\s*\d+$", "", role)
                vs = VOICES.get(key, [("am_echo", 1.0)])
            a = np.concatenate([speak(text, vs, cache), silence(0.5)])
        if not text and kind in ("narr", "god", "line"):
            continue
        cues.append({"t": round(t, 2), "dur": round(len(a) / SR, 2), "kind": kind, "who": role,
                     "text": text.replace(" //", "").replace(" /", ""), "line": n, "act": act})
        audio.append(a); t += len(a) / SR
        print(f"{t/60:6.2f} min  {role:<18} {text[:60]}", flush=True)
    pcm = (np.concatenate(audio) * 32767).astype(np.int16)
    import lameenc
    enc = lameenc.Encoder(); enc.set_bit_rate(64); enc.set_in_sample_rate(SR); enc.set_channels(1); enc.set_quality(2)
    open(os.path.join(out_dir, name + ".mp3"), "wb").write(enc.encode(pcm.tobytes()) + enc.flush())
    json.dump({"title": name, "mp3": name + ".mp3", "cues": cues}, open(os.path.join(out_dir, "cues.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    with open(os.path.join(out_dir, "cues.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["time", "who", "text", "script_line", "act"])
        for c in cues: w.writerow([mmss(c["t"]), c["who"], c["text"], c["line"], c["act"]])
    acts, fast = {}, {}   # fast: spoken cues 10% quicker (Cody's estimated pace), holds unchanged
    for c in cues:
        acts[c["act"]] = acts.get(c["act"], 0) + c["dur"]
        fast[c["act"]] = fast.get(c["act"], 0) + c["dur"] / (1.1 if c["kind"] in ("narr", "god", "line") else 1)
    with open(os.path.join(out_dir, "cues.md"), "w", encoding="utf-8") as f:
        f.write(f"# Table read cue sheet: {name}\n\nAI guide track (Kokoro, CPU). Total **{mmss(t)}**; at a pace 10% faster on the spoken lines, about **{mmss(sum(fast.values()))}**.\n\n## Runtime by act\n\n| Act | AI read | 10% faster |\n|---|---|---|\n")
        for a_, d in acts.items(): f.write(f"| {a_} | {mmss(d)} | {mmss(fast[a_])} |\n")
        f.write("\n## Cues\n\n| Time | Who | Text | Script line |\n|---|---|---|---|\n")
        for c in cues:
            txt = c["text"] if c["kind"] in ("narr", "god", "line") else f"_{c['text'][:120]}_"
            f.write(f"| {mmss(c['t'])} | {c['who']} | {txt.replace('|', '/')} | {c['line']} |\n")
    spoken = {k: sum(c["dur"] for c in cues if c["kind"] == k) for k in ("narr", "god", "line")}
    tot = sum(spoken.values()) or 1
    split = (f"spoken time {mmss(tot)} (narration {spoken['narr']/tot:.0%}, God {spoken['god']/tot:.0%}, "
             f"characters {spoken['line']/tot:.0%}); estimated screen time {mmss(t)}")
    with open(os.path.join(out_dir, "cues.md"), "a", encoding="utf-8") as f:
        f.write(f"\nSpoken-time split: {split}.\n")
    print("SPLIT", split)
    print("TOTAL", mmss(t), "| 10% faster:", mmss(sum(fast.values())))
    [print(f"  {a_}: {mmss(d)} | {mmss(fast[a_])}") for a_, d in acts.items()]
    player(out_dir)

def player(out_dir):
    """Write <out_dir>/player.html: plays the MP3 with the current line and picture card in sync."""
    d = json.load(open(os.path.join(out_dir, "cues.json"), encoding="utf-8"))
    html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "player.html"), encoding="utf-8").read()
    html = html.replace("__TITLE__", d["title"]).replace("__MP3__", d["mp3"]).replace("__CUES__", json.dumps(d["cues"], ensure_ascii=False))
    open(os.path.join(out_dir, "player.html"), "w", encoding="utf-8").write(html)

def mmss(s):
    return f"{int(s // 60)}:{int(s % 60):02d}"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "--player":      # rebuild player.html only: tableread.py --player <out_dir>
        player(sys.argv[2])
    else:
        build(sys.argv[1], sys.argv[2])
