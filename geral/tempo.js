/* Tempo em Canasvieiras, sempre pela data real (fuso de São Paulo).
   Previsão ao vivo do Open-Meteo (mesmos modelos GFS/ECMWF de Windguru e Windfinder), atualizada a cada abertura.
   Se o Open-Meteo não responder, usa a previsão salva no fechamento do Garden, só para hoje em diante.
   Alertas oficiais (Inmet/Defesa Civil) vêm do fechamento do Garden e aparecem só até o dia em que valem. */
(function(){
const LAT = -27.43, LON = -48.46;
const WD = ['dom','seg','ter','qua','qui','sex','sáb'];
const hojeSP = () => new Intl.DateTimeFormat('en-CA',{timeZone:'America/Sao_Paulo'}).format(new Date());
const mais = (iso,n) => { const d=new Date(iso+'T12:00'); d.setDate(d.getDate()+n); return d.toISOString().slice(0,10); };
const dd = iso => iso.slice(8,10)+'/'+iso.slice(5,7);
const wd = iso => WD[new Date(iso+'T12:00').getDay()];
const WMO = c => c===0?['☀️','Sol']:c<=2?['🌤️','Sol entre nuvens']:c===3?['☁️','Nublado']:c<=48?['🌫️','Neblina']:c<=57?['🌦️','Garoa']:c<=65?['🌧️','Chuva']:c<=67?['🌧️','Chuva congelante']:c<=77?['🌨️','Neve']:c<=81?['🌦️','Pancadas de chuva']:c<=82?['🌧️','Pancadas fortes']:c<=86?['🌨️','Neve']:['⛈️','Trovoadas'];

let PROMESSA = null;
window.previsaoCanas = function(){
  if(PROMESSA) return PROMESSA;
  const de = hojeSP(), ate = mais(de,3);
  const u = `https://api.open-meteo.com/v1/forecast?latitude=${LAT}&longitude=${LON}&timezone=America%2FSao_Paulo&start_date=${de}&end_date=${ate}`
    + `&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max,precipitation_sum,wind_gusts_10m_max`
    + `&hourly=precipitation_probability,weather_code`;
  PROMESSA = fetch(u,{cache:'no-store'}).then(r=>{ if(!r.ok) throw 'previsão'; return r.json(); }).then(j=>{
    const d = j.daily, h = j.hourly, out = {hoje:de, dias:{}, fonte:'ao vivo', hora:new Date().toLocaleTimeString('pt-BR',{hour:'2-digit',minute:'2-digit',timeZone:'America/Sao_Paulo'})};
    d.time.forEach((t,i)=>{
      const [ic,cond] = WMO(d.weather_code[i]);
      const faixa = (a,b) => { let m=0; h.time.forEach((ht,k)=>{ if(ht.slice(0,10)===t){ const hr=+ht.slice(11,13); if(hr>=a && hr<=b) m=Math.max(m,h.precipitation_probability[k]??0); } }); return m; };
      out.dias[t] = {ic, cond, min:Math.round(d.temperature_2m_min[i]), max:Math.round(d.temperature_2m_max[i]),
        chuva:d.precipitation_probability_max[i]??0, mm:Math.round((d.precipitation_sum[i]||0)*10)/10,
        vento:Math.round(d.wind_gusts_10m_max[i]||0), almoco:faixa(11,15), jantar:faixa(18,23)};
    });
    window.__PREV = Object.assign({de}, out.dias);
    return out;
  });
  return PROMESSA;
};

function regra(c, al){
  if(!c) return null;
  const ch=+c.chuva||0, v=+c.vento||0, tx=(c.cond||'').toLowerCase();
  if((al||[]).length || /trovoad|tempestade|granizo|forte/.test(tx) || ch>=70 || v>=50) return 'forte';
  if(/chuva|pancada|garoa/.test(tx) || ch>=50 || v>=35) return 'media';
  return null;
}

window.desenharTempoVivo = function(salvo){
  const box = document.getElementById('tempo'); if(!box) return;
  const hoje = hojeSP(), amanha = mais(hoje,1);
  const alertas = ((salvo && salvo.alertas) || []).filter(a => !a.dia || a.dia >= hoje);
  const pintar = (P) => {
    const dias = [0,1,2,3].map(n=>mais(hoje,n)).filter(d=>P.dias[d]);
    if(!dias.length){ box.hidden = true; return; }
    const alD = d => alertas.filter(a=>(a.dia||hoje)===d);
    const nH = regra(P.dias[hoje], alD(hoje)), nA = regra(P.dias[amanha], alD(amanha));
    const pior = nH==='forte'||nA==='forte' ? 'forte' : (nH||nA) ? 'media' : null;
    const rot = d => d===hoje ? 'Hoje' : d===amanha ? 'Amanhã' : wd(d).charAt(0).toUpperCase()+wd(d).slice(1);
    const card = d => { const c = P.dias[d], n = regra(c, alD(d));
      return `<div class="td${n?' '+n:''}"><div class="td-h"><b>${rot(d)}</b> <small>${dd(d)}</small></div>
        <div class="td-i">${c.ic}</div><div class="td-c">${c.cond}</div><div class="td-t">${c.min}–${c.max} °C</div>
        <div class="td-r">💧 ${c.chuva}%${c.mm?` · ${String(c.mm).replace('.',',')} mm`:''}</div>
        ${c.vento?`<div class="td-r">💨 rajadas ${c.vento} km/h</div>`:''}
        ${c.almoco!=null && d<=amanha ? `<div class="td-p"><span>Almoço ${c.almoco}%</span><span>Jantar ${c.jantar}%</span></div>`:''}</div>`; };
    const esc = (n, quando) => n==='forte' ? `<p class="te-esc"><b>${quando}: avaliar folga coletiva ou equipe mínima</b> nas três casas, contando como folga da escala 5x2.</p>`
      : n==='media' ? `<p class="te-esc"><b>${quando}: equipe reduzida</b>, com o resto de sobreaviso.</p>` : '';
    box.className = 'tempo-v' + (pior ? ' '+pior : '');
    box.innerHTML = `<div class="te-top"><h2>🌤️ Tempo em Canasvieiras <small>· ${P.fonte==='ao vivo' ? 'previsão ao vivo, atualizada às '+P.hora : 'previsão salva no fechamento de '+dd(P.base)}</small></h2>
      <a href="https://www.windfinder.com/forecast/canasvieiras" target="_blank" rel="noopener">Abrir no Windfinder →</a></div>
      ${alertas.map(a=>`<p class="te-al"><span class="al">${a.fonte}${a.nivel?' · '+a.nivel:''}</span><b>${a.t}</b>${a.d?': '+a.d:''} · ${a.dia===amanha?'amanhã':a.dia&&a.dia!==hoje?dd(a.dia):'hoje'}${a.vale?' · '+a.vale:''}</p>`).join('')}
      ${esc(nH,'Hoje')}${esc(nA,'Amanhã ('+dd(amanha)+')')}
      <div class="te-dias">${dias.map(card).join('')}</div>`;
    box.hidden = false;
  };
  window.previsaoCanas().then(pintar).catch(()=>{
    // reserva: previsão salva no último fechamento do Garden, só de hoje em diante
    if(!salvo || !salvo.clima){ box.hidden = true; return; }
    const P = {fonte:'salva', base:salvo.data, dias:{}};
    salvo.clima.forEach((c,i)=>{ const d = mais(salvo.data,i); if(c && c.min!=null && d>=hoje) P.dias[d] = Object.assign({}, c, {almoco:null}); });
    pintar(P);
  });
};
})();
