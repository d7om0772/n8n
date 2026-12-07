import json
h=open('video.html').read()
h=h.replace('/*__TL__*/null',open('timeline.json').read()).replace('/*__DOTS__*/null',open('dots.json').read())
open('index.html','w').write(h)
