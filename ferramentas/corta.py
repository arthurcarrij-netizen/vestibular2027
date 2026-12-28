import pdfplumber,re,subprocess,json,sys,os,glob
from PIL import Image
import numpy as np
pdf,ano,out=sys.argv[1:4]
D=200;K=D/72;os.makedirs(out,exist_ok=True)
for f in glob.glob('r-*.png'):os.remove(f)
subprocess.run(['pdftoppm','-r',str(D),'-png',pdf,'r'],check=True)
R={int(re.search(r'-(\d+)\.png',f)[1])-1:f for f in glob.glob('r-*.png')}
TOP,BOT=36,804
with pdfplumber.open(pdf) as d:
    C=[];ev=[] # colunas em ordem de leitura
    for i,p in enumerate(d.pages):
        v=[r for r in p.rects if r['width']<4 and r['height']>400]
        m=v[0]['x0'] if v else None
        C+=[(i,24,m-3),(i,m+4,p.width-20)] if m else [(i,24,p.width-20)]
    for ci,(i,a,b) in enumerate(C):
        p=d.pages[i];pc=p.crop((a,0,b,p.height))
        for x in pc.extract_words(extra_attrs=['fontname']):
            if re.match(r'^\d\d\}?$',x['text']) and 'Baloo' in x['fontname'] and x['top']>40 and x['x0']-a<30: ev.append((ci,x['top']-4,'q',int(x['text'][:2])))
        for l in pc.extract_text_lines():
            m=re.match(r'^Textos? para as quest\S+\s+(?:de )?(\d+) (e|a) (\d+)',l['text'])
            if m: ev.append((ci,l['top']-4,'t',(int(m[1]),int(m[3]))))
        for im in pc.images:
            if im['height']<12 and im['width']>150: ev.append((ci,im['top']-2,'s',None))
    ev.sort(key=lambda e:e[:2]);ev.append((len(C)-1,BOT,'f',None))
    def seg(a,b):
        o=[]
        for ci in range(a[0],b[0]+1):
            y0=a[1] if ci==a[0] else TOP;y1=b[1] if ci==b[0] else BOT
            if y1-y0>6:o.append((ci,y0,y1))
        return o
    def text(S):
        t=[]
        for ci,y0,y1 in S:
            i,a,b=C[ci];t.append(d.pages[i].crop((a,y0,b,y1)).extract_text() or '')
        return '\n'.join(t)
    def img(S,nome,tira):
        L=[]
        for k,(ci,y0,y1) in enumerate(S):
            i,a,b=C[ci];im=Image.open(R[i]).convert('RGB').crop([int(z*K) for z in(a,y0+(17 if tira and k==0 else 0),b,y1)])
            g=np.asarray(im.convert('L'))<245;ys=np.where(g.any(1))[0]
            if len(ys)<4:continue
            L.append(im.crop((0,max(0,ys[0]-8),im.width,min(im.height,ys[-1]+9))))
        w=max(x.width for x in L);G=14;h=sum(x.height+G for x in L)-G
        o=Image.new('RGB',(w,h),'white');y=0
        for x in L:o.paste(x,(0,y));y+=x.height+G
        g=np.asarray(o.convert('L'))<245;xs=np.where(g.any(0))[0];o=o.crop((max(0,xs[0]-6),0,min(w,xs[-1]+7),h))
        o.save(f'{out}/{nome}.webp',quality=60,method=6);return o.size
    res={}
    for k,e in enumerate(ev[:-1]):
        if e[2]=='s':continue
        S=seg(e,ev[k+1]);tx=text(S)
        if e[2]=='q':res[e[3]]={'t':tx,'sz':img(S,f'{ano}-{e[3]:02d}',True)}
        else:
            a,b=e[3];n=f'{ano}-t{a:02d}';z=img(S,n,True)
            for q in range(a,b+1):res.setdefault(('tx',q),(n,tx,z))
json.dump({'q':{k:v for k,v in res.items() if isinstance(k,int)},'t':{str(k[1]):v for k,v in res.items() if not isinstance(k,int)}},open(f'{ano}.json','w'),ensure_ascii=False)
q=[k for k in res if isinstance(k,int)];print(len(q),[x for x in range(1,81) if x not in q],{k[1]:v[0] for k,v in res.items() if not isinstance(k,int)});print({k:res[k]['sz'] for k in q})
