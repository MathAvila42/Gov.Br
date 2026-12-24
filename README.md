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

O app busca a previsão diária no Open-Meteo (gratuito, sem conta nem chave) ao abrir, para Tóquio, Kawaguchiko, Hakone, Kyoto e Osaka, até 16 dias à frente. Os dias que a previsão cobre substituem os números fixos do `data.py`; os outros continuam como estão. A última previsão fica salva no aparelho, então funciona sem internet.
