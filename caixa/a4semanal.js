// Folha A4 do recibo semanal do extra: holerite em cima, folha de ponto embaixo.
// Usado em recibo-semanal/ (gestão) e na aba "Freelas fixos" dos recibos do caixa.
// folhaSemanalA4({casa, logoBase, nome, cpf, funcao, ini, pag, dias:[7 x {on,ini,fim,intv,valor}], branco, num}) -> HTML
(function(){
const CSS = `/* ---------- folha A4 (econômica: sem fundos, só linhas finas) ---------- */
.folha table{border-collapse:collapse;width:100%;font-size:inherit;margin:0}
.folha th,.folha td{text-align:left;vertical-align:middle;border:0;padding:0;white-space:normal;font-weight:inherit;color:inherit;background:none}
.folha table.pt td,.folha table.pt th{text-align:center}
.folha{width:210mm;height:297mm;background:#fff;box-shadow:0 6px 30px rgba(0,0,0,.18);padding:11mm 13mm;display:flex;flex-direction:column;color:#111;
  font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:8.8pt;line-height:1.35}
.meia{flex:1;display:flex;flex-direction:column;min-height:0}
.meia>*{flex-shrink:0}
.meia.top{flex:none;height:136mm}
.corte{height:10mm;display:flex;align-items:center;gap:3mm;color:#444;font-size:7pt;letter-spacing:.4px}
.corte::before,.corte::after{content:"";flex:1;border-top:.25mm dashed #555}
.cab{display:flex;align-items:center;justify-content:space-between;gap:6mm;padding-bottom:2.4mm;border-bottom:.5mm solid #111}
.cab img{height:9mm;max-width:46mm;object-fit:contain}
.cab .tt{text-align:right}.cab .tt b{display:block;font-size:11pt;letter-spacing:.3px}.cab .tt span{display:block;font-size:7.6pt;color:#2b2b2b}
.info{display:grid;grid-template-columns:1fr 1fr;column-gap:8mm;margin-top:2.6mm}
.info div{display:flex;justify-content:space-between;gap:4mm;padding:1mm 0;border-bottom:.2mm solid #888;font-size:8.4pt}
.info div span{color:#2b2b2b}.info div b{text-align:right;font-weight:600}
table.hol{width:100%;border-collapse:collapse;margin-top:3.4mm;font-size:8.6pt}
table.hol th{font-size:6.8pt;text-transform:uppercase;letter-spacing:.5px;color:#2b2b2b;text-align:left;font-weight:600;padding:0 0 1.2mm;border-bottom:.35mm solid #111}
table.hol td{padding:1.3mm 0;border-bottom:.2mm solid #888}
table.hol .n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
table.hol tr.sub td{border-bottom:.35mm solid #111;font-weight:600}
.liq{display:flex;justify-content:flex-end;align-items:baseline;gap:6mm;margin-top:2.2mm}
.liq span{font-size:8pt;text-transform:uppercase;letter-spacing:.5px;color:#2b2b2b}.liq b{font-size:13pt}
.ext{margin-top:1mm;font-size:8pt;text-align:right;color:#333}
.decl{margin-top:2.6mm;font-size:7.6pt;color:#333}
.sigs{display:grid;grid-template-columns:1fr 1fr;gap:12mm;margin-top:auto;padding-top:10mm}
.sigs div{border-top:.25mm solid #111;padding-top:1mm;text-align:center;font-size:7.6pt}
.sigs div small{display:block;color:#333;font-size:6.8pt}
.local{font-size:7.6pt;color:#333;margin-top:1.8mm}
/* holerite: uma única tabela, todas as linhas verticais alinhadas */
table.hl{width:100%;border-collapse:collapse;table-layout:fixed;font-size:8.4pt;border:.3mm solid #111}
table.hl td,table.hl th{border:.25mm solid #111;padding:1.2mm 2mm;vertical-align:top}
table.hl small{display:block;white-space:nowrap;font-size:6.2pt;text-transform:uppercase;letter-spacing:.4px;color:#2b2b2b;font-weight:400}
table.hl b{font-weight:600}
table.hl .emp{vertical-align:middle}.hl-emp{display:flex;align-items:center;gap:4mm}
.hl-emp img{height:8mm;max-width:32mm;object-fit:contain}.hl-emp div{font-size:7.4pt;line-height:1.3}.hl-emp div b{font-size:8.4pt}
table.hl .tit{text-align:center;vertical-align:middle}.hl .tit b{display:block;font-size:10.5pt;letter-spacing:.3px}.hl .tit span{font-size:7.2pt;display:block}
table.hl th{font-size:6.4pt;text-transform:uppercase;letter-spacing:.4px;font-weight:600;color:#333;text-align:left;padding:1mm 2mm}
table.hl .n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
table.hl .cod{text-align:center}
table.hl tr.it td{border-top:0;border-bottom:0;padding:.9mm 2mm}
table.hl tr.fill td{border-top:0;height:22mm}
table.hl .lq b{font-size:11.5pt}
.bases{display:flex;justify-content:space-between;gap:3mm}.bases span{display:block}
table.hl .dec{font-size:7.1pt;color:#222;vertical-align:top}
table.hl .ass{vertical-align:bottom}.hl-dt{display:flex;justify-content:space-between;font-size:7pt}
.hl-sg{display:grid;grid-template-columns:1fr 1fr;gap:5mm}.hl-ln{border-top:.25mm solid #111;text-align:center;font-size:7pt;padding-top:.8mm;margin-top:13mm}
.via{display:flex;justify-content:space-between;font-size:6.6pt;color:#333;margin-top:1mm}
table.pt{width:100%;border-collapse:collapse;margin-top:3mm;font-size:8.6pt}
table.pt th{font-size:6.6pt;text-transform:uppercase;letter-spacing:.4px;color:#2b2b2b;font-weight:600;padding:1.2mm 1.4mm;border:.25mm solid #333;text-align:center}
table.pt td{border:.25mm solid #333;padding:0 1.4mm;height:8.6mm;text-align:center;font-variant-numeric:tabular-nums}
table.pt td.d{text-align:left;width:22mm}table.pt td.d span{color:#333;font-size:7.4pt;margin-left:1mm}
table.pt td.ass{width:46mm}table.pt tr.folga td{color:#555}
table.pt tr.tot td{font-weight:700;height:7mm}
.folha table.pt.q td{height:4.6mm;font-size:7.8pt}.folha table.pt.q th{padding:.8mm 1.2mm}.folha table.pt.q td.d span{font-size:6.8pt}
.obs{margin-top:2.4mm;font-size:7.4pt;color:#333;border-bottom:.2mm solid #444;padding-bottom:6mm}
`;
if(!document.getElementById('css-a4semanal')){ const st = document.createElement('style'); st.id = 'css-a4semanal'; st.textContent = CSS; document.head.appendChild(st); }
const WD = ['Domingo','Segunda','Terça','Quarta','Quinta','Sexta','Sábado'];
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const r2 = v => Math.round(v*100)/100;
const fm = v => v.toLocaleString('pt-BR',{minimumFractionDigits:2,maximumFractionDigits:2});
const br = iso => iso ? iso.slice(8,10)+'/'+iso.slice(5,7)+'/'+iso.slice(0,4) : '';
const dm = iso => iso.slice(8,10)+'/'+iso.slice(5,7);
const cpfFmt = s => { const d = String(s||'').replace(/\D/g,''); return d.length===11 ? d.replace(/(\d{3})(\d{3})(\d{3})(\d{2})/,'$1.$2.$3-$4') : String(s||''); };
const somaDia = (iso,n) => { const d = new Date(iso+'T12:00'); d.setDate(d.getDate()+n); return d.toISOString().slice(0,10); };
const min = t => { const [h,m] = (t||'0:0').split(':').map(Number); return h*60+m; };
const hTxt = m => `${Math.floor(m/60)}h${String(m%60).padStart(2,'0')}`;
function isoSemana(iso){ const d = new Date(iso+'T12:00'); d.setDate(d.getDate()+3-((d.getDay()+6)%7)); const a = new Date(d.getFullYear(),0,4,12);
  return [d.getFullYear(), 1+Math.round(((d-a)/864e5 - 3 + ((a.getDay()+6)%7))/7)]; }
const U = ['','um','dois','três','quatro','cinco','seis','sete','oito','nove','dez','onze','doze','treze','quatorze','quinze','dezesseis','dezessete','dezoito','dezenove'];
const D = ['','','vinte','trinta','quarenta','cinquenta','sessenta','setenta','oitenta','noventa'];
const C = ['','cento','duzentos','trezentos','quatrocentos','quinhentos','seiscentos','setecentos','oitocentos','novecentos'];
function ate999(n){ if(n===100) return 'cem'; const c=Math.floor(n/100), r=n%100, p=[];
  if(c) p.push(C[c]); if(r){ if(r<20) p.push(U[r]); else { const d=Math.floor(r/10), u=r%10; p.push(u ? D[d]+' e '+U[u] : D[d]); } } return p.join(' e '); }
function extenso(v){ const re = Math.floor(v+1e-9), ce = Math.round((v-re)*100), p = [];
  if(re){ const mil = Math.floor(re/1000), r = re%1000; let s = '';
    if(mil) s = (mil===1?'mil':ate999(mil)+' mil') + (r ? (r<100 || r%100===0 ? ' e ' : ' ') + ate999(r) : '');
    else s = ate999(r);
    p.push(s + (re===1?' real':' reais')); }
  if(ce) p.push(ate999(ce) + (ce===1?' centavo':' centavos'));
  return p.join(' e ') || 'zero reais'; }
function compor(T){ const R = T*36/43, fer = r2(R/12), ter = r2(R/36), dec = r2(R/12), rem = r2(T-fer-ter-dec), dsr = r2(rem/7), hrs = r2(rem-dsr); return {hrs,dsr,rem,fer,ter,dec}; }
window.folhaSemanalA4 = function(o){
  const st = o, c = o.casa;
  const LOGO = {garden: o.logoBase+'garden-escuro.png', costillas: o.logoBase+'costillas.png', masseria: o.logoBase+'masseria.png'};
  const Q = st.tipo === 'quinzenal', N = st.dias.length;
  const dias = st.dias.map((d,i) => { const iso = somaDia(st.ini, i), bruto = (min(d.fim)-min(d.ini)+1440)%1440 || 1440;
    const intv = d.si && d.vi ? ((min(d.vi)-min(d.si)+1440)%1440) : (+d.intv||0), m = d.on ? Math.max(0, bruto - intv) : 0;
    d = Object.assign({}, d, {intv});
    return Object.assign({}, d, {iso, wd: WD[new Date(iso+'T12:00').getDay()], m}); });
  const on = dias.filter(d => d.on), T = st.liquido != null ? +st.liquido : on.reduce((a,d) => a + d.valor, 0), M = on.reduce((a,d) => a + d.m, 0), k = compor(T);
  // jornada semanal (segunda a domingo): o que passar do limite (padrão 44 h) vira hora extra 50%, dentro do mesmo valor total
  const LIM = (st.limiteSemanal != null ? +st.limiteSemanal : 44) * 60, semanas = {};
  dias.forEach(d => { if(!d.on) return; const dt = new Date(d.iso+'T12:00'); dt.setDate(dt.getDate() - (dt.getDay()+6)%7); const kk = dt.toISOString().slice(0,10); semanas[kk] = (semanas[kk]||0) + d.m; });
  const extrasSem = Object.entries(semanas).map(([s0, m]) => ({s0, m, e: Math.max(0, m - LIM)})).filter(x => x.e > 0);
  const E = extrasSem.reduce((a,x) => a + x.e, 0), Nm = M - E;
  const base = (Nm + 1.5*E) ? (k.hrs) / ((Nm + 1.5*E)/60) : 0;
  const vHE = E ? r2(base * 1.5 * E/60) : 0, vHN = r2(k.hrs - vHE);
  const [ano, sem] = isoSemana(st.ini), num0 = `RS-${c.sigla}-${ano}${String(sem).padStart(2,'0')}-${(st.nome||'XX').split(' ').map(p=>p[0]).join('').slice(0,3).toUpperCase()}`, num = o.num ? 'RS-' + o.num : num0;
  const fim = somaDia(st.ini, N - 1), vals = [...new Set(on.map(d => d.valor))];
  const refDiarias = Q ? `${on.length} ${on.length===1?'dia':'dias'}` : on.length ? (vals.length === 1 ? `${on.length} × R$ ${fm(vals[0])}` : `${on.length} diárias`) : '—';
  const vh = base;
  const linha = (cod, desc, ref, prov) => `<tr><td class="c">${cod}</td><td>${desc}</td><td class="n">${ref}</td><td class="n">${prov}</td><td class="n"></td></tr>`;

  const it = (cod, desc, ref, v) => `<tr class="it"><td class="cod">${cod}</td><td>${desc}</td><td class="n">${ref}</td><td class="n">${v}</td><td class="n"></td></tr>`;
  const hol = `<div class="meia top">
  <table class="hl"><colgroup><col style="width:11mm"><col><col style="width:30mm"><col style="width:29mm"><col style="width:29mm"></colgroup>
    <tr><td class="emp" colspan="3"><div class="hl-emp"><img src="${LOGO[c.id]}" alt=""><div><b>${esc(c.razao)}</b><br>CNPJ ${esc(c.cnpj)}<br>${esc(c.end1)}<br>${esc(c.end2)}</div></div></td>
        <td class="tit" colspan="2"><b>RECIBO DE PAGAMENTO</b><span>${Q ? 'Quinzena' : 'Extra semanal'} · ${br(st.ini).slice(0,5)} a ${br(fim)}</span><span>Nº ${esc(num.slice(3))}</span></td></tr>
    <tr><td colspan="2"><small>Nome do colaborador</small><b>${esc(st.nome || '')}</b>&nbsp;</td>
        <td colspan="2"><small>CPF</small><b>${st.cpf ? esc(cpfFmt(st.cpf)) : ''}</b>&nbsp;</td>
        <td><small>Função</small><b>${esc(st.funcao || '')}</b>&nbsp;</td></tr>
    <tr><th class="cod" style="text-align:center">Cód.</th><th>Descrição</th><th class="n">Referência</th><th class="n">Vencimentos</th><th class="n">Descontos</th></tr>
    ${it('001', `Horas normais (${refDiarias})`, hTxt(Nm), fm(vHN))}
    ${E ? it('002', 'Horas extras 50% (acima de ' + (LIM/60) + ' h na semana)', hTxt(E), fm(vHE)) : ''}
    ${it('003', 'Descanso semanal remunerado', '1/6', fm(k.dsr))}
    ${it('004', 'Férias proporcionais', '1/12', fm(k.fer))}
    ${it('005', '1/3 constitucional de férias', '1/3', fm(k.ter))}
    ${it('006', '13º salário proporcional', '1/12', fm(k.dec))}
    <tr class="fill"><td></td><td></td><td></td><td></td><td></td></tr>
    <tr><td colspan="3" style="vertical-align:middle;font-size:7.6pt;color:#222"><small>Valor por extenso</small>${(e => e.charAt(0).toUpperCase() + e.slice(1))(extenso(T))}</td>
        <td class="n"><small>Total vencimentos</small><b>${fm(T)}</b></td><td class="n"><small>Total descontos</small><b>0,00</b></td></tr>
    <tr><td colspan="2"><div class="bases">
          <span><small>Dias</small><b>${on.length}</b></span><span><small>Horas</small><b>${hTxt(M)}</b></span>
          ${Q ? `<span><small>Folgas</small><b>${N - on.length}</b></span>` : `<span><small>Valor da diária</small><b>${vals.length === 1 ? fm(vals[0]) : vals.length ? 'variado' : '—'}</b></span>`}
          <span><small>Valor-hora normal</small><b>${vh ? fm(r2(vh)) : '—'}</b></span><span><small>Forma</small><b>${esc(st.forma || 'Dinheiro')}</b></span></div></td>
        <td><small>Pagamento</small><b>${st.pag ? br(st.pag) : '____/____/______'}</b></td>
        <td class="n lq" colspan="2"><small>Valor líquido ⇒</small><b>R$ ${fm(T)}</b></td></tr>
    <tr><td class="dec" colspan="2">${Q ? 'O valor pago' : 'O valor das diárias'} já inclui as horas trabalhadas e os encargos proporcionais (DSR, férias + 1/3 e 13º), discriminados acima. Declaro ter recebido a importância líquida deste recibo, ${st.forma && st.forma !== 'Dinheiro' ? 'via ' + esc(st.forma) : 'em dinheiro'}, pelos dias da folha de ponto abaixo, dando plena quitação deste período.</td>
        <td class="ass" colspan="3"><div class="hl-dt"><span>${esc(c.cidade)}</span><span>${st.pag ? br(st.pag) : '____/____/______'}</span></div><div class="hl-sg"><div class="hl-ln">Colaborador</div><div class="hl-ln">Responsável · ${esc(c.fantasia)}</div></div></td></tr>
  </table>
  <div class="via"><span>${Q ? `Quinzena ${+st.ini.slice(8,10) <= 15 ? 1 : 2} · ${st.ini.slice(5,7)}/${st.ini.slice(0,4)}` : `Semana ${sem}/${ano}`}</span><span>Via da empresa</span></div>
  </div>`;

  const branco = st.branco, tem4 = dias.some(d => d.si && d.vi), pad = dias.some(d => d.on && d.padrao);
  const intCel = d => tem4 ? `<td>${d.si || '—'}</td><td>${d.vi || '—'}</td>` : `<td>${d.intv ? d.intv + ' min' : '—'}</td>`;
  const linhasPonto = dias.map(d => {
    const dia = `<td class="d">${d.wd}<span>${dm(d.iso)}</span></td>`;
    if(branco) return `<tr>${dia}<td></td>${tem4 ? '<td></td><td></td>' : '<td></td>'}<td></td><td></td><td class="ass"></td></tr>`;
    if(!d.on) return `<tr class="folga">${dia}<td colspan="${tem4 ? 5 : 4}">folga</td><td class="ass"></td></tr>`;
    return `<tr>${dia}<td>${d.ini}${d.padrao ? '*' : ''}</td>${intCel(d)}<td>${d.fim}</td><td>${hTxt(d.m)}</td><td class="ass"></td></tr>`; }).join('');
  const ponto = `<div class="meia">
    <div class="cab"><img src="${LOGO[c.id]}" alt="${esc(c.fantasia)}"><div class="tt"><b>FOLHA DE PONTO ${Q ? 'QUINZENAL' : 'SEMANAL'}</b><span>${esc(st.nome || 'Colaborador')} · ${esc(st.funcao || '')} · ${br(st.ini)} a ${br(fim)}</span><span>${esc(c.razao)} · CNPJ ${esc(c.cnpj)}</span></div></div>
    <table class="pt${N > 8 ? ' q' : ''}"><tr><th>Dia</th><th>Entrada</th>${tem4 ? '<th>Saída intervalo</th><th>Volta intervalo</th>' : '<th>Intervalo</th>'}<th>Saída</th><th>Horas</th><th>Assinatura do colaborador</th></tr>
      ${linhasPonto}
      <tr class="tot"><td class="d">Total</td><td colspan="${tem4 ? 4 : 3}" style="text-align:left">${branco ? '' : on.length + (on.length===1?' dia':' dias')}</td><td>${branco ? '' : hTxt(M)}</td><td></td></tr>
    </table>
    <div class="obs">Observações:${E ? ' Horas extras: ' + extrasSem.map(x => { const f = somaDia(x.s0, 6); return `semana ${dm(x.s0 < st.ini ? st.ini : x.s0)} a ${dm(f > fim ? fim : f)}: ${hTxt(x.m)} trabalhadas, ${hTxt(x.e)} extras`; }).join('; ') + '.' : ''}${pad ? ' * horário sem marcação no ponto, lançado pela jornada padrão.' : ''}${st.obs ? ' ' + esc(st.obs) : ''}</div>
    <div class="sigs"><div>${esc(st.nome || 'Colaborador')}<small>Confirmo os dias e horários</small></div><div>Gerente · ${esc(c.fantasia)}<small>Conferido por</small></div></div>
  </div>`;


  return `<div class="folha f-${c.id}">${hol}<div class="corte">✂</div>${ponto}</div>`;
};
})();
