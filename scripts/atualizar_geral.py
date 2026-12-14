"""Atualiza a cópia de reserva (SNAPSHOT) do Painel Geral lendo os três painéis.
Uso, na raiz do repositório: python3 scripts/atualizar_geral.py"""
import json, re, subprocess, sys, time, pathlib
from playwright.sync_api import sync_playwright
raiz = pathlib.Path(__file__).resolve().parent.parent
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8765', '-d', str(raiz)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    time.sleep(1)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.goto('http://localhost:8765/geral/'); pg.wait_for_function('window.__DADOS', timeout=15000)
        if 'lido dos três painéis' not in pg.inner_text('#foot'): sys.exit('leitura ao vivo falhou')
        dados = pg.evaluate('window.__DADOS'); b.close()
finally:
    srv.terminate()
arq = raiz / 'geral' / 'index.html'
html = arq.read_text(encoding='utf-8')
novo = 'const SNAPSHOT = ' + json.dumps(dados, ensure_ascii=False) + ';'
html, n = re.subn(r'^const SNAPSHOT = .*;$', lambda m: novo, html, count=1, flags=re.M)
assert n == 1
arq.write_text(html, encoding='utf-8')
print({k: max(v) for k, v in dados.items()})
