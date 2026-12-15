# Regras deste repositório (painéis NOAH | Método GPS)

Antes de CADA commit que mexa em qualquer painel (`index.html`, `garden/`, `costillas/`, `masseria/`, `geral/`), rode:

    python3 scripts/garantir_caixa.py

Ele recoloca, se tiver sumido, o bloco "Diárias de extras" (`<section id="diarias">` + `caixa/dados.js` + `caixa/diarias.js`) e o link "Caixa e recibos" de cada casa. Ao reescrever um painel, mantenha esses trechos.

- Nunca colocar CPF, telefone ou salário em `caixa/dados.js` nem em nenhum arquivo do repositório (ele é público).
- As páginas dos caixas (`caixa/<casa>-<código>/`) são geradas por `python3 scripts/gerar_caixa.py` a partir de `caixa/modelo/`. Cada caixa só recebe o link da sua casa.
- Os recibos chegam sozinhos pela planilha Google (`CAIXA.planilha.url`). A cada fechamento, lance em `CAIXA.diarias.caixa` as diárias pagas que aparecem na ficha e atualize `CAIXA.diarias.fichas`.
- Antes de enviar, faça `git pull --rebase` (outras sessões também publicam aqui).

Mais detalhes no README.md.
