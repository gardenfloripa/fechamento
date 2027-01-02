// Gera garden/index.html (versão simples, padrão Costillas/Masseria) a partir do DAYS do painel completo.
const fs=require('fs');
const repo=process.argv[2];
const html=fs.readFileSync(repo+'/index.html','utf8');
const i=html.indexOf('const DAYS = [');let d=0,j=i+13;for(;j<html.length;j++){const c=html[j];if(c=='[')d++;else if(c==']'){d--;if(!d)break;}}
const ALL=new Function('return '+html.slice(i+13,j+1))();
const MESES_OK=[...new Set(ALL.map(x=>x.data.slice(0,7)))].filter(m=>m>='2026-12').sort();
const ULT_MES=MESES_OK[MESES_OK.length-1];
const MES=process.env.MES||ULT_MES, ATUAL=(MES===ULT_MES), P=ATUAL?'../':'../../';
const _MN=['Janeiro','Fevereiro','Março','Abril','Maio','Junho','Julho','Agosto','Setembro','Outubro','Novembro','Dezembro'];
const MES_NOME=_MN[+MES.slice(5)-1]+' '+MES.slice(0,4), OUTROS=MESES_OK.filter(m=>m!==MES).reverse();
const NAVM=(ATUAL?'':'<a href="../">Mês atual</a>')+OUTROS.filter(m=>m!==ULT_MES).map(m=>`<a href="${ATUAL?'':'../'}${m}/">${_MN[+m.slice(5)-1]} ${m.slice(0,4)}</a>`).join('');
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
// Escala de amanhã: calculada no navegador, sempre pelo dia em que o painel é aberto (fuso de São Paulo).
// Previsão ao vivo do Open-Meteo (../geral/tempo.js); se falhar, usa a previsão salva no último fechamento.
// Regra 5x2 (igual à do Painel Geral): alerta oficial, tempestade/trovoada/granizo, chuva >= 70% ou rajada >= 50 km/h => folga ou equipe mínima;
// pancadas/garoa/chuva, chuva >= 50% ou rajada >= 35 km/h => equipe reduzida.
const ultD=DAYS[DAYS.length-1];
const SALVO=JSON.stringify({data:ultD.data, clima:ultD.clima||[], alertas:ultD.alertas||[]});
const alerta=`<section class="resumo" id="escala" hidden></section>
<script src="${P}geral/tempo.js?v=${Date.now()}"></script>
<script>(function(){
var SALVO=${SALVO};
var WD=['dom','seg','ter','qua','qui','sex','sáb'];
function hojeSP(){return new Intl.DateTimeFormat('en-CA',{timeZone:'America/Sao_Paulo'}).format(new Date());}
function mais(iso,n){var d=new Date(iso+'T12:00');d.setDate(d.getDate()+n);return d.toISOString().slice(0,10);}
function dd(iso){return iso.slice(8,10)+'/'+iso.slice(5,7);}
function regra(c,al){if(!c)return null;var ch=+c.chuva||0,v=+c.vento||0,tx=(c.cond||'').toLowerCase();
  if(al.length||/trovoad|tempestade|granizo|forte/.test(tx)||ch>=70||v>=50)return 'forte';
  if(/chuva|pancada|garoa/.test(tx)||ch>=50||v>=35)return 'media';return null;}
var hoje=hojeSP(),am=mais(hoje,1);
var al=(SALVO.alertas||[]).filter(function(a){return a.dia===am;});
function pintar(c,fonte){var box=document.getElementById('escala');var n=regra(c,al);if(!c||!n){box.hidden=true;return;}
  box.innerHTML='<h2>⚠️ Escala de amanhã · '+dd(am)+' <small>('+WD[new Date(am+'T12:00').getDay()]+')</small></h2>'
   +al.map(function(a){return '<p style="margin:0 0 4px"><b>'+a.fonte+(a.nivel?' · alerta '+a.nivel.toLowerCase():'')+': '+a.t+'</b>'+(a.d?' · '+a.d:'')+(a.vale?' · '+a.vale:'')+'</p>';}).join('')
   +'<p style="margin:0">'+(c.ic||'')+' '+c.cond+' · '+c.min+'–'+c.max+' °C · chuva '+c.chuva+'%'+(c.vento?' · rajadas até '+c.vento+' km/h':'')+'</p>'
   +'<p style="margin:6px 0 0"><b>'+(n==='forte'?'Avaliar folga coletiva ou equipe mínima':'Equipe reduzida, com o resto de sobreaviso')+'</b>, contando como folga da escala 5x2.</p>'
   +'<p class="note" style="margin:6px 0 0">'+fonte+'</p>';
  box.hidden=false;}
function reserva(){var i=SALVO.clima.findIndex(function(c,k){return c&&c.min!=null&&mais(SALVO.data,k)===am;});
  if(i<0){document.getElementById('escala').hidden=true;return;}pintar(SALVO.clima[i],'Previsão salva no fechamento de '+dd(SALVO.data)+'.');}
if(window.previsaoCanas){window.previsaoCanas().then(function(P){var c=P.dias[am];if(c)pintar(c,'Previsão ao vivo (Open-Meteo), atualizada às '+P.hora+'.');else reserva();}).catch(reserva);}else reserva();
})();</script>`;
const ultMaq=maqNomes.filter(k=>ult.maq[k]).map(k=>`<div><span>${k}</span><span>${fm(ult.maq[k])}</span></div>`).join('');
const linhas=[...rows].reverse().map(r=>`<tr><td>${dd(r.data)} <em>${wd(r.data)}</em></td><td>${r.op}</td><td>${maqTxt(r)}</td><td>${fm(r.esp)}</td><td>—</td><td><b>${fm(r.total)}</b></td></tr>`+(r.obs.length?`<tr class="obs"><td colspan="6"><div>A conferir: ${r.obs.join(' · ')}</div></td></tr>`:'')).join('');
const css=fs.readFileSync(repo+'/costillas/index.html','utf8').match(/<style>([\s\S]*?)<\/style>/)[1]
 .replace('--brand:#8f2a1c;--brand2:#cf6a4c;--soft:#f6e6df','--brand:#0e6b52;--brand2:#2fa37f;--soft:#e3f2ec')
 .replace('.card.hl span,.card.hl small{color:#f1d3ca}','.card.hl span,.card.hl small{color:#cdeee2}')
 .replace('.resumo{background:var(--soft);border-color:#ecd0c4}','.resumo{background:var(--soft);border-color:#bfe2d4}');
const hoje=new Date().toLocaleDateString('pt-BR',{timeZone:'America/Sao_Paulo'});
const out=`<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Painel Garden · ${MES_NOME}</title>
<style>${css}</style>
</head><body>
<header><div class="hw"><nav class="nav"><a href="${P}geral/">← Painel Geral</a><a href="${P}costillas/">Costillas</a><a href="${P}masseria/">Masseria</a><a href="${P}">Painel completo do Garden</a><a href="${P}caixa/garden-1c4d64/">Caixa e recibos</a>${NAVM}</nav><div class="sig">NOAH | Método GPS · Operação Blindada</div><h1>Garden · ${MES_NOME}</h1>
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
<p class="note">Máquinas: ${fl.map(([k,v])=>`${k==='PIX'?k:k.toLowerCase()} ${fm(v)}`).join(' · ')}. A Azulzinha está somada como do mesmo CNPJ do Garden.${MES==='2026-12'?' A PagBank aparece a partir de 10/12.':''}</p>
</section>

<section><h2>Último dia · ${dd(ult.data)} <small>(${wd(ult.data)}) · ${fm(ult.total)}</small></h2>
<div class="turnos"><div class="turno"><div class="th"><b>Dia todo</b><span>${ult.op}</span></div>${ultMaq}<div><span>Espécie</span><span>${fm(ult.esp)}</span></div><div><span>A receber</span><span>—</span></div><div><span>Total</span><b>${fm(ult.total)}</b></div></div>
<div class="turno"><div class="th"><b>Comparação</b><span>mês</span></div><div><span>Média por dia</span><span>${fm(media)}</span></div><div><span>Último dia × média</span><span>${(ult.total>=media?'+':'')+Math.round((ult.total/media-1)*100)}%</span></div><div><span>Melhor dia</span><span>${dd(best.data)} · ${fm(best.total)}</span></div></div></div></section>

<section><h2>Por dia</h2><div class="scroll"><table>
<tr><th>Data</th><th>Caixa</th><th>Máquinas</th><th>Espécie</th><th>A receber</th><th>Total</th></tr>
${linhas}</table></div>
<p class="note">Total = máquinas + espécie, como nas fichas. O Garden abre em turno único (o dia todo). Despesas, equipe, CMV e conciliação ficam no <a href="${P}">painel completo</a>.</p></section>
<section id="diarias" data-casa="garden"></section>
</main>
<footer>Painel Garden · NOAH | Método GPS · atualizado em ${hoje}</footer>
<script>(function(){var v=Date.now();function L(s,f){var e=document.createElement("script");e.src=s+"?v="+v;if(f)e.onload=f;document.body.appendChild(e)}L("${P}caixa/dados.js",function(){L("${P}caixa/diarias.js")})})()</script>
</body></html>
`;
const DIR=repo+'/garden'+(ATUAL?'':'/'+MES);
fs.mkdirSync(DIR,{recursive:true});
fs.writeFileSync(DIR+'/index.html',out);
if(!process.env.MES) for(const m of OUTROS) require('child_process').execFileSync(process.execPath,[__filename,repo],{env:{...process.env,MES:m},stdio:'inherit'});

if(ATUAL)// Ticket médio por dia (cartão/PIX ÷ nº de pagamentos, só recebimentos com "trans"), para o gráfico do Painel do Caixa do Garden.
{
  const serie = ALL.filter(x=>x.data>='2026-12').sort((a,b)=>a.data<b.data?-1:1).map(x => { let v = 0, n = 0; x.recebimentos.forEach(r => { if (r.trans && r.maq !== 'Caixa' && !/dinheiro/i.test(r.forma || '')) { v += r.valor; n += r.trans; } }); return n ? {d: x.data, v: Math.round(v * 100) / 100, n, t: Math.round(v / n * 100) / 100} : null; }).filter(Boolean);
  fs.writeFileSync(repo + '/caixa/ticket-garden.js', '/* Gerado por scripts/gerar_garden.js a cada fechamento do Garden. Ticket médio = cartão/PIX ÷ nº de pagamentos. */\nwindow.TICKET_GARDEN = ' + JSON.stringify(serie) + ';\n');
}
console.log('ok',fm(tot.total),fm(tot.m),fm(tot.esp),adq,forma);
