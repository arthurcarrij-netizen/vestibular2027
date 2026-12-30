// ---- contas: cada pessoa tem o próprio avanço
const iniciais=n=>(String(n||'?').trim()[0]||'?').toUpperCase();
const vazio=()=>({prog:{},cfg:{meta:20},sims:{},lists:{}});
const temAvanco=x=>!!x&&!!(Object.keys(x.prog||{}).length||Object.keys(x.sims||{}).length||Object.keys(x.lists||{}).length||x.cfg?.provas?.length||x.cfg?.reds?.length);
const gente=()=>ls.get('v27-gente',[]);
const antigo=()=>ls.get('v27-migrado',0)?null:(x=>temAvanco(x)?x:null)(ls.get('v27',null));
const entraComo=x=>{salvaNota();ls.set('v27-ativo',x);history.replaceState(null,'','#inicio');location.reload()};
const sai=()=>{salvaNota();localStorage.removeItem('v27-ativo');history.replaceState(null,'','#inicio');location.reload()};
const guardados=()=>[...(antigo()?[{id:'',nome:'Avanço de antes das contas',x:antigo()}]:[]),...gente().map(g=>({...g,x:ls.get('v27:'+g.id,null)})).filter(g=>temAvanco(g.x))];
function entrada(){
  document.body.classList.add('fora');const G=gente(),a=antigo();
  if(FB)main.innerHTML=`<form class="t ice entra" id="fnuvem"><div><h1>Entrar</h1><p style="margin-top:8px">Cada conta guarda o próprio avanço.</p></div>
    <label class="fld" for="ce">E-mail<input type="email" id="ce" autocomplete="username" required></label><label class="fld" for="cs">Senha<input type="password" id="cs" autocomplete="current-password" required></label>
    <p id="cinfo" role="status"></p><div class="row"><button class="btn" id="cgo">Entrar</button><button class="btn alt" type="button" data-a="esqueci">Criar ou trocar a senha</button></div></form>`;
  else main.innerHTML=`<div class="entra2"><h1>${G.length?'Quem vai estudar?':'Vamos começar'}</h1>${G.length?`<div class="gente">${G.map((g,i)=>`<button class="t ${['yel','grn','ice','sl'][i%4]}" data-eu="${esc(g.id)}"><span class="ini">${esc(iniciais(g.nome))}</span><strong>${esc(g.nome)}</strong></button>`).join('')}</div>`:''}
    <form class="t ${G.length?'':'yel'} entra" id="fgente"><div><h2 style="font-size:22px">${G.length?'Adicionar pessoa':'Qual é o seu nome?'}</h2>${a?'<p style="margin-top:8px">O avanço que já está neste navegador vai ficar com esta pessoa.</p>':'<p style="margin-top:8px">Cada pessoa tem o próprio avanço, separado das outras.</p>'}</div>
    <label class="fld" for="gn">Nome<input type="text" id="gn" maxlength="24" autocomplete="off" required></label><p id="cinfo" role="status"></p><div class="row"><button class="btn">${G.length?'Adicionar':'Começar'}</button></div></form></div>`;
}
V.conta=()=>{const O=FB?guardados():[];return cab('Sua conta')+`<div class="mo"><section class="t yel w2"><h2>Você está como</h2><div><p class="mid">${esc(eu.nome)}</p>${eu.email&&eu.email!==eu.nome?`<p>${esc(eu.email)}</p>`:''}</div><div class="row"><button class="btn" data-a="trocar">${FB?'Sair da conta':'Trocar de pessoa'}</button></div></section>
  <section class="t ice w2"><h2>Onde seu avanço fica</h2><p>${FB?'Na sua conta. Entre com ela em outro aparelho e continue de onde parou.':'Neste navegador, separado das outras pessoas. Ainda não há senha: quem abrir o site neste aparelho consegue escolher qualquer nome.'}</p><p class="mut">${FB?'':'Em outro aparelho, use Baixar e Restaurar cópia, no fim da página.'}</p></section>
  ${O.length?`<section class="t w4"><h2>Avanço guardado neste aparelho</h2><p>Você pode somar um destes à sua conta. Traga só o que é seu.</p><div class="list">${O.map(o=>`<div class="mrow"><strong>${esc(o.nome)}</strong><span>${pl(Object.keys(o.x.prog||{}).length,'questão','questões')}</span><button class="btn alt" data-soma="${esc(o.id)}">Trazer</button></div>`).join('')}</div></section>`:''}
  ${FB?'':`<section class="t w4"><h2>Apagar esta pessoa</h2><p>Remove ${esc(eu.nome)} e todo o avanço deste navegador. Baixe uma cópia antes, se quiser guardar.</p><div class="row"><button class="btn alt" data-a="apagaeu">Apagar</button></div></section>`}</div>`};
Object.assign(A,{
trocar(){if(dirty.size&&FB)pergunta('Ainda falta enviar respostas','Elas estão guardadas neste navegador e sobem quando você entrar de novo aqui.','Sair mesmo assim',sai);else sai()},
apagaeu(){pergunta(`Apagar ${eu.nome}?`,'Todo o avanço desta pessoa neste navegador será perdido.','Apagar',()=>{ls.set('v27-gente',gente().filter(g=>g.id!==eu.id));const id=eu.id;eu=null;for(const k of['v27:','v27-run:','v27-dirty:'])localStorage.removeItem(k+id);localStorage.removeItem('v27-ativo');history.replaceState(null,'','#inicio');location.reload()})},
async esqueci(){const e=$('#ce').value.trim(),i=$('#cinfo');if(!$('#ce').checkValidity()||!e){i.textContent='Escreva seu e-mail acima e toque de novo.';$('#ce').focus();return}
  i.textContent='Enviando…';try{await auth('accounts:sendOobCode',{requestType:'PASSWORD_RESET',email:e});i.textContent='Se este e-mail tem conta aqui, a mensagem para criar a senha já foi enviada. Confira também o spam.'}catch(x){i.textContent=x.semrede?'Sem conexão. Tente de novo.':x.message.startsWith('EMAIL_NOT')?'Se este e-mail tem conta aqui, a mensagem para criar a senha já foi enviada. Confira também o spam.':'Não consegui enviar agora. Tente mais tarde.'}}});
main.addEventListener('click',e=>{const b=e.target.closest('[data-eu],[data-soma]');if(!b)return;
  if(b.dataset.eu!==undefined){const g=gente().find(g=>g.id===b.dataset.eu);if(g)entraComo(g)}
  else{const o=guardados().find(o=>o.id===b.dataset.soma);if(o)pergunta('Trazer este avanço?',`As respostas de “${o.nome}” serão somadas às da sua conta.`,'Trazer',()=>{soma(o.x);if(o.id)ls.set('v27-gente',gente().filter(g=>g.id!==o.id));else ls.set('v27-migrado',1);naTela()})}});
function soma(x){for(const k in x.prog||{}){R.prog[k]=junta(R.prog[k]||{},x.prog[k]);dirty.add('q:'+k)}for(const k in x.sims||{})if(!R.sims[k]){R.sims[k]=x.sims[k];dirty.add('s:'+k)}for(const k in x.lists||{})if(!R.lists[k]){R.lists[k]=x.lists[k];dirty.add('l:'+k)}
  R.cfg=somaCfg(R.cfg,x.cfg||{});persist('cfg')}
const somaCfg=(a,b)=>{const un=(p,q,k)=>[...new Map([...(q||[]),...(p||[])].map(x=>[k(x),x])).values()],c={...b,...a};if(a.provas||b.provas)c.provas=un(a.provas,b.provas,x=>x.n);if(a.reds||b.reds)c.reds=un(a.reds,b.reds,x=>x.t);return c};
main.addEventListener('submit',async e=>{e.preventDefault();
  if(e.target.id==='fgente'){const n=$('#gn').value.trim(),G=gente();if(!n)return;if(G.some(g=>sem(g.nome)===sem(n))){$('#cinfo').textContent='Já existe alguém com esse nome. Escolha outro.';return}
    const g={id:Date.now().toString(36)+(Math.random()*1296|0).toString(36),nome:n},a=antigo();
    if(a){ls.set('v27:'+g.id,a);const r=ls.get('v27-run',null);if(r)ls.set('v27-run:'+g.id,r);if(!temAvanco(ls.get('v27:'+g.id,null))){$('#cinfo').textContent='O navegador não deixou guardar. Libere espaço e tente de novo.';return}}
    ls.set('v27-migrado',1);ls.set('v27-gente',[...G,g]);entraComo(g)}
  else if(e.target.id==='fnuvem'){const i=$('#cinfo'),b=$('#cgo');b.disabled=true;i.textContent='Entrando…';
    try{const r=await auth('accounts:signInWithPassword',{email:$('#ce').value.trim(),password:$('#cs').value,returnSecureToken:true});$('#cs').value='';entraComo({id:r.localId,nome:r.displayName||r.email,email:r.email,rt:r.refreshToken})}
    catch(x){b.disabled=false;i.textContent=x.semrede?'Sem conexão. Tente de novo.':/^TOO_MANY/.test(x.message)?'Muitas tentativas. Espere alguns minutos.':/^(INVALID|EMAIL_NOT|MISSING|USER_DIS)/.test(x.message)?'E-mail ou senha incorretos.':'Não consegui entrar agora. Tente mais tarde.'}}});
// ---- nuvem (Firebase, direto pela API): um documento por parte do avanço
const URLA=FB?.auth||'https://identitytoolkit.googleapis.com/v1/',URLT=FB?.token||'https://securetoken.googleapis.com/v1/token',URLD=FB?.dados||'https://firestore.googleapis.com/v1/';
async function manda(u,o){let r;try{r=await fetch(u,o)}catch{throw Object.assign(new Error('rede'),{semrede:true})}const j=await r.json().catch(()=>({}));if(!r.ok)throw Object.assign(new Error(j.error?.message||String(r.status)),{cod:r.status,est:j.error?.status});return j}
const auth=(c,b)=>manda(URLA+c+'?key='+FB.key,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)});
let tk=null,tkFim=0,visto={},indo=false,adia=0;
async function token(){if(tk&&Date.now()<tkFim)return tk;const r=await manda(URLT+'?key='+FB.key,{method:'POST',body:new URLSearchParams({grant_type:'refresh_token',refresh_token:eu.rt})});tk=r.id_token;tkFim=Date.now()+(+r.expires_in-120)*1e3;if(r.refresh_token!==eu.rt){eu={...eu,rt:r.refresh_token};if(ls.get('v27-ativo',{})?.id===eu.id)ls.set('v27-ativo',eu)}return tk}
const pasta=()=>`projects/${FB.proj}/databases/(default)/documents/users/${eu.id}/d`;
const dados=async(c,o={})=>manda(URLD+c,{...o,headers:{Authorization:'Bearer '+await token(),'Content-Type':'application/json'}});
const parteQ=id=>{let h=0;for(const c of id)h=(h*31+c.charCodeAt(0))>>>0;return'p'+(h%16).toString(16)};
const parteDe=k=>k==='cfg'?'cfg':k[0]==='s'?'sims':k[0]==='l'?'lists':parteQ(k.slice(2));
const corpo=s=>s==='cfg'?R.cfg:s==='sims'||s==='lists'?R[s]:Object.fromEntries(Object.entries(R.prog).filter(([id])=>parteQ(id)===s));
function recebe(d){const s=d.name.split('/').pop();if(visto[s]===d.updateTime)return false;visto[s]=d.updateTime;let x;try{x=JSON.parse(d.fields.j.stringValue)}catch{return false}
  if(s==='cfg')R.cfg=dirty.has('cfg')?somaCfg(R.cfg,x):{meta:20,...x};
  else if(s==='sims'||s==='lists'){const pre=s==='sims'?'s:':'l:',n={...x};for(const k of dirty)if(k.startsWith(pre)){const i=k.slice(2);if(R[s][i])n[i]=R[s][i];else delete n[i]}R[s]=n}
  else if(s[0]==='p')for(const id in x)R.prog[id]=!R.prog[id]?x[id]:dirty.has('q:'+id)?junta(R.prog[id],x[id]):junta(x[id],R.prog[id]);
  return true}
async function puxa(){const r=await dados(pasta()+'?pageSize=100');let m=false;for(const d of r.documents||[])m=recebe(d)||m;if(m){ls.set(K(''),R);suave()}}
async function sobe(s){for(let n=0;n<4;n++){const ks=[...dirty].filter(k=>parteDe(k)===s),j=JSON.stringify(corpo(s));for(const k of ks)dirty.delete(k);
  try{const d=await dados(`${pasta()}/${s}?`+(visto[s]?'currentDocument.updateTime='+encodeURIComponent(visto[s]):'currentDocument.exists=false'),{method:'PATCH',body:JSON.stringify({fields:{j:{stringValue:j}}})});visto[s]=d.updateTime;return}
  catch(e){for(const k of ks)dirty.add(k);if(!(e.cod===409||e.cod===404||e.est==='FAILED_PRECONDITION'||e.est==='ALREADY_EXISTS'))throw e;if(e.cod===404)delete visto[s];else await puxa()}}throw new Error('conflito')}
async function sincroniza(puxar){if(!FB||!eu||indo)return;indo=true;clearTimeout(adia);
  try{if(puxar)await puxa();while(dirty.size)await sobe(parteDe([...dirty][0]));ls.set(K('-dirty'),[...dirty]);st('Avanço salvo na sua conta')}
  catch(e){ls.set(K('-dirty'),[...dirty]);if(/^(TOKEN_EXPIRED|USER_|INVALID_REFRESH)/.test(e.message)){st('Entre de novo na sua conta para continuar salvando.')}else{st(e.semrede?'Sem conexão. Seu avanço está neste navegador e sobe quando a internet voltar.':'Não consegui salvar na conta agora. Seu avanço está guardado neste navegador.');adia=setTimeout(()=>sincroniza(true),30e3)}}
  finally{indo=false}}
function flushNuvem(){if(!FB)return;st('Salvando…');clearTimeout(adia);adia=setTimeout(()=>sincroniza(false),1200)}
function liga(){if(!eu)return;if(!FB){st(`Avanço de ${eu.nome} salvo neste navegador`);return}st('Conectando…');sincroniza(true);
  addEventListener('online',()=>sincroniza(true));document.addEventListener('visibilitychange',()=>{if(document.hidden){salvaNota();if(dirty.size)sincroniza(false)}else sincroniza(true)})}
