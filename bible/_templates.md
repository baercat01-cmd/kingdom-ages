# Bible templates and ID rules

Every entry in `bible/` follows one of these templates. One file per entity. Consistent headers and IDs let a script (and later the atlas, an app or a game) read the whole bible.

## IDs

- Form: `type/slug`, lowercase, hyphens: `person/samuel`, `place/shiloh`, `people/philistines`, `kit/pillared-house`, `costume/samuel-priestly-robe`, `event/ark-captured-at-ebenezer`, `stage/samuel-child`.
- An ID never changes once used in a script or shot list. If a name changes, keep the ID and add an alias.
- Two people with the same name get a qualifier: `person/achish-of-gath`, `person/jonathan-son-of-saul`.
- Folders: `bible/cast/`, `bible/places/`, `bible/peoples/`, `bible/kit/`, `bible/costumes/`, `bible/events/`.

## Truth tags (inline)

Put a tag on every claim:
- `[DOC: 1 Sam 3:1]` = stated in scripture or a contemporary primary source. Cite it exactly.
- `[PLAUS: basis]` = archaeology, ancient context or later tradition fills a gap. Name the basis.
- `[DRAMA]` = our invention: a casting choice, dialogue, a composite. It may never contradict a `[DOC]`.
- `(verify)` = not yet checked against the source. Must be cleared before it goes into a "What's Real" comment.

---

## Person

```yaml
---
id: person/slug
type: person
names: [Main name, other spellings]          # e.g. Ish-bosheth / Eshbaal
role: one line
tribe_or_people: people/...
home: place/...
lifespan: approx dates, tagged
first_text: book ch:v
last_text: book ch:v
family: {father: person/..., mother: ..., spouses: [], children: []}
age_stages: [stage/slug-child, stage/slug-adult]
costumes: [costume/...]
voice: one line
status: draft | fact-checked | locked
---
```
Sections:
1. **Who they are**: a short story summary with tags.
2. **What the text says about their body and appearance**: every physical detail in the text, quoted.
3. **Identity lock (the face that never changes)**: skull/face shape, eyes, nose, brows, mouth, ears, skin, hair colour and texture, build, height, hands, distinguishing marks (subtle and long-healed: noticed in close-up, never dramatic; Cody 2026-12-18). Mostly `[DRAMA]` (casting), bounded by `[DOC]` and `[PLAUS]`.
4. **Age stages**: one block per stage: age range, story span, what changes (hair, grey, weight, posture, wear), what never changes.
5. **Costumes**: costume IDs used in each stage.
6. **Wants / fears / wound**: grounded in the text where possible.
7. **Voice**: age, pitch, accent approach, cadence, verbal habits.
8. **Connections**: person IDs with the nature of the link and a cite.
9. **Places**: place IDs with when and why.
10. **Under-told details**: hooks for episodes.
11. **AI prompt block**: a reusable identity prompt per age stage; `[YT]` and `[UNCUT]` notes if needed.
12. **Open questions**.

## Place

```yaml
---
id: place/slug
type: place
names: [Biblical name, modern Arabic/Hebrew site name]
identification: certain | likely | debated | unknown    # with basis
coords: lat, lon (WGS84), source
elevation_m: number, source
region: place/...
eras: [which seasons/eras it appears in]
status: draft | fact-checked | locked
---
```
Sections:
1. **What the text says**: every verse, quoted, tagged.
2. **What archaeology says**: excavations, periods, finds, debates.
3. **Terrain and setting**: the real ground (slope, valleys, springs, roads, views), sight lines, distances to other places.
4. **The place in each era**: what changes between Season 0 and Season 11.
5. **Buildings and layout**: sizes, materials, plan, built from site reports; flagged where reconstructed.
6. **Senses**: what you see, hear and smell at dawn, noon and night, and by season.
7. **Who is here**: people and the ground line.
8. **Film-set notes**: camera positions, establishing shot, lighting, Blender build notes.
9. **AI prompt block**.
10. **Open questions**.

## People (a culture)

Header: `id: people/slug`, names, language, gods, period range, status.
Sections: who they are, how they look (men, women, children, elite, soldiers), dress, hair, weapons and armour, buildings, food, religion, visual sources (real artifacts), anachronism traps, AI prompt block.

## Costume

Header: `id: costume/slug`, `wearer: person/...` or `people/...`, `stages`, `era`, status.
Sections: the textual basis, the artifact basis, a layer-by-layer description (fabric, weave, colour and dye, fit, fastening, belt, headwear, footwear, jewellery, wear and dirt), variants (wet, battle, mourning), `[YT]` and `[UNCUT]` differences, AI prompt block, reference image filenames.

## Kit piece (building kit)

A reusable building or installation, the "standing set" pieces that places are assembled from. Folder: `bible/kit/`. Rules and the full list: `bible/kit/_index.md`.

Header: `id: kit/slug`, `type: kit`, names (English, Hebrew where the text uses one), `used_by: [people/...]`, `period` (when the form is right, tagged), `scale` (key dimensions in metres), status.
Sections: what the text says; what archaeology says; build spec (plan, dimensions, materials, in metres); variants and ageing (era, wealth, people, condition: new, lived-in, old, burned, ruined); life in it (who, when, light); film-set notes (camera positions, `[YT]` / `[UNCUT]`); anachronism traps; AI prompt block; open questions.

## Event

Header: `id: event/slug`, date (tagged), `place: place/...`, `people: [person/...]`, `text: book ch:v-v`, status.
Sections: what happens, beat by beat with tags; what we don't know; the throne line and ground line; violence handling (`[YT]` / `[UNCUT]`); the episode it belongs to.
