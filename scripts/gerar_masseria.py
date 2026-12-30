# Gera masseria/index.html a partir de scripts/masseria/dados_masseria.py. Depois rode python3 scripts/garantir_caixa.py
import os,sys
AQUI=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(AQUI,'masseria')
exec(open(os.path.join(M,'dados_masseria.py')).read())
head=open(os.path.join(M,'head.html')).read().replace('<title>Painel Costillas · Dezembro 2026</title>','<title>Painel Masseria · Dezembro 2026</title>')
import re
head=re.sub(r'--brand:#[0-9a-f]+;--brand2:#[0-9a-f]+;--soft:#[0-9a-f]+','--brand:#6b1f2e;--brand2:#b8566b;--soft:#f5e4e6',head)
head=head.replace('#cf6a4c','#b8566b').replace('#e3a38d','#dc9aa6').replace('#f1d3ca','#efd0d6').replace('#ecd0c4','#ebcfd4')
mx=rk[0][1]
ro=sorted(orig.items(),key=lambda x:-x[1][1]); mxr=ro[0][1][1]
recs.sort(key=lambda r:(r[0],ORD.get(r[1],9)))
tab=''.join(f'<tr><td>{dm(d)} <em>{ABV.get(t,"jan.")}</em></td><td>{o}</td><td>{q}</td><td>{m(v)}</td></tr>' for d,t,o,q,v in recs)+f'<tr><td>07/12 <em>alm.</em></td><td>Campo LORI</td><td>—</td><td>{m(lori)}</td></tr>'
lt=sum(x['total'] for x in L); falt=[t for t in ('Almoço','Jantar') if t not in [x['t'] for x in L]]
AMAZE_PRECO=None   # preço por voucher Amaze: preencher quando confirmado
amz=[(x['data'],x['t'],sum(x['amaze'].values()),x['amaze']) for x in TS if x['amaze']]
amz_q=sum(q for *_,q,_ in amz)
amz_html=f'''<div class="bar"><div class="bl"><span>Amaze <em>{amz_q} vouchers</em></span><b>{m(amz_q*AMAZE_PRECO) if AMAZE_PRECO else "valor a definir"}</b></div><div class="track"><i style="width:{(amz_q*AMAZE_PRECO/mxr*100 if AMAZE_PRECO else 100):.1f}%;{"" if AMAZE_PRECO else "background:repeating-linear-gradient(45deg,#dc9aa6 0 6px,#f5e4e6 6px 12px)"}"></i></div></div>
<p class="note">Amaze: {sum(a.get("alm",0) for *_,a in amz)} vouchers, {sum(a.get("alunos",0) for *_,a in amz)} alunos e {sum(a.get("staff",0) for *_,a in amz)} staff. No a receber, voucher Amaze (vouchers e alunos) vale R$ 40 e staff Amaze vale R$ 35.</p>'''
if not amz_q: amz_html=''
def lab(a): return ', '.join(f'{v} {"voucher" if k=="alm" else {"alunos":"aluno"}.get(k,k)}{"" if v==1 or k=="staff" else "s"}' for k,v in a.items())
tab+=''.join(f'<tr><td>{dm(d)} <em>{ABV.get(t,"jan.")}</em></td><td>Amaze <em>{lab(a)}</em></td><td>{q}</td><td>{m(q*AMAZE_PRECO) if AMAZE_PRECO else "a definir"}</td></tr>' for d,t,q,a in sorted(amz,key=lambda z:(z[0],z[1]=='Jantar')))
import json
OBS=json.load(open(os.path.join(M,'obs_atual.json')))
def mqs(x): return f'Athos {m(x["athos"])}'+(f'<br>PagBank {m(x["pagbank"])}' if x['pagbank'] else '')
head=head.rstrip('\n')+'\n.nav{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px}.nav a{color:#fff;text-decoration:none;font-size:12.5px;background:#ffffff14;border:1px solid #ffffff30;border-radius:99px;padding:5px 11px}.nav a:first-child{background:var(--brand);border-color:var(--brand)}\n'
P=[head,'</style>\n</head><body>\n' if '</style>' not in head else '</head><body>\n']
P.append(f'''<header><div class="hw"><nav class="nav"><a href="../geral/">← Painel Geral</a><a href="../garden/">Garden</a><a href="../costillas/">Costillas</a><a href="../caixa/masseria-79fe1d/">Caixa e recibos</a></nav><div class="sig">NOAH | Método GPS · Operação Blindada</div><h1>Masseria · Dezembro 2026</h1>
<p>Faturamento por adquirente e a receber · fichas de {dm(dias[0])} a {dm(last)}</p></div></header>
<main>

<section><h2>Acumulado do mês <small>· {dias[0][8:10]} a {dm(last)}</small></h2>
<div class="grid">
<div class="card hl"><span>Receita (o que entrou)</span><b>{m(tot)}</b><small>máquinas + espécie · a receber à parte</small></div>
<div class="card "><span>Máquinas</span><b>{m(maq)}</b><small>Athos Pay + PagBank</small></div>
<div class="card "><span>Espécie</span><b>{m(esp)}</b></div>
<div class="card "><span>A receber</span><b>{m(arec+lori)}</b><small>vouchers e campo LORI</small></div>
</div></section>

<section><h2>Adquirentes <small>· acumulado do mês</small></h2>
{"".join(bar(n,v,mx,pc(v/tot*100),i==0) for i,(n,v) in enumerate(rk))}
<div class="split" style="margin-top:16px">
<div style="width:{pix/maq*100:.1f}%;background:var(--brand)">PIX {pc(pix/maq*100)}</div>
<div style="width:{cred/maq*100:.1f}%;background:#b8566b">Crédito {pc(cred/maq*100)}</div>
<div style="width:{deb/maq*100:.1f}%;background:#dc9aa6">Déb. {pc(deb/maq*100)}</div></div>
<p class="note">Máquinas: PIX {m(pix)} · crédito {m(cred)} · débito {m(deb)}. Athos Pay = terminais 16348 e 15746. A PagBank (máquina em nome do Lori) aparece em: {', '.join(dm(x['data'])+' '+x['t'].lower() for x in sorted(TS,key=lambda x:(x['data'],x['t']!='Almoço')) if x['pagbank'])}.</p>
</section>

<section><h2>A receber <small>· {m(arec+lori)}{(' + '+str(amz_q)+' alunos Amaze a confirmar') if amz_q else ''}</small></h2>
<div class="two"><div>
{"".join(bar(o,v,mxr,f"{q} un./pax",i==0) for i,(o,(q,v)) in enumerate(ro))}
{bar("Campo LORI da ficha",lori,mxr,"07/12")}
{amz_html}
</div>
<div class="scroll"><table><tr><th>Data</th><th>Origem</th><th>Qtd</th><th>Valor</th></tr>{tab}</table></div></div>
</section>
''')
def sd(d): return ('+' if d>0 else '−')+m(abs(d)) if abs(d)>=0.005 else 'bate'
def espc(x):
    e=ESPELHO.get((x['data'],x['t']))
    if not e: return ''
    d=x['total']-e[0]; cor='#2e7d32' if abs(d)<0.005 else ('#c62828' if d<0 else '#e65100')
    return f'<div><span>Sistema</span><span>{m(e[0])} · <b style="color:{cor}">{sd(d)}</b></span></div>'
def tkm(x):
    n=PESSOAS.get((x['data'],x['t']))
    if not n: return ''
    v=(x['total']+x['areceber'])/n
    return f'<div><span>Ticket médio</span><b>{m(v)}</b></div><div><span></span><span style="font-size:.8em;opacity:.7">venda + a receber ÷ {n} pessoas (provisório)</span></div>'
ult=''.join(f'<div class="turno"><div class="th"><b>{x["t"]}</b><span>{x["op"]}</span></div><div><span>Máquinas</span><span>{mqs(x).replace("<br>"," · ")}</span></div><div><span>Espécie</span><span>{m(x["esp"])}</span></div><div><span>A receber</span><span>{m(x["areceber"]+x["lori"]) if x["areceber"]+x["lori"] else "—"}</span></div><div><span>Total</span><b>{m(x["total"])}</b></div>{espc(x)}{tkm(x)}</div>' for x in sorted(L,key=lambda x:x['t']!='Almoço'))
ult+=''.join(f'<div class="turno"><div class="th"><b>{t}</b><span>—</span></div><div><span>{"Ainda não fechou" if last==HOJE else "Ficha não chegou"}</span></div></div>' for t in falt)
_es=sorted([x for x in TS if (x['data'],x['t']) in ESPELHO],key=lambda x:(x['data'],ORD.get(x['t'],9)),reverse=True)
ESP_HTML=''
if _es:
    _r=''
    for x in _es:
        v,fo,de=ESPELHO[(x['data'],x['t'])]; d=x['total']-v
        cor='#2e7d32' if abs(d)<0.005 else ('#c62828' if d<0 else '#e65100')
        _r+=f'<tr><td>{dm(x["data"])} <em>{sem(x["data"])}</em></td><td>{x["t"]}</td><td>{m(x["total"])}</td><td>{m(v)}</td><td><b style="color:{cor}">{sd(d)}</b></td></tr><tr class="obs"><td colspan="5"><div>{fo}: {de}</div></td></tr>'
        _c=CONTAGEM.get((x['data'],x['t']))
        if _c:
            _r+=f'<tr class="cont"><td></td><td colspan="2">↳ Contagem {_c[0]}</td><td>{m(_c[1])}</td><td>ficha {sd(x["total"]-_c[1])} · sistema {sd(v-_c[1])}</td></tr><tr class="obs"><td colspan="5"><div>Contagem {_c[0]}: {_c[2]}</div></td></tr>'
    _tf=sum(x['total'] for x in _es); _tv=sum(ESPELHO[(x['data'],x['t'])][0] for x in _es); _td=_tf-_tv
    ESP_HTML=f'''<section id="espelho"><h2>Caixa × sistema <small>· ficha × espelho</small></h2><div class="scroll"><table>
<tr><th>Data</th><th>Turno</th><th>Ficha (venda)</th><th>Sistema</th><th>Diferença</th></tr>{_r}
<tr><td colspan="2"><b>Total</b></td><td><b>{m(_tf)}</b></td><td><b>{m(_tv)}</b></td><td><b>{sd(_td)}</b></td></tr></table></div>
<p class="note">Ficha = máquinas + espécie, sem o a receber. Sistema = espelho de caixa do Comanda 10 (ou a contagem de pessoas do turno). Diferença positiva: a ficha tem mais que o sistema; negativa: o sistema tem mais que a ficha. No sistema, cada voucher entra a R$ 10,00. Só os turnos com espelho enviado.</p></section>
'''
P.append(f'''<section><h2>Último dia · {dm(last)} <small>({sem(last)}) · {m(lt)}</small></h2>
<div class="turnos">{ult}</div></section>

{ESP_HTML}<section><h2>Por turno</h2><div class="scroll"><table>
<tr><th>Data</th><th>Turno</th><th>Máquinas</th><th>Espécie</th><th>A receber</th><th>Total</th></tr>
''')

rows=''
for x in sorted(TS,key=lambda x:(x['data'],ORD.get(x['t'],9)),reverse=True):
    ar=x['areceber']+x['lori']
    rows+=f'<tr><td>{dm(x["data"])} <em>{sem(x["data"])}</em></td><td>{x["t"]}</td><td>{mqs(x)}</td><td>{m(x["esp"])}</td><td>{m(ar) if ar else "—"}</td><td><b>{m(x["total"])}</b></td></tr>'
    ob=[]
    _k=f"{dm(x['data'])}|{x['t']}"
    if _k in OBS:
        import re as _re
        seg=[t for t in OBS[_k].split(' · ') if not _re.match(r'(A receber:|Amaze:)',t)]
        seg=[_re.sub(r'Voucher Futsal a R\$ 50 por pessoa, confirmar o valor','Vouchers a R$ 55 (definido em 20/12)',t) for t in seg]
        if x['rec']: seg.append('A receber: '+', '.join(f'{o} {q} = {m(q*p)}' for o,q,p in x['rec']))
        if x['lori']: seg.append(f'Campo LORI: {m(x["lori"])}')
        if seg: rows+=f'<tr class="obs"><td colspan="6"><div>{" · ".join(seg)}</div></td></tr>'
        continue
    if x['rec']: ob.append('A receber: '+', '.join(f'{o} {q} = {m(q*p)}' for o,q,p in x['rec']))
    if x['lori']: ob.append(f'Campo LORI: {m(x["lori"])}')
    if any(k in x['notas'] for k in ('ficha não somou','Retirada','Dólar:','como PIX','sem o detalhe','Dinheiro contado zerado','Ficha nova','Ticket médio','espelho','Ficha marcada','resumo;')): ob.insert(0,x['notas'])
    if x['amaze']: ob.append('Amaze: '+lab(x['amaze'])+' (voucher ou pagantes? a confirmar)')
    if ob: rows+=f'<tr class="obs"><td colspan="6"><div>{" · ".join(ob)}</div></td></tr>'
P.append(rows+f'''</table></div>
<p class="note">Total = só o que entrou: máquinas + espécie. A receber (vouchers e grupos, Amaze a R$ 40 e staff Amaze a R$ 35, demais a R$ 55) e o campo LORI de {m(lori)} (07/12) ficam fora da receita até entrarem. Espécie = dinheiro + despesas pagas no caixa + reforço de troco. {("Sem fichas: "+", ".join(falta)+".") if falta else "Todas as fichas de "+dias[0][8:10]+" a "+dm(last)+" lançadas."} Fora das somas: US$ {usd:.0f} (01 e 08/12, jantar). Os US$ 300 do jantar de 15/12 entraram na espécie convertidos pela ficha (R$ 1.590,00).</p></section>
<section id="diarias" data-casa="masseria"></section>
</main>
<footer>Painel Masseria · NOAH | Método GPS · atualizado em {dm(HOJE)}/2026</footer>
<script src="../caixa/dados.js"></script><script src="../caixa/diarias.js"></script>
</body></html>''')
html=''.join(P)
open(os.path.join(AQUI,'..','masseria','index.html'),'w').write(html)
print(len(html), round(tot,2))
