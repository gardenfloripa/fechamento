# Painel Costillas (costillas/index.html). Rodar: python3 scripts/gerar_costillas.py && python3 scripts/garantir_caixa.py
# Cada turno entra em T. Regra da receita em dinheiro (auditoria 20/12/2026):
#   espécie = dinheiro que sobrou na gaveta + despesas pagas com o dinheiro do caixa (+ troco/dólar como a ficha somou).
#   O script para com erro se a venda e o total não baterem com a ficha, e se as despesas da lateral não baterem com a linha DESPESAS.
# Painel Costillas v2 — dezembro/2026. Fonte: valores escritos à caneta nas fichas + comprovantes das adquirentes.
from datetime import date

# maquina: (nome, débito, crédito, pix, voucher-cartão) ; esp: (dinheiro, despesas, troco, dólar somado em R$)
# rec: [(origem, qtd, valor)] ; eq: [(nome, valor)] ; comp: [(item, valor)] ; com: comissões ; out: [(item, valor)]
# amaze: (vouchers, staff) — 24/12: Robson confirmou que o 2º número é staff (R$ 35) ; usd_fora: US$ anotado fora das somas ; grupos: texto ; comprovante: texto ou None
T=[
dict(d="2026-12-01",t="Almoço",op="João Victor",maq=[("Sicredi",1415.71,2134.86,526.82,0)],esp=(100,515,0,0),
 rec=[],eq=[("Pedro",120),("Ryan",150),("Emanuel",120),("Gabriel",120)],comp=[],com=0,out=[("Papelaria",5)],amaze=(0,0),
 grupos="",ficha=(4692.39,4692.39)),
dict(d="2026-12-01",t="Jantar",op="Genésio",maq=[("Sicredi",35,660,1514,0)],esp=(1900,415,0,0),
 rec=[("Nice Trip",1,50),("Voucher Costillas",7,350)],eq=[("Despesas da ficha",415)],comp=[],com=0,out=[],amaze=(15,0),
 grupos="Travel Group 38 × R$ 50 = R$ 1.900 pago em dinheiro",ficha=(4524,4924)),
dict(d="2026-12-02",t="Almoço",op="Daniel",maq=[("Sicredi",1540.36,3188.78,242.69,130.10)],esp=(400,490,0,0),
 rec=[],eq=[("Despesas da ficha",490)],comp=[],com=0,out=[],amaze=(0,0),grupos="",ficha=(5991.93,5991.93),nota="Troco + R$ 63,50 anotado e não somado"),
dict(d="2026-12-02",t="Jantar",op="Rodrigo",maq=[("Sicredi",347,4146,2286,0)],esp=(0,654.83,0,0),usd=1800,
 rec=[],eq=[("Despesas da ficha",654.83)],comp=[],com=0,out=[],amaze=(15,0),grupos="Agência comprou 200 vouchers × US$ 9 = US$ 1.800",ficha=(7433.83,None),comprovante="Clover R$ 6.779,00 ✓"),
dict(d="2026-12-03",t="Almoço",op="João Victor",maq=[("Sicredi",1829.10,3151.20,509.31,130)],esp=(300,645,0,0),
 rec=[],eq=[("Despesas da ficha",645)],comp=[],com=0,out=[],amaze=(0,0),grupos="",ficha=(6564.61,6564.61),nota="Ficha escreveu venda e total de R$ 6.434,61, sem o voucher-refeição de R$ 130 que está no subtotal Sicredi"),
dict(d="2026-12-03",t="Jantar",op="Genésio",maq=[("Sicredi",150,1179,1376.07,0)],esp=(0,535.66,0,0),
 rec=[("Voucher Costillas",2,100)],eq=[("Despesas da ficha",535.66)],comp=[],com=0,out=[],amaze=(0,0),grupos="",ficha=(3240.73,3340.73)),
dict(d="2026-12-04",t="Almoço",op="João Victor",maq=[("Sicredi",1011.68,2904.08,572.63,0)],esp=(300,485,59,0),
 rec=[],eq=[("Despesas da ficha",485)],comp=[],com=0,out=[],amaze=(0,0),grupos="",ficha=(5332.39,5332.39)),
dict(d="2026-12-04",t="Jantar",op="Genésio",maq=[("PagBank",296,2991,2431,0)],esp=(200,884.29,0,715.50),
 rec=[],eq=[("Despesas da ficha",884.29)],comp=[],com=0,out=[],amaze=(16,0),grupos="EGA 15 pax × US$ 9 = US$ 135 (pago) · Moderninha",ficha=(7517.79,7517.79)),
dict(d="2026-12-05",t="Almoço",op="João Victor",maq=[("PagBank",1914.44,3405.56,1396.89,0),("Sicredi",0,0,0,70)],esp=(100,905,0,0),lori=4920,
 rec=[],eq=[("Emanuel",120),("Gabriel",120),("Ryan",150)],comp=[("Das Meninas (utilidades)",90)],com=410,out=[("Estacionamento",15)],amaze=(0,0),
 grupos="Comissão guias R$ 410",ficha=(7791.89,12711.89)),
dict(d="2026-12-05",t="Jantar",op="Genésio",maq=[("PagBank",707,3186,1786,0)],esp=(100,780,0,0),
 rec=[("Voucher Costillas",8,400)],eq=[("Agustín",240),("Isaías",120),("Tomás",150),("Milagros",120),("Ryan",150)],comp=[],com=0,out=[],amaze=(15,0),
 grupos="Agustín 240 = dias 02 e 05/12",ficha=(6559,6959)),
dict(d="2026-12-06",t="Almoço",op="João Victor",maq=[("PagBank",2715.15,3759.20,1435.87,0)],esp=(400,722,0,0),
 rec=[],eq=[("Ryan",150),("Pedro",120),("Emanuel",100),("Milagros",100),("Gabriel",100),("Alexandre",100)],comp=[],com=0,out=[("Estacionamento",15),("Prado",37.50)],amaze=(120,28),
 grupos="",ficha=(9032.22,9032.22),nota="Itens de despesa somam R$ 722,50; ficha diz R$ 722,00"),
dict(d="2026-12-06",t="Jantar",op="Rodrigo",maq=[("Sicredi",460,1710.30,2816,0)],esp=(0,710.79,0,0),usd=1785,
 rec=[("Voucher Costillas",6,300),("Funtour",13,650),("Voucher (2 × 50)",2,100)],
 eq=[("Churrasqueiro (nome ilegível)",150),("Ryan",150),("Agustín",120),("Martín",120),("Nome ilegível",120)],comp=[("Mercado",50.79)],com=0,out=[],amaze=(62,0),
 grupos="“Pagou 210 voucher · total 1.785” (210 × US$ 8,50) · Amaze 47 + 15 motoristas",ficha=(5697.09,6747.09),comprovante="Clover R$ 4.986,30 ✓",
 nota="Ficha impressa da Masseria; cancelamento R$ 35"),
dict(d="2026-12-07",t="Almoço",op="João Victor",maq=[("Sicredi",2226.19,4305.62,744.26,0)],esp=(2750,1067,248,0),
 rec=[("Sem origem anotada",None,800)],eq=[("Pedro",120),("Emanuel",140),("Milagros",260),("Gabriel",140),("Ryan",150),("Alexandre",140)],
 comp=[("Papelaria",30),("Padaria",47),("Das Meninas (utilidades)",40)],com=0,out=[],amaze=(127,0),grupos="",ficha=(11341.07,12141.07)),
dict(d="2026-12-07",t="Jantar",op="Genésio",maq=[("Sicredi",6,3200.74,2792,0)],esp=(0,1238,0,583),
 rec=[("Sem origem anotada",None,2700)],eq=[("Isaías",240),("Emanuel",120),("Daniel",240),("Breno",120),("Milagros",120),("Ryan",150),("Tomás",150)],
 comp=[("Padaria",50),("All Beer",48)],com=0,out=[],amaze=(0,0),grupos="EGA 12 pax pago em dólar: US$ 110 × 5,30 = R$ 583 · Isaías 240 = dias 06 e 07/12",ficha=(7819.74,10519.74)),
dict(d="2026-12-08",t="Almoço",op="João Victor",maq=[("Sicredi",1565.81,3221.86,1411.56,0)],esp=(600,998,40,0),
 rec=[],eq=[("Pedro",120),("Ryan",150),("Daniel",120),("Gabriel",120),("Agustín",120),("Genésio",120)],comp=[("All Beer",48)],com=200,out=[],amaze=(185,33),
 grupos="",ficha=(7837.23,7837.23)),
dict(d="2026-12-08",t="Jantar",op="Genésio",maq=[("Sicredi",594,2496,6375,0)],esp=(700,1097.58,0,0),
 rec=[("Voucher Costillas",52,2600),("Nice Trip",2,100)],eq=[("Ryan",150),("Alex Severo",50),("Alexandre",50),("Agustín",120),("Emanuel",120),("Milagros",120),("Daniel",120),("Isaías",120),("Tomás",150)],
 comp=[("Padaria",49.58),("All Beer",48)],com=0,out=[],amaze=(109,0),grupos="Grupo Maurício 55 pax × R$ 50 (pago) · Amaze 93 + 16 assinados",ficha=(11262.58,13962.58)),
dict(d="2026-12-09",t="Almoço",op="Daniel",maq=[("Sicredi",683.90,3980.48,1322.80,0)],esp=(550,516,0,0),
 rec=[],eq=[("Ryan",150),("Pedro",120),("Gabriel",100),("Emanuel",100)],comp=[("All Beer",46)],com=0,out=[],amaze=(173,18),
 grupos="Grupo Maurim 19 × R$ 60 (pago) · Grupo Vipmar 20 pax + 3",ficha=(7053.18,None)),
dict(d="2026-12-09",t="Jantar",op="Rodrigo",maq=[("Sicredi",448,871,1923,0)],esp=(0,1112.45,0,0),
 rec=[("Voucher Costillas",37,1850),("Funtour",13,650)],
 eq=[("Ryan",150),("Churrasqueiro (nome ilegível)",150),("Daniel",120),("Martín",120),("Nome ilegível",120),("Nome ilegível",120),("Nome ilegível",120),("Nome ilegível",120)],
 comp=[("Mercado (pão e óleo)",92.45)],com=0,out=[],amaze=(91,0),grupos="Amaze 89 + 2 assinados",ficha=(4354.45,6854.45),
 comprovante="Clover R$ 3.242,00 ✓",nota="Cancelamento R$ 136"),
dict(d="2026-12-10",t="Almoço",op="João Victor",maq=[("Sicredi",1888.11,3780.09,683.68,148.33)],esp=(0,583,0,0),
 rec=[("Via Brasil",20,1200),("CDGA",14,840)],eq=[("Pedro",120),("Gabriel",120)],comp=[("All Beer",328)],com=0,out=[("Estacionamento",15)],amaze=(153,23),
 grupos="",ficha=(7083.21,9123.21)),
dict(d="2026-12-10",t="Jantar",op="Genésio",maq=[("Sicredi",330,1898,2086.38,0)],esp=(0,330,0,0),
 rec=[("Voucher Costillas",39,1950),("Funtour",12,600)],eq=[("Milagros",120),("Isaías",120)],comp=[("All Beer",90)],com=0,out=[],amaze=(84,0),
 grupos="Funtour 12 pax sem voucher",ficha=(4644.38,7194.38)),
dict(d="2026-12-11",t="Almoço",op="João Victor",maq=[("Sicredi",2480.76,3766.06,1059.92,26.31)],esp=(0,1353,104,0),
 rec=[("Vipmar",19,1140)],eq=[("Gabriel",140),("Milagros",240),("Emanuel",120),("Pedro",120),("Alexandre",240),("Genésio",120),("Daniel",120)],
 comp=[("All Beer",238)],com=0,out=[("Estacionamento",15)],amaze=(168,45),grupos="Vipmar 19 pax assinado",ficha=(8790.05,9930.05)),
dict(d="2026-12-11",t="Jantar",op="Genésio",maq=[("PagBank",85,2228,1259,0)],esp=(900,978.99,0,0),usd=200,
 rec=[("Voucher Costillas",33,1650)],eq=[("Ryan",300),("Isaías",120),("Milagros",120),("Emanuel",120),("Daniel",120),("Breno",120)],
 comp=[("Padaria",18.89),("All Beer",60)],com=0,out=[],amaze=(37,0),grupos="EGA 12 pax (pago) · Grupo 20 pax × R$ 60 (pago)",ficha=(5450.99,7100.99),
 nota="Itens de despesa somam R$ 978,89; ficha diz R$ 978,99"),
dict(d="2026-12-12",t="Jantar",op="Genésio",maq=[("PagBank",475,475,1185,0)],esp=(150,534,0,0),
 rec=[("Voucher Costillas",12,600)],eq=[("Isaías",120),("Daniel",120),("Milagros",120),("Tomás",150)],comp=[("All Beer",24)],com=0,out=[],amaze=(35,0),
 grupos="",ficha=(2819,3419)),
dict(d="2026-12-13",t="Almoço",op="João Victor",maq=[("PagBank",1482.05,2493.47,1196.82,0),("Sicredi",0,0,0,200)],esp=(200,964,0,0),
 rec=[],eq=[("Pedro",120),("Ryan",300),("Alexandre",120),("Milagros",120),("Gabriel",160)],comp=[("All Beer",144)],com=0,out=[],amaze=(120,28),
 grupos="",ficha=(6536.34,6536.34)),
dict(d="2026-12-13",t="Jantar",op="Genésio",maq=[("Sicredi",531,261,1634,0),("PagBank",0,220,0,0)],esp=(450,780,0,0),
 rec=[("Voucher Costillas",6,300)],eq=[("Breno",120),("Milagros",120),("Daniel",120),("Emanuel",120),("Tomás",300)],comp=[],com=0,out=[],amaze=(59,0),
 grupos="Tomás 300 = dias 07 e 13/12",ficha=(3876,4176)),
dict(d="2026-12-12",t="Almoço",op="João Victor",maq=[("PagBank",1750.95,2730.03,2314.54,0),("Sicredi",0,0,0,200)],esp=(50,411,0,0),
 rec=[("Los Amigos",35,1750)],eq=[("Milagros",100),("Emanuel",100),("Gabriel",100)],comp=[("All Beer",96)],com=0,out=[("Estacionamento",15)],amaze=(168,52),
 grupos="Los Amigos 35 pax (assinado)",ficha=(7456.52,9206.52),nota="Ficha escreveu venda R$ 7.256,52 e total R$ 9.006,52, sem o voucher-refeição de R$ 200 do Sicredi"),
dict(d="2026-12-14",t="Almoço",op="João Victor",maq=[("Athos Pay",726.70,1215.32,273.55,0),("Athos Pay",901.60,1236.65,819.60,0)],esp=(250,870,257,0),
 rec=[],eq=[("Pedro",120),("Alexandre",120),("Ryan",150),("Nakia",120),("Rafael",120),("Gabriel",120),("Ricardo",120)],comp=[],com=0,out=[],amaze=(108,31),
 grupos="Vipmar 103 pax (assinado) · Pousada Gaivotas 3 pax (assinado) · 36 Food voucher futsal — sem valor na ficha",ficha=(6550.42,None)),
dict(d="2026-12-14",t="Jantar",op="João Victor",maq=[("Athos Pay",553,1563,1485,0)],esp=(50,630,0,0),
 rec=[],eq=[("Amanda",120),("Nakia",120),("Cláudio",120),("Cubano",120),("Tomás",150)],comp=[],com=0,out=[],amaze=(68,0),
 grupos="150 vouchers futsal — sem valor na ficha",ficha=(4281,4281)),
dict(d="2026-12-15",t="Almoço",op="João Victor",maq=[("Athos Pay",1318.93,3161.14,1357.93,0),("Sicredi",0,0,0,74)],esp=(50,525,0,0),
 rec=[],eq=[("Pedro",120),("Rafael",120),("Gabriel",120),("Ryan",150)],comp=[],com=0,out=[("Estacionamento",15)],amaze=(115,0),
 grupos="125 vouchers futsal — sem valor na ficha",ficha=(6487,6487),nota="Venda escrita R$ 6.485,00; a soma é R$ 6.487,00"),
dict(d="2026-12-15",t="Jantar",op="João Victor",maq=[("Athos Pay",506,1710.63,1543,0)],esp=(150,1415,0,0),
 rec=[("Voucher Costillas",33,1650),("Nice Trip",5,250)],eq=[("Felipe",240),("Isaías",240),("Milagros",240),("Cláudio",120),("Alexandre",120),("Ryan",150),("Nakia",240)],comp=[("Gelo",45),("Chaveiro",20)],com=0,out=[],amaze=(57,0),
 grupos="",ficha=(5324.63,7224.63),nota="Ficha escreveu venda e total R$ 5.324,00 (crédito sem os R$ 0,63) e deixou a pendência em branco, com 33 vouchers Costillas e 5 Nice Trip anotados"),
dict(d="2026-12-16",t="Almoço",op="Daniel",maq=[("Athos Pay",2248.85,3393.40,1989.81,0)],esp=(150,683,0,0),
 rec=[],eq=[("Milagros",120),("Rafael",120),("Ryan",150),("Felipe",120),("Pedro",120)],comp=[("Dom Mimos",48),("Papelaria",5)],com=0,out=[],amaze=(126,55),
 grupos="117 vouchers futsal — sem valor na ficha",ficha=(8465.06,None),nota="Bloco Sendo e total geral em branco"),
dict(d="2026-12-16",t="Jantar",op="Genésio",maq=[("Sicredi",160,1672,1315,0)],esp=(0,743,0,0),
 rec=[("Voucher Costillas",13,650)],eq=[("Alexandre",120),("Isaías",120),("Breno",120),("Anderson",120),("Kailla",120),("Nakia",120)],comp=[("Padaria",23)],com=0,out=[],amaze=(32,0),
 grupos="",ficha=(3890,4540)),
dict(d="2026-12-17",t="Almoço",op="João Victor",maq=[("Sicredi",1779.63,3562.96,2090.72,0)],esp=(0,650,0,0),
 rec=[],eq=[("Nakia",240),("Jefferson",120),("Pedro",120),("Rafael",120)],comp=[],com=0,out=[("VT Access",50)],amaze=(121,45),
 grupos="CREA 92 pax (assinado) e 112 vouchers futsal — sem valor na ficha",ficha=(8083.31,8083.31)),
dict(d="2026-12-17",t="Jantar",op="João Victor",maq=[("Sicredi",735,2678,562,0)],esp=(450,820,0,0),
 rec=[("Nice Trip",5,250)],eq=[("Aline",120),("Cláudio",240),("Isaías",120),("Jennifer",120),("Franco",100),("Genésio",120)],comp=[],com=0,out=[],amaze=(19,0),
 grupos="",ficha=(5245,5495),nota="5 Nice Trip anotados sem valor na ficha; lançados a R$ 50 (preço até 15/12; na ficha nova é R$ 55)"),
dict(d="2026-12-18",t="Almoço",op="João Victor",maq=[("Sicredi",1565.16,3586.48,705.70,0)],esp=(0,460,0,0),
 rec=[("Amaze",63,3465),("Voucher Futsal",74,4070)],eq=[("Pedro",120),("Gabriel",120),("Nakia",100),("Luz",120)],comp=[],com=0,out=[],amaze=(63,0),
 grupos="Ficha nova: vouchers a R$ 55",ficha=(6317.34,13852.34),nota="Subtotal Sicredi escrito R$ 5.887,34; débito + crédito + PIX somam R$ 5.857,34 (R$ 30 a menos): conferir no comprovante"),
dict(d="2026-12-18",t="Jantar",op="João Victor",maq=[("PagBank",505,1145,2524,0)],esp=(100,690,0,0),
 rec=[("Amaze",51,2805),("Voucher Costillas",9,495)],eq=[("Luz",120),("Ryan",200),("Cláudio",120),("Samuel",150),("Franco",100)],comp=[],com=0,out=[],amaze=(51,0),
 grupos="Ficha nova: vouchers a R$ 55",ficha=(4964,8264),nota="Venda escrita R$ 4.864,00 sem os R$ 100 de dinheiro contado; pela regra (dinheiro + despesas) a venda é R$ 4.964,00"),
dict(d="2026-12-19",t="Almoço",op="João Victor",maq=[("PagBank",2455.79,2609.24,1775.90,0)],esp=(200,1335,0,0),
 rec=[("Amaze",116,6380),("Voucher Futsal",61,3355)],eq=[("Rafael",240),("Gabriel",240),("Tomás",450),("Ryan",150),("Nakia",120),("Ruan",120)],comp=[],com=0,out=[("Estacionamento",15)],amaze=(116,0),
 grupos="Ficha nova: vouchers a R$ 55",ficha=(8375.93,18110.93)),
dict(d="2026-12-19",t="Jantar",op="João Victor",maq=[("PagBank",220,1779,1640,0)],esp=(100,1030,0,0),
 rec=[("Nice Trip",2,110),("Amaze",45,2475),("Voucher Costillas",9,495)],eq=[("Anderson",150),("Nakia",120),("Agustín",120),("Cláudio",120),("Luis",150),("Franco",100),("Luz",120),("Tomás",150)],comp=[],com=0,out=[],amaze=(45,0),
 grupos="Ficha nova: vouchers a R$ 55",ficha=(4769,7849),nota="Venda escrita R$ 4.669,00 sem os R$ 100 de dinheiro contado; pela regra (dinheiro + despesas) a venda é R$ 4.769,00"),
dict(d="2026-12-20",t="Almoço",op="João Victor",maq=[("PagBank",2579.12,2114.98,1792.03,0)],esp=(0,590,-90,0),
 rec=[("Amaze",87,4350)],eq=[("Rafael",120),("Gabriel",100),("Nakia",120),("Randy",100),("Ryan",150)],comp=[],com=0,out=[],amaze=(87,0),
 grupos="Fundo de caixa cobriu R$ 90 das despesas (reposição −R$ 90): fundo ficou em R$ 110",ficha=(6986.13,11336.13),nota="Ficha valorou o Amaze a R$ 50 (R$ 4.350); pelo padrão de R$ 55 são R$ 4.785"),
dict(d="2026-12-20",t="Jantar",op="João Victor",maq=[("Sicredi",30,1289.90,2053,0),("PagBank",0,520,470,0)],esp=(1300,440,0,0),
 rec=[("Amaze",37,2035),("Nice Trip",3,165),("Voucher Costillas",9,495),("Voucher Futsal",6,330)],eq=[("Cláudio",120),("Franco",100),("Tomás",150),("Luis",50)],comp=[("Pão",20)],com=0,out=[],amaze=(37,0),
 grupos="Fundo de caixa do jantar: R$ 110",ficha=(6102.90,9127.90),nota="Ficha valorou o Amaze a R$ 55 (R$ 2.035); o valor é R$ 40"),
dict(d="2026-12-21",t="Almoço",op="João Victor",maq=[("Sicredi",1975,2426.03,1005.38,0)],esp=(0,70,190,0),
 rec=[("Nice Trip",3,165),("Voucher Costillas",6,330),("Amaze",54,2970)],eq=[],comp=[("Chaveiro",20)],com=0,out=[("VT Alessandra",50)],amaze=(54,0),
 grupos="R$ 190 da venda em dinheiro repuseram o fundo de caixa (R$ 110 → R$ 300)",ficha=(5666.41,9131.41),nota="Ficha valorou o Amaze a R$ 55 (R$ 2.970); o valor é R$ 45"),
dict(d="2026-12-21",t="Jantar",op="João Victor",maq=[("Sicredi",931,751,1639,0)],esp=(500,0,-55,0),
 rec=[("Amaze",2,110),("Nice Trip",2,110)],eq=[],comp=[],com=0,out=[],amaze=(2,0),
 grupos="Estorno de fundo −R$ 55: dos R$ 500 contados, R$ 55 eram do fundo de caixa",ficha=(3766,3986),nota="Ficha valorou o Amaze staff a R$ 55; o valor é R$ 45"),
dict(d="2026-12-22",t="Almoço",op="João Victor",maq=[("Sicredi",1615.28,3008.56,2329.81,0)],esp=(350,0,12,0),
 rec=[("Voucher Costillas",6,330)],eq=[],comp=[],com=0,out=[],amaze=(0,0),
 grupos="R$ 12 da venda em dinheiro repuseram o fundo de caixa (reposição +R$ 12)",ficha=(7315.65,7645.65)),
dict(d="2026-12-22",t="Jantar",op="João Victor",maq=[("Athos Pay",100,0,0,0),("Sicredi",510,1960,3078,0)],esp=(2560,40,160,0),
 rec=[("Voucher Costillas",16,880)],eq=[],comp=[("Padaria (pão)",40)],com=0,out=[],amaze=(0,0),
 grupos="R$ 160 da venda em dinheiro repuseram o fundo de caixa (reposição +R$ 160)",ficha=(8408,9288)),
dict(d="2026-12-23",t="Almoço",op="Daniel",maq=[("Sicredi",1599.58,1726.89,1438.68,0)],esp=(550,33,228.75,0),
 rec=[],eq=[],comp=[("Das Meninas (utilidades)",33)],com=0,out=[],amaze=(0,0),
 grupos="R$ 228,75 da venda em dinheiro repuseram o fundo de caixa (R$ 412 → R$ 640)",ficha=(5576.90,5576.90)),
dict(d="2026-12-23",t="Jantar",op="João Victor",maq=[("PagBank",235,2349,1652,0)],esp=(190,0,0,0),
 rec=[("Voucher Costillas",9,495)],eq=[],comp=[],com=0,out=[],amaze=(0,0),
 grupos="Fundo de caixa do jantar: R$ 640",ficha=(4426,4921)),
dict(d="2026-12-25",t="Almoço",op="João Victor",maq=[("PagBank",1774.43,2052.35,2054,0),("Sicredi",0,0,30,37.69)],esp=(550,360,0,0),
 rec=[("Voucher Costillas",5,275)],eq=[("Jefferson",240),("Lisandra",120)],comp=[],com=0,out=[],amaze=(0,0),
 grupos="Jefferson: 2 diárias de extra",ficha=(6858.47,7133.47)),
dict(d="2026-12-24",t="Almoço",op="João Victor",maq=[("PagBank",1815.63,1720.60,544.99,0)],esp=(300,85,0,0),
 rec=[("Voucher Costillas",4,220)],eq=[],comp=[("Gelo",85)],com=0,out=[],amaze=(0,0),
 grupos="",ficha=(4466.22,4686.22)),
dict(d="2026-12-24",t="Jantar",op="João Victor",maq=[("PagBank",2280,4887,3993,0)],esp=(3590,240,0,0),
 rec=[],eq=[("Rafael Cunha",120),("Trindade",120)],comp=[],com=0,out=[],amaze=(0,0),
 grupos="Véspera de Natal",ficha=(14990,14990)),
dict(d="2026-12-25",t="Jantar",op="João Victor",maq=[("PagBank",1013.11,2059,2443,0)],esp=(850,370,0,0),
 rec=[("Voucher Costillas",6,330)],eq=[("Trindade",120),("Samuel",200),("Cláudio",50)],comp=[],com=0,out=[],amaze=(0,0),
 grupos="Natal",ficha=(6735.11,7065.11)),
dict(d="2026-12-26",t="Almoço",op="Daniel",maq=[("PagBank",1148.68,2821.67,1939.59,0)],esp=(750,165,0,0),
 rec=[("Voucher Costillas",3,165)],eq=[("Ryan Santos",150)],comp=[],com=0,out=[("Estacionamento",15)],amaze=(0,0),
 grupos="",ficha=(6824.94,6989.94)),
dict(d="2026-12-26",t="Jantar",op="Genésio",maq=[("PagBank",462,2690,1381,0)],esp=(250,377.97,0,0),
 rec=[("Voucher Costillas",10,550)],eq=[("Trindade",120),("Jhenifer",120),("Celenys",120)],comp=[("Padaria",17.97)],com=0,out=[],amaze=(0,0),
 grupos="",ficha=(5160.97,5710.97),comprovante="PagBank R$ 4.533,00 ✓"),
dict(d="2026-12-27",t="Almoço",op="João Victor",maq=[("PagBank",2884.48,3132.71,1421.77,0)],esp=(450,140,25,0),
 rec=[("Voucher Costillas",4,220)],eq=[("Roy Ezequiel",120)],comp=[],com=0,out=[("Estacionamento",20)],amaze=(0,0),
 grupos="R$ 25 da venda em dinheiro repuseram o fundo de caixa (reposição +R$ 25)",ficha=(8053.96,8273.96)),
dict(d="2026-12-27",t="Jantar",op="João Victor",maq=[("PagBank",1353,1358,2089,0)],esp=(600,240,13,0),
 rec=[("Voucher Costillas",10,550)],eq=[("Rafael Cunha",120),("Trindade",120)],comp=[],com=0,out=[],amaze=(0,0),
 grupos="R$ 13 da venda em dinheiro repuseram o fundo de caixa (reposição +R$ 13)",ficha=(5653,6203)),
dict(d="2026-12-28",t="Almoço",op="João Victor",maq=[("Sicredi",2322.38,2795.28,3565.02,0)],esp=(1100,381,-36,0),
 rec=[],eq=[("Roy Ezequiel",120)],comp=[("Store Beer",160),("Papelaria",53),("Das Meninas (utilidades)",48)],com=0,out=[],amaze=(0,0),
 grupos="Fundo de caixa cobriu R$ 36 das despesas (reposição −R$ 36)",ficha=(10127.68,10127.68)),
dict(d="2026-12-28",t="Jantar",op="João Victor",maq=[("Sicredi",1490,2334,3212.43,0),("PagBank",106,0,0,0)],esp=(1900,120,0,0),usd=400,
 rec=[("Voucher Futsal",38,2090)],eq=[("Nicolas Grilo",120)],comp=[],com=0,out=[],amaze=(0,0),
 grupos="EGA 44 pax (sem valor na ficha)",ficha=(9162.43,11252.43),
 nota="Ficha escreveu subtotal Sicredi R$ 7.226,43 (débito + crédito + PIX = R$ 7.036,43) e venda R$ 9.352,43; dólar convertido R$ 2.064,00 (US$ 400) anotado e não somado; Food Voucher (FAB) lançado como Voucher Futsal"),
dict(d="2026-12-29",t="Almoço",op="João Victor",maq=[("Sicredi",1251.51,2502.40,2785.60,89.97)],esp=(7750,290,133,0),
 rec=[("Voucher Futsal",4,220)],eq=[("Genésio (garçom)",150),("Roy Bautista",120)],comp=[],com=0,out=[("Estacionamento",20)],amaze=(0,0),
 grupos="R$ 133 da venda em dinheiro repuseram o fundo de caixa (reposição +R$ 133)",ficha=(14802.48,15022.48),
 nota="Dinheiro contado R$ 7.750,00 confirmado pelo Robson em 30/12 (Comanda 10 tem só R$ 355,33 em dinheiro); Food Voucher lançado como Voucher Futsal"),
dict(d="2026-12-29",t="Jantar",op="João Victor",maq=[("Sicredi",771,2932,5085,0)],esp=(1250,600,-110,0),
 rec=[("Voucher Beggia",23,1265),("Voucher Futsal",37,2035),("Operadora 360",13,715)],eq=[("Paulo (cozinha)",120),("Agustín",120),("Juan",120),("Jonas",120),("Mateus",120)],comp=[],com=0,out=[],amaze=(0,0),
 grupos="Fundo de caixa cobriu R$ 110 das despesas (reposição −R$ 110)",ficha=(10528,14543),
 nota="Food Voucher lançado como Voucher Futsal; OP 360 lançado como Operadora 360"),
dict(d="2026-12-30",t="Jantar",op="João Victor",maq=[("PagBank",772,3850.50,4311.50,0)],esp=(3400,631,50,0),
 rec=[("Voucher Costillas",2,110),("Voucher Beggia",20,1100),("Voucher Futsal",62,3410)],eq=[("Celenys (fogo)",240),("Mateus P.",240),("Juan",100)],comp=[("Padaria",51)],com=0,out=[],amaze=(0,0),
 grupos="R$ 50 da venda em dinheiro repuseram o fundo de caixa (reposição +R$ 50)",ficha=(13015,17635),
 nota="Food Voucher lançado como Voucher Futsal"),
dict(d="2026-12-30",t="Almoço",op="João Victor",maq=[("Sicredi",0,0,0,143.53),("PagBank",2152.20,3870.45,1409.03,0)],esp=(500,32,64,0),
 rec=[("Voucher Futsal",4,210),("Voucher Costillas",2,110)],eq=[],comp=[("Chaveiro",12)],com=0,out=[("Estacionamento",20)],amaze=(0,0),
 grupos="R$ 64 da venda em dinheiro repuseram o fundo de caixa (reposição +R$ 64)",ficha=(8171.21,8491.21),
 nota="Segunda máquina sem nome na ficha, lançada como PagBank; Food Voucher lançado como Voucher Futsal (ficha valorou os 4 em R$ 210)"),
dict(d="2026-12-31",t="Almoço",op="João Victor",maq=[("PagBank",2786.99,3177.74,2235.35,0)],esp=(1900,140,0,0),
 rec=[("Voucher Costillas",2,110),("Voucher Futsal",13,715),("Voucher Beggia",5,275)],eq=[("Roy Bautista",120)],comp=[],com=0,out=[("Estacionamento",20)],amaze=(0,0),
 grupos="",ficha=(10240.08,11340.08),nota="Food Voucher lançado como Voucher Futsal"),
dict(d="2026-12-31",t="Jantar",op="João Victor",maq=[("Sicredi",0,1116,0,0),("PagBank",1992,4359,4143,0)],esp=(1050,120,0,0),
 rec=[],eq=[("Jonas",120)],comp=[],com=0,out=[],amaze=(0,0),
 grupos="",ficha=(12780,12780),
 nota="Réveillon · a ficha escreveu venda R$ 25.880,00 somando R$ 13.100,00 de PIX recebido fora do caixa (campo informativo, não soma ao caixa); lançado aqui só o caixa: máquinas R$ 11.610,00 + espécie R$ 1.170,00"),
dict(d="2027-01-01",t="Almoço",op="João Victor",maq=[("Sicredi",0,166,90,0),("PagBank",7619.51,11362.40,8256.17,0)],esp=(4250,230,0,0),
 rec=[("Voucher Costillas",2,110),("Voucher Futsal",18,990),("Voucher Beggia",5,275)],eq=[("Wesley",150)],comp=[("Store Beer",80)],com=0,out=[],amaze=(0,0),
 grupos="",ficha=(31974.08,33349.08),nota="Food Voucher lançado como Voucher Futsal"),
dict(d="2027-01-01",t="Jantar",op="João Victor",maq=[("PagBank",1614.90,3633,2713,0)],esp=(1400,450,0,2120),usd=0,
 rec=[("Voucher Futsal",41,2255),("Voucher Costillas",2,110),("Voucher Beggia",13,715)],eq=[("Ricardo",200),("Luis Fernando",200)],comp=[("Padaria",50)],com=0,out=[],amaze=(0,0),
 grupos="US$ 400 recebidos e somados na venda convertidos em R$ 2.120,00 (R$ 5,30)",ficha=(11930.90,15010.90),
 nota="Food Voucher lançado como Voucher Futsal"),
]

# ---------- cálculos e conferência ----------
for r in T:
    r.setdefault("lori",0); r.setdefault("usd",0); r.setdefault("comprovante",None); r.setdefault("nota","")
    r["maq_tot"]=round(sum(sum(m[1:]) for m in r["maq"]),2)
    r["esp_tot"]=round(sum(r["esp"]),2)
    r["venda"]=round(r["maq_tot"]+r["esp_tot"],2)
    r["pend"]=round(sum(x[2] for x in r["rec"]),2)
    r["total"]=round(r["venda"]+r["pend"]+r["lori"],2)
    r["eq_t"]=round(sum(v for _,v in r["eq"]),2); r["comp_t"]=round(sum(v for _,v in r["comp"]),2); r["out_t"]=round(sum(v for _,v in r["out"]),2)
    r["desp_items"]=round(r["eq_t"]+r["comp_t"]+r["com"]+r["out_t"],2)
    v,t=r["ficha"]
    assert abs(r["venda"]-v)<0.005,(r["d"],r["t"],r["venda"],v)
    if t: assert abs(r["total"]-t)<0.005,(r["d"],r["t"],r["total"],t)
    tol=0.51 if r["nota"].startswith("Itens") else 0.005
    assert abs(r["desp_items"]-r["esp"][1])<tol,(r["d"],r["t"],r["desp_items"],r["esp"][1])

# ---------- voucher a R$ 55 (padrão de dezembro e de todo o verão, definido pelo Robson em 20/12/2026) ----------
# Vale para Voucher Costillas, Nice Trip, voucher sem origem, Amaze (vouchers/staff; alunos pagantes pagam na hora) e futsal.
# Grupos com preço por pessoa (Funtour, Via Brasil, CDGA, Vipmar, Los Amigos) mantêm o valor da ficha.
VOUCHER=55
AMAZE=40  # 21/12: voucher Amaze a R$ 40; demais vouchers a R$ 55
AMAZE_STAFF=35  # 24/12: o 2º número da tupla amaze é staff (confirmado pelo Robson)
VOUCHERS={"Voucher Costillas","Nice Trip","Voucher (origem não anotada)","Amaze","Voucher Futsal"}
FUTSAL={("2026-12-14","Almoço"):36,("2026-12-14","Jantar"):150,("2026-12-15","Almoço"):125,("2026-12-16","Almoço"):117,("2026-12-17","Almoço"):112}
for r in T:
    rec=[(("Voucher (origem não anotada)" if o.startswith("Voucher (2") else o),q,v) for o,q,v in r["rec"]]
    rec=[(o,q,round(q*(AMAZE if o=="Amaze" else VOUCHER),2)) if o in VOUCHERS and q else (o,q,v) for o,q,v in rec]
    nomes={o for o,_,_ in rec}
    if r["amaze"][0] and "Amaze" not in nomes: rec.append(("Amaze",r["amaze"][0],round(r["amaze"][0]*AMAZE,2)))
    if r["amaze"][1] and "Amaze staff" not in nomes: rec.append(("Amaze staff",r["amaze"][1],round(r["amaze"][1]*AMAZE_STAFF,2)))
    f=FUTSAL.get((r["d"],r["t"]))
    if f and "Voucher Futsal" not in nomes: rec.append(("Voucher Futsal",f,round(f*VOUCHER,2)))
    r["rec"]=rec
    r["pend"]=round(sum(x[2] for x in rec),2)
    r["total"]=round(r["venda"],2)  # 20/12: receita = só o que entrou; a receber e campo LORI à parte

# ---------- mês do painel (jan/2027: um painel por mês) ----------
# costillas/index.html = mês mais recente; meses anteriores em costillas/AAAA-MM/index.html
import os, subprocess, sys
TODOS=T
ULT_MES=max(r["d"][:7] for r in TODOS)
MES=os.environ.get("MES") or ULT_MES
ATUAL=(MES==ULT_MES)
T=[r for r in TODOS if r["d"].startswith(MES)]
_MN=["Janeiro","Fevereiro","Março","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"]
MES_NOME=f"{_MN[int(MES[5:])-1]} {MES[:4]}"; MES_MIN=_MN[int(MES[5:])-1].lower()
P="../" if ATUAL else "../../"
OUTROS=sorted({r["d"][:7] for r in TODOS}-{MES},reverse=True)
DEZ=(MES=="2026-12")

def brl(v,c=True):
    s=f"{v:,.2f}" if c else f"{v:,.0f}"
    return "R$ "+s.replace(",","X").replace(".",",").replace("X",".")
def num(v): return f"{v:,}".replace(",",".")
def dm(d): return d[8:10]+"/"+d[5:7]
DS=["seg","ter","qua","qui","sex","sáb","dom"]
def sem(d): y,m,dd=map(int,d.split("-")); return DS[date(y,m,dd).weekday()]
S=lambda k: round(sum(r[k] for r in T),2)

dias={}
for r in T: dias.setdefault(r["d"],{})[r["t"]]=r
completos=[d for d,v in dias.items() if len(v)==2]
ult=max(dias); ontem=dias[ult]; oT=[ontem[k] for k in ("Almoço","Jantar") if k in ontem]
tot=S("total"); venda=S("venda"); pend=S("pend"); lori=S("lori")
media=(sum(r["total"] for d in completos for r in dias[d].values())/len(completos)) if completos else 0
alm=sum(r["total"] for r in T if r["t"]=="Almoço"); jan=sum(r["total"] for r in T if r["t"]=="Jantar")
n_alm=max(1,sum(1 for r in T if r["t"]=="Almoço")); n_jan=max(1,len(T)-sum(1 for r in T if r["t"]=="Almoço"))

# adquirentes e mix
adq={}; mix=[0,0,0,0]
for r in T:
    for m in r["maq"]:
        adq[m[0]]=adq.get(m[0],0)+sum(m[1:])
        for i in range(4): mix[i]+=m[i+1]
esp_din=sum(r["esp"][0] for r in T); esp_desp=sum(r["esp"][1] for r in T); esp_troco=sum(r["esp"][2] for r in T); esp_usd=sum(r["esp"][3] for r in T)
rank_adq=sorted(list(adq.items())+[("Espécie",S("esp_tot")),("A receber (vouchers e grupos)",pend),("Campo LORI da ficha",lori)],key=lambda x:-x[1])

# a receber
rec={}; rec_q={}; rec_rows=[]
for r in T:
    for o,q,v in r["rec"]:
        rec[o]=rec.get(o,0)+v; rec_q[o]=rec_q.get(o,0)+(q or 0); rec_rows.append((r["d"],r["t"],o,q,v))
rec=sorted(rec.items(),key=lambda x:-x[1])
# equipe por pessoa
pes={}; ileg=0
for r in T:
    for n,v in r["eq"]:
        if "ilegível" in n: ileg+=v
        else: pes[n]=pes.get(n,0)+v
pes=sorted(pes.items(),key=lambda x:(-x[1],x[0]))
eq_t=S("eq_t"); comp_t=S("comp_t"); com_t=S("com"); out_t=S("out_t"); desp_t=round(sum(r["esp"][1] for r in T),2)
fornec={}
for r in T:
    for n,v in r["comp"]:
        k="All Beer" if n=="All Beer" else ("Padaria" if n=="Padaria" else ("Mercado" if n.startswith("Mercado") else n))
        fornec[k]=fornec.get(k,0)+v
fornec=sorted(fornec.items(),key=lambda x:-x[1])
am_v=sum(r["amaze"][0] for r in T); am_a=sum(r["amaze"][1] for r in T)
am_alm=sum(r["amaze"][0] for r in T if r["t"]=="Almoço"); am_jan=am_v-am_alm

# ---------- HTML helpers ----------
def bar(l,v,mx,top=False,sub=""):
    return (f'<div class="bar{" top" if top else ""}"><div class="bl"><span>{l}{f" <em>{sub}</em>" if sub else ""}</span><b>{brl(v)}</b></div>'
            f'<div class="track"><i style="width:{max(v/mx*100,0.8):.1f}%"></i></div></div>')
def card(l,v,s="",cls=""):
    return f'<div class="card {cls}"><span>{l}</span><b>{v}</b>{f"<small>{s}</small>" if s else ""}</div>'
def pct(a,b): return f"{a/b*100:.0f}%"

# ranking dos dias, barras empilhadas almoço/jantar
rk=sorted(dias.items(),key=lambda kv:-sum(r["total"] for r in kv[1].values()))
mxd=sum(r["total"] for r in rk[0][1].values())
def stk(d,v):
    a=v.get("Almoço",{}).get("total",0); j=v.get("Jantar",{}).get("total",0); t=a+j
    return (f'<div class="bar"><div class="bl"><span>{dm(d)} <em>{sem(d)}{"" if len(v)==2 else " · só almoço"}</em></span><b>{brl(t)}</b></div>'
            f'<div class="track stk"><i class="a" style="width:{a/mxd*100:.1f}%"></i><i class="j" style="width:{j/mxd*100:.1f}%"></i></div></div>')

def turno_box(r):
    maq=" + ".join(f"{m[0]} {brl(sum(m[1:]))}" for m in r["maq"] if sum(m[1:]))
    return (f'<div class="turno"><div class="th"><b>{r["t"]}</b><span>{r["op"]}</span></div>'
            f'<div><span>Total</span><b>{brl(r["total"])}</b></div><div><span>Máquinas</span><span>{maq}</span></div>'
            f'<div><span>Espécie</span><span>{brl(r["esp_tot"])}</span></div><div><span>A receber</span><span>{brl(r["pend"]) if r["pend"] else "—"}</span></div></div>')

def obs(r):
    p=[]
    if r["grupos"]: p.append(r["grupos"])
    if r["rec"]: p.append("A receber: "+", ".join(f'{o}{f" {q}" if q else ""} = {brl(v)}' for o,q,v in r["rec"]))
    if r["amaze"][0] or r["amaze"][1]: p.append("Amaze: "+" · ".join(x for x in [f'{r["amaze"][0]} vouchers' if r["amaze"][0] else "", f'{r["amaze"][1]} staff' if r["amaze"][1] else ""] if x))
    p.append("Equipe: "+", ".join(f"{n} {v:.0f}" for n,v in r["eq"]))
    o=[f"{n} {brl(v)}" for n,v in r["comp"]+r["out"]]
    if r["com"]: o.insert(0,f"Comissão {brl(r['com'])}")
    if o: p.append("Outras despesas: "+", ".join(o))
    if r["usd"]: p.append(f'<b>US$ {num(r["usd"])} anotados fora das somas</b>')
    if r["lori"]: p.append(f'<b>Campo LORI: {brl(r["lori"])}</b>')
    if r["comprovante"]: p.append(f'Comprovante: {r["comprovante"]}')
    if r["nota"]: p.append(r["nota"])
    return " · ".join(p)

linhas="".join(
 f'<tr><td>{dm(r["d"])} <em>{sem(r["d"])}</em></td><td>{r["t"]}</td><td>{r["op"]}</td><td>{"/".join(m[0] for m in r["maq"] if sum(m[1:]))}</td>'
 f'<td>{brl(r["venda"])}</td><td>{brl(r["pend"]) if r["pend"] else "—"}</td><td><b>{brl(r["total"])}</b></td></tr>'
 f'<tr class="obs"><td colspan="7"><div>{obs(r)}</div></td></tr>'
 for r in sorted(T,key=lambda r:(r["d"],r["t"]!="Almoço"),reverse=True))

rec_tab="".join(f'<tr><td>{dm(d)} <em>{t[0:3].lower()}.</em></td><td>{o}</td><td>{q if q else "—"}</td><td>{brl(v)}</td></tr>' for d,t,o,q,v in sorted(rec_rows,key=lambda x:(x[2]=="Sem origem anotada",x[0],x[1]!="Almoço")))

usd_total=1785+110+200
conferir=[
 ("alta","US$ 1.785 do jantar de 06/12 fora das contas",
  "A lateral diz “pagou 210 voucher · total 1.785” (210 × US$ 8,50 = US$ 1.785) e o campo dólar tem 1.780. O valor não entrou na venda nem no total, e a R$ 5,30 dá cerca de R$ 9.460. Confirmar se o dinheiro está no cofre e lançar."),
 ("alta","R$ 3.500 a receber sem origem",
  "O almoço de 07/12 tem R$ 800 e o jantar de 07/12 tem R$ 2.700 em pendência, mas a ficha não diz de qual grupo ou voucher. Sem a origem, não dá para cobrar."),
 ("alta","Grupo Vipmar de 09/12 sem valor",
  "O almoço de 09/12 anota “Grupo Vipmar 20 pax + 3”, mas não tem pendência lançada e o bloco “Sendo…” ficou em branco. Em 11/12 o Vipmar (19 pax) entrou como R$ 1.140. Se o de 09/12 também for faturado, faltam cerca de R$ 1.200 a R$ 1.380."),
 ("média","US$ 200 do jantar de 11/12 fora das contas",
  "Está anotado “+ 200 dólares” ao lado do total geral, mas o valor não foi somado. Já em 07/12 os US$ 110 do EGA entraram no dinheiro, convertidos a R$ 5,30. Falta uma regra única para o dólar."),
 ("média","Campo LORI de R$ 4.920 (05/12 almoço)",
  "O valor foi somado ao total geral, como na ficha, mas não está claro o que é: recebimento direto, repasse ou outra coisa."),
 ("média","Troco somado na venda",
  "Nos almoços de 07/12 (R$ 248), 08/12 (R$ 40) e 11/12 (R$ 104), o troco entrou no subtotal de espécie e, portanto, na venda (R$ 392 no total). Se for fundo de caixa, e não venda, sai da conta."),
 ("baixa","Fichas que faltam","O jantar de 01/12 e os dias 02, 03 e 04/12."),
 ("baixa","Comprovantes das máquinas",
  "Só chegaram os da Clover (jantares de 06/12 e 09/12), e os dois batem com a ficha. Para os outros 13 turnos, falta o relatório do Sicredi e do PagBank."),
 ("baixa","Centavos e ficha trocada",
  "As despesas têm diferença de R$ 0,50 no almoço de 06/12 e de R$ 0,10 no jantar de 11/12. O jantar de 06/12 foi fechado na ficha impressa da Masseria."),
]
if not DEZ: conferir=[]
conf_html="".join(f'<li class="{n}"><span class="tag">{n}</span><b>{t}</b><p>{d}</p></li>' for n,t,d in conferir)

sicredi=adq.get("Sicredi",0); pag=adq.get("PagBank",0)
best=rk[0]; best_t=sum(r["total"] for r in best[1].values())
resumo=[
 f"<b>{brl(tot,False)}</b> de receita (o que entrou) em {len(T)} turnos de {MES_MIN}. Fora da receita, ainda há {brl(pend,False)} a receber de vouchers e grupos.",
 (f"O almoço rende mais por turno: {brl(alm/n_alm,False)}, contra {brl(jan/n_jan,False)} no jantar" if alm/n_alm>jan/n_jan else f"O jantar rende mais por turno: {brl(jan/n_jan,False)}, contra {brl(alm/n_alm,False)} no almoço")+f". O melhor dia foi {dm(best[0])} ({sem(best[0])}), com {brl(best_t,False)}.",
 *([] if not DEZ else [f"Primeiro, confirmar os <b>US$ 1.785</b> do jantar de 06/12, que estão fora das contas. Depois, descobrir a origem dos <b>R$ 3.500</b> a receber de 07/12."]),
]


def tb(r):
    maq=" + ".join(f"{m[0]} {brl(sum(m[1:]))}" for m in r["maq"] if sum(m[1:]))
    return (f'<div class="turno"><div class="th"><b>{r["t"]}</b><span>{r["op"]}</span></div>'
            f'<div><span>Máquinas</span><span>{maq}</span></div><div><span>Espécie</span><span>{brl(r["esp_tot"])}</span></div>'
            f'<div><span>A receber</span><span>{brl(r["pend"]) if r["pend"] else "—"}</span></div><div><span>Total</span><b>{brl(r["total"])}</b></div></div>')
def maqcell(r): return "<br>".join(f'{m[0]} {brl(sum(m[1:]))}' for m in r["maq"] if sum(m[1:]))
linhas="".join(
 f'<tr><td>{dm(r["d"])} <em>{sem(r["d"])}</em></td><td>{r["t"]}</td><td>{maqcell(r)}</td><td>{brl(r["esp_tot"])}</td>'
 f'<td>{brl(r["pend"]) if r["pend"] else "—"}</td><td><b>{brl(r["total"])}</b></td></tr>'
 + (f'<tr class="obs"><td colspan="6"><div>'+" · ".join(x for x in [("A receber: "+", ".join(f'{o}{f" {q}" if q else ""} = {brl(v)}' for o,q,v in r["rec"])) if r["rec"] else "", (r["grupos"] if "Fundo de caixa cobriu" in r["grupos"] else "")] if x)+'</div></td></tr>' if (r["rec"] or "Fundo de caixa cobriu" in r["grupos"]) else "")
 for r in sorted(T,key=lambda r:(r["d"],r["t"]!="Almoço"),reverse=True))
STYLE='''<style>.nav{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px}.nav a{color:#fff;text-decoration:none;font-size:12.5px;background:#ffffff14;border:1px solid #ffffff30;border-radius:99px;padding:5px 11px}.nav a:first-child{background:var(--brand);border-color:var(--brand)}
:root{--bg:#f5f1ec;--card:#fff;--ink:#1f1b17;--mut:#70675d;--line:#e7dfd5;--brand:#8f2a1c;--brand2:#cf6a4c;--soft:#f6e6df;--alta:#b42318;--media:#b7791f;--baixa:#5f6b7a}
*{box-sizing:border-box}body{margin:0;font:15px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink);-webkit-text-size-adjust:100%}
header{background:var(--ink);color:#fff;padding:22px 16px 18px}.hw{max-width:920px;margin:0 auto}
.sig{font-size:11px;letter-spacing:1.6px;text-transform:uppercase;color:var(--brand2);font-weight:700}
header h1{margin:4px 0 0;font-size:25px}header p{margin:6px 0 0;color:#d3c9bd;font-size:13px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}.chip{font-size:11.5px;background:#ffffff14;border:1px solid #ffffff26;border-radius:99px;padding:3px 9px;color:#eee}
main{max-width:920px;margin:0 auto;padding:12px}
section{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;margin-bottom:12px}
h2{margin:0 0 12px;font-size:16.5px}h2 small{font-weight:400;color:var(--mut);font-size:12.5px}
.resumo{background:var(--soft);border-color:#ecd0c4}.resumo ol{margin:0;padding-left:20px}.resumo li{margin:6px 0}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}@media(min-width:720px){.grid{grid-template-columns:repeat(4,1fr)}}
.card{background:var(--bg);border-radius:10px;padding:11px 12px}.card span{display:block;font-size:12px;color:var(--mut)}
.card b{display:block;font-size:19px;margin-top:2px;font-variant-numeric:tabular-nums}.card small{display:block;color:var(--mut);font-size:11.5px;margin-top:2px}
.card.hl{background:var(--brand);color:#fff}.card.hl span,.card.hl small{color:#f1d3ca}
.turnos{display:grid;grid-template-columns:1fr;gap:10px;margin-top:10px}@media(min-width:620px){.turnos{grid-template-columns:1fr 1fr}}
.turno{border:1px solid var(--line);border-radius:10px;padding:10px 12px;font-size:13.5px}.turno>div{display:flex;justify-content:space-between;gap:10px;padding:2px 0}
.turno .th{border-bottom:1px solid var(--line);margin-bottom:4px;padding-bottom:5px}.turno .th span{color:var(--mut)}
.bar{margin:11px 0}.bl{display:flex;justify-content:space-between;gap:8px;font-size:13.5px}.bl b{font-variant-numeric:tabular-nums;white-space:nowrap}.bl em{font-style:normal;color:var(--mut);font-size:12px}
.track{height:10px;background:var(--bg);border-radius:6px;margin-top:4px;overflow:hidden;display:flex}.track i{display:block;height:100%;background:var(--brand2)}
.bar.top .track i{background:var(--brand)}.stk i.a{background:#e3a38d}.stk i.j{background:var(--brand)}
.leg{display:flex;gap:14px;font-size:12px;color:var(--mut)}.leg i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:5px;vertical-align:-1px}
.split{display:flex;height:26px;border-radius:8px;overflow:hidden;font-size:11.5px;color:#fff;font-weight:600;margin:6px 0 4px}.split div{display:flex;align-items:center;justify-content:center;white-space:nowrap;overflow:hidden}
.two{display:grid;grid-template-columns:1fr;gap:12px}@media(min-width:720px){.two{grid-template-columns:1fr 1fr}}
table{width:100%;border-collapse:collapse;font-size:12.5px;font-variant-numeric:tabular-nums}th,td{text-align:left;padding:7px 6px;border-bottom:1px solid var(--line);white-space:nowrap}
th{color:var(--mut);font-weight:600;font-size:11px;text-transform:uppercase;letter-spacing:.3px}td em{color:var(--mut);font-style:normal;font-size:11px}
.scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
tr.obs td{white-space:normal;font-size:11.5px;color:var(--mut);padding-top:0;border-bottom:2px solid var(--line)}tr.obs td div{position:sticky;left:6px;max-width:min(860px,calc(100vw - 64px))}tr:has(+tr.obs) td{border-bottom:0}
.conf{list-style:none;margin:0;padding:0}.conf li{border-left:4px solid var(--baixa);background:var(--bg);border-radius:8px;padding:9px 12px;margin:8px 0}
.conf li.alta{border-color:var(--alta)}.conf li.média{border-color:var(--media)}.conf b{font-size:14px}.conf p{margin:3px 0 0;font-size:13px;color:#3d3832}
.tag{display:inline-block;font-size:10px;text-transform:uppercase;letter-spacing:.6px;font-weight:700;color:#fff;background:var(--baixa);border-radius:4px;padding:1px 6px;margin-right:7px;vertical-align:1px}
.alta .tag{background:var(--alta)}.média .tag{background:var(--media)}
.note{font-size:12px;color:var(--mut);margin:10px 0 0}
footer{text-align:center;font-size:11.5px;color:var(--mut);padding:8px 16px 30px}
</style>'''
# ---------- caixa × sistema (espelho do Comanda 10) ----------
# (data, turno): (valor do sistema, detalhe por forma)
ESPELHO={("2026-12-27","Almoço"):(9252.67,"Comanda 10, caixa 09:14–15:53, 104 pagamentos: crédito R$ 3.867,46 · débito R$ 2.919,12 · PIX R$ 1.440,63 · dinheiro R$ 1.025,46"),
 ("2026-12-27","Jantar"):(6181.00,"Comanda 10, caixa 15:53–23:32, 36 pagamentos: crédito R$ 2.242,00 · débito R$ 406,00 · PIX R$ 2.524,00 · dinheiro R$ 1.009,00"),
 ("2026-12-28","Almoço"):(7422.09,"Comanda 10, caixa 10:32–16:13, 118 pagamentos: crédito R$ 3.553,22 · débito R$ 1.456,17 · PIX R$ 2.236,70 · dinheiro R$ 176,00; sem suprimento (fundo) lançado"),
 ("2026-12-29","Almoço"):(7331.01,"Comanda 10, caixa 10:47–15:45, 79 pagamentos: crédito R$ 3.429,96 · débito R$ 1.509,10 · PIX R$ 2.036,62 · dinheiro R$ 355,33; relatório de produtos R$ 7.331,01 (62 buffet livre, 47 buffet kg)"),
 ("2026-12-29","Jantar"):(12699.62,"Comanda 10, caixa 16:03–23:44, 64 pagamentos: crédito R$ 4.727,33 · débito R$ 2.480,10 · PIX R$ 4.191,14 · dinheiro R$ 1.301,05; 62 Voucher Costillas lançados a R$ 0,01"),
 ("2026-12-30","Almoço"):(6806.26,"Comanda 10, caixa 10:47–15:49, 112 pagamentos: crédito R$ 2.852,08 · débito R$ 2.137,08 · PIX R$ 738,07 · dinheiro R$ 1.079,03"),
 ("2026-12-31","Almoço"):(11865.49,"Comanda 10, caixa 10:09–15:47, 169 pagamentos: crédito R$ 5.745,82 · débito R$ 2.764,05 · PIX R$ 2.259,03 · dinheiro R$ 1.096,59"),
 ("2027-01-01","Almoço"):(13538.17,"Comanda 10, caixa 11:04–16:09, 158 pagamentos: crédito R$ 6.062,58 · débito R$ 4.155,63 · PIX R$ 2.978,68 · dinheiro R$ 341,28; relatório de produtos do dia todo R$ 24.746,59"),
 ("2027-01-01","Jantar"):(11188.42,"Comanda 10, caixa 16:09–23:20, 77 pagamentos: crédito R$ 7.059,10 · débito R$ 1.861,04 · PIX R$ 1.794,26 · dinheiro R$ 474,02; 50 Voucher Costillas no dia a R$ 0,01"),
}
def _sd(v): return ("+" if v>0.004 else "−" if v<-0.004 else "")+brl(abs(v))
_es=sorted([r for r in T if (r["d"],r["t"]) in ESPELHO],key=lambda r:(r["d"],r["t"]!="Almoço"),reverse=True)
ESP_HTML=""
if _es:
    _r=""
    for r in _es:
        v,de=ESPELHO[(r["d"],r["t"])]; dd=r["venda"]-v
        cor="#2e7d32" if abs(dd)<0.005 else ("#c62828" if dd<0 else "#e65100")
        _r+=f'<tr><td>{dm(r["d"])} <em>{sem(r["d"])}</em></td><td>{r["t"]}</td><td>{brl(r["venda"])}</td><td>{brl(v)}</td><td><b style="color:{cor}">{_sd(dd)}</b></td></tr><tr class="obs"><td colspan="5"><div>{de}</div></td></tr>'
    _tf=sum(r["venda"] for r in _es); _tv=sum(ESPELHO[(r["d"],r["t"])][0] for r in _es)
    ESP_HTML=f'''<section id="espelho"><h2>Caixa × sistema <small>· ficha × espelho</small></h2><div class="scroll"><table>
<tr><th>Data</th><th>Turno</th><th>Ficha (venda)</th><th>Sistema</th><th>Diferença</th></tr>{_r}
<tr><td colspan="2"><b>Total</b></td><td><b>{brl(_tf)}</b></td><td><b>{brl(_tv)}</b></td><td><b>{_sd(_tf-_tv)}</b></td></tr></table></div>
<p class="note">Ficha = máquinas + espécie, sem o a receber. Sistema = espelho de caixa do Comanda 10. Diferença positiva: a ficha tem mais que o sistema; negativa: o sistema tem mais que a ficha. Vale a ficha. Só os turnos com espelho enviado.</p></section>
'''
H=f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Painel Costillas · {MES_NOME}</title>
STYLE
</head><body>
<header><div class="hw"><nav class="nav"><a href="{P}geral/">← Painel Geral</a><a href="{P}garden/">Garden</a><a href="{P}masseria/">Masseria</a>{"" if ATUAL else f'<a href="../">Mês atual</a>'}{"".join(f'<a href="{("" if ATUAL else "../")}{m}/">{_MN[int(m[5:])-1]} {m[:4]}</a>' for m in OUTROS if m!=ULT_MES)}</nav><div class="sig">NOAH | Método GPS · Operação Blindada</div><h1>Costillas · {MES_NOME}</h1>
<p>Faturamento por adquirente e a receber · fichas de 01/{MES[5:]} a {dm(ult)}</p></div></header>
<main>

<section><h2>Acumulado do mês <small>· 01 a {dm(ult)}</small></h2>
<div class="grid">
{card("Receita (o que entrou)",brl(tot),"máquinas + espécie · a receber à parte","hl")}
{card("Máquinas",brl(sicredi+pag),"Sicredi + PagBank")}
{card("Espécie",brl(S("esp_tot")))}
{card("A receber",brl(pend),"vouchers e grupos")}
</div>
{"" if not DEZ else '''<p class="note"><b>Dólar em caixa:</b> US$ 3.785 recebidos em vouchers de agência, que não estão somados em reais: US$ 1.800 em 02/12, US$ 1.785 em 06/12 e US$ 200 em 11/12. Outros US$ 245 já entraram convertidos na espécie: US$ 135 em 04/12 e US$ 110 em 07/12.</p>'''}</section>

<section><h2>Adquirentes <small>· acumulado do mês</small></h2>
{"".join(bar(l,v,rank_adq[0][1],i==0,pct(v,tot)) for i,(l,v) in enumerate(rank_adq))}
<div class="split" style="margin-top:16px">
<div style="width:{mix[1]/sum(mix)*100:.1f}%;background:var(--brand)">Crédito {pct(mix[1],sum(mix))}</div>
<div style="width:{mix[2]/sum(mix)*100:.1f}%;background:#cf6a4c">PIX {pct(mix[2],sum(mix))}</div>
<div style="width:{mix[0]/sum(mix)*100:.1f}%;background:#e3a38d">Déb. {pct(mix[0],sum(mix))}</div>
<div style="width:{mix[3]/sum(mix)*100:.1f}%;background:#b9ada1"></div></div>
<p class="note">Máquinas: crédito {brl(mix[1])} · PIX {brl(mix[2])} · débito {brl(mix[0])} · voucher-refeição {brl(mix[3])}. A Clover está somada em Sicredi.</p>
</section>

<section><h2>A receber <small>· {brl(pend)}</small></h2>
<div class="two"><div>
{"".join(bar(o,v,rec[0][1],i==0,(f"{rec_q[o]} un./pax" if rec_q[o] else "")) for i,(o,v) in enumerate(rec))}
</div>
<div class="scroll"><table><tr><th>Data</th><th>Origem</th><th>Qtd</th><th>Valor</th></tr>{rec_tab}</table></div></div>
</section>

<section><h2>Último dia · {dm(ult)} <small>({sem(ult)}) · {brl(sum(r["total"] for r in oT))}</small></h2>
<div class="turnos">{"".join(tb(r) for r in oT)}</div>{"".join(f'<p class="note">Ficha do {k.lower()} ainda não chegou.</p>' for k in ("Almoço","Jantar") if k not in ontem)}</section>

{ESP_HTML}<section><h2>Por turno</h2><div class="scroll"><table>
<tr><th>Data</th><th>Turno</th><th>Máquinas</th><th>Espécie</th><th>A receber</th><th>Total</th></tr>
{linhas}</table></div>
<p class="note">Total = só o que entrou: máquinas + espécie. A receber (vouchers e grupos; Amaze a R$ 40 e staff Amaze a R$ 35, demais a R$ 55) {"e o campo LORI de "+brl(lori)+" (05/12) ficam" if lori else "ficam"} fora da receita até entrarem.</p></section>
</main>
<footer>Painel Costillas · NOAH | Método GPS · atualizado em {date.today().strftime("%d/%m/%Y")}</footer>
</body></html>""".replace("STYLE",STYLE)
_out=__import__("pathlib").Path(__file__).resolve().parent.parent.joinpath("costillas",*([] if ATUAL else [MES]),"index.html")
_out.parent.mkdir(parents=True,exist_ok=True)
_out.write_text(H,encoding="utf-8")
if not os.environ.get("MES"):
    for m in OUTROS: subprocess.run([sys.executable,__file__],env={**os.environ,"MES":m},check=True)
