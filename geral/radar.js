/* ===== RADAR DO LORI · dados mantidos à mão =====
   PRAZOS: em quantos dias cada adquirente deposita na conta (0 = no mesmo dia, 1 = D+1).
   TAXAS: % descontado por adquirente (deixe 0 até ter a taxa; o radar mostra o valor bruto).
   TAXAS_FORMA / PRAZOS_FORMA: taxa e prazo por forma de pagamento, quando a máquina cobra diferente (valem para os itens que trazem a forma, como os do Garden).
   Glover Sicredi (a partir de 22/12/2026, informado pelo Robson em 21/12): débito 0,89% D+1; crédito nacional 1,99% + 1,55% = 3,54% D+1;
   crédito internacional 1,99% D+2; PIX isento (D+0). Nome da máquina nos fechamentos: 'Sicredi' (Costillas/Masseria) e 'Sicredi (Garden)'.
   PAGAMENTOS: contas e acertos. status: 'aberto' | 'pago' | 'negociando'. venc no formato AAAA-MM-DD.
   LEMBRETES: avisos sem valor (o que ele precisa lembrar ou decidir). ate = até quando aparece.
   RESOLVIDOS: o que foi resolvido, com a data em que foi resolvido (aparece no radar do dia seguinte). */
window.RADAR = {
  PRAZOS: {'Athos Pay':1, 'Sicredi':1, 'PagBank':0, 'Stone':1, 'Azulzinha':1, 'Athos Pay (Garden)':1, 'Sicredi (Garden)':1},
  PRAZOS_A_CONFIRMAR: [],
  TAXAS: {'Athos Pay':0, 'Sicredi':0, 'PagBank':0, 'Stone':0, 'Azulzinha':0, 'Athos Pay (Garden)':0, 'Sicredi (Garden)':0},
  TAXAS_FORMA: {
    'Sicredi':          {'Débito':0.89, 'Crédito':3.54, 'Crédito internacional':1.99, 'PIX':0},
    'Sicredi (Garden)': {'Débito':0.89, 'Crédito':3.54, 'Crédito internacional':1.99, 'PIX':0},
  },
  PRAZOS_FORMA: {
    'Sicredi':          {'Débito':1, 'Crédito':1, 'Crédito internacional':2, 'PIX':0},
    'Sicredi (Garden)': {'Débito':1, 'Crédito':1, 'Crédito internacional':2, 'PIX':0},
  },
  PAGAMENTOS: [
    /* exemplo: {quem:'Tomaz', o:'FGTS', casa:'Garden', valor:1234.56, venc:'2026-12-20', status:'aberto'} */
    /* atrasado:true = já está atrasado mesmo sem data. Sem venc = aparece como "valor e data a confirmar". */
    {quem:'Kelfor', o:'', status:'aberto'},
    {quem:'Tomaz', o:'FGTS', status:'aberto'},
    {quem:'Maiane', o:'13º', status:'aberto'},
    {quem:'Carlos Mainero', o:'atrasados', status:'aberto', atrasado:true},
    {quem:'Mayer', o:'Masseria R$ 3.506,81 + Petite Suisse R$ 4.003,45 (com juros)', valor:7510.26, status:'negociando'},
    {quem:'DARF INSS', o:'Garden · folha nov/26', casa:'Garden', valor:2455.42, venc:'2026-12-18', status:'aberto'},
    {quem:'DARF INSS', o:'Garden · 13º', casa:'Garden', valor:1989.45, venc:'2026-12-18', status:'aberto'},
    {quem:'Truly Nolen', o:'Garden · 2 boletos · PIX sem juros: 48991122180', casa:'Garden', valor:694.20, status:'aberto', atrasado:true},
    {quem:'Equipe Garden', o:'pagamentos da equipe + adiantamento Marcos (R$ 12.450,00)', casa:'Garden', status:'aberto'},
    {quem:'13º salário', o:'Garden · 3 ativos (líquido)', casa:'Garden', valor:7296.72, venc:'2026-12-20', status:'aberto'},
    {quem:'Fernanda Ledesma', o:'Garden', casa:'Garden', status:'aberto'},
    {quem:'Adesivos', o:'Masseria (R$ 590,00) · PIX CNPJ 47516344000111', casa:'Masseria', status:'aberto'}
  ],
  LEMBRETES: [
    /* exemplo: {t:'Decidir a escala de Natal', ate:'2026-12-20'} */
  ],
  INFORMACOES: [
    /* avisos para o Lori saber (sem ação dele). de/ate = período em que aparece (AAAA-MM-DD). */
    {t:'Ombrelones entregues', ate:'2026-12-15'},
    {t:'Tenda agendada para 15/12', ate:'2026-12-15'},
    {t:'Providenciar biometria AthosPay'}
  ],
  RESOLVIDOS: [
    /* exemplo: {t:'Frimazo: mercadoria chegou', em:'2026-12-14'} */
  ]
};
