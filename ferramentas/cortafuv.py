# Fuvest 2010-2018: python3 cortafuv.py ANO  (faixas com e sem coluna, números em negrito)
import pdfplumber,re,subprocess,json,sys,os,glob
from PIL import Image
import numpy as np
def caixas(P,C,F,y):
    o=[]
    for ci,(i,a,b,t,z) in enumerate(C):
        v=sorted({round(r['top']) for r in(P[i].images if y=='2018' else P[i].rects+P[i].curves) if (3<r['width']<9 and 7.5<r['height']<10.5 if y=='2018' else 25<r['width']<31 and 15<r['height']<21) and 0<r['x0']-a<(9 if y=='2018' else 30) and t-2<=r['top']<z})
        for k in v:
            if not o or o[-1][0]!=ci or k-3-o[-1][1]>15:o.append((ci,k-3,'q',len(o)+1,k+(10 if y=='2018' else 18)))
    return o
y=sys.argv[1];ME,MD=(20,18) if y<'2014' else (28,29);pre='fuvest-'+y;out='q'+y;pdf=f'raw/p{y}.pdf';os.makedirs(out,exist_ok=True)
for f in glob.glob(f'{out}/*')+glob.glob(f'/tmp/rf{y}-*.png'):os.remove(f)
with pdfplumber.open(pdf) as d:
    P=[p.dedupe_chars() for p in d.pages];F=P[0].width/595;D=200/F;K=D/72
    subprocess.run(['pdftoppm','-r',str(D),'-png',pdf,f'/tmp/rf{y}'],check=True)
    R={int(re.search(r'-(\d+)\.png',f)[1])-1:f for f in glob.glob(f'/tmp/rf{y}-*.png')}
    C=[]
    for i,p in enumerate(P):
        W,H=p.width,p.height;TOP,BOT=34*F,H-37*F
        v=sorted((r['top'],r['bottom'],r['x0']) for r in p.lines+p.rects if r['width']<4*F and r['height']>60*F and abs(r['x0']-W/2)<25*F)
        jt=[]
        for a,b,x in v:
            if jt and a-jt[-1][1]<6*F:jt[-1][1]=max(b,jt[-1][1])
            else:jt.append([a,b,x])
        yy=TOP
        for a,b,x in jt:
            a,b=max(a-3*F,TOP),min(b+3*F,BOT)
            if a-yy>30*F:C.append((i,ME*F,W-MD*F,yy,a))
            else:a=yy
            if BOT-b<30*F:b=BOT
            C+=[(i,ME*F,x-2,a,b),(i,x+3,W-MD*F,a,b)];yy=b
        if BOT-yy>30*F:C.append((i,ME*F,W-MD*F,yy,BOT))
    cand=[];tx=[]
    for ci,(i,a,b,t,z) in enumerate(C):
        pc=P[i].crop((a,t,b,z))
        for w in pc.extract_words(extra_attrs=['fontname','size'],x_tolerance=1.5):
            s=re.sub(r'\(cid:\d+\)|\W','',w['text'])
            if re.match(r'^\d\d$',s) and 'Bold' in w['fontname'] and w['x0']-a<(66 if y=='2013' else 48)*F and w['size']>8.5*F:cand.append((ci,w['top']-(7*F if y>'2013' else 3*F),'q',int(s),w['bottom'],(w['x0'],w['top'],w['x1'])))
        LL=pc.extract_text_lines();lt=[re.sub(r'\(cid:\d+\)|\s','',l['text']) for l in LL]
        for jj in(1,2,3):
            for k,l in enumerate(LL):
                z2=''.join(lt[k:k+jj]);m=re.match(r'(?i)^.{0,130}?(?:para(?:responder)?|responda|referem-seas|respostas?d?)(?:às|as|aas|àquestões|)quest(?:ões|ão|oes)(?:de|des|)(?:n[úu]meros?)?(\d\d)(e|a|ao|à)(\d\d)',z2)
                if m and int(m[1])<int(m[3])<int(m[1])+9:
                    g=(int(m[1]),int(m[3]))
                    if not any(x[3]==g for x in tx):tx.append((ci,l['top']-3*F,'t',g,0))
    cand.sort();ev=[];n=0
    for e in cand:
        if e[3]==n+1:ev.append(e);n+=1
    if y in('2017','2018'):ev=caixas(P,C,F,y);n=len(ev)
    print(y,'achou',n,'textos',[e[3] for e in tx],'cand',len(cand))
    ev=sorted(ev+tx,key=lambda e:e[:2])
    def seg(e,g):
        o=[]
        for ci in range(e[0],(g[0] if g else e[0]+1)+1):
            if ci>=len(C):break
            i,a,b,t,z=C[ci];y0=e[1] if ci==e[0] else t;y1=g[1] if g and ci==g[0] else z
            if y1-y0>6*F:o.append((ci,y0,y1))
        return o
    def text(S):return '\n'.join(re.sub(r'\(cid:3\)',' ',P[C[c][0]].crop((C[c][1],y0,C[c][2],y1)).extract_text(x_tolerance=1.6) or '') for c,y0,y1 in S)
    def img(S,nome,pula,tapa=None):
        L=[]
        for k,(c,y0,y1) in enumerate(S):
            i,a,b=C[c][:3]
            if pula and k==0 and pula>=y1-3:continue
            im=Image.open(R[i]).convert('RGB').crop([int(v*K) for v in(a,pula if pula and k==0 else y0,b,y1)])
            if tapa and k==0:im.paste((255,255,255),[int(v*K) for v in(tapa[0]-a-2*F,tapa[1]-y0-1*F,tapa[2]-a+2*F,e[4]-y0+1*F)])
            g=np.asarray(im.convert('L'))<215;ys=np.where(g.any(1))[0]
            if len(ys)<12:continue
            L.append(im.crop((0,max(0,ys[0]-8),im.width,min(im.height,ys[-1]+9))))
        if not L:print('vazio',nome);return (1,1)
        w=max(x.width for x in L);h=sum(x.height+14 for x in L)-14;o=Image.new('RGB',(w,h),'white');yy=0
        for x in L:o.paste(x,(0,yy));yy+=x.height+14
        g=np.asarray(o.convert('L'))<215;xs=np.where(g.any(0))[0];o=o.crop((max(0,xs[0]-6),0,min(w,xs[-1]+7),h));o.save(f'{out}/{nome}.webp',quality=60,method=6);return o.size
    q={};t={}
    for k,e in enumerate(ev):
        S=seg(e,ev[k+1] if k+1<len(ev) else None)
        if e[2]=='q':
            for j in range(1,len(S)):
                if re.search(r'(?ms)^\W?a\W.*^\W?b\W.*^\W?c\W.*^\W?d\W.*^\W?e\)',text(S[:j]).lower()):S=S[:j];break
        s=text(S)
        if e[2]=='q':q[str(e[3])]={'t':re.sub(r'^\W*\d\d\W*\s','',s),'sz':img(S,f'{pre}-{e[3]:02d}',e[4]+6*F if y>'2013' else 0,e[5] if y<'2014' else None)}
        else:
            a,b=e[3];nm=f'{pre}-t{a:02d}';z=img(S,nm,0)
            for j in range(a,b+1):t[str(j)]=(nm,s,z)
g={}
for l in subprocess.run(['pdftotext','-layout',f'raw/g{y}.pdf','-'],capture_output=True,text=True).stdout.split('\n'):
    m=re.match(r'^\s*V?\s*(\d\d)\s*[‐-]\s*([A-E*X])\s+V?\s*(\d\d)\s*[‐-]\s*([A-E*X])(?=\s|$)',l)
    if m:g[str(int(m[1]))]=m[2];g[str(int(m[3]))]=m[4]
if y=='2010':
    for l in subprocess.run(['pdftotext','-layout','raw/g2010.pdf','-'],capture_output=True,text=True).stdout.split('\n'):
        x=l.split()
        if len(x)==12 and x[0] in 'ABCDE':g[str(int(x[1]))]=x[0];g[str(int(x[7]))]=x[6]
if y=='2017' and 0:pass
if y=='2014':g['6']='A';g['51']='*'
if y=='2016':g['43']='*';g['88']='B'
json.dump({'q':q,'t':t,'g':g},open(pre+'.json','w'),ensure_ascii=False)
print(' gab',len(g),'sem alt',[(k,''.join(c for c in 'abcde' if not re.search(rf'(?mi)(^|\s){c}\)',v['t']))) for k,v in q.items() if any(not re.search(rf'(?mi)(^|\s){c}\)',v['t']) for c in 'abcde')],'altas',[(k,v['sz']) for k,v in q.items() if v['sz'][1]>2300],'baixas',[k for k,v in q.items() if v['sz'][1]<220])
for f in R.values():os.remove(f)
