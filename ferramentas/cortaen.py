# ENEM: python3 cortaen.py "PASTA" PREFIXO  -> recortes em qPREFIXO e PREFIXO.json
import pdfplumber,re,subprocess,json,sys,os,glob
from PIL import Image
import numpy as np
pasta,tipo,pre=sys.argv[1:4];out='q-'+pre;os.makedirs(out,exist_ok=True);D=200;K=D/72
for f in glob.glob(out+'/*'):os.remove(f)
q={};t={};G={}
def junta(L,nome):
    B=[]
    for im in L:
        g=np.asarray(im.convert('L'))<200;ys=np.where(g.any(1))[0]
        if len(ys)<16:continue
        B.append(im.crop((0,max(0,ys[0]-8),im.width,min(im.height,ys[-1]+9))))
    w=max(x.width for x in B);h=sum(x.height+14 for x in B)-14;o=Image.new('RGB',(w,h),'white');y=0
    for x in B:o.paste(x,(0,y));y+=x.height+14
    g=np.asarray(o.convert('L'))<200;xs=np.where(g.any(0))[0];o=o.crop((max(0,xs[0]-6),0,min(w,xs[-1]+7),h));o.save(f'{out}/{nome}.webp',quality=60,method=6);return o.size
for dia in(1,2):
    pdf=f'{pasta}/{tipo} - Dia {dia} - Prova.pdf';rr=f'r{pre}{dia}'
    subprocess.run(['pdftoppm','-r',str(D),'-png',pdf,rr],check=True);R={int(re.search(r'-(\d+)\.png',f)[1])-1:f for f in glob.glob(rr+'-*.png')}
    with pdfplumber.open(pdf) as d:
        P=[p.dedupe_chars() for p in d.pages];C=[];ev=[];ult=0
        AX=[]
        for i,p in enumerate(P):
            for l in p.extract_words():
                if re.match(r'(?i)^quest(ão|$)',l['text']):AX.append((i,l['x0'],l['top']))
        import collections,statistics
        xs=sorted(x for i,x,y in AX if i>0);mid=P[1].width/2-15
        X1=statistics.median([x for x in xs if x<mid-120] or [60]);X2=statistics.median([x for x in xs if mid-20<x<mid+45] or [X1+260])
        TOPD=min([y for i,x,y in AX if i>1 and y>50 and x<X2+5] or [108])-6
        rod=[w['top'] for p in P[1:] for w in p.extract_words() if w['top']>p.height-85 and re.search(r'(?i)^caderno',w['text'])];BOTD=(statistics.median(rod)-5) if rod else P[1].height-60
        for i,p in enumerate(P):
            if i==0:continue
            W=p.extract_words();v=[r for r in p.lines+p.rects if r['height']>250 and r['width']<4 and X2-25<r['x0']<X2+12]
            px=[x for j,x,y in AX if j==i];l1=[x for x in px if abs(x-X1)<12];l2=[x for x in px if abs(x-X2)<12]
            x2=l2[0] if l2 else (l1[0]+X2-X1 if l1 else X2);x1=l1[0] if l1 else x2-(X2-X1)
            V=v[0]['x0'] if v else x2-5
            if not v and sum(w['x0']<V-1 and w['x1']>V+4 for w in W if TOPD<w['top']<BOTD)>=3:V=None
            lar=x2-x1;cols=[(x1-6,V-2),(V+2,x2+lar-4)] if V else [(x1-6,x1+2*lar-2)]
            for a,b in cols:
                b=min(b,p.width-20);ci=len(C);C.append((i,a,b));pc=p.crop((a,0,b,p.height));w=pc.extract_words()
                for l in pc.extract_text_lines():
                    lt=re.sub(r'\s','',l['text']).upper();mq=re.match(r'^QUESTÃO(\d{1,3})(?!\d)',lt)
                    if mq and l['x0']-a<20 and l['top']>TOPD-2:ev.append((ci,l['top']-5,'q',int(mq[1])));continue
                    m=re.match(r'^TEXTOS?PARAASQUEST(?:ÕES|ÃO)(?:DE)?(\d+)(?:A|E)(\d+)',lt)
                    if m:ev.append((ci,l['top']-5,'t',(int(m[1]),int(m[2]))))
                    elif re.match(r'^(QUESTÕESDE\d+A\d+|CIÊNCIAS(HUM|DANAT)|LINGUAGENS,|MATEMÁTICAESUAS|PROPOSTADEREDA|INSTRUÇÕESPARAAREDA|RASCUNHO)',lt) and l['top']<BOTD-8:ev.append((ci,l['top']-6,'x',None))
                    if re.match(r'^\W?E\b',l['text']):ult=ci
        ev.sort(key=lambda e:e[:2]);BOT=BOTD;TOP=TOPD
        fim=None;pr=next((p for p in P if re.search(r'(?i)proposta de redação',p.extract_text() or '') and len(p.extract_text())>1500),None)
        ev=[e for e in ev if fim is None or C[e[0]][0]!=fim];ev.append((max(e[0] for e in ev)+1 if False else max(e[0] for e in ev),BOT,'x',None))
        vistos=set();esp=False
        for k,e in enumerate(ev[:-1]):
            if e[2]=='x':continue
            b=ev[k+1];S=[(ci,e[1] if ci==e[0] else TOP,b[1] if ci==b[0] else BOT) for ci in range(e[0],b[0]+1) if fim is None or C[ci][0]!=fim];S=[s for s in S if s[2]-s[1]>6]
            if e[2]=='q' and len(S)>1:
                T=[P[C[c][0]].crop((C[c][1],y0,C[c][2],y1)).extract_text(x_tolerance=1.6) or '' for c,y0,y1 in S];ie=[j for j in range(len(T)) if re.search(r'(?ms)^\W?A\b.*^\W?B\b.*^\W?C\b.*^\W?D\b.*^\W?E\b','\n'.join(T[:j+1])) or re.search(r'(?ms)^\W?A\W+(?:B|D)\b','\n'.join(T[:j+1]))];S=S[:ie[0]+1] if ie else S[:3]
            s='\n'.join(P[C[c][0]].crop((C[c][1],y0,C[c][2],y1)).extract_text(x_tolerance=1.6) or '' for c,y0,y1 in S)
            im=[Image.open(R[C[c][0]]).convert('RGB').crop([int(z*K) for z in(C[c][1],y0+(17 if j==0 and e[2]=='q' else 0),C[c][2],y1)]) for j,(c,y0,y1) in enumerate(S)]
            if e[2]=='q':
                n=str(e[3]);
                if dia==1 and e[3]<=5 and n in q:n+='e'
                if n in q:print('repetida',n);continue
                q[n]={'t':re.sub(r'(?i)^Q ?U ?E ?S ?T ?Ã ?O ? ?\d+\s*','',s),'sz':junta(im,f'{pre}-{n.zfill(3)}')}
            else:
                nm=f'{pre}-t{e[3][0]:03d}';z=junta(im,nm)
                for j in range(e[3][0],e[3][1]+1):t[str(j)]=(nm,s,z)
        if pr is not None and dia==1:q_red=pr.extract_text();json.dump(q_red,open(pre+'-redacao.json','w'),ensure_ascii=False)
    for f in R.values():os.remove(f)
    g=subprocess.run(['pdftotext','-layout',pdf.replace('Prova','Gabarito'),'-'],capture_output=True,text=True).stdout
    for l in g.split('\n'):
        x=re.findall(r'\d+|(?<![A-Za-z])[A-E](?![A-Za-z])|(?i:anulad[ao])',l);
        i=0
        while i<len(x):
            if x[i].isdigit():
                n=int(x[i]);v=[];i+=1
                while i<len(x) and not x[i].isdigit():v.append('*' if len(x[i])>1 else x[i]);i+=1
                if v and 1<=n<=180:
                    G[str(n)]=v[0]
                    if n<=5 and len(v)>1:G[f'{n}e']=v[1]
            else:i+=1
json.dump({'q':q,'t':t,'g':G},open(pre+'.json','w'),ensure_ascii=False)
fa=[n for n in range(1,181) if str(n) not in q];print(pre,len(q),'falta',fa,'gab',len(G),'textos',sorted({v[0][-3:] for v in t.values()}),'esp',[k for k in q if 'e' in k],'anul',[k for k,v in G.items() if v=='*'],'altas',[(k,v['sz'][1]) for k,v in q.items() if v['sz'][1]>3000])
