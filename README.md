# Painel Garden Floripa · NOAH | Método GPS

Painel diário de fechamento do Garden Floripa, publicado pelo GitHub Pages em https://gardenfloripa.github.io/fechamento

- `index.html`: o painel (dados dos dias no início do script, em `DAYS`).
- `fotos/`: fotos das fichas de fechamento, uma por dia (`AAAA-MM-DD.jpg`).
- `.nojekyll`: publica os arquivos como estão.
- `_headers`: usado só quando o site estava no Netlify.

Atualizado a cada fechamento; o GitHub Pages publica sozinho a cada envio para a branch `main`.

## Painéis por casa
- `garden/`: versão simples do Garden, no padrão de Costillas e Masseria. É gerada a partir do `DAYS` do painel completo: depois de atualizar o `index.html`, rode `node scripts/gerar_garden.js .`
- `costillas/`, `masseria/`: painéis simples de fechamento.
- `geral/`: painel geral das três casas (lê os painéis ao vivo; a cópia de reserva é atualizada com `python3 scripts/atualizar_geral.py`).

A cada fechamento do Garden: atualizar o `index.html` (pocket), rodar `node scripts/gerar_garden.js .` e `python3 scripts/atualizar_geral.py`.

## Equipe · regras de lançamento
- Carlos Mainero (chef de bar): PJ sem ponto de 01/12 a 14/12; **CLT a partir de 15/12** (`clt:true`, com encargos). Salário R$ 3.900.

## Regra do tempo (escala 5x2)
Quando a previsão do dia seguinte trouxer alerta do Inmet, tempestade, trovoada, granizo ou chuva de 70% ou mais, o relatório diário e o painel simples do Garden mostram um alerta para avaliar folga coletiva ou equipe mínima. Com chuva de 50% a 69% ou pancadas, o alerta é de equipe reduzida. Em qualquer caso, a folga conta como a folga semanal da escala 5x2.
