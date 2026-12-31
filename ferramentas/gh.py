import re,shutil
s=open('index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
s,n=re.subn(r'<meta name="claude:search"[^>]*>','<meta name="description" content="Plataforma de estudos para o vestibular: conteúdos que mais caem, exercícios, listas e simulados.">',s);assert n==1
r("st('Salvo só neste navegador')","st('Avanço salvo neste navegador')",3)
r('<div id="status" role="status"></div>','''<footer><span id="status" role="status"></span><span class="row"><button id="copia">Baixar cópia do avanço</button><label for="volta" class="lk">Restaurar cópia<input type="file" id="volta" accept=".json,application/json"></label></span></footer>''')
r('#status{max-width:calc(1120px + 2*var(--lado));margin:0 auto;padding:0 var(--lado) 28px;font-size:14px;color:var(--mut)}','footer{max-width:calc(1120px + 2*var(--lado));margin:0 auto;padding:0 var(--lado) 28px;font-size:14px;color:var(--mut);display:flex;flex-wrap:wrap;gap:4px 24px;align-items:center;justify-content:space-between}footer button,.lk{min-height:44px;display:inline-flex;align-items:center;text-decoration:underline;cursor:pointer;position:relative}.lk input{position:absolute;inset:0;opacity:0;width:100%;cursor:pointer}.lk:focus-within{outline:3px solid var(--ink);outline-offset:2px}')
r("await fetch(f)","await fetch(f,{cache:'no-cache'})")
r("const pega=","""// ---- cópia do avanço em arquivo
$('#copia').onclick=()=>{salvaNota();const a=document.createElement('a'),d=new Date();a.href=URL.createObjectURL(new Blob([JSON.stringify({app:'vestibular2027',...R})],{type:'application/json'}));
  a.download=`avanco-vestibular-2027-${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}.json`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)};
$('#volta').onchange=async e=>{const f=e.target.files[0];e.target.value='';if(!f)return;let x;try{x=JSON.parse(await f.text())}catch{}
  if(x?.app!=='vestibular2027'||typeof x.prog!=='object')return pergunta('Arquivo não reconhecido','Escolha uma cópia baixada por este site.','Entendi',()=>{});
  pergunta('Restaurar esta cópia?','O avanço que está neste navegador será trocado pelo do arquivo.','Restaurar',()=>{for(const k of['prog','cfg','sims','lists'])R[k]=x[k]||{};persist('cfg');ls.set('v27',R);draw()})};

const pega=""")
r('<style>\n:root{','<link rel="manifest" href="manifest.json"><link rel="icon" href="icone.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="icone-192.png"><meta name="theme-color" media="(prefers-color-scheme:light)" content="#dfe5e9"><meta name="theme-color" media="(prefers-color-scheme:dark)" content="#17191c">\n<style>\n:root{')
# ---- contas (só no site publicado)
import json,os
FB=json.load(open('firebase.json')) if os.path.exists('firebase.json') else None
i=s.index("async function liga(){");j=s.index("// ---- cálculos",i);s=s[:i]+s[j:]
i=s.index("const ref=k=>");j=s.index("const junta=",i);s=s[:i]+"const flush=()=>flushNuvem();\n"+s[j:]
r("const R={prog:{},cfg:{meta:20},sims:{},lists:{},...ls.get('v27',{})};","const FB="+json.dumps(FB)+";\nlet eu=ls.get('v27-ativo',null);if(eu&&!!eu.rt!==!!FB)eu=null;\nconst K=x=>'v27'+x+':'+(eu?.id||'');\nconst R={prog:{},cfg:{meta:20},sims:{},lists:{},...(eu?ls.get(K(''),{}):{})};")
r("run=ls.get('v27-run',null)","run=eu?ls.get(K('-run'),null):null")
r("ls.get('v27-dirty',[])","eu?ls.get(K('-dirty'),[]):[]")
r("if(S===R)ls.set('v27-run',run)","if(S===R&&eu)ls.set(K('-run'),run)")
r("if(S!==R)return;ls.set('v27',R);if(k){dirty.add(k);ls.set('v27-dirty',[...dirty]);flush()}","if(S!==R||!eu)return;ls.set(K(''),R);if(k&&FB){dirty.add(k);ls.set(K('-dirty'),[...dirty]);flush()}")
r("persist('cfg');ls.set('v27',R);draw()","for(const q in R.prog)dirty.add('q:'+q);for(const q in R.sims)dirty.add('s:'+q);for(const q in R.lists)dirty.add('l:'+q);persist('cfg');draw()")
r("// ---- dados de exemplo: só na memória",open('conta.js').read()+"\n// ---- dados de exemplo: só na memória")
r("'redacao','provas'].includes(r)","'redacao','provas','conta'].includes(r)")
r("</nav></div></header>",'</nav><a href="#conta" id="eu" aria-label="Sua conta"></a></div></header>')
r("function draw(){","function draw(){if(!eu){entrada();return}$('#eu').textContent=iniciais(eu.nome);$('#eu').title=eu.nome;rota()==='conta'?$('#eu').setAttribute('aria-current','page'):$('#eu').removeAttribute('aria-current');")
r(".mo{display:grid;","""#top #eu{width:46px;height:46px;border-radius:50%;display:grid;place-items:center;background:light-dark(#3b4047,#4a5058);color:var(--gelo);font-weight:600;font-size:17px}#top #eu[aria-current]{background:var(--gelo);color:var(--esc)}@media(max-width:1000px){#top #eu{grid-column:3;grid-row:1}}
.fora #abas,.fora #eu,.fora #menu,.fora footer{display:none!important}.fora .marca b{display:block}.fora .ilha{width:auto;display:flex}.entra{display:grid;gap:18px;max-width:480px;width:100%}.fora main{display:grid;justify-items:center;padding-top:6vh}.entra2{display:grid;gap:22px;width:min(640px,100%)}.entra2 .entra{max-width:none}
.gente{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:16px}.gente .t{min-height:170px;font-size:20px;cursor:pointer}.ini{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;background:#fff8;font-weight:700;font-size:22px}
.mo{display:grid;""")
s=s.replace("input[type=date],textarea","input[type=date],input[type=email],input[type=password],textarea")
open('gh/index.html','w').write(s)
for f in('questoes.json','analise.json'):shutil.copy(f,'gh/'+f)
open('gh/.nojekyll','w').write('')
open('gh/README.md','w').write('# Vestibular 2027\n\nSite de estudos para o vestibular.\n\n- `index.html`: o site\n- `questoes.json`: banco de questões\n- `analise.json`: provas classificadas por conteúdo\n')
