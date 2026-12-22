/* Radar do dia no Painel Geral: bloco visual + texto copia e cola para o WhatsApp do Lori.
   Usa o último dia com os 5 caixas lançados (almoço e jantar de Masseria e Costillas + Garden). */
(function(){
const CASAS = [
  {id:'garden', nome:'Garden', em:'🟢', hex:'#0e8a68', turnos:1},
  {id:'costillas', nome:'Costillas', em:'🟠', hex:'#e0892c', turnos:2},
  {id:'masseria', nome:'Masseria', em:'🍷', hex:'#9a3c5c', turnos:2}];
const ADQ_COR = {'Athos Pay':'#3b3a6b','Athos Pay (Garden)':'#6a5fc4','Sicredi (Garden)':'#5a9a55','Sicredi':'#3f7d3a','PagBank':'#c9a227','Stone':'#2f8f6f','Azulzinha':'#2f6fb5'};
const WD = ['dom','seg','ter','qua','qui','sex','sáb'], WDL = ['Dom','Seg','Ter','Qua','Qui','Sex','Sáb'];
const fm = v => 'R$ ' + v.toLocaleString('pt-BR',{minimumFractionDigits:2,maximumFractionDigits:2});
const mil = v => Math.abs(v) >= 1000 ? (v/1000).toLocaleString('pt-BR',{minimumFractionDigits:1,maximumFractionDigits:1}) + ' mil' : v.toLocaleString('pt-BR',{maximumFractionDigits:0});
const dt = iso => new Date(iso+'T12:00');
const dd = iso => iso.slice(8,10)+'/'+iso.slice(5,7);
const mais = (iso,n) => { const d=dt(iso); d.setDate(d.getDate()+n); return d.toISOString().slice(0,10); };
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');

const WMO = c => c===0?['☀️','Sol']:c<=2?['🌤️','Sol entre nuvens']:c===3?['☁️','Nublado']:c<=48?['🌫️','Neblina']:c<=57?['🌦️','Garoa']:c<=65?['🌧️','Chuva']:c<=67?['🌧️','Chuva congelante']:c<=77?['🌨️','Neve']:c<=81?['🌦️','Pancadas de chuva']:c<=82?['🌧️','Pancadas fortes de chuva']:c<=86?['🌨️','Neve']:['⛈️','Trovoadas'];
async function buscarPrevisao(de, ate){
  const u = `https://api.open-meteo.com/v1/forecast?latitude=-27.43&longitude=-48.46&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max,wind_gusts_10m_max&timezone=America%2FSao_Paulo&start_date=${de}&end_date=${ate}`;
  const r = await fetch(u); if(!r.ok) throw 'previsão'; const j = await r.json(), d = j.daily, out = {de};
  d.time.forEach((t,i)=>{ const [ic,cond] = WMO(d.weather_code[i]); out[t] = {ic, cond, min:d.temperature_2m_min[i], max:d.temperature_2m_max[i], chuva:d.precipitation_probability_max[i]??0, vento:d.wind_gusts_10m_max[i]>=35?d.wind_gusts_10m_max[i]:0}; });
  window.__PREV = out;
}
function itensDoDia(x){ // itens de máquina de um turno: {maq, valor, prazo}
  if(x.itens) return x.itens;
  return Object.entries(x.maq).map(([maq,valor])=>({maq, valor, prazo:null}));
}

window.desenharRadar = function(dados){
  const box = document.getElementById('radar'); if(!box) return;
  if(!document.body.classList.contains('so-radar')){ box.hidden = true; return; }
  const R = window.RADAR || {PRAZOS:{},TAXAS:{},PAGAMENTOS:[],LEMBRETES:[],RESOLVIDOS:[],PRAZOS_A_CONFIRMAR:[]};
  const datas = [...new Set(CASAS.flatMap(c=>Object.keys(dados[c.id]||{})))].sort();
  const completo = d => CASAS.every(c => ((dados[c.id]||{})[d]||[]).length >= c.turnos);
  const ontem = datas.slice().reverse().find(completo);
  if(!ontem){ box.hidden = true; return; }
  const hoje = mais(ontem,1), ym = ontem.slice(0,7);

  // dinheiro: o que cai na conta hoje (por casa e adquirente) e espécie de ontem
  const conta = {}, esp = {}, ontemTot = {}, mes = {}, semPass = {};
  CASAS.forEach(c=>{
    conta[c.id] = {}; esp[c.id] = 0; ontemTot[c.id] = 0; mes[c.id] = 0;
    Object.entries(dados[c.id]||{}).forEach(([d,ts])=>{
      if(d.slice(0,7)===ym && d<=ontem) mes[c.id] += ts.reduce((a,x)=>a+x.total,0);
      ts.forEach(x=>itensDoDia(x).forEach(it=>{
        const pz = it.prazo!=null ? it.prazo : (((R.PRAZOS_FORMA||{})[it.maq]||{})[it.forma] ?? R.PRAZOS[it.maq] ?? 1);
        const liquida = mais(d,pz);
        if((d===ontem && liquida<=hoje) || (d<ontem && liquida===hoje)){
          const liq = it.valor * (1 - ((((R.TAXAS_FORMA||{})[it.maq]||{})[it.forma]) ?? (R.TAXAS[it.maq]||0))/100);
          conta[c.id][it.maq] = (conta[c.id][it.maq]||0) + liq;
        }
      }));
    });
    (dados[c.id][ontem]||[]).forEach(x=>{ esp[c.id] += x.esp; ontemTot[c.id] += x.total; });
    const sp = (dados[c.id]||{})[mais(ontem,-7)]; semPass[c.id] = sp ? sp.reduce((a,x)=>a+x.total,0) : null;
  });
  const sum = o => Object.values(o).reduce((a,b)=>a+b,0);
  const porAdq = {}; CASAS.forEach(c=>Object.entries(conta[c.id]).forEach(([k,v])=>{ if(v>0){ (porAdq[k] ||= {}); porAdq[k][c.id]=v; } }));
  const adqs = Object.entries(porAdq).map(([k,o])=>({k,o,t:sum(o)})).sort((a,b)=>b.t-a.t);
  const contaCasa = Object.fromEntries(CASAS.map(c=>[c.id, sum(conta[c.id])]));
  const contaTot = sum(contaCasa), espTot = sum(esp);
  const temTaxa = Object.values(R.TAXAS||{}).some(t=>t>0) || Object.values(R.TAXAS_FORMA||{}).some(o=>Object.values(o).some(t=>t>0));

  // pagamentos
  const fimSemana = mais(hoje,6);
  const pg = (R.PAGAMENTOS||[]).filter(p=>p.status!=='pago');
  const atras = pg.filter(p=>p.status!=='negociando' && ((p.venc && p.venc < hoje) || p.atrasado));
  const semData = pg.filter(p=>p.status!=='negociando' && !p.venc && !p.atrasado);
  const pHoje = pg.filter(p=>p.status!=='negociando' && p.venc === hoje);
  const pSem = pg.filter(p=>p.status!=='negociando' && p.venc > hoje && p.venc <= fimSemana).sort((a,b)=>a.venc.localeCompare(b.venc));
  const negoc = pg.filter(p=>p.status==='negociando');
  const aPagarHoje = sum(Object.fromEntries(atras.concat(pHoje).map((p,i)=>[i,p.valor||0])));
  const lembr = (R.LEMBRETES||[]).filter(l=>!l.ate || l.ate >= hoje);
  const resolv = (R.RESOLVIDOS||[]).filter(r=>r.em === ontem);
  const infos = (R.INFORMACOES||[]).filter(i=>(!i.de || i.de <= hoje) && (!i.ate || i.ate >= hoje));

  // cobrar (automático)
  const cobrar = [];
  const ult = datas[datas.length-1];
  if(ult !== ontem){
    const f = [];
    CASAS.forEach(c=>{ const ts=(dados[c.id]||{})[ult]||[];
      if(c.turnos===1){ if(!ts.length) f.push(c.nome); }
      else ['Almoço','Jantar'].forEach(t=>{ if(!ts.some(x=>x.t.toLowerCase().startsWith(t.slice(0,3).toLowerCase()))) f.push(t.toLowerCase()+' '+c.nome); }); });
    if(f.length) cobrar.push(`Fichas ${dd(ult)} faltando: ${f.join(', ')}`);
  }
  const g = (dados.garden||{})[ontem]?.[0];
  if(g){
    if(g.vs!=null && Math.abs(g.vs-g.total)>=0.5) cobrar.push(`Garden: sistema ${fm(g.vs)}, ${fm(Math.abs(g.vs-g.total))} ${g.vs>g.total?'acima':'abaixo'} da ficha${g.op?' ('+g.op+')':''}`);
    (g.cf||[]).forEach(t=>cobrar.push('Garden: '+t));
  }
  CASAS.forEach(c=>{ let rec=0; Object.entries(dados[c.id]||{}).forEach(([d,ts])=>{ if(d.slice(0,7)===ym) ts.forEach(x=>rec+=x.rec); });
    if(rec>=1000) cobrar.push(`${c.nome}: R$ ${mil(rec)} a receber (vouchers)`); });

  // tempo de hoje e amanhã: previsão ao vivo (Open-Meteo, Canasvieiras); se não carregar, usa os dados do Garden
  // tempo sempre pela data real (fuso de São Paulo), com a previsão ao vivo de tempo.js
  const hj = new Intl.DateTimeFormat('en-CA',{timeZone:'America/Sao_Paulo'}).format(new Date()), amanha = mais(hj,1);
  const P = window.__PREV && window.__PREV.de === hj ? window.__PREV : null;
  if(!P && window.previsaoCanas && !window.__PREV_PEDIDO){ window.__PREV_PEDIDO = true; window.previsaoCanas().then(()=>window.desenharRadar(dados)).catch(()=>{}); }
  const gU = Object.entries(dados.garden||{}).sort((a,b)=>a[0].localeCompare(b[0])).pop();
  const gData = gU?.[0], gUlt = gU?.[1]?.[0];
  const salvoDia = iso => { if(!gUlt?.clima) return null; const n = Math.round((new Date(iso+'T12:00')-new Date(gData+'T12:00'))/864e5); return n>=0 ? gUlt.clima[n]||null : null; };
  const cH = P?.[hj] || salvoDia(hj), cA = P?.[amanha] || salvoDia(amanha);
  const alertas = (gUlt?.alertas||[]).filter(a=>!a.dia || a.dia>=hj);
  const alH = alertas.filter(a=>(a.dia||hj)===hj), alA = alertas.filter(a=>a.dia===amanha);
  const linhaT = c => `${c.ic||''} ${c.cond} · ${Math.round(c.min)}–${Math.round(c.max)} °C · ${+c.chuva||0}% de chuva${c.almoco!=null?` (almoço ${c.almoco}% · jantar ${c.jantar}%)`:''}${(+c.vento||0)>=35?' · rajadas de '+Math.round(c.vento)+' km/h':''}`;
  const regra = (c, al) => { if(!c) return null; const ch=+c.chuva||0, v=+c.vento||0, tx=(c.cond||'').toLowerCase();
    if(al.length || /trovoad|tempestade|granizo|forte/.test(tx) || ch>=70 || v>=50) return 'avaliar folga ou equipe mínima (escala 5x2)';
    if(/chuva|pancada/.test(tx) || ch>=50 || v>=35) return 'equipe reduzida, resto de sobreaviso'; return null; };
  const tempoHoje = cH ? linhaT(cH) : null, tempoAmanha = cA ? linhaT(cA) : null;
  const escala = regra(cH, alH), escalaA = regra(cA, alA);


  // ===== texto WhatsApp =====
  const MESC = ['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'][+ym.slice(5)-1];
  const cab = `${WDL[dt(hoje).getDay()]} ${dd(hoje)}`;
  // ===== mensagem 1/2: o que fazer =====
  const SEC = []; let A = [];
  const sec = () => { if(A.length) SEC.push(A); A = []; };
  const topo = [];
  atras.forEach(p=>topo.push(`Pagar ${p.quem}${p.o?' ('+p.o+')':''}${p.valor?' · '+fm(p.valor):''} · ATRASADO`));
  pHoje.forEach(p=>topo.push(`Pagar ${p.quem}${p.o?' ('+p.o+')':''}${p.valor?' · '+fm(p.valor):''} · vence hoje`));
  if(escala) topo.push('Escala de hoje: '+escala);
  else if(escalaA) topo.push('Escala de amanhã: '+escalaA);
  lembr.forEach(l=>topo.push(l.t));
  sec(); A.push('🔴 *HOJE*');
  if(topo.length){ topo.slice(0,3).forEach((t,i)=>A.push(`${i+1}. ${t}`)); if(topo.length>3) A.push(`+${topo.length-3} no painel`); }
  else A.push('✅ Nada urgente hoje');
  if(tempoHoje || tempoAmanha){ sec(); A.push('🌤️ *TEMPO*');
    const al = x => `⚠️ Alerta ${x.nivel?x.nivel.toLowerCase()+' ':''}do ${x.fonte}: ${x.t.toLowerCase()}${x.d?', '+x.d.charAt(0).toLowerCase()+x.d.slice(1):''}`;
    if(tempoHoje){ A.push('• Hoje: '+tempoHoje); alH.forEach(x=>A.push(al(x))); }
    if(tempoAmanha){ A.push(`• Amanhã (${dd(amanha)}): `+tempoAmanha); alA.forEach(x=>A.push(al(x))); if(escalaA && !escala) A.push('👥 Amanhã: '+escalaA); else if(escalaA) A.push('👥 Amanhã também: '+escalaA); }
  }
  if(pSem.length || negoc.length || semData.length || aPagarHoje>0){
    sec(); A.push('📅 *PAGAMENTOS*');
    if(aPagarHoje>0) A.push(`💸 A pagar hoje: *R$ ${mil(aPagarHoje)}*`);
    pSem.forEach(p=>A.push(`• ${WDL[dt(p.venc).getDay()]} ${dd(p.venc)} · ${p.quem}${p.o?' · '+p.o:''}${p.valor?' · '+fm(p.valor):''}`));
    if(semData.length) A.push(`• Valor e data a confirmar: ${semData.map(p=>p.quem+(p.o?' ('+p.o+')':'')).join(', ')}`);
    negoc.forEach(p=>A.push(`🤝 Negociando: ${p.quem}${p.o?' · '+p.o:''}${p.valor?' · '+fm(p.valor):''}`));
  }
  if(cobrar.length){ sec(); A.push('⚠️ *COBRAR*'); cobrar.slice(0,5).forEach(t=>A.push('• '+t)); }
  if(infos.length){ sec(); A.push('ℹ️ *INFORMAÇÕES*'); infos.forEach(i=>A.push('• '+i.t)); }
  if(resolv.length){ sec(); A.push('✅ *RESOLVIDO ONTEM*'); resolv.forEach(r=>A.push('• '+r.t)); }
  // ===== mensagem 2/2: números =====
  sec(); const B = A; A.push(`🏦 *Na conta hoje: R$ ${mil(contaTot)}*${temTaxa?'':' (bruto)'}`);
  adqs.forEach(a=>{ const cs = CASAS.filter(c=>a.o[c.id]);
    B.push(`   • ${a.k}: ${mil(a.t)} (${cs.length>1 ? cs.map(c=>c.em+' '+mil(a.o[c.id])).join(' · ') : cs[0].em})`); });
  B.push(`💵 *Espécie de ${dd(ontem)}: R$ ${mil(espTot)}*`, '   ' + CASAS.map(c=>`${c.em} ${mil(esp[c.id])}`).join('  '));
  const varia = (a,b) => (b==null || b<=0) ? '' : (()=>{ const p = Math.round((a/b-1)*100); return p>=0 ? ` ▲${p}%` : ` ▼${-p}%`; })();
  const gSP = CASAS.every(c=>semPass[c.id]!=null) ? sum(semPass) : null;
  sec(); A.push(`📊 *CASAS · ontem (${WDL[dt(ontem).getDay()].toLowerCase()} ${dd(ontem)}) | ${MESC}*`);
  CASAS.forEach(c=>A.push(`${c.em} ${c.nome}: ${mil(ontemTot[c.id])}${varia(ontemTot[c.id], semPass[c.id])} | ${mil(mes[c.id])}`));
  A.push(`*Grupo: ${mil(sum(ontemTot))}${varia(sum(ontemTot), gSP)} | ${mil(sum(mes))}*`);
  const diasMes = new Date(+ym.slice(0,4), +ym.slice(5,7), 0).getDate(), corridos = +ontem.slice(8,10);
  const proj = sum(mes) / corridos * diasMes;
  A.push(`▲▼ = vs ${WDL[dt(ontem).getDay()].toLowerCase()} passado · ritmo: ${mil(sum(mes)/corridos)}/dia → ${MESC} fecha em ~${proj>=1e6 ? (proj/1e6).toLocaleString('pt-BR',{maximumFractionDigits:2})+' mi' : mil(proj)}`);
  A.push('', '📲 Detalhes: gardenfloripa.github.io/fechamento/geral/'); sec();
  // empacota as seções em mensagens curtas (sem "Ler mais" no WhatsApp), sem partir seção
  const LIM = 480, MSG = []; let cur = [];
  const tam = arr => arr.map(x=>x.join('\n')).join('\n\n').length;
  SEC.forEach(x=>{ if(cur.length && tam(cur.concat([x])) > LIM){ MSG.push(cur); cur = []; } cur.push(x); });
  if(cur.length) MSG.push(cur);
  const N = MSG.length;
  const TEXTOS = MSG.map((m,k)=>(k===0?`🧭 *RADAR · ${cab}*\n\n`:'') + m.map(x=>x.join('\n')).join('\n\n'));
  const texto = TEXTOS.join('\n\n'), texto1 = TEXTOS[0], texto2 = TEXTOS[1]||'';

  // ===== visual =====
  const maxAdq = Math.max(1, ...adqs.map(a=>a.t));
  const linhaAdq = adqs.map(a=>`<div class="rc-l"><div class="rc-h"><span><i style="background:${ADQ_COR[a.k]||'#777'}"></i>${a.k} <em class="pz">D+${R.PRAZOS[a.k]??1}${(R.PRAZOS_A_CONFIRMAR||[]).includes(a.k)?' a confirmar':''}</em></span><b>${fm(a.t)}</b></div>
      <div class="rc-t" style="width:${(a.t/maxAdq*100).toFixed(1)}%">${CASAS.filter(c=>a.o[c.id]).map(c=>`<i style="flex:${a.o[c.id]} 1 0;background:${c.hex}" title="${c.nome} ${fm(a.o[c.id])}"></i>`).join('')}</div>
      <div class="rc-s">${CASAS.filter(c=>a.o[c.id]).map(c=>`<span><i style="background:${c.hex}"></i>${c.nome} ${fm(a.o[c.id])}</span>`).join('')}</div></div>`).join('');
  const alHtml = l => l.map(a=>`<div>⚠️ <b>${esc(a.fonte)}${a.nivel?' · '+esc(a.nivel):''}</b>: ${esc(a.t)}${a.d?' · '+esc(a.d):''}</div>`).join('');
  const blocoT = (rot, t, l, e) => t ? `<div class="rt${e?' al':''}"><b>${rot}</b> ${esc(t)}${alHtml(l)}${e?`<div>👥 <b>${esc(e.charAt(0).toUpperCase()+e.slice(1))}</b></div>`:''}</div>` : '';
  const tempoHtml = (tempoHoje||tempoAmanha) ? `<div class="r-tempo">${blocoT('🌤️ Hoje', tempoHoje, alH, escala)}${blocoT('🌥️ Amanhã · '+dd(amanha), tempoAmanha, alA, escalaA)}</div>` : '';
  const maxConta = Math.max(1, ...Object.values(contaCasa));
  const linhaConta = CASAS.map(c=>{
    const segs = Object.entries(conta[c.id]).filter(([,v])=>v>0);
    return `<div class="rc-l"><div class="rc-h"><span><i style="background:${c.hex}"></i>${c.nome}</span><b>${fm(contaCasa[c.id])}</b></div>
      <div class="rc-t" style="width:${(contaCasa[c.id]/maxConta*100).toFixed(1)}%">${segs.map(([k,v])=>`<i style="flex:${v} 1 0;background:${ADQ_COR[k]||'#777'}" title="${k} ${fm(v)}"></i>`).join('')}</div>
      <div class="rc-s">${segs.map(([k,v])=>`<span><i style="background:${ADQ_COR[k]||'#777'}"></i>${k} ${fm(v)} <em>D+${R.PRAZOS[k]??1}${(R.PRAZOS_A_CONFIRMAR||[]).includes(k)?' a confirmar':''}</em></span>`).join('')}</div></div>`;
  }).join('');
  const maxEsp = Math.max(1, ...Object.values(esp));
  const espBars = CASAS.map(c=>`<div class="re-c"><div class="re-b"><i style="height:${Math.max(3,esp[c.id]/maxEsp*100)}%;background:${c.hex}"></i></div><b>${mil(esp[c.id])}</b><span>${c.nome}</span></div>`).join('');
  const pgHtml = (atras.length+pHoje.length+pSem.length+negoc.length+semData.length)
    ? atras.map(p=>`<li class="late"><b>Atrasado · ${p.quem}</b>${esc(p.o||'')}${p.valor?' · '+fm(p.valor):' · valor a confirmar'}${p.venc?' · venceu '+dd(p.venc):''}</li>`).join('')
      + pHoje.map(p=>`<li class="today"><b>Hoje · ${p.quem}</b>${esc(p.o||'')} · ${p.valor?fm(p.valor):''}</li>`).join('')
      + pSem.map(p=>`<li><b>${WDL[dt(p.venc).getDay()]} ${dd(p.venc)} · ${p.quem}</b>${esc(p.o||'')} · ${p.valor?fm(p.valor):''}</li>`).join('')
      + semData.map(p=>`<li class="nodate"><b>${p.quem}</b>${esc(p.o||'')}${p.o?' · ':''}valor e data a confirmar</li>`).join('')
      + negoc.map(p=>`<li class="neg"><b>Negociando · ${p.quem}</b>${esc(p.o||'')}${p.valor?' · '+fm(p.valor):''}</li>`).join('')
    : '<li class="vazio">Nenhum pagamento cadastrado ainda.</li>';

  box.innerHTML = `
  <div class="r-top"><div><div class="r-sig">Radar do dia</div><h2>${WDL[dt(hoje).getDay()]} ${dd(hoje)} <small>· com base nos 5 caixas de ${dd(ontem)}</small></h2></div>
  <div class="r-btns">${TEXTOS.map((t,k)=>`<button id="r-c${k}">Copiar ${k+1}/${N}</button>`).join('')}</div></div>
  <div class="r-kpi">
    <div class="k1"><span>🏦 Na conta hoje</span><b>${fm(contaTot)}</b><small>${temTaxa?'já sem as taxas':'valor bruto · taxas a incluir'}</small></div>
    <div class="k2"><span>💵 Espécie de ontem</span><b>${fm(espTot)}</b><small>dinheiro nos caixas</small></div>
    <div class="k3"><span>💸 A pagar hoje</span><b>${aPagarHoje>0?fm(aPagarHoje):'—'}</b><small>${atras.length?atras.length+' atrasado(s)':'vencendo hoje'}</small></div>
  </div>
  ${tempoHtml}
  <div class="r-grid">
    <div><h3>Na conta hoje, por adquirente</h3>${linhaAdq}<div class="leg-c">${CASAS.map(c=>`<span><i style="background:${c.hex}"></i>${c.nome}</span>`).join('')}</div></div>
    <div><h3>Espécie de ontem por casa</h3><div class="re">${espBars}</div></div>
  </div>
  <div class="r-grid">
    <div><h3>Pagamentos</h3><ul class="r-pg">${pgHtml}</ul></div>
    <div><h3>Cobrar</h3><ul class="r-pg">${cobrar.length?cobrar.map(t=>`<li class="cob">${esc(t)}</li>`).join(''):'<li class="vazio">Nada pendente.</li>'}</ul>
    <h3 style="margin-top:14px">Informações</h3><ul class="r-pg">${infos.length?infos.map(i=>`<li class="inf">${esc(i.t)}</li>`).join(''):'<li class="vazio">Nenhuma informação.</li>'}</ul></div>
  </div>
  <details><summary>Ver o texto do WhatsApp (${N} mensagens)</summary>${TEXTOS.map(t=>`<pre>${esc(t)}</pre>`).join('')}</details>`;
  box.hidden = false;
  const copiar = (id, t, rot) => { const b = document.getElementById(id); b.onclick = async () => {
    try { await navigator.clipboard.writeText(t); }
    catch(e){ const x=document.createElement('textarea'); x.value=t; document.body.appendChild(x); x.select(); document.execCommand('copy'); x.remove(); }
    b.textContent = '✓ Copiado'; b.classList.add('ok'); setTimeout(()=>{ b.textContent=rot; b.classList.remove('ok'); }, 2500); }; };
  TEXTOS.forEach((t,k)=>copiar('r-c'+k, t, `Copiar ${k+1}/${N}`));
  window.__RADAR_MSGS = TEXTOS;
  window.__RADAR_TEXTO = texto; window.__RADAR_1 = texto1; window.__RADAR_2 = texto2;
};
})();
if(window.__DADOS) window.desenharRadar(window.__DADOS);
