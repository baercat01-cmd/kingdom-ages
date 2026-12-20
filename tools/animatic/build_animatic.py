"""Ep 1 animatic: rough pictures cut to the guide voices, temp music, burnt-in shot numbers. CPU only.

  python tools/animatic/build_animatic.py [--plan] [--only FIRST LAST NAME]
  --plan: write the timeline only, no video.  --only 01-122 01-135 ep01-slice-v1: export just that run of shots
  (same timing, voices and music as in the full cut) as KingsData/animatic/NAME.mp4.
  --clean: voices only (no temp music) and no shot numbers, captions or notes on screen; cards stay.
  Used by tools/pitch/build_pitch.py, which lays real demo music under it.

Picture and sound sources (README of Q-009, seasons/season-1/ep01-pacing-notes-v1.md):
- Opening and hearing: the v6 rehearsal (approved spoken cold open, V6 blocking) played as recorded.
- Act 1 to What's Real: draft 7 table read. Shots are grouped behind the line that opens them; a group lasts
  the longer of its CSV durations and its spoken lines (the read's silent action time is dropped, the CSV's
  picture time is used instead). Pictures: lit light study > fresh CPU still > blocking preview; a shot with
  no camera shows its set's wide, dimmed, with its description; a shot with no set is a plain card.
- Temp music is synthesized here (MUSIC below; spotting in ep01-music-spotting-v1.md), ducked under speech,
  with an on-screen note naming what the real cue should be.
Writes KingsData/animatic/ep01-v1.mp4 (1280x720, 24 fps, H.264 + AAC) and ep01-v1-timeline.csv beside it.
"""
import csv, glob, json, os, re, sys, textwrap
import numpy as np, av
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
KD = "C:/Users/baerc/KingsData"
OUT = os.path.join(KD, "animatic")
V6 = os.path.join(REPO, "seasons/season-1/ep01-review-v6/rehearsal-v6")
READ = os.path.join(KD, "tableread/ep01")
W, H, FPS, SR = 1280, 720, 24, 24000
SPEECH = ("line", "narr", "god")

# ---------- pictures ----------
files = {}
for pat, rank in [(os.path.join(KD, "wt-ep01-sets/blender/previews/*.jpg"), 3), (os.path.join(REPO, "blender/previews/*.jpg"), 3),
                  (os.path.join(OUT, "stills/*.jpg"), 2), (os.path.join(REPO, "blender/previews/light/*.jpg"), 1),
                  (os.path.join(KD, "wt-ep01-sets/blender/previews/light/*.jpg"), 1)]:
    for f in sorted(glob.glob(pat)):
        files[f] = rank


def picture(cam):
    """Best image for a camera name: light study (lit) > fresh still > blocking preview."""
    if not cam:
        return None
    hits = [f for f in files if re.search(r"(^|_)" + re.escape(cam) + r"(_f0001)?$", os.path.splitext(os.path.basename(f))[0])
            and "_v6_" not in f and "light_eevee" not in f]
    return min(hits, key=lambda f: (files[f], f)) if hits else None


SET_WIDE = {"set/gibeah-kish-compound": "G6_wide_two_shot", "set/ramah-samuel-house": "R4_back_of_crowd",
            "set/ramah-samuel-house (town gate and street)": "R13_gate_up_street",
            "set/ramah-samuel-house (town gate) + terrain/benjamin": "R13b_gate_side_on",
            "terrain/benjamin": "terrain_benjamin_eye_gibeah_north", "terrain/benjamin (a road outside Ramah)": "terrain_benjamin_eye_gibeah_north",
            "atlas": "terrain_benjamin_air"}


def set_wide(set_id):
    for k, v in SET_WIDE.items():
        if set_id == k or (k.startswith("terrain/benjamin") and set_id.startswith("terrain/benjamin (ridge")):
            return picture("D1_163_ridge_road_first_light") if "ridge" in set_id else picture(v) or next((f for f in files if v in f), None)
    return None


def tint_for(tod, is_lit):
    t = tod.lower()
    if any(k in t for k in ("memory", "heard afterwards", "as he tells", "decades")):
        return "memory"
    if "illustration" in t:
        return "cold"
    if is_lit:
        return None
    if "night" in t:
        return "night"
    if "dusk" in t:
        return "dusk"
    if any(k in t for k in ("dawn", "first light", "05:")):
        return "dawn"
    return None


# ---------- text helpers ----------
def font(name, size):
    return ImageFont.truetype("C:/Windows/Fonts/" + name, size)


F_CAP, F_NOTE, F_CARD, F_DESC = font("arial.ttf", 17), font("ariali.ttf", 17), font("georgia.ttf", 34), font("georgia.ttf", 26)


def norm(s):
    return " ".join(re.sub(r"[^a-z0-9 ]", "", s.lower().replace("\u2019", "").replace("'", "")).split())


def short(beat, n=78):
    b = re.sub(r"\[(YT|UNCUT)\]\s*", "", beat).replace(" / ", " ").replace("//", "")
    return b if len(b) <= n else b[:n].rsplit(" ", 1)[0] + "…"


# ---------- audio ----------
def load_mp3(p):
    c = av.open(p)
    a = np.concatenate([f.to_ndarray().reshape(-1) for f in c.decode(audio=0)]).astype(np.float32)
    return a


# ---------- section A: v6 rehearsal ----------
cA = json.load(open(os.path.join(V6, "cues.json"), encoding="utf-8"))["cues"]
audA = load_mp3(os.path.join(V6, "ep01-v6-hearing.mp3"))
endA = len(audA) / SR


def ta(prefix):
    return next(c["t"] for c in cA if norm(c["text"]).startswith(norm(prefix)))


# Opening picture notes (">" lines in the reading copy are not cues): (first words of the paragraph it heads, image, caption, card)
ERA = "era"
OPEN = [("About three thousand", "V1_gate_whole_slope", "O1 First light on a well. A rope draws taut.", None),
        ("Now Samuel was an old", "01-006", "Beersheba. The farmer waiting with three men.", None),
        ("Long before there was", ERA, "Abraham at Beersheba", "Abraham's well at Beersheba.\nThe tamarisk he planted. Seven ewe lambs."),
        ("Abraham had a son", ERA, "Gerar", "At Gerar, the first heavy baskets of earth\nlifted from a blocked well."),
        ("Isaacs son was Jacob", ERA, "Jacob", "Jacob, who is given a new name: Israel."),
        ("One of his sons Joseph", ERA, "Egypt", "Egypt. Joseph, and the faces in the grain line\nbecoming familiar."),
        ("When at last Joseph", ERA, "Jacob goes south", "Jacob south through Beersheba.\nFather and son in Goshen."),
        ("Joseph died", ERA, "Generations pass", "The grain stores give way to the brick fields."),
        ("It took ten plagues", ERA, "The haste", "One household packing in haste.\nDough that has not risen."),
        ("Three days into the wilderness", ERA, "The wilderness", "The water vessel again.\nA drink lifted, tasted, refused."),
        ("Forty years they spent", ERA, "The Jordan", "A younger generation crosses the Jordan."),
        ("In the generations after Joshua", ERA, "The judges", "A dispute followed up the hill\nto Deborah under the palm."),
        ("Generations later Samuel", "01-006", "Samuel's circuit; back to the farmer at Beersheba.", None),
        ("On Joels name", "01-005", "Joel in deep red, Abijah in indigo, on the bench.", None)]


def hearing_cam(c):
    who, t = c["who"], c["text"].lower()
    if c["kind"] == "line":
        return {"FARMER": "01-007", "LANDOWNER": "01-009", "JOEL": "01-013", "ABIJAH": "01-017"}.get(who, "01-006")
    for keys, cam in [(("woman", "jar", "neighbor"), "01-019"), (("silver", "pouch", "sleeve", "servant’s", "servant's"), "01-011"),
                      (("old man", "witness"), "01-010"), (("abijah",), "01-016"), (("joel",), "01-013"),
                      (("landowner",), "01-009"), (("farmer",), "01-018")]:
        if any(k in t for k in keys):
            return cam
    return "01-005"


shots = []  # dicts: start, dur, img, tint, move, cap, desc, card, cards, sound
tHear = ta("BEERSHEBA")
starts = [(ta(p), img, cap, card) for p, img, cap, card in OPEN[:-1]] + [(next(c["t"] for c in cA if c["text"].startswith("On Joel")), *OPEN[-1][1:])]
for i, (t, img, cap, card) in enumerate(starts):
    end = starts[i + 1][0] if i + 1 < len(starts) else tHear
    shots.append(dict(id="O%d" % (i + 1), start=t, dur=end - t, img=None if img == ERA else picture(img), era=img == ERA,
                      tint=None, move="push", cap=cap, desc=card, card=None, sound=None))
segs = []  # the hearing opens on the wide (01-005) from its scene card
for c in cA:
    if tHear <= c["t"] < ta("And his sons walked"):
        if c["kind"] == "scene":
            continue
        cam = "01-005" if not segs else hearing_cam(c)
        if segs and segs[-1][1] == cam:
            continue
        segs.append((c["t"], cam, c["text"]))
tTitle = ta("And his sons walked")
for i, (t, cam, txt) in enumerate(segs):
    end = segs[i + 1][0] if i + 1 < len(segs) else tTitle
    t = tHear if i == 0 else t
    shots.append(dict(id=cam, start=t, dur=end - t, img=picture(cam), tint=None, move="static", cap="(v6 hearing) " + short(txt, 64),
                      desc=None, card=None, sound=None))
TITLE_PAD = 3.0
shots.append(dict(id="01-020", start=tTitle, dur=endA + TITLE_PAD - tTitle, img=None, tint=None, move="static", cap="Scripture card, then title",
                  desc=None, card=None, sound=None,
                  cards=[(0, 2.0, "\u201cAnd his sons walked not in his ways, but turned aside\nafter lucre, and took bribes, and perverted judgment.\u201d\n1 SAMUEL 8:3"),
                         (2.0, 9.0, "KINGS OF ISRAEL\nSeason 1 \u00b7 Give Us a King")]))
offB = endA + TITLE_PAD

# ---------- section B: draft 7 table read, speech-led groups ----------
cB = json.load(open(os.path.join(READ, "cues.json"), encoding="utf-8"))["cues"]
audB = load_mp3(os.path.join(READ, "ep01-script.mp3"))
i0 = next(i for i, c in enumerate(cB) if c["act"] == "ACT 1: TWO FIRES")
cn = [norm(c["text"]) for c in cB]
allrows = list(csv.DictReader(open(os.path.join(REPO, "seasons/season-1/ep01-shots.csv"), encoding="utf-8")))
k20 = next(i for i, r in enumerate(allrows) if r["shot_id"] == "01-020")  # Act 1 starts after the title row
rows = [r for r in allrows[k20 + 1:] if r["cut"] != "UNCUT"]


def keys(beat):
    b = re.sub(r"\[(YT|UNCUT)\]|\([^)]*\)", " ", beat)
    out = []
    for piece in re.split(r"\b[A-Z][A-Z' ]+:", b):
        for frag in re.split(r"[…/.?!;]", piece):
            w = norm(frag).split()
            if len(w) >= 3:
                out.append(" ".join(w[:4]))
    return out


p, anchors = i0, []
for r in rows:
    hit = None
    for k in keys(r["script_beat"]):
        for j in range(p, min(p + 30, len(cB))):
            if k in cn[j]:
                hit = j if hit is None else min(hit, j)
                break
    if hit is not None and hit >= p:
        anchors.append(hit)
        p = hit
    else:
        anchors.append(None)

pics = {r["shot_id"]: picture(r["blender_camera"]) for r in rows}


def scene_still(i):
    """A shot with no camera borrows the nearest still of its own scene and set (before it first), else its set's wide."""
    r = rows[i]
    for j in list(range(i - 1, -1, -1)) + list(range(i + 1, len(rows))):
        if rows[j]["scene"] == r["scene"] and rows[j]["set_id"] == r["set_id"] and pics[rows[j]["shot_id"]]:
            return pics[rows[j]["shot_id"]]
        if abs(j - i) > 25:
            continue
    return set_wide(r["set_id"])


groups = []  # [anchor, [rows]]
for r, a in zip(rows, anchors):
    if a is None or (groups and a <= groups[-1][0]):
        if groups:
            groups[-1][1].append(r)
        else:
            groups.append([i0, [r]])
    else:
        groups.append([a, [r]])
groups[0][0] = i0

t = offB
voice_place = []  # (time in output, sample slice of audB)
for gi, (a, grows) in enumerate(groups):
    nxt = groups[gi + 1][0] if gi + 1 < len(groups) else len(cB)
    cues = list(range(a, nxt))
    # a card heads the next scene: take the cards just before the next anchor away from this group
    if gi + 1 < len(groups):
        while cues and cB[cues[-1]]["kind"] in ("screen", "scene"):
            cues.pop()
    if gi > 0:
        pa, pn = groups[gi - 1][0], a
        j = pn - 1
        lead = []
        while j > pa and cB[j]["kind"] in ("screen", "scene"):
            lead.insert(0, j)
            j -= 1
        cues = lead + cues
    sp = [j for j in cues if cB[j]["kind"] in SPEECH]
    spl = sum(cB[j]["dur"] for j in sp) + 0.25 * max(0, len(sp) - 1)
    csv_sum = sum(float(r["duration_s"]) for r in grows)
    dur = max(csv_sum, spl + 0.8 if sp else 0)
    tt = t + 0.4
    for j in sp:
        s = int(cB[j]["t"] * SR)
        voice_place.append((tt, audB[s:s + int(cB[j]["dur"] * SR)]))
        tt += cB[j]["dur"] + 0.25
    cards = [cB[j]["text"] for j in cues if cB[j]["kind"] == "screen"]
    sounds = [cB[j]["text"] for j in cues if cB[j]["kind"] == "sound"]
    st = t
    for k, r in enumerate(grows):
        d = dur * float(r["duration_s"]) / csv_sum
        img = pics[r["shot_id"]]
        lit = bool(img and os.sep + "light" in img.replace("/", os.sep))
        desc = None
        if not img:
            img = scene_still(rows.index(r))
            lit = bool(img and os.sep + "light" in img.replace("/", os.sep))
            desc = short(r["script_beat"], 220)
        mv = r["camera_move"]
        move = "push" if "push" in mv or mv == "drift" else "pan" if mv in ("follow", "lateral track", "pan") else "tilt" if mv == "tilt" else "sway" if "handheld" in mv else "static"
        shots.append(dict(id=r["shot_id"], start=st, dur=d, img=img, tint=tint_for(r["time_of_day"] + " " + r["light"], lit), move=move,
                          cap=short(r["script_beat"]), desc=desc, dim=desc is not None, sound=", ".join(sounds) if k == 0 and sounds else None,
                          cards=[(0, 3.0, "\n".join(cards))] if k == 0 and cards else []))
        st += d
    t += dur
TOTAL = t + 1.0

# ---------- music (spotting: seasons/season-1/ep01-music-spotting-v1.md) ----------
MUSIC = [("A~Long before there was", "A~Generations later Samuel", "origins", "music: the generations; strings building, darker in Egypt"),
         ("A~KINGS OF ISRAEL", "A|end", "sting", "music: title; low drum and strings"),
         ("01-041", "01-053", "grief", "music: memory; grief, low strings"),
         ("01-065", "01-073", "warm", "music: home; warm plucked strings"),
         ("01-077", "01-081", "tension", "music: Mizpah; dread building"),
         ("01-083", "01-085", "awe", "music: release; open and wide"),
         ("B~I took three men", "01-108", "fathers", "music: fathers and sons; one low cello line"),
         ("B~We will be home by tomorrow", "01-121", "journey", "music: setting out; warm, forward"),
         ("01-136", "01-142", "journey", "music: the road; light plucked figure"),
         ("01-143", "01-146", "lamp", "music: the lamp; one held note"),
         ("01-162", "01-162", "lonely", "music: under the stars; a lone reed"),
         ("01-163", "01-167", "hitherto", "music: the Ebenezer theme, alone"),
         ("B~He will take your sons", "B~And you you will be his servants", "cold", "music: the ways of the king; cold, slow pulse"),
         ("01-204", "01-211", "lonely", "music: the empty cloth; a lone reed"),
         ("01-213", "01-220", "golden", "music: golden hour; warm but unresolved"),
         ("B~Well said", "01-246", "journey", "music: uphill; rising, a little hope"),
         ("01-252", "01-258", "calm", "music: What's Real; calm pad")]


def shot_by_id(i):
    return next(s for s in shots if s["id"] == i)


def resolve(ref, end):
    if ref.startswith("A~"):
        return ta(ref[2:])
    if ref == "A|end":
        return offB
    if ref.startswith("B~"):
        k = norm(ref[2:])
        j = next(j for j in range(i0, len(cB)) if k in cn[j] and j in voice_time)
        return voice_time[j] + (cB[j]["dur"] + 0.6 if end else 0)
    s = shot_by_id(ref)
    return s["start"] + (s["dur"] if end else 0)


# cue index -> its output time, in the same order voice_place was built
voice_time = {}
_vt = iter(voice_place)
for gi, (a, grows) in enumerate(groups):
    nxt = groups[gi + 1][0] if gi + 1 < len(groups) else len(cB)
    for j in range(a, nxt):
        if cB[j]["kind"] in SPEECH:
            voice_time[j] = next(_vt)[0]

notes = []
for a_, b_, mood, note in MUSIC:
    t0, t1 = resolve(a_, False), resolve(b_, True)
    notes.append((t0, t1, mood, note))


def synth(mood, n, rng):
    tt = np.arange(n) / SR
    out = np.zeros(n, np.float32)

    def tone(f, amp=1.0, harm=6, vib=0.0):
        ph = 2 * np.pi * f * tt + (vib * np.sin(2 * np.pi * 5 * tt) if vib else 0)
        return amp * sum(np.sin(h * ph) / h ** 1.6 for h in range(1, harm + 1))

    def pluck(f, at, dec=1.2):
        s = int(at * SR)
        if s >= n:
            return
        m = min(n - s, int(dec * 3 * SR))
        x = np.arange(m) / SR
        out[s:s + m] += 0.5 * np.exp(-x / dec * 3) * sum(np.sin(2 * np.pi * h * f * x) / h ** 2 for h in range(1, 5))

    swell = 0.6 + 0.4 * np.sin(2 * np.pi * tt / 11)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    if mood in ("origins", "grief", "awe", "hitherto", "golden", "calm", "fathers", "cold", "tension"):
        chord = {"origins": [38, 45, 50, 53, 57], "grief": [33, 40, 45, 48, 52], "awe": [45, 52, 57, 64, 69], "hitherto": [45, 52, 57, 64],
                 "golden": [43, 50, 55, 59], "calm": [41, 48, 53, 57, 60], "fathers": [38, 53], "cold": [36, 43, 44], "tension": [28, 29, 40]}[mood]
        for m in chord:
            out += tone(hz(m), 1 / len(chord), vib=0.002 if mood == "fathers" else 0)
        out *= swell
        if mood == "origins":  # darker in the middle (Egypt), opens at the end
            out *= 0.7 + 0.3 * np.cos(np.pi * tt / tt[-1]) ** 2
        if mood in ("tension", "cold"):
            per = 1.0 if mood == "tension" else 2.0
            beat = np.exp(-((tt % per) / 0.12)) * np.sin(2 * np.pi * 55 * tt)
            out = 0.6 * out + 0.6 * beat
    elif mood in ("warm", "journey"):
        scale = [50, 54, 57, 62, 64, 66, 69] if mood == "warm" else [50, 52, 57, 59, 62, 64]
        out += 0.25 * tone(hz(38), 1.0)
        step = 0.75 if mood == "warm" else 0.5
        for i, at in enumerate(np.arange(0.2, n / SR, step)):
            if mood == "journey" and rng.random() < 0.25:
                continue
            pluck(hz(scale[(i * 2 + (i // 4)) % len(scale)]), at)
    elif mood == "lamp":
        out += tone(hz(69), 0.6, harm=2) + tone(hz(76), 0.25, harm=2)
    elif mood == "lonely":
        seq = [52, 55, 50, 52]
        for i in range(n // (4 * SR) + 1):
            s, e = i * 4 * SR, min(n, (i + 1) * 4 * SR)
            x = tt[s:e]
            env = np.minimum(1, np.minimum((x - x[0]) / 0.8, (x[-1] - x + 1e-3) / 0.8))
            out[s:e] += env * tone(hz(seq[i % 4]), 1.0, harm=5)[s:e]
    elif mood == "sting":
        x = tt
        out += 1.2 * np.exp(-x / 0.6) * np.sin(2 * np.pi * (60 * np.exp(-x)) * x * 3)
        for m in [38, 45, 50, 53]:
            out += 0.25 * tone(hz(m)) * np.minimum(1, x / 1.5)
    out /= max(1e-6, np.abs(out).max())
    fade = int(min(2.5, n / SR / 4) * SR)
    out[:fade] *= np.linspace(0, 1, fade)
    out[-fade:] *= np.linspace(1, 0, fade)
    return out


def write_timeline():
    with open(os.path.join(OUT, "ep01-v1-timeline.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["shot", "start", "dur", "picture", "move", "caption"])
        for s in shots:
            w.writerow([s["id"], "%d:%05.2f" % divmod(s["start"], 60), "%.2f" % s["dur"], os.path.basename(s["img"] or "card"), s["move"], s["cap"]])
        for t0, t1, mood, note in notes:
            w.writerow(["MUSIC", "%d:%05.2f" % divmod(t0, 60), "%.2f" % (t1 - t0), mood, "", note])


os.makedirs(OUT, exist_ok=True)
write_timeline()
print("total %d:%05.2f, %d shots, %d groups" % (*divmod(TOTAL, 60), len(shots), len(groups)))
if "--plan" in sys.argv:
    sys.exit()

# ---------- mix ----------
N = int(TOTAL * SR)
voice = np.zeros(N, np.float32)
voice[:len(audA)] += audA
for tt, seg in voice_place:
    s = int(tt * SR)
    voice[s:s + len(seg)] += seg[:N - s]
def smooth(x, k):  # moving average via a running sum (np.convolve is far too slow at this length)
    c = np.concatenate([[0], np.cumsum(x, dtype=np.float64)])
    i = np.clip(np.arange(len(x)) + k // 2, 0, len(x)), np.clip(np.arange(len(x)) - k // 2, 0, len(x))
    return ((c[i[0]] - c[i[1]]) / k).astype(np.float32)


env = smooth(np.abs(voice), SR // 5)
duck = smooth(np.where(env > 0.01, 0.4, 1.0), SR // 2)
music = np.zeros(N, np.float32)
rng = np.random.default_rng(1)
for t0, t1, mood, note in notes:
    s, e = int(t0 * SR), min(N, int(t1 * SR))
    if e > s:
        music[s:e] += synth(mood, e - s, rng)
CLEAN = "--clean" in sys.argv
mix = voice / max(1e-6, np.abs(voice).max()) * 0.9 + (0 if CLEAN else music * duck * 0.16)
mix = np.clip(mix, -1, 1)

# ---------- pictures per shot ----------
TINT = {"night": (0.38, 0.45, 0.65), "dusk": (0.85, 0.65, 0.5), "dawn": (0.72, 0.76, 0.9), "cold": (0.85, 0.92, 1.05)}


def base_image(s):
    if s.get("era"):
        g = np.linspace(0, 1, H)[:, None, None]
        arr = (np.array([70, 52, 34]) * (1 - g) + np.array([30, 22, 16]) * g).repeat(W, 1).astype(np.uint8)
        return Image.fromarray(arr)
    if not s["img"]:
        return Image.new("RGB", (W, H), (18, 18, 20))
    im = Image.open(s["img"]).convert("RGB")
    sw, sh = im.size
    sc = max(W / sw, H / sh) * (1.1 if s["move"] != "static" else 1.0)
    im = im.resize((int(sw * sc + 0.5), int(sh * sc + 0.5)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    tn = s.get("tint")
    if tn == "memory":
        g = a.mean(2, keepdims=True)
        a = (0.7 * a + 0.3 * g) * np.array([1.06, 0.96, 0.8])
    elif tn in TINT:
        a = a * np.array(TINT[tn])
    if s.get("dim"):
        a = a * 0.42
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    if s.get("dim"):
        im = im.filter(ImageFilter.GaussianBlur(3))
    return im


def text_box(d, xy, txt, f, anchor="la", pad=6, fill=(235, 235, 230)):
    bb = d.multiline_textbbox(xy, txt, font=f, anchor=anchor, align="center" if anchor[0] == "m" else "left", spacing=6)
    d.rectangle((bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad), fill=(0, 0, 0, 150))
    d.multiline_text(xy, txt, font=f, anchor=anchor, fill=fill, align="center" if anchor[0] == "m" else "left", spacing=6)


def overlay(s, cardtxt, notetxt):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(o)
    if not CLEAN:
        text_box(d, (18, H - 20), "%s  %s" % (s["id"], s["cap"]), F_CAP, "ld")
    if s.get("sound") and not CLEAN:
        text_box(d, (18, 18), "sound: " + short(s["sound"], 60), F_NOTE)
    if notetxt and not CLEAN:
        text_box(d, (W - 18, 18), notetxt, F_NOTE, "ra", fill=(240, 215, 160))
    if s.get("desc"):
        text_box(d, (W // 2, H // 2 - 20), "\n".join(textwrap.wrap(s["desc"], 52)[:6]) if "\n" not in s["desc"] else s["desc"],
                 F_DESC, "mm", pad=14)
    if cardtxt:
        text_box(d, (W // 2, H - 120), cardtxt, F_CARD, "mm", pad=12, fill=(250, 245, 230))
    return o


def frame_at(img, s, u, ov):
    iw, ih = img.size
    if s["move"] == "push":
        z = 1 + 0.08 * u
        cw, ch = iw / z, ih / z
        x0, y0 = (iw - cw) / 2, (ih - ch) / 2
    elif s["move"] in ("pan", "tilt", "sway"):
        cw, ch = W, H
        if s["move"] == "pan":
            x0, y0 = (iw - W) * u, (ih - H) / 2
        elif s["move"] == "tilt":
            x0, y0 = (iw - W) / 2, (ih - H) * (1 - u)
        else:
            x0 = (iw - W) / 2 + 6 * np.sin(u * 9)
            y0 = (ih - H) / 2 + 4 * np.sin(u * 7 + 1)
    else:
        cw, ch, x0, y0 = iw, ih, 0, 0
    fr = img.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BILINEAR) if (cw, ch, x0, y0) != (iw, ih, 0, 0) or img.size != (W, H) else img.copy()
    fr.paste(ov, (0, 0), ov)
    return fr


NAME, T0 = "ep01-v1", 0.0
if "--only" in sys.argv:
    k = sys.argv.index("--only")
    first, last, NAME = sys.argv[k + 1:k + 4]
    T0 = shot_by_id(first)["start"]
    TOTAL = shot_by_id(last)["start"] + shot_by_id(last)["dur"]
    mix = mix[int(T0 * SR):int(TOTAL * SR)]
cont = av.open(os.path.join(OUT, NAME + ".mp4"), "w")
vs = cont.add_stream("libx264", rate=FPS)
vs.width, vs.height, vs.pix_fmt = W, H, "yuv420p"
vs.options = {"crf": "23", "preset": "veryfast"}
as_ = cont.add_stream("aac", rate=48000)
as_.layout = "stereo"

nF = int((TOTAL - T0) * FPS)
si = 0
cache = {}
for fi in range(nF):
    t = T0 + fi / FPS
    while si + 1 < len(shots) and shots[si + 1]["start"] <= t:
        si += 1
    s = shots[si]
    u = min(1, max(0, (t - s["start"]) / max(s["dur"], 0.01)))
    card = next((c for a, b, c in s.get("cards", []) if a <= t - s["start"] < b), None)
    note = next((nt for t0, t1, m, nt in notes if t0 <= t < t1), None)
    if si not in cache:
        cache.clear()
        cache[si] = (base_image(s), {})
    img, ovs = cache[si]
    if (card, note) not in ovs:
        ovs[(card, note)] = overlay(s, card, note)
    fr = av.VideoFrame.from_image(frame_at(img, s, u, ovs[(card, note)]))
    for pk in vs.encode(fr):
        cont.mux(pk)
    if fi % (FPS * 60) == 0:
        print("minute", fi // (FPS * 60), flush=True)
for pk in vs.encode():
    cont.mux(pk)

up = np.interp(np.arange(len(mix) * 2) / 2, np.arange(len(mix)), mix).astype(np.float32)
st = np.stack([up, up])
for i in range(0, st.shape[1], 1024):
    af = av.AudioFrame.from_ndarray(np.ascontiguousarray(st[:, i:i + 1024]), format="fltp", layout="stereo")
    af.sample_rate = 48000
    for pk in as_.encode(af):
        cont.mux(pk)
for pk in as_.encode():
    cont.mux(pk)
cont.close()
print("wrote", os.path.join(OUT, NAME + ".mp4"))
