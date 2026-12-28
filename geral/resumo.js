/* Resumo rápido para o Lori (geral/?resumo): uma tela, só o que decide o dia.
   Os números vêm de window.__RES, montado pelo Painel Geral com os mesmos cálculos do painel (nada salvo à mão). */
(function(){
  if(!/[?&]resumo\b/.test(location.search)) return;
  document.documentElement.classList.add('modo-resumo');
  const css = document.createElement('style');
  css.textContent = `
  html.modo-resumo body{background:#f3efe9}
  html.modo-resumo main > *:not(#lori), html.modo-resumo .menu, html.modo-resumo .acessos, html.modo-resumo #vercompleto, html.modo-resumo footer{display:none!important}
  html.modo-resumo header{padding-bottom:14px}
  html.modo-resumo main{background:transparent!important;box-shadow:none!important;border:0!important;padding-left:12px;padding-right:12px}
  #lori .duo .mid{font-size:22px;white-space:nowrap}
  #lori{background:transparent!important;box-shadow:none!important;border:0!important;padding:4px 0 0!important;max-width:560px;margin:0 auto;display:flex;flex-direction:column;gap:10px;padding-top:4px}
  #lori .cx{background:#fff;border-radius:16px;padding:14px 16px;box-shadow:0 1px 0 #0000000d}
  #lori .lb{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#8a7f72;margin:0 0 4px}
  #lori .big{font-size:34px;font-weight:800;line-height:1.05;letter-spacing:-.01em}
  #lori .mid{font-size:24px;font-weight:800;line-height:1.1}
  #lori .sub{font-size:14.5px;color:#5c544b;margin-top:4px}
  #lori .up{color:#1a7f4b;font-weight:800}#lori .dn{color:#c0392b;font-weight:800}#lori .eq{color:#8a7f72;font-weight:700}
  #lori .lin{display:flex;align-items:center;gap:8px;font-size:15.5px;padding:6px 0;border-top:1px solid #f0ebe4}
  #lori .lin:first-of-type{border-top:0}
  #lori .lin i{width:10px;height:10px;border-radius:50%;flex:none}
  #lori .lin span{flex:1}#lori .lin b{font-variant-numeric:tabular-nums}
  #lori .lin em{font-style:normal;min-width:58px;text-align:right;font-size:14px}
  #lori .duo{display:grid;grid-template-columns:1fr 1fr;gap:10px}
  #lori .al{background:#fff6e6;border:2px solid #f0c36a}
  #lori .al ul{margin:6px 0 0;padding:0;list-style:none}#lori .al li{font-size:15px;padding:7px 0;border-top:1px solid #f3dfb5}#lori .al li:first-child{border-top:0}
  #lori .ok{background:#e9f6ee;border:2px solid #9fd5b4;font-size:17px;font-weight:700;color:#1a7f4b}
  #lori .rk{font-size:15px;line-height:1.6}
  #lori .vai{display:block;text-align:center;padding:13px;border-radius:14px;background:#2b2620;color:#fff;font-weight:700;text-decoration:none;font-size:15px}
  #lori .nota{font-size:12px;color:#8a7f72;text-align:center;margin:0}
  @media(max-width:380px){#lori .big{font-size:30px}#lori .mid{font-size:21px}}`;
  document.head.appendChild(css);

  const seta = (a,b) => { if(a==null||!b) return ''; const p=(a/b-1)*100; if(Math.abs(p)<0.5) return '<span class="eq">= 0%</span>'; return `<span class="${p>0?'up':'dn'}">${p>0?'▲':'▼'} ${Math.abs(p).toFixed(0)}%</span>`; };

  window.montaResumo = function(){
    const R = window.__RES, box = document.getElementById('lori'); if(!R || !box) return;
    const quando = R.ehOntem ? 'Ontem' : 'Último dia fechado';
    const hojeDD = R.dd(R.hoje);
    const olhar = (R.olhar||[]).filter(t=>!(/ficha faltando/.test(t) && t.replace(/<[^>]+>/g,'').match(/\(([^)]*)\)/) && t.replace(/<[^>]+>/g,'').match(/\(([^)]*)\)/)[1].split(',').every(x=>x.trim().startsWith(hojeDD)))); const dx = R.dxTxt && R.dxTxt(); if(dx && !olhar.includes(dx)) olhar.push(dx);
    const med = ['🥇','🥈','🥉'];
    box.innerHTML = `
    <div class="cx">
      <p class="lb">${quando} · ${R.wd(R.ontemC)} ${R.dd(R.ontemC)}</p>
      <div class="big">${R.fm(R.gOntem)}</div>
      <div class="sub">${R.gSP?seta(R.gOntem,R.gSP)+` vs ${R.wd(R.ontemC)} passado`:''}</div>
      <div style="margin-top:8px">${R.casas.map(c=>`<div class="lin"><i style="background:${c.hex}"></i><span>${c.nome}</span><b>${R.fk(c.v)}</b><em>${seta(c.v,c.ant)}</em></div>`).join('')}</div>
    </div>
    ${olhar.length ? `<div class="cx al"><p class="lb">⚠️ Decidir / olhar hoje</p><ul>${olhar.slice(0,3).map(t=>`<li>${t}</li>`).join('')}</ul></div>` : `<div class="cx ok">✓ Nada fora do normal hoje</div>`}
    <div class="duo">
      <div class="cx"><p class="lb">💰 Cai na conta ${R.diaConta===R.hoje?'hoje':R.dd(R.diaConta)}</p><div class="mid">${R.fk(R.entraT)}</div><div class="sub">+ ${R.fk(R.espOntem)} em espécie</div></div>
      <div class="cx"><p class="lb">📥 A receber</p><div class="mid">${R.fk(R.recT)}</div><div class="sub">vouchers e grupos</div></div>
    </div>
    <div class="cx">
      <p class="lb">📅 ${R.mes} até agora</p>
      <div class="mid">${R.fm(R.G)}</div>
      <div class="sub">no ritmo atual fecha em <b>~R$ ${R.curto(R.proj)}</b> · média ${R.fk(R.medDia)}/dia</div>
    </div>
    <div class="cx">
      <p class="lb">🏁 Semana · desde ${R.dd(R.iniSem)}</p>
      <div class="rk">${R.rank.map((r,k)=>`${med[k]||''} <b>${r.nome}</b> ${R.fk(r.t)} ${r.p!=null?seta(100+r.p,100):''}`).join('<br>')}</div>
    </div>
    <a class="vai" href="./">📊 Abrir painel completo</a>
    <p class="nota">Receita = máquinas + espécie. Setas: comparação com o mesmo dia (ou semana) anterior.</p>`;
    box.hidden = false;
    const h = document.querySelector('header h1'); if(h) h.textContent = 'Resumo do Lori';
    document.title = 'Resumo · Painel Geral';
  };
  if(window.__RES) window.montaResumo();
  document.addEventListener('diarias-prontas', ()=>window.montaResumo && window.montaResumo());
})();
