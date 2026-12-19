#!/usr/bin/env python3
"""Align a TTS voice file to its script lines (one line per shot) with faster-whisper word timestamps.

  python3 scripts/align_voice.py <voice.txt> <voice.wav> <out_dir>

Writes:
  <out_dir>/words.json  [{w, start, end}]           every recognised word
  <out_dir>/lines.json  [{i, text, start, end}]      start/end of each script line in the audio (use for B beats)
  <out_dir>/transcript.txt                           what whisper heard (check tech terms were pronounced right)
Lines are matched by fuzzy word alignment (Arabic normalised; numbers spoken as words still map by position).
"""
import json, os, re, subprocess, sys, difflib
import numpy as np

AR_DIAC = re.compile(r"[ً-ْٰـ]")


def norm(w):
    w = AR_DIAC.sub("", w.lower())
    w = re.sub(r"[إأآا]", "ا", w); w = w.replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    w = re.sub(r"[^\w]", "", w)
    return w


def main():
    txt, wav, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    lines = [l.strip() for l in open(txt, encoding="utf-8").read().splitlines() if l.strip()]
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, np.float32)
    from faster_whisper import WhisperModel
    model = WhisperModel(os.environ.get("WHISPER_MODEL", "large-v3-turbo"), device="cpu", compute_type="int8")
    segs, info = model.transcribe(audio, language="ar", word_timestamps=True, vad_filter=False,
                                  initial_prompt=" ".join(lines)[:600])
    words = []
    for s in segs:
        for w in (s.words or []):
            words.append({"w": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)})
    dur = len(audio) / 16000
    json.dump(words, open(os.path.join(out, "words.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    open(os.path.join(out, "transcript.txt"), "w", encoding="utf-8").write(" ".join(w["w"] for w in words))

    # script tokens with their line index
    stoks, sline = [], []
    for i, l in enumerate(lines):
        for t in l.split():
            stoks.append(norm(t)); sline.append(i)
    htoks = [norm(w["w"]) for w in words]
    sm = difflib.SequenceMatcher(a=stoks, b=htoks, autojunk=False)
    s2h = [None] * len(stoks)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                s2h[i1 + k] = j1 + k
        elif tag == "replace":  # different lengths (e.g. "5070" vs "خمسين سبعين"): spread proportionally
            for k in range(i2 - i1):
                s2h[i1 + k] = j1 + int(k * (j2 - j1) / max(1, i2 - i1))
    # fill gaps by interpolation
    known = [(i, h) for i, h in enumerate(s2h) if h is not None]
    for i in range(len(s2h)):
        if s2h[i] is None:
            prev = max([k for k in known if k[0] < i], default=None, key=lambda k: k[0])
            nxt = min([k for k in known if k[0] > i], default=None, key=lambda k: k[0])
            if prev and nxt:
                s2h[i] = prev[1] + round((i - prev[0]) * (nxt[1] - prev[1]) / (nxt[0] - prev[0]))
            else:
                s2h[i] = prev[1] if prev else (nxt[1] if nxt else 0)
    res = []
    for li, l in enumerate(lines):
        idx = [s2h[k] for k in range(len(stoks)) if sline[k] == li]
        if not words or not idx:
            res.append({"i": li, "text": l, "start": None, "end": None}); continue
        a, b = max(0, min(idx)), min(len(words) - 1, max(idx))
        res.append({"i": li, "text": l, "start": words[a]["start"], "end": words[b]["end"]})
    # make monotonic and non-overlapping
    for k in range(1, len(res)):
        if res[k]["start"] is not None and res[k - 1]["end"] is not None and res[k]["start"] < res[k - 1]["end"]:
            res[k]["start"] = res[k - 1]["end"]
    json.dump({"duration": round(dur, 3), "lines": res}, open(os.path.join(out, "lines.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    ratio = sm.ratio()
    print(json.dumps({"duration": round(dur, 2), "lines": len(res), "words": len(words), "match_ratio": round(ratio, 3)}))
    for r in res:
        print(f"  {r['i']:2d} {r['start']}-{r['end']}  {r['text'][:60]}")


if __name__ == "__main__":
    main()
