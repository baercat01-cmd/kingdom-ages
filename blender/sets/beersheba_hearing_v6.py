"""Draft 7, scene 15. Metric blocking study only. Run in background Blender."""
import sys
from pathlib import Path

here = Path(__file__).resolve()
sys.path.insert(0, str(here.parent))
sys.dont_write_bytecode = True
import _common as c

if here.with_suffix(".blend").exists():
    raise FileExistsError("Version the study before rebuilding")
sc = c.reset("Beersheba • hearing • provisional")
sc.render.fps = 24
c.set_root("Bench centre", 0)
c.use(c.collection("Open meeting place"))
c.box("Loess", -60, 60, -60, 60, -.1, 0, "earth")
c.box("Bench", -1.22, 1.22, -.26, .25, 0, .44, "fieldstone")
c.SOCLE = .45
for tag, x, y in [("West", -8, -6), ("East", 5, 6)]:
    c.house_walls(tag, x, x+3.8, y, y+3, .34, 2.2, door=(x+1.5, .86, 1.7))
    c.roof_slab(tag, x, x+3.8, y, y+3, top=2.35)
c.sun("Single sun • provisional", 158, 68)
c.use(c.collection("Cast marks"))
c.PALETTE.update(joel=(.52,.05,.03), abiah=(.03,.09,.32), gold=(.79,.43,.07),
                 earthcoat=(.25,.12,.05), rust=(.54,.18,.10))
for name,x,mat,r in [("Joel",-.52,"joel",.25), ("Abiah",.52,"abiah",.18)]:
    c.cyl(name,x,0,.44,.58,r,mat)
    c.sphere(name+" head",x,.02,1.18,.135,mat)
    for dx in (-.11,.11):
        c.cyl(name+" shin",x+dx,.42,0,.46,.064,mat)
        c.box(name+" thigh",x+dx-.07,x+dx+.07,0,.47,.44,.57,mat)
marks = {}
for name,h,x,y,angle,mat in [
    ("Farmer",1.68,.84,3.1,-108,"earthcoat"),("Landowner",1.7,-.84,3.1,-78,"gold"),
    ("Old witness",1.61,1.44,3.42,-115,"avg"),("Clay shawl",1.72,.0,3.93,-95,"rust"),
    ("Headband",1.66,.53,4.1,-109,"brush"),("Attendant",1.65,-1.46,3.65,-75,"wood")]:
    marks[name]=c.mannequin(name,h,x,y,angle,mat)

def path(name, keys):
    ob = marks[name]
    for f,x,y in keys:
        ob.location = (x,-y,0)
        ob.keyframe_insert(data_path="location",frame=f)


path("Attendant",[(480,-1.46,3.65),(620,-1.87,1.1),(676,-1.18,.25),
                  (744,-1.18,.25),(840,-1.9,1.1),(1056,-1.46,3.65)])
path("Farmer",[(1224,.84,3.1),(1296,.24,3.45),(1368,.1,6.4)])
c.use(c.collection("Proposed background • scene 15"))
# Deliberate waiting group, no procedural scatter.
for name,h,x,y,angle,mat in [
    ("B1 Next petitioner",1.71,2.8,2.8,-135,"brush"),
    ("B2 Caregiver",1.57,-5.53,-2.15,44,"rust"),
    ("B3 Child",1.04,-4.99,-1.95,50,"straw"),
    ("B4 Handler",1.63,-4.92,8.45,170,"wood")]:
    marks[name]=c.mannequin(name,h,x,y,angle,mat)
path("B1 Next petitioner",[(1128,2.8,2.8),(1164,2.32,1.88),(1200,1.03,1.66),(1240,.32,1.78)])
# Footprint and head direction only. No gait animation.
c.box("D1 Pack donkey • body envelope",-5.97,-5.37,7.25,8.38,.52,1.14,"fieldstone")
c.sphere("D1 Facing handler",-5.67,8.57,1.19,.22,"fieldstone")
for x in (-5.85,-5.49):
    for y in (7.45,8.17):
        c.cyl("D1 Leg mark",x,y,0,.56,.055,"fieldstone")
# Keep the farmer's companions together as they move out.
path("Clay shawl",[(1240,0,3.93),(1300,-.55,5.45),(1368,-.6,7.25)])
path("Headband",[(1240,.53,4.1),(1300,.78,5.6),(1368,.86,7.15)])
path("Old witness",[(624,1.44,3.42),(667,1.45,2.55),(1176,1.45,2.55),(1300,1.44,3.42),(1368,1.29,5.5)])
c.use(c.collection("Lens tests"))
sc.camera=c.camera("01-005",(0,7.3,1.65),(0,0,1.0),28)
c.camera("01-006",(0,.12,1.46),(0,3.2,1.17),35)
c.camera("Plan",(0,3,16),(0,3,0),35,ortho_scale=23)
frame=1
import csv
with (here.parents[2]/"seasons/season-1/ep01-shots.csv").open(encoding="utf-8-sig") as fh:
    for row in csv.DictReader(fh):
        if "place/beersheba" in row["set_id"]:
            sc.timeline_markers.new(row["shot_id"],frame=frame)
            frame+=int(row["duration_s"])*24
sc.frame_end=frame-1
# Measure closest centre separation for all standing people across the take.
from itertools import combinations
closest = (100,)
for f in range(1,sc.frame_end+1):
    sc.frame_set(f)
    for a,b in combinations(marks,2):
        closest=min(closest,((marks[a].location-marks[b].location).length,f,a,b))
print("Blocking check",sc.frame_end,len(sc.timeline_markers),closest)
sc.frame_set(1)
c.finish(sc,__file__,["Plan","01-005","01-006"],"beersheba_v6")
