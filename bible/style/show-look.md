---
id: style/show-look
type: style
scope: whole series; tuned first for Seasons 0–2 (Samuel and Saul, c. 1100–1000 BCE)
inherited_by: every image, video, restyle and upscale prompt; every map, title and lower-third
status: draft (Codex fact-check applied; Cody's decisions of 2026-12-17 and 2026-12-18 in section 10)
---

# Show look: the director of photography's rulebook

Every shot in the series inherits this file. Cast, place, people and costume entries say *what* is in front of the camera; this file says *how the camera sees it*. When a shot prompt and this file disagree, this file wins unless the shot list names the exception and the reason.

Truth tags follow `bible/_templates.md`. Style rules (lenses, grade, fonts) are production choices and carry no tag. Every historical claim behind a rule (what lamps looked like, when the wheat was cut, which dyes existed) is tagged. Staging devices we invent (a still flame, a gust of wind) are tagged `[DRAMA]`.

---

## 1. The look in one paragraph

**We are a camera crew that walked into 1050 BCE and filmed what was there.** Grounded, documentary-real Iron Age: hard sun on pale limestone, red-brown mud after the first rains, smoky rooms, chipped storage jars, faces lined by wind and work. The light is only what the world had: the sun, the moon, fire and small clay lamps. Things look *used* in proportion to how they're used: a herdsman's mantle is filthy, a festival robe or a newly woven garment is clean, and a priest's linen is washed. Nothing glows unless it is on fire. Beauty comes from real light falling on real texture, never from polish.

**The spirit to aim for** (descriptors to borrow, never names to put in a prompt):
- *The Gospel According to St. Matthew* (Pasolini, 1964): real faces, rough real locations, scripture played as something that happened to poor people in a hard landscape.
- *Andrei Rublev* (Tarkovsky, 1966): mud, weather, animals and time; history as lived-in, not staged.
- *The Revenant* (Lubezki, 2015): shot almost entirely in natural and fire light, wide lenses close to faces, weather as a character.
- *The Witch* (Blaschke, 2015) and *Barry Lyndon* (Alcott, 1975): interiors that really are as dark as firelight makes them.
- *Come and See* (Klimov, 1985): violence felt through faces and sound, not spectacle (our `[YT]` grammar, section 7).
- Photographers: Sebastião Salgado's *Genesis* (pastoral peoples and land under big weather), Josef Koudelka (people at the edge of a landscape, hard light). For the land itself, the Matson (American Colony) photographs of Palestine, c. 1898–1946, at the Library of Congress (most of the collection has no known restrictions; check each image's rights note) show terrain and light before modern building. Use them for **land and light only**: their clothing is late Ottoman and British Mandate era, and their dense stone terraces are mostly much later than our period (section 5.5).

**What we are not:**
- Hollywood epic: *Exodus: Gods and Kings*, *300*, swelling crowds of identical extras, slow-motion everything, god rays through every window.
- Bible-movie gloss: pastel robes on everyone, halos, modern keffiyehs, Renaissance-painting poses, a sandy desert behind every scene.
- **The AI-Bible slop look**: glossy over-sharpened HDR, orange-and-teal grade, plastic airbrushed skin, identical perfect teeth, symmetrical model faces, sculpted beards, marble and classical colonnades, gold everywhere, glowing eyes, lens flares, fake bokeh balls, "epic" fog, every shot at golden hour.

---

## 2. Camera language, editing and pacing

### 2.1 The virtual camera

Prompt every shot as if shot on a full-frame cinema camera with spherical prime lenses (no anamorphic flares, no oval bokeh). "35mm film still, fine natural grain" pushes the image models toward photographic realism and away from the CGI sheen. Focal lengths below are full-frame equivalents.

| Shot type | Lens | Use | Notes |
|---|---|---|---|
| Establishing / land | 24–35 mm from a real vantage point; 85–135 mm compressed for ridges and haze | Where are we, what is the ground | Camera on a real hilltop or slope, at human height. Long lenses stack ridges and show heat haze. |
| Wide (people in place) | 24–28 mm | Village life, crowds, the sanctuary courtyard | Keep verticals straight; the wide is close to people, not far from them. |
| Medium / walk-and-talk | 35 mm | The default lens of the show | Waist-up, environment readable behind. |
| Medium close | 50 mm | Dialogue, listening, decisions | Eyes on the upper third. |
| Close-up | 85 mm | Faces at peak beats: the call, the verdict, the grief | Only for beats that earn it. |
| Insert / evidence | 50–100 mm macro | Hands, tools, a sling pouch, a scale and weights, a lamp wick, a seal | Explains things the narration names. |
| Observational long lens | 135–200 mm | Watching from a distance: armies on a ridge, a runner on the road, aftermath | The `[YT]` distance lens. Heat shimmer welcome. |

### 2.2 Camera height and angle

- Default: **eye level of a standing adult, about 1.5 m.** We are a person in the scene.
- Children's scenes (Samuel at Shiloh): drop to the child's eye height.
- Low angle only for power that the text gives a person, and sparingly: Saul head and shoulders above the people [DOC: 1 Sam 9:2; 10:23]. Never as a default "epic" angle.
- High angle from a real place someone could stand (a roof, a wall, a ridge, a tell), or a crane rise up to about roof or wall height (6–8 m). **No drone shots inside the story.** True aerials belong to the map layer (section 8), where they are clearly maps.
- Never a Dutch angle as decoration. One permitted use: Saul's torment under the evil spirit [DOC: 1 Sam 16:14], and even then barely.

### 2.3 Movement

**Cody's direction (2026-12-17): dynamic and cinematic, never choppy, never amateur.** The camera moves most of the time, and every move has a reason (2.7). The tools set limits: Wan 2.2 has the best image quality but the weakest camera direction of the open models tested (tools report). So precise moves come from Blender camera paths and first/last-frame control, not from hoping a text prompt lands.
- **Motivated movement is the default:** drift, push, pull, track, follow, crane, tilt, pan, each tied to what the shot is about (table in 2.7).
- **Within one generated clip, one move**, at a steady speed. Complex moves (a track that turns into a crane) are built from chained clips or a Blender camera path (2.7).
- **Locked-off is for stillness that means something:** God scenes, verdicts, grief, a held reaction. There, stillness is the effect.
- Handheld only for chaos: battle, panic, the panic in the Philistine camp [DOC: 1 Sam 14:15–20]. Subtle sway, not shaky-cam.
- Every video shot starts from an approved still (image-to-video), never text-to-video (tools report).
- **Clip unit: 81 frames at 16 fps = 5 s** (Wan 2.2 I2V-A14B reference). Frame count always travels with its frame rate: 81 frames played at 24 fps is only 3.4 s and plays too fast. Conform to the 24 fps timeline by frame interpolation, not by retiming. (The TI2V-5B model is 121 frames at 24 fps.) Longer moments are built from cuts, not longer generations.
- **No slow motion as style.** Real-time only. An exception needs a reason in the shot list.

### 2.4 Aspect ratio and frame

- **Master: 16:9.** Stills generated at about 1920×1080, video at 1280×720 (finals) or 832×480 (drafts, Wan's native 480p), upscaled to 3840×2160 (section 9.6).
- **9:16 clips are cut from the 4K master.** A full-height 9:16 crop of a 3840×2160 frame is 1215×2160, enough for a 1080×1920 deliverable.
- **The V-safe column:** in any shot that the shot list marks `V-SAFE` (every shot likely to become a clip), keep the subject's face and the action inside the **centre 32% of the frame width**, the area a 9:16 crop keeps. Compose the wide with its point of interest there and let the land fill the wings.
- If a clip moment can't live in the centre column (two people far apart, a wide landscape), **regenerate it native at 720×1280** from the same still references rather than crop badly. Mark it `V-NATIVE`.
- On-screen text in 9:16 sits in the middle band, clear of the top 15% and bottom 25% that platform UI covers.

### 2.5 Depth of field

- Moderate. Wides and establishing shots are deep: the land is the story.
- Mediums at a natural f/2.8–4 look: the background soft but readable.
- Close-ups may go shallower, but never the smeared creamy background of a portrait app. If you can't tell where the person is standing, the background is too soft.
- Night and lamp-lit interiors fall off into real darkness, not blur.

### 2.6 Shot grammar for narration-led storytelling

Cody's voice carries the episode; the picture has to support it, not compete with it.
- **One idea per shot.** If the narration says "the lamp of God had not yet gone out", the picture is the lamp.
- **Shot length follows the rhythm table in 2.9**: under narration, most shots run 6–10 s and move.
- **The sequence pattern:** establish the place (wide), find the person (medium), show what they do with their hands (insert), land the beat on the face (close-up), then let the land breathe (wide or long lens) before the next movement.
- **Faces carry the 20% of dialogue.** When an AI character voice speaks, hold a 50 or 85 mm shot on the speaker; when the narrator paraphrases, cut away to hands, place or listener.
- **Show the evidence plainly.** When narration cites a real artifact or site (the ʿIzbet Sartah ostracon, Medinet Habu, Tel Shiloh today), use a licensed or public-domain **real photograph**, labelled. Never generate an AI image of a real artifact and present it as a photo. A reconstruction is labelled as one.
- **The picture never puts words in the text's mouth.** A staging device (a still flame, a gust of wind) is `[DRAMA]`; the narration keeps the verse's own wording over it.
- Repeating coverage: every recurring place gets a fixed establishing angle (from its place entry's film-set notes) used every episode, like a sitcom exterior, so the audience learns the geography.

### 2.7 Not choppy: flowing shots from 5-second clips

**The problem.** AI video comes in clips of about 5 seconds, so most AI channels cut every 5 seconds whatever the story needs. Every clip starts still, does one random move and settles, and nothing connects to the next. That's what reads as "chopped up" and amateur. **The rule: the edit decides shot length, not the generator.** A shot lasts as long as its beat needs, and long shots are built from several clips.

**Ways to build a long, flowing shot**, best first:
1. **Blender camera path + VACE restyle** (sets and landscapes). Design the move in Blender at real scale (a track along the sanctuary wall, a crane up from the threshing floor to the valley), render it as one long depth + line pass, then restyle it in overlapping 81-frame windows, feeding the same location reference stills to every window. Blender holds the path and the geometry far better than a text prompt can, but VACE is still generating, so framing and shapes can drift: check each window against the Blender render. The stock ComfyUI VACE node takes one control video, so depth and line together need a combined control pass or a custom workflow (verify). Best for crane, track and reveal moves.
2. **Keyframe chain with first/last-frame control** (people and action). Generate the keyframe stills first (A, B, C) with the same character LoRA, references and wording, then generate A→B and B→C with Wan 2.2's first-last-frame mode. Each clip is steered to end on the frame the next one starts from, so the move carries across the join. It is close, not pixel-exact: check every join, drop the duplicated boundary frame, and smooth any speed change in the edit. Design keyframes as a sequence: same lens, same light, the camera a step further along the move in each.
3. **Last-frame continuation** (fastest). Feed the last frame of clip 1 as the first frame of clip 2. Colour, face and detail drift a little at every hop, so **two hops at most**, then return to an approved still. Colour-match the joins in the grade.
4. **Camera-control models** for moves the prompt can't hold: Wan 2.2's camera-control variant, or LTX-2.5 on a rented GPU for sweeping moves (it led one September 2026 comparison on camera direction: tools report; Lightricks documents 32 GB VRAM as the minimum, against 16 GB in the tools report, so rent a card with 32 GB or more). Test both before relying on them (verify).

**Hiding the joins:**
- **Constant speed:** the same speed words in every segment's prompt ("very slow, steady"); retime in the edit so the speed matches across the join.
- **Trim the settle:** where playback shows a clip easing in or out of its motion, trim the settling frames (often around half a second) so the cut happens *inside* movement. Don't trim blindly: in a first/last-frame chain the end frames are the conditioned keyframes.
- **Join on an occluder:** a figure crossing close to the lens, a pillar or tree trunk passing in the foreground, a gust of dust or smoke. The join hides behind it.
- **Short overlap dissolve** (4–8 frames) at a join, only where both sides line up closely.

**Motivated moves (what each is for):**

| Move | Motivation | Use |
|---|---|---|
| **Drift** (very slow float, barely noticed) | Keeps narration shots alive | The default under narration; feels cinematic without calling attention |
| **Slow push-in** | Something is being understood; tension rising | The call, a verdict, a betrayal, a decision |
| **Pull-out / reveal** | Isolation, consequence, what's around | Saul alone after the rejection; the army behind the ridge |
| **Lateral track** | Moving with life; parallax | Past villagers at work; along a wall or a line of men |
| **Follow** (behind or beside) | We go where a person goes | A runner on the road, Samuel walking to Ramah, the boy to Eli's bed |
| **Crane / rise** (to roof height) | From the person to the land, from the intimate to scale | Ends of scenes; transitions (2.11) |
| **Tilt** | Ground to sky, or up a wall or a man | Storm building; looking up at Goliath (once) |
| **Pan** | Following action; scanning a landscape | Slow, never whip |
| **Handheld** | Chaos | Battle, panic only |
| **Arc / orbit** | A still subject at a peak beat | Rare; via Blender + VACE only |

**Foreground parallax** is what makes a move feel like a film: put something near the lens (an olive branch, a doorframe, a shoulder, a jar) and move past it. Ask for it in the still ("olive branch out of focus in the near foreground").

**Never:** a zoom on a still image (the "Ken Burns" push on a photo is the clearest amateur tell), a different random move on every clip, snap zooms, spins, moves that start and stop without a reason, a move that fights the action's direction.

**When a hard cut is right:**
- A change of place or time that's *meant* to jolt (feast to battlefield, prayer to massacre).
- Consequence and shock: in `[YT]`, the cut *is* the blow (section 7).
- Action and dialogue: cut on the motion (a turn, a rise, a swing) or on a look (cut to what the person sees).
- Smash cut to silence after noise.
- Inside a sequence, cuts are clean and on motion. The flow comes from movement within shots and sound across the cuts, not from avoiding cuts.

**Screen direction:** keep the 180° line inside a scene; once a side is set it never flips. Where the real geography allows, set sides by the map with the camera facing north: the coast and Philistia to screen left, the Jordan to screen right, so the maps and the drama agree.

### 2.8 Holds: fewer, longer

- Story beats get **long holds: 8–20 s.** The call, the verdict, the grief, the decision.
- A long hold works when **something changes inside it**: a slow push, light shifting, a face changing, a sound arriving. A hold where nothing changes is dead air.
- A shot is cut when it has said its piece, not when the clip runs out.

### 2.9 Editing rhythm

Average shot length (ASL) targets by scene type:

| Scene type | Average shot length | Notes |
|---|---|---|
| Narration / exposition | 6–10 s | Moving shots (drift, track); cut at the end of a narration phrase or on the key word |
| Establishing a place | 8–15 s | One long move, often a chained one |
| Dialogue (AI voices) | 4–8 s | Speaker and listener; cut on the look |
| Quiet / emotional / God | 10–25 s | Holds (2.8) |
| Tension build | 8 s shortening toward the beat | The rhythm itself speeds up, then stops dead |
| Action / battle | 1.5–3 s in bursts | Each burst broken by one long held wide so the geography is clear |
| Montage (journeys, seasons, years) | 2–4 s, on the music | |

- **Vary the rhythm**: long, long, short-short-short, long. Never more than about a minute at one rhythm. After a fast stretch, give a long hold; after a slow stretch, a sharp change.
- **J and L cuts everywhere.** Sound leads the picture: we hear the next scene (rain, a crowd, a horn) 0.5–2 s before we see it (J cut), or a voice carries over the new picture (L cut). Narration rarely starts exactly on a cut. Picture and sound cut at the same frame only for effect.
- **Match cuts** (shape, motion, sound) are the show's signature transitions: 1–3 an episode, so they stay special (examples in 2.11).
- **Cut on motion** to hide cuts inside the action: a hand rises in one shot and finishes rising in the next.

### 2.10 Not too sharp: a filmic image

**Motion review for every episode.** Preserve the original rendered frames. Compare the source, the frame-rate conversion and the final encoded cut at normal speed and frame by frame around contact, occlusion and head turns. Check hair against sky, noses against walls, finger gaps, moving cloth and background walkers. Watch for regular ripples in hair, doubled silhouettes, blocks and repeated poses. Reject broken anatomy or unstable detail before softening. A defect visible in the source calls for a different take, shorter edit or rerender. A defect introduced during conversion calls for changing that pass. Check shots separately so filtering never crosses a cut.

The Beersheba test caught a split hand during withdrawal and a ragged profile after interpolation. A native-rate review is useful to isolate that failure. For fast inserts, cut into movement and out on release when the story allows. For delivery, prefer genuine frames at the timeline rate where available. Compare the conversion below against the original. Avoid adding blur twice.

[Directional finish](../../tools/motion_finish.py) is an optional test for over-sharp native footage. **Test only:** Look v2 (9.8) keeps final images sharp, with no softening blur. It uses only the current frame’s colors, limits blur at uncertain edges and adds gentle optical softness. Use one call per shot. [Motion review](../../tools/motion_review.py) checks timing, flags near repeats and makes inspection strips. It cannot certify fingers, skin, lips or acting. Save a passing comparison with the take, frame rate, cut boundaries, finish settings and remaining issues before adopting defaults.

The AI look is too crisp: every hair, stone and pore at the same razor sharpness, then made worse by upscaler "crunch". Film is softer, and that softness reads as real and expensive.

- **In prompts:** "soft natural lens rendering, gentle focus falloff, 35mm film". **Never** write "ultra sharp", "8k", "hyperdetailed", "highly detailed", "sharp focus" or "masterpiece".
- **Lens character:** slightly softer edges and corners, gentle vignette, natural depth of field (2.5). No artificial bokeh.
- **Motion blur at a 180° shutter feel:** generate at 16 fps, interpolate to 48 fps (RIFE or GIMM-VFI in ComfyUI, 3×), then blend each pair of frames down to 24 fps. This *approximates* film blur with two samples; fast motion can show doubled edges, so on fast shots use more samples (interpolate higher and blend more frames) or motion-vector blur. Never sharp, strobing motion.
- **Highlight roll-off:** highlights ease into white (film shoulder), never clip with hard edges.
- **Halation:** a faint warm red-orange glow around the hardest highlights (lamp flames, sun on a limestone edge). Subtle: noticed only if it's taken away.
- **Grain:** fine to medium 35mm grain on everything, added last. YouTube's compression smears very fine grain, so judge grain on a YouTube test upload, not only on the timeline.
- **No sharpening anywhere in the chain.** If an image needs sharpening, regenerate it.
- Upscale and grade settings: 9.6.

### 2.11 Scene transitions: smooth moves between scenes, places and times

Cody's direction: smooth transitions between scenes. **A transition is planned in the shot list and built at generation time, not patched in the edit.** Every scene change in the shot list names its transition type and the last frame of the outgoing shot and the first frame of the incoming shot.

**The transition toolkit**, most used first:

1. **Sound and narration lead in** (J cut). The next scene's sound arrives first: the rain, the bleat of the flock, the Philistine camp's noise, Cody's next line, then the picture follows. This is the default transition and it is nearly invisible.
2. **Sound carries out** (L cut). The last scene's sound (a lament, the fire, a voice) holds over the first picture of the next. Good after a big moment: the grief continues over the empty landscape.
3. **The camera move that exits and enters.** The outgoing shot's move ends on something neutral (sky, a wall, a dark doorway, a passing foreground); the incoming shot starts on something matching and moves out of it. Examples: crane up from Shiloh to the sky → tilt down from a matching sky onto Ramah; push into the darkness of a doorway → pull out of darkness into a lamp-lit room elsewhere; track behind a tree trunk → emerge from behind a different trunk.
4. **Match cut on shape:** the round lamp bowl → the full moon; the circle of the threshing floor → the circle of the sling's swing; smoke from the sanctuary altar → smoke from the burning camp.
5. **Match cut on motion:** a hand raising the horn of oil → a hand raising a sword; a runner's stride → the next runner; a cloak swung on → a banner (or cloth) unfurling.
6. **Match cut on sound:** thunder → a hammer on the anvil; a shout → a ram's horn; the lamp's hiss → wind.
7. **Light and time bridges:** the same place across time with the light changing (dusk to night to dawn) in one slow dissolve or one locked-off shot; or cut from a sunset in one place to the sunrise in another, the sun at the same position in frame.
8. **Map moves between places.** The camera rises out of the live-action land into the map (the matching hillshade view from the same direction), travels the route along the real terrain, and descends into the next place's establishing shot from the same angle (section 8.3). Built from the atlas terrain and rendered as HyperFrames map animations; the live-action shots on either side are generated to match the map's camera angle and the episode's light.
9. **Dissolves, sparingly**: only for time passing (seasons, years, a night going by), 1–2 s, a few per episode at most.
10. **Fade to black**: for act ends and after deaths, with sound running out over the black. Fade up from black to open an act.

**Planning transitions at generation time:**
- **Write the handoff into the shot list:** `OUT: crane up to sky, clouds moving left · IN: tilt down from matching sky, clouds moving left`. Both shots are generated with that in mind.
- **Generate the pair together:** make the incoming shot's first keyframe from the outgoing shot's last frame (same composition and colour), then let the new scene take over through first/last-frame control (2.7). For a match cut, generate both keyframes as a pair with the shape at the same size and position in frame.
- **Match the movement:** if the outgoing shot moves right at a given speed, the incoming one starts moving right at that speed.
- **Match the light and colour:** the exit frame and the entry frame have similar brightness and colour temperature, even if the places differ, so the eye doesn't jump.
- **Keep the eye where it is:** the point of interest at the end of the outgoing shot sits in the same part of the frame as the point of interest at the start of the incoming one.
- **Give every scene a clean exit and entry**: generate an extra 1–2 s at both ends of scene-ending and scene-opening shots for room to make the transition.

**Avoid:** wipes, spins, page turns, cube or 3D transitions, zoom-blur and whip-pan transitions made in the edit, glitch effects, light leaks, film-burn overlays, flash-to-white, "dip to colour", and hard jumps between unrelated shots with no sound or motion to link them.

### 2.12 What holds viewers (long-form YouTube craft)

- **Cold open (first 30–90 s):** open on the most gripping moment of the episode, or the question it answers, in `[YT]`-safe form; title card after the hook lands. **The first 7 seconds:** one striking image and one line that raises a question (no gore: charter).
- **Open loops:** raise a question early and pay it off later; keep at least one question open at all times. Each act ends on a turn or an unanswered question.
- **A visual change every 20–40 seconds:** a new place, a new scale, a new light or time, a map, a real-artifact photo, a reveal. Never 40 seconds of the same room at the same size.
- **Progressions:** enter new places establishing → medium → close; leave scenes close → wide (the pull-out that shows where we are and how small the person is).
- **Reveals:** withhold, then show: a pull-out, a rise over a ridge to see the army, a rack of focus, a door opening.
- **Scale shots:** a lone figure on a ridge, one runner on a long road, Saul small in a huge landscape. At least one an act.
- **Silence before the big moment:** 1–3 s with the music out and ambience low before the blow, the voice, the verdict.
- **Sound design is half the picture.** Layers: ambience (wind, insects, birds, distant flocks and dogs), foley (cloth, sandals on stone, grinding, fire), and the specific sounds of the story. Build it scene by scene: Wan clips come silent, and audio that LTX-2.5 generates with its picture is a draft at best.
- **Music:** licensed library music plus a few custom cues; no AI music for now (10.1). A score that swells under narration, hits on reveals and drops out for silence. **Not wall-to-wall**: let whole stretches play on sound alone. No generic trailer "braams" or stock epic choirs. Instruments the text names give the score its colour: lyre (*kinnor*), a plucked string instrument traditionally translated harp or psaltery (*nevel*, exact form disputed), frame drum (*tof*) and pipe (*halil*) with the band of prophets [DOC: 1 Sam 10:5], and the horn (*shofar*) Saul has blown to call Israel out [DOC: 1 Sam 13:3–4]. Use them as colour, not as a reconstruction of real ancient music, which is unknown [PLAUS].
- **Chapters:** 4–6 acts per episode as YouTube chapters, each act ending on an open question.

### 2.13 Reference films and series (what to take from each)

| Reference | Take |
|---|---|
| ***The Revenant* (2015): the main look target (E01-78)** | Natural light only, the camera moving with people at their height, weather, breath and dirt. Not its gore |
| ***The Nativity Story* (2006): the daily-life target (E01-78)** | Work, food, animals and family filling the frame. Not its first-century dress or buildings |
| *Lawrence of Arabia* (1962) | Scale: lone figures in vast land, patience, and one of cinema's most famous match cuts (the match blown out → desert sunrise) |
| *Dune* (2021) and *Dune: Part Two* (2024) | A soft, filmic finish on a digital image; scale; silence before big moments; sound design carrying the story |
| *The Assassination of Jesse James by the Coward Robert Ford* (2007) | Soft edges, lamp-lit interiors, melancholy holds, landscape passing behind people |
| *The Revenant* (2015) and *Children of Men* (2006) | Long flowing takes that move with the action: the model for chained shots |
| *No Country for Old Men* (2007) | Tension from silence and sound, almost no score |
| *Shōgun* (FX, 2024) | A period series that is patient and gripping across many episodes; ritual, varied rhythm, a real culture played straight |
| *Chernobyl* (HBO, 2019) | Dread through sound and restraint; horror through reactions |
| *Planet Earth II* (BBC, 2016) | The closest model for narration-led film: moving camera, scale reveals, music hits timed to the story |
| *The Civil War* (Ken Burns, 1990) | Narration and sound can hold viewers for hours. Take the voice, not the endless zoom on stills |

**What the amateur AI look does wrong:** cuts every clip at 5 s; a slow zoom on everything; random moves with no reason; clips that start and stop dead; every image razor-sharp and over-detailed; plastic faces that morph between shots; no continuity of light, direction or costume; stock epic music wall to wall with no sound design; crossfades and flashy transitions between unrelated shots; no rhythm change, so the whole video feels the same speed.

---

## 3. Light

### 3.1 Sources

**Only sources that existed:** sun, sky, moon and stars; open fire; hearths and ovens; torches; small clay oil lamps; the glow of a furnace or kiln. No unmotivated rim light, no fill from nowhere, no beauty lighting.

Period facts behind the sources:
- **Lamps: a wheel-made open clay bowl with the rim pinched or folded to form a wick channel**, burning oil (olive oil is the default), giving a small, low, flickering flame [PLAUS: Iron Age lamp typology]. For Iron I, a plain base, not the high pedestal or thick disc base common later in Iron II. **Not** the closed round Roman or Herodian lamp with a filling hole, and never a glass chimney. Metal lamps existed but were exceptional [PLAUS: rare bronze examples].
- **No recognizable wax or tallow candles.** We have no secure evidence of wick-core candles in Iron I Levantine homes or sanctuaries [PLAUS: absence of evidence; lamp typology]. Where the KJV says "candle", the Hebrew *ner* means an oil lamp (e.g. Job 29:3, Prov 20:27).
- **Torches exist:** Gideon's men carry torches hidden in jars [DOC: Judg 7:16, 20]; Samson ties torches between pairs of foxes [DOC: Judg 15:4–5].
- **Glass:** no glazed windows, glass lanterns, drinking glasses or bottles. Small glass beads and inlays did exist as luxuries [PLAUS: Iron I glass from Tel Dor].
- **The "lamp of God"** at Shiloh had not yet gone out when Samuel was called [DOC: 1 Sam 3:3]. The tabernacle law has the lamps tended from evening to morning [DOC: Exod 27:20–21; Lev 24:2–4]; that the call came toward dawn is a reasonable inference, not a statement [PLAUS]. 1 Samuel doesn't describe the lamp's form. Exodus prescribes a lampstand with seven lamps [DOC: Exod 25:31–40]. **Never the Arch of Titus menorah** (a Roman-era image a thousand years later). **Decided: simple lamp bowls on a stand** (10.1).

### 3.2 The land and the sun

The hill country sits about 31.5–32.5° N [PLAUS: modern geography]. At local solar noon the sun stands about **82° high at midsummer, 58° at the equinoxes and 34° at midwinter** (computed for c. 1050 BCE) [PLAUS: solar geometry]. Summer noon is a hard flat top-light with short black shadows under brows and in eye sockets; winter light is lower, longer and warmer all day.

- **Sun direction moves with the season.** Due east and west only at the equinoxes. At the summer solstice the sun rises about 28° north of east (azimuth ~62°) and sets about 28° north of west (~298°); at the winter solstice it rises ~118° and sets ~242° [PLAUS: solar geometry, level horizon]. Blender sun positions use the episode's month.
- **Skylines:** eastward from the central ridge the horizon is the Transjordanian plateau (Gilead in the north, Moab opposite Judah), often hidden by nearer ridges; westward, the coastal haze. The west slopes catch the evening sun; the east slopes fall into the rain-shadow wilderness [PLAUS: modern geography].
- **Golden hour is a seasoning, not the meal.** At most one golden-hour sequence per episode, and only when the story is set then.
- **Noon is honest.** Use it. People rested in shade at midday; show shade as deep and cool, the world outside it bleached.
- **Dew:** real, but varied: heavier near the coast and on west-facing ground, lighter in the high hills and very light on the east slopes [PLAUS: modern climatology]. Use it selectively on dawn shots; by late summer most grass is dry. (Gideon's fleece [Judg 6:36–40] is a sign, not evidence for how much dew there usually was.)

### 3.3 Seasons (light, ground and colour)

The farming year's order is set by the text and by the Gezer Calendar, an inscription conventionally dated to the 10th century BCE that lists the agricultural seasons in sequence [DOC: Gezer Calendar for its sequence; PLAUS: applying it to an 11th-century hill village and to modern months]. Harvests shift by weeks with elevation and the year's rain: Beth-shemesh in the foothills cuts its wheat before Shiloh or Bethlehem [PLAUS]. Every episode's shot list names its month.

| Season | Months (approx.) | Light and sky | Ground | Story anchors |
|---|---|---|---|---|
| Early rains | Oct–Nov | First storms after a dry summer; dramatic cloud, rain curtains | Dust turns to red-brown mud; ploughing; olive harvest [PLAUS] | — |
| Winter | Dec–Feb | Low sun, grey overcast days, cold wind | Green shoots, running wadis, mud on everything, people wrapped in mantles. Snow is possible in the high hills: modern Jerusalem gets settling snow about five or six times a decade, rarely lower down [PLAUS: modern climatology] | Benaiah kills a lion in a pit on a snowy day [DOC: 2 Sam 23:20] |
| Spring / latter rains | Mar–Apr | Clear washed air after showers; the brief green peak; wildflowers | Barley ripens; flocks on green pasture | Barley harvest begins [DOC: Ruth 1:22], then wheat follows [DOC: Ruth 2:23] |
| Early summer | May–Jun | Rain becomes rare; sky goes white-blue and hazy | Wheat harvest; threshing floors in use; chaff in the air | Beth-shemesh reaping wheat when the Ark returns [DOC: 1 Sam 6:13]; Samuel calls down thunder and rain at wheat harvest as a sign [DOC: 1 Sam 12:17–18]; rain then is out of season [PLAUS: climatology] |
| Summer | Jun–Sep | Hard, hazy, dusty; rain is exceptional, not impossible (early storms in late September) | Gold-grey stubble, dust, grapes and figs ripen; vintage | — |
| Sharav (hot dry spells) | spring and autumn | Hot dry air, often on east or south winds off the desert; sky goes pale ochre-grey, the sun a dull disc, everything dusty | Wilted plants, tempers short | A scorching east wind [DOC: Hos 13:15; Jonah 4:8] |

### 3.4 Night

- Night is **dark**. Most of the frame may be black. That is correct.
- **No blue night.** Do not grade night teal or blue "day-for-night". Moonlight reads as a low, slightly cool silver-grey on stone and faces, nothing more. Fire is the warm key, always.
- Full moon gives readable silhouettes of ridges and walls; a new-moon night is fire-only. The shot list states the moon phase when the scene is outdoors.
- Stars: a real dark-sky Milky Way is allowed (no light pollution existed), but not as a postcard; keep it dim and grain-textured.
- Night and dawn attacks are lit by first light or fire, never by invisible sources. Saul strikes Ammon in the morning watch and fights on into the heat of the day [DOC: 1 Sam 11:11].

### 3.5 Interiors

- **The doorway and the courtyard are the key light by day.** Enclosed rooms are dim; back rooms near-black; faces lit from one side. Window size and how much of a central space was roofed are not known from excavated floor plans and may vary house to house [PLAUS: pillared house excavations; reconstruction]. The pillared "four-room" house is the common type, not the only one (the building-kit layer owns house plans).
- **Lamp-lit night interiors:** one or two lamp flames; faces lit from below and the side, warm, with the rest of the room falling into brown-black. Expose for the face nearest the lamp and let the rest go.
- **Hearth and smoke:** cooking often happened in courtyards and outside [PLAUS: domestic excavations]. When the fire is indoors, the room hazes and catches the door light, and old beams darken. Don't make every ceiling soot-black; a burned-black room is a destruction layer, not a home.
- **Tents:** Israelite farmers lived in houses; "every man to his tent" [1 Sam 4:10; 13:2] is an idiom for going home and does not show tents. Dark goat-hair tents (goat hair is known from the tabernacle's curtains [DOC: Exod 26:7]) belong to herders on the move, desert camps and army camps [PLAUS: analogy]. Inside, they're dark, with light leaking through the weave and the open side.

---

## 4. Colour

### 4.1 The grade

- **Natural, slightly warm, moderately low saturation, true blacks.** The image should look like well-exposed colour negative film printed with care, not like a phone HDR.
- **No orange-and-teal split.** Shadows stay neutral to warm-brown, never cyan. Skies are pale blue, white-blue or dust-grey, not electric.
- **Highlights roll off softly** (film shoulder); limestone in noon sun may bloom slightly but never clip to a flat white with halos.
- **Grain:** fine, even film grain on everything, added **after** the upscale (section 9.6). Softness, halation and motion blur: 2.10.
- **One grade per era, small shifts per people** (4.2, 4.3). A scene's grade does not change for mood; the light changes.

### 4.2 Palette per era

| Era | Palette | Why |
|---|---|---|
| **Seasons 0–2, Samuel to Saul (Iron I)** | Limestone grey-cream, terra rossa red-brown, olive grey-green, oak and terebinth dark green, undyed wool cream/brown/black, smoke brown; dull bronze tools and weapons; dyed red and blue as accents | Small hill villages, local production, little luxury [PLAUS: era-context §6.1]. Bronze is everyday metal, not luxury; gold appears as personal jewellery and booty [DOC: Judg 8:24–26] |
| Seasons 3–5, David and Solomon (Iron IIA, conventional chronology) | Same land, plus more dressed stone, cedar, more and brighter dyed textile at court, monumental bronze and gold concentrated in palace and temple | Royal wealth and trade [DOC: 1 Kgs 5–7]. The Iron I/IIA line is debated, so **don't swap the whole material world when David is crowned**: change it gradually [PLAUS: era-context §1.3, §6.1] |
| Later seasons | Set per season in its own style supplement: Samaria ivory and court colour, the Assyrian reliefs' world, Babylon's glazed-brick blue (final era only) | era-context §6.11 |

### 4.3 Palette per people (Samuel–Saul era)

- **Israelite hill country:** pale limestone outcrops and fieldstone walls, red-brown terra rossa soil in small fields and cleared plots, grey-green olive, scrub oak and terebinth, wheat-gold in early summer, smoke. Mostly undyed wool and linen; dyed colour is a status marker or a special-occasion detail. (Samuel's yearly little robe from Hannah [DOC: 1 Sam 2:19] gets a coloured border as a `[DRAMA]` costume choice; the verse gives no colour.)
- **Philistine coast and Shephelah edge:** sandy and reddish coastal soils, kurkar sandstone, mudbrick, wide flat light, a sea haze on the horizon [PLAUS: modern geography]. Their tell-tale object colour is **Philistine Bichrome pottery: red and black (or dark brown) paint on a white or cream slip** [PLAUS: Iron I Philistine pottery at Ashdod, Ekron, Gath, Ashkelon]. Put it on **serving and display vessels** (bowls, kraters, jugs) so the audience knows they are on the coast before anyone speaks; cooking pots and storage jars stay plain. Bichrome is one phase; by Saul's time it sits alongside later and plainer styles, and it travelled beyond Philistia too. Don't paint house walls to match; nothing shows they were. More access to imported and specialist textile is plausible but poorly known [PLAUS]. The upright "feathered" headgear from Medinet Habu is an Egyptian picture of Sea Peoples a century and more earlier [DOC: Medinet Habu reliefs, early 12th c.]; it's not the everyday dress of every Philistine in 1050 (the peoples file decides).
- **Amalek and the southern desert edge:** loess dust, dark tents, pale glare, camels where the text puts them [DOC: 1 Sam 15:3; 27:9; 30:17].
- The peoples files (`bible/peoples/`) own the costume detail; this file owns only how those colours sit in the frame.

### 4.4 How dyed textiles read

- Dyed colours existed: plant-dyed red (madder) and blue (indigotin, likely from woad) in textiles from Timna in the late second and early first millennium BCE, and true shellfish purple directly dated to about 1000 BCE [PLAUS: Timna textile studies, Sukenik et al. 2017, 2021]. Timna is a southern mining site with unusual preservation, so it shows what was *possible*, not how common colour was in hill villages. The text names purple garments [DOC: Judg 8:26], dyed and embroidered spoil [DOC: Judg 5:30] and Tamar's distinctive royal robe (its exact meaning debated) [DOC: 2 Sam 13:18].
- **Natural dyes, not synthetic ones.** Madder runs from brick-red to strong red; indigo from pale slate to deep, saturated blue; shellfish purple is deep red-violet and very lightfast. How bright depends on the dye bath and how new the cloth is. **A new, well-dyed elite garment can be vivid.** What we never see is the flat, uniform, electric look of modern synthetic dye. Working clothes that are dyed fade unevenly in the sun, lighter on shoulders and upward folds.
- Default: dyed colour mostly as **bands, borders and stripes** woven into cream or brown cloth; whole dyed garments for the wealthy and for special occasions [PLAUS: Timna banded textiles; era-context §6.6].
- Wool reads matte and fuzzy with visible weave; linen reads crisp, slightly sheened, wrinkled, and can be clean and pale (Samuel's linen ephod [DOC: 1 Sam 2:18]). Nothing reads as satin, silk or polyester.

### 4.5 Skin

- **Levantine range, with variety within every group:** olive to light-brown to deep brown, sun-darkened on faces, necks, forearms and hands; paler where clothing covers [PLAUS: ancient DNA shows a mixed, varied regional population (Agranat-Tamir et al. 2020; Feldman et al. 2019); it can't give the skin tone of any one village or person].
- **No default pale European skin, no orange spray tan, no airbrush.** Pores, sun spots, broken capillaries, scars, peeling sunburn on noses in summer.
- Skin tones are protected in the grade: the warm push never turns faces orange; the neutral shadows never turn them grey-green.
- Reliefs and paintings use stylized colour and face conventions; they don't settle any individual's complexion, features or ethnicity [PLAUS: era-context §6.6 caution].

---

## 5. Texture and realism

### 5.1 The lived-in checklist (every frame)

Before a still is approved, it passes all of these. **Wear follows the person and the moment**: work, poverty, travel and battle add dirt; washing, festivals, anointing, new cloth and sanctuary service take it away [DOC: Ruth 3:3; 2 Sam 12:20 washing, anointing, changing clothes].

- [ ] **Dirt where it belongs:** where people touch, sit, walk and work: hems, knees, feet, door jambs, lower walls. Dust in summer, mud in winter. A priest at the altar or a bride is clean.
- [ ] **Wear on the working things:** frayed hems and patches on everyday clothes, worn sandal straps, chipped pottery, smoke-blackened cooking pots, hand-polished tool handles. A new cart [DOC: 1 Sam 6:7] or a new robe looks new.
- [ ] **Sweat** in heat and work: damp patches at the back and armpits, shine on foreheads, not oiled-bodybuilder gloss.
- [ ] **Teeth:** natural, not cosmetic. Young people can have full, naturally off-white teeth; wear, chips, stains and gaps grow with age. Heavy wear among older adults is plausible from gritty, coarse food [PLAUS: ancient Near Eastern dental studies]. Never white, even, veneer-perfect teeth.
- [ ] **Hands:** calloused, cracked, dirt in the nails, short nails, scars on working hands. Women grinding grain on saddle querns was daily labour [PLAUS: domestic excavations; Meyers on household labour]; strong forearms follow from it as a casting inference. Check every hand for five fingers.
- [ ] **Hair:** varied lengths and textures, not all long; beards of all kinds and some clean-shaven faces where the people entry allows (era-context §6.6). Cared for, often tied or covered; no salon waves.
- [ ] **Faces:** asymmetric, lined, with real noses and ears; outdoor work ages faces early. No model faces.
- [ ] **Bodies:** a working premise of men averaging the mid-160s cm, with plenty taller and shorter [PLAUS: provisional; no representative Iron I highland dataset (verify)]. Saul's height matters *because* it is relative: head and shoulders above the people [DOC: 1 Sam 9:2]; the text gives no measure.
- [ ] **Metal:** bronze and iron dull quickly in use; a cult object, a king's arms or a newly made blade may shine.
- [ ] **No modern objects:** no zips, sewn rows of buttons, modern belt buckles, plastic, printed text, square Hebrew lettering, codex books, coins (era-context §6.2, §6.9). Period fastenings are fine: pins, toggles, ties, rings, clasps, belt fittings [DOC: Exod 26:4–6; 28:13–28 loops, clasps, rings].
- [ ] **No later architecture:** no marble, classical colonnades, domes, Roman or Gothic arches, Roman stonework (era-context §6.7). Wooden and stone **pillars are correct** where they hold up roofs: they define the pillared house [PLAUS: Iron I pillared houses].

### 5.2 Crowds

- **Mixed ages and bodies:** many children and young people, fewer old; pregnant women, babies on hips, some lame or sick [PLAUS: a pre-modern agrarian demographic model; exact proportions reconstructed]. No crowd of identical 30-year-old men.
- **Varied dress:** mostly undyed but different tones, sizes, states of wear. Never uniforms, except a royal guard where the text gives one.
- **Small scale.** Hill-country villages run from a handful of houses to a few dozen [PLAUS: Iron I settlement surveys and excavations such as ʿIzbet Sartah]; each place's entry sets its size. Where the text gives large numbers (the Philistine host at Michmash [DOC: 1 Sam 13:5]), show many groups spread across slopes through the long lens, not a CGI ocean; numbers are handled in narration (era-context §5.17). Assemblies with no stated count (Mizpah [1 Sam 7:5–12; 10:17–24]) are sized as `[PLAUS]` reconstructions.
- Crowds **do things**: talk, argue, carry, chew, shoo flies, hold animals.

### 5.3 Animals

- **Donkeys** are the everyday transport and the default pack animal: Kish's donkeys [DOC: 1 Sam 9:3], Jesse's donkey loaded with bread [DOC: 1 Sam 16:20].
- **Sheep and goats** everywhere, in mixed flocks: fat-tailed sheep [DOC: Lev 3:9 the fat tail]; goats mostly black, with brown, pale and spotted animals mixed in [DOC: Gen 30:32–35 speckled and spotted flocks; PLAUS: colour mix].
- **Cattle** pull ploughs and carts; Saul comes in from the field behind oxen [DOC: 1 Sam 11:5–7]. **The Ark cart is drawn by two milk cows that have never been yoked, their calves shut up at home; they go straight to Beth-shemesh, lowing as they go** [DOC: 1 Sam 6:7–12]. Cows, udders full, untrained to the yoke: the test depends on it. Never a trained ox team.
- **Dogs:** lean, short-coated village dogs: scavengers, guards and flock dogs [PLAUS: Ekron dog remains; Job 30:1 flock dogs DOC]. Goliath's "Am I a dog?" [DOC: 1 Sam 17:43] shows the insult, not the breed. A herder may care for his dog; don't make them pets.
- **Camels** only where the text puts them: Amalek and desert raiders [DOC: 1 Sam 15:3; 27:9; 30:17 (four hundred young men escape on camels)]. Not in Israelite village life (era-context §6.3); the archaeological timing of widespread pack-camel use is debated.
- **Horses and chariots** are rare, costly military assets: the Philistine chariots and horsemen at Michmash [DOC: 1 Sam 13:5] and at Saul's last battle [DOC: 2 Sam 1:6]; Samuel warns a king will take sons for his chariots [DOC: 1 Sam 8:11–12]. Elite and military, never farmers' animals.
- **No farmyard chickens** in Samuel–Saul scenes: chicken-keeping reached the southern Levant late and stayed rare for centuries [PLAUS: Peters et al. 2022; Perry-Gal et al. 2015]. No roosters, egg baskets or poultry yards. (A single exotic bird isn't impossible, but we don't need it.)
- Animals behave like animals: flies on their eyes, dung on the ground, they ignore the drama.

### 5.4 Weather and air

- Something is usually in the air: dust, smoke, chaff, flies, pollen, rain, heat shimmer. Clean, still, empty air reads as CGI, except where stillness is the point (section 6).
- Wind moves cloth and hair; the hill country is windy.
- Rain is real rain: heavy, slanting, mud splashing, cloth darkened and heavy.
- Snow: possible in winter in the high hills (3.3); use it when a story is set then, not as decoration.

### 5.5 The land

Not a sand desert. Hill country of rocky ridges, scrub oak and terebinth woodland, olive groves, vineyards, small fields in the valleys and on cleared slopes, seasonal streams [PLAUS: era-context §6.10; woodland and honey in the hill country DOC: 1 Sam 14:25–26]. **Terraces: some, local and patchy, not the dense continuous stone staircases of 19th-century photographs**; many surviving terrace systems near Jerusalem date far later than the Iron Age [PLAUS: OSL terrace dating, Gadot et al.]. The real desert (Judean wilderness, Negev, Arabah) appears only where the story goes there. (The "forest of Ephraim" in Absalom's story [2 Sam 18:6] is east of the Jordan and is not evidence for the western hills.)

---

## 6. How God is shown

**Charter: never a human face or figure.** Israel heard a voice and saw "no form" at Horeb [DOC: Deut 4:12, 15]. Divine presence is shown through what the passage itself names (cloud, fire, voice, light, thunder) or through the reactions of the people who witness it (era-context §6.8). Any device beyond what the verse names is `[DRAMA]`, and the narration keeps the verse's own words.

### 6.1 The toolkit

| Device | How we use it | Never |
|---|---|---|
| **Light** | A change in real light: a lamp flame that steadies, sun breaking through cloud onto one place, dawn arriving | Beams from heaven, glowing people, halos, light without a source in the world |
| **Fire** | Real fire behaving slightly wrong: too still, too steady, burning without consuming where the text says so | Fire shaped like a figure or face |
| **Wind** | Moving cloth, grass running in waves, a curtain lifting in a closed room | Wind spirals, visible "spirit" swirls |
| **Storm** | Real thunderstorms, rain curtains, lightning, hail, the earth shaking, where the text names them | Lightning bolts aimed like weapons, CGI vortex clouds |
| **Silence** | All ambient sound drops out; birds stop; the music stops | A choir |
| **Nature** | Animals reacting first: donkeys stop, dogs go quiet, birds rise | Glowing animals, supernatural creatures |
| **Faces** | The witness's face is where we see God: fear, awe, falling to the ground | A point-of-view shot *from* God looking down |

### 6.2 Devices by kind of scene

**The call** (Samuel at Shiloh [DOC: 1 Sam 3:1–10]):
- Night, toward dawn [PLAUS], the sanctuary dark, the "lamp of God" not yet gone out [DOC: 1 Sam 3:3]. The lamp is the key light.
- When the voice comes: **the flame stops flickering** and stands still; ambient sound (crickets, a sheep, Eli's breathing) drops out [DRAMA]. Locked-off camera, slow push in on the boy's face as he listens.
- The text says the LORD "came, and stood, and called" [DOC: 1 Sam 3:10]. Keep those words in the narration; show no figure; let the stillness and the boy's face carry it. The flame is our device, not the text's.
- The voice itself: not a booming reverb and not an AI voice; Cody's narration voice, with the peak line on screen as scripture (decided, 10.2).

**Judgment** (thunder at Mizpah [DOC: 1 Sam 7:10]; thunder and rain at wheat harvest [DOC: 1 Sam 12:17–18]; the earth trembling at Michmash [DOC: 1 Sam 14:15]; Dagon fallen [DOC: 1 Sam 5:3–4]; the tumours on Ashdod [DOC: 1 Sam 5:6]):
- **Real weather at the wrong moment.** Wheat harvest is the start of the dry season; a storm then, called down by Samuel's prayer, is the sign. Shoot the clear sky first, then the storm building fast over the ridge, the harvesters looking up, the sheaves soaked.
- Thunder is felt more than seen: dust jumping off stone, animals bolting, men going flat. Lightning real and forked.
- Dagon: **only the aftermath**, found by the people of Ashdod rising early [DOC: 1 Sam 5:3]: the statue face-down before the Ark; the next morning, head and both palms broken off on the threshold [DOC: 5:4], which is why Dagon's priests don't tread on it [DOC: 5:5]. No shot of it falling.
- Plague: keep each city's details to its own verses. Ashdod: the tumours [DOC: 5:6]. Ekron: deadly panic and the city's cry going up to heaven [DOC: 5:11–12]. The golden tumours and golden mice sent back as offerings [DOC: 6:4–5], and mice marring the land [DOC: 6:5]. Streets, bodies carried out and mice around the sick are `[PLAUS]` staging. Don't name the disease (not proven bubonic plague).

**Presence** (the Ark; the sanctuary; sacrifice accepted; the Spirit coming on Saul [DOC: 1 Sam 10:10; 11:6]):
- The Ark is **never glowing**, never shown with light leaking out (era-context §6.8). It is shown by how people treat it.
- Form when seen: acacia wood overlaid with gold, rings and poles, the cover with two cherubim [DOC: Exod 25:10–22]. This is a reconstruction from the text; no Ark has been found. **Cherubim are not Renaissance human angels**; their exact form is uncertain, so keep them small, shadowed and modelled on Levantine winged-creature art [PLAUS: ancient Near Eastern iconography].
- Covered in transport [DOC: Num 4:5–6]; carried on poles on shoulders where the text says so [DOC: Num 7:9; 1 Chr 15:15]; but **on a cart** when the Philistines send it back [DOC: 1 Sam 6:7–11] and on David's first attempt [DOC: 2 Sam 6:3].
- The Spirit on Saul: Saul's performance changes (stance, breath, voice) and he prophesies [DOC: 1 Sam 10:10] or burns with anger [DOC: 11:6]. A gust of wind through the group is a `[DRAMA]` device (Hebrew *ruach* is spirit, breath and wind, but the verses mention no wind). Camera locked off. Never visible energy.
- Smoke from the altar going straight up into still air can carry presence [DRAMA].

**Absence** (the word of the LORD rare [DOC: 1 Sam 3:1]; "the glory is departed" at Ichabod's naming [DOC: 1 Sam 4:21–22]; God not answering Saul [DOC: 1 Sam 28:6]; the evil spirit on Saul [DOC: 1 Sam 16:14]):
- **Flat light.** Overcast, shadowless, grey-white sky; no wind; no birds; the land dry [DRAMA].
- Empty places that used to hold something: the sanctuary courtyard empty, the lamp out, the cold altar.
- Saul asking and getting nothing, by dreams, Urim or prophets [DOC: 1 Sam 28:6]: long locked-off wide, Saul small in the frame, no sound but his breath.
- The evil spirit is **never a figure or shadow-creature.** It is Saul's body (shaking, sweating, eyes unfocused), sound design (a high ringing, distorted ambience) and darkened interiors. David's playing brings relief [DOC: 1 Sam 16:23]. **The instrument is a *kinnor*, a lyre, not a harp** (KJV and WEB say "harp"): a small portable wooden lyre with a soundbox, two arms, a crossbar and a few strings [PLAUS: ancient Levantine lyre iconography]. Never a triangular or Celtic harp.

**Endor** (1 Sam 28:11–20) is a special case: what rises is Samuel, not God. The woman sees him [DOC: 28:12–13]; Saul recognizes him from her description of an old man covered with a mantle (KJV; "robe" in WEB) [DOC: 28:14]. The text doesn't say whether Saul then sees him, and describes no glow or transparency. **Decided: a glimpse only**, an old man's mantle in shadow, never his full face lit; her face carries the scene (10.1).

---

## 7. Violence: the two cuts

The charter decides the policy; this section is the camera grammar. Every violent beat gets two shot versions in the shot list, `[YT]` and `[UNCUT]`, so both cuts come off one edit.

### 7.1 `[YT]` grammar (YouTube, TikTok, Reels, Facebook)

Fully ad-safe. The horror is real; the picture is restrained.
1. **Cut away on the blow.** Build to the strike, then cut before contact: to the striker's face, the watcher's face, or the land.
2. **Sound carries the act.** The impact, the cry, then silence or wind. The audience imagines worse than we could show.
3. **Reaction.** Witnesses' faces, a mother's hand over a child's eyes, an animal shying.
4. **Distant aftermath.** The 135–200 mm long lens: bodies as shapes on a far slope, smoke over a town *where the text burns it*, vultures circling. No blood readable at that distance.
5. **Objects tell it.** A dropped sling, a sword set down, a blade being sheathed, a covered bundle.
- **No blood or wounds in thumbnails or the first 7 seconds.** No dismemberment, no visible decapitation, no torture close-ups, no dead children shown.
- Example, Goliath [DOC: 1 Sam 17:49–51]: the sling whirling (insert), release, cut to the Philistine line's faces, sound of the fall, wide of David standing over a shape on the ground. Later David stands before Saul with the head in his hand [DOC: 17:57]: in `[YT]` frame it at waist height out of shot, or held in a cloth [DRAMA].

### 7.2 `[UNCUT]` grammar (18+)

- The same shot list; the key violent beats shown realistically, **only what the text describes** and never more [charter].
- Realistic, not stylized: no slow-motion blood spray, no gore lingering for its own sake, no glorying in it. The camera stays at human distance and human eye level; it doesn't do a close-up a person in the scene couldn't see.
- Wounds follow the weapons of the period (bronze and iron blades, slings, arrows, spears) [PLAUS: era-context §6.5].
- All `[UNCUT]` passes render on the laptop, never on rented GPUs (master plan §6).

### 7.3 Samuel–Saul era beats that need both versions

| Beat | Text | `[YT]` | `[UNCUT]` |
|---|---|---|---|
| Ark battle, Hophni and Phinehas killed | 1 Sam 4:10–11 | Long-lens rout; a runner with torn clothes and earth on his head [DOC: 4:12] | The deaths on the field |
| Saul cuts up the oxen | 1 Sam 11:7 | The knife raised, cut to faces; then pieces carried off by runners | The butchery shown |
| Agag hewn in pieces before the LORD at Gilgal | 1 Sam 15:33 | Samuel's face; a blade raised [DRAMA: weapon unspecified]; cut to Saul's men looking away | The killing shown |
| Goliath | 1 Sam 17:49–51, 54, 57 | As above (7.1) | Stone striking, the beheading |
| The 200 foreskins | 1 Sam 18:25–27 | A sack, a count, Saul's face | Not shown more than the count; the act stays off screen in both cuts |
| Nob massacre | 1 Sam 22:18–20 | Doeg walking into the town; sound; the quiet after; Abiathar running [DOC: 22:20]. No smoke: the text doesn't burn Nob | The killing of priests shown; no children on screen dying |
| Saul's death and body at Beth-shan | 1 Sam 31:4–10 | Saul falling on the sword, cut before contact; the body on the wall only as a far silhouette | Shown, including the body fastened to the wall |

---

## 8. Titles, maps and on-screen text

### 8.1 Fonts (all free, SIL Open Font License)

All of these are modern typefaces; none claims ancient authenticity. They are our voice, set apart from the period world.

| Use | Font | Why |
|---|---|---|
| Series and episode titles | **Cormorant Garamond** SemiBold, wide tracking, all caps | Old-style, chiselled, quiet; not the Trajan Hollywood-epic cliché |
| Scripture quotes | **EB Garamond** Italic | Bookish, legible, reads as "the text" |
| Lower-thirds, map labels, "What's Real" | **Inter** (Medium / SemiBold, small caps where noted) | Clean, modern, legible on phones; signals "us, now" as opposed to "the text" |
| Decorative ancient script | **Noto Sans Phoenician** | Title-card texture only. See the rules below |

**Ancient script rules:**
- Writing around 1050 BCE is a late **Proto-Canaanite / early alphabetic** stage: letter shapes still varied, and writing direction not yet fixed. The ʿIzbet Sartah ostracon even runs left to right [PLAUS: epigraphy]. A standard Phoenician font is fine as **modern title-card decoration**, but **props in the story** (an ostracon, a seal, writing on a jar) are drawn from real early-alphabetic inscriptions, not typed in a font.
- Use real words with a period-appropriate consonantal spelling, not modern Hebrew converted letter by letter, and never gibberish.
- Siloam (8th c.) and Lachish (6th c.) Paleo-Hebrew are **later**; don't use them as models for Samuel's world.
- Modern square Hebrew never appears on a period object [PLAUS: era-context §6.9].

**Never:** Trajan, Cinzel or any Roman-capital font (Trajan's Column is c. 113 CE, over 1,100 years after Samuel, and the epic-trailer cliché), Papyrus, fake-Hebrew-shaped Latin fonts, parchment textures, scroll-unrolling animations, gold bevelled 3D text.

### 8.2 Colours for graphics

- Text: warm off-white `#EDE6D8` on image; near-black `#1C1A17` on light map backgrounds.
- One accent: bichrome red `#8E2F22` (used sparingly for the series mark and map highlights).
- Text always gets a soft dark gradient or slight shadow behind it for legibility, never a hard box unless it's a lower-third.

### 8.3 Maps

- **Built from real terrain:** Copernicus GLO-30 hillshade and elevation (with the required DLR credit), the same base as the Blender sets and the atlas (master plan §8).
- **Ancient, not modern:** no modern borders, roads, cities, reservoirs or the modern shrunken Dead Sea shoreline. Coastline and Dead Sea level checked for the period (atlas stage B).
- **Muted terrain colours** matching the grade: limestone hills light, valleys a touch greener, coastal plain sandy, desert pale ochre. No parchment, no fantasy-map sea monsters.
- **Names:** the ancient name large (Inter SemiBold), the modern site name small and italic below (*Khirbet Seilun*).
- **Identification confidence is visible:** certain = solid dot; likely = hollow dot; debated = hollow dot with "?" and the alternative sites shown faintly. This is the "What's Real" rule applied to geography.
- **Movement:** routes drawn as a hand-paced line along real passes and ridges, never straight lines across mountains. Camera moves on maps are slow pushes and tilts from a high oblique angle that lands into the live-action establishing shot from the same direction (the map transition, 2.11).
- **Built as HyperFrames animations** (HTML to MP4, written by Claude: master plan §6) over the atlas terrain, so every map in every episode shares one style, one set of place dots and one camera language. Titles, scripture cards and "What's Real" chips are built the same way.
- A scale bar in kilometres and a north arrow on every map; a time stamp ("c. 1050 BCE") in the corner.

### 8.4 Scripture on screen

- **Short:** at most about 15 words on screen at once; break longer verses into two cards. Worked example, 1 Sam 8:3 (19 words): card 1 "And his sons walked not in his ways, but turned aside after lucre," card 2 "and took bribes, and perverted judgment." `1 SAMUEL 8:3 · KJV` under the second.
- **Translation (decided 2026-12-19, C2 / E01-29; replaces "KJV or WEB, never mixed"):**
  - **On-screen scripture cards are KJV only**, every episode. KJV cards are part of the brand.
  - **Voiced lines** (dialogue, God's words, narration that quotes the text) may use **our own close rendering** in plain modern English, under the README dialogue rule: every element kept, nothing added, softened or dropped, checked against the Hebrew. The famous lines keep their familiar KJV wording.
  - **The divine name is "the LORD"** in both, never "Yahweh", so the two never mix names.
  - The WEB is no longer used on screen. It may be a starting point for a voiced rendering.
  - A gloss of a Hebrew name ("Ebenezer: Stone of Help") is a label, not a scripture card, and may sit beside a KJV voiced line.
- EB Garamond Italic, centred in the lower-middle of the frame (the 9:16-safe middle band), reference below in Inter small caps: `1 SAMUEL 3:10 · KJV`.
- **On-screen time:** about one second per three words, plus one second.
- Background: a held, darkened shot from the scene, never a black card, except for the single hardest-hitting line of an episode.
- Cody reads the line at the same time, or the text appears in silence. **When a card is on screen, any voice reading that verse reads the card's KJV words.** Different wording for the same verse never plays at the same moment. A voiced own-rendering of one verse and a KJV card of another verse in the same scene is fine (for example, 8:7–9 voiced, the 8:3 card).

### 8.5 "What's Real" lower-thirds

- A small chip in the lower left: a label and a source, in Inter.
  - `THE TEXT · 1 Sam 3:3` (a DOCUMENTED claim from scripture)
  - `THE EVIDENCE · Tel Shiloh excavations` (archaeology or an ancient source: a DOCUMENTED primary source or PLAUSIBLE context, named)
  - `OUR RECONSTRUCTION` (a DRAMATIZED or visually reconstructed element)
- Used when a viewer might mistake one for another: a reconstructed sanctuary, an invented conversation, a debated identification. Not on every shot.
- Holds 3–4 s, fades in and out, never covers faces.
- Every episode still gets the pinned "What's Real" comment (charter); the lower-thirds point to it.

---

## 9. Reusable prompt blocks

### 9.1 How the models read prompts (rules that matter)

- **Negative prompts do nothing at CFG 1.** Standard guidance mixes positive and negative predictions; at a scale of exactly 1 the negative term cancels out, and ComfyUI skips it. That covers:
  - **Z-Image Turbo** (reference guidance 0, about 8 steps) and **FLUX.2 [klein] 4B distilled** (guidance 1, about 4 steps): no ordinary negative prompt.
  - **Wan 2.2 with the Lightx2v/Lightning speed LoRA** (CFG off, about 4–6 steps): the negative prompt is ignored.
  - **Wan 2.2 at its default settings** (CFG 3.5, 40 steps in the reference) does use the negative prompt.
- So **steer with positive description**: "rough fieldstone walls and mudbrick", not "no marble". Writing "no marble" in a positive prompt can *summon* marble. The avoid lists in 9.3 are for (a) runs with real guidance and (b) the human reviewing the output.
- A NAG (normalized attention guidance) node can add negative steering while CFG stays off, through a different mechanism. Test it with our exact models and LoRAs before relying on it (verify).
- **Write natural sentences, not tag soup.** Z-Image and FLUX.2 read full sentences well.
- **Order:** shot and lens → who (character ID core, stage, costume) → action → place → time and light → look suffix.
- **Never name a film, director or photographer in a prompt.** Use the descriptors.
- **Identity comes from the character LoRA and its trigger, costume from reference images** (tools report). The text prompt supports both; it does not replace them.
- **Save the whole recipe, not just the prompt.** For every approved shot, store the shot ID with the exported ComfyUI workflow JSON (which holds the prompt, seed, sampler, scheduler, steps, resolution and LoRA strengths), plus the model and LoRA file hashes, reference images, and ComfyUI and node versions. Even then, pixels can differ across GPUs or software versions; the recipe gets you the same shot, not necessarily the same file.

### 9.2 Global style suffix (images; append to every still prompt)

> 35mm film still, natural available light only, documentary realism, Iron Age Levant c. 1050 BCE, real textures, handwoven wool and linen with visible weave, rough fieldstone and mudbrick, real skin with pores and lines, natural teeth, muted natural colours with soft warm tones and neutral shadows, soft highlight roll-off, fine film grain, eye-level camera, spherical lens

Add **one wear phrase** to match the subject (from the checklist in 5.1):
- Working, poor, travel, battle: *"dusty, sweat-stained, worn and patched clothing, calloused dirty hands, sun-damaged skin"*
- Everyday village: *"lived-in, lightly dusty, mended everyday clothing"*
- Festival, sanctuary, court, new garments: *"freshly washed, clean pale linen, newly woven cloth"*

Era swap for later seasons: replace "Iron Age Levant c. 1050 BCE" with the season's date from its style supplement.

### 9.3 Avoid lists

For negative prompts **only when guidance is active** (Wan at default CFG, or a tested NAG setup), and as the reviewer's reject list everywhere. Each term targets a later or fake look, not a material: glass beads, pillars, turban-like headcloths, clean linen and Aegean-style Philistine pottery are all correct in the right place.

Image reject list:

> glossy, plastic skin, airbrushed, beauty retouching, veneer teeth, symmetrical model face, sculpted beard, orange and teal, teal shadows, HDR, oversharpened, oversaturated, neon, lens flare, anamorphic flare, bokeh balls, glowing, halo, god rays, magic light, fantasy, CGI, 3D render, video game, illustration, Renaissance painting, marble, classical colonnade, Roman arch, Gothic arch, dome, classical Greek temple, Roman legionary, toga, hoplite, plate armour, medieval, castle, modern keffiyeh with agal, modern clothing, zipper, glass windows, drinking glass, candles, coins, codex book, printed text, modern Hebrew letters, star of David, sand dunes, satin, synthetic fabric, gold everywhere, chickens, crowd of identical men, extra fingers, deformed hands, watermark, logo

Wan 2.2 video reject list (English; replaces the default; only effective at CFG > 1):

> morphing face, changing face, flicker, warping, melting, extra limbs, extra fingers, jerky motion, fast camera, camera shake, zoom burst, slow motion, glowing, magic particles, lens flare, text, subtitles, watermark, CGI, cartoon, oversaturated, plastic skin, modern objects

### 9.4 Per-shot-type still templates

Fill the `{braces}` from the bible entries. `{char}` = the character's LoRA trigger plus the identity core from the cast file; `{stage}` and `{costume}` from the same entries; `{place}` = the place entry's prompt block, trimmed to what this angle sees; `{wear}` = one wear phrase from 9.2.

**Establishing / land**
> Wide establishing landscape photograph from a hillside at human eye level, {lens: 28mm | 135mm compressed}, {place}, {season: e.g. early summer, wheat fields gold, stubble and threshing floors}, {time: e.g. late afternoon low sun from the west-northwest}, small figures and animals for scale, smoke rising from hearths, haze in the valleys. {GLOBAL SUFFIX}

**Wide (people in place)**
> Wide shot, 24mm lens at eye level, {place detail}, {who: e.g. villagers threshing wheat, children and old women, a donkey and a dog}, {action}, {time and light}, people at work, varied ages and clothing, {wear}. {GLOBAL SUFFIX}

**Medium**
> Medium shot, waist up, 35mm lens at eye level, {char}, {stage}, {costume}, {action and expression}, {place detail behind}, {light: e.g. lit by daylight from an open doorway on the left, back of the room falling into darkness}, {wear}. {GLOBAL SUFFIX}

**Close-up**
> Close-up portrait, 85mm lens at eye level, {char}, {stage}, {expression}, {light}, skin texture and lines sharp, background dark and soft but readable as {place}, {wear}. {GLOBAL SUFFIX}

**Insert / evidence**
> Macro close-up, 100mm lens, {hands of whom}, {object and what the hands do: e.g. pouring olive oil into an open clay bowl lamp with a pinched rim}, {surface}, {light}. {GLOBAL SUFFIX}

**Night interior (lamp)**
> {shot size and lens}, night interior lit only by {one | two} small open clay bowl lamps with a pinched rim and a single flame each, warm low light from below and the side, most of the room in deep brown-black darkness, {char/stage/costume}, {action}, {place}. {GLOBAL SUFFIX}

**Night exterior (fire / moon)**
> {shot size and lens}, night, lit by {a campfire | torches | a hearth glow through a doorway} as the only warm light, faint cool silver moonlight on stone, dark sky with dim stars, {who and action}, {place}. {GLOBAL SUFFIX}

**Long-lens observation / aftermath ([YT] distance)**
> Long lens 200mm telephoto shot from a far ridge, heat shimmer, {what is seen far away: e.g. figures as small shapes on a slope, vultures circling}, no detail readable, {time and light}. {GLOBAL SUFFIX}

**Divine presence (pick one device from section 6)**
> {shot size and lens}, {real-world device: e.g. a single oil-lamp flame standing perfectly still in a dark room}, {witness char/stage}, {witness reaction}, ordinary real light from a visible source only. {GLOBAL SUFFIX}

### 9.5 Video templates (Wan 2.2 image-to-video)

The still already holds the look; the video prompt describes **only motion and camera**, in one or two sentences. Keep to one subject action and one camera move. 81 frames at 16 fps.

> {Camera move from the phrase bank}. {Subject action, small and physical: e.g. the boy lifts his head and turns toward the doorway, the lamp flame burns perfectly still}. {Ambient motion: e.g. dust drifting in the light, cloth stirring in the wind}. Real-time natural motion, natural motion blur, documentary realism.

**Camera phrase bank** (Wan 2.2 responds to plain cinematography terms; the reliability column is a provisional guess until the test plan measures it (verify)). Always add speed words: *very slow, steady, smooth, constant speed*.

| Move | Phrase | Reliability to expect |
|---|---|---|
| Static | "Static locked-off camera, the frame does not move." | High |
| Drift | "The camera drifts very slowly forward, barely moving." | High |
| Push in | "The camera slowly dollies in toward {subject}'s face." | High |
| Pull out / reveal | "The camera slowly dollies back, revealing {what}." | Medium |
| Track | "The camera tracks slowly to the right alongside {subject}, keeping pace with him." | Medium |
| Follow | "The camera follows behind {subject} at walking pace as he walks toward {place}." | Medium |
| Crane | "The camera slowly cranes up from {subject} to reveal {land}." | Low: prefer Blender + VACE |
| Tilt | "The camera slowly tilts up from {low} to {high}." | Medium |
| Pan | "The camera pans slowly left across {what}." | Medium |
| Handheld | "Handheld camera with a gentle natural sway." | Medium |
| Arc | "The camera arcs slowly around {subject}." | Low: Blender + VACE only |

**Chained-shot segments** (2.7): every segment of one move repeats the same camera sentence and speed words; only the subject action changes. First/last-frame clips get the same prompt plus the end state: "…ending as {what the last keyframe shows}."

**Keyframe stills for chains and transitions** (Z-Image Turbo / FLUX.2 klein, with the same LoRA, references and seed family): describe the camera position, not the move: "{lens}, camera positioned {where}, {subject} at {position in frame}, {foreground element} out of focus in the near foreground." For a match-cut pair, name the shared shape's size and frame position in both prompts ("a round dark shape filling the centre third of the frame").

**LTX-2.5 (rented, sweeping moves):** one flowing paragraph that starts with the camera ("The camera glides low over…, then rises to reveal…"), describing the move in order with no cuts.

**Wan VACE from Blender:** the camera move lives in the Blender pass, not in the words; the prompt describes only materials, light and life (template below).

**Blender set restyle (Wan VACE, depth + line passes):**
> Photoreal {place} matching the given layout exactly, {materials: rough grey limestone fieldstone walls, mud plaster, wooden beams and pillars, packed earth}, {season ground}, {time and light from the Blender sun position}, {people/animals if any}. {GLOBAL SUFFIX}

Feed the place's approved reference stills alongside the depth pass, because depth alone keeps the geometry but lets surface detail wander (tools report).

### 9.6 Upscale and finish (SeedVR2)

Order of the finish: **interpolate and blend to 24 fps (2.10) → upscale → face check → soften if needed → grade → halation → grain.**

**SeedVR2 starting settings** (to tune on the benchmark night; names follow the ComfyUI SeedVR2 v2.5 node (verify against the installed version)):
- **Model:** 3B for volume, 7B for hero shots (tools report); GGUF builds on the laptop.
- **Scale:** 720p → 2160p in one pass (3×).
- **Batch size:** a 4n+1 frame count (5, 9, 13, 21…), as large as memory allows, with temporal overlap between batches (1–4 frames; the node defaults to 0), to reduce shimmer from frame to frame.
- **Colour correction:** on (LAB or wavelet), to keep the upscale close to the input colours. Check anyway.
- **Noise injection:** test `input_noise_scale` at 0, 0.1 and 0.2, and `latent_noise_scale` (the node's own suggestion for softening detail), on the same shot. Effects depend on the content.
- **Never the "7B Sharp" checkpoints.** If a shot still looks crunchy, try the 3B model on it.

**After the upscale:**
1. **Check faces** against the character sheet; upscalers can invent detail. Reject any frame where the face changes.
2. **If it's too sharp:** blend 25–40% of a plain Lanczos upscale of the same shot over the SeedVR2 result, or soften very slightly (DaVinci Resolve's Blur/Sharpen radius just above 0.5, e.g. 0.52–0.55, which softens). Never sharpen.

**The grade (DaVinci Resolve, free version):**
- **Midtone Detail** around −10 to −25: takes the digital edge off textures and skin.
- **Contrast** with a soft-shouldered curve (highlights roll off, blacks true); **saturation** about 85–95% of the original (42–48 on Resolve's Primaries Saturation control, where 50 is neutral); skin tones protected (4.5).
- **Halation** built by hand: key the brightest highlights, blur the key, tint it warm red-orange, add it back at 5–15%. (Resolve's built-in Halation, Film Grain and Motion Blur effects are Studio-only; the manual builds work in the free version.)
- **Grain last:** a scanned 35mm grain plate (licence checked) laid over in Overlay or Soft Light at low opacity, or the Studio grain effect if we buy Studio. Check it on a private YouTube upload: grain that's too fine gets smeared away.
- **Vignette:** barely there.
- **Export** the 4K master at a high bitrate (well above YouTube's recommended 35–45 Mbps for 2160p SDR H.264) to give the re-encode the best source; it still can't guarantee the grain survives, so keep the private-upload test; 9:16 clips are reframed from the same graded master (2.4).

### 9.7 Look v1: the locked preset for every character still (2026-12-19)

Every character image (training sets, test sheets, scene stills) is made in **Look v1**. Full spec and the reasons behind it: `character-pipeline.md` § Look v1. In short:

- Z-Image Turbo bf16 (weights fp8_e4m3fn), 12 steps, res_multistep / simple, cfg 1, shift 3, 1344×768; the character's face model at strength 0.7.
- The realism block, the set rules and the costume in full, all in **positive wording only** (9.1): say what is there.
- Night shots swap in the firelight block (3.4).
- The film finish after every render (`tools/film_finish.py`).
- Tools: `tools/look.py` (renders a shot list), `tools/comfy/look_v1_api.json` (the workflow), `tools/film_finish.py`.

A change to the look is a new version (Look v2), approved by Cody, never an edit in place: images made in v1 must stay matchable.

### 9.8 Look v2: sharp and matte (Cody's go, 2026-12-19)

Cody, on the Saul training set in v1: *the images are just grainy; they need to be a clear, sharp photo, without the shiny skin and hair, a little haze and imperfection on the skin, like a frame from a video of a real person.* He approved the side-by-side test (`B-clean-matte`) as **"about perfect"**. Look v2 replaces v1 for every new character still. Everything in 9.7 stays the same except:

- **Finish:** `tools/film_finish.py` (v2 is the default):
  - no grain and no softening blur, so the image stays sharp;
  - highlights pulled down (a soft knee above 72 % luminance), which takes the shine off skin and hair;
  - a faint haze (8 % of a 25 px blur, so fine detail survives);
  - blacks lifted to 2.5 %.
  - `--look v1` reproduces the old finish.
- **Prompt wording** (`tools/look.py`):
  - *35mm film, slightly soft lens* becomes *sharp clear frame from a film*;
  - *matte dry skin, dry matte hair* is added;
  - the night block drops *coarse film grain*.
- **Training sets** are finished in v2 (or left clean): no grain is ever trained into a face model.
- **Grade and edit** (colour, contrast, any grain for the cut) are decided later, on assembled sequences, not baked into stills.

---

## 10. Decisions and open questions

### 10.1 Decided by Cody (2026-12-17)

| # | Question | Decision |
|---|---|---|
| 2 | Samuel at Endor | **A glimpse only:** an old man's mantle in shadow, never his full face lit; the woman's face carries the scene (6.2) |
| 3 | The lamp of God at Shiloh | **Simple lamp bowls on a stand** (3.1). Not a seven-lamp lampstand, never the Arch of Titus menorah |
| 4 | "What's Real" chip labels | **"The text / The evidence / Our reconstruction"** on screen; the bible's own tags stay internal (8.5) |
| 5 | Look | **Filmic, dynamic, not too sharp, not choppy** (2.7–2.13) |
| 6 | Golden hour | **At most one golden-hour sequence per episode** (3.2) |
| 7 | Vertical clips | **Crop from the 4K master; regenerate native 9:16 only where the crop fails** (2.4) |
| 8 | Fonts | **Cormorant Garamond, EB Garamond and Inter approved** (8.1); a designed wordmark only once the channel proves itself |
| 9 | Real-artifact photos | **Public-domain and museum open-access photos first; stock licences only for must-have shots** (2.6) |
| 10 | Music | **Licensed library music plus a few custom cues; no AI music for now** (2.12) |
| 11 | Editing software | **Free DaVinci Resolve**, with the manual grain and halation builds (9.6); buy Studio only if those prove too slow |
| 12 | Sweeping camera moves | **Yes to a handful of rented LTX-2.5 shots per episode**, once the test plan passes (2.7, 9.5) |

### 10.2 Decided by Cody (2026-12-18)

1. **The voice of God.** Decided (Cody, 2026-12-18): a mix. Cody's narration voice carries God's words; the one peak line of a scene is shown on screen as scripture while the sound drops away. Still fixed: never an AI character voice, never a booming reverb, never a face (charter). **Test it on 1 Sam 8:7–9** ("they have not rejected thee, but they have rejected me"), the first line God speaks in our story, not on 1 Sam 3, which is now backstory.

### 10.3 Decided 2026-12-19

1. **Translation (C2 / E01-29).** Cody had Claude choose, and Claude took the recommended option: KJV-only cards, our own close rendering for voiced lines, and "the LORD" throughout (§8.4). Logged in `seasons/season-1/ep01-bible-fixes-v1.md` §5. To change it, edit both places.
2. **Look v1 locked** (Cody's go, 2026-12-19): the preset in §9.7 and `character-pipeline.md`. Changes become Look v2.

---

## Review log

- **2026-12-17, Codex (gpt-6.3-astra), read-only fact-check.** 64 findings. Fixed: the Ark cart drawn by unyoked milk cows, not oxen (1 Sam 6:7–12); bans on glass, pillars, turbans, clean linen, "Greek" and buttons narrowed to their later or fake forms; bronze and horses no longer palace-only or Philistine-only; dye rules (natural dyes can be vivid; Judg 5:30 for embroidery; Hannah's robe has no stated colour); David's *kinnor* is a lyre; Dagon found by the people of Ashdod; no smoke at Nob; Goliath's head per 17:54, 57; dew, snow, summer rain, sharav and sun angles and azimuths corrected; Gezer Calendar tagged with care; tents and terraces corrected; wear, teeth and stature no longer absolute; Proto-Canaanite vs Phoenician script; CFG-1 negative-prompt behaviour, the 81-frame/16 fps unit, 832×480 drafts and a full-recipe save rule. Left as `(verify)`: adult stature figures; NAG behaviour on our setup.
- **2026-12-17, Codex (gpt-6.3-astra), review of the cinematography, editing, transitions and finish rules (2.3, 2.7–2.13, 9.5, 9.6).** 17 findings. Fixed: VACE and first/last-frame joins are close, not exact; LTX-2.5 needs 32 GB per Lightricks; trim only where clips visibly settle; pair-blending only approximates a 180° shutter; LTX generates audio; *nevel* form disputed; shofar at 13:3–4; SeedVR2 overlap, noise and "7B Sharp" notes; Resolve saturation scale (50 = neutral); YouTube bitrate guidance; Studio-only effects confirmed. Phrase-bank reliability stays provisional until tested.
