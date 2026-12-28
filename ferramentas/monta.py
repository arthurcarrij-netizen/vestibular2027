import json,re,sys,shutil,os,subprocess
pre,banca,ano,gab,anul,clas=sys.argv[1:7]
S='/home/claude/vestibular2027/'
d=json.load(open(pre+'.json'));g={}
t=subprocess.run(['pdftotext','-layout','-l','1',gab,'-'],capture_output=True,text=True).stdout
for l in t.split('\n'):
    m=re.match(r'^\s*(\d+)\s+([A-E*])\s+(\d+)\s+([A-E*])\s',l+' ')
    if m:g[int(m[1])]=m[2];g[int(m[3])]=m[4]
assert len(g)==80,len(g)
an={i for i in g if g[i]=='*'};print('anuladas',an)
os.makedirs(S+'provas/'+pre,exist_ok=True)
for f in os.listdir('q'):shutil.copy('q/'+f,S+'provas/'+pre+'/'+f)
def lim(x):
    x=re.sub(r'^\{?\d\d\}?\s*','',x.strip()).replace('#####','')
    x=re.split(r'\n\(A\)',x)[0];return re.sub(r'\s+',' ',x).strip()[:420]
C={}
for l in open(clas):
    n,m,a,v,r=l.rstrip('\n').split('|',4);C[int(n)]=(m,a,int(v),r)
for x in anul.split(';'):
    if x:n,m,a=x.split(',');C[int(n)]=(m,a,2,'')
assert set(C)==set(g),set(g)^set(C)
Q=[x for x in json.load(open(S+'questoes.json')) if not x['id'].startswith(pre+'-')]
for n in sorted(g):
    m,a,v,r=C[n];q=d['q'][str(n)];im=[]
    if str(n) in d['t']:t=d['t'][str(n)];im.append([f'provas/{pre}/{t[0]}.webp',*t[2]])
    im.append([f'provas/{pre}/{pre}-{n:02d}.webp',*q['sz']])
    o={'id':f'{pre}-{n:02d}','banca':banca,'ano':int(ano),'num':n,'mat':m,'assunto':a,'nivel':v,'texto':lim(q['t']),'imgs':im,'n':5,'c':'ABCDE'.find(g[n]),'res':r}
    if n in an:o['anulada']=True
    Q.append(o)
open(S+'questoes.json','w').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in Q)+'\n]\n')
import collections;print(len(Q),collections.Counter(x['mat'] for x in Q))
