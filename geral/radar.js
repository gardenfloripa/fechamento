/* ===== RADAR DO LORI · dados mantidos à mão =====
   PRAZOS: em quantos dias cada adquirente deposita na conta (0 = no mesmo dia, 1 = D+1).
   TAXAS: % descontado por adquirente (deixe 0 até ter a taxa; o radar mostra o valor bruto).
   PAGAMENTOS: contas e acertos. status: 'aberto' | 'pago' | 'negociando'. venc no formato AAAA-MM-DD.
   LEMBRETES: avisos sem valor (o que ele precisa lembrar ou decidir). ate = até quando aparece.
   RESOLVIDOS: o que foi resolvido, com a data em que foi resolvido (aparece no radar do dia seguinte). */
window.RADAR = {
  PRAZOS: {'Athos Pay':1, 'Sicredi':1, 'PagBank':0, 'Stone':1, 'Azulzinha':1},
  PRAZOS_A_CONFIRMAR: ['Sicredi'],
  TAXAS: {'Athos Pay':0, 'Sicredi':0, 'PagBank':0, 'Stone':0, 'Azulzinha':0},
  PAGAMENTOS: [
    /* exemplo: {quem:'Tomaz', o:'FGTS', casa:'Garden', valor:1234.56, venc:'2026-12-20', status:'aberto'} */
    /* atrasado:true = já está atrasado mesmo sem data. Sem venc = aparece como "valor e data a confirmar". */
    {quem:'Kelfor', o:'', status:'aberto'},
    {quem:'Tomaz', o:'FGTS', status:'aberto'},
    {quem:'Maiane', o:'13º', status:'aberto'},
    {quem:'Carlos Mainero', o:'atrasados', status:'aberto', atrasado:true},
    {quem:'Mayer', o:'', status:'negociando'}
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
