# python3 ferramentas/resolve.py PREFIXO  (ex.: enem-2025) aplica ferramentas/resolucoes/PREFIXO.txt
import json,sys,collections
P=sys.argv[1];Q=json.load(open('questoes.json'));I={(q['num']):q for q in Q if q['id'].startswith(P+'-') and not q.get('disc')};n=collections.Counter()
for l in open(f'ferramentas/resolucoes/{P}.txt'):
    a,b,c=l.strip().split('|',2);q=I[int(a)];assert not q.get('anulada'),a;q['nivel']=int(b);q['res']=c;n[b]+=1;assert c.count('{')==c.count('}'),a
print(n,'faltam',[k for k,q in I.items() if not q.get('res')],'anuladas',[k for k,q in I.items() if q.get('anulada')],'com resolução:',sum(bool(q.get('res')) for q in Q))
json.dump(Q,open('questoes.json','w'),ensure_ascii=False,separators=(',',':'))
