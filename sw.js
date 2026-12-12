// Service worker: permite usar la app sin conexión y abrirla rápido.
// Si cambias archivos, sube el número de versión para forzar la actualización.
const CACHE = "pos-lite-v4";
const SHELL = ["./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "vendor/zxing-reader.js", "vendor/zxing_reader.wasm", "vendor/xlsx.full.min.js", "productos.json"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(SHELL.map(u => c.add(u).catch(() => null)))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const req = e.request;
  const cdn = /jsdelivr\.net|unpkg\.com/.test(req.url);
  if (req.method !== "GET" || (new URL(req.url).origin !== location.origin && !cdn)) return;
  const url = new URL(req.url);
  const networkFirst = req.mode === "navigate" || url.pathname.endsWith("/") || url.pathname.endsWith("index.html") || url.pathname.endsWith("productos.json");
  if (networkFirst) {
    // primero internet (para tener precios y versión al día); si no hay conexión, la copia guardada
    e.respondWith(fetch(req).then(r => { const c = r.clone(); caches.open(CACHE).then(ca => ca.put(req, c)); return r; })
      .catch(() => caches.match(req, { ignoreSearch: true }).then(r => r || caches.match("index.html"))));
  } else {
    e.respondWith(caches.match(req).then(r => r || fetch(req).then(res => { const c = res.clone(); caches.open(CACHE).then(ca => ca.put(req, c)); return res; })));
  }
});
