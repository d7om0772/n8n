"""Build the narration timeline + full sound design (voice-over + procedural SFX, no music).

Inputs : audio/vo/vo_1..6.wav (HUMAIN Voice, mul_abdullah, 24 kHz mono)
Outputs: build/timeline.json  (scene timing driven by the real speech)
         build/mix.wav        (48 kHz stereo, pre-loudnorm)
"""
import json, os, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, resample_poly

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
rng = np.random.default_rng(7)

# ---------------------------------------------------------------- timing rules
START = 0.20        # first sentence starts at 0.2 s
GAP = 0.12          # end of sentence -> start of next (<= 0.2 s)
TR_DUR = 0.40       # scene transition length (0.3-0.4 s)
TR_LEAD = 0.08      # transition starts on the last word (before speech end)
#   => next sentence starts TR_DUR - TR_LEAD - GAP = 0.20 s before transition end
TAIL = 2.40         # after last word: chime, calm hold, fade to cream


def load_wav(p):
    w = wave.open(p)
    sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    return x, sr


def speech_bounds(x, sr):
    hop = int(sr * 0.01)
    fr = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2) + 1e-12) for i in range(0, len(x) - hop, hop)])
    db = 20 * np.log10(fr + 1e-9)
    thr = db.max() - 40
    act = np.where(db > thr)[0]
    on, off = act[0] * 0.01, (act[-1] + 1) * 0.01
    pauses, run = [], 0
    for k in range(act[0], act[-1] + 1):
        if db[k] <= thr:
            run += 1
        else:
            if run * 0.01 >= 0.18:
                ps = (k - run) * 0.01
                pauses.append([round(ps - on, 3), round(k * 0.01 - on, 3)])
            run = 0
    return on, off, pauses


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


# ---------------------------------------------------------------- voice-over
vo = []
for i in range(1, 7):
    x, sr = load_wav(os.path.join(ROOT, "audio", "vo", f"vo_{i}.wav"))
    on, off, pauses = speech_bounds(x, sr)
    pre, post = 0.04, 0.16
    a, b = max(0, int((on - pre) * sr)), min(len(x), int((off + post) * sr))
    seg = x[a:b].copy()
    speech = x[int(on * sr):int(off * sr)]
    seg *= 10 ** ((-23.0 - rms_db(speech)) / 20)          # constant level line-to-line
    fi, fo = int(0.012 * sr), int(0.10 * sr)
    seg[:fi] *= np.linspace(0, 1, fi)
    seg[-fo:] *= np.linspace(1, 0, fo) ** 2
    seg = resample_poly(seg, SR // sr, 1) if SR % sr == 0 else resample_poly(seg, SR, sr)
    vo.append(dict(seg=seg, dur=off - on, pre=on - a / sr, pauses=pauses))

tl = {"fps": 30, "lines": [], "tr": []}
s = START
for i, v in enumerate(vo):
    e = s + v["dur"]
    tl["lines"].append({"s": round(s, 3), "e": round(e, 3), "pauses": v["pauses"]})
    if i < 5:
        tl["tr"].append({"a": round(e - TR_LEAD, 3), "b": round(e - TR_LEAD + TR_DUR, 3)})
        s = e + GAP
end = tl["lines"][-1]["e"] + TAIL
tl["end"] = round(end, 3)
tl["chime"] = round(tl["lines"][-1]["e"] + 0.14, 3)
tl["fadeOut"] = [round(tl["lines"][-1]["e"] + 1.45, 3), round(end - 0.15, 3)]
# scene-1 opener beats (fixed by the brief)
tl["impact"] = 0.40
tl["badge"] = 0.50
tl["title1"] = 0.58

N = int(round(end * SR))
voice = np.zeros(N)
for v, L in zip(vo, tl["lines"]):
    st = int(round((L["s"] - v["pre"]) * SR))
    voice[st:st + len(v["seg"])] += v["seg"][: max(0, N - st)]


# ---------------------------------------------------------------- dsp helpers
def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], btype="band", fs=SR, output="sos"), x)


def lp(x, f, order=2):
    return sosfilt(butter(order, f, btype="low", fs=SR, output="sos"), x)


def hp(x, f, order=2):
    return sosfilt(butter(order, f, btype="high", fs=SR, output="sos"), x)


def noise(n):
    return rng.standard_normal(n)


def pink(n):
    w = noise(n)
    f = np.fft.rfft(w)
    k = np.arange(len(f)); k[0] = 1
    return np.fft.irfft(f / np.sqrt(k), n)


def norm_peak(x, db):
    return x / (np.abs(x).max() + 1e-12) * 10 ** (db / 20)


def svf_sweep(x, f_curve, q=1.4):
    """state-variable band-pass with a time-varying centre frequency"""
    y = np.zeros_like(x); low = band = 0.0
    for i in range(len(x)):
        f = 2 * np.sin(np.pi * f_curve[i] / SR)
        high = x[i] - low - band / q
        band += f * high
        low += f * band
        y[i] = band
    return y


# stereo buses
sfx = np.zeros((N, 2))
amb = np.zeros((N, 2))


def place(bus, sig, t, pan=0.0, pan_end=None):
    st = int(round(t * SR))
    if st >= N:
        return
    sig = sig[: N - st]
    p = np.full(len(sig), pan) if pan_end is None else np.linspace(pan, pan_end, len(sig))
    th = (p + 1) * np.pi / 4
    bus[st:st + len(sig), 0] += sig * np.cos(th)
    bus[st:st + len(sig), 1] += sig * np.sin(th)


# ---------------------------------------------------------------- sound effects
def whoosh(d=0.52):
    n = int(d * SR); u = np.linspace(0, 1, n)
    env = np.sin(np.pi * np.clip(u / 0.62, 0, 1) / 2) ** 2 * np.where(u < 0.62, 1, np.cos(np.pi / 2 * (u - 0.62) / 0.38) ** 2)
    fc = 280 + 1100 * np.sin(np.pi * u) ** 1.5
    y = svf_sweep(noise(n), fc, 1.1) * env
    return norm_peak(lp(y, 2600), -27)


def thud():
    n = int(0.42 * SR); t = np.arange(n) / SR
    f = 52 + 70 * np.exp(-t * 22)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 13)
    knock = lp(noise(n), 420) * np.exp(-t * 60)
    y = body + 0.5 * knock / (np.abs(knock).max() + 1e-9)
    y[: int(0.003 * SR)] *= np.linspace(0, 1, int(0.003 * SR))
    return norm_peak(lp(y, 900), -21)


def pop():
    n = int(0.16 * SR); t = np.arange(n) / SR
    f = 260 + 300 * (1 - np.exp(-t * 45))
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 34)
    y[: int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))
    return norm_peak(lp(y, 1500), -25)


def click():
    n = int(0.03 * SR); t = np.arange(n) / SR
    y = bp(noise(n), 900, 2200) * np.exp(-t * 260)
    y[: int(0.001 * SR)] *= np.linspace(0, 1, int(0.001 * SR))
    return norm_peak(y, -36)


def scribble(d):
    n = int(d * SR); t = np.arange(n) / SR
    strokes = lp(np.abs(noise(n)), 9) ; strokes = strokes / strokes.max()
    strokes = np.clip((strokes - 0.25) / 0.75, 0, 1)
    y = bp(noise(n), 1300, 3200) * strokes
    env = np.minimum(1, np.minimum(t / 0.12, (d - t) / 0.2))
    return norm_peak(lp(y * env, 3400), -37)


def rustle(d, density=26):
    n = int(d * SR); y = np.zeros(n)
    for _ in range(int(density * d)):
        g = int(rng.uniform(0.03, 0.12) * SR); st = rng.integers(0, max(1, n - g))
        w = np.hanning(g) * rng.uniform(0.3, 1.0)
        y[st:st + g] += bp(noise(g), 700, 2600) * w
    t = np.arange(n) / SR
    env = np.minimum(1, np.minimum(t / 0.5, (d - t) / 0.5)).clip(0, 1)
    return lp(y * env, 3000)


def fill_rise(d):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = 170 + 140 * u ** 1.2
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.25 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    pour = lp(noise(n), 900) * 0.35
    env = np.sin(np.pi * np.clip(u / 0.15, 0, 1) / 2) * np.clip((1 - u) / 0.25, 0, 1) ** 0.7
    return norm_peak((tone + pour) * env, -32)


def bubble():
    n = int(0.12 * SR); t = np.arange(n) / SR
    f = 300 + 380 * (1 - np.exp(-t * 55))
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 42)
    y[: int(0.003 * SR)] *= np.linspace(0, 1, int(0.003 * SR))
    return norm_peak(lp(y, 1400), -31)


def chime():
    n = int(2.6 * SR); t = np.arange(n) / SR
    f0 = 392.0
    parts = [(1.0, 1.0, 2.2), (2.0, 0.32, 1.3), (2.76, 0.10, 0.8), (4.07, 0.04, 0.5)]
    y = sum(a * np.sin(2 * np.pi * f0 * r * t) * np.exp(-t / dcy) for r, a, dcy in parts)
    y[: int(0.006 * SR)] *= np.linspace(0, 1, int(0.006 * SR))
    return norm_peak(lp(y, 2800), -20)


L = tl["lines"]; TR = tl["tr"]
# opener
place(sfx, thud(), tl["impact"] - 0.005)
place(sfx, pop(), tl["badge"] + 0.02)
# on-screen text clicks
for tt in [tl["title1"]] + [l["s"] for l in L[1:]]:
    place(sfx, click(), tt + 0.02)
# transition whooshes (pan sweeps alternate)
for k, tr in enumerate(TR):
    a = 0.5 if k % 2 == 0 else -0.5
    place(sfx, whoosh(), tr["a"] - 0.06, a, -a)
# scene 2: dashed outline drawing, synced to the two halves of the sentence
p2 = L[1]["pauses"]
beatA2 = L[1]["s"] + (p2[0][1] if p2 else 0.8)
beatR2 = L[1]["s"] + (p2[-1][1] if len(p2) > 1 else 3.2)
place(sfx, scribble(1.05), beatA2 - 0.05, 0.35)
place(sfx, scribble(1.05), beatR2 - 0.05, -0.35)
# scene 3: leaves rustle
place(sfx, norm_peak(rustle(L[2]["e"] - L[2]["s"] + 0.6), -40), L[2]["s"] - 0.3)
# scene 4: meters fill
place(sfx, fill_rise(1.35), L[3]["s"] + 0.25)
# scene 5: soft bubbles as flavour icons appear
p5 = L[4]["pauses"]
beatR5 = L[4]["s"] + (p5[-1][1] if p5 else 2.6)
for j in range(3):
    place(sfx, bubble(), L[4]["s"] + 0.18 + j * 0.16, 0.35)
    place(sfx, bubble(), beatR5 + 0.02 + j * 0.16, -0.35)
# scene 6: one warm chime after the final word
place(sfx, chime(), tl["chime"])
tl["beats"] = {"a2": round(beatA2, 3), "r2": round(beatR2, 3),
               "r3": round(L[2]["s"] + (L[2]["pauses"][-1][1] if L[2]["pauses"] else 2.6), 3),
               "r5": round(beatR5, 3)}

# ---------------------------------------------------------------- ambience beds
def bed(kind, d):
    n = int(d * SR)
    if kind == "air":
        y = lp(pink(n), 650) ; y = y / np.sqrt(np.mean(y ** 2)) * 10 ** (-52 / 20)
    elif kind == "leaves":
        y = lp(pink(n), 650); y = y / np.sqrt(np.mean(y ** 2)) * 10 ** (-53 / 20)
        r = rustle(d, 14); y = y + r / np.sqrt(np.mean(r ** 2) + 1e-12) * 10 ** (-54 / 20)
    else:  # steam
        y = lp(pink(n), 650); y = y / np.sqrt(np.mean(y ** 2)) * 10 ** (-53 / 20)
        h = lp(hp(noise(n), 1200), 3200) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.35 * np.arange(n) / SR))
        y = y + h / np.sqrt(np.mean(h ** 2)) * 10 ** (-58 / 20)
    return y


scene_bounds = [0.0] + [(tr["a"] + tr["b"]) / 2 for tr in TR] + [end]
kinds = ["air", "air", "leaves", "steam", "air", "air"]
XF = 0.4
for k in range(6):
    a, b = max(0, scene_bounds[k] - XF / 2), min(end, scene_bounds[k + 1] + XF / 2)
    d = b - a
    y = bed(kinds[k], d)
    n = len(y); t = np.arange(n) / SR
    env = np.minimum(1, np.minimum(t / XF if k else 1e9, (d - t) / XF if k < 5 else 1e9))
    y2 = bed(kinds[k], d)                      # decorrelated second channel
    place(amb, y * env, a, -0.6); place(amb, y2 * env, a, 0.6)
# global fade-in/out of the bed
t = np.arange(N) / SR
amb *= np.clip(t / 0.15, 0, 1)[:, None]
fo_a, fo_b = tl["fadeOut"]
amb *= np.clip((end - t) / (end - fo_a), 0, 1)[:, None]

# ---------------------------------------------------------------- ducking under the voice
env = np.abs(voice)
win = int(0.03 * SR)
env = np.convolve(env, np.ones(win) / win, mode="same")
active = (env > 10 ** (-42 / 20)).astype(float)
# attack 40 ms / release 250 ms smoothing
sm = np.zeros(N); a_c = np.exp(-1 / (0.04 * SR)); r_c = np.exp(-1 / (0.25 * SR)); g = 0.0
for i in range(N):
    c = a_c if active[i] > g else r_c
    g = c * g + (1 - c) * active[i]; sm[i] = g
duck_sfx = 10 ** (-7 * sm / 20)
duck_amb = 10 ** (-3 * sm / 20)

mix = np.zeros((N, 2))
mix += voice[:, None] * np.array([0.7071, 0.7071])[None, :] * 1.41   # centre, unity
mix += sfx * duck_sfx[:, None]
mix += amb * duck_amb[:, None]
pk = np.abs(mix).max()
if pk > 0.89:
    mix *= 0.89 / pk

out = os.path.join(ROOT, "build", "mix.wav")
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes())
with open(os.path.join(ROOT, "build", "timeline.json"), "w") as f:
    json.dump(tl, f, ensure_ascii=False, indent=1)
with open(os.path.join(ROOT, "build", "timeline.js"), "w") as f:
    f.write("window.TL = " + json.dumps(tl, ensure_ascii=False) + ";\n")
print(json.dumps(tl, ensure_ascii=False))
print("mix:", out, f"{N / SR:.2f}s peak {20*np.log10(np.abs(mix).max()):.1f} dBFS")
