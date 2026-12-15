// Gera garden/index.html (versão simples, padrão Costillas/Masseria) a partir do DAYS do painel completo.
const fs=require('fs');
const repo=process.argv[2];
const html=fs.readFileSync(repo+'/index.html','utf8');
const i=html.indexOf('const DAYS = [');let d=0,j=i+13;for(;j<html.length;j++){const c=html[j];if(c=='[')d++;else if(c==']'){d--;if(!d)break;}}
const ALL=new Function('return '+html.slice(i+13,j+1))();
const MES='2026-12';
const DAYS=ALL.filter(x=>x.data.startsWith(MES)).sort((a,b)=>a.data<b.data?-1:1);
const fm=v=>'R$ '+v.toLocaleString('pt-BR',{minimumFractionDigits:2,maximumFractionDigits:2});
const dd=iso=>iso.slice(8,10)+'/'+iso.slice(5,7);
const WD=['dom','seg','ter','qua','qui','sex','sáb'];const wd=iso=>WD[new Date(iso+'T12:00').getDay()];
const ORD=['Stone','Azulzinha','PagBank'];
const rows=DAYS.map(x=>{const maq={};let esp=0;const forma={};
  x.recebimentos.forEach(r=>{if(r.maq==='Caixa')esp+=r.valor;else{maq[r.maq]=(maq[r.maq]||0)+r.valor;forma[r.forma]=(forma[r.forma]||0)+r.valor;}});
  const m=Object.values(maq).reduce((a,b)=>a+b,0);
  return {data:x.data,op:x.operador||'—',maq,esp,m,forma,total:m+esp,obs:(x.confirmar||[]).map(c=>c.t)};});
const tot={m:0,esp:0,total:0},adq={},forma={};
rows.forEach(r=>{tot.m+=r.m;tot.esp+=r.esp;tot.total+=r.total;for(const k in r.maq)adq[k]=(adq[k]||0)+r.maq[k];for(const k in r.forma)forma[k]=(forma[k]||0)+r.forma[k];});
const ini=dd(rows[0].data),fim=dd(rows[rows.length-1].data);
const media=tot.total/rows.length;
const best=rows.reduce((a,b)=>b.total>a.total?b:a);
const maqNomes=Object.keys(adq).sort((a,b)=>ORD.indexOf(a)-ORD.indexOf(b));
const pct=v=>Math.round(v/tot.total*100);
const lista=[...maqNomes.map(k=>[k,adq[k]]),['Espécie',tot.esp]].sort((a,b)=>b[1]-a[1]);
const mx=lista[0][1];
const bars=lista.map(([n,v],ix)=>`<div class="bar${ix?'':' top'}"><div class="bl"><span>${n} <em>${pct(v)}%</em></span><b>${fm(v)}</b></div><div class="track"><i style="width:${(v/mx*100).toFixed(1)}%"></i></div></div>`).join('');
const FC={'Crédito':'var(--brand)','PIX':'#2fa37f','Débito':'#8fcfb7'};
const fl=Object.entries(forma).sort((a,b)=>b[1]-a[1]);
const split=fl.map(([k,v])=>{const p=v/tot.m*100;const lab=k==='Débito'?'Déb.':k;return `<div style="width:${p.toFixed(1)}%;background:${FC[k]||'#b9ada1'}">${p>=8?lab+' '+Math.round(p)+'%':''}</div>`;}).join('\n');
const maqTxt=r=>maqNomes.filter(k=>r.maq[k]).map(k=>`${k} ${fm(r.maq[k])}`).join('<br>')||'—';
const ult=rows[rows.length-1];
// Taxa de serviço (relatório do sistema): do último dia e acumulada no mês, só dos dias em que o relatório veio.
const TSV=(()=>{const com=DAYS.filter(x=>x.servico);const ul=DAYS[DAYS.length-1];return {n:com.length,mes:com.reduce((a,x)=>a+x.servico.total,0),dia:ul.servico?ul.servico.total:null};})();
// Regra da escala 5x2 (igual à do Painel Geral): alerta oficial (Inmet, Defesa Civil), tempestade/trovoada/granizo, chuva >= 70% ou vento >= 50 km/h => folga ou equipe mínima; pancadas/garoa, chuva >= 50% ou vento >= 35 km/h => equipe reduzida.
const cAm=(DAYS[DAYS.length-1].clima||[])[1];
let alerta='';
if(cAm){const ch=+cAm.chuva||0,txt=(cAm.cond||'').toLowerCase();
  const al=DAYS[DAYS.length-1].alertas||[],v=+cAm.vento||0;
  const forte=al.length>0||/trovoad|tempestade|granizo|forte/.test(txt)||ch>=70||v>=50, media=!forte&&(/chuva|pancada|garoa/.test(txt)||ch>=50||v>=35);
  const amanha=(()=>{const d=new Date(ult.data+'T12:00');d.setDate(d.getDate()+1);return d.toISOString().slice(0,10);})();
  if(forte||media) alerta=`<section class="resumo"><h2>⚠️ Escala de amanhã · ${dd(amanha)} <small>(${wd(amanha)})</small></h2>${al.map(a=>`<p style="margin:0 0 4px"><b>${a.fonte}${a.nivel?' · alerta '+a.nivel.toLowerCase():''}: ${a.t}</b>${a.d?' · '+a.d:''}${a.vale?' · '+a.vale:''}</p>`).join('')}<p style="margin:0">${cAm.ic||''} ${cAm.cond} · ${cAm.min}–${cAm.max} °C · chuva ${cAm.chuva}%${cAm.vento?' · vento até '+cAm.vento+' km/h':''}</p><p style="margin:6px 0 0"><b>${forte?'Avaliar folga coletiva ou equipe mínima':'Equipe reduzida, com o resto de sobreaviso'}</b>, contando como folga da escala 5x2.</p></section>`;}
const ultMaq=maqNomes.filter(k=>ult.maq[k]).map(k=>`<div><span>${k}</span><span>${fm(ult.maq[k])}</span></div>`).join('');
const linhas=[...rows].reverse().map(r=>`<tr><td>${dd(r.data)} <em>${wd(r.data)}</em></td><td>${r.op}</td><td>${maqTxt(r)}</td><td>${fm(r.esp)}</td><td>—</td><td><b>${fm(r.total)}</b></td></tr>`+(r.obs.length?`<tr class="obs"><td colspan="6"><div>A conferir: ${r.obs.join(' · ')}</div></td></tr>`:'')).join('');
const css=fs.readFileSync(repo+'/costillas/index.html','utf8').match(/<style>([\s\S]*?)<\/style>/)[1]
 .replace('--brand:#8f2a1c;--brand2:#cf6a4c;--soft:#f6e6df','--brand:#0e6b52;--brand2:#2fa37f;--soft:#e3f2ec')
 .replace('.card.hl span,.card.hl small{color:#f1d3ca}','.card.hl span,.card.hl small{color:#cdeee2}')
 .replace('.resumo{background:var(--soft);border-color:#ecd0c4}','.resumo{background:var(--soft);border-color:#bfe2d4}');
const hoje=new Date().toLocaleDateString('pt-BR',{timeZone:'America/Sao_Paulo'});
const out=`<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Painel Garden · Dezembro 2026</title>
<style>${css}</style>
</head><body>
<header><div class="hw"><nav class="nav"><a href="../geral/">← Painel Geral</a><a href="../costillas/">Costillas</a><a href="../masseria/">Masseria</a><a href="../">Painel completo do Garden</a><a href="../caixa/garden-1c4d64/">Caixa e recibos</a></nav><div class="sig">NOAH | Método GPS · Operação Blindada</div><h1>Garden · Dezembro 2026</h1>
<p>Faturamento por adquirente · fichas de ${ini} a ${fim}</p></div></header>
<main>
${alerta}
<section><h2>Acumulado do mês <small>· ${ini.slice(0,2)} a ${fim}</small></h2>
<div class="grid">
<div class="card hl"><span>Total geral</span><b>${fm(tot.total)}</b><small>máquinas + espécie</small></div>
<div class="card "><span>Máquinas</span><b>${fm(tot.m)}</b><small>${maqNomes.join(' + ')}</small></div>
<div class="card "><span>Espécie</span><b>${fm(tot.esp)}</b></div>
${TSV.n?`<div class="card "><span>Taxa de serviço</span><b>${fm(TSV.mes)}</b><small>acumulado · ${TSV.n} de ${rows.length} dias com relatório${TSV.dia!==null?` · ${dd(ult.data)}: ${fm(TSV.dia)}`:""}</small></div>`:""}
<div class="card "><span>Média por dia</span><b>${fm(media)}</b><small>${rows.length} dias · melhor ${dd(best.data)}</small></div>
</div>
<p class="note">O Garden não teve vendas a receber (vouchers ou grupos) no período.</p></section>

<section><h2>Adquirentes <small>· acumulado do mês</small></h2>
${bars}
<div class="split" style="margin-top:16px">
${split}</div>
<p class="note">Máquinas: ${fl.map(([k,v])=>`${k==='PIX'?k:k.toLowerCase()} ${fm(v)}`).join(' · ')}. A Azulzinha está somada como do mesmo CNPJ do Garden. A PagBank aparece a partir de 10/12.</p>
</section>

<section><h2>Último dia · ${dd(ult.data)} <small>(${wd(ult.data)}) · ${fm(ult.total)}</small></h2>
<div class="turnos"><div class="turno"><div class="th"><b>Dia todo</b><span>${ult.op}</span></div>${ultMaq}<div><span>Espécie</span><span>${fm(ult.esp)}</span></div><div><span>A receber</span><span>—</span></div><div><span>Total</span><b>${fm(ult.total)}</b></div></div>
<div class="turno"><div class="th"><b>Comparação</b><span>mês</span></div><div><span>Média por dia</span><span>${fm(media)}</span></div><div><span>Último dia × média</span><span>${(ult.total>=media?'+':'')+Math.round((ult.total/media-1)*100)}%</span></div><div><span>Melhor dia</span><span>${dd(best.data)} · ${fm(best.total)}</span></div></div></div></section>

<section><h2>Por dia</h2><div class="scroll"><table>
<tr><th>Data</th><th>Caixa</th><th>Máquinas</th><th>Espécie</th><th>A receber</th><th>Total</th></tr>
${linhas}</table></div>
<p class="note">Total = máquinas + espécie, como nas fichas. O Garden abre em turno único (o dia todo). Despesas, equipe, CMV e conciliação ficam no <a href="../">painel completo</a>.</p></section>
<section id="diarias" data-casa="garden"></section>
</main>
<footer>Painel Garden · NOAH | Método GPS · atualizado em ${hoje}</footer>
<script>(function(){var v=Date.now();function L(s,f){var e=document.createElement("script");e.src=s+"?v="+v;if(f)e.onload=f;document.body.appendChild(e)}L("../caixa/dados.js",function(){L("../caixa/diarias.js")})})()</script>
</body></html>
`;
fs.mkdirSync(repo+'/garden',{recursive:true});
fs.writeFileSync(repo+'/garden/index.html',out);
console.log('ok',fm(tot.total),fm(tot.m),fm(tot.esp),adq,forma);
