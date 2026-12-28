import glob
o=open(glob.glob('/tmp/claude-tool-results/*/*68acdf83.html')[0]).read()
def cut(a,b): i=o.index(a); return o[i:o.index(b,i)]
s=open('src.html').read()
P={'MAT':cut('const MAT={','const NIV='),
'ENUN':cut('function enun(','function filtra('),
'DIALOG':cut('function pergunta(','function entrega('),
'ENTREGA':cut('function entrega(','const naTela='),
'MARCA':cut('function marca(','const A={'),
'TECLAS':cut("addEventListener('keydown'","addEventListener('pagehide'")}
for k,v in P.items():
    assert '//@@'+k+'\n' in s
    v=v.replace("ls.set('qv1-run',run)","guardaRun()").replace("ls.set('qv1-run',null)","guardaRun()")
    # o banco nao aceita listas dentro de listas: guarda as respostas como texto
    v=v.replace("ok:r.filter(x=>x[2]).length,r}","ok:r.filter(x=>x[2]).length,r:JSON.stringify(r),nome:R.nome||''}")
    s=s.replace('//@@'+k+'\n',v)
# IMGS: conteudos novos e questao mostrada como na prova original
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
r("'Reprodução']","'Reprodução','Fotossíntese e respiração','Biotecnologia']")
r("['Inglês',['Interpretação',","['Inglês',['Interpretação em inglês',")
r("'Polímeros']","'Polímeros','Ligações intermoleculares']")
r("'Brasil contemporâneo']","'Brasil contemporâneo','África','América Colonial']")
r("'Geopolítica']","'Geopolítica','Mudanças climáticas','Impactos ambientais']")
r("'Literatura contemporânea']","'Literatura contemporânea','Semântica','Obras obrigatórias','Arte e linguagem visual']")
r("function enun(q){","function enun(q){if(q.imgs)return`<div class=\"fac\">${q.imgs.map(([u,w,h])=>/^[\\w.\\/-]+$/.test(u)?`<div class=\"${w>1000?'larga':''}\"><img src=\"${u}\" width=\"${+w}\" height=\"${+h}\" alt=\"${esc(q.texto)}\"></div>`:'').join('')}</div>`;")
r("function alts(q,sel,cut,fim){","function alts(q,sel,cut,fim){if(q.imgs)return`<div class=\"let\" role=\"group\" aria-label=\"Sua resposta\">${[...L].slice(0,q.n||5).map((l,i)=>`<button data-alt=\"${i}\" class=\"${fim?i===q.c?'ok':i===sel?'no':'':i===sel?'sel':''}\" aria-pressed=\"${i===sel}\"${fim?' disabled':''}>${l}</button>`).join('')}</div>`;")
s=s.replace('v===byId.get(id).c?1:0','certa(byId.get(id),v)?1:0')
s=s.replace("fim?i===q.c?'ok'","fim?certa(q,i)?'ok'")
assert 'qv1' not in s, s[s.index('qv1')-80:][:200]
open('index.html','w').write(s)
open('questoes.json','w').write('[]\n');open('analise.json','w').write('[]\n')
