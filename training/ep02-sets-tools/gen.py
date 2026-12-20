# ponytail: one generator for every Ep 2 set: Kish/servant b1-b4 pattern, Look v2 wording. Writes <id>/b1..b4.txt and <id>/captions.tsv.
import sys, re, os, shutil
K='C:/Users/baerc/KingsData/codex'; R='C:/Users/baerc/OneDrive/Documents/Kings of Israel/.claude/worktrees/elated-antonelli-8abbce/concept-art/ep02'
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
C={ # id: trigger, face (for prompt), caption face, costume (prompt), caption costume, setting overrides, wet
'ahinoam-wife':('sml_ahinoam',None,'a tall slender woman about thirty-seven, visibly pregnant, with a long oval face, thick dark brows almost meeting and a narrow white streak of hair at her left temple under a cream head cloth',
  "an ankle-length plain brown wool tunic with one narrow faded red woven band at the neck, falling loosely over the pregnant belly, gathered above the belly by a soft wide sash of plain brown wool; a cream wool head cloth covering her hair and falling to the shoulders, the white streak showing at the LEFT temple; no jewellery",
  'wearing a brown wool tunic over her pregnant belly and a cream wool head cloth',dict(seat='seated on a low stool in a courtyard, kneading dough in a wide clay bowl'),'the head cloth and the loose hair at the temple'),
'saul-uncle':('sml_uncle',None,'a bald old man about sixty-five with small hooded eyes, bushy grey brows and a long thin straggly grey-white beard',
  "a knee-length brown wool tunic; a grey wool mantle over the shoulders with a narrow faded red woven border and a natural fringe at each corner tied with a blue cord; a belt of STIFF DARK-BROWN LEATHER, a narrow strap of thick worn hide wrapped twice and tied with a short leather thong (never a cloth sash, no buckle); bare lower legs; worn leather sandals; a plain wooden staff when standing",
  'wearing a brown wool tunic, a grey wool mantle with a faded red border and a leather belt',{},'bald head and beard'),
'extra-cook':('sml_cook',None,'a heavy-set man about fifty-five with a round fleshy face, ruddy cheeks, short thin curly grey-black hair and a short cropped grizzled beard',
  "a short undyed oatmeal wool tunic to the knee, the sleeves tied up at the shoulders; a stained dark LEATHER apron (one piece of worn hide tied with leather thongs) over the front; sooty forearms; bare feet",
  'wearing an oatmeal wool tunic and a dark leather apron',dict(prop='a domed clay bread oven',seat='seated on a low stone by a cooking fire, stirring a clay pot'),'hair and beard'),
'extra-tomb-man-1':('sml_tombman1',None,'a lean wiry man about fifty-five with a short wide face, high flat cheekbones, very dark wrinkled skin, short coarse iron-grey hair and grey stubble',
  "a knee-length undyed grey-brown wool tunic with a narrow belt of worn DARK-BROWN LEATHER tied with a thong; a patched brown wool travelling mantle over one shoulder; dusty bare legs; worn leather sandals; a plain walking staff when standing",
  'wearing a grey-brown wool tunic with a leather belt and a patched brown wool mantle',dict(prop='a tall rough upright standing stone by a dirt road',seat='seated on a rock by a dirt road, drinking from a clay water jug'),'hair and stubble'),
'extra-tomb-man-2':('sml_tombman2',None,'a short plump man about thirty-eight with a round moon face, small crinkling eyes, thinning short curly black hair with a bald crown and a sparse black beard',
  "a short undyed cream wool tunic with a narrow belt of worn LEATHER tied with a thong; no mantle; bare legs and bare dusty feet",
  'wearing a short cream wool tunic with a leather belt',dict(prop='a tall rough upright standing stone by a dirt road',seat='seated on a rock by a dirt road, eating flat bread'),'hair and beard'),
'extra-bread-man':('sml_breadman',None,'a stocky man about forty with a round full-cheeked face, short cropped greying black hair receding at the temples and a short thick rounded beard',
  "a clean knee-length undyed cream wool tunic with a narrow belt of brown LEATHER tied with a thong; a clean light oatmeal wool mantle over both shoulders; leather sandals",
  'wearing a cream wool tunic with a leather belt and an oatmeal wool mantle',dict(prop='a great old oak beside a ridge road',seat='seated in the shade of an oak, breaking a round flat loaf'),'hair and beard'),
'extra-wall-man':('sml_wallman',None,'a gaunt man about thirty with a triangular face, heavy-lidded eyes, a crooked once-broken nose, black hair cropped close and a sparse scraggly chin beard',
  "a knee-length undyed brown wool tunic, worn and frayed, with a narrow belt of worn LEATHER tied with a thong; a faded grey wool mantle slung loosely over one shoulder; bare legs; worn leather sandals",
  'wearing a frayed brown wool tunic with a leather belt and a faded grey mantle',dict(prop='a low rough wall of piled fieldstones by a dirt road',seat='seated on a low fieldstone wall, legs dangling, arms folded'),'hair and beard'),
'nahash':('sml_nahash',None,None,
  "a knee-length dark brown wool tunic; over it a leather corselet covered in small overlapping perforated bronze scales laced in rows (scale armour, not plate); a short dark-red wool mantle with a fringed border over one shoulder; a plain narrow gold band around the head; a heavy plain bronze armlet on each upper arm; bare lower legs; leather sandals",
  'wearing a bronze scale corselet over a dark wool tunic, a dark-red fringed mantle, a gold headband and bronze armlets',
  dict(wall='a dark goat-hair tent',court='a dry plateau army camp of goat-hair tents',lane='a camp of goat-hair tents',hills='a dry open plateau',prop='a plain wooden stool outside a goat-hair tent',seat='seated wide-kneed on a plain wooden stool outside a goat-hair tent, forearms on his thighs'),'hair and beard'),
}
def face_from_prompt(i):
  t=open(f'{K}/ep02-faces/'+('prompt-nahash-d.txt' if i=='nahash' else f'prompt-{i}-ref-v1.txt'),encoding='utf-8').read()
  return re.search(r'CHARACTER: (.*)',t).group(1)
i=sys.argv[1]; trig,face,capface,cost,capcost,over,wet=C[i]
face=face or face_from_prompt(i)
if len(sys.argv)>2: capface=sys.argv[2]  # nahash: caption face given once his portrait is final
S={**VILLAGE,**over,'wet':wet}
d=f'{K}/ep02-sets/{i}'; os.makedirs(d,exist_ok=True)
ref=f'{i}-ref-v2.png' if i=='nahash' else f'{i}-ref-v1.png'; shutil.copy(f'{R}/{ref}',f'{d}/{ref}'); shutil.copy(f'{K}/ep02-faces/style-v2.png',f'{d}/style.png')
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
