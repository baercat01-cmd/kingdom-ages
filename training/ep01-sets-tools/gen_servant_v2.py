# ponytail: reuse gen.py's 20 shots and wording for the servant v2 set (E01-53) by patching its paths and adding his entry; no fork of the shot list.
import re
t=open(__file__.replace('gen_servant_v2.py','gen.py'),encoding='utf-8').read()
t=t.replace("R='C:/Users/baerc/OneDrive/Documents/Kings of Israel/.claude/worktrees/elated-gauss-cf788b/concept-art/ep01'","R='C:/Users/baerc/KingsData/wt-render-queue/concept-art/ep01'")
t=t.replace("ref=f'{i}-ref-v1.png'","ref='servant-ref-v2.png'").replace("{K}/ep01-sets/{i}'","{K}/ep01-sets/{i}-v2'")
# the brief: no matte-wool wording, no terraces, no leather belt (he wears rope)
t=t.replace("Wool is coarse and hand-woven with a matte, loose weave","Wool is coarse and hand-woven, dry and dull, with a loose weave")
t=t.replace("C={ #","""C={'saul-servant':('sml_servant',
  "Kish's servant, an Israelite household field hand of about twenty-eight: a soft oval face with full rounded cheeks and a rounded chin, steady dark brown eyes with faint sun creases, thick dark mobile brows, a short SNUB, UPTURNED nose, a wide mouth with an easy smile, dark olive sun-darkened skin, short unruly black hair with a COWLICK standing up at the crown, a short full black beard, soft and natural. A LEAN, wiry-strong working build from an Iron Age diet: ropy forearms, narrow waist, no gym bulk, work-rough hands.",
  'a lean field hand about twenty-eight with short unruly black hair with a cowlick and a short full black beard',
  "a plain undyed wool knee-length tunic, worn, patched and dusty, tied with a knotted ROPE belt (never a leather belt), a small knotted cloth bundle at the belt, a goatskin water bag on a cord over one shoulder, worn sandals; a plain wooden staff when standing or walking",
  'wearing a patched wool knee-length tunic with a rope belt and a goatskin water bag',{},'hair and beard'),
 #""",1)
exec(compile(t,'gen.py','exec'))
