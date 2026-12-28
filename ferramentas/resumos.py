import re,json,glob
R={}
for f in sorted(glob.glob('/home/claude/site/res/*.md')):
    for b in open(f).read().split('\n## '):
        b=b.lstrip('# ').strip();k,t=b.split('\n',1);assert k not in R,k;R[k]=t.strip()
Q=json.load(open('/home/claude/vestibular2027/questoes.json'))
s=open('/home/claude/site/index.html').read()
c={(q['mat'],q['assunto']) for q in Q}
print(len(R),'faltam:',[a for a in sorted(c) if '|'.join(a) not in R]);print('sobram:',[k for k in R if tuple(k.split('|')) not in c])
for k,t in R.items():
    assert t.count('**')%2==0,k
    x=re.sub(r'\*\*.+?\*\*','',t);assert x.count('*')%2==0,k
    assert t.count('{')==t.count('}'),k
    if '\n\n' not in t:print('um paragrafo',k)
json.dump(R,open('/home/claude/vestibular2027/resumos.json','w'),ensure_ascii=False,separators=(',',':'))
