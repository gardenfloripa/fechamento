// Informações das ceias de Réveillon (o Natal do Costilla's já passou) para o Painel do Caixa (Costilla's e Garden).
// Atualize aqui quando houver novidade; cada caixa só vê os eventos da sua casa.
// Valores e regras para o operador ter em mãos. As reservas são lançadas no sistema (cartão "Reservas das ceias").
window.CEIAS = {
  atualizado: '26/12/2026',
  costillas: [
    {nome: 'Ceia de Réveillon', quando: 'Quinta, 31/12 · 19h30 às 23h',
     valores: ['A partir de 11 anos: R$ 200', 'De 5 a 10 anos: R$ 100', 'Até 4 anos: cortesia', 'Bebidas à parte'],
     cardapio: [
       ['Cardápio', 'Salmão assado, Pernil à pururuca, Caldeirada de frutos do mar, Cascata de camarão com casca, Filé ao molho madeira, Risoto de bacalhau, Batatas rústicas, Lentilha'],
       ['Sobremesas', 'Fondue de chocolate, Salada de frutas, Pudim com doce de leite, Mousse de maracujá']],
     obs: []}
  ],
  garden: [
    {nome: 'Réveillon pé na areia', quando: 'Quinta, 31/12 · 19h30 às 23h · Praia de Canasvieiras',
     valores: ['Mesa para 4 pessoas: R$ 1.200 (1 espumante incluído)', 'Avulso a partir de 11 anos: R$ 300', 'Avulso de 6 a 10 anos: R$ 100', 'Até 5 anos: cortesia', 'Demais bebidas à parte'],
     cardapio: [
       ['Cardápio', 'Salmão assado, Pernil à pururuca, Caldeirada de frutos do mar, Cascata de camarão com casca, Filé ao molho madeira, Risoto de bacalhau, Batatas rústicas, Lentilha'],
       ['Sobremesas', 'Fondue de chocolate, Salada de frutas, Pudim com doce de leite, Mousse de maracujá'],
       ['Exclusivo do Garden', 'Mesa de frutas']],
     obs: []}
  ],
  // Vale para todas as ceias
  regras: ['Reservas antecipadas pelo WhatsApp (48) 98463-6247', 'Confirmação com sinal de 50% via Pix; o restante é pago no dia', 'Lugares limitados', 'Toda reserva, sinal e observação (criança, cadeirante, aniversário) vai para o sistema de reservas']
};
