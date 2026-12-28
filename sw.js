// Páginas e dados: rede primeiro, cópia guardada quando não há internet. Recortes das provas: cópia primeiro.
const C='v27-1';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('v27-')&&x!==C).map(x=>caches.delete(x)))).then(()=>clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
  const guarda=async s=>{if(s.ok){const c=await caches.open(C);await c.put(r,s.clone()).catch(()=>{})}return s};
  if(u.pathname.endsWith('.webp'))e.respondWith(caches.match(r).then(m=>m||fetch(r).then(guarda)));
  else e.respondWith(fetch(r).then(guarda).catch(async()=>await caches.match(r,{ignoreSearch:true})||(r.mode==='navigate'?await caches.match('./'):null)||Response.error()))});
