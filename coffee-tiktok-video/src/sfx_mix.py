"""Synthesize soft SFX and mix with the voiceover. No music."""
import wave, sys
import numpy as np

SR = 48000
DUR = 18.5
rng = np.random.default_rng(3)
mix_sfx = np.zeros(int(SR * DUR) + SR)
mix_vo = np.zeros_like(mix_sfx)


def read_wav(path):
    with wave.open(path) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16) / 32768.0


def add(buf, sig, t, gain=1.0):
    i = int(t * SR)
    buf[i:i + len(sig)] += sig[: len(buf) - i] * gain


def env_exp(n, tau):
    return np.exp(-np.arange(n) / (tau * SR))


def onepole_lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x); s = 0.0
    for i, v in enumerate(x):
        s = (1 - a) * v + a * s; y[i] = s
    return y


def click(freq=2400):
    n = int(0.04 * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * freq * tt) * env_exp(n, 0.006)
    s += rng.normal(0, 1, n) * env_exp(n, 0.0015) * 0.25
    s = s - onepole_lp(s, 600)   # remove lows
    return s * 0.5


def pop(f0=420, f1=880, d=0.09):
    n = int(d * SR); tt = np.arange(n) / SR
    f = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
    a = np.minimum(1, tt / 0.004) * env_exp(n, d / 3.5)
    return np.sin(ph) * a * 0.6


def tok(f=None):
    """coffee bean dropping on wood: short damped partials + tick."""
    f = f or rng.uniform(1300, 2100)
    n = int(0.08 * SR); tt = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f * tt) * env_exp(n, 0.012)
         + 0.5 * np.sin(2 * np.pi * f * 2.63 * tt) * env_exp(n, 0.006))
    s += rng.normal(0, 1, n) * env_exp(n, 0.0012) * 0.4
    return s * 0.45


def thud():
    n = int(0.22 * SR); tt = np.arange(n) / SR
    f = 150 * np.exp(-tt * 6)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, 0.05)
    s += onepole_lp(rng.normal(0, 1, n), 900) * env_exp(n, 0.02) * 1.2
    return s * 0.7


def whoosh(d=0.5, f_lo=350, f_hi=2600, peak=0.55):
    """band-passed noise sweep with a smooth swell (soft air movement)."""
    n = int(d * SR); x = rng.normal(0, 1, n)
    pos = np.linspace(0, 1, n)
    fc = f_lo * (f_hi / f_lo) ** np.sin(np.pi * pos)  # up then down
    y = np.zeros(n); y1 = y2 = 0.0; x1 = x2 = 0.0
    Q = 1.1
    for i in range(n):
        w0 = 2 * np.pi * fc[i] / SR; al = np.sin(w0) / (2 * Q); cw = np.cos(w0)
        b0, b2, a0, a1, a2 = al, -al, 1 + al, -2 * cw, 1 - al
        yi = (b0 * x[i] + b2 * x2 - a1 * y1 - a2 * y2) / a0
        x2, x1 = x1, x[i]; y2, y1 = y1, yi; y[i] = yi
    e = np.sin(np.pi * pos ** peak) ** 2
    return y * e * 0.9


# ---------------- voiceover (Abdullah) ----------------
VO = [("vo2/l1.wav", 0.25), ("vo/l2.wav", 3.55), ("vo/l3.wav", 8.25),
      ("vo/l4.wav", 11.75), ("vo3/l1.wav", 14.75)]
for f, t in VO:
    add(mix_vo, read_wav(f), t)

# ---------------- SFX timeline ----------------
S = []
S.append((whoosh(1.7, 200, 1400, 0.35), 0.0, 0.55))          # opening air swell (zoom out)
for k, t in enumerate([0.35, 0.5, 0.62, 0.78]):              # beans burst out
    S.append((tok(), t, 0.22))
S += [(click(), 1.10, 0.35), (click(2000), 1.34, 0.3), (click(2200), 1.62, 0.3)]
S.append((whoosh(0.6, 300, 2200, 0.5), 2.05, 0.18))          # underline swoosh draw
for t in [3.02, 7.72, 11.27, 14.27]:                         # scene transitions
    S.append((whoosh(0.55), t, 0.5))
S += [(click(), 3.42, 0.3), (whoosh(0.6, 500, 1800, 0.5), 4.0, 0.22)]   # title, coffee belt reveal
for t in [5.99, 6.77, 7.35]:                                 # pins drop (bean drop)
    S.append((tok(1250), t, 0.5)); S.append((pop(500, 760, 0.07), t + 0.12, 0.2))
S += [(click(), 8.02, 0.3), (click(2100), 8.2, 0.28), (pop(380, 700), 8.55, 0.25), (click(2100), 9.07, 0.28), (click(2100), 9.64, 0.28)]
for t in [9.38, 9.53, 9.68]:                                 # cherries into basket
    S.append((tok(rng.uniform(900, 1200)), t, 0.4))
for i in range(5):                                           # sorting beans
    S.append((tok(), 9.98 + i * 0.13, 0.28))
S.append((pop(600, 1100, 0.1), 10.9, 0.35))                  # check mark
S += [(click(), 11.7, 0.3)]
for t in [11.86, 11.99, 12.12]:                              # bags land
    S.append((thud(), t, 0.35))
for k in range(16):                                          # beans pile
    S.append((tok(), 12.3 + ((k * 7) % 16) * 0.035 + rng.uniform(-.01, .01), 0.16))
S += [(click(2000), 12.94, 0.3), (thud(), 13.12, 0.45), (click(2600), 13.14, 0.3)]   # seal stamp
S += [(pop(350, 820, 0.12), 14.6, 0.4), (click(), 14.8, 0.28), (click(2100), 15.1, 0.28),
      (pop(450, 950, 0.1), 15.6, 0.38), (click(1800), 16.17, 0.22)]
for t in [16.2, 17.45]:
    S.append((pop(700, 900, 0.06), t, 0.12))
for sig, t, g in S:
    add(mix_sfx, sig, t, g)

# SFX bus: keep peaks well under the voice
mix_sfx *= 0.18 / max(1e-9, np.abs(mix_sfx).max())
vo_peak = np.abs(mix_vo).max()
mix_vo *= 0.85 / vo_peak
out = (mix_vo + mix_sfx)[: int(SR * DUR)]
# gentle fade out at the end
fo = int(0.6 * SR); out[-fo:] *= np.linspace(1, 0, fo)
out = np.clip(out, -0.99, 0.99)
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype(np.int16).tobytes())
print("written", len(out) / SR, "s")
