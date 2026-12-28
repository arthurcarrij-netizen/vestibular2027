# Famerp: python3 cortafa.py ANO PDF [PDF_GABARITO|-]
import pdfplumber,re,subprocess,json,sys,os,glob
from PIL import Image
import numpy as np
y,pdf=sys.argv[1:3];gab=sys.argv[3] if len(sys.argv)>3 else None
D=200;K=D/72;pre='famerp-'+y;out='q'+y;os.makedirs(out,exist_ok=True)
for f in glob.glob(f'r{y}-*.png')+glob.glob(out+'/*'):os.remove(f)
subprocess.run(['pdftoppm','-r',str(D),'-png',pdf,'r'+y],check=True)
R={int(re.search(r'-(\d+)\.png',f)[1])-1:f for f in glob.glob(f'r{y}-*.png')}
def junta(L,nome):
    B=[]
    for im in L:
        g=np.asarray(im.convert('L'))<200;ys=np.where(g.any(1))[0]
        if len(ys)<14:continue
        B.append(im.crop((0,max(0,ys[0]-8),im.width,min(im.height,ys[-1]+9))))
    w=max(x.width for x in B);G=14;h=sum(x.height+G for x in B)-G;o=Image.new('RGB',(w,h),'white');yy=0
    for x in B:o.paste(x,(0,yy));yy+=x.height+G
    g=np.asarray(o.convert('L'))<200;xs=np.where(g.any(0))[0];o=o.crop((max(0,xs[0]-6),0,min(w,xs[-1]+7),h))
    o.save(f'{out}/{nome}.webp',quality=60,method=6);return o.size
cx=lambda i,a,y0,b,y1:Image.open(R[i]).convert('RGB').crop([int(z*K) for z in(a,y0,b,y1)])
NUM=lambda W,i:re.match(r'(?i)^Q+U+E+S+T+[ÃA]+O+$',W[i]['text']) and i+1<len(W) and re.match(r'^\d\d$',W[i+1]['text'])
T0=re.compile(r'(?i)\bquest(?:ões|ão)\s+(?:de )?(?:números? )?(\d+)\s*(a|e|ao|à)\s*(\d+)')
with pdfplumber.open(pdf) as d:
    P=[p.dedupe_chars() for p in d.pages];tx=[p.extract_text() or '' for p in P]
    corte=next((i for i,t in enumerate(tx) if i>8 and ('ESPECÍFICOS' in t[:2500] and ('002' in t[:900]))),None)
    so2=corte is None and 'ESPECÍFICOS' in tx[0]
    dia1=[] if so2 else [i for i in range(1,corte or len(P))];dia2=list(range((corte or 0)+1,len(P))) if corte is not None or so2 else []
    C=[];ev=[];ult=0
    for i in dia1:
        W=P[i].extract_words()
        if 'VERSÃO 1' in tx[i].upper() and re.search(r'1 - [A-E]',tx[i]):continue
        v=[r for r in P[i].rects+P[i].lines+P[i].curves if r['width']<4 and r['height']>300 and 200<r['x0']<400];m=v[0]['x0'] if v else 297
        for a,b in((24,m-2),(m+3,P[i].width-24)):
            ci=len(C);C.append((i,a,b));pc=P[i].crop((a,0,b,P[i].height));W=pc.extract_words()
            for k in range(len(W)):
                if NUM(W,k) and W[k]['x0']-a<40:ev.append((ci,W[k]['top']-6,'q',int(W[k+1]['text'])))
            L=pc.extract_text_lines()
            for k,l in enumerate(L):
                j=' '.join(z['text'] for z in L[k:k+4]);m2=T0.search(j)
                if m2 and re.match(r'(?i)^(leia|para responder|examine|analise|observe|considere|texto|as questões|utilize|read|a figura)',l['text']) and m2.start()<230 and int(m2[3])>int(m2[1]):
                    if not any(e[2]=='t' and e[3][0]==int(m2[1]) for e in ev):ev.append((ci,l['top']-4,'t',(int(m2[1]),int(m2[3]))))
                if re.match(r'^\(E\)',l['text']):ult=ci
    ev.sort(key=lambda e:e[:2]);n=0;lim=[]
    for e in ev:
        if e[2]=='q':
            if e[3]!=n+1:print('fora de ordem',e,n);continue
            n+=1
        lim.append(e)
    ev=lim
    q={};t={}
    if ev:
        ev.append((max(ult,ev[-1][0]),806,'f',None))
        def seg(a,b):return [(ci,a[1] if ci==a[0] else 34,b[1] if ci==b[0] else 806) for ci in range(a[0],b[0]+1) if (b[1] if ci==b[0] else 806)-(a[1] if ci==a[0] else 34)>6]
        for k,e in enumerate(ev[:-1]):
            S=seg(e,ev[k+1]);s='\n'.join(P[C[c][0]].crop((C[c][1],y0,C[c][2],y1)).extract_text(x_tolerance=1.6) or '' for c,y0,y1 in S)
            L=lambda dy:[cx(C[c][0],C[c][1],y0+(dy if j==0 else 0),C[c][2],y1) for j,(c,y0,y1) in enumerate(S)]
            if e[2]=='q':q[e[3]]={'t':re.sub(r'(?i)^QUEST\S+ \d+\s*','',s),'sz':junta(L(21),f'{pre}-{e[3]:02d}')}
            else:
                nm=f'{pre}-t{e[3][0]:02d}';z=junta(L(0),nm)
                for j in range(e[3][0],e[3][1]+1):t[j]=(nm,s,z)
    # 2o dia, discursivo: uma questão por página
    dq={};dt={}
    for i in dia2:
        W=P[i].extract_words();nn=[(W[k]['top'],int(W[k+1]['text'])) for k in range(len(W)) if NUM(W,k)]
        fim=max([w['top'] for w in W if re.match(r'^R+E+S+O+L+[Uu]',w['text'])] or [790])
        ok=[w for w in W if w['top']<fim-6 and w['bottom']-w['top']<17 and w['top']>40 and 'RASC' not in w['text']]
        red=re.search(r'(?im)^\s*REDAÇÃO',tx[i])
        if nn:
            base=nn[0][0];fi=[m['bottom'] for m in P[i].images if m['top']>45 and m['bottom']<fim+4];b=min(fim-6,max([w['bottom'] for w in ok]+fi)+5)
            dq[nn[0][1]]={'t':'\n'.join(z for z in P[i].crop((24,base+14,P[i].width-24,b)).extract_text(x_tolerance=1.6).split('\n') if 'RASC' not in z),'sz':junta([cx(i,24,base+15,P[i].width-24,b)],f'{pre}-d{nn[0][1]:02d}')}
        elif red:dq['redacao']={'t':tx[i],'sz':junta([cx(i,24,48,P[i].width-24,798)],f'{pre}-redacao')}
        else:
            m2=T0.search(tx[i])
            if m2 and ok:
                nm=f'{pre}-dt{int(m2[1]):02d}';fi=[m['bottom'] for m in P[i].images if m['top']>45];b=min(790,max([w['bottom'] for w in ok if w['top']<775]+fi)+5);z=junta([cx(i,24,52,P[i].width-24,b)],nm)
                for j in range(int(m2[1]),int(m2[3])+1):dt[j]=(nm,tx[i],z)
G={}
for f in [pdf]+([gab] if gab else []):
    s=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
    H=re.findall(r'(?<!\d)(\d{1,2}) ?[-–] ?([A-E*])\b',s)
    if len(H)>=80:G={int(a):b for a,b in H[:80]}
json.dump({'q':q,'t':t,'dq':dq,'dt':dt,'g':G},open(pre+'.json','w'),ensure_ascii=False)
print(y,'dia1',len(q),'gab',len(G),'textos',sorted({v[0][-3:] for v in t.values()}),'sem E',[k for k,v in q.items() if '(E)' not in v['t']],'| dia2',list(dq),sorted({v[0][-4:] for v in dt.values()}),'altas',[(k,v['sz'][1]) for k,v in q.items() if v['sz'][1]>2300])
for f in R.values():os.remove(f)
