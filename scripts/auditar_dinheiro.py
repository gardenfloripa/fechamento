"""Confere a regra do dinheiro em todos os painéis antes de cada envio:

    receita bruta em dinheiro (espécie) = dinheiro que sobrou no caixa + despesas pagas com o dinheiro do caixa
    (+ reforço de troco ou dólar convertido, quando a ficha os soma; fundo de caixa e suprimentos ficam fora)

Rodar junto com garantir_caixa.py:
    python3 scripts/auditar_dinheiro.py

Erros (código de saída 1) quando a espécie lançada é menor que as despesas pagas no caixa registradas para o
mesmo dia/turno: sinal de que as despesas ficaram fora da receita em dinheiro.
Avisos quando não dá para conferir sozinho (despesa maior que a venda, coberta pelo fundo).
"""
import json, pathlib, re, subprocess, sys

raiz = pathlib.Path(__file__).resolve().parent.parent
erros, avisos = [], []
br = lambda v: float(v.replace('.', '').replace(',', '.'))

# diárias pagas no caixa (caixa/dados.js), por casa, data e turno
js = ("global.window={};require(" + json.dumps(str(raiz / 'caixa/dados.js')) + ");"
      "console.log(JSON.stringify(window.CAIXA.diarias.caixa))")
diarias = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)
pago = {}
for x in diarias:
    turno = 'Almoço' if 'almoço' in (x.get('o') or '').lower() else ('Jantar' if 'jantar' in (x.get('o') or '').lower() else 'Dia')
    k = (x['casa'], x['data'], turno)
    pago[k] = pago.get(k, 0) + x['valor']

# Costillas e Masseria: espécie da tabela "Por turno"
for casa in ('costillas', 'masseria'):
    s = (raiz / casa / 'index.html').read_text(encoding='utf-8')
    t = s[s.find('Por turno'):]
    for d, tu, esp in re.findall(r'<tr><td>(\d\d)/12 <em>[^<]*</em></td><td>(Almoço|Jantar)</td><td>.*?</td><td>R\$ ([\d.,]+)</td>', t):
        data = f'2026-12-{d}'
        dp = pago.get((casa, data, tu), 0)
        # despesa coberta pelo fundo de caixa (ficha nova: "Estorno / reposição fundo" negativo) não é receita
        m = re.search(rf'<tr><td>{d}/12 <em>[^<]*</em></td><td>{tu}</td>.*?(?=<tr><td>\d\d/12 |</table>)', t, re.S)
        fundo = re.search(r'[Ff]undo de caixa cobriu R\$ ([\d.,]+)', m.group(0)) if m else None
        if fundo: dp -= br(fundo.group(1))
        if dp and br(esp) + 0.005 < dp:
            erros.append(f'{casa} {d}/12 {tu.lower()}: espécie R$ {esp} menor que as diárias pagas no caixa (R$ {dp:.2f}). '
                         'A espécie precisa somar o dinheiro que sobrou + as despesas pagas.')

# Garden: recebimento "Caixa / Dinheiro" × despesas pagas em dinheiro, por dia
js = ("const fs=require('fs');const h=fs.readFileSync(" + json.dumps(str(raiz / 'index.html')) + ",'utf8');"
      "const i=h.indexOf('const DAYS = [');let d=0,j=i+13;for(let k=j;k<h.length;k++){const c=h[k];"
      "if(c==='[')d++;else if(c===']'){d--;if(d===0){j=k+1;break}}}"
      "const D=eval(h.slice(i+13,j));console.log(JSON.stringify(D.map(x=>({data:x.data,"
      "din:(x.recebimentos||[]).filter(r=>r.maq==='Caixa').reduce((a,r)=>a+r.valor,0),"
      "desp:(x.despesas||[]).filter(r=>r.pago==='Dinheiro').reduce((a,r)=>a+r.valor,0)}))))")
for x in json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout):
    dp = max(x['desp'], pago.get(('garden', x['data'], 'Dia'), 0) + pago.get(('garden', x['data'], 'Almoço'), 0) + pago.get(('garden', x['data'], 'Jantar'), 0))
    if x['data'] >= '2026-12-01' and dp and x['din'] + 0.005 < dp:
        avisos.append(f"garden {x['data'][8:]}/12: venda em dinheiro R$ {x['din']:.2f} menor que as despesas pagas do caixa "
                      f"(R$ {dp:.2f}). Confirmar se a linha DINHEIRO da ficha (o que sobrou) foi somada às despesas, "
                      'ou se o fundo de caixa cobriu a diferença.')

# Garden: despesa paga em dinheiro que não aparece somada no dinheiro do dia (venda do sistema não bate e o dia
# não está marcado como conferido com dinheiroBruto:true). Ex.: 14/12, copos de R$ 39,90 pagos em dinheiro.
js2 = js.replace("desp:(x.despesas", "sis:x.vendaSistema,ok:!!x.dinheiroBruto,cart:(x.recebimentos||[]).filter(r=>r.maq!=='Caixa').reduce((a,r)=>a+r.valor,0),desp:(x.despesas")
for x in json.loads(subprocess.run(['node', '-e', js2], capture_output=True, text=True, check=True).stdout):
    if x['data'] < '2026-12-01' or not x['desp'] or x['ok'] or x['din'] + 0.005 < x['desp']: continue
    if x.get('sis') and abs(x['cart'] + x['din'] - x['sis']) >= 1 and x['cart'] + x['din'] < x['sis']:
        avisos.append(f"garden {x['data'][8:]}/12: R$ {x['desp']:.2f} de despesas pagas em dinheiro e a venda ainda fica abaixo do sistema "
                      f"(R$ {x['sis']:.2f}). Confirmar se as despesas saíram da gaveta e somá-las ao dinheiro; depois marcar dinheiroBruto:true.")

for a in avisos: print('aviso:', a)
for e in erros: print('ERRO:', e)
print('ok: regra do dinheiro conferida' if not erros else f'{len(erros)} erro(s) na regra do dinheiro')
sys.exit(1 if erros else 0)
