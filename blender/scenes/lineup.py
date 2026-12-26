"""The whole Episode 1 cast standing in a row, to check every character and the stage itself."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sets"))
import stage as S, people as P
S.load("ramah_samuel_house.blend", hide=("EP01_", "EP02_"), ground=("Ground", "Courtyard"), scatter=((60, -45, 25),))
N = [n for n in P.SPEC if n not in ("old",)]; rows = [N[i:i + 8] for i in range(0, len(N), 8)]
def row(names):
    def play(m, s):
        for i, n in enumerate(names): S.act(m, s, n, (60 + (i - 3.5) * .85, -45), face=180, look=(60, -52, 1.5))
    return play
def fire(m, s):
    S.flame(m, s, 60, -45); S.act(m, s, "manasseh", (58.9, -44.4), face=(60, -45), look="judah", sit=.3); S.act(m, s, "judah", (61.1, -44.5), face=(60, -45), look="manasseh", sit=.3); S.act(m, s, "elder#1", (60.2, -43.7), face=(60, -45), sit=.3); S.act(m, s, "elder#2", walk=dict(path=[(63.5, -47), (61, -43)], v=1.0), face=(60, -45))
SHOTS = [dict(id=f"row{i + 1}", light="morning", cam=((60, -51.5, 1.4), (60, -45, 1.0), 30), play=row(r), secs=2) for i, r in enumerate(rows)] + [dict(id="fire", light="night", cam=((60, -48, 1.2), (60, -44, .8), 32), play=fire, secs=3)]
S.run("lineup", SHOTS)
