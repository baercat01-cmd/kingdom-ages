# ponytail: Ep 1 copy of the Ep 2 generator (Q-108): Kish/servant b1-b4 pattern, Look v2 wording. Writes <id>/b1..b4.txt and <id>/captions.tsv.
import sys, re, os, shutil
K='C:/Users/baerc/KingsData/codex'; R='C:/Users/baerc/OneDrive/Documents/Kings of Israel/.claude/worktrees/elated-gauss-cf788b/concept-art/ep01'
HILLS='open rocky hill country with scrub oak and a few scattered olive trees'
SHOTS=[ # file, prompt shot, caption shot
('01-front-calm','portrait 2:3, head and shoulders, front view, calm, looking at the camera, {wall} behind, overcast daylight','head and shoulders, front view, calm, looking at the camera, {wall} behind, overcast daylight'),
('02-34left-smile','portrait 2:3, head and shoulders, three-quarter left, a small easy smile, {hills} behind, soft morning light','head and shoulders, three-quarter view left, a small smile, {hills} behind, soft morning light'),
('03-34right-laugh','portrait 2:3, head and shoulders, three-quarter right, laughing openly, {court} behind, bright open shade','head and shoulders, three-quarter view right, laughing, {court} behind, bright open shade'),
('04-profile-left','portrait 2:3, head and shoulders, exact left profile, serious, {wall}, overcast','head and shoulders, exact left profile, serious, {wall}, overcast'),
('05-closeup-worried','square, close-up of the face, worried, brows drawn together, dim doorway light from the side','close-up of the face, worried, brows drawn together, dim doorway light from the side'),
('06-closeup-angry','square, close-up of the face, angry, speaking sharply, harsh noon light','close-up of the face, angry, speaking sharply, harsh noon light'),
('07-profile-right','portrait 2:3, head and shoulders, exact right profile, listening, overcast','head and shoulders, exact right profile, listening, overcast'),
('08-back-34','portrait 2:3, head and shoulders seen from behind and slightly to the side, hair and clothes visible, {court} behind','head and shoulders seen from behind and slightly to the side, {court} behind'),
('09-full-front','portrait 2:3, full body, standing, front view, {wall} behind, soft overcast daylight','full body, standing, front view, {wall} behind, soft overcast daylight'),
('10-full-walking','portrait 2:3, full body, walking toward the camera on a dirt path through {hills}, low morning sun from the side','full body, walking toward the camera on a dirt path, {hills}, low morning sun from the side'),
('11-full-34','portrait 2:3, full body, three-quarter view, standing by {prop}, late afternoon light','full body, three-quarter view, standing by {prop}, late afternoon light'),
('12-seated','landscape 3:2, {seat}, warm evening light','{seat}, warm evening light'),
('13-medium-speaking','landscape 3:2, medium shot from the waist up, mid-sentence, gesturing with one hand, {lane} behind, overcast','medium shot, waist up, speaking and gesturing with one hand, {lane} behind, overcast'),
('14-closeup-grief','square, close-up of the face, grieving, eyes wet, soft grey light','close-up of the face, grieving, eyes wet, soft grey light'),
('15-closeup-dusty','square, close-up of the face, dusty and sweaty after a long day, harsh noon sun','close-up of the face, dusty and sweaty, harsh noon sun'),
('16-night-lamp','square, close-up of the face at night, lit only by one small open clay saucer lamp below, deep shadow','close-up of the face at night, lit by a small clay oil lamp, deep shadow'),
('17-dusk-fire','landscape 3:2, medium shot by an outdoor fire at dusk, firelight on the face, the sky fading','medium shot by an outdoor fire at dusk, firelight on the face, the sky fading'),
('18-wet-hair','square, head and shoulders, {wet} wet after rain, grey sky','head and shoulders, {wet} wet after rain, grey sky'),
('19-closeup-afraid','square, close-up of the face, startled and afraid, looking off to one side, overcast','close-up of the face, startled and afraid, looking to one side, overcast'),
('20-34-low-sun','portrait 2:3, head and shoulders, three-quarter left, squinting into warm low evening sun, hills behind','head and shoulders, three-quarter view left, squinting into warm low evening sun, hills behind'),
]
VILLAGE=dict(wall='a mud-plastered house wall',hills=HILLS,court='a village courtyard',lane='a village lane',prop='a fieldstone animal pen with a rope-hinged hurdle gate',seat='seated cross-legged on a reed mat in a courtyard, eating bread')
LEATHER="a belt of STIFF DARK-BROWN LEATHER, a narrow strap of thick worn hide wrapped twice and tied with a short leather thong (never a cloth sash or cord, no buckle)"
C={ # id: trigger, face (for prompt), caption face, costume (prompt), caption costume, setting overrides, wet
'ephraim-elder':('sml_ephraim',"the Ephraim elder, an Iron Age Israelite elder about fifty-five: a strong, weathered olive face with deep-set dark eyes under heavy grey-black brows, a straight nose, a full grey-and-black beard, and a CREAM WOOL HEAD CLOTH wrapped over his head and falling behind the neck.",
  'an elder about fifty-five with deep-set dark eyes, heavy brows and a full grey-and-black beard, wearing a cream head cloth',
  "his best undyed cream wool mantle with a few narrow faded red and blue bands near the hem only (never bands over the shoulders like braces); a plain cream wool tunic; "+LEATHER+"; the cream wool head cloth; sandals; a wooden staff when standing",
  'wearing a cream wool mantle and tunic with a leather belt',{},'the head cloth and beard'),
'judah-elder':('sml_judah',None,'a big weather-blackened herdsman about fifty-seven with a broad blunt face, a reddened nose, a missing lower front tooth and a heavy grey-black beard',
  "a coarse dark goat-hair herder's cloak over a sheepskin across one shoulder; an undyed wool tunic; "+LEATHER+", with a shearing knife in a leather sheath at it; sandals; a heavy shepherd's staff when standing",
  "wearing a goat-hair cloak over a sheepskin and a leather belt",dict(prop='a fieldstone sheepfold with a brushwood gate',seat='squatting on his heels by a small fire, a staff across his knees'),'hair and beard'),
'manasseh-elder':('sml_manasseh',"the Manasseh elder, the oldest-looking man at the fire, about sixty, bony and a little stooped: a GAUNT, skull-like long face with very prominent cheekbones and sunken temples; small, round, deep-set dark eyes, wet at the rims; long unruly white brows; a large, drooping, bulbous nose; a sunken mouth with several teeth gone; olive-brown, deeply creased skin with sun spots; white hair cropped SHORT to the scalp; a WIDE, wild, untrimmed white beard spreading to the chest; big ears.",'a gaunt old man about sixty with a skull-like long face, sunken temples, a large drooping nose, short-cropped white hair and a wide wild white beard',
  "a heavy dark brown wool cloak over an undyed wool mantle; a wool tunic; "+LEATHER+"; sandals; a long staff he leans on with both hands when standing; his LEFT index finger is missing its last joint",
  'wearing a heavy dark brown wool cloak with a leather belt',dict(seat='seated on a low rock by a small fire, both hands on his staff'),'white hair and beard'),
'southern-farmer':('sml_farmer',"a poor farmer from the dry south near Beersheba, about forty-four, the most sun-beaten man in any frame: a long, lean, hollow-cheeked face with deep lines from nose to mouth; dark brown eyes narrowed against glare; heavy, straight, level brows; a long bony nose; a long upper lip; DEEP sun-darkened brown skin; short, curly black hair going grey; a short, rough, untrimmed grey beard.",
  'a lean sun-beaten farmer about forty-four with a long hollow-cheeked face, heavy level brows, short curly greying hair and a short rough grey beard',
  "a knee-length undyed oatmeal wool tunic; "+LEATHER+"; an old undyed MID-BROWN wool mantle with ONE discreet lighter oatmeal patch sewn on with coarse whip-stitching on the RIGHT shoulder; worn sandals; a plain worn staff when standing. No dyed cloth, no jewellery",
  'wearing an oatmeal wool tunic with a leather belt and a patched mid-brown wool mantle',
  dict(wall='a mud-brick house wall',hills='dry, stony southern hills with sparse scrub',court='the beaten-earth yard of a small dry southern hamlet',lane='a dusty lane between low mud-brick houses',prop='a stone-lined well',seat='seated on the ground against a wall, a cloth bundle of barley in his lap'),'hair and beard'),
}
def face_from_prompt(i):
  t=open(f'{R}/codex-img-{i}-ref-v1.txt',encoding='utf-8').read()
  return ' '.join([re.search(r'CHARACTER: (.*)',t).group(1)]+re.findall(r'ADJUST \(overrides[^)]*\): (.*)',t))
i=sys.argv[1]; trig,face,capface,cost,capcost,over,wet=C[i]
face=face or face_from_prompt(i)
if len(sys.argv)>2: capface=sys.argv[2]  # nahash: caption face given once his portrait is final
S={**VILLAGE,**over,'wet':wet}
d=f'{K}/ep01-sets/{i}'; os.makedirs(d,exist_ok=True)
ref=f'{i}-ref-v1.png'; shutil.copy(f'{R}/{ref}',f'{d}/{ref}'); shutil.copy(f'{K}/ep01-faces/style-v2.png',f'{d}/style.png')
head=(f"Two images are attached. Image 1 ({ref}) is the director's LOCKED character: copy this person's face EXACTLY in every image: {face} "
 "Image 2 (style.png) shows ONLY the photographic STYLE wanted: a sharp, clear, matte frame. It is a different person: do not copy its face.\n"
 "These images train a face model, so the face must be the SAME PERSON in every image, unmistakably; vary only angle, expression, light, setting and grooming. The face is clean: no scar, cut or mark.\n"
 "STYLE for every image: a sharp clear frame from a film, like a still from a video of a real actor on a real location: real weathered skin with pores, sun damage and slight asymmetry, matte dry skin, dry matte hair, a faint haze of air, unretouched, muted natural earthy colour, natural light. Face crisp and in focus. Never glossy, shiny, airbrushed, HDR or grainy; no film grain.\n"
 "SETS: rough mud-plastered stone houses with flat roofs of wooden beams under packed clay (never stone slabs or tiles), open rocky hill country with scrub and a few small patchy fields, dirt paths; lamps are small open clay saucers. Town walls are plain rough fieldstone and mud brick, low and uneven, with no battlements, towers or crenellations. Never rows of stone terraces, arches, glass windows or text.\n"
 f"COSTUME unless stated: {cost}. Wool is coarse and hand-woven with a matte, loose weave of single threads, never terry towelling, fleece or looped pile. No buttons, buckles, zips, trousers or other jewellery.\n"
 "HANDS: every visible hand has one thumb and four fingers, clearly separated.\n"
 "Generate these images ONE AT A TIME with your image tool and save each in the current directory with the given file name:\n")
caps=[]
for b in range(4):
  lines=[f"{n+1}. {f}.png: {p.format(**S)}." for n,(f,p,c) in enumerate(SHOTS[b*5:b*5+5])]
  open(f'{d}/b{b+1}.txt','w',encoding='utf-8').write(head+'\n'.join(lines)+'\n')
for f,p,c in SHOTS:
  cc=c.format(**S); body='' if 'close-up' in cc else ', '+capcost
  caps.append(f"{f}\t{trig}, {capface}, {cc}{body}")
open(f'{d}/captions.tsv','w',encoding='utf-8').write('\n'.join(caps)+'\n')
print(d)
