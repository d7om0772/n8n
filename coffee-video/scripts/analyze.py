import sys, numpy as np, wave
for p in sys.argv[1:]:
    w = wave.open(p); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)/32768
    hop = int(sr*0.01); fr = np.array([np.sqrt(np.mean(x[i:i+hop]**2)+1e-12) for i in range(0, len(x)-hop, hop)])
    db = 20*np.log10(fr+1e-9); thr = db.max()-40
    act = np.where(db > thr)[0]
    lead, trail = act[0]*0.01, (len(db)-act[-1]-1)*0.01
    # internal pauses > 0.25s
    pauses=[]; run=0
    for k in range(act[0], act[-1]):
        if db[k] <= thr: run+=1
        else:
            if run*0.01>=0.2: pauses.append((round((k-run)*0.01,2), round(run*0.01,2)))
            run=0
    speech = x[act[0]*hop:(act[-1]+1)*hop]
    print(p.split('/')[-1], f"dur={len(x)/sr:.2f} lead={lead:.2f} trail={trail:.2f} speech={len(speech)/sr:.2f} peak={20*np.log10(np.abs(x).max()):.1f}dB rms={20*np.log10(np.sqrt(np.mean(speech**2))):.1f}dB floor={np.percentile(db,5):.1f}dB pauses={pauses}")
