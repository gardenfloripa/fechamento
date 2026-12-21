// Dados do Painel do Caixa e da conferência das diárias. Atualizado a cada fechamento.
// Este arquivo é público: nunca colocar CPF, telefone ou salário aqui.
window.CAIXA = {
  atualizado: '2026-12-20T17:50',

  // Recados da gerência para o caixa. casa: 'todos' | 'garden' | 'costillas' | 'masseria'; ate = último dia em que aparece.
  // Opcional: link (https) + linkTxt para um botão no fim do recado.
  recados: [
    {casa:'todos', t:'A partir de segunda-feira, 21/12, é imprescindível emitir o recibo de toda diária de extra aqui no sistema, no modelo novo — não vale mais recibo manual em papel.', ate:'2026-12-31', destaque:true},
    {casa:'todos', t:'No fechamento, lance as diárias pagas no relatório de caixa (à mão, como sempre), com nome, valor e função.', ate:'2026-12-31'},
    {casa:'costillas', t:'O Costillas vai começar a usar o PDV Comanda 10, que precisa estar ativo antes do Natal. Assista aos vídeos de treinamento:', link:'https://www.youtube.com/playlist?list=PLbE_5tBxDsA5HiTVnGiISIR9qA2pAcp8x', linkTxt:'Treinamento Comanda 10', ate:'2026-12-24', destaque:true},
    {casa:'masseria', t:'A Masseria vai começar a usar o PDV Comanda 10, que precisa estar ativo antes do Natal. Assista aos vídeos de treinamento:', link:'https://www.youtube.com/playlist?list=PLbE_5tBxDsA5HiTVnGiISIR9qA2pAcp8x', linkTxt:'Treinamento Comanda 10', ate:'2026-12-24', destaque:true},
    {casa:'todos', t:'A partir de amanhã (21/12), os freelas fixos passam a ser pagos por semana (um recibo só, aba "Semana (fixos)"). Marque certinho o horário de entrada e saída de cada um para lançar no recibo. Primeiro pagamento: segunda-feira, 28/12.', ate:'2027-01-10', destaque:true}
  ],

  // Câmbio para receber em dólar no caixa: dólar turismo do dia (compra) menos o desconto, arredondado para baixo.
  // fixo: um valor em reais que substitui a regra (null = usa a regra).
  cambio: {base:'turismo', desconto:10, fixo:null},

  // Planilha Google que recebe cada recibo na hora (Apps Script em scripts/planilha_recibos.gs).
  // url vazia = recibos só no aparelho do caixa, conferidos pelo texto enviado com a ficha.
  planilha: {url: 'https://script.google.com/macros/s/AKfycbzX6fuTOEAfZUWXC1XNvau1s2VV-L5QjC11bmC84qJQlrWr7w2yndQZX2-_0AU_G9QXgw/exec', chave: 'gfc-recibos-2026'},

  // Operador de cada turno de Costillas e Masseria (o Garden já traz o operador no painel). Chave: 'AAAA-MM-DD|Turno'.
  operadores: {costillas:{'2026-12-14|Almoço':'João Victor','2026-12-14|Jantar':'João Victor','2026-12-15|Almoço':'João Victor','2026-12-15|Jantar':'João Victor','2026-12-16|Almoço':'Daniel','2026-12-16|Jantar':'Genésio','2026-12-17|Almoço':'João Victor','2026-12-17|Jantar':'João Victor','2026-12-18|Almoço':'João Victor','2026-12-18|Jantar':'João Victor','2026-12-19|Almoço':'João Victor','2026-12-19|Jantar':'João Victor','2026-12-20|Almoço':'João Victor'}, masseria:{'2026-12-14|Almoço':'Marta','2026-12-14|Jantar':'Amparo','2026-12-15|Almoço':'Marta','2026-12-15|Jantar':'Amparo','2026-12-16|Almoço':'Marta','2026-12-16|Jantar':'Kellen','2026-12-17|Almoço':'Marta','2026-12-17|Jantar':'Kellen','2026-12-18|Almoço':'Marta','2026-12-18|Jantar':'Kellen','2026-12-19|Almoço':'Marta','2026-12-19|Jantar':'Kellen','2026-12-20|Almoço':'Amparo','2026-12-20|Jantar':'Kellen'}},

  // Conferência das diárias × caixa (a partir de 'inicio').
  diarias: {
    inicio: '2026-12-14',
    manualAte: '2026-12-20', // diárias pagas no caixa até esta data tiveram recibo manual (em papel), conferido pelo Robson em 20/12
    // Último dia com ficha de caixa lançada em cada painel: diárias até essa data já podem ser conferidas.
    fichas: {garden:'2026-12-20', costillas:'2026-12-20', masseria:'2026-12-20'},
    // Recibos emitidos, copiados do texto "DIÁRIAS EXTRAS" enviado com o fechamento (sem CPF).
    // {n:'GAR-0001', casa:'garden', data:'2026-12-15', nome:'', funcao:'', ini:'09:00', fim:'18:00', horas:8, valor:120, pag:'Dinheiro'}
    recibos: [],
    // Diárias que aparecem na ficha do caixa (despesas ou anotações da lateral).
    // {casa:'garden', data:'2026-12-15', nome:'', valor:120, pag:'Dinheiro', o:'anotação da ficha'}
    caixa: [
      {casa:'garden', data:'2026-12-20', nome:'', valor:120, pag:'Dinheiro', o:'Teste de bartender (ficha)'},
      {casa:'masseria', data:'2026-12-14', nome:'Maximiliano', valor:150, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-14', nome:'Lucas', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-14', nome:'Margarida', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-14', nome:'Amparo', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-14', nome:'Maximiliano', valor:100, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-14', nome:'Daniel', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-14', nome:'Miriam', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-14', nome:'Meiri', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-14', nome:'George', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-14', nome:'Pedro', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-14', nome:'Alexandre', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-14', nome:'Ryan', valor:150, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-14', nome:'Nakia', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-14', nome:'Rafael', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-14', nome:'Gabriel', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-14', nome:'Ricardo', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-14', nome:'Amanda', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-14', nome:'Nakia', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-14', nome:'Cláudio', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-14', nome:'Cubano', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-14', nome:'Tomás', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-15', nome:'Pedro', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-15', nome:'Rafael', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-15', nome:'Gabriel', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-15', nome:'Ryan', valor:150, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-15', nome:'Felipe', valor:240, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-15', nome:'Isaías', valor:240, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-15', nome:'Milagros', valor:240, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-15', nome:'Cláudio', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-15', nome:'Alexandre', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-15', nome:'Ryan', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-15', nome:'Nakia', valor:240, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-15', nome:'Margarida', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-15', nome:'Max', valor:100, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-15', nome:'Miriam', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-15', nome:'Daniel', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-15', nome:'Maximiliano', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-15', nome:'Meiri', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-16', nome:'Jorge', valor:150, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-16', nome:'Lucas', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-16', nome:'Meire', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-16', nome:'Miriam', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-16', nome:'Daniel', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-16', nome:'Milagros', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-16', nome:'Rafael', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-16', nome:'Ryan', valor:150, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-16', nome:'Felipe', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-16', nome:'Pedro', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-16', nome:'Alexandre', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-16', nome:'Isaías', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-16', nome:'Breno', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-16', nome:'Anderson', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-16', nome:'Kailla', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-16', nome:'Nakia', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-17', nome:'Nakia', valor:240, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-17', nome:'Jefferson', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-17', nome:'Pedro', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-17', nome:'Rafael', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-17', nome:'Aline', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-17', nome:'Cláudio', valor:240, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-17', nome:'Isaías', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-17', nome:'Jennifer', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-17', nome:'Franco', valor:100, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-17', nome:'Genésio', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-18', nome:'Pedro Barragan', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-18', nome:'Gabriel Romani', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-18', nome:'Nakia', valor:100, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-18', nome:'Luz Romagnoli', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-18', nome:'Luz Romagnoli', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-18', nome:'Ryan Santos', valor:200, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-18', nome:'Cláudio Andrade', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-18', nome:'Samuel Souza', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-18', nome:'Franco', valor:100, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Rafael', valor:240, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Gabriel', valor:240, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Tomás', valor:450, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Ryan', valor:150, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Nakia', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Ruan', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Anderson', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Nakia', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Agustín', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Cláudio', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Luis', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Franco', valor:100, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Luz Romagnoli', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-19', nome:'Tomás', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-17', nome:'Lucas', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-17', nome:'Max', valor:100, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-17', nome:'Max', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-17', nome:'Meire', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-17', nome:'Felipe', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-17', nome:'Margarida', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-20', nome:'Max', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha) · provavelmente a diária de 19/12'},
      {casa:'masseria', data:'2026-12-18', nome:'Lucas Riquelme', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-18', nome:'Margarida Alves', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-18', nome:'Miriam', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-18', nome:'Max', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-18', nome:'Bandeja', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-18', nome:'Daniel', valor:240, pag:'Dinheiro', o:'Extra · jantar (ficha) · inclui a diária de 17/12'},
      {casa:'masseria', data:'2026-12-18', nome:'Felipe', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-19', nome:'Lucas', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-19', nome:'Margarida', valor:80, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'masseria', data:'2026-12-19', nome:'Daniel', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-19', nome:'Ricardo', valor:150, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-19', nome:'Felipe', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'masseria', data:'2026-12-19', nome:'Maurício', valor:120, pag:'Dinheiro', o:'Extra · jantar (ficha)'},
      {casa:'costillas', data:'2026-12-20', nome:'Rafael', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-20', nome:'Gabriel', valor:100, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-20', nome:'Nakia', valor:120, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-20', nome:'Randy', valor:100, pag:'Dinheiro', o:'Extra · almoço (ficha)'},
      {casa:'costillas', data:'2026-12-20', nome:'Ryan', valor:150, pag:'Dinheiro', o:'Extra · almoço (ficha)'}
    ]
  }
};
