"""Acting test 01 voices, run on the pod in /workspace/kings (venvs from pod_setup.sh; export HF_HOME=/workspace/hf).

  tts-qwen/bin/python voices.py design            # Qwen3-TTS VoiceDesign -> ref_<role>_c0/_c1.wav, 2 candidates each
  tts-cb/bin/python   voices.py pick samuel=c0 ephraim=c0 southern=c0
                                                  # chosen candidate -> ref_<role>.wav, cut to about 10 s at a pause
  tts-cb/bin/python   voices.py perform [ids]     # Chatterbox from ref_<role>.wav -> lines/<id>_t<n>.wav, 3 takes

Line ids, roles and per-line settings live in LINES below (exaggeration / cfg_weight from the script's parentheticals).
"""
import sys, os
import torch, soundfile as sf

OUT = "/workspace/kings/voices"
os.makedirs(OUT + "/lines", exist_ok=True)

ACCENT = ("A light Levantine Middle Eastern accent, clearly not American and not British; "
          "natural, unhurried, unpolished speech, not a narrator or announcer.")
DESIGN = {
    "samuel": ("An old man in his seventies. A baritone grown thin and dry with age, a slight rasp and a little "
               "air in the voice. Slow, steady and quiet, but the voice carries; measured, few words, small pauses. "
               "Grave, warm and weary, with quiet authority. " + ACCENT,
               "I have walked the same circuit every year since I was young. Bethel, Gilgal, Mizpah, and home again "
               "to Ramah. The road does not change. It is the men on it who change."),
    "ephraim": ("A man of about sixty. A firm mid-low baritone, careful and formal, a little tight with nerves he "
                "keeps under control. He chooses each word, like a man who must answer for what the group says. "
                + ACCENT,
                "We came up from the valley at first light, all of us together. We have talked it over for three "
                "nights, and we are agreed on what must be said to him."),
    "southern": ("A sun-worn farmer of about fifty. A low, rough, slightly gravelly voice, plain and simple, tired "
                 "but steady. He speaks slowly and without any flourish. " + ACCENT,
                 "My father dug that well. He was still digging when I was old enough to carry the earth away. "
                 "Three men walked with me to Beersheba, and three men walked home."),
}

# id, role, text, exaggeration, cfg_weight  (lower cfg = slower, more deliberate; higher exaggeration = more feeling)
LINES = [
    ("s1_here_then", "samuel", "Here, then.", 0.45, 0.4),
    ("e1_demand", "ephraim", "Look. You have grown old, and your sons have not walked in your ways. "
                             "Now appoint a king for us, to judge us, like all the nations.", 0.5, 0.4),
    ("s2_my_sons", "samuel", "My sons.", 0.7, 0.25),
    ("f1_witnesses", "southern", "They would not hear my witnesses.", 0.55, 0.4),
    ("s3_where", "samuel", "Where are they?", 0.55, 0.5),
    ("f2_at_home", "southern", "At home.", 0.5, 0.35),
    ("f3_walk_again", "southern", "I could not ask them to walk again.", 0.7, 0.3),
    ("s4_stay", "samuel", "Stay tonight.", 0.35, 0.3),
]


def design():
    from qwen_tts import Qwen3TTSModel
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cuda:0",
                                      dtype=torch.bfloat16)
    for role, (instruct, text) in DESIGN.items():
        for k in range(2):
            torch.manual_seed(100 + k)
            wavs, sr = m.generate_voice_design(text=text, language="English", instruct=instruct)
            sf.write(f"{OUT}/ref_{role}_c{k}.wav", wavs[0], sr)
            print(role, k, len(wavs[0]) / sr, "s")


def perform(takes=3):
    from chatterbox.tts import ChatterboxTTS
    m = ChatterboxTTS.from_pretrained(device="cuda")
    only = sys.argv[2:]  # optional line ids
    for lid, role, text, ex, cfg in LINES:
        if only and lid not in only:
            continue
        for t in range(takes):
            torch.manual_seed(7 + t)
            wav = m.generate(text, audio_prompt_path=f"{OUT}/ref_{role}.wav", exaggeration=ex, cfg_weight=cfg,
                             temperature=0.8)
            sf.write(f"{OUT}/lines/{lid}_t{t}.wav", wav.squeeze(0).cpu().numpy(), m.sr)
            print(lid, t, wav.shape[-1] / m.sr, "s")


def pick():
    import numpy as np
    for arg in sys.argv[2:]:
        role, c = arg.split("=")
        y, sr = sf.read(f"{OUT}/ref_{role}_{c}.wav")
        if len(y) / sr > 11.5:  # cut at the quietest 0.2 s between 9 and 11.5 s
            w, step = int(.2 * sr), int(.02 * sr)
            e = [np.sqrt(np.mean(y[i:i + w] ** 2)) for i in range(int(9 * sr), int(11.5 * sr), step)]
            y = y[:int(9 * sr) + int(np.argmin(e)) * step + w // 2]
        sf.write(f"{OUT}/ref_{role}.wav", y, sr)
        print(role, c, round(len(y) / sr, 2), "s")


if __name__ == "__main__":
    {"design": design, "pick": pick, "perform": perform}[sys.argv[1]]()
