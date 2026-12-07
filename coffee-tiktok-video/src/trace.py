import cv2, numpy as np, sys
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(np.float32)
r,g,b,a = [im[:,:,i] for i in range(4)]
H,W = a.shape; K=4
on = a/255.
greenness = np.clip((g - r)/30., 0, 1)
pinkness = np.clip((g - 90)/40., 0, 1) * np.clip((r-180)/30.,0,1)
redness = np.clip((r - g - 40)/40., 0, 1)
masks = {'#2E5114': on*greenness, '#A5010B': on*np.maximum(redness, pinkness), '#F4BDB4': on*pinkness}
def smooth_path(pts):
    n=len(pts); s=''
    P=lambda i: pts[i%n]
    s=f'M{P(0)[0]:.1f},{P(0)[1]:.1f}'
    for i in range(n):
        p0,p1,p2,p3=P(i-1),P(i),P(i+1),P(i+2)
        c1=p1+(p2-p0)/6; c2=p2-(p3-p1)/6
        s+=f'C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return s+'Z'
out=[]
for col,m in masks.items():
    big = cv2.resize(m,(W*K,H*K),interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big,(0,0),K*0.9)
    bw = (big>0.5).astype(np.uint8)*255
    cs,_ = cv2.findContours(bw, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    d=[]
    for c in cs:
        if cv2.contourArea(c) < 40*K*K: continue
        c = cv2.approxPolyDP(c, 2.0, True).reshape(-1,2).astype(float)/K
        if len(c)<3: continue
        d.append(smooth_path(c))
    out.append(f'<path fill="{col}" fill-rule="evenodd" d="{"".join(d)}"/>')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'+''.join(out)+'</svg>'
open(sys.argv[2],'w').write(svg); print(len(svg))
