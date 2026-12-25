// Pedidos de mudança enviados pelo app. Roda no Vercel em /api/pedido.
// Cria uma issue no GitHub com o rótulo "pedido-app"; a automação em
// .github/workflows/pedido.yml aplica a mudança e responde na issue.
// Variáveis no Vercel: GITHUB_TOKEN (token com acesso de escrita a Issues
// deste repositório) e PEDIDO_CODIGO (código combinado entre vocês).

const REPO = 'MathAvila42/Gov.Br';
const LABEL = 'pedido-app';

async function gh(path, opts = {}) {
  const r = await fetch(`https://api.github.com/repos/${REPO}${path}`, {
    ...opts,
    headers: {
      Authorization: `Bearer ${process.env.GITHUB_TOKEN}`,
      Accept: 'application/vnd.github+json',
      'User-Agent': 'japao-2027-app',
      'Content-Type': 'application/json',
      ...(opts.headers || {}),
    },
  });
  if (!r.ok) throw new Error(`GitHub ${r.status}`);
  return r.status === 204 ? null : r.json();
}

function body(req) {
  if (req.body && typeof req.body === 'object') return Promise.resolve(req.body);
  return new Promise((ok) => {
    let b = '';
    req.on('data', (c) => (b += c));
    req.on('end', () => { try { ok(JSON.parse(b || '{}')); } catch (e) { ok({}); } });
  });
}

const send = (res, code, obj) => {
  res.statusCode = code;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  res.end(JSON.stringify(obj));
};

// Igualdade em tempo constante, para não dar pistas do código
function same(a, b) {
  a = String(a || ''); b = String(b || '');
  let d = a.length ^ b.length;
  for (let i = 0; i < Math.max(a.length, b.length); i++) d |= (a.charCodeAt(i) || 0) ^ (b.charCodeAt(i) || 0);
  return d === 0;
}

module.exports = async (req, res) => {
  if (!process.env.GITHUB_TOKEN || !process.env.PEDIDO_CODIGO) return send(res, 503, { ok: false, erro: 'Pedidos ainda não configurados no Vercel.' });
  const url = new URL(req.url, 'http://x');
  const q = req.method === 'GET' ? Object.fromEntries(url.searchParams) : await body(req);
  if (!same(q.codigo, process.env.PEDIDO_CODIGO)) return send(res, 401, { ok: false, erro: 'Código errado.' });

  try {
    if (req.method === 'GET') {
      // Últimos pedidos, com a última resposta do Claude
      const list = await gh(`/issues?labels=${LABEL}&state=all&per_page=10&sort=created&direction=desc`);
      const out = await Promise.all(list.filter((i) => !i.pull_request).map(async (i) => {
        let resp = '';
        if (i.comments) {
          const cs = await gh(`/issues/${i.number}/comments?per_page=100`);
          const last = cs.length ? cs[cs.length - 1] : null;
          if (last) resp = last.body;
        }
        return { n: i.number, titulo: i.title, aberto: i.state === 'open', criado: i.created_at, resposta: resp.slice(0, 1500) };
      }));
      return send(res, 200, { ok: true, pedidos: out });
    }

    if (req.method !== 'POST') return send(res, 405, { ok: false });
    const texto = String(q.texto || '').trim().slice(0, 4000);
    const quem = ['Monique', 'Matheus'].includes(q.quem) ? q.quem : 'Alguém';
    if (texto.length < 5) return send(res, 400, { ok: false, erro: 'Escreva o pedido.' });

    if (q.n) {
      // Resposta a um pedido em aberto
      const i = await gh(`/issues/${Number(q.n)}`);
      if (!i.labels.some((l) => l.name === LABEL)) return send(res, 400, { ok: false, erro: 'Pedido não encontrado.' });
      await gh(`/issues/${i.number}/comments`, { method: 'POST', body: JSON.stringify({ body: `**${quem}:** ${texto}` }) });
      return send(res, 200, { ok: true, n: i.number });
    }

    const titulo = texto.replace(/\s+/g, ' ').slice(0, 70) + (texto.length > 70 ? '…' : '');
    const i = await gh('/issues', {
      method: 'POST',
      body: JSON.stringify({ title: titulo, body: `${texto}\n\n— ${quem}, pelo app`, labels: [LABEL] }),
    });
    return send(res, 200, { ok: true, n: i.number });
  } catch (e) {
    return send(res, 502, { ok: false, erro: 'Não consegui falar com o GitHub. Tentem de novo.' });
  }
};
