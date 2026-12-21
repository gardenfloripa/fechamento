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
RESERVAS = {'costillas': ('2412', "Natal (24/12) e Réveillon (31/12)"), 'garden': ('3112', 'Réveillon pé na areia (31/12)')}
def link_ficha(casa):
    return f'  <a class="ajuda" href="../fichas/{casa}.pdf" download>📄 <b>Baixar ficha de fechamento</b> (em branco, para imprimir)</a>\n'

def cartao_reservas(casa):
    if casa not in RESERVAS: return ''
    pin, ev = RESERVAS[casa]
    return ('  <a class="cta res" href="../../reservas/" target="_blank" rel="noopener">\n'
      '    <span class="ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="17" rx="2"/><path d="M16 2v4M8 2v4M3 10h18M8 15h3"/></svg></span>\n'
      f'    <span><b>Reservas das ceias</b><small>{ev}</small><span class="pin">PIN {pin}</span></span>\n'
      '    <span class="go">›</span>\n  </a>\n')

def bloco_ceias(casa):
    if casa not in RESERVAS: return ''
    return ('  <section class="card ceia" aria-label="Ceias de Natal e Réveillon">\n'
      '    <p class="lbl">Ceias de fim de ano <span id="ceiaAt"></span></p>\n    <div id="ceias"></div>\n'
      '    <a class="lnd" href="https://gardenfloripa.github.io/fechamento/ceias/" target="_blank" rel="noopener"><span>Página das ceias para o cliente<small>Envie este link: cardápio, valores e reserva pelo WhatsApp</small><b>gardenfloripa.github.io/fechamento/ceias</b></span><span class="go">›</span></a>\n'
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
    p = troca(p, '<script src="indicadores-garden.js"></script>', ('<script src="../indicadores-garden.js?v=' + V + '"></script>') if casa == 'garden' else '')
    p = troca(p, 'src="img/garden.png"', f'src="../img/{casa}.png"')
    p = troca(p, '<body class="garden">', f'<body class="{casa}">')
    p = troca(p, 'href="recibos/?casa=garden"', 'href="recibos/"')
    p = troca(p, "el('cta').href = 'recibos/?casa=' + casaId;\n", '')
    p = troca(p, "el('trocar').innerHTML = CASAS.map(c => `<a href=\"?casa=${c.id}\" class=\"${c.id===casaId?'on':''}\">${c.curto||c.nome}</a>`).join('');\n", '')
    p = troca(p, '  <div class="trocar" id="trocar"></div>\n', '')
    p = troca(p, "get('../')", "get('../../')")
    p = troca(p, '  <!--FICHA-->\n', link_ficha(casa))
    p = troca(p, '  <!--RESERVAS-->\n', cartao_reservas(casa))
    p = troca(p, '  <!--CEIAS-->\n', bloco_ceias(casa).replace('{V}', V))
    if casa != 'garden':   # previsão do tempo só no caixa do Garden
        p = troca(p, r'\n    <section class="card" aria-label="Tempo">.*?</section>', '', regex=True)
        p = troca(p, '<div class="duo">', '<div class="duo" style="grid-template-columns:1fr">')
        p = troca(p, 'alertasGarden().then(tempo);', 'alertasGarden();')
    (cx / pasta).mkdir(exist_ok=True)
    (cx / pasta / 'index.html').write_text(p, encoding='utf-8')

    # ----- recibos -----
    r = recibos
    r = troca(r, '<script src="../dados.js"></script>\n<script src="casas.js"></script>', '<script src="../../dados.js"></script>\n<script src="../../casas.js"></script>')
    r = troca(r, 'src="../img/garden.png"', f'src="../../img/{casa}.png"')
    r = troca(r, '<script src="../a4semanal.js"></script>', '<script src="../../a4semanal.js"></script>')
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

    # ----- tutorial (como-usar/) -----
    t = tutorial
    t = troca(t, 'src="../img/garden.png"', f'src="../../img/{casa}.png"')
    t = troca(t, '<body class="garden">', f'<body class="{casa}">')
    (cx / pasta / 'como-usar').mkdir(exist_ok=True)
    (cx / pasta / 'como-usar' / 'index.html').write_text(t, encoding='utf-8')
