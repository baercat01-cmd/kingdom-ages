"""Render the standard cast sheet using Look v1 with scene-specific set details."""
import argparse
import json
import re

import look
from PIL import Image


CAST = {
    "saul": (
        "tall athletic man aged 37 with loose dark wavy hair reaching the nape and a full rough dark beard",
        "undyed brown handwoven wool tunic and grey brown wool mantle",
        "plain leather belt and sandals",
    ),
    "samuel": (
        "elderly man with long grey hair tied at the nape and a full grey beard",
        "beige tunic under heavy cream wool mantle with a single narrow dark red woven stripe at its hem",
        "plain sandals",
    ),
    "jonathan": (
        "lean eighteen year old with loose dark wavy hair falling freely around his ears to the nape, a faint first moustache and sparse chin hairs",
        "undyed beige handwoven wool tunic",
        "cord belt, barefoot",
    ),
}
SCENES = (
    "Night interior in a dark room, one small open saucer clay oil lamp lights his face from below, deep shadows on an earthen wall",
    "Village courtyard in soft overcast daylight, rough mud plaster walls and flat roofs of packed clay on timber beams",
    "Terraced hills at sunset, low golden sunlight through olive branches, dry stone terraces behind him",
    "Open wilderness at harsh noon, pale rocky ground, distant empty hills, short hard shadows",
)
FRAMING = ("tight close-up facing camera, face fills frame", "waist up, three-quarter view",
           "full length standing, head to feet visible", "tight side profile of his face, one eye visible")
MOOD = ("calm and listening", "speaking mid-sentence", "afraid with wide eyes", "grieving with tears",
        "laughing openly", "angry with a furrowed brow", "calm and listening", "speaking mid-sentence",
        "angry with a furrowed brow", "afraid with wide eyes", "speaking mid-sentence", "laughing openly",
        "grieving with tears", "laughing openly", "angry with a furrowed brow", "calm and listening")
WEAR = ("freshly groomed", "dust and beads of sweat on his forehead", "dripping wet hair and soaked clothes after rain",
        "battle grime, dry soil smudges on cheek and clothes")


def shots(actor, seed):
    identity, clothing, details = CAST[actor]
    for i, mood in enumerate(MOOD):
        scene, frame = divmod(i, 4)
        full = frame == 2
        costume = clothing + (", knee length, bare lower legs, " + details if full else "")
        prompt = ", ".join((f"sml_{actor}", SCENES[scene], FRAMING[frame], identity, mood,
                            WEAR[(scene + frame) % 4], costume, "Iron Age Levant, candid documentary photograph",
                            "natural skin texture, faint uneven tones, unretouched, subtle asymmetry, 35mm film, slightly soft lens"))
        yield dict(text=prompt, w=768 if full else 1344, h=1344 if full else 768, seed=seed+i)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("actor", choices=CAST)
    parser.add_argument("lora")
    parser.add_argument("tag", type=str)
    parser.add_argument("--seed", type=int, default=37219)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.tag):
        parser.error("Use a new run name with letters, numbers, dashes or underscores")
    plan = list(shots(args.actor, args.seed))
    manifest = json.dumps(dict(model=args.lora, strength=0.7, shots=plan), indent=2)
    if args.dry_run:
        print(manifest)
        return
    dst = look.FINISHED / args.tag
    if (look.COMFY_OUT / "kings" / args.tag).exists():
        parser.error("Raw output folder already exists")
    dst.mkdir(parents=True, exist_ok=False)
    (dst / "manifest.json").write_text(manifest, encoding="utf-8")
    for n, shot in enumerate(plan, 1):
        wf = look.build(**shot, prefix=f"kings/{args.tag}/{n:02d}", lora=args.lora, strength=0.7)
        result, = look.run(wf)
        src = look.COMFY_OUT / result.get("subfolder", "") / result["filename"]
        with Image.open(src) as im:
            look.finish(im.convert("RGB"), shot["seed"]).save(dst / f"{n:02d}.png")
        print(f"{args.actor} {n}/16", flush=True)


if __name__ == "__main__":
    main()
