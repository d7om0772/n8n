# Generates sfx.wav from sfx.json (event list exported by render.js worker 0)
import json,wave,numpy as np
SR=48000;rng=np.random.default_rng(7)
ev=json.load(open('sfx.json'));tl=json.load(open('timeline.json'))
N=int((tl['total']+1)*SR);out=np.zeros(N)
def lp(x,fc):
    fc=np.broadcast_to(fc,x.shape);a=np.exp(-2*np.pi*fc/SR);y=np.zeros_like(x);s=0.
    for i in range(len(x)): s=(1-a[i])*x[i]+a[i]*s; y[i]=s
    return y
def tt(d): return np.arange(int(d*SR))/SR
def sweep(f0,f1,d,dec):
    t=tt(d);f=f0*(f1/f0)**(t/d);ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t/dec)*np.minimum(1,t/0.003)
def pop(): return 0.22*sweep(950,520,0.16,0.035)
def pin(): a=0.24*sweep(700,360,0.2,0.05); b=0.10*sweep(1100,800,0.1,0.02); a[int(.05*SR):int(.05*SR)+len(b)]+=b; return a
def click():
    t=tt(0.05);n=lp(rng.standard_normal(len(t)),3500)*np.exp(-t/0.004)
    return 0.16*n/np.abs(n).max()+0.09*np.sin(2*np.pi*2300*t)*np.exp(-t/0.008)
def tick(): return 0.5*click()
def whoosh():
    d=0.8;t=tt(d);n=rng.standard_normal(len(t));fc=300+2200*np.sin(np.pi*t/d)**2
    y=lp(lp(n,fc),fc);env=np.sin(np.pi*t/d)**2;y=y*env;return 0.16*y/np.abs(y).max()
def drop():
    t=tt(0.18);y=0.28*np.sin(2*np.pi*(190-60*t/0.18)*t)*np.exp(-t/0.035)
    n=lp(rng.standard_normal(len(t)),2500)*np.exp(-t/0.006);y+=0.08*n/np.abs(n).max();return y
def shimmer():
    d=1.0;t=tt(d);y=np.zeros(len(t))
    for k in range(6):
        f=[1760,2093,2349,2637,2960,3136][k];o=0.08*k;s=np.clip((t-o)/0.06,0,1)*np.exp(-np.clip(t-o,0,None)/0.25)
        y+=np.sin(2*np.pi*f*t)*s
    return 0.035*y
G={'pop':pop,'pin':pin,'click':click,'tick':tick,'whoosh':whoosh,'drop':drop,'shimmer':shimmer}
for t,typ,v in ev:
    s=G[typ]()*v;i=int(t*SR)
    if i>=0: out[i:i+len(s)]+=s[:N-i]
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes());w.close()
# mix: ffmpeg -i vo.wav -i sfx.wav -filter_complex "[0:a]aresample=48000,highpass=f=70[v];[1:a]volume=0.55[s];[v][s]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-16:TP=-1.5:LRA=11[a]" -map "[a]" -ac 2 mix.wav
