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
- **Mostrar em japonês:** botão "Mostrar em japonês", com a frase ここに行きたいです (Quero ir a este lugar), com nome e endereço em japonês dos hotéis (conferidos em sites de reserva) e das paradas que têm nome em japonês.
- **Câmbio:** o conversor do Guia usa a cotação do dia (Frankfurter/BCE; reserva open.er-api.com). Os preços do roteiro seguem ¥1.000 = R$ 33.
- **Voltar ao hotel:** botão com a rota de transporte público no Google Maps, do lugar onde estiverem até o hotel daquela noite (em cada dia e, durante a viagem, na tela inicial).
- **Frases:** 16 frases em japonês no Guia, com áudio pela voz do próprio celular e opção de mostrar em letra grande (lista `FR` no `src.html`).
- **Relógio duplo:** hora de Brasília e do Japão na tela inicial.
- **Emergência:** 110, 119, Japan Visitor Hotline (24h) e os consulados do Brasil em Tóquio e Nagoia (horário comercial). O plantão consular ficou como pendência para conferir no site oficial.

## Horários marcados
`AP` em `data.py` lista o que tem hora certa (slots, abertura de parque, ônibus, Shinkansen, voo), com a hora de sair e de onde. Aparece no dia, na tela inicial (os dois próximos) e em Pendências (todos). Durante a viagem, o próximo ganha contorno e contagem regressiva.

## Deslocamentos no programa
`via.py` diz, para cada parada, como chegar da parada anterior (ou do hotel), só a pé, trem/metrô, ônibus e, em Hakone, barco e teleférico. O `>` é a volta ao hotel. Aparece entre as paradas do Programa de cada dia.

## Reserva nos lugares de comida
`RES` em `data.py` marca cada lugar de comida: "Reservar" (com botão para o site e o valor da reserva para dois), "Reserva por telefone" ou "Sem reserva". Lugar sem entrada em `RES` aparece como "Sem reserva".

Os deslocamentos em `via.py` são escritos em passos separados por ` | `: `pé`, `trem`/`metrô`/`ônibus`/`barco`/`cabo LINHA: ORIGEM > DESTINO: DETALHE`, `bald`, `$` (preço), `ou` e `obs`. A baldeação entre dois embarques seguidos é deduzida sozinha. No app, cada embarque aparece com estação (ou parada, ou porto) de origem e de destino.

## Decidir no dia
Uma parada com `op` (hoje, a ida de Narita ao hotel em 08/01, no `data.py`) mostra logo abaixo um cartão por opção, com passo a passo, horários e botão. Os selos de situação são `ok` (Reservado), `buy` (A comprar), `dec` (Decidir no dia) e `dia` (Pagar no dia).
