"""Factory Decode sitcom EP1 v2 voices, Gemini 3.8 Flash TTS. PC-la double-click pannunga.
Key PC-la mattum irukkum (home folder, .gemini_key). Repo-vukku pogaadhu.
Oru clip mattum thirumba venumna:  py audio_edukka.py clip5"""
import base64, getpass, json, pathlib, sys, urllib.error, urllib.request, wave
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts:generateContent"
VOICE = {"Raju": "Enceladus", "Murugan": "Algenib", "Karthik": "Puck", "Selvi": "Kore"}
CLIPS = {
 "clip4": [
  ("Selvi", "stressed factory supervisor, fast and sharp, natural Chennai Tamil", "Kaalaila aaru manikku lorry varum Raju! Line odanum!"),
  ("Raju", "defensive and whiny, sleepy night shift operator, natural Chennai Tamil", "Naan enna madam pannuven? PLC thaan pochu!"),
  ("Raju", "suddenly hopeful, trying to hide his happiness", "Appo... moonu naal leave-aa madam?"),
  ("Raju", "sleepy, completely innocent, soft, as if nothing is wrong", "Tea time anna."),
 ],
 "clip5": [
  ("Selvi", "worried, low voice, afraid of the answer, natural Chennai Tamil", "Evlo aagum?"),
  ("Karthik", "young nerdy intern, proud and casual, does not notice the tension", "Rendu latcham madam."),
  ("Karthik", "quickly taking credit, over-confident, a little too loud", "Adhaan anna, naanum hardware problem-nu thaan sonnen!"),
 ],
 "clip6": [("Murugan", "very calm old technician, slow, dry, tired of everyone, deep voice, natural Chennai Tamil", "Ellaarum pesi mudichiteengala?")],
}

def body(turns):
    who = list(dict.fromkeys(t[0] for t in turns))
    v = lambda n: {"prebuiltVoiceConfig": {"voiceName": VOICE[n]}}
    multi = len(who) > 1
    parts = [{"text": x, "speech_metadata": {"style": s, **({"speaker": w} if multi else {})}} for w, s, x in turns]
    speech = {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [{"speaker": w, "voiceConfig": v(w)} for w in who]}} if multi \
        else {"voiceConfig": v(who[0])}
    return {"contents": [{"role": "user", "parts": parts}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": speech}}

def fetch(turns, key):
    r = urllib.request.Request(URL, json.dumps(body(turns)).encode(), {"Content-Type": "application/json", "x-goog-api-key": key})
    a = json.load(urllib.request.urlopen(r, timeout=180))
    return base64.b64decode(next(p["inlineData"]["data"] for p in a["candidates"][0]["content"]["parts"] if "inlineData" in p))

def save(path, data):
    if data[:4] == b"RIFF":
        path.write_bytes(data)
    else:  # headerless 24 kHz PCM
        with wave.open(str(path), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(data)

def main():
    here = pathlib.Path(__file__).resolve().parent
    kf = pathlib.Path.home() / ".gemini_key"
    key = kf.read_text().strip() if kf.exists() else ""
    if not key:
        key = getpass.getpass("Gemini API key paste panni Enter (screen-la theriyaadhu): ").strip()
    names = [a for a in sys.argv[1:] if a in CLIPS] or [c for c in CLIPS if not (here / f"{c}.wav").exists()]
    if not names:
        print("Moonu clip-um already irukku. Thirumba venumna: py audio_edukka.py clip5")
    for c in names:
        print(c, "edukkuren...")
        try:
            save(here / f"{c}.wav", fetch(CLIPS[c], key))
        except urllib.error.HTTPError as e:
            print("  Google error", e.code, e.read().decode("utf8", "replace")[:400])
            if e.code == 429: print("  Innaikku limit mudinjirukkum. Naalaikku thirumba run pannunga.")
            if e.code in (400, 401, 403): kf.unlink(missing_ok=True); print("  Key sari-yaa paarunga, thirumba run panna ketkum.")
            return
        except (OSError, KeyError, StopIteration) as e:
            print("  Audio varala:", repr(e)[:200]); return
        kf.write_text(key)
        print("  OK:", here / f"{c}.wav")
    print("Mudinjadhu. clip4, clip5, clip6 wav-a chat-la anuppunga.")

if __name__ == "__main__":
    main()
    input("Enter azhuthunga...")
