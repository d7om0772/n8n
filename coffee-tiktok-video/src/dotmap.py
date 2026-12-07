import json, sys
from PIL import Image, ImageDraw
t = json.load(open(sys.argv[1]))
sx, sy = t['transform']['scale']; tx, ty = t['transform']['translate']
arcs=[]
for arc in t['arcs']:
    x=y=0; pts=[]
    for dx,dy in arc:
        x+=dx; y+=dy; pts.append((x*sx+tx, y*sy+ty))
    arcs.append(pts)
def ring(idx):
    pts=[]
    for i in idx:
        a = arcs[i] if i>=0 else arcs[~i][::-1]
        pts += a if not pts else a[1:]
    return pts
LON0,LON1,LAT0,LAT1 = -100, 65, -38, 42
W,H = 960, int(960*(LAT1-LAT0)/(LON1-LON0)*1.05)
SS=4
img = Image.new('L',(W*SS,H*SS),0); d=ImageDraw.Draw(img)
P=lambda lon,lat: ((lon-LON0)/(LON1-LON0)*W*SS, (LAT1-lat)/(LAT1-LAT0)*H*SS)
for g in t['objects']['land']['geometries']:
    polys = g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]
    for poly in polys:
        for k,r in enumerate(poly):
            d.polygon([P(*p) for p in ring(r)], fill=255 if k==0 else 0)
img = img.resize((W,H), Image.BOX)
step=15; dots=[]
for yy in range(step//2, H, step):
    for xx in range(step//2, W, step):
        if img.getpixel((xx,yy))>110: dots.append((xx,yy))
def proj(lon,lat): return round((lon-LON0)/(LON1-LON0)*W,1), round((LAT1-lat)/(LAT1-LAT0)*H,1)
out = {'W':W,'H':H,'step':step,'dots':dots,
 'pins':{'eth':proj(39.5,8.5),'yem':proj(44.5,15.3),'col':proj(-74.5,4.6)},
 'tropics':[proj(0,23.44)[1], proj(0,-23.44)[1]]}
json.dump(out, open(sys.argv[2],'w')); print(W,H,len(dots), out['pins'], out['tropics'])
