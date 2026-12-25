# Japão 2027: webapp do roteiro

App de página única, em português, pensado para celular (360–400 px). Viagem de 8 a 28/01/2027.

## Arquivos
- `src.html`: layout, estilos, ilustrações SVG e lógica. Edite aqui.
- `data.py`: conteúdo (dias, paradas, trechos, dicas, clima, pendências, hotéis). Edite aqui.
- `raw.json`: tabelas extraídas do roteiro original, lidas por `data.py`.
- `geo.json`: contorno do mapa do Japão.
- `index.html`: resultado gerado. Não edite à mão.
- `sw.js`: service worker para abrir sem internet. Ao mudar a lista de arquivos, troque a versão em `C`.
- `icons/`: favicon e ícone de tela inicial (bandeira do Japão), copiados para o site no build.

## Gerar
`npm install` (só na primeira vez, traz os ícones) e depois `bash make.sh`. Requer Python 3 e Node.
Abra `index.html` no navegador.

## Regras
- Preços em ienes e reais (¥1.000 = R$ 33). Não mostrar valores do que já foi pago.
- Separar linha de trem e estação. Todo dia sai do hotel e volta a ele, com link de rota no Google Maps.
- Clima: Open-Meteo ao vivo (até 16 dias) sobre os valores fixos do AccuWeather em `data.py`, sempre com data da consulta. Nunca inventar dia sem previsão.
- Não incluir números de reserva.

## Clima ao vivo
O app chama `api.open-meteo.com` direto do navegador (sem chave), sobrepõe os dias cobertos e calcula a visibilidade do Fuji. Câmbio do dia via Frankfurter. Ver README.

## Sincronização
Não há sincronização entre celulares: as marcações ficam no localStorage de cada aparelho. `claude.use('db')` só funciona quando a página roda como artifact do Claude.
Artifact original: https://claude.ai/artifact/6BgsFkQkN4GFjjxVL8TrCV

## Publicação
Toda mudança vai para o `main`: commit no branch de trabalho, PR e merge no `main`, e depois deploy de produção do `main` no Vercel (projeto `japao-2027`).

## Pedidos pelo app
`api/pedido.js` abre issues com o rótulo `pedido-app`; `.github/workflows/pedido.yml` aplica com o Claude, publica direto no `main` e responde na issue. Só roda para issues e comentários do dono do repositório. Ver README.
