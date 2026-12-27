// Pagina e ricette: prima la rete, poi la copia salvata. Foto e caratteri: prima la copia salvata.
const BASE='ricettario-base-1',FOTO='ricettario-foto-1';
self.addEventListener('install',e=>e.waitUntil(caches.open(BASE).then(c=>c.addAll(['./','ricette.json','manifest.webmanifest','icone/192.png'])).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('ricettario-')&&n!=BASE&&n!=FOTO).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
const salva=async(nome,req,res)=>{if(res.ok)await(await caches.open(nome)).put(req,res.clone()).catch(()=>{});return res};
self.addEventListener('fetch',e=>{
  const r=e.request,u=new URL(r.url);if(r.method!='GET')return;
  const mio=u.origin==location.origin,font=/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
  if(!mio&&!font)return;
  if(font||/\.(jpg|png)$/.test(u.pathname))e.respondWith(caches.match(r).then(c=>c||fetch(r).then(x=>salva(FOTO,r,x))));
  else e.respondWith(fetch(r).then(x=>salva(BASE,r,x)).catch(async()=>await caches.match(r)||(r.mode=='navigate'?caches.match('./'):Response.error())));
});
