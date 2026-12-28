# junta recortes, gabarito e classificação no banco. uso: montafa.py PREFIXO BANCA ANO ARQ_JSON PASTA [CLASSIF] [DISCURSIVAS] ; gabarito vem do json
import json,re,sys,shutil,os,collections
pre,banca,ano,arq,pasta,cl,di,n5=sys.argv[1:9];S='/home/claude/vestibular2027/';d=json.load(open(arq))
Q=[x for x in json.load(open(S+'questoes.json')) if not(x['id'].startswith(pre+'-') and (cl!='-' and not x.get('disc') or di!='-' and x.get('disc')))]
os.makedirs(S+'provas/'+pre,exist_ok=True)
def lim(x):
    if banca=='ENEM':x=re.split(r'\n\W?A (?=(?:(?!\n\W?A ).)*\Z)',x,flags=re.S)[0]
    return re.sub(r'\s+',' ',re.split(r'\n\s*(?:\(A\)|a\))',re.sub(r'\(cid:\d+\)','',x))[0]).strip()[:420]
def cp(nome):
    n2=re.sub(r'^[a-z]+-\d+[a-z]?-',pre+'-',nome);shutil.copy(f'{pasta}/{nome}.webp',f'{S}provas/{pre}/{n2}.webp');return f'provas/{pre}/{n2}.webp'
src=os.path.basename(arq)[:-5]
if cl!='-':
    g=d.get('g') or json.load(open(f'gab{ano}.json'));Z=3 if banca=='ENEM' else 2;g={k:v for k,v in g.items() if 'e' not in k};C={int(l.split('|')[0]):l.rstrip('\n').split('|',4)[1:] for l in open(cl) if l.strip()}
    if len(sys.argv)>9:
        for x in sys.argv[9].split(';'):n,m,a=x.split(',');C[int(n)]=[m,a,'2','']
    assert set(C)==set(map(int,g)),set(C)^set(map(int,g))
    for n in sorted(C):
        m,a,v,r=C[n];q=d['q'][str(n)];im=[]
        if str(n) in d['t']:t=d['t'][str(n)];im.append([cp(t[0]),*t[2]])
        im.append([cp(f'{src}-{n:0{Z}d}'),*q['sz']]);o={'id':f'{pre}-{n:0{Z}d}','banca':banca,'ano':int(ano),'num':n,'mat':m,'assunto':a,**({'nivel':int(v)} if int(v)>0 else {}),'texto':lim(q['t']),'imgs':im,'n':int(n5),'c':'ABCDE'.find(g[str(n)]),**({'res':r} if r else {})}
        if g[str(n)]=='*':o['anulada']=True
        Q.append(o)
if di!='-':
    for l in open(di):
        n,m,a,v,r=l.rstrip('\n').split('|',4);q=d['dq'][n];im=[]
        if n in d['dt']:t=d['dt'][n];im.append([cp(t[0]),*t[2]])
        im.append([cp(f'{src}-d{int(n):02d}'),*q['sz']])
        Q.append({'id':f'{pre}-d{int(n):02d}','banca':banca,'ano':int(ano),'num':int(n),'mat':m,'assunto':a,'nivel':int(v),'texto':lim(q['t']),'imgs':im,'disc':True,'res':r.replace('\\n','\n')})
    if 'redacao' in d['dq'] and os.path.exists('red.json'):
        t,r=json.load(open('red.json'))[ano];q=d['dq']['redacao'];Q.append({'id':pre+'-red','banca':banca,'ano':int(ano),'num':21,'mat':'por','assunto':'Redação','nivel':3,'texto':'Redação: '+t,'imgs':[[cp(src+'-redacao'),*q['sz']]],'disc':True,'red':True,'res':r})
open(S+'questoes.json','w').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in Q)+'\n]\n');print(len(Q),collections.Counter((x['banca'],x['ano'],bool(x.get('disc'))) for x in Q))
