"""Character voices made to a written description by ElevenLabs, through the fal account (E01-96: Cody, 2026-12-25, "Yes" to up to $1).

  python tools/voices/design.py NAME ...     asks for one voice each (three readings come back) -> KingsData/voices/design/<NAME>/<seed>-<n>.mp3
Every request is written to the shot ledger BEFORE it is sent, at the most it could cost, and counts against Cody's cap; this test stops at LIMIT cents.
  python tools/voices/design.py farmer:Bill  the same lines read by one of ElevenLabs' ready voices (eleven-v4) -> <NAME>/Bill.mp3. On 2026-12-25 the design service failed on fal's side every time; this works.
The girl is not designed here: the service refuses a described child's voice, and hers is already kept in her first clip (E01-90).
A voice Cody keeps is held by the voice id in its reply.json."""
import json, math, pathlib, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "shots"))
import shot as S
URL, OUT, LIMIT, WHAT = "https://queue.fal.run/fal-ai/elevenlabs/text-to-voice/design/eleven-v3", pathlib.Path("C:/Users/baerc/KingsData/voices/design"), 100, "voice-test-1"
REAL = " Sounds like a real person recorded close on location for a serious historical film, natural and unhurried, never a narrator, never theatrical. Plain English with only the faintest warm Middle Eastern colour. Perfect audio quality, no music, no room echo."
SAMUEL = "He will take your fields. [pause] Your vineyards. Your olive groves. The best of them. [long pause] And you... you will be his servants. [quietly] And on that day you will cry out, because of the king you chose for yourselves. [long pause] And the Lord will not answer you on that day."
VOICES = {  # name: (who is speaking, seed, what is said)
    "samuel-a": ("A man in his sixties who has judged his people all his life. Dry, low, worn voice with a little gravel and breath in it. Measured, few words, long pauses. Quiet but it carries, tired and grieved, with complete authority.", 11, SAMUEL),
    "samuel-b": ("A very old weathered man, deep and hoarse, thin at the edges with age, every word weighed. He is not shouting: a judge reading out terms to people he loves and is losing. Slow, stern, sad.", 23, SAMUEL),
    "farmer": ("A poor farmer of about forty-four, sun-beaten and thin. Low, plain, slightly rough voice, slow to speak, holding his anger down. An ordinary working man, not a hero.", 5, "[quietly] Who told you to do this? [long pause] A week. My daughter came home with an empty jar. She'd never had to pay before. His men had rolled a stone over the mouth of the well. [pause] I went back with her."),
    "hired-man": ("A man of about thirty, hired to guard a well. Low, flat, a little bored and hard, offhand, almost lazy. He does not raise his voice because he does not need to.", 7, "[flatly] Not without something for it. [long pause] Not any more. [long pause] [offhand] Ask him. [long pause] Not without something for it. [pause] Not any more. [pause] Ask him."),
    "girl": ("A village girl of about ten. Small, clear, light, natural child's voice, serious and steady, quiet and a little puzzled, not cute and not acted.", 9, "[quietly] We've always drawn here. [long pause] [puzzled] They want something for the water. [long pause] We've always drawn here. [pause] They want something for the water."),
}


def pay(take, most, url, body):
    """Reserve the money, then ask; None when stopped, refused or failed."""
    used = sum(e["cents"] for e in S.ledger() if e["event"] == "reserve" and e.get("shot") == WHAT)
    if used + most > LIMIT or S.spent() + most > S.cap(): sys.exit(f"STOPPED: {take} could cost {most} cents; {used} of {LIMIT} used in this test, ${S.spent()/100:.2f} of ${S.cap()/100:.2f} in all")
    S.write(event="reserve", shot=WHAT, version=1, take=take, cents=most); r = S.call("POST", url, json=body)
    if r.status_code >= 300: S.write(event="refused", shot=WHAT, version=1, take=take, status=r.status_code, message=r.text[:300]); print(take, "refused", r.status_code, r.text[:300]); return None
    j = r.json(); S.write(event="job", shot=WHAT, version=1, take=take, response_url=j["response_url"], status_url=j["status_url"])
    for _ in range(90):
        if S.call("GET", j["status_url"]).json().get("status") == "COMPLETED": break
        time.sleep(2)
    r = S.call("GET", j["response_url"]); a = r.json()
    if r.status_code >= 300: S.write(event="failed", shot=WHAT, version=1, take=take, message=r.text[:300]); print(take, "failed", r.text[:300]); return None
    return a


def main(names):
    with S.Lock():
        for name in names:
            if ":" in name:
                name, v = name.split(":"); text = VOICES[name][2]; f = OUT / name / f"{v}.mp3"; f.parent.mkdir(parents=True, exist_ok=True)
                if f.exists(): print(f, "already made"); continue
                a = pay(f"{name}:{v}", math.ceil(len(text) * .08 / 10), "https://queue.fal.run/elevenlabs/tts/eleven-v4", dict(text=text, voice=v, stability=.35, seed=VOICES[name][1], output_format="mp3_44100_192"))
                if a and "audio" in a: f.write_bytes(S.fetch(a["audio"]["url"])); print(f, flush=True)
                continue
            who, seed, text = VOICES[name]; d = OUT / name; d.mkdir(parents=True, exist_ok=True)
            if (d / "reply.json").exists(): print(name, "already made"); continue
            a = pay(name, math.ceil(3 * len(text) * .1 / 10), URL, dict(prompt=who + REAL, text=text, auto_generate_text=False, seed=seed, guidance_scale=4, output_format="mp3_44100_128"))
            if not a or "previews" not in a: continue
            (d / "reply.json").write_text(json.dumps(a, indent=1), encoding="utf-8")
            for i, p in enumerate(a["previews"]): (d / f"{seed}-{i}.mp3").write_bytes(S.fetch(p["audio"]["url"]))
            print(name, len(a["previews"]), "readings,", [round(p["duration_seconds"], 1) for p in a["previews"]], "s", flush=True)
    print(f"${S.spent()/100:.2f} of ${S.cap()/100:.2f} used")


if __name__ == "__main__": main(sys.argv[1:] or list(VOICES))
