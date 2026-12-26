"""Episode 1 in one piece: every rehearsed shot in the script's order, how long it runs, and every spoken line that no shot covers yet.
Run:  python blender/scenes/episode.py          (add "pages" to also draw page-1.png … with the middle picture of every shot in story order; reads KingsData/scenes/*/shots.json, which every scene file writes when it runs; writes KingsData/scenes/episode.json)
Lines before the elders reach the fire and after the end of the last scene are filmed or narrated elsewhere: the opening and the well scene have their own files."""
import re, json, glob, os, sys
D = "C:/Users/baerc/KingsData/scenes/"; SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../seasons/season-1/ep01-review-v8/script.md")
ELSE = ("Prologue", "THE WELL – FIRST LIGHT", "THE FARMER’S HOUSE – FIRST LIGHT", "THE WELL – MORNING", "What’s real")      # filmed already (the well scene), or only the narrator
norm = lambda q: re.sub(r"[^a-z0-9 ]", "", re.sub(r"[/\s—–-]+", " ", q.lower().replace("’", "").replace("'", "")))
norm = (lambda f: lambda q: re.sub(" +", " ", f(q)).strip())(norm); clean = lambda q: re.sub(r"\[[^\]]*\]|\*\([^)]*\)\*", " ", q)


def lines(txt):
    """(speaker, words, heading) of every spoken line: the paragraph under a **NAME**."""
    head, out = "", []
    for b in re.split(r"\n\s*\n", txt):
        if b.startswith("#"): head = b.strip("# \n")
        m = re.match(r"\*\*([A-Z][A-Z' .()\-ÉA-z]*?)\*\*[^\n]*\n(.+)", b, re.S)
        if m and not m[1].startswith(("CARD", "SOUND", "ON SCREEN", "MATCH", "CUT")): out.append((m[1], m[2], head))
    return out


def pages(shots, n=60, w=300, h=169, cols=6):
    from PIL import Image, ImageDraw
    for k in range(0, len(shots), n):
        S = shots[k:k + n]; P = Image.new("RGB", (w * cols, h * -(-len(S) // cols)))
        for i, q in enumerate(S):
            f = f"{q['dir']}/{q['id']}-2.png"
            if os.path.exists(f): im = Image.open(f).convert("RGB").resize((w, h)); ImageDraw.Draw(im).text((5, 3), f"{k + i + 1} {q['scene']} {q['id']}", fill=(255, 230, 90)); P.paste(im, (i % cols * w, i // cols * h))
            else: print("  no picture yet:", q["scene"], q["id"])
        P.save(f"{D}page-{k // n + 1}.png")


def main():
    raw = open(SCRIPT, encoding="utf-8").read(); full = norm(clean(raw)); shots = []
    for f in sorted(glob.glob(D + "**/shots.json", recursive=True)):
        scene = os.path.basename(os.path.dirname(f)); pos = None; S = json.load(open(f))
        if scene in ("lineup", "stone", "road"): continue      # the cast line-up, an old copy of ramah-stone, and the night road (cut, E01-100)
        for i, q in enumerate(S):
            key = q.get("at") or (q["say"][0][3].split("//")[0] if q["say"] else None); here = -1
            if key: k = norm(key); here = full.find(k, int(pos or 0)); here = full.find(k) if here < 0 else here
            if key and here < 0: print("  changed in the script since this was staged:", scene, q["id"], "|", key[:90]); key = None
            q["pos"] = pos = here if key else None if pos is None else pos + .01; q["scene"] = scene; q["dir"] = os.path.dirname(f)
        for i in range(len(S) - 2, -1, -1):
            if S[i]["pos"] is None: S[i]["pos"] = (S[i + 1]["pos"] or 0) - .01
        shots += S
    shots.sort(key=lambda q: q["pos"] or 0); json.dump(shots, open(D + "episode.json", "w"), indent=1); last, said, T = None, " | ".join(norm(w[3]) for q in shots for w in q["say"]), 0
    for q in shots:
        if q["scene"] != last: print(f"{int(T) // 60:2d}:{int(T) % 60:02d}  {q['scene']:<14} from {q['id']}")
        last = q["scene"]; T += 0 if q.get("over") else q["secs"]      # over: a picture laid over the voice of the shot before it
    L = [l for l in lines(raw) if not any(k in l[2] for k in ELSE)]; miss = [(h, w, x) for w, x, h in L if not all(norm(clean(p)) in said for p in re.split(r"/+|(?<=[.?!])\s+", x) if norm(clean(p)))]
    print(f"{len(shots)} shots, {T / 60:.1f} minutes; {len(L) - len(miss)} of {len(L)} spoken paragraphs covered whole"); [print("  not yet:", h[:52], "|", w, "|", " ".join(clean(x).split())[:90]) for h, w, x in miss]
    if "pages" in sys.argv: pages(shots)


if __name__ == "__main__": main()
