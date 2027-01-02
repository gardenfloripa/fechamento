"""Indicadores do Garden a partir dos relatórios do sistema (SGBr / Garden Noah).

Uso, na raiz do repositório:
    python3 scripts/indicadores_garden.py RELATORIO.pdf [RELATORIO.pdf ...]

Aceita "Relatório de produtos vendidos" e "Relatório de taxas" (qualquer período, um ou vários).
Cada envio é somado ao que já está em scripts/dados/garden_relatorios.json: taxas por dia (um dia reenviado substitui o anterior);
produtos por relatório (um relatório que começa antes e foi gerado depois substitui os que ele contém).
Gera caixa/indicadores-garden.js (lido pelo Painel do Caixa do Garden e pelo Painel Geral).
Taxa de serviço por dia, acumulada e por garçom (pedido do Robson em 20/12/2026).
Ticket médio = venda do dia ÷ número de contas do dia (CONTAS abaixo, do relatório "Vendas por origem" do sistema).
"""
import json, re, subprocess, sys, unicodedata, pathlib
from collections import OrderedDict

raiz = pathlib.Path(__file__).resolve().parent.parent

# Número de contas (comandas/mesas) por dia, do relatório "Vendas por origem" do sistema. Preencha a cada envio.
# Ticket médio do dia = venda do dia no sistema (vendas[d]) ÷ contas do dia.
CONTAS = {
    '2026-12-14': {'contas': 11, 'venda': 1257.41},   # fechamento do sistema: mesa 10 + venda rápida 1
}

def txt(pdf):
    return subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True, check=True).stdout

def num(s):
    return float(s.replace('.', '').replace(',', '.'))

def chave(nome):
    n = unicodedata.normalize('NFKD', nome).encode('ascii', 'ignore').decode().lower()
    n = re.sub(r'^\d+(?:[-.]\d+)?\s*(?:-\s*)?\.?\s*', '', n).strip()
    return n

# Nomes iguais com cadastro duplicado no sistema (código antigo × novo, "Suco Natural" × "Suco").
SINONIMOS = {
    'refrigerante coca-cola': 'coca-cola lata', 'refrigerante sprite': 'sprite lata', 'refrigerante fanta': 'fanta lata',
    'batatas fritas 500g': 'batata frita', 'batatas fritas com cheddar e bacon 500g': 'fritas cheddar e bacon',
    'camarao a milanesa 500g': 'camarao a milanesa (porcao)',
    # mesmo código no sistema, nome trocado em dez/2026
    'caipirinha de cachaca 500 ml': 'caipirinha de limao 500ml', 'peixe grelhado': 'peixe grelhado ou a dore', 'peixe a dore': 'peixe grelhado ou a dore', 'agua com gas': 'agua com gas', 'agua sem gas': 'agua sem gas',
}
NOMES = {  # nome de exibição para a chave
    'original 600ml': 'Original 600 ml', 'caipirinha de limao 500ml': 'Caipirinha de limão 500 ml', 'agua sem gas': 'Água sem gás',
    'coca-cola lata': 'Coca-Cola', 'batata frita': 'Batata frita', 'heineken 600ml': 'Heineken 600 ml', 'agua com gas': 'Água com gás',
    'agua de coco': 'Água de coco', 'caipiroska de fruta': 'Caipiroska de fruta', 'brahma 600ml': 'Brahma 600 ml',
    'fritas cheddar e bacon': 'Fritas cheddar e bacon', 'camarao a milanesa (porcao)': 'Camarão à milanesa (porção)',
    'tabua garden': 'Tábua Garden', 'tabua do mar': 'Tábua do Mar', 'tabua de carne': 'Tábua de Carne',
    'iscas de peixe': 'Iscas de peixe', 'peixe grelhado ou a dore': 'Peixe grelhado ou à dorê', 'peixe molho de camarao': 'Peixe ao molho de camarão',
}

def chave_item(i):
    k = chave(i['nome'])
    if k == 'camarao a milanesa' and (i['cat'] or '').startswith('Porções'): k = 'camarao a milanesa (porcao)'
    if k.startswith('suco natural de '): k = 'suco de ' + k[len('suco natural de '):]
    if k == 'peixe molho camarao - meia porcao': k = 'peixe molho de camarao'
    return SINONIMOS.get(k, k)

def conta(lista):
    a = {}
    for i in lista:
        if 'buffet' in i['nome'].lower() or i['cat'] == 'Diversos': continue
        k = chave_item(i); x = a.setdefault(k, {'q': 0.0, 'v': 0.0, 'nome': NOMES.get(k, i['nome'].split('. ', 1)[-1].strip())})
        x['q'] += i['qtd']; x['v'] += i['valor']
    return a

def ate_dia(g):  # último dia completo de um relatório gerado em g ('aaaa-mm-dd hh:mm'): à noite conta o próprio dia
    import datetime as dt
    d = dt.date.fromisoformat(g[:10])
    return (d if int(g[11:13]) >= 19 else d - dt.timedelta(days=1)).isoformat()

def fotos_mes(st):
    """Fotos acumuladas em sequência, atravessando os meses: em cada mês, cada relatório do mês inteiro (historico)
    soma o acumulado dos meses anteriores; depois da última foto do mês, cada relatório de um dia só é somado à anterior."""
    hist = sorted(st.get('historico', []), key=lambda h: h['gerado'])
    meses = sorted({h['ini'][:7] for h in hist} | {k[:7] for k in st.get('produtos', {})})
    out = []
    for m in meses:
        base = out[-1]['lista'] if out else []
        fim = None
        for h in [h for h in hist if h['ini'].startswith(m)]:
            out.append({'ini': h['ini'], 'gerado': h['gerado'], 'lista': base + h['lista']}); fim = ate_dia(h['gerado'])
        for ini, r in sorted(st.get('produtos', {}).items()):
            if not ini.startswith(m) or ini.endswith('-01 00:00') or (fim and ini[:10] <= fim) or not out: continue
            out.append({'ini': out[-1]['ini'], 'gerado': ini[:10] + ' 23:59', 'lista': out[-1]['lista'] + r['lista']}); fim = ini[:10]
    return out

def tendencias(hist, inicio, minimo=4):
    """Compara os últimos dias (desde a foto do mês que deixa pelo menos `minimo` dias para trás) com tudo o que veio antes.
    Usa a participação de cada item no total de itens de cada período, para o movimento da casa não enganar."""
    import datetime as dt
    if len(hist) < 2: return None
    D = dt.date.fromisoformat
    fim = ate_dia(hist[-1]['gerado'])
    base = [h for h in hist[:-1] if (D(fim) - D(ate_dia(h['gerado']))).days >= minimo]
    if not base: return None
    b = base[-1]; fb = ate_dia(b['gerado'])
    A, L = conta(b['lista']), conta(hist[-1]['lista'])
    da = (D(fb) - D(inicio)).days + 1; dr = (D(fim) - D(fb)).days
    qa = {k: v['q'] for k, v in A.items()}; qr = {k: max(0.0, v['q'] - qa.get(k, 0)) for k, v in L.items()}
    ta, tr = sum(qa.values()) or 1, sum(qr.values()) or 1
    r1 = lambda x: round(x, 1)
    out = {'recente': {'de': (D(fb) + dt.timedelta(days=1)).isoformat(), 'ate': fim, 'dias': dr},
           'antes': {'de': inicio, 'ate': fb, 'dias': da}, 'alta': [], 'queda': [], 'parou': [], 'novo': [], 'raro': []}
    for k, it in L.items():
        a, r = qa.get(k, 0), qr.get(k, 0); pa, pr = a / da, r / dr
        x = {'n': it['nome'], 'antes': r1(pa), 'agora': r1(pr), 'qa': int(a), 'qr': int(r), 'total': int(it['q'])}
        f = (r / tr) / (a / ta) if a else None
        if a >= 4 and r == 0: out['parou'].append(x)
        elif a == 0 and r >= 3: out['novo'].append(x)
        elif f and r >= 8 and f >= 1.5 and pr > pa: x['f'] = r1(f); out['alta'].append(x)
        elif f is not None and pa >= 1 and r > 0 and f <= 0.5 and pr < pa: x['f'] = r1(f); out['queda'].append(x)
        elif it['q'] <= 6: out['raro'].append(x)
    out['alta'].sort(key=lambda x: -x['f']); out['queda'].sort(key=lambda x: x['f'])
    out['parou'].sort(key=lambda x: -x['qa']); out['novo'].sort(key=lambda x: -x['qr']); out['raro'].sort(key=lambda x: (-x['total'], x['n']))
    for c in ('alta', 'queda', 'parou', 'novo'): out[c] = out[c][:6]
    out['raro'] = out['raro'][:8]
    return out

def produtos(texto):
    cat, itens = None, []
    for ln in texto.splitlines():
        if 'reg.)' in ln or 'Média' in ln or 'RELATÓRIO' in ln or not ln.strip():
            continue
        m = re.match(r'^(\S.*?)\s{2,}(\S.*?)\s{2,}([\d.]+,\d\d)\s+([\d.]+,\d\d)\s+([\d.]+,\d\d)\s*$', ln)
        m2 = re.match(r'^\s{3,}(\S.*?)\s{2,}([\d.]+,\d\d)\s+([\d.]+,\d\d)\s+([\d.]+,\d\d)\s*$', ln)
        if m and not ln.startswith('Categoria'):
            cat = m.group(1).strip(); nome, q, v = m.group(2), m.group(3), m.group(4)
        elif m2:
            nome, q, v = m2.group(1), m2.group(2), m2.group(3)
        else:
            continue
        itens.append({'cat': cat, 'nome': nome.strip(), 'qtd': num(q), 'valor': num(v)})
    return itens

def taxas(texto):
    dias = OrderedDict(); gar = {}; atual = None
    for ln in texto.splitlines():
        mg = re.match(r'^(\S.*?)\s{2,}\d\d/\d\d/\d{4}', ln)
        if mg and not ln.startswith('Atendente'): atual = mg.group(1).strip()
        m = re.search(r'(\d\d/\d\d/\d{4})\s+Taxa de Servi\S+\s+([\d.]+,\d\d)\s+([\d.]+,\d\d)', ln)
        if not m: continue
        d = m.group(1); dia = d[6:] + '-' + d[3:5] + '-' + d[:2]
        x = dias.setdefault(dia, {'base': 0.0, 'taxa': 0.0})
        x['base'] += num(m.group(2)); x['taxa'] += num(m.group(3))
        g = gar.setdefault(atual, {'base': 0.0, 'taxa': 0.0, 'dias': 0})
        g['base'] += num(m.group(2)); g['taxa'] += num(m.group(3)); g['dias'] += 1
        pd = g.setdefault('pd', {}); pd[dia] = round(pd.get(dia, 0) + num(m.group(3)), 2)
        pb = g.setdefault('pb', {}); pb[dia] = round(pb.get(dia, 0) + num(m.group(2)), 2)
    return dict(sorted(dias.items())), gar

ARQ = raiz / 'scripts' / 'dados' / 'garden_relatorios.json'

def iso(d):  # 'dd/mm/aaaa, hh:mm' -> 'aaaa-mm-dd hh:mm'
    return d[6:10] + '-' + d[3:5] + '-' + d[:2] + d[10:].replace(',', '')

def guardar(pdfs):
    """Acumula os relatórios em scripts/dados/garden_relatorios.json (produtos por relatório; taxas por dia e garçom)."""
    st = json.loads(ARQ.read_text(encoding='utf-8')) if ARQ.exists() else {'produtos': {}, 'taxas': {}, 'geradoTaxas': ''}
    for pdf in pdfs:
        t = txt(pdf)
        gerado = iso(re.search(r'(\d\d/\d\d/\d{4}, \d\d:\d\d)', t).group(1))
        per = re.search(r'Per\S+do \((\d\d/\d\d/\d{4}, \d\d:\d\d) at\S+ (\d\d/\d\d/\d{4}, \d\d:\d\d)\)', t)
        ini = iso(per.group(1))
        if 'PRODUTOS VENDIDOS' in t:
            itens = produtos(t)
            tot = num(re.search(r'Total geral:\s+([\d.]+,\d\d)\s+([\d.]+,\d\d)', t).group(2))
            qt = num(re.search(r'Total geral:\s+([\d.]+,\d\d)', t).group(1))
            assert abs(sum(i['valor'] for i in itens) - tot) < 0.05, f'{pdf}: produtos não somam o total geral'
            # relatório que começa antes e foi gerado depois engole os relatórios contidos nele
            for k in [k for k, r in st['produtos'].items() if k >= ini and r['gerado'] <= gerado]:
                del st['produtos'][k]
            st['produtos'][ini] = {'gerado': gerado, 'total': tot, 'itens': qt, 'lista': itens}
            if ini.endswith('-01 00:00'):  # relatório do mês: guarda a foto para as tendências (vendas entre uma foto e outra)
                h = [x for x in st.setdefault('historico', []) if x['gerado'] != gerado]
                h.append({'ini': ini, 'gerado': gerado, 'lista': itens}); st['historico'] = sorted(h, key=lambda x: x['gerado'])
        elif 'TAXAS' in t:
            _, gar = taxas(t)
            tot = num(re.search(r'Total geral:\s+([\d.]+,\d\d)', t).group(1))
            assert abs(sum(g['taxa'] for g in gar.values()) - tot) < 0.05, f'{pdf}: taxas não somam o total geral'
            novos = {}
            for nome, g in gar.items():
                for d, v in g['pd'].items():
                    novos.setdefault(d, {})[nome] = {'taxa': v, 'base': g['pb'][d]}
            st['taxas'].update(novos)  # dia a dia: o relatório novo substitui o dia inteiro
            st['geradoTaxas'] = max(st.get('geradoTaxas', ''), gerado)
        else:
            raise SystemExit(f'{pdf}: relatório não reconhecido')
    ARQ.parent.mkdir(exist_ok=True)
    ARQ.write_text(json.dumps(st, ensure_ascii=False, indent=1, sort_keys=True), encoding='utf-8')
    return st

def main(pdfs):
    st = guardar(pdfs)
    # um mês por vez (jan/2027): o mês mais recente com taxas; dezembro fica em 'anterior'
    MES = max(st['taxas'])[:7]
    PM = {k: r for k, r in st['produtos'].items() if k.startswith(MES)} or st['produtos']
    itens = [i for r in PM.values() for i in r['lista']]
    tot_geral = sum(r['total'] for r in PM.values())
    tot_itens = sum(r['itens'] for r in PM.values())
    br = lambda g: g[8:10] + '/' + g[5:7] + ' ' + g[11:]
    gerado_p = br(max(r['gerado'] for r in PM.values())); gerado_t = br(st['geradoTaxas'])
    tx, gar, ant = OrderedDict(), {}, {}
    for d in sorted(st['taxas']):
        for nome, v in st['taxas'][d].items():
            g = gar.setdefault(nome, {'base': 0.0, 'taxa': 0.0, 'dias': 0, 'pd': {}})
            g['pd'][d] = v['taxa']  # dia a dia de todos os meses (fechamento semanal que cruza o mês)
            if not d.startswith(MES):
                a = ant.setdefault(d[:7], {'base': 0.0, 'taxa': 0.0}); a['base'] += v['base']; a['taxa'] += v['taxa']; continue
            x = tx.setdefault(d, {'base': 0.0, 'taxa': 0.0}); x['base'] += v['base']; x['taxa'] += v['taxa']
            g['base'] += v['base']; g['taxa'] += v['taxa']; g['dias'] += 1
    tot_taxa = sum(x['taxa'] for x in tx.values())

    buffet = [i for i in itens if 'buffet' in i['nome'].lower()]
    fora = [i for i in itens if i['cat'] == 'Diversos']  # banheiro, gelo avulso
    vend = [i for i in itens if i not in buffet and i not in fora]
    agg = {}
    for i in vend:
        k = chave_item(i)
        a = agg.setdefault(k, {'nome': NOMES.get(k, i['nome'].split('. ', 1)[-1].strip()), 'qtd': 0.0, 'valor': 0.0, 'cat': i['cat']})
        a['qtd'] += i['qtd']; a['valor'] += i['valor']
    lista = list(agg.values())
    BEB = ('Bebidas', 'Cervejas', 'Doses', 'Drinks', 'Mais Drinks')
    beb = [a for a in lista if a['cat'].startswith(BEB)]
    com = [a for a in lista if not a['cat'].startswith(BEB)]
    ordem = lambda L: sorted(L, key=lambda a: (-a['qtd'], -a['valor']))[:5]
    top_q = sorted(lista, key=lambda a: (-a['qtd'], -a['valor']))[:10]
    top_v = sorted(lista, key=lambda a: -a['valor'])[:10]
    r2 = lambda x: round(x, 2)

    bq, bv = sum(i['qtd'] for i in buffet), sum(i['valor'] for i in buffet)
    vq, vv = sum(i['qtd'] for i in vend), sum(i['valor'] for i in vend)
    ac, dias = 0.0, []
    for d, x in tx.items():
        ac += x['taxa']; dias.append({'d': d, 'base': r2(x['base']), 'taxa': r2(x['taxa']), 'acum': r2(ac)})
    base = sum(x['base'] for x in tx.values())
    out = {
        'fonte': f'Sistema do Garden: produtos vendidos ({gerado_p}) e taxas ({gerado_t})',
        'ate': dias[-1]['d'], 'de': dias[0]['d'],
        'vendas': r2(tot_geral), 'itens': int(round(tot_itens)),
        'buffet': {'pessoas': int(round(bq)), 'valor': r2(bv), 'medio': r2(bv / bq) if bq else 0},
        'semBuffet': {'itens': int(round(vq)), 'valor': r2(vv), 'medioItem': r2(vv / vq)},
        'medioItem': r2(tot_geral / tot_itens),
        'topBebidas': [{'n': a['nome'], 'q': int(round(a['qtd'])), 'v': r2(a['valor'])} for a in ordem(beb)],
        'topComidas': [{'n': a['nome'], 'q': int(round(a['qtd'])), 'v': r2(a['valor'])} for a in ordem(com)],
        'topCaros': [{'n': a['nome'], 'q': int(round(a['qtd'])), 'v': r2(a['valor']), 'p': r2(a['valor'] / a['qtd'])}
                     for a in sorted(lista, key=lambda a: (-(a['valor'] / a['qtd']), -a['qtd']))[:5]],
        'top': [{'n': a['nome'], 'q': int(round(a['qtd'])), 'v': r2(a['valor'])} for a in top_q],
        'topValor': [{'n': a['nome'], 'q': int(round(a['qtd'])), 'v': r2(a['valor'])} for a in top_v],
        'taxa': {'total': r2(tot_taxa), 'base': r2(base), 'pct': r2(tot_taxa / base * 100), 'dias': dias,
                 'sobreVendas': r2(tot_taxa / tot_geral * 100),
                 'garcons': sorted([{'n': k, 'taxa': r2(g['taxa']), 'base': r2(g['base']), 'dias': g['dias'], 'pd': g['pd']} for k, g in gar.items() if k != 'Garden Noah' and g['dias']], key=lambda g: -g['taxa'])},  # sem a linha da casa (sem garçom), a pedido do Robson
        'contas': CONTAS, 'mes': MES,
        'anterior': {m: {'taxa': r2(a['taxa']), 'base': r2(a['base']), 'dois': r2(a['base'] * 0.02)} for m, a in sorted(ant.items())},
        'tendencias': tendencias(fotos_mes(st), min(st['taxas'])),
    }
    js = ('/* Gerado por scripts/indicadores_garden.py a partir dos relatórios do sistema do Garden. Não editar à mão. */\n'
          'window.IND_GARDEN = ' + json.dumps(out, ensure_ascii=False, indent=1) + ';\n')
    (raiz / 'caixa' / 'indicadores-garden.js').write_text(js, encoding='utf-8')
    print(json.dumps({k: out[k] for k in ('vendas', 'itens', 'medioItem', 'buffet', 'semBuffet')}, ensure_ascii=False))
    print('caros', out['topCaros']); print('beb', out['topBebidas']); print('com', out['topComidas']); print('garcons', out['taxa']['garcons'])
    for a in out['top']: print(f"  {a['q']:>4}  {a['v']:>9.2f}  {a['n']}")
    print('taxa', out['taxa']['total'], 'base', out['taxa']['base'], out['taxa']['pct'], '%')
    for d in dias: print('  ', d)

if __name__ == '__main__':
    main(sys.argv[1:])
