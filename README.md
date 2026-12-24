# 🇯🇵 Japão 2027

Webapp do roteiro de Matheus & Monique (8 a 28/01/2027), pensado para celular.

- `src.html`: layout, estilos, ilustrações e lógica
- `data.py`: conteúdo (dias, paradas, trechos, dicas, clima, pendências, hotéis), lê `raw.json` e `geo.json`
- `index.html`: página gerada, é ela que vai para o ar

## Gerar de novo depois de editar

```bash
npm install     # só na primeira vez (ícones)
bash make.sh    # requer Python 3 e Node
```

Faça commit do `index.html` gerado: o Vercel publica esse arquivo como está.

As marcações ficam salvas no `localStorage` do aparelho (fora do Claude não há sincronização entre celulares). Mais detalhes em `CLAUDE.md`.

## Previsão do tempo automática

`api/clima.js` é uma função do Vercel (`/api/clima`) que busca a previsão diária do AccuWeather para Tóquio, Kawaguchiko, Hakone, Kyoto e Osaka. O app chama essa função ao abrir e troca os números fixos pelos da previsão nos dias da viagem que ela cobrir. Os outros dias continuam com os valores do `data.py`.

- Variável obrigatória no Vercel: `ACCUWEATHER_API_KEY` (chave de developer.accuweather.com)
- Opcional: `ACCUWEATHER_DAYS` = `5` (plano gratuito, padrão), `10` ou `15` (planos pagos)
- A resposta fica 6h em cache: são até 5 consultas a cada 6h, abaixo do limite de 50/dia do plano gratuito
- Sem chave, ou se o AccuWeather falhar, o app mostra os valores fixos como antes
