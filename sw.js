// Deixa o app abrir sem internet depois da primeira visita.
const C = 'jp27-v1';
const CORE = ['/', '/icons/icon.svg', '/icons/favicon-32.png', '/icons/apple-touch-icon.png', '/icons/icon-192.png', '/icons/icon-512.png', '/icons/manifest.webmanifest'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(C).then((c) => c.addAll(CORE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== C).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});

// Rede primeiro para a página (para pegar edições do roteiro), com limite de 4 s; senão, a cópia salva.
async function page(req) {
  const c = await caches.open(C);
  try {
    const r = await Promise.race([fetch(req), new Promise((_, no) => setTimeout(() => no(new Error('lento')), 4000))]);
    if (r && r.ok) c.put('/', r.clone());
    return r;
  } catch (e) {
    return (await c.match('/')) || Response.error();
  }
}

// Salvo primeiro, atualizando por trás (ícones e fontes).
async function stale(req) {
  const c = await caches.open(C);
  const hit = await c.match(req);
  const net = fetch(req).then((r) => { if (r && (r.ok || r.type === 'opaque')) c.put(req, r.clone()); return r; }).catch(() => hit);
  return hit || net;
}

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const u = new URL(req.url);
  if (req.mode === 'navigate' || (u.origin === location.origin && u.pathname === '/')) return e.respondWith(page(req));
  if (u.origin === location.origin || u.hostname === 'fonts.googleapis.com' || u.hostname === 'fonts.gstatic.com') return e.respondWith(stale(req));
  // Previsão, câmbio e sincronização passam direto: o app guarda o último resultado no aparelho.
});
