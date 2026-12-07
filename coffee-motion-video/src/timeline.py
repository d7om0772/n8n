import json,subprocess,wave,numpy as np
sc=json.load(open('script.json'))
SR=24000
def load(f):
    w=wave.open(f); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768; return a
def trim(a):
    env=np.convolve(np.abs(a),np.ones(240)/240,'same'); idx=np.where(env>0.01)[0]
    s=max(0,idx[0]-int(0.06*SR)); e=min(len(a),idx[-1]+int(0.12*SR)); return a[s:e]
LEAD={'s1':1.0}; GAP=0.55; TAIL=1.1; TR=0.7
t=0; scenes=[]; clips=[]
for sid,lines in sc:
    st=t; t+=LEAD.get(sid,TR); ls=[]
    for i,l in enumerate(lines):
        a=trim(load(f"{sid}_{i}.wav")); d=len(a)/SR
        clips.append((t,a)); ls.append({"text":l,"start":round(t,3),"end":round(t+d,3)}); t+=d+GAP
    t+=TAIL-GAP
    if sid=='s7': t+=2.0
    scenes.append({"id":sid,"start":round(st,3),"end":round(t,3),"lines":ls})
total=t
vo=np.zeros(int((total+0.5)*SR),dtype=np.float32)
for s,a in clips: i=int(s*SR); vo[i:i+len(a)]+=a
vo/= max(1e-6,np.abs(vo).max()/0.89)

def save(f,a,sr):
    w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes()); w.close()
save('vo.wav',vo,SR)
json.dump({"total":round(total,3),"scenes":scenes},open('timeline.json','w'),ensure_ascii=False,indent=1)
print(round(total,2)); [print(s['id'],s['start'],s['end']) for s in scenes]
