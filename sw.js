const CACHE='sc-spieltag-v094-f5-design-test1';const SHELL=['./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./fans.webp','./icon-192-v091.png','./icon-512-v091.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(SHELL))));
self.addEventListener('message',e=>{if(e.data?.type==='ACTIVATE')self.skipWaiting()});
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
// Serve only this app's shell. Do not hijack unrelated same-origin navigations.
const shellURLs=new Set(SHELL.map(file=>new URL(file,self.registration.scope).href));
self.addEventListener('fetch',event=>{
 const req=event.request;
 if(req.method!=='GET')return;
 const url=new URL(req.url);
 if(url.origin!==self.location.origin)return;
 url.search='';url.hash='';
 if(url.href===self.registration.scope)url.pathname+='index.html';
 if(!shellURLs.has(url.href))return;
 event.respondWith(caches.open(CACHE).then(cache=>cache.match(url.href)).then(response=>response||fetch(req)));
});
