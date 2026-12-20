"""Slice 01 voices (01-122 to 01-135): final-take candidates with emotion direction, on the pod in /workspace/kings.
Same three voices as acting test 01 (refs in tests/acting-test-01/voices/ref_*.wav: copy them to voices/), so every
later scene keeps them. The acting test found the emotion narrow; this run widens each line two ways and screens:

  tts-cb/bin/python   voices.py perform [ids]  # Chatterbox clone from ref_<role>.wav: exaggeration x cfg grid, 2 seeds -> takes/cb_*
  tts-qwen/bin/python voices.py direct  [ids]  # Qwen3-TTS VoiceDesign: role voice + the line's direction, 4 seeds -> takes/qd_*
  tts-cb/bin/python   voices.py screen         # Whisper words + speaker similarity to the ref -> takes/screen.csv
  tts-cb/bin/python   voices.py convert <role> <guide.wav> <out.wav>   # a human guide read in the role's voice (ChatterboxVC)

screen keeps a take only if Whisper hears the exact words and its voice matches the ref (cosine >= SIM_MIN; designed
takes drift in identity, clones don't). Cody picks by ear from the shortlist; nothing is final until he has listened.
ponytail: no loudness or pause editing here; build_audio.py in acting-test-01 does that at the cut.
"""
import csv, os, re, sys
import torch, soundfile as sf

K = "/workspace/kings/voices"
os.makedirs(K + "/takes", exist_ok=True)
SIM_MIN = 0.80
ACCENT = ("A light Levantine Middle Eastern accent, clearly not American and not British; "
          "natural, unhurried, unpolished speech, not a narrator or announcer.")
VOICE = {  # identical to acting-test-01/voices.py DESIGN, so designed takes stay in the same voice family
    "samuel": "An old man in his seventies. A baritone grown thin and dry with age, a slight rasp and a little air in "
              "the voice. Slow, steady and quiet, but the voice carries; measured, few words, small pauses. " + ACCENT,
    "ephraim": "A man of about sixty. A firm mid-low baritone, careful and formal. " + ACCENT,
    "southern": "A sun-worn farmer of about fifty. A low, rough, slightly gravelly voice, plain and simple. " + ACCENT,
}
# id, shot, role, text, direction (what he feels and does with the line; from the script and the slice)
LINES = [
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


def pick(ids):
    return [l for l in LINES if not ids or l[0] in ids]


def perform():
    from chatterbox.tts import ChatterboxTTS
    m = ChatterboxTTS.from_pretrained(device="cuda")
    for lid, _, role, text, _ in pick(sys.argv[2:]):
        for ex, cfg in GRID:
            for s in (7, 8):
                torch.manual_seed(s)
                wav = m.generate(text, audio_prompt_path=f"{K}/ref_{role}.wav", exaggeration=ex, cfg_weight=cfg, temperature=0.8)
                sf.write(f"{K}/takes/cb_{lid}_ex{ex}_cfg{cfg}_s{s}.wav", wav.squeeze(0).cpu().numpy(), m.sr)
        print("cb", lid, flush=True)


def direct():
    from qwen_tts import Qwen3TTSModel
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cuda:0", dtype=torch.bfloat16)
    for lid, _, role, text, how in pick(sys.argv[2:]):
        for s in range(4):
            torch.manual_seed(200 + s)
            wavs, sr = m.generate_voice_design(text=text, language="English", instruct=VOICE[role] + " " + how)
            sf.write(f"{K}/takes/qd_{lid}_s{s}.wav", wavs[0], sr)
        print("qd", lid, flush=True)


def norm(t):
    return re.sub(r"[^a-z ]", "", t.lower()).split()


def screen():
    import librosa, numpy as np
    from faster_whisper import WhisperModel
    from chatterbox.models.voice_encoder import VoiceEncoder
    asr, ve = WhisperModel("small.en", device="cpu", compute_type="int8"), VoiceEncoder().eval()
    emb = lambda p: ve.embeds_from_wavs([librosa.load(p, sr=16000)[0]], sample_rate=16000)[0]
    refs = {r: emb(f"{K}/ref_{r}.wav") for r in VOICE}
    text = {l[0]: (l[2], l[3]) for l in LINES}
    rows = []
    for f in sorted(os.listdir(K + "/takes")):
        if not f.endswith(".wav"):
            continue
        lid = next(l for l in text if f"_{l}_" in f)
        role, want = text[lid]
        heard = " ".join(s.text for s in asr.transcribe(f"{K}/takes/{f}", language="en")[0])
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
    m = ChatterboxVC.from_pretrained("cuda")
    wav = m.generate(src, target_voice_path=f"{K}/ref_{role}.wav")
    sf.write(out, wav.squeeze(0).cpu().numpy(), m.sr)


if __name__ == "__main__":
    {"perform": perform, "direct": direct, "screen": screen, "convert": convert}[sys.argv[1]]()
