# gabarito da versão V (primeira coluna) da Fuvest -> dentro do json
import subprocess,re,json,sys
for y in sys.argv[1:]:
    t=subprocess.run(['pdftotext','-layout',f'raw/g{y}.pdf','-'],capture_output=True,text=True).stdout;g={}
    for l in t.split('\n'):
        m=re.match(r'^\s*(\d+)\s*[‐-]?\s*([A-E*])\s+(\d+)\s*[‐-]?\s*([A-E*])(?=\s|$)',l)
        if m:g.setdefault(m[1],m[2]);g.setdefault(m[3],m[4])
    p=f'fuvest-{y}.json';d=json.load(open(p));d['g']=g;json.dump(d,open(p,'w'),ensure_ascii=False);print(y,len(g),[k for k in g if g[k]=='*'],g['1'],g['46'],g.get('45'),g.get('90'))
