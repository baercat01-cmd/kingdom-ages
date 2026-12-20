# ponytail: face-screen.csv in the Q-105 layout: each new ref against the five leads and against the other new refs.
# Usage: python screen.py <repo> <dir with *-ref-v1.png> <out.csv>
import csv, sys
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "tools"))
from face_match import Matcher, load

E = R / "concept-art/ep01"
LEADS = ["saul-ref-v6", "kish-ref-v1", "servant-ref-v1", "samuel-ref-v8", "jonathan-ref-v7"]
m = Matcher()
lead = {n: m.embed(load(E / f"{n}.png")) for n in LEADS}
new = {p.stem: m.embed(load(p)) for p in sorted(Path(sys.argv[2]).glob("*-ref-v1.png"))}
rows = []
for n, e in new.items():
    if e is None:
        rows.append([n] + [""] * 9 + ["NOFACE"]); continue
    ls = [m.score(lead[l], e) for l in LEADS]
    os_ = {o: m.score(oe, e) for o, oe in new.items() if o != n and oe is not None}
    mo = max(os_, key=os_.get) if os_ else ""
    ml = max(ls)
    rows.append([n, *[f"{s:.3f}" for s in ls], f"{ml:.3f}", LEADS[ls.index(ml)],
                 f"{os_.get(mo, 0):.3f}", mo, "REDO" if ml >= 0.45 else "CLEAR"])
with open(sys.argv[3], "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["image", *LEADS, "max_lead", "closest_lead", "max_new", "closest_new", "verdict"])
    w.writerows(rows)
for r in rows: print(*r)
