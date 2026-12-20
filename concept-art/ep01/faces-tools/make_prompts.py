# ponytail: one header (the Q-105 Ep 2 template, Look v2 wording) + one block per character from bible/cast.
from pathlib import Path

HEAD = """The attached image (style-v2.png) shows ONLY the photographic STYLE wanted: a sharp, clear, matte frame. It is a DIFFERENT person: do not copy his face, hair, age or clothes.
Make ONE solo reference portrait of a new character for an Iron Age Bible drama (c. 1040 BCE, the land of Israel). It will be used to train a face model, so the face matters most.
STYLE: a sharp clear frame from a film, like a still from a video of a real person on a real location: real weathered skin with pores, sun damage, fine lines and slight asymmetry, matte dry skin, dry matte hair, a faint haze of air, ordinary and imperfect, unretouched, muted natural earthy colour, natural light. The face is crisp and in focus. Not glossy, not shiny, not airbrushed, not HDR, not grainy, no film grain.
FRAMING: portrait 2:3, from the knees up, the face large in frame, evenly lit by soft open-shade daylight with no hard shadow across it, nothing covering the face, looking just past the lens in a gentle three-quarter view. Alone: no other people.
CLOTHES: coarse hand-woven wool with a matte, visibly loose weave of single threads (never terry towelling, fleece or looped pile), mended and lived-in. No buttons, buckles, metal fittings, zips or trousers.
HANDS: every visible hand has one thumb and four fingers, relaxed and clearly separated (unless the character says otherwise).
BACKGROUND, softly out of focus: rough mud-plastered stone houses, low and scattered, with flat roofs of wooden beams and packed clay, or open rocky hill country with scrub oak and a few small patchy fields. Not tiled roofs, arches, glass windows, battlements, crenellated or castle walls, towers, or rows of stone terraces.
Leave out entirely: any fresh cut, wound or blood; any scar on the face; text; watermarks.
"""

LEATHER = "a belt of STIFF DARK-BROWN LEATHER: a narrow strap of thick worn hide with a cut edge, wrapped twice and tied with a short leather thong (no cloth sash, no buckle)"
BENCH = "BACKGROUND (instead of the village): the beaten-earth open place at the edge of a small unwalled southern settlement, a few low mud-brick houses with flat roofs, dry pale ground, a stone bench, out of focus. Hard sun outside; he stands in the shade of a wall, so the face is in soft open shade."
FIRE = "BACKGROUND (instead of the village): a camp by a spring below a hill town at dusk, other men's shapes out of focus far behind, a small fire glow low in the frame; the face still evenly lit by the last soft daylight."
SPRING = "BACKGROUND (instead of the village): a path down to a spring in dappled shade below a small hill town, rocks, scrub, a low rough fieldstone wall, out of focus. Late-morning daylight in open shade."
TEMPLE = "BACKGROUND (instead of the village): the open double wooden doors of a Philistine temple: thick mud-brick walls with white plaster and plain painted red and black bands, a dim hall behind, out of focus. Cool early-morning daylight on his face from the open air."
PHIL = "He is a PHILISTINE of the coastal plain, not an Israelite: CLEAN-SHAVEN (no beard, no moustache)."

C = {
"judah-elder": """CHARACTER: an elder of the tribe of Judah, a herdsman of the southern hills, about fifty-seven. Big, barrel-chested, heavy shoulders. A BROAD, BLUNT face with heavy cheekbones; small dark impatient eyes; thick bushy grey-black brows; a broad thick nose, permanently reddened at the tip by the sun; a wide mouth, open as he talks, showing a clear gap where ONE LOWER FRONT TOOTH is missing; VERY DARK, weather-blackened skin with deep lines; thick grey-black hair roughly cut at the shoulder; a heavy, untrimmed grey-black beard going grey. Huge scarred hands; an old, pale, long-healed bite scar on the back of the left hand.
COSTUME: a coarse dark goat-hair herder's cloak over a sheepskin across one shoulder; an undyed wool tunic; """ + LEATHER + """, with a shearing knife in a leather sheath at it; sandals; a heavy shepherd's staff.
POSE: standing, leaning slightly forward on the staff, mid-word, as if jabbing a point at someone.
""" + FIRE,
"ephraim-elder": """CHARACTER: an elder of the tribe of Ephraim, a well-off farmer, about fifty-five. Medium build, upright, a little soft at the middle. An OVAL, composed face with a high forehead running into a HIGH, BALD, DOMED CROWN; the remaining dark grey hair worn LONG at the back and tied at the nape; level, attentive dark brown eyes; neat grey-streaked brows; a straight medium nose; a firm, careful mouth, closed; olive skin, weathered but cared for; a full, carefully combed beard, dark streaked with grey; a SMALL PLAIN BRONZE RING in his LEFT earlobe (the right side of the picture).
COSTUME: his best undyed cream wool mantle with a few narrow dyed bands near the hem (faded red and blue), a natural fringe at each corner tied with a blue cord; a plain wool tunic; a soft cloth sash; sandals; both hands folded on top of a staff.
POSE: standing very upright and formal, listening.
""" + FIRE,
"manasseh-elder": """CHARACTER: an elder of the tribe of Manasseh, the oldest-looking man at the fire, about sixty, aged early by a hard life. Bony, a little stooped. A LONG, deeply lined face with SUNKEN cheeks; clear dark brown eyes, wet at the rims, looking down into a fire; long, unruly WHITE brows; a large, long nose; a sunken mouth with several teeth gone; olive-brown, deeply creased skin with sun spots; thin, long WHITE hair tied back; a FULL, untrimmed WHITE beard. His LEFT INDEX FINGER is missing its last joint (an old, long-healed injury); both hands rest on top of a long staff.
COSTUME: a heavy dark brown wool cloak over his best undyed mantle; a wool tunic; a cloth sash; sandals.
POSE: standing very still, leaning on the staff with both hands, eyes lowered.
""" + FIRE,
"benjamin-elder": """CHARACTER: an elder of the tribe of Benjamin, about fifty. Lean, wiry, quick. A NARROW, HOLLOW-CHEEKED, SHARP face; narrowed, watchful dark brown eyes looking off toward a road; straight dark brows; a thin, sharp, slightly hooked nose; a thin closed mouth; olive-brown sun-darkened skin; DARK hair, only a little grey, to the shoulders, held back by a PLAIN UNDYED CLOTH HEADBAND around the head; a LONG, NARROW, POINTED salt-and-pepper beard.
COSTUME: a plain undyed brown wool mantle; a wool tunic; a cloth sash with a sling of braided cord tucked into it; sandals; a staff.
POSE: standing a little apart, head turned as if at a sound in the dark.
""" + FIRE,
"southern-farmer": """CHARACTER: a poor farmer from a hamlet near Beersheba in the dry south, about forty-four; he must read as the poorest, most sun-beaten man in any frame. Wiry, ropy forearms, no spare flesh. A LONG, LEAN, HOLLOW-CHEEKED face with a strong bony nose bridge and deep lines from nose to mouth; dark brown eyes deep under the brows, narrowed against glare, with pale creases at the outer corners from squinting; HEAVY, STRAIGHT, LEVEL brows; a long, straight, bony nose; a LONG UPPER LIP; a thin, set mouth with dry cracked lips; DEEP sun-darkened brown skin; black hair going grey at the temples, cut short at the jaw, mostly under a plain undyed cloth head wrap; a short, rough, untrimmed beard, grey at the chin; a small old healed notch in the upper rim of his LEFT ear. Big-knuckled cracked hands.
COSTUME: a knee-length undyed oatmeal wool tunic hitched into a cord belt; an old undyed MID-BROWN wool mantle with a LARGE LIGHTER OATMEAL PATCH across the LEFT shoulder, sewn on with coarse visible whip-stitching; corner tassels with faded grey-blue cord; worn sandals; a plain worn staff. Dust on the hem. No dyed cloth, no jewellery.
POSE: standing, courteous, eyes a little lowered.
""" + BENCH,
"joel": """CHARACTER: Joel, the elder son of the prophet Samuel, a judge at Beersheba, about forty. Heavy, soft-bellied. A long face gone SOFT AND FLESHY: full cheeks, a double chin; deep-set, VERY DARK brown eyes, quick and sliding; dark, thick, ARCHED brows; a long, slightly aquiline nose with a SMALL BUMP on the bridge; a RAISED BROWN MOLE on the LEFT side of the nose (the right side of the picture); full lips in an easy, practised smile; olive skin, smooth, little sun; dark brown hair CUT SHORT and oiled; a full, neatly trimmed, oiled dark brown beard. Soft hands; a heavy GOLD SIGNET RING on the right hand.
COSTUME: a fine cream wool tunic; a mantle dyed DEEP MADDER RED with one narrow dark-red woven band at the hem edged by thin undyed lines; """ + LEATHER.replace("a narrow strap", "a broad strap") + """; good sandals.
POSE: standing at ease, the ringed hand raised in a small, smooth gesture.
""" + BENCH,
"abiah": """CHARACTER: Abiah, the younger son of the prophet Samuel, a judge at Beersheba, about thirty-eight. Thin, narrow-shouldered. A LONG, LEAN, NARROW face with high cheekbones and a WEAK, RECEDING CHIN; mid-brown, slightly bulging, darting eyes; thin brows raised in a permanent worried look; a straight, thin nose with no bump; small thin lips, the lower one bitten; a PROMINENT ADAM'S APPLE on a long thin neck; light olive skin with a few pock marks on the forehead; thin dark brown hair cut short and receding at the temples; a sparse, patchy, short beard.
COSTUME: a fine wool tunic; an INDIGO-BLUE wool mantle with one narrow dark-red woven band at the hem edged by thin undyed lines; a tied cloth belt with a small bronze ornament; good sandals.
POSE: standing, fidgeting with his belt, glancing sideways.
""" + BENCH,
"eli": """CHARACTER: Eli, the very old, BLIND priest of Shiloh, about ninety-five. Heavy and soft, a big belly and thick neck, broad but not tall. A BROAD, ROUND, FLESHY face with heavy jowls and a soft double chin under the beard; small, wide-set eyes under heavy drooping lids, MILKY-GREY and CLOUDED, fixed straight ahead, unseeing; sparse long white brows; a broad, fleshy, red-veined nose with a wide round tip; a full lower lip, mouth slightly open as he listens; large ears with long lobes; pale olive indoor skin with brown age spots and ONE LARGE BROWN AGE SPOT on the LEFT temple (the right side of the picture); thin, wispy white hair around a BALD crown, a fringe to the collar; a full, soft, uneven white beard to the upper chest. Puffy short-fingered hands.
COSTUME: a heavy undyed brown wool mantle with a natural fringe at each corner tied with a blue cord, over a plain greyed white linen tunic; a staff leaning beside him.
POSE: SEATED heavily on a plain heavy wooden chair with a back, head turned a little toward a sound.
BACKGROUND (instead of the village): beside an old, rough stone town gateway passage in hill country, a dirt road beyond, out of focus. Flat afternoon light.""",
"spring-girl-1": """CHARACTER: an Israelite village girl of about sixteen, coming down to a spring to draw water; she is the first to notice a tall stranger and the boldest of three friends. A heart-shaped face with wide cheekbones and a narrow chin; large, lively, dark brown eyes, frank and curious; thick dark brows; a straight nose with a slightly rounded tip; a wide mouth in a quick, open smile; warm olive skin, sun-touched; long, thick, wavy BLACK hair worn LOOSE down her back, bare-headed; slender. A real, ordinary village girl, not a model.
COSTUME: an ankle-length undyed oatmeal wool tunic with a cord belt; barefoot, wet feet and a wet hem; a few small clay beads on a cord; a clay water jar on her shoulder, steadied by one hand.
POSE: stopped on the path, turning to look at someone, half-smiling.
""" + SPRING,
"spring-girl-2": """CHARACTER: an Israelite village girl of about seventeen, coming down to a spring to draw water; the practical, sensible one of three friends. A SQUARE-JAWED, broad face with a strong straight brow line; steady, deep-set dark brown eyes; straight, heavy dark brows; a short, broad nose; a firm, full mouth, closed, a slight dry look; light-brown skin, freckled across the nose from the sun; dark brown hair in ONE THICK BRAID over her shoulder, bare-headed; sturdy, broad-shouldered. A real, ordinary village girl, not a model.
COSTUME: an ankle-length plain BROWN wool tunic with a cord belt; barefoot; no beads; a large clay water jar on her hip under one arm.
POSE: standing, the other hand on a friend's arm just out of frame, ready to move on.
""" + SPRING,
"spring-girl-3": """CHARACTER: an Israelite village girl of about fourteen, the youngest of three friends at a spring. A small, ROUND, child-soft face with full cheeks and a small round chin; wide, shy, light-brown eyes; fine, faint brows; a small upturned nose; a small mouth, lips parted as if about to speak; pale olive skin; fine, straight black hair to the shoulders, loose with a few strands in her face, bare-headed; slight and small. A real, ordinary village girl, not a model.
COSTUME: an ankle-length undyed cream wool tunic, a little too long, with a cord belt; barefoot; one dark stone bead on a cord; a small clay jug held against her chest with both arms.
POSE: standing a half-step behind, looking up at someone taller.
""" + SPRING,
"temple-servant-1": """CHARACTER: a young servant of the temple of Dagon at Ashdod, about twenty-two, come to open the temple at dawn. """ + PHIL + """ A long face with a long straight nose running almost straight from the forehead; narrow, mischievous dark eyes; thin dark brows; a wide mouth pressed tight, the corners twitching as he tries NOT to laugh; light olive-tan skin; short, thick, CURLY black hair cut close around the head; lean and long-limbed.
COSTUME: a short, wrapped undyed linen kilt to the knee with a plain tasselled edge and a narrow cloth band at the waist; a short-sleeved undyed linen tunic; barefoot. A broom of bound twigs in one hand.
POSE: standing in the open doorway, one hand on the edge of a door, shoulders shaking with held-in laughter.
""" + TEMPLE,
"temple-servant-2": """CHARACTER: an older servant of the temple of Dagon at Ashdod, about forty-five. """ + PHIL + """ A WIDE, HEAVY, SQUARE face with a broad flat chin; heavy-lidded, serious dark eyes; thick straight grey-black brows; a broad, short, slightly hooked nose; a thin, downturned mouth; olive skin with deep lines across the forehead; short grey-black hair, thinning at the crown; heavy-set, thick-armed.
COSTUME: a short, wrapped undyed linen kilt to the knee with a plain tasselled edge; a sleeveless undyed linen tunic; barefoot. A clay water jar held against his hip.
POSE: standing in the doorway, stopped short, staring ahead with a grim, shocked stillness.
""" + TEMPLE,
"southern-landowner": """CHARACTER: a rich landowner of the south near Beersheba, about fifty. Big, broad-chested, a paunch under good cloth, a heavy planted stance. A BROAD, SQUARE, HEAVY-JAWED face, firm-fleshed, not soft; dark brown, heavy-lidded, unhurried eyes; thick grey-black brows slightly drawn together; a short, broad, slightly flattened nose; a thin, compressed mouth; a THICK NECK with a deep horizontal fold; olive skin, less sun than a field worker's; IRON-GREY hair CROPPED close to the skull and oiled; a SHORT, SQUARE-TRIMMED iron-grey beard, oiled. Thick clean hands, no rings; a plain bronze armlet on the left upper arm; a small round pale old burn scar on the back of the right hand.
COSTUME: a fine cream wool tunic; an undyed mid-brown wool mantle with a woven dull OCHRE-YELLOW border; a broad wrapped belt of undyed wool; good sandals. NOTHING RED, no gold.
POSE: standing square, hands loosely clasped in front, looking calmly past the lens.
""" + BENCH,
"southern-landowner-servant": """CHARACTER: the servant of a rich southern landowner, about twenty-eight. Tall, lean, long-armed, neat. A LONG, NARROW face with a long jaw; close-set dark eyes, lowered; thin straight brows; a nose once broken and healed with a clear BEND TO THE RIGHT; a narrow closed mouth; olive-brown skin; straight black hair tied at the nape with a leather thong; a short, dark, neatly kept beard. Long hands with clean nails.
COSTUME: a clean undyed cream wool tunic to the knee; """ + LEATHER.replace("STIFF DARK-BROWN", "DARK") + """, with a small darkened leather drawstring pouch at the left hip; good plain sandals; a dark goat-hair travelling cloak folded over one arm. No dyed cloth.
POSE: standing a pace back, quiet, eyes down.
""" + BENCH,
"southern-farmer-daughter": """CHARACTER: a ten-year-old Israelite girl, a poor farmer's daughter from a hamlet in the dry south near Beersheba. A real child, not a cherub. Thin, long-legged, all elbows. A NARROW face with a child's softness only at the cheeks and a strong nose bridge; steady, serious dark brown eyes; HEAVY, STRAIGHT, LEVEL brows; a straight nose, a little long for her age; a LONG UPPER LIP; a SMALL GAP between her two upper front teeth; sun-browned skin, chapped lips, dust in the creases of her elbows; thick black hair in ONE LONG BRAID down her back tied with undyed cord, wisps loose at the temples, bare-headed; ONE DARK STONE BEAD on a cord at her throat.
COSTUME: an undyed oatmeal wool tunic to mid-calf with a visibly DARKER BAND where the hem has been let down; a cord belt; barefoot, dusty feet. A small one-handled clay jar held on her hip.
POSE: standing very straight, holding the jar, looking at something a long time.
BACKGROUND (instead of the village): a dry, stony southern hamlet with a few low flat-roofed mud-brick houses and a stone-lined well, pale loess ground, out of focus. Early-morning soft light.""",
"merab-child": """CHARACTER: Merab, a little Israelite girl of about TWO years old, a real toddler. A ROUND, full-cheeked face with a small chin and a faint dimple in it; wide AMBER-BROWN eyes; fine, arched brows set well apart; a short, small nose (no ring, no jewellery); a small soft mouth; light olive skin; dark brown, wavy, tousled toddler hair; chubby arms.
COSTUME: a small, plain undyed wool shift; barefoot.
FRAMING (instead of knees up): the whole child, seated on a woven reed mat, the face large in frame.
POSE: sitting on the mat, reaching up with one hand toward something above her, half-sleepy.
BACKGROUND (instead of the village): the earthen courtyard of a farmhouse at dusk, a clay bread oven glowing softly far behind, out of focus. Soft last daylight on her face.""",
"extra-old-witness": """CHARACTER: an old villager from a hamlet near Beersheba, a witness who worked beside a farmer's father, about seventy. Small and bent, thin. A SMALL, TRIANGULAR, very wrinkled face with a pointed chin; small, watery, pale-brown eyes deep in folds of skin; almost no brows; a short, thin, slightly crooked nose; a toothless, sunken mouth, lips parted as if he is about to speak; very dark, deeply furrowed, sun-dried skin with many sun spots; a BALD head with a few wisps of white hair above the ears; a short, thin, wispy white beard.
COSTUME: an old knee-length undyed grey-brown wool tunic, much mended, hitched into a cord belt; a thin worn oatmeal wool mantle over one shoulder; worn sandals; a crooked olive-wood stick.
POSE: standing, leaning on the stick, half a step forward, mouth just opening.
""" + BENCH,
}

here = Path(__file__).parent
for k, v in C.items():
    (here / f"prompt-{k}-ref-v1.txt").write_text(HEAD + "\n" + v.strip() + f"\n\nGenerate one image and save it in the current directory as {k}-ref-v1.png.\n", encoding="utf-8")
print(len(C), "prompts")
