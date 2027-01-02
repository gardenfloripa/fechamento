# Dados e cálculos do painel da Masseria (um T(...) por turno). Gere com: python3 scripts/gerar_masseria.py
import datetime
from collections import defaultdict
VALOR={'Eletrônico 360':55,'Voucher Futsal':50,'Voucher Costillas':50,'Nice Trip':50,'Voucher (origem não anotada)':50}
def T(data,t,op,deb,cred,pix,din,desp,equipe=(),outras=(),troco=0,rec=(),lori=0,amaze=None,pag=None,usd=0,notas='',itens_ok=True,desp_ficha=None):
    return dict(data=data,t=t,op=op,deb=deb,cred=cred,pix=pix,din=din,desp=desp,troco=troco,equipe=list(equipe),outras=list(outras),rec=list(rec),lori=lori,amaze=amaze or {},pag=pag,usd=usd,notas=notas)
TS=[
T('2026-12-01','Almoço','Amparo',324.40,1726.80,2471.40,1314,80,[('Margarida',80)],troco=16,notas='Reforço ao troco R$ 16,00 somado na espécie, como na ficha'),
T('2026-12-01','Jantar','Kellen',990.00,4394.80,3764.90,400,480,[('Daniel',120),('Daniel',120),('Meire',120),('Miriam',120)],rec=[('Nice Trip',2)],usd=190,notas='Ficha nova: a ficha já valorou os 128 Amaze (108 alunos e 20 staff) a R$ 55 · Daniel 240 = extras de 30/11 e 01/12 · <b>US$ 190 anotados fora das somas</b>'),
T('2026-12-02','Almoço','Fernanda',960.90,1145.00,1900.00,347,332,[('Lucas (?)',120),('Margarida (?)',80),('Fernanda',120)],[('Sem identificação',12)],notas='Turno escrito "Noite" na ficha; lançado como almoço (a Kellen fechou a noite) · Nomes dos extras da cozinha pouco legíveis · Itens de despesa somam R$ 320,00; ficha diz R$ 332,00'),
T('2026-12-02','Jantar','Kellen',492.00,3909.90,2989.60,570,603.75,[('Daniel',120),('Meire',120),('Max',150)],[('Direto do Campo (hortifrúti)',173.75),('Xerox',40)],rec=[('Voucher Costillas',2),('Nice Trip',3)]),
T('2026-12-03','Almoço','Amparo',389.40,2125.90,2370.30,338,320,[('Lucas',120),('Miriam',120),('Margarida',80)],notas='PIX também no terminal de cartão (R$ 898,20)'),
T('2026-12-03','Jantar','Kellen',527.80,3299.60,3679.10,717,540,[],[('Despesas sem detalhe',540)],rec=[('Voucher Costillas',5),('Nice Trip',3)],notas='A folha traz só o total de despesas (R$ 540), sem nomes nem itens'),
T('2026-12-04','Almoço','Amparo',1197.80,1452.20,2062.70,1020,360,[('Lucas',120),('Miriam',120),('Margarida',80)],[('Papelaria (folhas de caixa)',40)],notas='Crédito escrito R$ 1.452,00; comprovante R$ 1.452,20'),
T('2026-12-04','Jantar','Kellen',3385.60,4454.70,3729.90,1600,390,[('Meire',120),('Max',150),('Daniel',120)],rec=[('Voucher Costillas',7),('Nice Trip',3)]),
T('2026-12-06','Almoço','Amparo',2063.50,2686.10,2562.10,762,549,[('Fernanda',120),('Lucas',120),('Maxi',100),('Welton',120),('Margarida',80)],[('Papelaria',9)],rec=[('Voucher (origem não anotada)',4)],amaze={'alm':5}),
T('2026-12-06','Jantar','Kellen',1134.70,3119.40,7038.60,1500,390,[('Max',150),('Meire',120),('Eduarda',120)],rec=[('Voucher Costillas',7)],amaze={'alunos':8},notas='Débito de R$ 85,00 no terminal do PIX'),
T('2026-12-07','Almoço','Amparo',289.60,224.80,305.00,565,560,[('Lucas',120),('Maximiliano',100),('Margarida',120),('Welton',120)],[('Das Meninas',101.80)],rec=[('Voucher (origem não anotada)',4)],lori=124.80,amaze={'alm':34},
  pag=dict(deb=129.80,cred=604.20,pix=723.90),notas='<b>Moderninha PagBank em nome de LORI ALVES</b>: R$ 1.457,90 · <b>Campo LORI: R$ 124,80</b> · Margarida corrigida de 80 para 120 · Itens de despesa somam R$ 561,80; ficha diz R$ 560,00'),
T('2026-12-08','Jantar','Kellen',499.90,2829.70,3799.70,1850,453,[('Daniel',120),('Max',150),('Meire',120)],[('Prado Supermercado',63)],troco=231.50,amaze={'alunos':78,'staff':18},usd=150,
  notas='Reforço R$ 231,50 somado na espécie · <b>US$ 150 anotados fora das somas</b> · Lateral: “entregue R$ 1.850,00 p/ Generci”'),
T('2026-12-09','Almoço','Amparo',1924.70,2629.40,1879.40,500,240,[('Lucas',120),('Miriam (noite)',120)],amaze={'alm':21}),
T('2026-12-09','Jantar','Kellen',919.80,3279.60,4390.00,1300,660,[('Max',150),('Meire',120),('Iracema',120),('Daniel',120),('Samuel (?)',120)],[('Das Meninas',30)],rec=[('Voucher Costillas',4),('Nice Trip',2)],amaze={'alunos':77,'staff':23},notas='Despesas corrigidas na ficha de 630 para 660'),
T('2026-12-10','Almoço','Amparo',3338.30,2123.20,3365.80,1400,370,[('Lucas',120),('Miriam',120),('Margarida',80)],[('Papelaria',50)],amaze={'alm':54},notas='PIX de R$ 100,00 no terminal de cartão'),
T('2026-12-10','Jantar','Kellen',1659.80,3359.50,3404.60,500,610,[('Max',150),('Elaine (?)',120),('Jéssica',100),('Daniel',120),('Iracema',120)],amaze={'alunos':72,'staff':17}),
T('2026-12-11','Jantar','Kellen',959.80,1699.40,2624.40,617,740,[('Max',150),('Luís',150),('Meire',120),('Iracema',120),('Daniel',120),('Margarida',80)],amaze={'alunos':1,'staff':30}),
T('2026-12-12','Almoço','Marta',1148.90,1044.70,1684.40,650,300,[('Margarida',80),('Lucas',120),('Max',100)],amaze={'alm':22}),
T('2026-12-12','Jantar','Kellen',679.70,3279.10,2754.40,1200,602,[('Daniel',120),('Max',150),('Meire',120),('Iracema',120),('Margarida',80)],[('Ferragem',12)],amaze={'alunos':2,'staff':21},
  notas='Débito de R$ 679,70 (terminal 16348) confirmado: entrou no caixa, mas a ficha não somou (escreveu cartões R$ 6.033,50; comprovantes R$ 6.713,20)'),
T('2026-12-13','Almoço','Amparo',5869.40,3474.70,3269.20,600,360,[('Lucas',120),('Margarida',120),('Welton',120)],troco=10,amaze={'alm':26},
  notas='Débito de R$ 100,00 e PIX de R$ 150,00 trocados de terminal; somas conferem com os comprovantes · Total geral escrito R$ 13.583,10; a soma dá R$ 13.583,30'),
T('2026-12-13','Jantar','Kellen',2094.40,1989.80,3634.60,1300,510,[('Meire',120),('Max',150),('Iracema',120),('Eduarda',120)],rec=[('Voucher Costillas',4)],amaze={'alunos':2,'staff':9},
  notas='Retirada de R$ 400,00 em dinheiro anotada para Generci (bilhete junto com o caixa); confirmar se saiu dos R$ 1.300,00 da gaveta'),
]

# ---- fichas lançadas pela outra conversa (totais do painel publicado; split por forma ajustado no agregado)
EXTRA=[('2026-12-05','Almoço','Kellen',6294.40,0,2280,[],{}),
 ('2026-12-05','Jantar','Amparo',9646.30,0,2610,[('Voucher (origem não anotada)',5)],{'alm':61}),
 ('2026-12-07','Jantar','Kellen',3920.00,5260.00,1310,[('Voucher Costillas',2)],{'alunos':65,'staff':66}),
 ('2026-12-08','Almoço','Amparo',5554.50,0,1350,[('Voucher Costillas',6)],{'alunos':46,'staff':16}),
 ('2026-12-11','Almoço','Marta',6492.60,0,890,[],{'alm':19})]
for d,t,op,ath,pb,esp_,rec,am in EXTRA:
    x=T(d,t,op,0,0,ath,esp_,0,rec=rec,amaze=am,pag=(dict(deb=0,cred=0,pix=pb) if pb else None)); x['extra']=True; TS.append(x)
TS.append(T('2026-12-14','Almoço','Marta',705.00+4285.00,270.00+3829.80,2859.80+370.00,1000,510,[('Maximiliano',150),('Lucas',120),('Margarida',120),('Amparo',120)],rec=[('Nice Trip',2)],amaze={'alm':53}))
TS.append(T('2026-12-14','Jantar','Amparo',629.70,2817.90+69.90,139.90+2829.10,920,610,[('Maximiliano',100),('Daniel',120),('Miriam',120),('Meiri',120),('George',150)],amaze={'alm':148}))
TS.append(T('2026-12-15','Almoço','Marta',814.60,1410.00,1485.00,60,278.90,[('Margarida',120),('Max',100)],[('Artes Papelaria',58.90)],rec=[('Voucher Futsal',12)],amaze={'alm':20},
  notas='A ficha escreveu os R$ 2.224,60 do terminal 16348 como PIX; pelo comprovante são débito R$ 814,60 e crédito R$ 1.410,00 · Vouchers a R$ 55 (definido em 20/12)'))
TS.append(T('2026-12-15','Jantar','Amparo',760.00+200.00,1674.40+70.00,1260.00,550+1590,510,[('Miriam',120),('Daniel',120),('Maximiliano',150),('Meiri',120)],amaze={'alunos':118,'staff':18},
  notas='Dólar: grupo de 21 pessoas a US$ 11 = US$ 231; recebidos US$ 300, que entraram na espécie a R$ 5,30 (R$ 1.590,00); troco de US$ 69 pago em reais (R$ 365,70), já fora da gaveta'))
TS.append(T('2026-12-16','Almoço','Marta',350.00+2550.00,200.00+1535.00,2060.00+100.00,900,270,[('Jorge',150),('Lucas',120)],rec=[('Nice Trip',2),('Voucher Futsal',14)],amaze={'alm':50}))
TS.append(T('2026-12-16','Jantar','Kellen',774.90,2459.70,2254.80,750,360,[('Meire',120),('Miriam',120),('Daniel',120)],rec=[('Voucher Costillas',20),('Nice Trip',5)],amaze={'alunos':120,'staff':23},
  notas='Terminal 15746 (R$ 2.254,80) lançado como PIX: o comprovante saiu sem o detalhe por forma; vouchers anotados na lateral da ficha'))
TS.append(T('2026-12-17','Almoço','Marta',2144.90,2555.00,1269.90,600,220,[('Lucas',120),('Max',100)],rec=[('Voucher Costillas',2)],amaze={'alm':49}))
TS.append(T('2026-12-17','Jantar','Kellen',0,1469.70,3379.39,0,581.88,[('Max',150),('Meire',120),('Felipe',120),('Margarida',120)],[('Chaves',36),('Prado Supermercado',35.88)],rec=[('Voucher Futsal',4),('Voucher Costillas',2)],amaze={'alunos':133,'staff':15},
  notas='Dinheiro contado zerado: a espécie são só as despesas pagas no caixa (R$ 581,88); a ficha tirou as despesas da venda (escreveu R$ 4.849,09) · Terminal 16348 (R$ 1.469,70) lançado como crédito, comprovante sem o detalhe · Faltou pagar 2 extras (Bandeja e Daniel), pagos em 18/12'))
TS.append(T('2026-12-18','Jantar','Kellen',1980.00,1800.00,3259.80,462,729.21,[('Max',150),('Bandeja',150),('Daniel',240),('Felipe',120)],[('Prado Supermercado',69.21)],rec=[('Amaze',128),('Voucher Costillas',9),('Voucher Futsal',8),('Nice Trip',5)],
  notas='Daniel R$ 240 inclui a diária de 17/12 que ficou sem pagar'))
TS.append(T('2026-12-23','Almoço','Marta',870.00,535.00,1080.00,440,0,[],rec=[],notas='Athos Pay: PIX R$ 1.080,00 em um terminal; débito R$ 870,00 e crédito R$ 535,00 no outro · fundo de caixa R$ 505,00 fora da venda · sem vouchers e sem despesas · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-23','Tarde','Anderson',300.00,295.00,515.00,320,0,[],rec=[],notas='Segunda ficha marcada como ALMOÇO, do Anderson; lançada como turno da tarde até confirmar se é outro caixa ou a tarde · Athos Pay: PIX R$ 515,00 em um terminal; débito R$ 300,00 e crédito R$ 295,00 no outro · fundo de caixa R$ 505,00 fora da venda · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-23','Jantar','Marta',2014.00,3055.00,2035.00,1616,27,[],[('Prado Supermercado',27)],rec=[('Eletrônico 360',9),('Voucher Costillas',8)],notas='Athos Pay: PIX R$ 2.035,00 em um terminal; débito R$ 2.014,00 e crédito R$ 3.055,00 no outro · Eletrônico 360: origem nova, a R$ 55 como na ficha · despesa Prado R$ 27,00 paga no caixa · fundo de caixa R$ 501,00 fora da venda · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-24','Almoço','Marta',1510.00,900.00,705.00,1036,93,[],[('Artes Papelaria (comandas)',40),('Das Meninas',53)],rec=[],notas='Véspera de Natal · Athos Pay: PIX R$ 705,00 em um terminal; débito R$ 1.510,00 e crédito R$ 900,00 no outro · despesas pagas no caixa: Artes Papelaria (comandas) R$ 40,00 e Das Meninas R$ 53,00 · fundo de caixa R$ 501,00 fora da venda · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-24','Jantar','Marta',7919.80,10032.80,6762.80,6460,0,[],rec=[('Eletrônico 360',9)],notas='Ceia de Natal · Athos Pay: PIX R$ 6.762,80 em um terminal; débito R$ 7.919,80 e crédito R$ 10.032,80 no outro · observação da ficha: "Diferença voucher 9 × 60,00 = 540,00" (confirmar se os 9 do Eletrônico 360 pagaram R$ 60 a mais cada, já dentro da venda) · fundo de caixa R$ 301,00 fora da venda · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-25','Almoço','Marta',2180.00,1270.00,1075.00,1000,0,[],rec=[('Voucher Costillas',8)],notas='Natal · Athos Pay: PIX R$ 1.075,00 em um terminal; débito R$ 2.180,00 e crédito R$ 1.270,00 no outro · fundo de caixa R$ 501,00 fora da venda · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-25','Tarde','Anderson',525.00,1085.00,1130.00,600,0,[],rec=[],notas='Natal · segunda ficha marcada como ALMOÇO, do Anderson (como em 23/12); lançada como turno da tarde até confirmar se é outro caixa ou a tarde · PIX R$ 1.130,00 em um terminal; débito R$ 525,00 e crédito R$ 1.085,00 no outro · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-25','Jantar','Marta',3535.00,5800.00,3350.00,2370,0,[],rec=[('Voucher Costillas',10)],notas='Natal · Athos Pay: PIX R$ 3.350,00 em um terminal; débito R$ 3.535,00 e crédito R$ 5.800,00 no outro · fundo de caixa R$ 316,00 fora da venda · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-26','Almoço','Marta',1260.00,2190.00,2185.00,700,40,[],[('Artes Papelaria (comanda)',40)],rec=[],notas='Athos Pay: PIX R$ 2.185,00 em um terminal; débito R$ 1.260,00 e crédito R$ 2.190,00 no outro · despesa Artes Papelaria (comanda) R$ 40,00 paga no caixa · espelho do sistema das 11h às 15h (Kellen): R$ 6.389,80 (102 × R$ 59,90 pagantes, 1 meia R$ 30,00, 4 marmitas R$ 25,00 e 5 marmitas R$ 30,00), R$ 14,80 acima da ficha · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-26','Tarde','Anderson',180.00,1480.00,265.00,80,0,[],rec=[('Voucher Costillas',2)],notas='Ficha marcada como ALMOÇO, do Anderson (como em 23 e 25/12); lançada como turno da tarde: o espelho do sistema das 11h às 15h bate só com a ficha da Marta · PIX R$ 265,00 em um terminal; débito R$ 180,00 e crédito R$ 1.480,00 no outro · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-26','Jantar','Marta',4300.00,3508.00,4050.00,1020,0,[],rec=[('Voucher Costillas',8)],notas='Athos Pay: PIX R$ 4.050,00 em um terminal; débito R$ 4.300,00 e crédito R$ 3.508,00 no outro · a ficha escreveu R$ 12.858,00 no resumo; máquinas R$ 11.858,00 + dinheiro R$ 1.020,00 = R$ 12.878,00 · espelho do sistema das 18h às 23h (Kellen): R$ 12.662,30 (177 × R$ 69,90 pagantes, 6 meias R$ 35,00, 8 vouchers Costillas R$ 10,00), R$ 215,70 abaixo da ficha · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-27','Almoço','Kellen',1714.60,3074.70,1879.90,900,0,[],rec=[('Voucher Costillas',5)],notas='Ficha da Kellen (turno manhã/dia), com os comprovantes: terminal 16348 débito R$ 1.714,60 e crédito R$ 3.074,70; terminal 15746 PIX R$ 1.879,90 · fundo de caixa R$ 498,00 fora da venda · contagem do Anderson no almoço: 5 × R$ 60,00 + 98 × R$ 70,00 + 5 vouchers R$ 50,00 = R$ 7.210,00, R$ 359,20 abaixo da ficha'))
TS.append(T('2026-12-27','Jantar','Kellen',5043.30,3954.50,5591.10,3170,0,[],rec=[('Voucher Costillas',4)],notas='Comprovantes das 17h40 às 23h56 batem com a ficha: terminal 16348 débito R$ 5.043,30 e crédito R$ 3.954,50; terminal 15746 PIX R$ 5.591,10 · o comprovante do 15746 mostra 3 transações canceladas (R$ 434,00): conferir se os R$ 5.591,10 já estão sem elas · fundo de caixa R$ 509,00 fora da venda'))
TS.append(T('2026-12-28','Almoço','Marta',2189.80,2059.90,1964.90,2300,0,[],rec=[('Voucher Costillas',7)],notas='Athos Pay: PIX R$ 1.964,90 em um terminal; débito R$ 2.189,80 e crédito R$ 2.059,90 no outro · sem despesas · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-28','Tarde','Amparo',379.70,2743.80,70.00+2288.00,425,0,[],rec=[('Voucher (origem não anotada)',3)],notas='Athos Pay: débito R$ 379,70, crédito R$ 2.743,80 e PIX R$ 70,00 em um terminal; PIX R$ 2.288,00 no outro · 3 vouchers sem origem anotada (R$ 165,00 na ficha) · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-28','Jantar','Marta',1059.00,2782.50,4108.40,1900,0,[],rec=[],notas='Athos Pay: PIX R$ 4.108,40 em um terminal; débito R$ 1.059,00 e crédito R$ 2.782,50 no outro · sem vouchers e sem despesas · fundo de caixa R$ 509,00 fora da venda · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-29','Almoço','Amparo',870.00,3814.30,200.00+3438.00,850+6,150,[('Juan Carlos',150)],rec=[('Voucher (origem não anotada)',4)],notas='Turno das 11h às 17h30 · Athos Pay: débito R$ 870,00, crédito R$ 3.814,30 e PIX R$ 200,00 em um terminal; PIX R$ 3.438,00 no outro · espécie = dinheiro contado R$ 850,00 + despesas R$ 150,00 (Juan Carlos, cozinha) + reposição de fundo R$ 6,00 (D + E + F da ficha) · 4 vouchers sem origem anotada (R$ 220,00 na ficha) · relatório de pagamentos do Comanda 10 (caixa das 13h41 às 18h26, 54 pagamentos): débito R$ 868,60, crédito R$ 3.810,20, PIX R$ 3.474,20 e dinheiro R$ 1.099,80 · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-29','Jantar','Amparo',2481.00+80.00,4107.00+380.00,1065.00+7090.00,2470+2535,0,[],rec=[('Voucher (origem não anotada)',10)],notas='Turno tarde/noite a partir das 17h30 · Athos Pay: débito R$ 2.481,00, crédito R$ 4.107,00 e PIX R$ 1.065,00 em um terminal; débito R$ 80,00, crédito R$ 380,00 e PIX R$ 7.090,00 no outro · Dólar: grupo EGA, total US$ 506, pagou US$ 500 (convertidos pela ficha a R$ 5,07 = R$ 2.535,00, somados na espécie) e US$ 6 em reais (R$ 30,00); US$ 500 no caixa · espécie = dinheiro contado R$ 2.470,00 + dólar R$ 2.535,00 · 10 vouchers sem origem anotada (R$ 550,00 na ficha) · fundo de caixa R$ 512,00 fora da venda · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-30','Almoço','Marta',1970.00,1100.00,1645.00,320,0,[],rec=[],notas='Athos Pay: PIX R$ 1.645,00 em um terminal; débito R$ 1.970,00 e crédito R$ 1.100,00 no outro · sem vouchers e sem despesas · fundo de caixa R$ 507,00 fora da venda · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-30','Tarde','Anderson',250.00,1060.00,710.00,300,0,[],rec=[],notas='Ficha do Anderson marcada como almoço, das 15h às 18h; lançada como turno da tarde · PIX R$ 710,00 em um terminal; débito R$ 250,00 e crédito R$ 1.060,00 no outro · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-30','Jantar','Marta',2827.00,4150.00,5734.70,2370,15,[],[('Gilmar Ribeiro (garçom)',15)],rec=[('Voucher Costillas',13)],notas='Athos Pay: PIX R$ 5.734,70 em um terminal; débito R$ 2.827,00 e crédito R$ 4.150,00 no outro · despesa Gilmar Ribeiro (garçom) R$ 15,00 paga no caixa · fundo de caixa R$ 507,00 fora da venda · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-31','Almoço','Marta',2165.00,2680.00,2315.00,1080,73,[],[('Artes Papelaria (comandas)',60),('Das Meninas',13)],rec=[('Voucher BEGGIA',9),('Eletrônico 360',16),('Voucher Futsal',4)],notas='Comprovantes batem com a ficha: terminal 16348 débito R$ 2.165,00 e crédito R$ 2.680,00; terminal 15746 PIX R$ 2.315,00 · espécie = dinheiro contado R$ 1.080,00 + despesas R$ 73,00 (Artes Papelaria, comandas, R$ 60,00; Das Meninas R$ 13,00) · vouchers: 9 BEGGIA, 16 Eletrônico 360 e 4 Food (= Voucher Futsal) · fundo de caixa R$ 514,00 fora da venda'))
TS.append(T('2026-12-31','Tarde','Amparo',1154.20,2518.20,1968.80,700,0,[],rec=[],notas='Athos Pay: débito R$ 1.154,20, crédito R$ 2.518,20 e PIX R$ 1.968,80 · sem vouchers e sem despesas · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-31','Jantar','Marta',3864.00,5085.00,2150.00+12070.00,2200,1137,[('Juan Carlos',750),('Raul Max Bottini',200),('Fabricio N. Oliveira',150)],[('Das Meninas',37)],rec=[],notas='Réveillon · comprovantes do app batem com a ficha: terminal A débito R$ 3.864,00, crédito R$ 5.085,00 e PIX R$ 2.150,00 (R$ 11.099,00, 59 transações); terminal B PIX R$ 12.070,00 (49 transações) · espécie = dinheiro contado R$ 2.200,00 + despesas R$ 1.137,00 (Juan Carlos, cozinha, R$ 750,00; Raul Max Bottini R$ 200,00; Fabricio N. Oliveira R$ 150,00; Das Meninas R$ 37,00) · fundo de caixa R$ 498,00 fora da venda'))
TS.append(T('2027-01-01','Almoço','Marta',7835.00,10410.00,9160.00+770.00,6050,0,[],rec=[('Voucher BEGGIA',2),('Voucher Futsal',7)],notas='Comprovantes de 01/01 (16h58) batem com a ficha: terminal 15746 PIX R$ 9.160,00 (62 transações); terminal 16348 débito R$ 7.835,00, crédito R$ 10.410,00 e PIX R$ 770,00 (152 transações) · os extratos vão do último fechamento (31/12, 22h52) até 16h58; a Masseria não atendeu depois das 23h no Réveillon (confirmado pelo Robson), então é tudo venda de 01/01 · Comanda 10 de 01/01 das 11h22 às 19h21: R$ 9.067,30 · vouchers: 2 BEGGIA e 7 Food (= Voucher Futsal) · fundo de caixa R$ 498,00 fora da venda'))
TS.append(T('2027-01-01','Jantar','Marta',2769.50,6470.00,505.00+8165.00,2300,150,[('Fabricio N. Oliveira',150)],rec=[('Voucher Futsal',15),('Voucher BEGGIA',13),('Eletrônico 360',2)],notas='Relatórios do app (fim às 23h27 e 23h29) batem com a ficha: terminal A débito R$ 2.769,50, crédito R$ 6.470,00 e PIX R$ 505,00 (71 transações); terminal B PIX R$ 8.165,00 (58 transações); os relatórios começam no extrato das 16h58, então incluem o fim da tarde · espécie = dinheiro contado R$ 2.300,00 + diária Fabricio N. Oliveira R$ 150,00 · vouchers: 15 Food (= Voucher Futsal), 13 BEGGIA e 2 Eletrônico 360 · Comanda 10 das 19h21 às 23h30: R$ 12.943,90 · contagem da Kellen 18h–23h30: R$ 15.330,00 (165 × R$ 80 + 24 × R$ 70 + 3 × R$ 40 + 1 × R$ 30 + 30 vouchers × R$ 10)'))
TS.append(T('2026-12-22','Almoço','Marta',1018.80,1264.80,1744.60,750,0,[],rec=[],notas='Athos Pay: PIX R$ 1.744,60 em um terminal; débito R$ 1.018,80 e crédito R$ 1.264,80 no outro · a ficha escreveu venda R$ 4.778,00; máquinas R$ 4.028,20 + dinheiro R$ 750,00 = R$ 4.778,20 · sem vouchers e sem despesas · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-22','Jantar','Marta',1870.00,2300.00,2180.00,1450+1923.90,0,[],rec=[],notas='Dólar: grupo EGA, 33 pessoas × US$ 11 = US$ 363, convertidos pela ficha em R$ 1.923,90 e somados na espécie (dinheiro contado R$ 1.450,00 + R$ 1.923,90); pagaram com US$ 400 e receberam R$ 196,00 de troco do caixa · Athos Pay: PIX R$ 2.180,00 em um terminal; débito R$ 1.870,00 e crédito R$ 2.300,00 no outro · a ficha escreveu venda R$ 7.800,00 (cartões + dinheiro) + R$ 1.923,90 = R$ 9.723,90 · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-21','Almoço','Marta',1833.60,1708.80,1169.70,370,0,[],rec=[],amaze={'alm':6},notas='Athos Pay: PIX R$ 1.169,70 em um terminal; débito R$ 1.833,60 e crédito R$ 1.708,80 no outro · fundo de troco R$ 503,00 fora da venda · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-21','Tarde','Amparo',120.00,0,245.80,94,51,[],[('Saco de lixo (3 pacotes 200 L)',51)],rec=[],amaze={'alm':2},notas='Turno da tarde (16h às 19h) · a ficha escreveu os R$ 120,00 do terminal 16348 como crédito; pelo comprovante é débito, e o comprovante mostra 1 transação cancelada de R$ 120,00: confirmar se a venda valeu · PIX R$ 245,80 no terminal 15746 · fundo de troco R$ 500,00 fora da venda'))
TS.append(T('2026-12-21','Jantar','Marta',1588.00,3745.00,2345.00,456,0,[],rec=[('Voucher Costillas',2),('Nice Trip',5)],amaze={'alm':7},notas='Athos Pay: PIX R$ 2.345,00 em um terminal; débito R$ 1.588,00 e crédito R$ 3.745,00 no outro · a ficha valorou os 7 Amaze a R$ 55 (R$ 385,00); no painel ficam a R$ 40 · fundo de troco R$ 500,00 fora da venda · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-20','Jantar','Kellen',420.00,1924.90,1355.00,50,150,[('Max',150)],rec=[('Voucher Costillas',2),('Nice Trip',2)],amaze={'alunos':104,'staff':14},notas='Ficha nova da Kellen (operadora confirmada) e ficha antiga assinada por Anderson com os mesmos valores · Athos Pay: débito R$ 420,00, crédito R$ 1.924,90, PIX R$ 1.355,00 · Extra Max R$ 150,00: diária pendente de 19/12 (confirmado pelo Robson) · 3 tíquetes já pagos (confirmado pelo Robson), fora do a receber · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-20','Almoço','Amparo',660.00+2569.30,369.80+2477.20,2087.60+300.00,615,0,[],rec=[('Voucher Futsal',1)],amaze={'alunos':9,'staff':46},notas='Ficha nova · Athos Pay 1: débito R$ 660,00, crédito R$ 369,80, PIX R$ 2.087,60 · Athos Pay 2: débito R$ 2.569,30, crédito R$ 2.477,20, PIX R$ 300,00 · sem despesas no caixa · comprovantes das máquinas não enviados'))
TS.append(T('2026-12-19','Almoço','Marta',2129.30,1680.00+230.00,2010.00,815,200,[('Lucas',120),('Margarida',80)],rec=[('Voucher Futsal',57)],amaze={'alm':32}))
TS.append(T('2026-12-19','Jantar','Kellen',1080.00,1120.00,3320.00,0,510,[('Daniel',120),('Ricardo',150),('Felipe',120),('Maurício',120)],rec=[('Amaze',131),('Voucher Costillas',2),('Nice Trip',3)],
  notas='Dinheiro contado zerado: a espécie são só as despesas pagas no caixa (R$ 510,00) · Ficha: não havia dinheiro para pagar o Max (R$ 150,00), fica para 20/12 · Terminal 16348: débito R$ 1.080,00 e crédito R$ 1.120,00 pelo comprovante (a ficha escreveu tudo como crédito)'))
TS.append(T('2026-12-18','Almoço','Marta',1270.00,1220.00,1370.00,400,360,[('Lucas',120),('Margarida',120),('Miriam',120)],troco=40,rec=[('Voucher Futsal',36)],amaze={'alm':26}))
PAGE_SPLIT=dict(pix=80022.30,cred=67041.80,deb=40340.40)   # split do painel publicado até 13/12
SEM=['seg','ter','qua','qui','sex','sáb','dom']
def m(v): return 'R$ '+f'{v:,.2f}'.replace(',','X').replace('.',',').replace('X','.')
def m0(v): return 'R$ '+f'{v:,.0f}'.replace(',','.')
def pc(v): return f'{v:.0f}%'
def dm(d): return d[8:10]+'/'+d[5:7]
def sem(d): return SEM[datetime.date.fromisoformat(d).weekday()]
# ---- regra de 20/12 (CLAUDE.md): todo voucher a R$ 55 desde 01/12, inclusive Amaze (vouchers, alunos com voucher e staff);
#      alunos anotados como "pagantes" pagam na hora e ficam fora (07/12 jantar e 08/12 almoço, a confirmar)
# pessoas atendidas por turno (para o ticket médio = (venda + a receber) ÷ pessoas). 20/12 jantar: só as 125 pessoas anotadas na ficha, provisório
PESSOAS={('2026-12-20','Jantar'):125,('2026-12-26','Almoço'):103,('2026-12-26','Jantar'):191,('2026-12-27','Almoço'):108,('2026-12-27','Jantar'):257,('2026-12-29','Almoço'):137,('2026-12-29','Jantar'):227,('2026-12-30','Jantar'):193,('2026-12-31','Jantar'):266}
# espelho do sistema (Comanda 10) ou contagem por turno: (valor, de onde veio, detalhe) — comparado com a venda da ficha
# Caixa × sistema: três referências por turno — Papel (a ficha: máquinas + espécie), Comanda 10 (relatório do sistema) e a contagem da equipe
C10={('2027-01-01','Almoço'):(9067.30,'pagamentos (caixa das 11h22 às 19h21, 41 pagamentos): débito R$ 2.133,40 · crédito R$ 3.529,50 · PIX R$ 2.866,10 · dinheiro R$ 538,30 (as máquinas da ficha vão até 16h58)'),
 ('2027-01-01','Jantar'):(12943.90,'pagamentos (caixa das 19h21 às 23h30, 26 pagamentos): débito R$ 1.732,60 · crédito R$ 3.238,90 · PIX R$ 5.634,90 · dinheiro R$ 2.337,50 (as máquinas da ficha começam às 16h58)'),
 ('2026-12-31','Almoço'):(7759.70,'pagamentos (caixa das 11h11 às 15h10, 33 pagamentos): débito R$ 2.027,30 · crédito R$ 2.385,20 · PIX R$ 2.222,50 · dinheiro R$ 1.124,70'),
 ('2026-12-31','Tarde'):(6336.10,'pagamentos (caixa das 15h15 às 16h57, 42 pagamentos): débito R$ 1.153,40 · crédito R$ 2.516,40 · PIX R$ 1.967,30 · dinheiro R$ 699,00'),
 ('2026-12-31','Jantar'):(25200.00,'pagamentos (caixa das 18h46 às 22h44, 37 pagamentos): débito R$ 2.800,00 · crédito R$ 4.310,00 · PIX R$ 14.260,00 · dinheiro R$ 3.830,00'),
 ('2026-12-30','Jantar'):(14252.30,'pagamentos (caixa das 17h14 às 23h30, 43 pagamentos): débito R$ 3.366,60 · crédito R$ 4.192,90 · PIX R$ 4.979,50 · dinheiro R$ 1.713,30'),
 ('2026-12-29','Jantar'):(17476.70,'pagamentos (caixa das 18h27 às 23h30, 82 pagamentos): débito R$ 2.692,70 · crédito R$ 4.481,60 · PIX R$ 8.100,00 · dinheiro R$ 2.202,40 · nenhum pagamento em dólar'),
 ('2026-12-29','Almoço'):(9252.80,'pagamentos (caixa das 13h41 às 18h26, 54 pagamentos): débito R$ 868,60 · crédito R$ 3.810,20 · PIX R$ 3.474,20 · dinheiro R$ 1.099,80')}
CONT={('2027-01-01','Jantar'):('Kellen',15330.00,'18h–23h30: 165 × R$ 80,00 + 24 × R$ 70,00 + 3 × R$ 40,00 + 1 × R$ 30,00 + 30 vouchers × R$ 10,00'),
 ('2026-12-31','Almoço'):('Kellen',7990.00,'11h–15h: 105 × R$ 70,00 + 4 meias × R$ 35,00 + 26 vouchers × R$ 10,00 + 8 marmitas × R$ 30,00'),
 ('2026-12-31','Jantar'):('Kellen',26100.00,'18h–23h: 256 × R$ 100,00 + 10 × R$ 50,00'),
 ('2026-12-30','Almoço'):('Kellen',4745.00,'11h–15h: 62 × R$ 70,00 + 5 × R$ 35,00 + 2 × R$ 50,00 + 3 × R$ 30,00 + 1 × R$ 25,00 + 1 × R$ 15,00 (corrigido: 2 fichas de R$ 50,00 estavam juntas)'),
 ('2026-12-30','Jantar'):('Kellen',14810.00,'18h–23h: 177 × R$ 80,00 + 4 × R$ 70,00 + 6 meias × R$ 40,00 + 13 vouchers × R$ 10,00'),
 ('2026-12-26','Almoço'):('Kellen',6389.80,'espelho escrito 11h–15h: 102 × R$ 59,90 + 1 meia R$ 30,00 + 4 marmitas R$ 25,00 + 5 marmitas R$ 30,00'),
 ('2026-12-26','Jantar'):('Kellen',12662.30,'espelho escrito 18h–23h: 177 × R$ 69,90 + 6 meias R$ 35,00 + 8 vouchers Costillas R$ 10,00'),
 ('2026-12-27','Almoço'):('Anderson',7210.00,'98 × R$ 70,00 + 5 × R$ 60,00 + 5 vouchers R$ 10,00'),
 ('2026-12-27','Jantar'):('Anderson',16965.00,'210 × R$ 70,00 + 38 × R$ 55,00 + 5 × R$ 35,00 + 4 vouchers'),
 ('2026-12-29','Jantar'):('Kellen',16860.00,'17h30–23h: 203 × R$ 80,00 + 4 × R$ 60,00 + 7 × R$ 40,00 + 10 vouchers × R$ 10,00'),
 ('2026-12-29','Almoço'):('Kellen',9175.00,'11h–18h: 110 × R$ 70,00 + 16 grupo × R$ 65,00 + 1 diária R$ 50,00 + 2 após 16h × R$ 80,00 + 1 marmita R$ 25,00 + 3 marmitas × R$ 30,00 + 4 vouchers × R$ 10,00 + 2 meias × R$ 35,00')}
PESSOAS_ORIG={('2026-12-26','Almoço'):'do espelho do sistema (102 pagantes + 1 meia; marmitas fora)',('2026-12-26','Jantar'):'do espelho do sistema (177 pagantes + 6 meias + 8 vouchers)',('2026-12-27','Almoço'):'da contagem do Anderson (98 + 5 pagantes + 5 vouchers)',('2026-12-27','Jantar'):'da contagem do Anderson (210 + 38 + 5 pagantes + 4 vouchers)',('2026-12-29','Almoço'):'(133 almoços do relatório de produtos do Comanda 10 + 4 vouchers; marmitas fora)',('2026-12-29','Jantar'):'(217 jantares do relatório de produtos do Comanda 10 + 10 vouchers; marmitas fora)',('2026-12-30','Jantar'):'(180 jantares do relatório de produtos do Comanda 10 + 13 vouchers)',('2026-12-31','Jantar'):'da contagem da Kellen (256 + 10 meias)'}
AMAZE=40        # 21/12: Robson definiu voucher Amaze a R$ 40 (antes R$ 45)
AMAZE_STAFF=35  # 21/12: staff Amaze a R$ 35 (demais vouchers seguem R$ 55)
PAGANTES=None  # 20/12: Robson confirmou que os alunos do Amaze no jantar são voucher (R$ 55)
for x in TS:
    x['rec']=[(r[0],r[1],AMAZE if r[0]=='Amaze' else 55) for r in x['rec']]
    am=dict(x['amaze']); keep={}
    pg_k=None
    n=0; ns=0
    for k,v in am.items():
        if k==pg_k: keep[k]=v
        elif k=='staff': ns+=v
        else: n+=v
    if n: x['rec'].append(('Amaze',n,AMAZE))
    if ns: x['rec'].append(('Amaze staff',ns,AMAZE_STAFF))
    x['amaze']=keep
for x in TS:
    pg=x['pag'] or {}
    x['athos']=x['deb']+x['cred']+x['pix']; x['pagbank']=sum(pg.values())
    x['maq']=x['athos']+x['pagbank']; x['esp']=x['din']+x['desp']+x['troco']
    x['venda']=x['maq']+x['esp']; x['rec']=[r if len(r)==3 else (r[0],r[1],VALOR[r[0]]) for r in x['rec']]
    x['areceber']=sum(q*p for o,q,p in x['rec'])
    _n=PESSOAS.get((x['data'],x['t']))
    if _n:
        _v=x['maq']+x['din']+x['desp']+x['troco']; _t=_v+x['areceber']
        _f=lambda v:'R$ '+f'{v:,.2f}'.replace(',','X').replace('.',',').replace('X','.')
        x['notas']=(x['notas']+' · ' if x['notas'] else '')+f"Ticket médio provisório: {_f(_t/_n)} por pessoa (venda {_f(_v)} + a receber {_f(x['areceber'])} = {_f(_t)} ÷ {_n} pessoas {PESSOAS_ORIG.get((x['data'],x['t']),'da ficha')})"
    x['total']=x['venda']  # 20/12: receita = só o que entrou (máquinas + espécie); a receber e campo LORI ficam à parte
    x['itens']=sum(v for _,v in x['equipe'])+sum(v for _,v in x['outras'])
# um painel por mês (02/01/2027): masseria/index.html = mês mais recente; os anteriores em masseria/AAAA-MM/
import os as _os
MESES=sorted({x['data'][:7] for x in TS}); ULT_MES=MESES[-1]
MES=_os.environ.get('MES') or ULT_MES; ATUAL=(MES==ULT_MES)
TS=[x for x in TS if x['data'].startswith(MES)]
_MN=['Janeiro','Fevereiro','Março','Abril','Maio','Junho','Julho','Agosto','Setembro','Outubro','Novembro','Dezembro']
MES_NOME=f"{_MN[int(MES[5:])-1]} {MES[:4]}"
dias=sorted({x['data'] for x in TS}); DIA={d:[x for x in TS if x['data']==d] for d in dias}
comp=[d for d in dias if len(DIA[d])>=2]
ORD={'Almoço':0,'Tarde':1,'Jantar':2}
ABV={'Almoço':'alm.','Tarde':'tar.','Jantar':'jan.'}
S=lambda k,L=TS: sum(x[k] for x in L)
tot=S('total'); venda=S('venda'); arec=S('areceber'); lori=S('lori')
alm=[x for x in TS if x['t']=='Almoço']; jan=[x for x in TS if x['t']=='Jantar']
ta,tj=S('total',alm),S('total',jan)
dtot={d:S('total',DIA[d]) for d in dias}; melhor=max(dtot,key=dtot.get)
last=dias[-1]; L=DIA[last]
# adquirentes
athos=S('athos'); pagb=S('pagbank'); esp=S('esp')
rk=sorted([('Athos Pay (Confrapag)',athos),('Espécie',esp),('A receber (vouchers)',arec),('PagBank',pagb),('Campo LORI da ficha',lori)],key=lambda x:-x[1])
deb=S('deb')+sum((x['pag'] or {}).get('deb',0) for x in TS); cred=S('cred')+sum((x['pag'] or {}).get('cred',0) for x in TS); pix=S('pix')+sum((x['pag'] or {}).get('pix',0) for x in TS)
maq=S('maq')
_ate13=[x for x in TS if x['data']<='2026-12-13']
_c=dict(deb=sum(x['deb'] for x in _ate13)+sum((x['pag'] or {}).get('deb',0) for x in _ate13),cred=sum(x['cred'] for x in _ate13)+sum((x['pag'] or {}).get('cred',0) for x in _ate13),pix=sum(x['pix'] for x in _ate13)+sum((x['pag'] or {}).get('pix',0) for x in _ate13))
_r={k:(PAGE_SPLIT[k]-_c[k] if MES=='2026-12' else 0) for k in _c}; _rt=sum(_r.values())
deb+=_r['deb']; cred+=_r['cred']; pix+=_r['pix']
# a receber
recs=[]; orig=defaultdict(lambda:[0,0])
for x in TS:
    for o,q,p in x['rec']: recs.append((x['data'],x['t'],o,q,q*p)); orig[o][0]+=q; orig[o][1]+=q*p
# despesas
eq=defaultdict(float); cat=defaultdict(float); compras=defaultdict(float)
COMP={'Direto do Campo (hortifrúti)','Prado Supermercado'}
for x in TS:
    for n,v in x['equipe']: eq[n.replace(' (noite)','').replace(' (?)','')]+=v; cat['Equipe (extras e diárias)']+=v
    for n,v in x['outras']:
        if n in COMP: cat['Compras e insumos']+=v; compras[n]+=v
        elif n=='Despesas sem detalhe': cat['Sem detalhe na ficha (03/12 jantar)']+=v
        else: cat['Outros (papelaria, xerox, Das Meninas)']+=v
desp=S('desp'); itens=S('itens')
am_alm=sum(x['amaze'].get('alm',0) for x in TS); am_al=sum(x['amaze'].get('alunos',0) for x in TS); am_st=sum(x['amaze'].get('staff',0) for x in TS)
troco=S('troco'); usd=S('usd')
def bar(lbl,v,mx,em='',top=False):
    return f'<div class="bar{" top" if top else ""}"><div class="bl"><span>{lbl}{f" <em>{em}</em>" if em else ""}</span><b>{m(v)}</b></div><div class="track"><i style="width:{v/mx*100:.1f}%"></i></div></div>'
def turno_card(x):
    mq=f'Athos {m(x["athos"])}'+(f' · PagBank {m(x["pagbank"])}' if x['pagbank'] else '')
    return f'<div class="turno"><div class="th"><b>{x["t"]}</b><span>{x["op"]}</span></div><div><span>Total</span><b>{m(x["total"])}</b></div><div><span>Máquinas</span><span>{mq}</span></div><div><span>Espécie</span><span>{m(x["esp"])}</span></div><div><span>A receber</span><span>{m(x["areceber"]+x["lori"])}</span></div></div>'
falta=[]
for d in dias:
    ts=[x['t'] for x in DIA[d]]
    for t in ('Almoço','Jantar'):
        if t not in ts: falta.append(f'{t.lower()} {dm(d)}')
HOJE='2027-01-02'
falta=[f for f in falta if f!='jantar '+dm(HOJE)]
nt=len(TS)
