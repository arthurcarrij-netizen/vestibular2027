import pdfplumber,re,subprocess,json,sys,os,glob
from PIL import Image
import numpy as np
pdf,ano,out=sys.argv[1:4];FONTE=sys.argv[4] if len(sys.argv)>4 else 'Baloo';NQ=int(sys.argv[5]) if len(sys.argv)>5 else 90
D=200;K=D/72;os.makedirs(out,exist_ok=True)
for f in glob.glob('r-*.png'):os.remove(f)
subprocess.run(['pdftoppm','-r',str(D),'-png',pdf,'r'],check=True)
R={int(re.search(r'-(\d+)\.png',f)[1])-1:f for f in glob.glob('r-*.png')}
TOP,BOT=36,804
with pdfplumber.open(pdf) as d:
    C=[];ev=[] # colunas em ordem de leitura
    for i,p in enumerate(d.pages):
        v=[r for r in p.rects+p.lines if r['width']<4 and r['height']>400 and 200<r['x0']<400]
        m=v[0]['x0'] if v else None
        C+=[(i,24,m-3),(i,m+4,p.width-20)] if m else [(i,24,p.width-20)]
    for ci,(i,a,b) in enumerate(C):
        p=d.pages[i];pc=p.crop((a,0,b,p.height))
        for x in pc.extract_words(extra_attrs=['fontname']):
            if re.match(r'^\{?\d\d\}?$',x['text']) and re.search(FONTE,x['fontname']) and x['bottom']-x['top']>10.5 and x['top']>38 and x['x0']-a<34: ev.append((ci,x['top']-4,'q',int(re.sub(r'\D','',x['text']))))
        for l in pc.extract_text_lines():
            m=re.match(r'(?i)^(?:leia o |note o )?textos? para as? quest\S+\s+(?:de )?(\d+) (e|a|ao|à) (\d+)',l['text'])
            if m: ev.append((ci,l['top']-4,'t',(int(m[1]),int(m[3]))))
        for im in pc.images+pc.rects+pc.lines+pc.curves:
            if im['bottom']-im['top']<12 and im['x1']-im['x0']>200 and 60<im['top']<790: ev.append((ci,im['top']-2,'s',None))
    ev.sort(key=lambda e:e[:2])
    # traco so separa questoes quando vem logo antes de um numero ou de um texto
    ev=[e for k,e in enumerate(ev) if e[2]!='s' or any(f[2]!='s' and f[0]==e[0] and 0<=f[1]-e[1]<34 for f in ev[k+1:k+4])]
    n=0;lim=[]
    for e in ev:
        if e[2]=='q':
            if e[3]!=n+1:print('fora de ordem',e,n);continue
            n+=1
        lim.append(e)
    ev=lim;
    ult=max(c for c,(i,a,b) in enumerate(C) if re.search(r'\([DE]\)|\be\) ',d.pages[i].crop((a,0,b,d.pages[i].height)).extract_text() or '') )
    ev.append((ult,BOT,'f',None))
    def seg(a,b):
        o=[]
        for ci in range(a[0],b[0]+1):
            y0=a[1] if ci==a[0] else TOP;y1=b[1] if ci==b[0] else BOT
            if y1-y0>6:o.append((ci,y0,y1))
        return o
    def text(S):
        t=[]
        for ci,y0,y1 in S:
            i,a,b=C[ci];t.append(d.pages[i].crop((a,y0,b,y1)).extract_text(x_tolerance=1.4) or '')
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
q=[k for k in res if isinstance(k,int)];print(len(q),[x for x in range(1,NQ+1) if x not in q],{k[1]:v[0] for k,v in res.items() if not isinstance(k,int)});z=[(k,res[k]['sz']) for k in q];print('altas',[x for x in z if x[1][1]>2300],'baixas',[x for x in z if x[1][1]<170])
