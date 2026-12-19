#!/usr/bin/env python3
"""On-screen subtitles for a TORBO clip: one sentence at a time, timed to the voice.

  python3 scripts/make_subs.py <clip_dir>

Reads
  <clip>/subs.txt          what is SHOWN: the same lines as voice.txt, in written form
                           (Latin digits, product names in Latin letters). Same line count,
                           same sentence breaks (. ؟ ? !) as voice.txt.
  <clip>/voice.txt         what is SPOKEN (used to time each sentence)
  <clip>/align/lines.json  start/end of every voice line   (scripts/align_voice.py)
  <clip>/align/words.json  whisper word timestamps
Writes
  <clip>/video/subs.json   [{a, b, s}]
  <clip>/video/video.html  the line "window.SUBS = ...; // SUBS-AUTO" is replaced with the cues

Sentences longer than MAXC characters are split at "،" / ":" / "؛", then at the word nearest the middle,
so each subtitle is one or two short lines. Prints a JSON summary; exit code 1 when something must be fixed.
"""
import difflib, json, os, re, sys

AR_DIAC = re.compile(r"[\u064B-\u0652\u0670\u0640]")


def norm(w):
    w = AR_DIAC.sub("", w.lower())
    w = re.sub(r"[إأآا]", "ا", w); w = w.replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    return re.sub(r"[^\w]", "", w)


def token_map(stoks, words):
    """Index of the whisper word heard for every script token (fuzzy, like align_voice.py)."""
    htoks = [norm(w["w"]) for w in words]
    sm = difflib.SequenceMatcher(a=[norm(t) for t in stoks], b=htoks, autojunk=False)
    s2h = [None] * len(stoks)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                s2h[i1 + k] = j1 + k
        elif tag == "replace":
            for k in range(i2 - i1):
                s2h[i1 + k] = j1 + int(k * (j2 - j1) / max(1, i2 - i1))
    known = [(i, h) for i, h in enumerate(s2h) if h is not None]
    for i in range(len(s2h)):
        if s2h[i] is None:
            prev = max((k for k in known if k[0] < i), default=None, key=lambda k: k[0])
            nxt = min((k for k in known if k[0] > i), default=None, key=lambda k: k[0])
            if prev and nxt:
                s2h[i] = prev[1] + round((i - prev[0]) * (nxt[1] - prev[1]) / (nxt[0] - prev[0]))
            else:
                s2h[i] = prev[1] if prev else (nxt[1] if nxt else 0)
    return [min(len(words) - 1, max(0, h)) for h in s2h]

MAXC = 58          # longest subtitle (characters) before it is split: two short lines on screen
JOIN = {"عشان", "بس", "لين", "يعني", "اللي", "لأن", "إذا", "وإذا", "بعدها", "ثم", "أو", "ولا", "مع", "حتى"}
END_RX = re.compile(r"(?<=[.؟?!])\s+")
SOFT_RX = re.compile(r"(?<=[،:؛,])\s+")


def sentences(line):
    return [x.strip() for x in END_RX.split(line.strip()) if x.strip()]


def split_long(s):
    if len(s) <= MAXC:
        return [s]
    parts, out = [p.strip() for p in SOFT_RX.split(s) if p.strip()], []
    # glue tiny pieces back together while they still fit
    buf = ""
    for p in parts:
        nx = (buf + " " + p).strip()
        if buf and len(nx) > MAXC:
            out.append(buf); buf = p
        else:
            buf = nx
    if buf:
        out.append(buf)
    res = []
    for p in out:
        while len(p) > MAXC:
            ws = p.split()
            if len(ws) < 2:
                break
            # cut near the middle, preferring to start the second half with a joining word (و…، عشان، بس…)
            cost = lambda i: abs(len(" ".join(ws[:i])) - len(p) / 2) - (8 if ws[i] in JOIN or (ws[i].startswith("و") and len(ws[i]) > 3) else 0)
            best = min(range(1, len(ws)), key=cost)
            res.append(" ".join(ws[:best])); p = " ".join(ws[best:])
        res.append(p)
    return res


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    clip = os.path.abspath(sys.argv[1])
    j = lambda *p: os.path.join(clip, *p)
    warn, err = [], []
    voice = [l.strip() for l in open(j("voice.txt"), encoding="utf-8") if l.strip()]
    if os.path.exists(j("subs.txt")):
        shown = [l.strip() for l in open(j("subs.txt"), encoding="utf-8") if l.strip()]
    else:
        shown = voice[:]
        warn.append("subs.txt missing: used voice.txt as is (numbers spelled out as words). Write subs.txt and re-run.")
    al = json.load(open(j("align", "lines.json"), encoding="utf-8"))
    lines = al["lines"] if isinstance(al, dict) else al
    words = json.load(open(j("align", "words.json"), encoding="utf-8"))
    if len(shown) != len(voice):
        err.append(f"subs.txt has {len(shown)} lines, voice.txt has {len(voice)}: they must match line for line.")
    if len(lines) != len(voice):
        err.append(f"align/lines.json has {len(lines)} lines, voice.txt has {len(voice)}: re-run align_voice.py.")
    if err:
        print(json.dumps({"ok": False, "errors": err, "warnings": warn}, ensure_ascii=False)); sys.exit(1)

    # every spoken token -> the whisper word heard for it
    vt = [(li, t) for li, l in enumerate(voice) for t in l.split()]
    s2h = token_map([t for _, t in vt], words) if words else []
    cues, pos = [], 0
    for li, (L, vline, sline) in enumerate(zip(lines, voice, shown)):
        a0, b0 = float(L["start"]), float(L["end"])
        vs, ss = sentences(vline), sentences(sline)
        line0 = pos; pos += len(vline.split())
        heard = lambda i0, i1: (words[s2h[i0]]["start"], words[s2h[i1 - 1]]["end"])  # tokens [i0, i1) of the whole text
        spans = []   # (start, end, first token, spoken sentence) for each shown sentence
        if len(vs) == len(ss) and s2h:
            i0 = line0
            for k, v in enumerate(vs):
                i1 = i0 + len(v.split()); a, b = heard(i0, i1)
                a = a0 if k == 0 else max(a, spans[-1][1] if spans else a0); b = b0 if k == len(vs) - 1 else b
                spans.append((a, max(b, a + 0.3), i0, v)); i0 = i1
        else:
            warn.append(f"line {li + 1}: {len(ss)} sentences shown vs {len(vs)} spoken; timed by length instead.")
            tot = sum(len(x) for x in ss) or 1; t = a0
            for x in ss:
                d = (b0 - a0) * len(x) / tot; spans.append((t, t + d, None, None)); t += d
        # split long sentences; a cut after a comma/colon is timed where the voice reaches the same comma,
        # any other cut shares the sentence time by length
        for (a, b, i0, v), s_ in zip(spans, ss):
            parts = split_long(s_); cuts = [a]
            for k in range(1, len(parts)):
                t = None; n_soft = len(re.findall(r"[،:؛,]", " ".join(parts[:k])))
                if v and n_soft and re.search(r"[،:؛,]$", parts[k - 1]):
                    seen = 0
                    for m, w in enumerate(v.split()):
                        seen += len(re.findall(r"[،:؛,]", w))
                        if seen >= n_soft and m + 1 < len(v.split()):
                            t = words[s2h[i0 + m + 1]]["start"]; break
                if t is None or not (cuts[-1] + 0.3 < t < b - 0.3):
                    tot = sum(len(p) for p in parts) or 1
                    t = a + (b - a) * sum(len(p) for p in parts[:k]) / tot
                cuts.append(t)
            cuts.append(b)
            for p, ta, tb in zip(parts, cuts, cuts[1:]):
                cues.append({"a": round(ta, 2), "b": round(tb, 2), "s": p})
    # close small gaps so the band doesn't blink between sentences of one breath
    for k in range(len(cues) - 1):
        gap = cues[k + 1]["a"] - cues[k]["b"]
        if 0 < gap < 0.35:
            cues[k]["b"] = cues[k + 1]["a"]
        if cues[k + 1]["a"] < cues[k]["b"]:
            cues[k + 1]["a"] = cues[k]["b"]
    short = [c["s"] for c in cues if c["b"] - c["a"] < 0.7]
    if short:
        warn.append(f"{len(short)} subtitle(s) shorter than 0.7 s: " + " | ".join(short[:3]))

    os.makedirs(j("video"), exist_ok=True)
    json.dump(cues, open(j("video", "subs.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    page = j("video", "video.html")
    if os.path.exists(page):
        html = open(page, encoding="utf-8").read()
        rx = re.compile(r"^window\.SUBS = .*?; // SUBS-AUTO$", re.M)
        if not rx.search(html):
            err.append("video.html has no 'window.SUBS = ...; // SUBS-AUTO' line: it was made from an old template.")
        else:
            html = rx.sub(lambda m: "window.SUBS = " + json.dumps(cues, ensure_ascii=False) + "; // SUBS-AUTO", html, count=1)
            open(page, "w", encoding="utf-8").write(html)
    else:
        warn.append("video/video.html not found yet: run build_clip.py prep first, then re-run this script.")
    print(json.dumps({"ok": not err, "subs": len(cues), "longest": max((len(c["s"]) for c in cues), default=0),
                      "errors": err, "warnings": warn}, ensure_ascii=False))
    sys.exit(1 if err else 0)


if __name__ == "__main__":
    main()
