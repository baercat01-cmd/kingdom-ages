"""Episode 1 voices: one locked voice per speaking character, then every line spoken from it.
Laptop (RTX 5060, 8 GB): KINGS_VOICES=C:/Users/baerc/KingsData/voices, venvs from KingsData/voices/setup.sh
(tts-qwen/Scripts/python for design and direct, tts-cb/Scripts/python for the rest). Also runs on a pod.

  design [ids]                 # Qwen3-TTS VoiceDesign: CAST brief + SAMPLE text -> cast/<id>_c0..c2.wav (3 candidates)
  lock <id>=c1 ...             # the chosen candidate -> cast/<id>.wav, cut to 10-20 s at a pause (the locked voice)
  perform [line ids]           # Chatterbox clone from cast/<role>.wav: exaggeration x cfg grid, 2 seeds -> takes/cb_*
  direct  [line ids]           # VoiceDesign with the role brief + the line's direction, 4 seeds -> takes/qd_*
  screen                       # Whisper words + speaker similarity to the locked voice -> takes/screen.csv
  convert <role> <guide.wav> <out.wav>   # a human guide read turned into the role's voice (ChatterboxVC)

Accents follow levant-culture.md §21 (decided by Cody): a light flavour of the character's group, clear English,
never an imitation of a modern Middle Eastern accent. Narrator and GOD (V.O.) are Cody: no AI voice.
screen keeps a take if Whisper hears the exact words and the voice matches (cosine >= SIM_MIN). Cody picks by ear.
ponytail: no loudness or pause editing here; that happens at the cut.
"""
import csv, os, re, sys
import torch, soundfile as sf

K = os.environ.get("KINGS_VOICES", "/workspace/kings/voices")  # laptop: C:/Users/baerc/KingsData/voices
DEV = "cuda" if torch.cuda.is_available() else "cpu"
os.makedirs(K + "/takes", exist_ok=True)
SIM_MIN = 0.80
GROUP = {  # levant-culture.md §21, as voice directions
    "southern": "Clear natural English with a neutral, warm, slightly rough everyday sound",
    "ephraimite": "Clear natural English, a little smoother and more refined, the 'sh' sound softened slightly toward 's'",
}
BASE = ("Natural, unpolished, unhurried speech of a real person, not a narrator, announcer or actor on a stage. "
        "No American or British regional accent, and not an imitation of any modern Middle Eastern accent.")
# id: (group, brief from the cast file's Voice section and age)
CAST = {
    "samuel": ("ephraimite", "An old man of about seventy-five. Middle-to-low register gone dry and slightly hoarse with age; "
               "quiet but it carries. Measured and economical, few words, a pause before he decides. Grave and warm."),
    "ephraim": ("ephraimite", "A man of about fifty-five, an elder of Ephraim. Firm mid-low voice, measured and formal; "
                "he chooses each word, a man who must answer for what the group says."),
    "southern": ("southern", "A sun-worn farmer of about forty-five from the south. Low, plain and slow to speak, a little "
                 "gravelly, tired but steady, no flourish."),
    "judah": ("southern", "An elder of Judah, about fifty-seven. Blunt, rough and impatient, a strong chesty voice."),
    "manasseh": ("ephraimite", "An elder of Manasseh, about sixty. Slow, low and old-sounding, deliberate."),
    "benjamin": ("southern", "An elder of Benjamin, about fifty. Quiet, few words, a soft low voice."),
    "saul": ("southern", "A big young man of about twenty-eight. Big, warm, boyish voice, open and unguarded, a little shy."),
    "servant": ("southern", "A young man of about seventeen. Light, eager and practical, quick to speak."),
    "kish": ("southern", "A farmer of about sixty-two. Gruff and short, fond underneath, a rough middle-low voice."),
    "jonathan": ("southern", "A young man of eighteen. Light, quick and amused; when serious he gets quieter, not louder."),
    "ahinoam": ("southern", "A woman of about forty-five. Low, quiet and measured, a calm alto."),
    "joel": ("ephraimite", "A man of about forty-two. Smooth, plausible, pleasant and a little too warm."),
    "abiah": ("ephraimite", "A man of about thirty-nine. Thin, fast and defensive, a light tenor."),
    "rich_man": ("southern", "A landowner of about fifty. Quiet, reasonable and smooth, never raised; sure of himself."),
    "daughter": ("southern", "A village girl of about ten, the farmer's daughter. A real child's voice, small and clear, "
                 "not a stage child; polite but sure of herself, a little puzzled."),
    "landowner_man": ("southern", "A hired man of about thirty-five. Flat, bored and unhurried, low; he does not need to raise "
                      "his voice because he holds the well. A little contempt, no menace acted."),
    "girl1": ("southern", "A young woman of about seventeen. Bright and quick, friendly, a little breathless."),
    "girl2": ("southern", "A young woman of about nineteen. Practical and matter-of-fact, clear mid voice."),
    "girl3": ("southern", "A girl of about fourteen. Shy and soft, the youngest."),
}
SAMPLE = {  # what each candidate says (in character, not a script line), about 12-18 s
    "default": "We came up the valley before it was light, and the road was longer than I remembered. "
               "I am not a man of many words, but I will tell you what I saw, and you can judge it for yourself.",
    "samuel": "I have walked the same circuit every year since I was young. Bethel, Gilgal, Mizpah, and home again "
              "to Ramah. The road does not change. It is the men on it who change.",
    "ahinoam": "He went out after the donkeys three days ago and the house has been quiet since. I keep the bread, "
               "I keep the fire, and I listen for the gate.",
    "daughter": "Every morning I take the jar down to the well, before the sun is up. My mother says I walk too slowly, "
                "but the path is steep and the jar is heavy when it is full.",
    "girl1": "The water is cold this early, and the path is steep, so we go down together. If you are looking for "
             "someone, ask us. We see everyone who comes to the spring.",
    "girl2": "The water is cold this early, and the path is steep, so we go down together. If you are looking for "
             "someone, ask us. We see everyone who comes to the spring.",
    "girl3": "The water is cold this early, and the path is steep, so we go down together. If you are looking for "
             "someone, ask us. We see everyone who comes to the spring.",
}
VOICE = {k: f"{v[1]} {GROUP[v[0]]}. {BASE}" for k, v in CAST.items()}
# Route B for Cody's taste test (2026-12-19): a light Levantine flavour instead of §21's English group texture.
ACCENT_B = ("A light Levantine Middle Eastern accent in clear English: a flavour, never a caricature. "
            "Natural, unpolished, unhurried speech of a real person, not a narrator, announcer or actor on a stage.")
VOICE.update({k + "_b": f"{v[1]} {ACCENT_B}" for k, v in CAST.items()})
AB_LINES = {"samuel": ["s1_here_then", "s2_my_sons", "s4_stay"], "ephraim": ["e1_demand"], "southern": ["f0_who_told", "f1_witnesses", "f3_walk_again"],
            "daughter": ["g1_always", "g2_something"], "landowner_man": ["m1_not_without", "m2_not_any_more", "m3_ask_him"]}


def design():
    from qwen_tts import Qwen3TTSModel
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map=DEV, dtype=torch.bfloat16 if DEV == "cuda" else torch.float32)
    os.makedirs(K + "/cast", exist_ok=True)
    for cid in sys.argv[2:] or CAST:
        for k in range(3):
            torch.manual_seed(100 + k)
            wavs, sr = m.generate_voice_design(text=SAMPLE.get(cid.removesuffix("_b"), SAMPLE["default"]), language="English", instruct=VOICE[cid])
            sf.write(f"{K}/cast/{cid}_c{k}.wav", wavs[0], sr)
            print(cid, k, round(len(wavs[0]) / sr, 1), "s", flush=True)


def lock():
    import numpy as np
    for arg in sys.argv[2:]:
        cid, c = arg.split("=")
        y, sr = sf.read(f"{K}/cast/{cid}_{c}.wav")
        if len(y) / sr > 20:  # cut at the quietest 0.2 s between 12 and 20 s
            w, step = int(.2 * sr), int(.02 * sr)
            e = [np.sqrt(np.mean(y[i:i + w] ** 2)) for i in range(int(12 * sr), int(20 * sr), step)]
            y = y[:int(12 * sr) + int(np.argmin(e)) * step + w // 2]
        sf.write(f"{K}/cast/{cid}.wav", y, sr)
        print(cid, c, round(len(y) / sr, 1), "s")


# id, shot, role, text, direction (what he feels and does with the line; from the script of record, ep01-review-v7)
LINES = [
    # Part A: the cold open at the well (O1-O2)
    ("m1_not_without", "01-O01-1", "landowner_man", "Not without something for it.",
     "Sitting by the covered well, his hand held out. Flat and unhurried, almost bored; to a child. No threat in the voice: he doesn't need one."),
    ("g1_always", "01-O01-2", "daughter", "We've always drawn here.",
     "A ten-year-old, puzzled more than afraid: this is simply how things are. Polite, a little indignant, small voice."),
    ("m2_not_any_more", "01-O01-3", "landowner_man", "Not any more.",
     "Short and final, quieter than before. He looks away as he says it."),
    ("g2_something", "01-O01b-1", "daughter", "They want something for the water.",
     "Home, setting down the empty jar. Quiet, not crying; reporting it to her father, unsure what it means."),
    ("f0_who_told", "01-O02-1", "southern", "Who told you to do this?",
     "Holding out the barley, his eyes on the man. Low and level, controlled anger under it; he already knows the answer."),
    ("m3_ask_him", "01-O02-2", "landowner_man", "Ask him.",
     "Two words, with the faintest smile, pointing up the slope with his chin. Easy, sure of himself."),
    # Part B: the elders at Samuel's door (01-122 to 01-135)
    ("s1_here_then", "01-126", "samuel", "Here, then.",
     "He had come out to greet an old friend and has just seen the whole lane full of elders. Quiet, slower at the "
     "end, the warmth draining out: he understands this is a delegation. Almost to himself."),
    ("e1_demand", "01-127", "ephraim", "Look. You have grown old, and your sons have not walked in your ways. "
     "Now appoint a king for us, to judge us, like all the nations.",
     "He has carried this up the hill and rehearsed it. He starts hesitant and respectful, sorry to say it to an old "
     "friend; a pause; then steadier, and the demand comes firm and formal, as the voice of all of them. The last "
     "words, like all the nations, lower and final. Never angry."),
    ("s2_my_sons", "01-129", "samuel", "My sons.",
     "Hurt. Very slow and quiet, the voice catching a little. The words land on him; he is not answering anyone."),
    ("f1_witnesses", "01-130", "southern", "They would not hear my witnesses.",
     "Plain and tired, a long walk behind him. Controlled bitterness, not shouting; a simple man stating a wrong."),
    ("s3_where", "01-131", "samuel", "Where are they?",
     "A judge at once: the hurt is put away, brisk and practical, alert, a little faster. He is already reaching "
     "for the remedy: bring the witnesses, he will hear them himself."),
    ("f2_at_home", "01-132", "southern", "At home.",
     "Flat and simple, almost apologetic. Short."),
    ("f3_walk_again", "01-132", "southern", "I could not ask them to walk again.",
     "Quiet, a little ashamed, weary. The poor man's answer: the cost of justice is already spent."),
    ("s4_stay", "01-134", "samuel", "Stay tonight.",
     "Quiet, warm and weary. Hospitality, and a man who needs the night to think and to pray. Gentle, unhurried."),
]
GRID = [(ex, cfg) for ex in (0.4, 0.7, 1.0) for cfg in (0.3, 0.5)]


def ref(role):
    """The locked voice, or candidate 0 until Cody locks one (ponytail: tests only; finals need a locked voice)."""
    p = f"{K}/cast/{role}.wav"
    return p if os.path.exists(p) else f"{K}/cast/{role}_c0.wav"


def pick(ids):
    return [l for l in LINES if not ids or l[0] in ids]


def perform():
    from chatterbox.tts import ChatterboxTTS
    m = ChatterboxTTS.from_pretrained(device=DEV)
    for lid, _, role, text, _ in pick(sys.argv[2:]):
        for ex, cfg in GRID:
            for s in (7, 8):
                torch.manual_seed(s)
                wav = m.generate(text, audio_prompt_path=ref(role), exaggeration=ex, cfg_weight=cfg, temperature=0.8)
                sf.write(f"{K}/takes/cb_{lid}_ex{ex}_cfg{cfg}_s{s}.wav", wav.squeeze(0).cpu().numpy(), m.sr)
        print("cb", lid, flush=True)


def direct():
    from qwen_tts import Qwen3TTSModel
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map=DEV, dtype=torch.bfloat16 if DEV == "cuda" else torch.float32)
    for lid, _, role, text, how in pick(sys.argv[2:]):
        for s in range(4):
            torch.manual_seed(200 + s)
            wavs, sr = m.generate_voice_design(text=text, language="English", instruct=VOICE[role] + " " + how)
            sf.write(f"{K}/takes/qd_{lid}_s{s}.wav", wavs[0], sr)
        print("qd", lid, flush=True)


def abtest():
    """A/B taste test: for each AB_LINES role and version (a = §21, b = light Levantine), clone the lines from
    cast/<role>[_b]_c0.wav, 3 takes each, keep the first take whose words are right, join with 0.8 s gaps
    -> ab/<role>_<A|B>.wav. Needs `design samuel samuel_b ...` first."""
    import numpy as np
    from chatterbox.tts import ChatterboxTTS
    from faster_whisper import WhisperModel
    m, asr = ChatterboxTTS.from_pretrained(device=DEV), WhisperModel("small.en", device="cpu", compute_type="int8")
    os.makedirs(K + "/ab", exist_ok=True)
    line = {l[0]: l for l in LINES}
    for role, ids in AB_LINES.items():
        for ver, cid in (("A", role), ("B", role + "_b")):
            parts = []
            for lid in ids:
                _, _, _, text, _ = line[lid]
                best = None
                for t in range(3):
                    torch.manual_seed(7 + t)
                    w = m.generate(text, audio_prompt_path=f"{K}/cast/{cid}_c0.wav", exaggeration=0.6, cfg_weight=0.35, temperature=0.8)
                    w = w.squeeze(0).cpu().numpy()
                    sf.write(f"{K}/ab/tmp.wav", w, m.sr)
                    heard = " ".join(x.text for x in asr.transcribe(f"{K}/ab/tmp.wav", language="en")[0])
                    best = w if best is None else best
                    if norm(heard) == norm(text):
                        best = w
                        break
                parts += [best, np.zeros(int(0.8 * m.sr))]
            sf.write(f"{K}/ab/{role}_{ver}.wav", np.concatenate(parts), m.sr)
            print("ab", role, ver, flush=True)


def norm(t):
    return re.sub(r"[^a-z ]", "", t.lower()).split()


def screen():
    import librosa, numpy as np
    from faster_whisper import WhisperModel
    from chatterbox.models.voice_encoder import VoiceEncoder
    from huggingface_hub import hf_hub_download
    from safetensors.torch import load_file
    asr, ve = WhisperModel("small.en", device="cpu", compute_type="int8"), VoiceEncoder()
    ve.load_state_dict(load_file(hf_hub_download("ResembleAI/chatterbox", "ve.safetensors")))  # untrained without this: every sim = 1.0
    ve.eval()
    emb = lambda p: ve.embeds_from_wavs([librosa.load(p, sr=16000)[0]], sample_rate=16000)[0]
    refs = {r: emb(ref(r)) for r in {l[2] for l in LINES}}
    text = {l[0]: (l[2], l[3]) for l in LINES}
    rows = []
    for f in sorted(os.listdir(K + "/takes")):
        if not f.endswith(".wav"):
            continue
        lid = next(l for l in text if f"_{l}_" in f)
        role, want = text[lid]
        heard = " ".join(s.text for s in asr.transcribe(librosa.load(f"{K}/takes/{f}", sr=16000)[0], language="en")[0])
        sim = float(np.dot(emb(f"{K}/takes/{f}"), refs[role]))
        dur = sf.info(f"{K}/takes/{f}").duration
        ok = norm(heard) == norm(want) and sim >= SIM_MIN
        rows.append([lid, f, round(dur, 2), round(sim, 3), ok, heard.strip()])
        print(rows[-1], flush=True)
    with open(f"{K}/takes/screen.csv", "w", newline="") as fh:
        csv.writer(fh).writerows([["line", "file", "seconds", "voice_sim", "keep", "heard"]] + rows)


def convert():
    from chatterbox.vc import ChatterboxVC
    role, src, out = sys.argv[2:5]
    m = ChatterboxVC.from_pretrained(DEV)
    wav = m.generate(src, target_voice_path=ref(role))
    sf.write(out, wav.squeeze(0).cpu().numpy(), m.sr)


if __name__ == "__main__":
    {"design": design, "lock": lock, "abtest": abtest, "perform": perform, "direct": direct, "screen": screen, "convert": convert}[sys.argv[1]]()
