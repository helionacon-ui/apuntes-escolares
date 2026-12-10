// Service worker de Apuntes Escolares: guarda el portal, el código común y las páginas visitadas para usarlas sin conexión.
// Páginas: primero la red (siempre la última versión); sin conexión, la copia guardada.
const CACHE = 'ae-20261210e';
const CORE = ['./', './index.html', './aviso.html', './estilos.html', './curriculo.json', './busqueda.json', './manifest.webmanifest',
  './comun/guia.css?v=20261210e', './comun/piel.css?v=20261210e', './comun/piel-temas.css?v=20261210e', './comun/asig-nav.js?v=20261210e',
  './comun/piel.js?v=20261210e', './comun/guia.js?v=20261210e', './comun/sugerencias.js?v=20261210e', './comun/reels.js?v=20261210e', './comun/sims.js?v=20261210e', './comun/ejercicios.js?v=20261210e', './comun/ejercicios.css?v=20261210e',
  './icon-192.png', './icon-512.png', './icon-maskable-512.png', './apple-touch-icon.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(CORE.map(u => c.add(u).catch(() => {})))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (/youtube|ytimg|workers\.dev|api\.github|raw\.githubusercontent/.test(url.host)) return;
  const isPage = req.mode === 'navigate' || url.pathname.endsWith('.html') || url.pathname.endsWith('/') || url.pathname.endsWith('.json');
  if (isPage) {
    e.respondWith(fetch(req).then(r => { if (r.ok) { const cp = r.clone(); caches.open(CACHE).then(c => c.put(req, cp)); } return r; })
      .catch(() => caches.match(req, { ignoreSearch: true }).then(h => h || caches.match('./index.html'))));
    return;
  }
  e.respondWith(caches.match(req).then(hit => {
    const net = fetch(req).then(r => { if (r && (r.ok || r.type === 'opaque')) { const cp = r.clone(); caches.open(CACHE).then(c => c.put(req, cp)); } return r; }).catch(() => hit);
    return hit || net;
  }));
});
