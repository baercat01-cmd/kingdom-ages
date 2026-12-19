"""Self-check for Episode 1 reading copy 7 and the shot list.

Run from anywhere:  python seasons/season-1/ep01-review-v7/check_copy7.py
1. Every speaker label in script.md (and in the shot list's beats) is a known character.
2. Every live shot's script_beat text appears in script.md. Beats elide with "…";
   each piece between ellipses must appear. Rows whose notes start with RETIRED are skipped.
3. No "Abijah" anywhere in script.md or the shot list (C1: Abiah until Cody says otherwise).
Exits 1 and lists the failures if anything is wrong.
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "script.md"
SHOTS = HERE.parent / "ep01-shots.csv"

KNOWN = {
    "NARRATOR", "MAN", "GIRL", "FARMER", "LANDOWNER", "JOEL", "ABIAH",
    "EPHRAIM ELDER", "JUDAH ELDER", "BENJAMIN ELDER", "MANASSEH ELDER",
    "KISH", "SAUL", "AHINOAM", "JONATHAN", "SERVANT", "SAMUEL", "GOD",
    "ISRAELITES AT MIZPAH", "VOICES", "CROWD", "SAUL AND SERVANT",
    "FIRST GIRL", "SECOND GIRL", "THIRD GIRL",
}
# Bold caps markers that are not speakers.
NOT_SPEAKERS = {"ON SCREEN", "CARD", "SOUND", "TITLE", "SUBTITLE", "END CARD",
                "PICTURE", "MAP", "CUT TO", "MATCH CUT", "TAG"}


def base(label):
    """'MANASSEH ELDER (V.O.)' -> 'MANASSEH ELDER'; 'NARRATOR • QUIETLY' -> 'NARRATOR'."""
    label = label.split("•")[0]
    label = re.sub(r"\([^)]*\)", "", label)
    return label.strip(" :")


def norm(text):
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    text = text.replace("\"", "'").replace("*", "").replace("/", " ")
    text = re.sub(r"\s+", " ", text)
    return re.sub(r" ([.,;:])", r"\1", text).strip().lower()  # copy 6 has stray "years ." spaces


LABEL = re.compile(r"\b([A-Z][A-Z' .-]*[A-Z](?:\s*\([^)]*\))?):")


def main():
    script = SCRIPT.read_text(encoding="utf-8")
    rows = list(csv.DictReader(SHOTS.open(encoding="utf-8", newline="")))
    fails = []

    # 1. Speaker labels in the script: a bold all-caps run at the start of a line.
    for n, line in enumerate(script.splitlines(), 1):
        m = re.match(r"\*\*([A-Z][^*a-z]*)\*\*", line)
        if not m:
            continue
        who = base(m.group(1))
        if who not in KNOWN and who not in NOT_SPEAKERS:
            fails.append(f"script.md:{n}: unknown speaker {who!r}")

    # 2. Shot beats appear in the script; 1b. labels in beats are known.
    flat = norm(script)
    live = 0
    for r in rows:
        if r["notes"].startswith("RETIRED"):
            continue
        live += 1
        beat = re.sub(r"\[(YT|UNCUT)\]|\(\d+ s\)", "", r["script_beat"])
        for who in LABEL.findall(beat):
            b = base(who)
            if b not in KNOWN and b not in NOT_SPEAKERS:
                fails.append(f"{r['shot_id']}: unknown speaker {b!r} in beat")
        for piece in LABEL.split(beat)[::2]:  # drop the captured labels
            for frag in piece.split("…"):
                f = norm(frag).strip(" .,;:'\"()")
                if len(f) >= 4 and f not in flat:
                    fails.append(f"{r['shot_id']}: not in copy 7: {frag.strip()!r}")

    # 3. C1 spelling.
    for name, text in (("script.md", script), ("ep01-shots.csv", SHOTS.read_text(encoding="utf-8"))):
        if re.search("abijah", text, re.I):
            fails.append(f"{name}: still contains Abijah")
    if "SOUTHERN ELDER" in script:
        fails.append("script.md: still has SOUTHERN ELDER")

    for f in fails:
        print("FAIL", f)
    print(f"{len(rows)} rows, {live} live shots checked; {len(fails)} failures")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
