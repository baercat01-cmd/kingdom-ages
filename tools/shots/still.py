"""Make a shot's opening picture from the locked sheet, and keep it only if it matches. Free: Codex plan usage, no money.

  python tools/shots/still.py make  P11-samuel ...     write, make and check; one automatic second try
  python tools/shots/still.py check P05-camp ...       check a picture that already exists against the sheet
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
from shot import REPO, SHOTS, stamp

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


def rules(s):
    return "\n".join(f"- {x}" for x in [*(LOCKED[u] for u in s["uses"]), *SHEET["always"].values()])


def prompt(s):
    checks = " ".join(f"{k}: {v}" for k, v in s["checks"].items())
    like = "\nThe attached pictures are finished frames of this same scene. Keep the same people, faces, hair, clothes, jar, well and village; make a new picture from the new camera position below.\n" if s["still"].get("like") or places(s) else ""
    return (f"# CHECKED {checks}\n{like}{STYLE[STYLE.index('Use ONLY'):STYLE.index('SHOT:')]}SHOT: {s['still']['shot']}\n\n"
            f"LOCKED: these must be exactly so, they match the rest of the film\n{rules(s)}\n\n{STYLE[STYLE.index('WHAT MAKES IT REAL'):]}")


def codex(args, text, folder, timeout):
    return subprocess.run([shutil.which("codex"), "exec", "--skip-git-repo-check", "-C", str(folder), *args, "-"],
                          input=text, text=True, encoding="utf-8", capture_output=True, timeout=timeout)


def check(s, picture, folder):
    here = places(s)
    same = ("The FIRST picture is the frame to judge. The next one is a finished frame of the same place in the same film. The camera may stand elsewhere, but it must plainly be the same spot: "
            "the same well, trees and bushes and their size, houses and how near they are, walls, ground and hills, and people sitting where they sat. "
            "Where the words below and the finished frame differ about the place, the finished frame is right. FIX if someone watching one cut to the other would think it is another place.\n") if here else ""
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
        codex(["-m", "gpt-6.3-astra", "-s", "workspace-write", *(x for f in dict.fromkeys([*places(s), *s["still"].get("like", [])]) for x in ("-i", str(REPO / f)))], prompt(s) + fix, folder, 560)
        if not (folder / "out.png").exists():
            continue
        ok, said = check(s, folder / "out.png", folder)
        if ok:
            shutil.copy2(folder / "out.png", target)
            shutil.copy2(folder / "prompt.txt", target.parent / f"prompt-{target.stem}.txt")
            return f"{shot_id}: matches the sheet, saved ({folder})"
        fix = f"\n\nA first try was rejected. Make a new picture from nothing and avoid this: {said}"
    return f"{shot_id}: NOT saved after two tries ({folder})"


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
    elif cmd == "check" and ids:
        def one(i):
            s, f = read(i), TRIES / i / "check"
            f.mkdir(parents=True, exist_ok=True)
            return f"{i}: {check(s, REPO / s['references'][0]['file'], f)[1]}\n"
        with ThreadPoolExecutor(6) as ex:
            print(*ex.map(one, ids), sep="\n")
    else:
        print(__doc__)
