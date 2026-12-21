"""Garante que os painéis tenham o bloco "Diárias de extras" e o link do caixa da casa.
Roda sem mudar nada se já estiver tudo no lugar. Rodar SEMPRE antes de cada commit que mexa nos painéis:
    python3 scripts/garantir_caixa.py"""
import pathlib, re, subprocess

raiz = pathlib.Path(__file__).resolve().parent.parent
LINKS = {'garden': 'garden-1c4d64', 'costillas': 'costillas-aea081', 'masseria': 'masseria-79fe1d'}

def scripts(pre):
    # carrega sempre a versão mais nova (o navegador guardava a antiga por até 10 minutos)
    return ('<script>(function(){var v=Date.now();function L(s,f){var e=document.createElement("script");e.src=s+"?v="+v;if(f)e.onload=f;document.body.appendChild(e)}'
            f'L("{pre}caixa/dados.js",function(){{L("{pre}caixa/diarias.js")}})}})()</script>\n')

def garante(arq, secao, pre, casa=None, antes_de='</main>', fim='</body>'):
    p = raiz / arq
    s = p.read_text(encoding='utf-8'); orig = s
    if 'id="diarias"' not in s:
        i = s.index(antes_de)
        s = s[:i] + secao + '\n' + s[i:]
    antigo = f'<script src="{pre}caixa/dados.js"></script><script src="{pre}caixa/diarias.js"></script>\n'
    if antigo in s:
        s = s.replace(antigo, scripts(pre))
    if 'caixa/diarias.js' not in s:
        i = s.rindex(fim)
        s = s[:i] + scripts(pre) + s[i:]
    if casa and f'caixa/{LINKS[casa]}/' not in s and '</nav>' in s:
        s = s.replace('</nav>', f'<a href="../caixa/{LINKS[casa]}/">Caixa e recibos</a></nav>', 1)
    if s != orig:
        p.write_text(s, encoding='utf-8'); print('corrigido:', arq)
    else:
        print('ok:', arq)

garante('costillas/index.html', '<section id="diarias" data-casa="costillas"></section>', '../', 'costillas')
garante('masseria/index.html', '<section id="diarias" data-casa="masseria"></section>', '../', 'masseria')
garante('geral/index.html', '<section id="diarias"></section>', '../')
garante('index.html', '<section id="diarias" class="card" data-casa="garden"></section>', '', antes_de='\n</div>\n<div class="viewer"')
# Link do treinamento do PDV Comanda 10 em todos os painéis (pedido do Robson em 20/12/2026)
TREINO = "https://www.youtube.com/playlist?list=PLbE_5tBxDsA5HiTVnGiISIR9qA2pAcp8x"
def garante_treino(arq, depois_de=None):
    p = raiz / arq; s = p.read_text(encoding='utf-8')
    if TREINO in s: print('ok treino:', arq); return
    if depois_de:
        assert depois_de in s, (arq, depois_de)
        s = s.replace(depois_de, depois_de + f'<a class="r-link treino" href="{TREINO}" target="_blank" rel="noopener">🎓 Treinamento Comanda 10 →</a>', 1)
    else:
        s = s.replace('</nav>', f'<a href="{TREINO}" target="_blank" rel="noopener">🎓 Treinamento Comanda 10</a></nav>', 1)
    p.write_text(s, encoding='utf-8'); print('corrigido treino:', arq)
garante_treino('costillas/index.html'); garante_treino('masseria/index.html')
garante_treino('geral/index.html', '<a class="r-link" href="?radar">🧭 Radar do dia (copiar) →</a>')
s0 = (raiz/'index.html').read_text(encoding='utf-8')
if TREINO not in s0:
    s0 = s0.replace('📲 Resumo no WhatsApp</a>', f'📲 Resumo no WhatsApp</a>\n  <a class="modebtn" href="{TREINO}" target="_blank" rel="noopener">🎓 Treinamento Comanda 10</a>', 1)
    (raiz/'index.html').write_text(s0, encoding='utf-8'); print('corrigido treino: index.html')

# Garden simples: vem do gerador, que já inclui o bloco
g = (raiz / 'garden/index.html').read_text(encoding='utf-8')
if 'id="diarias"' not in g:
    subprocess.run(['node', str(raiz / 'scripts/gerar_garden.js'), str(raiz)], check=True, stdout=subprocess.DEVNULL)
    print('corrigido: garden/index.html (gerado de novo)')
else:
    print('ok: garden/index.html')
garante_treino('garden/index.html')

# Regra do dinheiro (todas as casas): espécie = dinheiro que sobrou + despesas pagas do caixa.
r = subprocess.run(['python3', str(raiz / 'scripts/auditar_dinheiro.py')], capture_output=True, text=True)
print(r.stdout.strip())
if r.returncode:
    raise SystemExit('Corrija a espécie antes de enviar (scripts/auditar_dinheiro.py).')
