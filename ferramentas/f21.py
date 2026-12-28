# Fuvest 2021: separa os textos de apoio que ficaram colados na questão anterior; refaz 89 e 90
import json,shutil,os
from PIL import Image
import numpy as np
from conserta import faz
if not os.path.exists('q2021b'):shutil.copytree('q2021','q2021b')
d=json.load(open('fuvest-2021.json'));P='q2021/fuvest-2021-'
for a,off,(i,f) in((55,215,(56,58)),(58,118,(59,60)),(62,262,(63,65)),(67,294,(68,69)),(71,490,(72,74)),(77,281,(78,80)),(82,722,(83,84))):
    im=Image.open(f'q2021b/fuvest-2021-{a:02d}.webp').convert('RGB');k=im.width/330;g=(np.asarray(im.convert('L'))<200).sum(1);y0=int(off*k)
    z=[y for y in range(y0-25,y0+25) if g[y]==0];y=min(z,key=lambda v:abs(v-y0))
    c=im.crop((0,0,im.width,y));ys=np.where((np.asarray(c.convert('L'))<200).any(1))[0];c=c.crop((0,0,c.width,min(c.height,ys[-1]+9)));c.save(P+f'{a:02d}.webp',quality=60,method=6);d['q'][str(a)]['sz']=c.size
    t=im.crop((0,y,im.width,im.height));t.save(P+f't{i:02d}.webp',quality=60,method=6)
    for n in range(i,f+1):d['t'][str(n)]=[f'fuvest-2021-t{i:02d}','',t.size]
faz('raw/p2021.pdf',P+'89.webp',[(26,302,62,562,572)]);faz('raw/p2021.pdf',P+'90.webp',[(26,28,598,292,790),(26,302,598,562,800)])
for n in(89,90):d['q'][str(n)]={'t':'','sz':Image.open(P+f'{n}.webp').size}
for q in d['q'].values():q['t']=''
json.dump(d,open('fuvest-2021.json','w'),ensure_ascii=False)
