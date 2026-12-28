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
Vale para o relatório diário, o Garden simples e o Painel Geral. Olha a previsão do dia seguinte (`clima[1]` do último dia no `index.html`) e os alertas oficiais do dia (`alertas`: Inmet, Defesa Civil etc.).
- Alerta oficial, tempestade, trovoada, granizo, chuva de 70% ou mais, ou vento de 50 km/h ou mais: avaliar folga coletiva ou equipe mínima.
- Pancadas ou garoa, chuva de 50% a 69%, ou vento de 35 km/h ou mais: equipe reduzida, com o resto de sobreaviso.
A folga conta como a folga semanal da escala 5x2.

## Painel do Caixa e recibos de diária (`caixa/`)
Um link por casa, cada caixa recebe só o seu (a página não troca de casa nem mostra as outras):
- Garden: https://gardenfloripa.github.io/fechamento/caixa/garden-1c4d64/
- Costillas: https://gardenfloripa.github.io/fechamento/caixa/costillas-aea081/
- Masseria: https://gardenfloripa.github.io/fechamento/caixa/masseria-79fe1d/

As páginas são geradas a partir de `caixa/modelo/` (painel.html e recibos.html): depois de mudar um modelo, rode `python3 scripts/gerar_caixa.py`. `caixa/index.html` só avisa que o endereço mudou.
- `caixa/modelo/painel.html`: painel do caixa — recados, tempo (Open-Meteo, Canasvieiras) com a regra da escala 5x2, dólar no caixa (dólar turismo de compra do dia, da AwesomeAPI, menos 10%, regra em `CAIXA.cambio`), fechamento de ontem por turno e operador e o que ficou a conferir. Lê os painéis ao vivo.
- `caixa/modelo/recibos.html`: emissão do recibo de diária de extra (R$ 80, 100, 120, 150, 180, 200 ou 250), cupom 80/58 mm. Cadastro de colaboradores e funções e o histórico ficam no navegador do aparelho do caixa (com cópia de segurança em arquivo). CPF nunca vai para o repositório, que é público.
- Freelas fixos (desde 15/12/2026): no Cadastro, marcar "Freela fixo" com diária e horário padrão. Aba "Semana (fixos)": semana seg–dom, paga na segunda em dinheiro, dias conferidos com o relatório do ponto (o mesmo sistema de ponto dos CLT); gera um recibo semanal (`tipo:'semanal'`, número `SIG-S001`, `data` = dia do pagamento, `dias` com cada dia). Nos painéis (`diarias.js`), recibos `-S` não entram nos alertas de jornada > 10 h nem de frequência.
- `caixa/modelo/faturas.html`: fatura em PDF para clientes, só no caixa do Costillas (`caixa/costillas-aea081/faturas/`), emitida com os dados e o logo do Garden Floripa, em reais (Pix) ou em dólar (SWIFT e IBAN, cadastrados só no aparelho), numeração a partir de 247/26. Clientes, contas (Pix) e faturas ficam no navegador do aparelho, com cópia de segurança em arquivo: nunca colocar dados de clientes no repositório, que é público. A conta padrão (Pix com QR code) já vem na página (`INICIAL`). O cliente padrão é marcado no cadastro e fica só no aparelho (`D.pad`). PDF e QR code usam `caixa/lib/`.
- Cartão "Recibos emitidos" no Painel do Caixa (`caixa/modelo/painel.html`): lê a planilha e mostra só os recibos da própria casa, de hoje e dos 7 dias anteriores, emitidos em qualquer aparelho.
- `caixa/casas.js`: razão social, CNPJ e endereço que saem no recibo das três empresas (Garden Floripa; Alves Comércio de Alimentos, do Costillas; Masseria Restaurante).
- `caixa/dados.js`: recados, regra do câmbio do caixa, operadores de Costillas e Masseria por turno e a conferência das diárias.
- `caixa/diarias.js`: bloco "Diárias de extras" (recibos × caixa, com alertas) no Garden completo, Garden simples, Costillas, Masseria e Geral.

A cada fechamento: copiar para `CAIXA.diarias.recibos` as linhas do texto "DIÁRIAS EXTRAS" enviado com a ficha (sem CPF), lançar em `CAIXA.diarias.caixa` as diárias que aparecem na ficha (despesas ou lateral), atualizar `CAIXA.diarias.fichas` com a data da última ficha de cada casa e, se a ficha trouxer o nome do operador de Costillas ou Masseria, lançar em `CAIXA.operadores`.

### Planilha dos recibos (automático)
`scripts/planilha_recibos.gs` é o Apps Script de uma planilha Google (aba "Recibos"). Com a URL do app da Web em `CAIXA.planilha.url`, cada recibo emitido (e cada cancelamento) vai para a planilha na hora, com CPF; se o aparelho estiver sem internet, vai quando voltar. Os painéis leem a planilha ao abrir (sem CPF) e juntam com `CAIXA.diarias.recibos`. A chave em `CAIXA.planilha.chave` tem de ser igual à `CHAVE` do script.
- Caixa: em 14/12 o Lori retirou o dinheiro guardado; fica **R$ 500 de fundo de caixa fixo**. A partir de 15/12, `caixaGuardado` recomeça só com o dinheiro dos dias seguintes.

### Reservas das ceias (Natal e Réveillon 2026)
`reservas/` é o sistema de reservas do Costilla's (Natal 24/12 e Réveillon 31/12) e do Garden (Réveillon 31/12). Grava na planilha Google "Reservas Ceias 2026" pelo Apps Script "API Reservas Ceias 2026" (URL em `API_URL` na página). Acesso por PIN: os PINs ficam só no script do Google, nunca neste repositório. Preços e eventos ficam na lista `EVENTOS` da página.
Informações das ceias para os caixas (valores, cardápio, regras): `caixa/ceias.js`. Atualize lá e rode `python3 scripts/gerar_caixa.py` (troca o `?v=` para os caixas pegarem a versão nova).

## Recibo semanal do extra (A4)
Desde 28/12/2026, no Garden, também sai na impressora térmica (80 ou 58 mm), com o mesmo conteúdo e os mesmos cálculos do A4 (`cupomSemanalTermico` em `caixa/a4semanal.js`): campo "Imprimir em" na aba "Semana (fixos)" e em `recibo-semanal/`. Nas outras casas, só A4 (`temTermica` em `caixa/modelo/recibos.html` e `fmtAtual` em `recibo-semanal/index.html`).

`recibo-semanal/` e a aba "Freelas fixos" dos recibos do caixa usam o mesmo desenho (`caixa/a4semanal.js`). `recibo-semanal/` — página da gestão (não vai para os caixas) para imprimir em A4: holerite semanal em cima (proventos discriminados: horas, DSR, férias 1/12, 1/3, 13º 1/12; líquido e valor por extenso) e folha de ponto dos 7 dias embaixo, com assinatura por dia. Puxa da planilha os recibos diários do extra na semana (mesma casa e nome) ou aceita os dias marcados à mão; opção de ponto em branco. Nome, CPF e função ficam só no navegador de quem emite.
- Taxa de serviço: a cada fechamento do Garden, lançar no dia `servico:{total, garcons:{nome:valor}}` com os valores do relatório do sistema (SGBr) que vem na foto. Aparece no painel completo (seção 8) e no Garden simples (do dia e acumulado do mês). É informativa: não muda o resultado nem a comissão de 5%.

## Regra do dinheiro (Garden, desde 20/12)
Venda em dinheiro do dia = dinheiro que sobra no caixa (linha DINHEIRO da ficha) + total de despesas pagas com o dinheiro do caixa (linha DESPESAS). O fundo de caixa (R$ 500) fica à parte. Conferido em todas as fichas de dezembro em 20/12: corrigidos 12/12 (R$ 50 → R$ 170), 13/12 (R$ 31 → R$ 187) e 16/12 (R$ 432 → R$ 617). Na ficha nova (a partir de 17/12), "Athospay/Caixa" e "Outra maquininha: Caixa" = Azulzinha; "Sicredi" = Stone; dinheiro vendido = contado + despesas + reposição do fundo.

## Indicadores do Garden (relatórios do sistema)
Com o "Relatório de produtos vendidos" e o "Relatório de taxas" do sistema do Garden (PDF), rode `python3 scripts/indicadores_garden.py RELATORIO.pdf [...]` (soma ao histórico em `scripts/dados/garden_relatorios.json`; mande os relatórios do dia ou do período). Ele gera `caixa/indicadores-garden.js` (top 5 bebidas e top 5 comidas sem buffet, ticket médio = venda do dia ÷ contas do dia — preencher CONTAS no script — e taxa de serviço por dia, acumulada e por garçom, com o fechamento da semana anterior de segunda a domingo e o campeão). Aparece completo no Painel do Caixa do Garden e resumido no Painel Geral. Depois rode `python3 scripts/gerar_caixa.py` e `python3 scripts/garantir_caixa.py`.

## Escala do Garden no Painel do Caixa
Retirada em 28/12/2026 a pedido do Robson: as imagens de `caixa/escala-garden/` foram apagadas e `bloco_escala()` em `scripts/gerar_caixa.py` não mostra nada. Não recolocar sem pedido.

## Glover Sicredi (a partir de 22/12/2026)
Taxas informadas pelo Robson: débito 0,89% D+1; crédito nacional 1,99% + 1,55% = 3,54% D+1; crédito internacional 1,99% D+2; PIX isento (D+0). Ficam em `geral/radar.js` (`TAXAS_FORMA` e `PRAZOS_FORMA`, por forma de pagamento). No Garden, lance a máquina como `maq:'Sicredi (Garden)'` com `taxa`/`prazo` por forma (débito 0.89/1, crédito 3.54/1, crédito internacional 1.99/2, PIX 0/0); ela entra na conta Sicredi do CNPJ do Garden no painel completo. As Glover são só do Garden (confirmado em 21/12); a 'Sicredi' do Costillas não usa essas taxas.

### Páginas das ceias para o cliente
- `ceias/`: só o Réveillon do Garden, com um link discreto para o Costilla's no rodapé.
- `ceias/costillas/`: Natal e Réveillon do Costilla's (https://gardenfloripa.github.io/fechamento/ceias/costillas/).

## Mapa de mesas do Réveillon do Garden (`ceias/`)
O mapa aparece na página das ceias (https://gardenfloripa.github.io/fechamento/ceias/#mapa). O público só vê. Tudo o que muda fica em um arquivo: `ceias/mesas.json`.

### Pelo Claude
Escreva o que mudou, por exemplo: "reserve as mesas 105 e 106", "libere a 112" ou "bloqueie a 130". O Claude altera só essas mesas, atualiza a data e a hora, publica e confirma. Se a mesa já estiver reservada ou não existir, ele avisa antes de mexer.

### Sozinho, no site do GitHub
1. Entre no GitHub com a conta que tem permissão neste repositório.
2. Abra a pasta `ceias` e o arquivo `mesas.json`.
3. Clique no lápis (Edit this file).
4. Ache a linha da mesa e troque só a palavra do `status`. Use uma destas três, em minúsculas e entre aspas: `"livre"`, `"reservada"` ou `"bloqueada"`.
5. No alto do arquivo, troque a data e a hora em `atualizado`, por exemplo `"23/12/2026 14:30"`.
6. Clique em **Commit changes** e confirme na branch `main`.
7. Espere cerca de 1 a 2 minutos e abra a página para conferir.

Não apague vírgulas, aspas nem chaves. Se o mapa sumir e aparecer "Não foi possível carregar o mapa agora", o arquivo ficou com algum sinal errado: abra o histórico (History) e copie a versão anterior.

Se quiser mostrar quem reservou, acrescente só o primeiro nome depois do status: `"status": "reservada", "nome": "Karine"`. Ao liberar a mesa, apague também o nome.

Nunca escreva sobrenome, telefone, valor, sinal ou observação de cliente nesse arquivo nem na mensagem do commit: o repositório é público. Esses dados ficam só no sistema de reservas.

## Ticket médio no Painel do Caixa do Garden
`scripts/gerar_garden.js` gera `caixa/ticket-garden.js` a cada fechamento (ticket do dia = cartão/PIX ÷ nº de pagamentos, só recebimentos com `trans`). O Painel do Caixa do Garden mostra o gráfico de evolução do mês, o último dia e a média do mês. Depois rode `python3 scripts/gerar_caixa.py`.

### Tendências dos produtos do Garden (28/12/2026)
- `scripts/indicadores_garden.py` guarda em `historico` (em `scripts/dados/garden_relatorios.json`) cada relatório de produtos do mês (01 a 31) e compara os últimos dias (desde a foto que deixa pelo menos 4 dias para trás) com o resto do mês, pela participação no total de itens (desconta o movimento da casa).
- Classes: 🚀 vendendo muito (≥ 8 un. e 1,5× a participação), 📉 caindo (≤ metade, vendia ≥ 1/dia), ⛔ parou (≥ 4 antes, 0 agora), 🆕 começou, 🎲 de vez em quando (≤ 6 no mês). Mostradas no Painel do Caixa do Garden e no bloco de indicadores do Painel Geral.
- Quanto mais vezes o relatório de produtos do mês for enviado (ideal: todo dia), mais fina fica a tendência.

### Ficha × sistema (definido pelo Robson em 28/12/2026)
- A ficha de fechamento (foto) e os comprovantes das máquinas são o valor real. O caixa do sistema (Comanda 10 / relatórios do Garden Noah) serve só para comparar: diferenças viram pendência de lançamento no sistema, nunca correção da venda.
