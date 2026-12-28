// Uma "gaveta" por casa neste aparelho: cadastro, recibos, numeração e funções do Garden, do Costillas e da Masseria nunca se misturam,
// mesmo que os três links sejam abertos no mesmo navegador. Chaves: rd_<coisa>__<casa>.
// As chaves antigas (rd_colab, rd_hist...), comuns às três casas, ficam intactas e só servem para trazer o que já existia.
window.GAVETA = function(casa){
  const ld = (k, d) => { try{ return JSON.parse(localStorage.getItem(k)) ?? d; }catch(e){ return d; } };
  const sv = (k, v) => { try{ localStorage.setItem(k, JSON.stringify(v)); return true; }catch(e){ return false; } };
  const norm = s => String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/\s+/g,' ').trim();
  const K = Object.fromEntries(['colab','func','hist','seq','pref','fora'].map(n => [n, `rd_${n}__${casa}`]));
  const vHist = ld('rd_hist', []), vColab = ld('rd_colab', []), vSeq = ld('rd_seq', {});
  const temRecibo = (c, cs) => vHist.some(h => !h.cancelado && (!cs || h.casa === cs) && (h.colabId === c.id || norm(h.nome) === norm(c.nome)));

  // recibos antigos: cada um vai para a gaveta da casa em que foi emitido (repete a cada abertura, sem duplicar)
  const hist = ld(K.hist, []), antes = hist.length;
  vHist.forEach(h => { if(h.casa === casa && !hist.some(x => x.n === h.n && x.criado === h.criado)) hist.push(h); });
  if(hist.length !== antes) sv(K.hist, hist);
  // numeração: continua de onde parou
  const seq = ld(K.seq, {}); let mudou = false;
  [casa, casa + '_S'].forEach(k => { const v = Math.max(seq[k]||0, vSeq[k]||0); if(v !== (seq[k]||0)){ seq[k] = v; mudou = true; } });
  if(mudou) sv(K.seq, seq);
  // cadastro: só na primeira vez, e só quem já tem recibo válido nesta casa
  if(ld(K.colab, null) === null) sv(K.colab, vColab.filter(c => temRecibo(c, casa)));
  if(ld(K.func, null) === null && ld('rd_func', null)) sv(K.func, ld('rd_func', []));
  if(ld(K.pref, null) === null) sv(K.pref, Object.assign({larg:'80'}, ld('rd_pref', {}), {casa}));

  return {K, hist: () => ld(K.hist, []),
    // cadastro antigo sem nenhum recibo: não dá para saber a casa, então a pessoa confirma
    semCasa(){ const res = ld('rd_com_casa', []), fora = ld(K.fora, []); return vColab.filter(c => !temRecibo(c) && !res.includes(c.id) && !fora.includes(c.id)); },
    ehDaqui(id){ sv('rd_com_casa', ld('rd_com_casa', []).concat(id)); },
    naoEhDaqui(id){ sv(K.fora, ld(K.fora, []).concat(id)); }};
};
