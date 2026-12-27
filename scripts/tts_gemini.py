#!/usr/bin/env python3
"""Gemini TTS for TORBO. Voice is ALWAYS Puck (enforced).

Usage:
  python3 scripts/tts_gemini.py --text-file pipeline/DATE/clip1/voice.txt --out pipeline/DATE/clip1/voice.wav

- The API key is read from the environment only (GEMINI_API_KEY, else GOOGLE_API_KEY).
  It is never printed, logged or written to disk.
- Models are tried in the order given in config/settings.json -> voice.models.
- Output: 48 kHz mono 16-bit WAV, leading/trailing silence trimmed, loudness left raw
  (sound.py normalises the voice in the final mix).
"""
import argparse, base64, json, os, subprocess, sys, tempfile, time, urllib.error, urllib.request, wave

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICE = "Puck"  # never changes


def settings():
    with open(os.path.join(ROOT, "config", "settings.json"), encoding="utf-8") as f:
        return json.load(f)


def api_key():
    k = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not k:
        sys.exit("ERROR: GEMINI_API_KEY / GOOGLE_API_KEY is not set in the environment.")
    return k


def call(model, prompt, key):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}},
        },
    }
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(req, timeout=300) as r:
        data = json.load(r)
    parts = data["candidates"][0]["content"]["parts"]
    for p in parts:
        inline = p.get("inlineData") or p.get("inline_data")
        if inline and inline.get("data"):
            return base64.b64decode(inline["data"]), inline.get("mimeType", "audio/L16;rate=24000")
    raise RuntimeError("no audio in response")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text-file", required=True, help="spoken text (voice.txt), Arabic with phonetic spellings")
    ap.add_argument("--out", required=True)
    ap.add_argument("--voice", default=VOICE, help="must be Puck")
    ap.add_argument("--model", help="override model (default: settings voice.models in order)")
    a = ap.parse_args()
    if a.voice != VOICE:
        sys.exit(f"ERROR: voice is locked to {VOICE}.")
    cfg = settings()["voice"]
    if cfg.get("voice_name") != VOICE:
        sys.exit("ERROR: config/settings.json voice.voice_name must be Puck.")
    text = open(a.text_file, encoding="utf-8").read().strip()
    style = (cfg.get("style_prompt") or "").strip()
    prompt = (style + "\n\n" + text) if style else text
    models = [a.model] if a.model else cfg["models"]
    key = api_key()
    last = None
    for model in models:
        for attempt in range(3):
            try:
                pcm, mime = call(model, prompt, key)
                rate = 24000
                if "rate=" in mime:
                    rate = int(mime.split("rate=")[1].split(";")[0])
                raw = tempfile.mktemp(suffix=".wav")
                with wave.open(raw, "wb") as w:
                    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
                # trim silence at both ends, resample to 48k
                af = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
                      "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse")
                if cfg.get("tempo", 1.0) != 1.0:
                    af += f",atempo={cfg['tempo']}"
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", af,
                                "-ar", "48000", "-ac", "1", a.out], check=True)
                os.remove(raw)
                dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                            "-of", "csv=p=0", a.out], capture_output=True, text=True).stdout)
                print(json.dumps({"ok": True, "model": model, "voice": VOICE, "out": a.out,
                                  "duration_s": round(dur, 2)}, ensure_ascii=False))
                return
            except urllib.error.HTTPError as e:
                msg = e.read().decode(errors="replace")[:300]
                last = f"{model}: HTTP {e.code} {msg}"
                if e.code in (400, 403, 404) or (e.code == 429 and attempt >= 1):
                    break  # try next model
                time.sleep(5 * (attempt + 1))
            except Exception as e:  # noqa
                last = f"{model}: {type(e).__name__}: {e}"
                time.sleep(5 * (attempt + 1))
    sys.exit(f"ERROR: TTS failed. Last error: {last}")


if __name__ == "__main__":
    main()
