"""Gera o Painel do Caixa e a tela de recibos de cada casa, cada um no seu link próprio.
Cada caixa recebe só o link da sua casa: a página não tem como trocar de casa nem mostra dados das outras.
Uso, na raiz do repositório: python3 scripts/gerar_caixa.py"""
import pathlib, re

LINKS = {'garden': 'garden-1c4d64', 'costillas': 'costillas-aea081', 'masseria': 'masseria-79fe1d'}
CASAS = {
    'garden':    "{id:'garden', nome:'Garden', url:'../../', logo:'../img/garden.png', cor:'#163f35'}",
    'costillas': "{id:'costillas', nome:'Costillas Grill', url:'../../costillas/', logo:'../img/costillas.png', cor:'#141110'}",
    'masseria':  "{id:'masseria', nome:'Masseria', url:'../../masseria/', logo:'../img/masseria.png', cor:'#fffaf3'}",
}
# Reservas das ceias (Natal/Réveillon): cartão no Painel do Caixa com o PIN da casa. Masseria não participa.
RESERVAS = {'costillas': ('2412', "Réveillon (31/12)"), 'garden': ('3112', 'Réveillon pé na areia (31/12)')}
def link_ficha(casa):
    return f'  <a class="ajuda" href="../fichas/{casa}.pdf" download>📄 <b>Baixar ficha de fechamento</b> (em branco, para imprimir)</a>\n'

def cartao_reservas(casa):
    if casa not in RESERVAS: return ''
    pin, ev = RESERVAS[casa]
    return ('  <a class="cta res" href="../../reservas/" target="_blank" rel="noopener">\n'
      '    <span class="ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="17" rx="2"/><path d="M16 2v4M8 2v4M3 10h18M8 15h3"/></svg></span>\n'
      f'    <span><b>Reservas das ceias</b><small>{ev}</small><span class="pin">PIN {pin}</span></span>\n'
      '    <span class="go">›</span>\n  </a>\n')

# Fatura para clientes (PDF): só no Costillas. Clientes e contas ficam no aparelho, nunca no repositório.
FATURAS = {'costillas'}
def cartao_faturas(casa):
    if casa not in FATURAS: return ''
    return (f'  <a class="cta fat" href="faturas/?v={V}">\n'  # ?v= para não abrir versão antiga guardada no navegador
      '    <span class="ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/></svg></span>\n'
      '    <span><b>Fatura para clientes · Garden Floripa</b><small>Escolher o cliente, informar o valor e baixar o PDF</small></span>\n'
      '    <span class="go">›</span>\n  </a>\n')

# Voucher de café para grupos de agência (assinado pelo guia, fica a receber): só no Garden. Histórico só no aparelho.
VOUCHER_CAFE = {'garden'}
def cartao_voucher_cafe(casa):
    if casa not in VOUCHER_CAFE: return ''
    return (f'  <a class="cta" style="background:#6b4226" href="voucher-cafe/?v={V}">\n'
      '    <span class="ic" style="font-size:22px">☕</span>\n'
      '    <span><b>Voucher de café · agências</b><small id="vcTxt">Emitir, imprimir para o guia assinar e ver o que há a receber</small></span>\n'
      '    <span class="go">›</span>\n  </a>\n'
      '  <script>(function(){function f(){try{var a=JSON.parse(localStorage.getItem("vc_hist__garden")||"[]").filter(function(v){return !v.cancelado&&!v.pago});if(!a.length)return;'
      'var t=a.reduce(function(s,v){return s+v.pax*v.valor},0),d=a.filter(function(v){return !v.valor}).length;'
      'document.getElementById("vcTxt").textContent="A receber: R$ "+t.toLocaleString("pt-BR",{minimumFractionDigits:2,maximumFractionDigits:2})+" · "+a.length+(a.length>1?" vouchers":" voucher")+(d?" ("+d+" sem valor)":"")}catch(e){}}f();addEventListener("pageshow",f)})();</script>\n')

def bloco_ceias(casa):
    if casa not in RESERVAS: return ''
    pag = 'gardenfloripa.github.io/fechamento/ceias' + ('/costillas' if casa == 'costillas' else '')
    return ('  <section class="card ceia" aria-label="Ceias de Natal e Réveillon">\n'
      '    <p class="lbl">Ceias de fim de ano <span id="ceiaAt"></span></p>\n    <div id="ceias"></div>\n'
      f'    <a class="lnd" href="https://{pag}/" target="_blank" rel="noopener"><span>Página das ceias para o cliente<small>Envie este link: cardápio, valores e reserva pelo WhatsApp</small><b>{pag}</b></span><span class="go">›</span></a>\n' +
      ('    <a class="lnd" href="https://gardenfloripa.github.io/fechamento/ceias/voucher/" target="_blank" rel="noopener"><span>Emitir voucher e recibo (PDF)<small>Mesa, pessoas, sinal recebido e QR code do Garden para enviar ao cliente</small><b>gardenfloripa.github.io/fechamento/ceias/voucher</b></span><span class="go">›</span></a>\n' if casa == 'garden' else '') +
      '  </section>\n'
      '  <script src="../ceias.js?v={V}"></script>\n' +
      '  <script>(function(){var E=window.CEIAS;if(!E)return;var L=E.' + casa + '||[],x=function(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",\'"\':"&quot;"}[c]})};'
      'document.getElementById("ceiaAt").textContent=E.atualizado?"atualizado em "+E.atualizado:"";'
      'document.getElementById("ceias").innerHTML=L.map(function(e,i){return "<details"+(i===0?" open":"")+"><summary><span><b>"+x(e.nome)+"</b><small>"+x(e.quando)+"</small></span><span class=\\"chev\\">›</span></summary><ul>"+e.valores.map(function(v){return "<li>"+x(v)+"</li>"}).join("")+"</ul>"+e.cardapio.map(function(c){return "<div class=\\"cd\\"><b>"+x(c[0])+"</b>"+x(c[1])+"</div>"}).join("")+((e.obs||[]).length?"<ul>"+e.obs.map(function(o){return "<li>"+x(o)+"</li>"}).join("")+"</ul>":"")+"</details>"}).join("")+((E.regras||[]).length?"<div class=\\"rg\\"><b>Para todas as ceias</b><ul>"+E.regras.map(function(r){return "<li>"+x(r)+"</li>"}).join("")+"</ul></div>":"");})();</script>\n')

import time
V = time.strftime('%Y%m%d%H%M')
raiz = pathlib.Path(__file__).resolve().parent.parent
cx = raiz / 'caixa'
painel = (cx / 'modelo' / 'painel.html').read_text(encoding='utf-8')
recibos = (cx / 'modelo' / 'recibos.html').read_text(encoding='utf-8')
tutorial = (cx / 'modelo' / 'tutorial.html').read_text(encoding='utf-8')

def bloco_escala(casa):
    """Escala do Garden: retirada do Painel do Caixa em 28/12/2026 a pedido do Robson (imagens apagadas)."""
    return ''
    if casa != 'garden':
        return ''
    semanas = [('semana-1.jpg', '21 a 27/12'), ('semana-2.jpg', '28/12 a 03/01'), ('semana-3.jpg', '04 a 10/01')]
    imgs = ''.join(f'<details class="esc-s"{" open" if i == 0 else ""}><summary>Semana {i+1} · {t}</summary>'
                   f'<div class="esc-img"><img src="../escala-garden/{a}?v={V}" alt="Escala {t}" loading="lazy" draggable="false"></div></details>'
                   for i, (a, t) in enumerate(semanas))
    return ('  <section class="card esc" id="sEsc" aria-label="Escala da equipe">\n'
            '    <p class="lbl">📅 Escala da equipe <span>21/12 a 10/01 · 5x2 · 42h</span></p>\n'
            '    <div class="aviso forte" style="margin-bottom:10px"><span class="i">🔒</span><div><b>Somente para consulta</b>'
            '<p>Não compartilhar, não tirar print e não imprimir. Versão para reunião: só folgas fixas; as variáveis ainda serão definidas.</p></div></div>\n'
            '    ' + imgs + '\n'
            '    <p class="mini">Deslize a escala para o lado para ver todos os dias.</p>\n'
            '  </section>\n'
            '  <style>.esc .esc-s{border-top:1px solid var(--line);padding:8px 0}.esc .esc-s summary{cursor:pointer;font-weight:700;font-size:14.5px}'
            '.esc .esc-img{overflow-x:auto;margin-top:8px;border-radius:10px;border:1px solid var(--line)}.esc .esc-img img{display:block;width:100%;min-width:640px;'
            '-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;pointer-events:none}'
            '@media print{#sEsc{display:none!important}body::after{content:"Escala: somente consulta no Painel do Caixa"}}</style>\n'
            '  <script>document.getElementById("sEsc").addEventListener("contextmenu",e=>e.preventDefault());</script>\n')


def bloco_espelho(casa):
    """Caixa × sistema: lê o quadro #espelho do painel da casa (ficha × espelho do Comanda 10); some se não houver."""
    return ('  <section class="card esp" id="sEsp" hidden aria-label="Caixa × sistema">\n'
            '    <p class="lbl">🔎 Caixa × sistema <span>ficha × Comanda 10 × Kellen</span></p>\n'
            '    <div id="espL"></div>\n'
            '    <p class="mini">+ = a ficha tem mais que a outra fonte · − = tem menos. Mande sempre o espelho do Comanda 10 junto com a ficha.</p>\n'
            '  </section>\n'
            '  <style>.esp .er{display:grid;grid-template-columns:1fr auto;gap:2px 10px;padding:10px 0;border-top:1px solid var(--line)}.esp .er:first-child{border-top:0;padding-top:0}'
            '.esp .er b{font-size:15px}.esp .er .d{font-weight:800;font-size:16px;text-align:right}.esp .er small{grid-column:1/-1;font-size:13px;color:var(--mut)}'
            '.esp .tot{display:flex;justify-content:space-between;gap:10px;padding-top:10px;border-top:2px solid var(--line);font-weight:800}</style>\n'
            '  <script>(async()=>{try{const r=await fetch("../../' + casa + '/?v="+Date.now(),{cache:"no-store"});if(!r.ok)return;'
            'const d=new DOMParser().parseFromString(await r.text(),"text/html");const sec=d.getElementById("espelho");if(!sec)return;'
            'const fm=v=>"R$ "+(+v).toLocaleString("pt-BR",{minimumFractionDigits:2,maximumFractionDigits:2}),sg=v=>Math.abs(v)<0.005?"bate":(v>0?"+":"−")+fm(Math.abs(v)),cr=v=>Math.abs(v)<0.005?"#17734d":(v>0?"#a15c07":"#b42318");let h="",tot="";'
            'sec.querySelectorAll("tr[data-d]").forEach(r=>{const q=r.dataset,p=+q.papel,dd=q.d.slice(8)+"/"+q.d.slice(5,7);let l=[];'
            'if(q.c10)l.push(`Comanda 10 ${fm(q.c10)} <b style="color:${cr(p-q.c10)}">${sg(p-q.c10)}</b>`);if(q.cont)l.push(`${q.quem} ${fm(q.cont)} <b style="color:${cr(p-q.cont)}">${sg(p-q.cont)}</b>`);'
            'h+=`<div class="er"><b>${dd} · ${q.t}</b><span class="d">Ficha ${fm(p)}</span><small>${l.join(" · ")}</small></div>`;});'
            'const t=sec.querySelector("tr[data-tot]");if(t)tot=`<div class="tot"><span>Total · ficha × referência</span><span style="white-space:nowrap;color:${cr(+t.dataset.dif)}">${sg(+t.dataset.dif)}</span></div>`;'
            'if(!h)return;document.getElementById("espL").innerHTML=h+tot;document.getElementById("sEsp").hidden=false;}catch(e){}})();</script>\n')

def troca(s, a, b, regex=False):
    n = len(re.findall(a, s, flags=re.S)) if regex else s.count(a)
    assert n >= 1, f'não achei: {a[:60]}'
    return re.sub(a, b, s, flags=re.S) if regex else s.replace(a, b)

for casa, pasta in LINKS.items():
    # ----- painel -----
    p = painel
    p = troca(p, r"const CASAS = \[.*?\];", "const CASAS = [" + CASAS[casa] + "];", regex=True)
    p = troca(p, r"let casaId = new URLSearchParams.*?history\.replaceState\(null,'','\?casa='\+casaId\);",
              "const casaId = '" + casa + "';\nconst CASA = CASAS[0];", regex=True)
    p = troca(p, '<script src="dados.js"></script>', '<script src="../dados.js"></script>')
    p = troca(p, '<script src="gaveta.js"></script>', '<script src="../gaveta.js?v=' + V + '"></script>')
    p = troca(p, '<script src="ticket-garden.js"></script>', ('<script src="../ticket-garden.js?v=' + V + '"></script>') if casa == 'garden' else '')
    p = troca(p, '<script src="indicadores-garden.js"></script>', ('<script src="../indicadores-garden.js?v=' + V + '"></script>') if casa == 'garden' else '')
    p = troca(p, 'src="img/garden.png"', f'src="../img/{casa}.png"')
    p = troca(p, '<body class="garden">', f'<body class="{casa}">')
    p = troca(p, 'href="recibos/?casa=garden"', 'href="recibos/"')
    p = troca(p, "el('cta').href = 'recibos/?casa=' + casaId;\n", '')
    p = troca(p, "el('trocar').innerHTML = CASAS.map(c => `<a href=\"?casa=${c.id}\" class=\"${c.id===casaId?'on':''}\">${c.curto||c.nome}</a>`).join('');\n", '')
    p = troca(p, '  <div class="trocar" id="trocar"></div>\n', '')
    p = troca(p, "get('../')", "get('../../')")
    p = troca(p, '  <!--FICHA-->\n', link_ficha(casa))
    p = troca(p, '  <!--FATURAS-->\n', cartao_faturas(casa) + cartao_voucher_cafe(casa))
    p = troca(p, '  <!--RESERVAS-->\n', cartao_reservas(casa))
    p = troca(p, '  <!--CEIAS-->\n', bloco_ceias(casa).replace('{V}', V))
    p = troca(p, '  <!--ESCALA-->\n', bloco_escala(casa))
    p = troca(p, '  <!--ESPELHO-->\n', bloco_espelho(casa))
    if casa != 'garden':   # previsão do tempo só no caixa do Garden
        p = troca(p, r'\n    <section class="card" aria-label="Tempo">.*?</section>', '', regex=True)
        p = troca(p, '<div class="duo">', '<div class="duo" style="grid-template-columns:1fr">')
        p = troca(p, 'alertasGarden().then(tempo);', 'alertasGarden();')
    (cx / pasta).mkdir(exist_ok=True)
    (cx / pasta / 'index.html').write_text(p, encoding='utf-8')

    # ----- recibos -----
    r = recibos
    r = troca(r, '<script src="../dados.js"></script>\n<script src="casas.js"></script>', '<script src="../../dados.js"></script>\n<script src="../../casas.js"></script>')
    r = troca(r, '<script src="gaveta.js"></script>', '<script src="../../gaveta.js?v=' + V + '"></script>')
    r = troca(r, "const CASA_FIXA = 'garden';", f"const CASA_FIXA = '{casa}';")
    r = troca(r, 'src="../img/garden.png"', f'src="../../img/{casa}.png"')
    r = troca(r, '<script src="../a4semanal.js"></script>', '<script src="../../a4semanal.js?v=' + V + '"></script>')
    r = troca(r, "const IMG_BASE = '../img/';", "const IMG_BASE = '../../img/';")
    r = troca(r, "$('rlogo').src = '../img/' + c.id + '.png';", "$('rlogo').src = '../../img/' + c.id + '.png';")
    r = troca(r, "const qCasa = new URLSearchParams(location.search).get('casa');\nif(CASAS.some(c=>c.id===qCasa)) pref.casa = qCasa;\n", '')
    r = troca(r, "let sel = {casa: CASAS.some(c=>c.id===pref.casa) ? pref.casa : 'garden',", f"let sel = {{casa: '{casa}',")
    r = troca(r, '<label>Casa</label>\n<div class="seg" id="casaSeg"></div>', '<div class="seg hid" id="casaSeg"></div>')
    r = troca(r, '<div><label for="fCasa">Casa</label><select id="fCasa"></select></div>', '<select id="fCasa" class="hid"></select>')
    r = troca(r, '<div><label for="cCasa">Casa</label><select id="cCasa"></select></div>', '<select id="cCasa" class="hid"></select>')
    r = troca(r, "const fc = $('fCasa').dataset.v || ''", "const fc = sel.casa")
    r = troca(r, "$('cCasa').value = $('cCasa').dataset.v || sel.casa;", "$('cCasa').value = sel.casa;")
    r = troca(r, "hist.filter(h => !h.cancelado && h.data >= lim)", "hist.filter(h => h.casa === sel.casa && !h.cancelado && h.data >= lim)")
    r = troca(r, "'../?casa='+v", "'../'")
    r = troca(r, "'../?casa='+sel.casa", "'../'")
    r = troca(r, '<div class="row"><div><select id="fCasa" class="hid"></select><div><label for="fMes">', '<div class="row"><select id="fCasa" class="hid"></select><div><label for="fMes">') if '<div class="row"><div><select id="fCasa"' in r else r
    (cx / pasta / 'recibos').mkdir(exist_ok=True)
    (cx / pasta / 'recibos' / 'index.html').write_text(r, encoding='utf-8')
    print(casa, '->', f'caixa/{pasta}/')

    # ----- faturas (faturas/) -----
    if casa in FATURAS:
        (cx / pasta / 'faturas').mkdir(exist_ok=True)
        (cx / pasta / 'faturas' / 'index.html').write_text((cx / 'modelo' / 'faturas.html').read_text(encoding='utf-8'), encoding='utf-8')

    # ----- voucher de café (voucher-cafe/) -----
    if casa in VOUCHER_CAFE:
        (cx / pasta / 'voucher-cafe').mkdir(exist_ok=True)
        (cx / pasta / 'voucher-cafe' / 'index.html').write_text((cx / 'modelo' / 'voucher-cafe.html').read_text(encoding='utf-8'), encoding='utf-8')

    # ----- tutorial (como-usar/) -----
    t = tutorial
    t = troca(t, 'src="../img/garden.png"', f'src="../../img/{casa}.png"')
    t = troca(t, '<body class="garden">', f'<body class="{casa}">')
    (cx / pasta / 'como-usar').mkdir(exist_ok=True)
    (cx / pasta / 'como-usar' / 'index.html').write_text(t, encoding='utf-8')
