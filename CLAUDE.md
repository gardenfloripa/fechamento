# Regras deste repositório (painéis NOAH | Método GPS)

Antes de CADA commit que mexa em qualquer painel (`index.html`, `garden/`, `costillas/`, `masseria/`, `geral/`), rode:

    python3 scripts/garantir_caixa.py

Ele recoloca, se tiver sumido, o bloco "Diárias de extras" (`<section id="diarias">` + o carregador de `caixa/dados.js` e `caixa/diarias.js`, sempre com `?v=` para não pegar versão antiga) e o link "Caixa e recibos" de cada casa. Ao reescrever um painel, mantenha esses trechos.

- Nunca colocar CPF, telefone ou salário em `caixa/dados.js` nem em nenhum arquivo do repositório (ele é público).
- As páginas dos caixas (`caixa/<casa>-<código>/`) são geradas por `python3 scripts/gerar_caixa.py` a partir de `caixa/modelo/`. Cada caixa só recebe o link da sua casa.
- Recibos separados por casa (28/12/2026, pedido do Robson: "Garden é Garden, Masseria é Masseria, Costillas é Costillas"): cadastro, recibos, numeração e cópia de segurança ficam em chaves próprias no aparelho (`caixa/gaveta.js`, `rd_*__<casa>`; em `recibo-semanal/`, `rs_*__<casa>`). Nunca voltar a usar chave comum às três.
- Voucher de café do Garden (30/12/2026, pedido do Robson): `caixa/modelo/voucher-cafe.html` → `caixa/garden-…/voucher-cafe/`, só no Garden, para grupos de agência. Agência, guia, valores e histórico a receber ficam só no aparelho (chave `vc_hist__garden`), nunca no repositório. É "A receber": não entra na receita até ser pago.
- Diárias pagas no caixa até `CAIXA.diarias.manualAte` tiveram recibo manual em papel (conferido pelo Robson): contam como conferidas, sem alerta de "sem recibo". Depois dessa data, o recibo deve vir do sistema.
- Os recibos chegam sozinhos pela planilha Google (`CAIXA.planilha.url`). A cada fechamento, lance em `CAIXA.diarias.caixa` as diárias pagas que aparecem na ficha e atualize `CAIXA.diarias.fichas`.
- Antes de enviar, faça `git pull --rebase` (outras sessões também publicam aqui).

- Todos os painéis (Geral, Garden completo, Garden simples, Costillas, Masseria e os Painéis do Caixa) têm o link "🎓 Treinamento Comanda 10" (playlist oficial no YouTube); `garantir_caixa.py` recoloca se sumir.

- Painel Geral tem, no topo, atalhos para o Lori: Gestão do Comanda 10 (gestao.comanda10.com.br), Ponto Oppi (ponto.oppitech.com.br) e Treinamento Comanda 10, em blocos com ícone (`geral/img/c10-icone.png`, `geral/img/oppi-icone.png`; treinamento com ícone de play). No celular, os 3 blocos ficam lado a lado com o ícone em cima.
- Ticket médio do Garden (bloco "Garden · indicadores do sistema"): valor em cartão/PIX ÷ nº de pagamentos (campo `trans` de cada recebimento), no mês e nos últimos 7 dias × 7 anteriores, mais o buffet por pessoa de `caixa/indicadores-garden.js`.

Mais detalhes no README.md.

## Regra do dinheiro (todas as casas, auditada em 20/12)
- **Espécie (receita bruta em dinheiro) = dinheiro que sobrou no caixa (linha DINHEIRO da ficha) + despesas pagas com o dinheiro do caixa (linha DESPESAS: extras, compras, papelaria etc.)**. Some também o reforço de troco ou o dólar convertido quando a ficha os soma. Fundo de caixa e suprimentos ficam fora.
- Nunca use a "venda do dia" escrita na ficha quando ela subtraiu as despesas (ex.: "9.528,80 − 510,00 = 9.018,80", padrão das fichas do jantar da Masseria) nem quando somou só os cartões: recalcule pela regra acima.
- As despesas continuam lançadas como despesas (no Garden, `pago:'Dinheiro'`; em Costillas e Masseria, nas anotações e em `CAIXA.diarias.caixa`): a regra só recompõe a receita, sem duplicar.
- Ficha nova com "Estorno / reposição fundo" negativo: a parte das despesas paga pelo fundo de caixa não é receita (espécie = D + E + F). No Costillas, anote em `grupos` "Fundo de caixa cobriu R$ X…"; o auditor desconta esse valor das diárias.
- `garantir_caixa.py` roda `scripts/auditar_dinheiro.py` no fim e para com erro se a espécie de algum turno de Costillas ou Masseria for menor que as diárias pagas no caixa; no Garden, avisa quando a venda em dinheiro é menor que as despesas pagas (conferir se o fundo cobriu).

## Relatório do dia para o Lori (APAGADO em 22/12/2026 a pedido do Robson)
- A página `relatorio/` e o link nos cartões do Painel Geral foram excluídos. Não recriar nem salvar textos de relatório no repositório.

## Resumo do Lori (`geral/?resumo`, criado em 27/12/2026 a pedido do Robson)
- Uma tela só, para TDAH: último dia fechado (grupo e casas com ▲▼ vs mesmo dia da semana anterior), até 3 itens de "Decidir / olhar hoje" (ou "Nada fora do normal"), cai na conta + espécie, a receber, mês e projeção, ranking da semana e botão para o painel completo.
- Código em `geral/resumo.js`; os números vêm de `window.__RES`, montado no fim do bloco "Em 10 segundos" de `geral/index.html` com os mesmos cálculos do painel. Nada de texto salvo. Atalho "⚡ Resumo · 1 minuto" é o primeiro bloco do topo do Painel Geral. Fichas faltando do próprio dia (ainda aberto) não entram no resumo.

## Radar do dia (EXCLUÍDO do Painel Geral em 22/12/2026 a pedido do Robson)
- Não há mais link nem tela do radar no Painel Geral; `geral/radar.js` continua só por causa dos prazos e taxas das adquirentes usados no "Entra na conta". O texto abaixo fica como histórico.
- Tela própria em `geral/?radar` (link "Radar do dia" no topo do Painel Geral; o dashboard normal não mostra o radar), código em `geral/radar-ui.js`, montado com o último dia com os 5 caixas: dinheiro na conta hoje por casa e adquirente (prazos e taxas em `geral/radar.js`), espécie de ontem, pagamentos, cobranças automáticas, tempo, casas e link do Dashboard Geral.
- O texto se divide sozinho em mensagens de até ~480 caracteres (sem "Ler mais" no WhatsApp), sem partir seção; só a primeira tem o cabeçalho. Ordem: hoje, tempo, pagamentos, cobrar, informações, resolvidos, conta por adquirente e espécie, casas e link. Pagamentos, lembretes, informações e resolvidos ficam em `geral/radar.js`: atualize quando o Robson avisar ("paguei X", "entra o boleto Y dia 20"). Máximo 3 itens em "HOJE".

## Tempo (Painel Geral e radar)
- `geral/tempo.js`: sempre pela data real (fuso de São Paulo), previsão ao vivo do Open-Meteo para Canasvieiras (hoje + 3 dias, chuva no almoço 11–15h e no jantar 18–23h) e link do Windfinder. Se o Open-Meteo falhar, usa a previsão salva no último fechamento do Garden, só de hoje em diante. Alertas do Inmet/Defesa Civil vêm do fechamento do Garden (campo `alertas` com `dia`) e somem depois do dia em que valem.

## Painel Geral gerencial (dez/2026)
- Ordem: ⚡ Em 10 segundos (ontem × mesmo dia da semana passada, mês e projeção, semana × semana passada por casa, até 4 itens de "olhar hoje") → Destaques do mês (faixa) → Mês vigente (pizzas por casa, forma de pagamento e adquirente; totalização por forma; a receber por origem) → cartões das casas (com extras pagos no caixa × venda) → evolução do faturamento (linhas por casa + grupo) → dia da semana × casa (mapa de calor) → Semanas (segunda a domingo, a atual aberta) → diárias. Sem barra de participação no topo e sem "Pontos de atenção" (excluídos em 22/12: repetiam a pizza e o Olhar hoje). Destaques só com o que não aparece no Em 10 segundos (maior venda, maior turno, ticket de Costillas/Masseria, espécie; ticket do Garden excluído em 22/12; melhor dia da semana excluído em 27/12; desde 26/12 também "🧾 2% da taxa de serviço · Garden" = 2% da base com taxa de `caixa/indicadores-garden.js`, acumulado até o último dia completo do relatório, visível no Só o essencial). Abaixo do gráfico de evolução, linha "Tempo × venda": média do grupo em dias com chuva × sem chuva, separando segunda a sexta e fim de semana (só dias completos; tempo do fechamento do Garden). Sem bloco de tempo no dashboard (o tempo fica só no radar).
- Visual (22/12): menu fixo de seções no Painel completo (some no Só o essencial); "Garden · indicadores do sistema" logo depois dos cartões das casas e fora do Só o essencial; centro das pizzas = maior fatia (% e nome), total no título; legendas arredondadas ("R$ 336,6 mil", exato ao tocar); números tabulares; destaques com ícone e mesmo peso; quadros vazios das semanas escondidos e 0% em cinza; no celular, pizzas pequenas com legenda ao lado (exceto as com mais de 6 fatias).
- Forma de pagamento: Garden pelos recebimentos do dia; Costillas e Masseria pela nota "Máquinas: crédito R$ … · PIX R$ … · débito R$ … · voucher-refeição R$ …" do painel de cada casa — mantenha essa nota nesse formato. A receber por origem sai das linhas "A receber: Origem N = R$ v" da tabela Por turno.
- Lori tem TDAH forte: o topo responde em segundos (números grandes, setas ▲▼ verde/vermelho, no máximo 4 alertas); tabelas longas ficam recolhidas. Campo LORI fica fora de pizzas, tabelas e cartões. Adquirentes por operação (não por CNPJ) até o Robson confirmar o CNPJ de cada máquina.
- Abre em "⚡ Só o essencial" (Em 10 segundos + Destaques + as 3 pizzas do mês; o resto aparece com "Painel completo", escolha lembrada no aparelho; `?completo` abre tudo). O Em 10 segundos traz: ontem com melhor/pior turno, ranking da semana, mês e projeção, dinheiro que entra na conta no dia seguinte ao último fechamento (prazos/taxas de `geral/radar.js`) e Olhar hoje (fechamentos atrasados, quedas de 20%+ vs média do dia da semana, vouchers sem origem, diárias sem recibo, extras ≥ 8% da venda). Vouchers por idade (até 7, 8–15, 15+ dias) contada até hoje.

- Caixa × sistema (27/12; três colunas desde 29/12, pedido do Robson: "Kellen, papel e Comanda 10"): quadro `#espelho` no painel da Masseria com Papel (ficha: máquinas + espécie), Comanda 10 (relatório do sistema, dicionário `C10`) e Kellen (contagem da equipe, dicionário `CONT` com o nome de quem contou) em `scripts/masseria/dados_masseria.py`; cada linha tem `data-d`, `data-t`, `data-papel`, `data-c10`, `data-cont`, `data-quem`, `data-dif` (papel − Comanda 10, ou − contagem sem ele), que o Painel Geral e o Painel do Caixa leem e cartão "🔎 Caixa × sistema" no Painel do Caixa de cada casa (lê o `#espelho` do painel da casa; some se não houver). No Painel Geral, Destaques do mês tem "🔎 Caixa × sistema · <casa>" (soma das diferenças do mês e o último turno), lido do mesmo `#espelho`. O placeholder `<!--ESPELHO-->` fica em `caixa/modelo/painel.html`.
- Ticket médio de Costillas/Masseria: só nos turnos em que a ficha traz o número de pessoas. Escreva na anotação do turno "Ticket médio provisório: R$ X por pessoa (… ÷ N pessoas …)" (Masseria: `PESSOAS` em `scripts/masseria/dados_masseria.py`); o Painel Geral lê essa frase e mostra o último em Destaques do mês.

## Um painel por mês no Costillas (02/01/2027)
- `scripts/gerar_costillas.py` continua com todos os turnos em `T`, mas `costillas/index.html` mostra só o mês mais recente; cada mês anterior vai para `costillas/AAAA-MM/index.html` (gerado no mesmo comando, com links entre os meses). Rode sempre o script sem `MES`.
- Masseria igual (02/01/2027): `scripts/gerar_masseria.py` gera `masseria/index.html` com o mês mais recente e `masseria/AAAA-MM/index.html` para os anteriores (filtro `MES` em `scripts/masseria/dados_masseria.py`; o acerto `PAGE_SPLIT` só vale para 2026-12). Rode sempre sem `MES`.
- Garden simples igual (02/01/2027): `scripts/gerar_garden.js` escreve `garden/index.html` com o mês mais recente e `garden/AAAA-MM/index.html` para os anteriores (desde 2026-12); o Garden completo (`index.html`) continua com todos os dias e já separa por mês.
- O Painel Geral lê também os meses arquivados (links `AAAA-MM/` do painel da casa) só para as comparações, e mostra o mês mais recente em que TODAS as casas já têm fechamento: continua em dezembro até Garden e Masseria lançarem janeiro.

## Auditoria do dinheiro (20/12/2026)
- Relatório fechamento por fechamento: `auditoria/`. O painel do Costillas é gerado por `scripts/gerar_costillas.py` (espécie = dinheiro + despesas + troco/dólar como a ficha somou; para com erro se não bater com a ficha); depois rode `python3 scripts/garantir_caixa.py`.

## Receita = só o que entrou (definido pelo Robson em 20/12/2026 — vale para TODOS os painéis)
- Faturamento/receita/total de cada turno, dia, semana e mês = **máquinas + espécie**. A receber (vouchers e grupos) e o campo LORI NÃO entram na receita: ficam só como "A receber", à parte, até o dinheiro entrar. Nada de "venda + a receber" em totais, pizzas de receita, rankings ou relatórios.
- Geradores: `scripts/gerar_costillas.py` e `scripts/masseria/dados_masseria.py` já fazem `total = venda` (a conferência com a ficha continua usando o total escrito na ficha, que soma o a receber).

## Amaze: R$ 40 voucher, R$ 35 staff (definido pelo Robson em 21/12/2026; substitui os R$ 45 de 20/12)
- Voucher Amaze (vouchers e alunos com voucher) vale **R$ 40** e **staff Amaze vale R$ 35** no a receber, em todas as casas, desde 01/12. Os demais vouchers seguem a R$ 55 (regra abaixo).
- Masseria: `AMAZE=40` e `AMAZE_STAFF=35` em `scripts/masseria/dados_masseria.py` (staff vira a origem "Amaze staff"). Costillas: `AMAZE=40` e `AMAZE_STAFF=35` em `scripts/gerar_costillas.py`; o 2º número da tupla `amaze` (ex.: "120 + 28" na ficha) é **staff** (confirmado pelo Robson em 24/12) e vira a origem "Amaze staff" a R$ 35.
- Masseria: "Food Voucher" é o mesmo Voucher Futsal (confirmado em 24/12): lance sempre como `Voucher Futsal`.

## Voucher a R$ 55 (definido pelo Robson em 20/12/2026 — vale para TODAS as empresas)
- R$ 55 é o valor padrão de cada voucher no mês de dezembro inteiro (desde 01/12) e em todo o verão 2026–27, em Garden, Costillas e Masseria: Voucher Costillas, Nice Trip, Voucher Futsal (futebol e futsal são o mesmo voucher: use sempre o nome "Voucher Futsal"), voucher sem origem (no Painel Geral fica dentro de "Demais", sem alerta) e Amaze (vouchers e staff; alunos pagantes pagam na hora). Entram em "A receber". Grupos com preço por pessoa (Funtour, Via Brasil, CDGA, Vipmar, Los Amigos etc.) seguem o valor da ficha.
- Costillas: já aplicado em `scripts/gerar_costillas.py` (constante VOUCHER), de 01 a 19/12.
- Masseria: aplicado em 20/12 (todos os vouchers a R$ 55 desde 01/12; Amaze do almoço e staff valorados). Os "alunos" Amaze do jantar também são voucher (confirmado pelo Robson em 20/12): todos os 1.540 Amaze de 01 a 17/12 valorados a R$ 55. Gerador: `scripts/masseria/dados_masseria.py` (um T(...) por turno) + `python3 scripts/gerar_masseria.py`; depois `python3 scripts/garantir_caixa.py`.
- Masseria tem turno "Tarde" (16h às 19h) desde 21/12: lance como `T(...,'Tarde',...)`; o gerador ordena Almoço → Tarde → Jantar.
- Garden: não tem vouchers lançados em dezembro; aplicar R$ 55 se aparecerem.

## Pesquisa pós-Réveillon do Garden (`ceias/index.html`, 01/01/2027, pedido do Robson)
- A página `ceias/` virou a pesquisa de opinião dos clientes do Réveillon (pedido de desculpas, nota 0–10, carinhas por item, o que pesou, o que mudar, se voltaria, contato opcional) e, ao enviar, mostra um código de cortesia `GARDEN-XXXXX` (1 drink da casa por mesa, válido por 7 dias; não há sobremesa no cardápio). A landing antiga do Réveillon ficou em `ceias/reveillon.html`.
- As respostas vão para a planilha do Robson pelo Apps Script (constante `API_URL` no fim da página); com `API_URL` vazio, a avaliação é enviada pelo WhatsApp do Garden. Nunca salvar respostas, nomes ou telefones no repositório.

## Mapa de mesas do Réveillon do Garden (`ceias/mesas.json`)
- A seção `#mapa` de `ceias/index.html` só lê `ceias/mesas.json`. Cada mesa tem somente: `numero`, `area`, `lugares`, `x`, `y` e `status` (`livre`, `reservada`, `bloqueada` ou `passantes`), mais `nome` opcional nas reservadas: só o primeiro nome (autorizado pelo Robson em 22/12/2026). Ao liberar, apague o `nome`. No alto fica `atualizado` ("DD/MM/AAAA HH:MM", horário de São Paulo).
- Quando o Robson pedir para reservar, liberar ou bloquear mesas: faça `git pull --rebase`, confira o status atual, altere só as mesas pedidas, atualize `atualizado`, valide o JSON, envie para a `main`, confira no site e diga o que mudou (mesa, antes e depois).
- Layout de 28/12/2026 (a pedido do Robson): mesas 120, 121, 128 e 129 excluídas; onde ficavam 128 e 129 é o Buffet (desenhado no SVG); 125, 126 e 127 têm `status` `passantes` (sem reserva, por ordem de chegada no dia); compartilhadas passaram para 117 e 118 (6 lugares).
- Mesa 99 (deck, 3 lugares, abaixo da 100) criada e mesa 120 de volta ao salão em 30/12/2026. Mesas 117 e 118 juntadas em 30/12/2026: uma só entrada com `numero` 117, `rotulo` "117+118" (texto mostrado no lugar do número), `lugares` 12 e `h` (altura da mesa no desenho, mesa comprida em pé com cadeiras dos lados).
- Também em 30/12/2026: 123 e 124 juntadas (`rotulo` "123+124", 8 lugares, `h` 150) perto do vidro; 125 e 126 à venda (`livre`); 127, 128 e 129 (coluna da entrada; a planta foi esticada para 860 de altura) com `status` `passantes`. Mesas com `h` são desenhadas mais estreitas (60) com cadeiras dos lados e o rótulo em duas linhas.
- Ainda em 30/12/2026: Buffet trocado de lugar com 126–129 (Buffet na coluna da esquerda, abaixo da 125; 126–129 na faixa entre a Entrada e o Bar, x 196).
- Reorganização de 30/12/2026 13h (pedido do Robson): compartilhada 117+118 virou a mesa 130; 121 de volta entre 122 e 120; 101+112 (Anderson) e 106+107 (Adriana) juntas em pé (`h` 173); 108 a 111 (Simonei) juntas deitadas com `w` 385 (largura no desenho, cadeiras em cima e embaixo); 104 Cátia, 105 Ricardo; 127, 128 e 129 excluídas (não há mais mesas `passantes`).
- 31/12/2026 13h (pedido do Robson): mesas 117 (Nelson Jr.) e 118 criadas no salão (salão reespaçado, x 197–597); vendas antecipadas ENCERRADAS na página do Garden: formulário e botões de reserva escondidos, aviso "Reservas antecipadas encerradas" conta as mesas `passantes` (118, 119, 120, 126 = por ordem de chegada, pagamento no caixa).
- Mesas compartilhadas (hoje a 130; antes 117 e 118, e 125–127): têm também `compartilhada: true`, `ocupados` (lugares já vendidos) e `nomes` (lista de primeiros nomes), com `status` `livre` enquanto `ocupados` < `lugares`. Ao reservar lugar, some as pessoas em `ocupados` e acrescente o primeiro nome em `nomes`; ao lotar, a página mostra como reservada. Grupos de 1 a 3 pessoas, R$ 250 a partir de 11 anos, R$ 100 de 6 a 10 e cortesia até 5 (valores só na página, nunca no JSON). Avise se o pedido passar dos lugares livres.
- Se alguma mesa pedida não existir ou já estiver reservada (ou bloqueada, se o pedido for reservar), avise antes de alterar qualquer mesa.
- Nunca colocar no repositório, na página ou na mensagem do commit: sobrenome, telefone, valores, sinal ou observações de clientes. O repositório é público.
- A página é só de visualização: não criar botão de editar, senha no código nem token do GitHub. Só quem tem permissão de escrita no repositório muda o mapa.
- Mudanças no desenho ou no código da página: branch separada, prévia e publicação só depois do "pode publicar" do Robson. A troca de status pedida por ele já é a autorização para publicar.
