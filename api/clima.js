// Previsão do AccuWeather para as cidades do roteiro.
// Roda no Vercel em /api/clima. Precisa da variável ACCUWEATHER_API_KEY.
// ACCUWEATHER_DAYS (opcional): 5 no plano gratuito; 10 ou 15 em planos pagos.

// Os mesmos locais dos links "Ver no AccuWeather" do app.
const CITIES = {
  toquio: '1508872',
  fuji: '2334040',
  hakone: '218562',
  kyoto: '2334447',
  osaka: '225007',
};

// Ícone do AccuWeather (1–44) → ícone do app
function icon(n) {
  if ([1, 2, 30, 33, 34].includes(n)) return 'sun';
  if ([3, 4, 5, 35, 36, 37].includes(n)) return 'cloud-sun';
  if ([6, 7, 8, 38].includes(n)) return 'cloud';
  if (n === 11) return 'cloud-fog';
  if ([13, 14].includes(n)) return 'cloud-drizzle';
  if ([12, 18, 39, 40].includes(n)) return 'cloud-rain';
  if ([15, 16, 17, 41, 42].includes(n)) return 'cloud-lightning';
  if ([19, 20, 21, 25, 26, 29, 43, 44].includes(n)) return 'cloud-snow';
  if ([22, 23, 24, 31].includes(n)) return 'snowflake';
  if (n === 32) return 'wind';
  return 'cloud';
}

// Só o período da viagem: 08 a 28/01/2027 (evita que 24/12 vire "dia 24")
const inTrip = (date) => /^2027-01-(0[89]|1\d|2[0-8])$/.test(date);

async function forecast(key, apiKey, days) {
  const url = `https://dataservice.accuweather.com/forecasts/v1/daily/${days}day/${key}?language=pt-br&metric=true`;
  const r = await fetch(url, { headers: { Authorization: `Bearer ${apiKey}`, Accept: 'application/json' } });
  if (!r.ok) throw new Error(`AccuWeather ${r.status}`);
  const j = await r.json();
  const out = {};
  for (const f of j.DailyForecasts || []) {
    const date = String(f.Date || '').slice(0, 10);
    if (!inTrip(date)) continue;
    out[date] = {
      h: Math.round(f.Temperature.Maximum.Value),
      l: Math.round(f.Temperature.Minimum.Value),
      i: icon(f.Day && f.Day.Icon),
      t: (f.Day && f.Day.IconPhrase) || '',
    };
  }
  return out;
}

module.exports = async (req, res) => {
  const apiKey = process.env.ACCUWEATHER_API_KEY;
  const days = ['5', '10', '15'].includes(process.env.ACCUWEATHER_DAYS) ? process.env.ACCUWEATHER_DAYS : '5';
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  if (!apiKey) {
    res.setHeader('Cache-Control', 'no-store');
    res.status(200).send(JSON.stringify({ ok: false, error: 'sem chave' }));
    return;
  }
  const cities = {};
  const errors = [];
  await Promise.all(Object.entries(CITIES).map(async ([c, key]) => {
    try { cities[c] = await forecast(key, apiKey, days); } catch (e) { errors.push(`${c}: ${e.message}`); }
  }));
  const updated = new Date().toLocaleString('pt-BR', {
    timeZone: 'America/Sao_Paulo', day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit',
  }).replace(',', ' às');
  // 5 cidades por consulta; com 6h de cache ficam bem abaixo das 50 consultas/dia do plano gratuito.
  res.setHeader('Cache-Control', errors.length === 5 ? 'no-store' : 'public, s-maxage=21600, stale-while-revalidate=3600');
  res.status(200).send(JSON.stringify({ ok: errors.length < 5, updated, cities, errors }));
};
