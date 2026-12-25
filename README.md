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

Faça commit do `index.html` gerado: o Vercel publica esse arquivo como está, junto com `sw.js` e a pasta `icons/`.

As marcações ficam salvas só no aparelho (sem sincronização entre celulares). Mais detalhes em `CLAUDE.md`.

## Previsão do tempo automática

O app busca a previsão diária no Open-Meteo (gratuito, sem conta nem chave) ao abrir, para Tóquio, Kawaguchiko, Hakone, Kyoto e Osaka, até 16 dias à frente. Os dias que a previsão cobre substituem os números fixos do `data.py`; os outros continuam como estão. A última previsão fica salva no aparelho, então funciona sem internet.

O mesmo pedido traz a nebulosidade na altura do Monte Fuji (nuvens baixas e médias, de manhã e à tarde). A tela inicial tem o bloco "Monte Fuji visível?" com os dias de vista do roteiro (09, 15, 16, 17, 18 e 26, definidos em `FJD` no `src.html`), e cada um desses dias mostra um cartão com a chance no horário do ponto de vista. Antes de a previsão alcançar o dia, aparece "Previsão a partir de dd/mm".

## Outros recursos

- **Sem internet:** `sw.js` guarda a página e os ícones; depois da primeira visita o app abre offline.
- **Modo viagem:** de 8 a 28/01 (horário do Japão), o app abre no dia atual e marca a parada de agora e a seguinte.
- **Taxista:** botão "Mostrar ao taxista" com nome e endereço em japonês dos hotéis (conferidos em sites de reserva) e das paradas que têm nome em japonês.
- **Câmbio:** o conversor do Guia usa a cotação do dia (Frankfurter/BCE; reserva open.er-api.com). Os preços do roteiro seguem ¥1.000 = R$ 33.
- **Voltar ao hotel:** botão com a rota de transporte público no Google Maps, do lugar onde estiverem até o hotel daquela noite (em cada dia e, durante a viagem, na tela inicial).
- **Frases:** 16 frases em japonês no Guia, com áudio pela voz do próprio celular e opção de mostrar em letra grande (lista `FR` no `src.html`).
- **Relógio duplo:** hora de Brasília e do Japão na tela inicial.
- **Emergência:** 110, 119, Japan Visitor Hotline (24h) e os consulados do Brasil em Tóquio e Nagoia (horário comercial). O plantão consular ficou como pendência para conferir no site oficial.

## Pedidos de mudança pelo app

A tela "Pedir mudança" (lápis no topo da tela inicial, ou no Guia) envia o texto para `api/pedido.js`, que abre uma issue com o rótulo `pedido-app`. O workflow `.github/workflows/pedido.yml` roda a cada pedido ou resposta: o Claude ajusta `data.py`/`src.html`, o workflow publica no `main` e responde na issue. A resposta aparece na própria tela do app. Se o pedido estiver confuso, o Claude pergunta e a resposta pelo app reabre o ciclo.

Configuração necessária:
- Vercel (projeto `japao-2027`): `GITHUB_TOKEN` (token fine-grained com Issues: leitura e escrita neste repositório) e `PEDIDO_CODIGO` (código combinado entre vocês).
- GitHub (Settings › Secrets › Actions): `CLAUDE_CODE_OAUTH_TOKEN`, gerado com `claude setup-token`.
- GitHub: branch padrão `main` (os workflows de issue rodam a partir dele). Vercel: branch de produção `main`.
