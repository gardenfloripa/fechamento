// Conferência das diárias de extras (recibos × ficha do caixa). Usado nos painéis.
// Uso: <section id="diarias"></section> <script src=".../caixa/dados.js"></script> <script src=".../caixa/diarias.js"></script>
// O atributo data-casa da seção filtra a casa (garden, costillas, masseria); sem ele, mostra as três.
(function(){
  const box = document.getElementById('diarias'); if(!box || !window.CAIXA) return;
  const PL = window.CAIXA.planilha || {}, D0 = window.CAIXA.diarias;
  if(PL.url){
    box.innerHTML = '<h2>Diárias de extras</h2><p style="color:#70675d;font-size:13px">Carregando os recibos da planilha…</p>';
    fetch(PL.url + '?desde=' + D0.inicio).then(r => r.json()).then(j => {
      const vistos = new Set((D0.recibos||[]).map(r => r.casa+'|'+r.n+'|'+r.data));
      const extra = (j.recibos||[]).filter(r => !r.cancelado && !vistos.has(r.casa+'|'+r.n+'|'+r.data));
      desenhar(Object.assign({}, D0, {recibos:(D0.recibos||[]).concat(extra)}), 'planilha');
    }).catch(() => desenhar(D0, 'falhou'));
  } else desenhar(D0, '');
  function desenhar(D, fonte){
  const casaF = box.dataset.casa || '';
  const NOMES = {garden:'Garden', costillas:'Costillas', masseria:'Masseria'};
  const fm = v => 'R$ ' + v.toLocaleString('pt-BR',{minimumFractionDigits:2,maximumFractionDigits:2});
  const dd = iso => iso.slice(8,10)+'/'+iso.slice(5,7);
  const norm = s => String(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/\s+/g,' ').trim();
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const mesmo = (a,b) => { const x = norm(a), y = norm(b); if(!x || !y) return false; return x === y || x.split(' ')[0] === y.split(' ')[0]; };
  const st = document.createElement('style');
  st.textContent = `#diarias .dx-g{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}@media(min-width:720px){#diarias .dx-g{grid-template-columns:repeat(4,1fr)}}
#diarias .dx-c{background:#f4f1ec;border-radius:10px;padding:10px 12px}#diarias .dx-c span{display:block;font-size:12px;color:#70675d}#diarias .dx-c b{display:block;font-size:18px;font-variant-numeric:tabular-nums}
#diarias .dx-a{list-style:none;margin:10px 0 0;padding:0}#diarias .dx-a li{border-left:4px solid #b7791f;background:#fbf3e4;border-radius:8px;padding:8px 11px;margin:6px 0;font-size:13px}
#diarias .dx-a li.alta{border-color:#b42318;background:#fbe9e7}#diarias .dx-a li.ok{border-color:#1f7a52;background:#e7f4ee}
#diarias table{width:100%;border-collapse:collapse;font-size:12.5px;margin-top:10px}#diarias th,#diarias td{text-align:left;padding:6px;border-bottom:1px solid #e7dfd5;white-space:nowrap}
#diarias th{font-size:11px;color:#70675d;text-transform:uppercase}#diarias .dx-s{overflow-x:auto}
#diarias .dx-t{display:inline-block;font-size:10.5px;font-weight:700;border-radius:4px;padding:1px 6px;color:#fff;background:#5f6b7a}
#diarias .dx-t.ok{background:#1f7a52}#diarias .dx-t.alta{background:#b42318}#diarias .dx-t.media{background:#b7791f}
#diarias .dx-n{font-size:12px;color:#70675d;margin:10px 0 0}
#diarias .dx-c.bad{background:#fbe9e7}#diarias .dx-a li small{color:#70675d;font-size:12px}
#diarias .dx-mais>summary{cursor:pointer;font-size:13px;font-weight:600;color:#70675d;margin:8px 0}
#diarias .dx-dias{margin-top:12px}#diarias .dx-h{font-size:13px;font-weight:700;margin-bottom:4px}#diarias .dx-h small{font-weight:400;color:#70675d}
#diarias .dx-d{border-bottom:1px solid #e7dfd5}#diarias .dx-d>summary{display:flex;flex-wrap:wrap;align-items:center;gap:4px 12px;padding:8px 2px;cursor:pointer;font-size:13px;list-style:none}
#diarias .dx-d>summary::-webkit-details-marker{display:none}#diarias .dx-d>summary::before{content:'▸';color:#70675d}#diarias .dx-d[open]>summary::before{content:'▾'}
#diarias .dx-dd{font-weight:700;min-width:40px}#diarias .dx-cs{min-width:72px}#diarias .dx-q{color:#70675d;min-width:70px}#diarias .dx-v{font-weight:700;font-variant-numeric:tabular-nums;min-width:90px}
#diarias .dx-d table{margin:0 0 8px}`;
  document.head.appendChild(st);

  const noFiltro = x => x.data >= D.inicio && (!casaF || x.casa === casaF);
  const recs = (D.recibos||[]).filter(noFiltro), cx = (D.caixa||[]).filter(noFiltro);
  const usados = new Set(), linhas = [], alertas = [];
  recs.forEach(r => {
    const i = cx.findIndex((c,k) => !usados.has(k) && c.casa === r.casa && c.data === r.data && mesmo(c.nome, r.nome));
    let s;
    if(i >= 0){ usados.add(i); const c = cx[i];
      if(Math.abs(c.valor - r.valor) > 0.009){ s = {k:'alta', t:'valor diferente'}; alertas.push({nv:'alta', g:'valor', casa:r.casa, data:r.data, nome:r.nome, v:r.valor, t:`${NOMES[r.casa]} ${dd(r.data)} · ${r.nome}: recibo de ${fm(r.valor)} e ${fm(c.valor)} no caixa.`}); }
      else s = {k:'ok', t:'conferido'}; }
    else if(r.data <= ((D.fichas||{})[r.casa] || '')){ s = {k:'alta', t:'fora do caixa'}; alertas.push({nv:'alta', g:'fora', casa:r.casa, data:r.data, nome:r.nome, v:r.valor, t:''}); }
    else s = {k:'', t:'aguarda ficha'};
    linhas.push({...r, s});
  });
  cx.forEach((c,k) => { if(usados.has(k)) return;
    if(D.manualAte && c.data <= D.manualAte){ usados.add(k);
      linhas.push({n:'manual', casa:c.casa, data:c.data, nome:c.nome||'(sem nome)', funcao:'', ini:'', fim:'', horas:null, valor:c.valor, pag:c.pag||'', s:{k:'ok', t:'recibo manual'}}); return; }
    alertas.push({nv:'alta', g:'semrec', casa:c.casa, data:c.data, nome:c.nome||'extra', v:c.valor, t:''});
    linhas.push({n:'—', casa:c.casa, data:c.data, nome:c.nome||'(sem nome)', funcao:'', ini:'', fim:'', horas:null, valor:c.valor, pag:c.pag||'', s:{k:'alta', t:'sem recibo'}}); });
  // jornada e frequência (o grupo todo conta para a frequência, porque é o mesmo grupo econômico)
  const todos = (D.recibos||[]).filter(x => x.data >= D.inicio);
  const semanal = r => /-S\d/.test(String(r.n||''));
  recs.forEach(r => { if(!semanal(r) && r.horas > 10) alertas.push({nv:'alta', g:'jornada', casa:r.casa, data:r.data, nome:`${r.nome} (${String(r.horas).replace('.',',')} h)`, v:0, t:''}); });
  const vistos = new Set();
  recs.forEach(r => {
    const d0 = new Date(r.data+'T12:00'); d0.setDate(d0.getDate()-6); const ini = d0.toISOString().slice(0,10);
    if(semanal(r)) return;
    const qt = todos.filter(x => !semanal(x) && norm(x.nome) === norm(r.nome) && x.data >= ini && x.data <= r.data).length;
    if(qt >= 3 && !vistos.has(norm(r.nome))){ vistos.add(norm(r.nome)); alertas.push({nv:'media', g:'freq', nome:`${r.nome} (${qt})`, v:0, t:''}); }
  });
  const man = linhas.filter(l => l.n === 'manual');
  const tot = recs.reduce((a,r) => a + r.valor, 0) + man.reduce((a,l) => a + l.valor, 0), conf = linhas.filter(l => l.s.k === 'ok').length;
  const semRec = cx.filter((c,k) => !usados.has(k)).reduce((a,c) => a + c.valor, 0);
  linhas.sort((a,b) => b.data.localeCompare(a.data));
  // publica o resultado da conferência para o Painel Geral (Olhar hoje)
  window.__DIARIAS = {semRec, n: cx.filter((c,k) => !usados.has(k)).length, fonte, inicio: D.inicio};
  try{ document.dispatchEvent(new CustomEvent('diarias-prontas')); }catch(e){}
  // ---- alertas agrupados: uma linha por casa + dia + tipo ----
  const nomes = l => { const n = l.map(x=>x.nome); return n.length <= 4 ? n.join(', ') : n.slice(0,4).join(', ') + ` e mais ${n.length-4}`; };
  const soma = l => l.reduce((a,x)=>a+(x.v||0),0);
  const TIPO = {semrec:['pagas no caixa sem recibo','pagas sem recibo'], fora:['com recibo fora da ficha do caixa','recibo fora da ficha'], valor:['com valor diferente entre recibo e caixa','valor diferente'], jornada:['com jornada acima de 10 h','jornada > 10 h']};
  const grupos = {};
  alertas.filter(a=>a.g && a.g!=='freq').forEach(a=>{ const k = a.data+'|'+a.casa+'|'+a.g; (grupos[k] ||= []).push(a); });
  const linhasAl = Object.entries(grupos).sort((a,b)=>b[0].localeCompare(a[0])).map(([k,l])=>{ const [data,casa,g] = k.split('|');
    return {nv:'alta', html:`<b>${NOMES[casa]} ${dd(data)}</b> · ${l.length} ${l.length>1?'diárias':'diária'} ${TIPO[g][0]}${soma(l)?` · <b>${fm(soma(l))}</b>`:''}<br><small>${esc(nomes(l))}</small>`}; });
  const freq = alertas.filter(a=>a.g==='freq');
  if(freq.length) linhasAl.push({nv:'media', html:`<b>Extras frequentes</b> (3 ou mais diárias em 7 dias) · avaliar contratação, pode caracterizar vínculo<br><small>${esc(nomes(freq))}</small>`});
  const MAXA = 4, vis = linhasAl.slice(0,MAXA), resto = linhasAl.slice(MAXA);
  const liA = a => `<li class="${a.nv}">⚠️ ${a.html}</li>`;
  const okMsg = `<li class="ok">${!linhas.length ? 'Nenhuma diária registrada ainda.' : linhas.some(l => l.s.k === '') ? `Nenhum problema até agora · ${linhas.filter(l => l.s.k === '').length} aguardando a ficha do caixa.` : 'Todas as diárias batem com o caixa.'}</li>`;
  // ---- resumo por dia e casa (detalhe recolhido) ----
  const porDia = {};
  linhas.forEach(l=>{ const k = l.data+'|'+l.casa; (porDia[k] ||= []).push(l); });
  const dias = Object.entries(porDia).sort((a,b)=>b[0].localeCompare(a[0]));
  const tag = l => { const c = {}; l.forEach(x=>c[x.s.k+'|'+x.s.t]=(c[x.s.k+'|'+x.s.t]||0)+1); return Object.entries(c).map(([k,n])=>{ const [cl,t]=k.split('|'); return `<span class="dx-t ${cl}">${n} ${t}</span>`; }).join(' '); };
  const linhaDia = ([k,l]) => { const [data,casa] = k.split('|');
    return `<details class="dx-d"><summary><span class="dx-dd">${dd(data)}</span>${casaF?'':`<span class="dx-cs">${NOMES[casa]}</span>`}<span class="dx-q">${l.length} ${l.length>1?'diárias':'diária'}</span><span class="dx-v">${fm(soma(l.map(x=>({v:x.valor}))))}</span><span class="dx-st">${tag(l)}</span></summary>
      <table>${l.map(x=>`<tr><td>${esc(x.n)}</td><td>${esc(x.nome)}</td><td>${esc(x.funcao)}${x.ini?` · ${x.ini}–${x.fim}`:''}</td><td>${fm(x.valor)}</td><td><span class="dx-t ${x.s.k}">${x.s.t}</span></td></tr>`).join('')}</table></details>`; };
  const MAXD = 5;
  box.innerHTML = `<h2>Diárias de extras <small>· recibos × caixa, desde ${dd(D.inicio)}</small></h2>
  <div class="dx-g"><div class="dx-c"><span>Diárias com recibo</span><b>${recs.length + man.length}</b>${man.length?`<small style="display:block;font-size:11px;color:#70675d">${man.length} manuais</small>`:''}</div><div class="dx-c"><span>Total em recibos</span><b>${fm(tot)}</b></div>
  <div class="dx-c"><span>Conferidas no caixa</span><b>${conf} de ${linhas.length}</b></div><div class="dx-c${semRec>0?' bad':''}"><span>Pago sem recibo</span><b>${fm(semRec)}</b></div></div>
  <ul class="dx-a">${linhasAl.length ? vis.map(liA).join('') : okMsg}</ul>
  ${resto.length ? `<details class="dx-mais"><summary>Ver mais ${resto.length} ${resto.length>1?'alertas':'alerta'}</summary><ul class="dx-a">${resto.map(liA).join('')}</ul></details>` : ''}
  ${dias.length ? `<div class="dx-dias"><div class="dx-h">Por dia <small>· toque para ver os nomes</small></div>${dias.slice(0,MAXD).map(linhaDia).join('')}
    ${dias.length>MAXD ? `<details class="dx-mais"><summary>Ver dias anteriores (${dias.length-MAXD})</summary>${dias.slice(MAXD).map(linhaDia).join('')}</details>` : ''}</div>` : ''}
  <p class="dx-n">${fonte === 'planilha' ? 'Recibos lidos agora da planilha, na hora em que são emitidos. ' : fonte === 'falhou' ? '<b>Não consegui ler a planilha agora; mostrando só os recibos já lançados.</b> ' : ''}Os recibos são emitidos no Painel do Caixa e conferidos com a ficha de cada fechamento. Diárias pagas sem recibo, recibos fora da ficha, valores diferentes, jornadas acima de 10 h e o mesmo extra 3 vezes ou mais em 7 dias geram alerta.</p>`;
  }
})();
