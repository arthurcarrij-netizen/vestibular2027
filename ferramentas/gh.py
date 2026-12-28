import re,shutil
s=open('index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
s,n=re.subn(r'<meta name="claude:search"[^>]*>','<meta name="description" content="Plataforma de estudos para o vestibular: conteúdos que mais caem, exercícios, listas e simulados.">',s);assert n==1
r("st('Salvo só neste navegador')","st('Avanço salvo neste navegador')",3)
r('<div id="status" role="status"></div>','''<footer><span id="status" role="status"></span><span class="row"><button id="copia">Baixar cópia do avanço</button><label for="volta" class="lk">Restaurar cópia<input type="file" id="volta" accept=".json,application/json"></label></span></footer>''')
r('#status{max-width:1280px;margin:0 auto;padding:0 26px 28px;font-size:14px;color:var(--mut)}','footer{max-width:1280px;margin:0 auto;padding:0 26px 28px;font-size:14px;color:var(--mut);display:flex;flex-wrap:wrap;gap:4px 24px;align-items:center;justify-content:space-between}footer button,.lk{min-height:44px;display:inline-flex;align-items:center;text-decoration:underline;cursor:pointer;position:relative}.lk input{position:absolute;inset:0;opacity:0;width:100%;cursor:pointer}.lk:focus-within{outline:3px solid var(--ink);outline-offset:2px}')
r('#status{padding-inline:16px}','footer{padding-inline:16px}')
r("await fetch(f)","await fetch(f,{cache:'no-cache'})")
r("const pega=","""// ---- cópia do avanço em arquivo
$('#copia').onclick=()=>{salvaNota();const a=document.createElement('a'),d=new Date();a.href=URL.createObjectURL(new Blob([JSON.stringify({app:'vestibular2027',...R})],{type:'application/json'}));
  a.download=`avanco-vestibular-2027-${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}.json`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)};
$('#volta').onchange=async e=>{const f=e.target.files[0];e.target.value='';if(!f)return;let x;try{x=JSON.parse(await f.text())}catch{}
  if(x?.app!=='vestibular2027'||typeof x.prog!=='object')return pergunta('Arquivo não reconhecido','Escolha uma cópia baixada por este site.','Entendi',()=>{});
  pergunta('Restaurar esta cópia?','O avanço que está neste navegador será trocado pelo do arquivo.','Restaurar',()=>{for(const k of['prog','cfg','sims','lists'])R[k]=x[k]||{};persist('cfg');ls.set('v27',R);draw()})};

const pega=""")
r('<style>\n:root{','<link rel="manifest" href="manifest.json"><link rel="icon" href="icone.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="icone-192.png"><meta name="theme-color" content="#2b2e33">\n<style>\n:root{')
open('gh/index.html','w').write(s)
for f in('questoes.json','analise.json'):shutil.copy(f,'gh/'+f)
open('gh/.nojekyll','w').write('')
open('gh/README.md','w').write('# Vestibular 2027\n\nSite de estudos para o vestibular.\n\n- `index.html`: o site\n- `questoes.json`: banco de questões\n- `analise.json`: provas classificadas por conteúdo\n')
