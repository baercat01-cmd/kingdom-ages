"""ElevenLabs takes of Episode 1 lines, for comparing against the free local voices (voices.py).

  python tools/voices/eleven.py voices                          # list the voices in your account (add library voices first)
  python tools/voices/eleven.py takes role="voice name" ... [line ids]
      e.g. takes landowner_man="Brian" daughter="Lily" southern="Bill" m1_not_without g1_always
Key: the env var ELEVENLABS_API_KEY, or the file KingsData/secrets/elevenlabs.txt (outside the repo; never commit it).
Writes KingsData/voices/takes/el_<line>_s<n>.wav (3 takes each, 24 kHz). Lines and directions come from voices.py LINES.
ponytail: the free plan's audio may not be published (no commercial licence); this is for listening only until a paid month.
"""
import ast, json, os, sys, urllib.request, wave

K = "C:/Users/baerc/KingsData/voices"
HERE = os.path.dirname(os.path.abspath(__file__))
KEYFILE = "C:/Users/baerc/KingsData/secrets/elevenlabs.txt"
KEY = os.environ.get("ELEVENLABS_API_KEY") or (open(KEYFILE).read().strip() if os.path.exists(KEYFILE) else "")
API = "https://api.elevenlabs.io/v1"


def lines():
    """voices.py LINES without importing torch: parse the file."""
    tree = ast.parse(open(os.path.join(HERE, "voices.py"), encoding="utf-8").read())
    node = next(n for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "LINES")
    return ast.literal_eval(node.value)


def call(path, body=None):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None,
                                 headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def my_voices():
    return json.loads(call("/voices"))["voices"]


def main():
    if not KEY:
        sys.exit("No key: set ELEVENLABS_API_KEY or put it in " + KEYFILE)
    if sys.argv[1] == "voices":
        for v in my_voices():
            print(v["voice_id"], v["name"], v.get("labels", {}))
        return
    cast = dict(a.split("=", 1) for a in sys.argv[2:] if "=" in a)
    ids = [a for a in sys.argv[2:] if "=" not in a]
    have = my_voices()
    vid = {r: next(v["voice_id"] for v in have if n.lower() in v["name"].lower()) for r, n in cast.items()}
    os.makedirs(K + "/takes", exist_ok=True)
    for lid, _, role, text, how in lines():
        if role not in vid or (ids and lid not in ids):
            continue
        for s in range(3):
            body = {"text": text, "model_id": "eleven_v3", "seed": 100 + s,
                    "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}
            # eleven_v3 takes the direction as a bracketed tag in the text; first clause only, it reads best short
            body["text"] = "[%s] %s" % (how.split(".")[0].lower(), text)
            try:
                pcm = call("/text-to-speech/%s?output_format=pcm_24000" % vid[role], body)
            except urllib.error.HTTPError as e:  # no v3 on this plan: plain read on multilingual v2
                print("v3 refused (%s), multilingual_v2" % e.code)
                body.update(text=text, model_id="eleven_multilingual_v2")
                pcm = call("/text-to-speech/%s?output_format=pcm_24000" % vid[role], body)
            with wave.open("%s/takes/el_%s_s%d.wav" % (K, lid, s), "w") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
        print("el", lid, flush=True)


if __name__ == "__main__":
    main()
