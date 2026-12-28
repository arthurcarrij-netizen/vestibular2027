# Unicamp: python3 cortaun.py ANO
import pdfplumber,re,subprocess,json,sys,os,glob
from PIL import Image
import numpy as np
y=sys.argv[1];pre='unicamp-'+y;out='q'+y;pdf=f'p{y}.pdf';NQ=90 if int(y)<2021 else 72
D=200;K=D/72;os.makedirs(out,exist_ok=True)
for f in glob.glob(f'r{y}-*.png')+glob.glob(out+'/*'):os.remove(f)
subprocess.run(['pdftoppm','-r',str(D),'-png',pdf,'r'+y],check=True)
R={int(re.search(r'-(\d+)\.png',f)[1])-1:f for f in glob.glob(f'r{y}-*.png')}
with pdfplumber.open(pdf) as d:
    C=[];ev=[];alt=[]
    P=[p.dedupe_chars() for p in d.pages]
    for i,p in enumerate(P):
        v=[r for r in p.rects+p.lines if r['width']<4 and r['height']>400 and 200<r['x0']<400]
        m=v[0]['x0'] if v else 303
        C+=[(i,22,m-2),(i,m+3,p.width-14)]
    TOP,BOT=52,806
    for ci,(i,a,b) in enumerate(C):
        pc=P[i].crop((a,0,b,P[i].height));W=pc.extract_words()
        for x,z in zip(W,W[1:]):
            if x['text']=='QUESTÃO' and re.match(r'^\d+$',z['text']) and x['x0']-a<22: ev.append((ci,x['top']-5,'q',int(z['text'])))
        for l in pc.extract_text_lines():
            m=re.match(r'(?i)^(?:leia o )?textos? (?:comum|a seguir|para).{0,25}quest\S+\s+(?:de )?([\d, ]+?)\s*(e|a|ao|à)\s*(\d+)',l['text'])
            if m:
                n=[int(z) for z in re.findall(r'\d+',m[1])];ev.append((ci,l['top']-4,'t',(n[0],int(m[3]))))
            if re.match(r'^d\)',l['text'].strip()):alt.append(ci)
    ev.sort(key=lambda e:e[:2]);n=0;lim=[]
    for e in ev:
        if e[2]=='q':
            if e[3]!=n+1:print('fora de ordem',e,n);continue
            n+=1
        lim.append(e)
    ev=lim;ev.append((max([c for c in alt]+[ev[-1][0]]),BOT,'f',None))
    def seg(a,b):
        o=[]
        for ci in range(a[0],b[0]+1):
            y0=a[1] if ci==a[0] else TOP;y1=b[1] if ci==b[0] else BOT
            if y1-y0>6:o.append((ci,y0,y1))
        return o
    def text(S):
        return '\n'.join(P[C[ci][0]].crop((C[ci][1],y0,C[ci][2],y1)).extract_text(x_tolerance=1.6) or '' for ci,y0,y1 in S)
    def img(S,nome,q):
        L=[]
        for k,(ci,y0,y1) in enumerate(S):
            i,a,b=C[ci];im=Image.open(R[i]).convert('RGB').crop([int(z*K) for z in(a,y0+(23 if q and k==0 else 0),b,y1)])
            g=np.asarray(im.convert('L'))<225;ys=np.where(g.sum(1)>0)[0]
            if len(ys)<14:continue
            L.append(im.crop((0,max(0,ys[0]-8),im.width,min(im.height,ys[-1]+9))))
        w=max(x.width for x in L);G=14;h=sum(x.height+G for x in L)-G
        o=Image.new('RGB',(w,h),'white');yy=0
        for x in L:o.paste(x,(0,yy));yy+=x.height+G
        g=np.asarray(o.convert('L'))<225;xs=np.where(g.any(0))[0];o=o.crop((max(0,xs[0]-6),0,min(w,xs[-1]+7),h))
        o.save(f'{out}/{nome}.webp',quality=60,method=6);return o.size
    q={};t={}
    for k,e in enumerate(ev[:-1]):
        S=seg(e,ev[k+1]);tx=text(S)
        if e[2]=='q':q[e[3]]={'t':re.sub(r'^QUESTÃO \d+\s*','',tx),'sz':img(S,f'{pre}-{e[3]:02d}',True)}
        else:
            a,b=e[3];nm=f'{pre}-t{a:02d}';z=img(S,nm,False)
            for j in range(a,b+1):t[j]=(nm,tx,z)
json.dump({'q':q,'t':t},open(pre+'.json','w'),ensure_ascii=False)
g=subprocess.run(['pdftotext','-layout',f'g{y}.pdf','-'],capture_output=True,text=True).stdout
G={int(a):b for a,b in re.findall(r'(?<!\d)(\d\d)\s+([A-D](?:\s*(?:ou|e|/)\s*[A-D])?|\*|ANULADA|X)\b',g)}
json.dump(G,open(f'gab{y}.json','w'))
print(y,len(q),'falta',[x for x in range(1,NQ+1) if x not in q],'gab',len(G),'especiais',{k:v for k,v in G.items() if v not in 'ABCD'},'textos',sorted({v[0][-3:] for v in t.values()}),'sem d)',[k for k,v in q.items() if not re.search(r'(?m)^\s*d ?\)',v['t'])],'altas',[(k,v['sz'][1]) for k,v in q.items() if v['sz'][1]>3000],'baixas',[(k,v['sz'][1]) for k,v in q.items() if v['sz'][1]<220])
for f in R.values():os.remove(f)
