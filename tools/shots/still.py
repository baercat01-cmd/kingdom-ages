"""Make a shot's opening picture from the locked sheet, and keep it only if it matches. Free: Codex plan usage, no money.

  python tools/shots/still.py make  P11-samuel ...     write, make and check; one automatic second try
  python tools/shots/still.py check P05-camp ...       check a picture that already exists against the sheet
  python tools/shots/still.py set   talk valley ...    photograph the empty set from its fixed cameras, held to the 3D render (E01-93)
  python tools/shots/still.py selftest

The shot file (seasons/season-1/shots/<id>.toml) needs:
  uses = ["samuel", "plain", "hard_day"]     names from seasons/season-1/opening-sheet.toml
  [still]
  shot = "lens, framing, who is doing what"  leave out what the sheet already says
  like = ["concept-art/…png"]             optional: finished pictures of the same people and place to match
A picture that fails isn't saved to the project, and shot.py won't pay for a clip that has no picture.
"""
import json, shutil, subprocess, sys, tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shot
from shot import REPO, SETS, SHOTS, set_view, stamp

SHEET = tomllib.loads((REPO / "seasons/season-1/opening-sheet.toml").read_text(encoding="utf-8"))
LOCKED = {k: v for part in ("people", "props", "places", "light") for k, v in SHEET[part].items()}
STYLE = (REPO / "concept-art/ep01/prologue/prompt-P03-abraham-walk-v3.txt").read_text(encoding="utf-8")   # the look Cody kept (E01-78, 79)
PLACE = SHEET.get("place_pictures", {})      # one finished picture per place (E01-92): every picture set there is drawn from it and checked against it
TRIES = shot.OUT / "stills"


def read(shot_id):
    s = tomllib.loads((SHOTS / f"{shot_id}.toml").read_text(encoding="utf-8"))
    bad = [u for u in s.get("uses", []) if u not in LOCKED]
    assert s.get("uses") and not bad, f"{shot_id}: `uses` must name entries of opening-sheet.toml; unknown: {bad}"
    assert len(s["checks"]) == 6 and all(s["checks"].values()), f"{shot_id}: answer all six checks first"
    return s


def places(s):
    return [PLACE[u] for u in s["uses"] if u in PLACE]


def marks(s):
    return [m for f in set_view(s) if (m := f.with_name(f.stem + "-marks.png")).is_file()]


def rules(s):
    return "\n".join(f"- {x}" for x in [*(LOCKED[u] for u in s["uses"]), *SHEET["always"].values()])


def prompt(s):
    checks = " ".join(f"{k}: {v}" for k, v in s["checks"].items())
    like = "\nThe attached pictures are finished frames of this same scene. Keep the same people, faces, hair, clothes, jar, well and village; make a new picture from the new camera position below.\n" if s["still"].get("like") or places(s) else ""
    if set_view(s):
        like = "\n" + ON_SET.format(marks=", and the SECOND shows the same view with plain coloured stand-ins at each person's exact mark, size and height: put each person where their stand-in is, and never show the stand-ins" if marks(s) else "")
    return (f"# CHECKED {checks}\n{like}{STYLE[STYLE.index('Use ONLY'):STYLE.index('SHOT:')]}SHOT: {s['still']['shot']}\n\n"
            f"LOCKED: these must be exactly so, they match the rest of the film\n{rules(s)}\n\n{STYLE[STYLE.index('WHAT MAKES IT REAL'):]}")


def codex(args, text, folder, timeout):
    return subprocess.run([shutil.which("codex"), "exec", "--skip-git-repo-check", "-C", str(folder), *args, "-"],
                          input=text, text=True, encoding="utf-8", capture_output=True, timeout=timeout)


def check(s, picture, folder):
    here = places(s) + set_view(s)
    same = ("The FIRST picture is the frame to judge. The next one is a finished frame of the same place in the same film. The camera may stand elsewhere, but it must plainly be the same spot: "
            "the same well, trees and bushes and their size, houses and how near they are, walls, ground and hills, and people sitting where they sat. "
            "Where the words below and the finished frame differ about the place, the finished frame is right. FIX if someone watching one cut to the other would think it is another place.\n"
            + ("The LAST picture is the built set, empty, from this shot's own camera. The place in the first picture must line up with it: the same skyline, houses, path, bush, stones and well in the same spots and sizes, apart from what people hide. Judge the place by this one.\n" if set_view(s) else "")) if here else ""
    ans = folder / "check.txt"
    ans.unlink(missing_ok=True)
    codex(["-m", "gpt-6.2-sol", "-s", "read-only", "-i", str(picture), *(x for f in here for x in ("-i", str(REPO / f))), "-o", str(ans)],
          f"Look at the attached film frame; change no files. {same}It must show this part of a story: {json.dumps(s['story'], ensure_ascii=False)}\n"
          f"It must match every line that applies to something visible in it:\n{rules(s)}\n"
          "This is only the FIRST frame of a moving shot: an action that comes later is not missing, and unnamed people in the background are fine. "
          "First line of your answer: PASS or FIX, nothing else. FIX only for a plain mismatch a viewer would notice, a malformed body, or a picture that would "
          "confuse someone new to the story; something out of frame, hidden or turned away is not a mismatch. Then at most 50 words: each problem and how the picture should look.", folder, 300)
    t = ans.read_text(encoding="utf-8").strip() if ans.exists() else "FIX\nthe checker didn't answer"
    ok = t.split()[0].strip("*.:") == "PASS"
    if ok:      # shot.py pays only for pictures on this list
        with open(TRIES / "passed.txt", "a") as f:
            f.write(f"{stamp(picture, here)} {s['id']}\n")
    return ok, t


def make(shot_id):
    s = read(shot_id)
    target = REPO / s["references"][0]["file"]
    if target.exists():
        return f"{shot_id}: already has a picture, left alone"
    fix = ""
    for n in (1, 2):
        folder = TRIES / shot_id / str(len(list((TRIES / shot_id).glob("*"))) + 1)
        folder.mkdir(parents=True)
        (folder / "prompt.txt").write_text(prompt(s) + fix, encoding="utf-8")
        codex(["-m", "gpt-6.3-astra", "-s", "workspace-write", *(x for f in dict.fromkeys([*(set_view(s) + marks(s) or places(s)), *s["still"].get("like", [])]) for x in ("-i", str(REPO / f)))], prompt(s) + fix, folder, 560)
        if not (folder / "out.png").exists():
            continue
        ok, said = check(s, folder / "out.png", folder)
        if set_view(s):
            print(shot_id, "place sits %.1f/1000 off the set (%d places measured)" % moved(set_view(s)[0], folder / "out.png"), flush=True)
        if ok:
            shutil.copy2(folder / "out.png", target)
            shutil.copy2(folder / "prompt.txt", target.parent / f"prompt-{target.stem}.txt")
            return f"{shot_id}: matches the sheet, saved ({folder})"
        fix = f"\n\nA first try was rejected. Make a new picture from nothing and avoid this: {said}"
    return f"{shot_id}: NOT saved after two tries ({folder})"


HOLD = """Turn the FIRST attached picture into a real photograph. It is a plain 3D render of a film set, seen from the exact camera of a shot. Use the built-in image generation tool with that render as the picture to edit, and save the result as out.png in this folder, same landscape shape.
The set is locked. Keep every single thing exactly where it is and exactly the size it is: the skyline, each house with its doorway and flat roof, every bend of the path, each bush and tree, the well ring stone by stone, the slab, the low stone rows, the big stones, where the sky meets the land. Same lens, same height, same tilt, same crop. Add no object, building, wall, tree, animal, person, water or road, and take none away.
Change only what a real camera would see there: real weathered limestone with chips, dirt and dry lichen; real trodden earth, gravel and dust; real dry April grass and thorn scrub, straw-brown and grey, never lush green; rough fieldstone walls with mud mortar and flat roofs of packed clay on poles; natural air between here and the hills; real skylight with soft true shadows, in the same direction and time of day as the render. {light}
The SECOND picture is a frame already filmed at this place. Match its colour, light, softness and film look, not its people or its framing.
Photograph, not a painting or a render: natural uneven detail, nothing evenly sharp, no repeated shapes, no grain, no text, no border."""
ON_SET = """Every picture of this place is shot on ONE built set, like a real production. The FIRST attached picture is that set, empty, from this shot's exact camera{marks}. Edit the FIRST picture: put the people and things below into it and make it a real photograph.
The set is locked. The skyline, every house, every bend of the path, the bush, the well ring, the slab, the stone rows and big stones stay exactly where they are and exactly the size they are; same lens, height, tilt and crop. Add no building, wall, tree, road, water or animal, and take nothing away. People may stand in front of things and hide them, nothing else changes.
Make its surfaces real: weathered chipped limestone with dirt and dry lichen, trodden earth, gravel, dust and footprints, dry straw-brown grass, rough fieldstone walls with mud mortar, natural air towards the hills. One thin thread of cooking smoke may rise from a house.
The other attached pictures are frames already filmed for this scene and show ONLY who the people are and how the film looks: faces, hair, clothes, skin, softness of the background, colour of the light. Ignore where they are.
"""


def moved(render, photo):
    """How far the photograph's big shapes sit from the render's, in 1/1000 of the picture width (95th percentile of the tiles that can be matched)."""
    import cv2, numpy as np
    def edges(f):
        g = cv2.GaussianBlur(cv2.cvtColor(cv2.resize(cv2.imread(str(f)), (1000, 563), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY), (0, 0), 3).astype("float32")
        g = np.hypot(cv2.Sobel(g, 5, 1, 0), cv2.Sobel(g, 5, 0, 1)); return g / (cv2.GaussianBlur(g, (0, 0), 40) + 1)
    a, b, m, d = edges(render), edges(photo), 40, []
    for y in range(m, 563 - 100 - m, 50):
        for x in range(m, 1000 - 140 - m, 70):
            c = cv2.matchTemplate(b[y - m:y + 100 + m, x - m:x + 140 + m], a[y:y + 100, x:x + 140], cv2.TM_CCOEFF_NORMED); _, best, _, at = cv2.minMaxLoc(c)
            if best > .55: d.append(np.hypot(at[0] - m, at[1] - m))
    return (float(np.percentile(d, 95)) if d else 99.), len(d)


def photograph(cam, place="farmer-valley"):
    render, home = SETS / place / f"{cam}.png", REPO / "concept-art/ep01/slice/frame-O01-well-home.png"
    folder = TRIES / f"set-{place}-{cam}" / str(len(list((TRIES / f"set-{place}-{cam}").glob("*"))) + 1); folder.mkdir(parents=True)
    codex(["-m", "gpt-6.3-astra", "-s", "workspace-write", "-i", str(render), "-i", str(home)], HOLD.format(light="Moonlit night: dark, but the land readable." if cam == "night" else ""), folder, 560)
    if not (folder / "out.png").exists():
        return f"{cam}: no picture ({folder})"
    far, n = moved(render, folder / "out.png")
    return f"{cam}: big shapes within {far:.1f}/1000 of the set ({n} places measured) {folder / 'out.png'}"


def selftest():
    s = {"uses": ["joseph_coat", "raw_well"], "checks": {str(i): "x" for i in range(6)}, "still": {"shot": "A test."}}
    p = prompt(s)
    assert "Never a bright rainbow" in p and "No stone wall" in p and "SHOT: A test." in p and "Hands have one thumb" in p
    assert "Abram leads his household" not in p, "the old shot's own words must not leak into new pictures"
    assert all(u in LOCKED and (REPO / f).exists() for u, f in PLACE.items()), "a place picture is missing or names no locked place"
    print("selftest ok:", len(LOCKED), "locked entries")


if __name__ == "__main__":
    cmd, *ids = sys.argv[1:] or ["help"]
    if cmd == "selftest":
        selftest()
    elif cmd == "make" and ids:
        with ThreadPoolExecutor(6) as ex:
            print(*ex.map(make, ids), sep="\n")
    elif cmd == "set" and ids:
        with ThreadPoolExecutor(6) as ex:
            print(*ex.map(photograph, ids), sep="\n")
    elif cmd == "check" and ids:
        def one(i):
            s, f = read(i), TRIES / i / "check"
            f.mkdir(parents=True, exist_ok=True)
            return f"{i}: {check(s, REPO / s['references'][0]['file'], f)[1]}\n"
        with ThreadPoolExecutor(6) as ex:
            print(*ex.map(one, ids), sep="\n")
    else:
        print(__doc__)
