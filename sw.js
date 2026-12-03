// Rondas Lectoras · Biblioteca Viva — funciona sin internet.
const CACHE = 'rondas-grupos-20261203';
const BASE = ['./', './index.html', './datos.js', './manifest.webmanifest', './icons/192.png', './icons/512.png', './icons/apple-touch-icon.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(BASE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE && !k.startsWith('rondas-portadas')).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  if (u.pathname.includes('/portadas/')) {   // portadas: se guardan la primera vez que se ven
    e.respondWith(caches.open('rondas-portadas').then(c => c.match(e.request).then(r => r || fetch(e.request).then(n => { if (n.ok) c.put(e.request, n.clone()); return n; }))));
    return;
  }
  e.respondWith(fetch(new Request(e.request.url, {cache: 'no-cache'})).then(n => { if (n.ok) caches.open(CACHE).then(c => c.put(e.request, n.clone())); return n; }).catch(() => caches.match(e.request).then(r => r || caches.match('./index.html'))));
});
