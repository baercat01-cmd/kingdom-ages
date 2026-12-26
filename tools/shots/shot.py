"""Shot maker: approved still + shot file -> paid clips -> checks -> one clip for Cody.

  python tools/shots/shot.py plan   P03-abraham-walk      the prompt and the cost; sends nothing, spends nothing
  python tools/shots/shot.py make   P03-abraham-walk ...  make the takes of one or more shots (spends money, up to the cap), then check and judge them
  python tools/shots/shot.py check  clip.mp4 ...          the measured checks on any clip (free)
  python tools/shots/shot.py status                       money used, money left, every take
  python tools/shots/shot.py selftest                     the money and prompt rules, offline (free)

Shot files: seasons/season-1/shots/<id>.toml. To redo a shot, fix its file and raise `version` (3 is the most).
Output: KingsData/shots/<id>/v<version>/t<take>.mp4; the winner is copied to KingsData/shots/for-cody/.
Model: Muse Video 2 on fal (https://fal.ai/models/meta/muse-video-2/image-to-video/llms.txt); the still is the exact first frame.
The key is read from FAL_KEY, never printed or saved. One take at a time: raise `takes` only when the last one failed.

THE CAP: KingsData/shots/budget.json. Only Cody raises it. Every take is written to ledger.jsonl BEFORE it is sent, and a
take that failed or got lost still counts as spent, so the total here can only be too high, never too low.
"""
import base64, hashlib, io, json, os, shutil, subprocess, sys, time, tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SHOTS = REPO / "seasons/season-1/shots"
OUT = Path(os.environ.get("KINGS_SHOTS", "C:/Users/baerc/KingsData/shots"))
SETS = Path("C:/Users/baerc/KingsData/sets")      # renders of the built sets, one folder a place
API = "https://queue.fal.run/"
MODEL = "meta/muse-video-2/image-to-video"
# The most it has ever cost. `make` asks fal for today's price first (0.04 until 2027-01-01, midnight Pacific: https://fal.ai/muse-video-2).
USD_PER_S = 0.08
MAX_VERSION = 3           # the first try and two redos; after that the shot needs a new idea, not more money


# ---------- the shot file ----------
def load(shot_id):
    s = tomllib.loads((SHOTS / f"{shot_id}.toml").read_text(encoding="utf-8"))
    assert s["id"] == shot_id, "id must match the file name"
    assert type(s["seconds"]) is int and 4 <= s["seconds"] <= 30, "seconds must be a whole number from 4 to 30"
    assert 1 <= s["version"] <= MAX_VERSION, f"version {s['version']}: more than two redos. Rethink the shot instead."
    assert 1 <= s["takes"] <= 4, "takes must be 1 to 4"
    assert len(s["references"]) == 1 and (REPO / s["references"][0]["file"]).is_file(), "needs one opening picture that exists"
    assert len(s["checks"]) == 6 and all(s["checks"].values()), "all six pre-generation checks must be answered"
    assert all(s.get("story", {}).get(k) for k in ("line", "before", "shows", "after")), "say where this shot sits in the story: [story] line, before, shows, after"
    assert abs(s["beats"][-1]["to"] - s["seconds"]) < .01 and s["beats"][0]["from"] == 0, "beats must fill the clip"
    return s


def prompt(s):
    c = s["camera"]
    beats = "\n".join(f"{b['from']:g}-{b['to']:g} s: {b['action']}" for b in s["beats"])
    return (f"{s['seconds']}-second continuous shot, one take, no cuts. It starts exactly on the given picture. {s.get('constant', 'Its people, animals, clothes, land and light stay the same.')}\n"
            f"Camera: {c['lens_mm']} mm lens, {c['height_m']:g} m above the ground. {c['move']}\n"
            f"{beats}\nMovement: {s['physics']}\nLook: {s['look']}\nSound: {s['sound']}")


def set_view(s):
    """The render of the built set from this shot's camera (E01-93): [still] set = "talk" -> KingsData/sets/<place>/talk.png."""
    sets = tomllib.loads((REPO / "seasons/season-1/opening-sheet.toml").read_text(encoding="utf-8")).get("sets", {})
    return [SETS / sets[u]["folder"] / f"{s['still']['set']}.png" for u in s.get("uses", []) if u in sets and s.get("still", {}).get("set")]


def stamp(pic, frames):
    """One picture judged against these place frames: change either and it has to pass again."""
    return hashlib.sha256(b"".join(Path(f).read_bytes() for f in [pic, *(REPO / f for f in frames)])).hexdigest()


def same_place(s):
    """No money for a picture that hasn't passed against the finished frame of its place (Cody, E01-92: "make sure that doesnt happen again")."""
    sheet = tomllib.loads((REPO / "seasons/season-1/opening-sheet.toml").read_text(encoding="utf-8"))
    here, locked, pic = [u for u in s.get("uses", []) if u in sheet["places"]], sheet.get("place_pictures", {}), s["references"][0]["file"]
    if not here:
        sys.exit(f"{s['id']}: say which place this is in `uses` (opening-sheet.toml, [places]). Nothing was spent.")
    for u in here:
        if u not in locked:
            sys.exit(f"{s['id']}: {u} has no finished frame yet. Put its best picture in opening-sheet.toml, [place_pictures], first. Nothing was spent.")
        shared = [f.stem for f in SHOTS.glob("*.toml") if u in tomllib.loads(f.read_text(encoding="utf-8")).get("uses", [])]
        if u not in sheet.get("sets", {}) and len(shared) > 1:
            sys.exit(f"{s['id']}: {len(shared)} shots happen at {u}, so it needs one built set first (E01-93). Build it in blender/sets/ and name it in opening-sheet.toml, [sets]. Nothing was spent.")
    if any(u in sheet.get("sets", {}) for u in here) and pic not in [locked[u] for u in here] and not all(f.is_file() for f in set_view(s) or [Path("-")]):
        sys.exit(f"{s['id']}: its picture must start from the built set. Name the set camera in the shot file ([still] set = ...) and render it. Nothing was spent.")
    done = OUT / "stills/passed.txt"
    if pic not in [locked[u] for u in here] and stamp(REPO / pic, [locked[u] for u in here] + set_view(s)) not in (done.read_text() if done.exists() else ""):
        sys.exit(f"{s['id']}: its picture hasn't passed against the finished frame of {', '.join(here)}. Run: still.py check {s['id']}. Nothing was spent.")


# ---------- the money ----------
def ledger():
    f = OUT / "ledger.jsonl"
    return [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines() if x.strip()] if f.exists() else []


def cents(seconds):
    return round(seconds * USD_PER_S * 100)


def spent():
    return sum(e["cents"] for e in ledger() if e["event"] == "reserve")


def cap():
    return round(json.loads((OUT / "budget.json").read_text(encoding="utf-8"))["cap_usd"] * 100)


def write(**entry):
    with open(OUT / "ledger.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": time.strftime("%Y-%m-%d %H:%M:%S"), **entry}) + "\n")
        f.flush()
        os.fsync(f.fileno())


def reserve(s, take):
    """Take the money for one take out of the cap, or stop."""
    cost = cents(s["seconds"])
    if spent() + cost > cap():
        sys.exit(f"STOPPED AT THE CAP: ${spent()/100:.2f} of ${cap()/100:.2f} used, this take needs ${cost/100:.2f}. Only Cody raises the cap.")
    write(event="reserve", shot=s["id"], version=s["version"], take=take, cents=cost)


def sent_takes(s):
    """Takes not to send again. A take fal turned away (4xx: no job was made) may be sent again, but it is reserved, and counted, again."""
    last = {e["take"]: e for e in ledger() if e.get("shot") == s["id"] and e.get("version") == s["version"]}
    return {t for t, e in last.items() if not (e["event"] == "refused" and 400 <= e["status"] < 500)}


class Lock:
    """One maker at a time, so two can't both spend the last dollar."""
    def __enter__(self):
        self.f = open(OUT / "maker.lock", "a+")
        try:
            import msvcrt
            self.f.seek(0)
            msvcrt.locking(self.f.fileno(), msvcrt.LK_NBLCK, 1)   # Windows frees it if this process dies
        except OSError:
            sys.exit("Another shot maker is running.")

    def __exit__(self, *a):
        self.f.close()


# ---------- the model ----------
def key():
    k = os.environ.get("FAL_KEY")
    if not k:   # saved with SetEnvironmentVariable after this program's parent started
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as h:
                k = winreg.QueryValueEx(h, "FAL_KEY")[0]
        except FileNotFoundError:
            pass
    if not k:
        sys.exit("NO KEY: FAL_KEY is not saved on this laptop yet. Nothing was sent or spent.")
    return k.strip()


def call(method, url, **kw):
    import requests
    assert url.startswith(API), "the key only ever goes to fal's queue"
    # No-Retry: fal would otherwise run a failed job again by itself.
    return requests.request(method, url, headers={"Authorization": f"Key {key()}", "X-Fal-No-Retry": "1"}, timeout=300, allow_redirects=False, **kw)


def todays_price():
    """fal's own price for this account, or the full price if it can't be read."""
    import requests
    try:
        r = requests.get("https://api.fal.ai/v1/models/pricing", params={"endpoint_id": MODEL}, headers={"Authorization": f"Key {key()}"},
                         timeout=30, allow_redirects=False)
        p = r.json()["prices"][0]
        assert (p["endpoint_id"], p["unit"], p["currency"]) == (MODEL, "seconds", "USD") and p["unit_price"] > 0
        return p["unit_price"]
    except Exception:
        return USD_PER_S


def fetch(url):
    """The finished clip, from fal's file server. The key is not sent there."""
    import requests
    assert url.startswith("https://"), url
    r = requests.get(url, timeout=300)
    r.raise_for_status()
    return r.content


def data_url(path):
    """1280x720 JPEG: the model's own output size, so nothing is lost and the upload is small."""
    from PIL import Image, ImageOps
    im = ImageOps.fit(Image.open(path).convert("RGB"), (1280, 720), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, "JPEG", quality=95)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def submit(s, take):
    body = {"prompt": prompt(s), "duration": s["seconds"], "aspect_ratio": "16:9", "resolution": "720p",
            "image_url": data_url(REPO / s["references"][0]["file"])}
    tag = dict(shot=s["id"], version=s["version"], take=take)
    reserve(s, take)
    # One POST per reservation and no automatic retry: a request that timed out may still have been charged.
    r = call("POST", API + MODEL, json=body)
    if not r.ok:
        write(event="refused", **tag, status=r.status_code, message=r.text[:500])
        sys.exit(f"fal refused take {take} ({r.status_code}): {r.text[:500]}")
    j = r.json()
    write(event="job", **tag, video=j["request_id"], status_url=j["status_url"], response_url=j["response_url"])
    print(f"take {take}: sent", flush=True)


def collect(s, folder):
    """Wait for every sent take and download it. Safe to run again after a crash."""
    mine = [e for e in ledger() if e.get("shot") == s["id"] and e.get("version") == s["version"]]
    over = {e["take"] for e in mine if e["event"] == "failed"}
    todo = {e["take"]: e for e in mine if e["event"] == "job" and "status_url" in e and e["take"] not in over and not (folder / f"t{e['take']}.mp4").exists()}
    end = time.time() + 45 * 60
    busy = (429, 500, 502, 503, 504)
    while todo and time.time() < end:
        for take, job in list(todo.items()):
            r = call("GET", job["status_url"])
            if r.status_code in busy:
                continue
            r.raise_for_status()
            v = r.json()
            if v["status"] != "COMPLETED":
                continue
            err = v.get("error")
            if not err:
                r = call("GET", job["response_url"])
                if r.ok:
                    part = folder / f"t{take}.part"
                    part.write_bytes(fetch(r.json()["video"]["url"]))
                    part.replace(folder / f"t{take}.mp4")
                    print(f"take {take}: downloaded", flush=True)
                    del todo[take]
                    continue
                if r.status_code in (401, 429):   # our side, not the clip's: ask again later
                    continue
                err = f"{r.status_code} {r.text[:500]}"
            write(event="failed", shot=s["id"], version=s["version"], take=take, message=str(err)[:500])
            print(f"take {take}: failed, {err}", flush=True)
            del todo[take]
        if todo:
            time.sleep(10)
    if todo:
        sys.exit(f"Still rendering after 45 minutes: takes {sorted(todo)}. Run the same command again; it won't pay twice.")


# ---------- the measured checks (Cody's bar, E01-75) ----------
def measure(path):
    import av, cv2
    import numpy as np
    with av.open(str(path)) as v:
        st = v.streams.video[0]
        fps, size = float(st.average_rate), (st.codec_context.width, st.codec_context.height)
        grey = [f.to_ndarray(format="gray") for f in v.decode(video=0)]
    small = [cv2.resize(g, (640, 360), interpolation=cv2.INTER_AREA) for g in grey]
    # Grain: flicker from frame to frame in the calmest tenth of the picture.
    noise = []
    for i in range(1, len(grey) - 1, max(1, len(grey) // 10)):
        a, b, c = (cv2.resize(g, (1280, 720), interpolation=cv2.INTER_AREA).astype("float32") for g in grey[i - 1:i + 2])
        noise.append(np.percentile((np.abs(2 * b - a - c) / 2.45).reshape(45, 16, 80, 16).mean((1, 3)), 10))
    # Camera: how the background moves between frames (robust fit, so walkers don't count), summed over the clip.
    path_px, steps, cuts, repeats = np.zeros(2), [], [], 0
    zoom = 1.0
    for i in range(1, len(small)):
        a, b = small[i - 1], small[i]
        d = cv2.absdiff(a, b).mean()
        repeats += d < .1
        pts = cv2.goodFeaturesToTrack(a, 300, .01, 8)
        m = None
        if pts is not None:
            nxt, ok, _ = cv2.calcOpticalFlowPyrLK(a, b, pts, None)
            ok = ok.ravel() == 1
            if ok.sum() >= 12:
                m, _ = cv2.estimateAffinePartial2D(pts[ok], nxt[ok], ransacReprojThreshold=1)
        if m is None or d > 40:
            cuts.append(i)
            continue
        centre = m[:, :2] @ np.array([320, 180]) + m[:, 2] - np.array([320, 180])
        steps.append(centre)
        path_px += centre
        zoom *= float(np.hypot(m[0, 0], m[1, 0]))
    steps = np.array(steps) if steps else np.zeros((1, 2))
    travel = float(np.abs(np.cumsum(steps, 0)).max()) / 640 * 100
    jerk = float(np.percentile(np.hypot(*np.diff(steps, axis=0).T), 95)) if len(steps) > 2 else 0.0
    r = dict(size=f"{size[0]}x{size[1]}", fps=round(fps, 2), seconds=round(len(grey) / fps, 2), grain=round(float(np.median(noise)), 2),
             camera_travel_pct=round(travel, 1), zoom_pct=round(abs(zoom - 1) * 100, 1), jerk_px=round(jerk, 2),
             repeated_frames=int(repeats), possible_cuts=cuts)
    bad, look = [], []      # bad: the clip is out. look: a human-like eye should decide, so tell the judge.
    if min(size) < 720: bad.append(f"too small ({r['size']}, needs 720p)")
    if fps < 23.9: bad.append(f"not smooth ({r['fps']} fps, needs 24)")
    if repeats > len(grey) * .02: bad.append(f"stutters ({repeats} repeated frames)")
    if r["grain"] > GRAIN[0]: (bad if r["grain"] > GRAIN[1] else look).append(f"grain or flicker ({r['grain']}; clean clips are under {GRAIN[0]})")
    if travel < 4 and r["zoom_pct"] < 4: bad.append("the camera barely moves")
    if jerk > JERK[0]: (bad if jerk > JERK[1] else look).append(f"uneven camera movement ({r['jerk_px']}; smooth clips are under {JERK[0]})")
    if cuts: look.append(f"possible cut near {cuts[0] / fps:.1f} s")
    return r, bad, look


# (look closer, out). ponytail: set on 2026-12-25 from the two clips Cody rejected (grain 0.59, jerk 11.2 on Abraham), clean
# test pans (0.10-0.14, 0.01) and the same pans with grain or shake added. Retune once there are clips Cody has kept.
GRAIN, JERK = (1.0, 2.0), (4, 8)     # grain raised 2026-12-25: rough rock and gravel in clean clips reads up to 1.1


def verdict(bad, look):
    return "FAIL: " + "; ".join(bad) if bad else "ok" + (f" (look closer: {'; '.join(look)})" if look else "")


# ---------- the judge ----------
def frames(path, folder):
    """Eleven full-size frames for the judge: three from the first second, where clips glitch, then eight evenly spread."""
    import av
    folder.mkdir(parents=True, exist_ok=True)
    with av.open(str(path)) as v:
        all_f = [f.to_image() for f in v.decode(video=0)]
    files = []
    for n, i in enumerate(sorted({4, 12, 24} | {round(k * (len(all_f) - 1) / 7) for k in range(8)})):
        files.append(folder / f"{path.stem}-{n + 1}.jpg")
        all_f[i].save(files[-1], quality=92)
    return files


def judge(s, takes, folder, notes):
    """Codex looks at the frames and picks. Costs plan usage, no money."""
    pics, listing = [], []
    for t in takes:
        fs = frames(t, folder / "frames")
        listing.append(f"{t.stem}: pictures {len(pics) + 2} to {len(pics) + 1 + len(fs)}" + (f". Look closely, measured: {'; '.join(notes[t.stem])}" if notes[t.stem] else ""))
        pics += fs
    schema = folder / "verdict.schema.json"
    schema.write_text(json.dumps({"type": "object", "additionalProperties": False, "required": ["takes", "best"], "properties": {
        "takes": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["take", "verdict", "problems"], "properties": {
            "take": {"type": "string"}, "verdict": {"type": "string", "enum": ["PASS", "FIX"]}, "problems": {"type": "string"}}}},
        "best": {"type": "string", "description": "the best PASS take, or none"}}}), encoding="utf-8")
    text = (f"You judge finished film clips for an Iron Age Bible drama. Only look at the attached pictures; change no files.\n"
            f"Picture 1 is the still Cody approved. Then, for each take, its frames in time order, closest together at the start:\n" + "\n".join(listing) +
            f"\n\nWhat was asked for:\n{prompt(s)}\n\nThe six checks:\n" + "\n".join(f"- {k}: {v}" for k, v in s["checks"].items()) +
            f"\n\nIts place in the story:\n" + "\n".join(f"- {k}: {v}" for k, v in s["story"].items()) +
            f"\n\nMust never happen: {s['never']}\n\nFor each take say PASS or FIX. FIX only for what an ordinary viewer would notice or be confused by: a person, animal or hand is malformed, merges, "
            f"appears or vanishes; feet slide; faces or clothes change between frames; anything modern shows; the place, light or people "
            f"no longer match picture 1; it would look fake to an ordinary viewer; or someone new to the story, hearing that line over it, would not understand what they are seeing. An action or camera move that differs from what was asked is "
            f"a note, not a FIX, if the clip still tells its part of the story. Be strict but fair. Name problems with the picture "
            f"number. best = the strongest PASS take, or none.")
    ans = folder / "verdict.json"
    ans.unlink(missing_ok=True)
    cmd = [shutil.which("codex"), "exec", "-m", "gpt-6.2-sol", "-s", "read-only", "--skip-git-repo-check", "-C", str(folder),
           "--output-schema", str(schema), "-o", str(ans)]
    for p in [REPO / s["references"][0]["file"], *pics]:
        cmd += ["-i", str(p)]
    r = subprocess.run(cmd + ["-"], input=text, text=True, encoding="utf-8", capture_output=True, timeout=1500)
    if r.returncode or not ans.exists():
        sys.exit(f"The judge didn't answer (exit {r.returncode}). The clips are safe in {folder}; run make again to judge them.\n{r.stderr[-800:]}")
    return json.loads(ans.read_text(encoding="utf-8"))


# ---------- commands ----------
def make(ids):
    global USD_PER_S
    from concurrent.futures import ThreadPoolExecutor
    shots = [load(i) for i in ids]
    for s in shots:
        same_place(s)
    key()
    USD_PER_S = todays_price()
    print(f"fal's price today: ${USD_PER_S} a second", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    with Lock():
        for s in shots:     # send everything first; fal works on them side by side
            folder = OUT / s["id"] / f"v{s['version']}"
            folder.mkdir(parents=True, exist_ok=True)
            said = folder / "prompt.txt"
            if said.exists() and said.read_text(encoding="utf-8") != prompt(s):
                sys.exit(f"{s['id']}: the shot file changed after this version was sent. Raise `version` to make new takes.")
            said.write_text(prompt(s), encoding="utf-8")
            have = sent_takes(s)
            for take in range(1, s["takes"] + 1):
                if take not in have:
                    print(s["id"], end=" ")
                    submit(s, take)
        for s in shots:
            collect(s, OUT / s["id"] / f"v{s['version']}")
        with ThreadPoolExecutor(4) as ex:
            for report in ex.map(finish, shots):
                print(report, flush=True)
    print(f"Money used so far: ${spent()/100:.2f} of ${cap()/100:.2f}")


def finish(s):
    """Measure and judge a shot's takes; the best goes to for-cody."""
    folder = OUT / s["id"] / f"v{s['version']}"
    good, notes, report = [], {}, [f"# {s['id']} v{s['version']}", ""]
    for t in sorted(folder.glob("t?.mp4")):
        r, bad, notes[t.stem] = measure(t)
        report.append(f"- {t.stem} measured: {verdict(bad, notes[t.stem])} {r}")
        if not bad:
            good.append(t)
    best = "none"
    if good:
        try:
            v = judge(s, good, folder, notes)
        except SystemExit as e:     # one silent judge must not lose the other shots' reports
            v = {"takes": [{"take": "judge", "verdict": "none", "problems": str(e)}], "best": "none"}
        report += [f"- {x['take']} judged: {x['verdict']}. {x['problems']}" for x in v["takes"]]
        passed = {x["take"] for x in v["takes"] if x["verdict"] == "PASS"}
        best = v["best"] if v["best"] in passed & {t.stem for t in good} else "none"
    report += ["", f"Best: {best}"]
    (folder / "report.md").write_text("\n".join(report), encoding="utf-8")
    if best != "none":
        (OUT / "for-cody").mkdir(exist_ok=True)
        shutil.copy2(folder / f"{best}.mp4", OUT / "for-cody" / f"{s['id']}-v{s['version']}.mp4")
    return "\n".join(report)


def plan(shot_id):
    s = load(shot_id)
    print(prompt(s), f"\n\n{s['takes']} takes x {s['seconds']} s = ${s['takes'] * cents(s['seconds'])/100:.2f}")


def status():
    for e in ledger():
        print(e)
    print(f"${spent()/100:.2f} of ${cap()/100:.2f} used")


def selftest():
    import tempfile
    global OUT, call, key
    ids = [p.stem for p in SHOTS.glob("*.toml")]
    assert ids
    for i in ids:
        if not (REPO / tomllib.loads((SHOTS / f"{i}.toml").read_text(encoding="utf-8"))["references"][0]["file"]).exists():
            continue    # its picture isn't approved yet; `make` refuses it
        s = load(i)
        assert "starts exactly on the given picture" in prompt(s) and "@Image" not in prompt(s)
    OUT = Path(tempfile.mkdtemp())
    (OUT / "budget.json").write_text('{"cap_usd": 1.30}')
    s, sent = load(ids[0]) | {"seconds": 8, "takes": 3}, []

    class R:
        ok, status_code, text = True, 200, ""
        def __init__(self, j): self.j = j
        def json(self): return self.j
    key = lambda: "x"
    call = lambda m, p, **kw: (sent.append(kw["json"]), R({"request_id": f"v{len(sent)}", "status_url": API + "s", "response_url": API + "r"}))[1]
    submit(s, 1); submit(s, 2)
    try:
        submit(s, 3)
        raise AssertionError("went over the cap")
    except SystemExit as e:
        assert "CAP" in str(e)
    assert len(sent) == 2 and spent() == 128, (len(sent), spent())
    assert sent[0]["duration"] == 8 and sent[0]["image_url"].startswith("data:image/jpeg;base64,")
    (OUT / "budget.json").write_text('{"cap_usd": 5}')
    R.ok, R.status_code = False, 400      # a refused take still counts
    try: submit(s, 3)
    except SystemExit: pass
    assert spent() == 192 and sent_takes(s) == {1, 2}      # ...and may be sent again
    R.status_code = 500                   # a server error may still have made a job: never send it again
    try: submit(s, 3)
    except SystemExit: pass
    assert spent() == 256 and sent_takes(s) == {1, 2, 3}
    # A finished job, a job that failed, and a clip fal could not make: downloaded once, never paid for again.
    global fetch
    d, answers = OUT / "d", {"s1": {"status": "COMPLETED"}, "r1": {"video": {"url": "https://x"}}, "s2": {"status": "COMPLETED", "error": "boom"}}
    d.mkdir()
    for t in (1, 2): write(event="job", shot=s["id"], version=9, take=t, video="v", status_url=f"s{t}", response_url=f"r{t}")
    R.ok, R.status_code, R.raise_for_status = True, 200, lambda self: None
    call, fetch = (lambda m, u, **kw: R(answers[u])), (lambda u: b"clip")
    collect(s | {"version": 9}, d)
    assert (d / "t1.mp4").read_bytes() == b"clip" and sent_takes(s | {"version": 9}) == {1, 2} and ledger()[-1]["message"] == "boom"
    # a picture that never passed against its place is refused; the place's own frame is not
    pic = "concept-art/ep01/slice/O01-well-home-codex-v1.png"
    for uses, file, good in ((["village_well"], pic, True), (["village_well"], "concept-art/ep01/slice/O01-well-walk-codex-v2.png", False), ([], pic, False), (["brickfield"], pic, False)):
        try: same_place({"id": "x", "uses": uses, "references": [{"file": file}]}); ok = True
        except SystemExit: ok = False
        assert ok == good, (uses, file)
    with Lock():
        try:
            with Lock(): raise AssertionError("two makers at once")
        except SystemExit: pass
    shutil.rmtree(OUT)
    print("selftest ok:", ", ".join(ids))


if __name__ == "__main__":
    cmd, *rest = sys.argv[1:] or ["help"]
    if cmd == "check":
        for f in rest:
            r, bad, look = measure(Path(f))
            print(Path(f).name, r, verdict(bad, look))
    elif cmd == "make" and rest:
        make(rest)
    elif cmd == "plan" and len(rest) == 1:
        plan(rest[0])
    elif cmd in ("status", "selftest") and not rest:
        {"status": status, "selftest": selftest}[cmd]()
    else:
        print(__doc__)
