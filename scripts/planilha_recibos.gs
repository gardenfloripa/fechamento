/**
 * Planilha dos recibos de diária (Garden · Costillas · Masseria)
 * Projeto do Apps Script ligado à planilha "Recibos de diária - Garden Costillas Masseria" (ID abaixo), publicado como app da Web.
 * Cada recibo emitido no Painel do Caixa entra numa linha da aba "Recibos".
 * O CPF fica só na planilha: a leitura pública (doGet) devolve os recibos sem CPF.
 */
const CHAVE = 'gfc-recibos-2026';   // a mesma que está em caixa/dados.js (planilha.chave)
const ABA = 'Recibos';
const PLANILHA_ID = '18PZzjvOYvl81aInhje5vqV7ja-0UZPgPut0z7teL404';
const COLS = ['n','casa','data','nome','cpf','funcao','ini','fim','intervalo_min','horas','valor','pagamento','criado','cancelado','recebido_em'];

function aba_() {
  const ss = SpreadsheetApp.openById(PLANILHA_ID);
  let sh = ss.getSheetByName(ABA);
  if (!sh) { sh = ss.insertSheet(ABA); sh.appendRow(COLS); sh.setFrozenRows(1); sh.getRange(1, 1, 1, COLS.length).setFontWeight('bold'); }
  return sh;
}
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

function doPost(e) {
  const lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    const d = JSON.parse(e.postData.contents || '{}');
    if (d.chave !== CHAVE) return json_({ok: false, erro: 'chave'});
    const sh = aba_(), dados = sh.getDataRange().getValues();
    const iN = COLS.indexOf('n'), iC = COLS.indexOf('criado'), iX = COLS.indexOf('cancelado');
    const linha = dados.findIndex((r, i) => i > 0 && r[iN] === d.n && String(r[iC]) === String(d.criado));
    if (d.acao === 'cancelar') {
      if (linha > 0) sh.getRange(linha + 1, iX + 1).setValue(d.cancelado || new Date().toISOString());
      return json_({ok: true});
    }
    if (linha > 0) return json_({ok: true, repetido: true});
    const r = {n: d.n, casa: d.casa, data: d.data, nome: d.nome, cpf: d.cpf || '', funcao: d.funcao, ini: d.ini, fim: d.fim,
      intervalo_min: d.intv, horas: Math.round(d.min / 6) / 10, valor: d.valor, pagamento: d.pag, criado: d.criado,
      cancelado: d.cancelado || '', recebido_em: new Date().toISOString()};
    const TEXTO = ['cpf', 'data', 'ini', 'fim', 'criado', 'recebido_em'];   // gravados como texto, sem conversão automática
    sh.appendRow(COLS.map(c => TEXTO.includes(c) && r[c] !== '' ? "'" + r[c] : r[c]));
    return json_({ok: true});
  } finally { lock.releaseLock(); }
}

function doGet(e) {
  const desde = (e && e.parameter && e.parameter.desde) || '2000-01-01';
  const dados = aba_().getDataRange().getValues(), cab = dados.shift();
  const tz = 'America/Sao_Paulo';
  const recibos = dados.map(r => Object.fromEntries(cab.map((c, i) => [c, Object.prototype.toString.call(r[i]) === '[object Date]' ? Utilities.formatDate(r[i], tz, c === 'data' ? 'yyyy-MM-dd' : "HH:mm") : r[i]])))
    .filter(r => r.n && String(r.data) >= desde)
    .map(r => ({n: r.n, casa: r.casa, data: String(r.data), nome: r.nome, funcao: r.funcao, ini: String(r.ini), fim: String(r.fim),
      horas: +r.horas, valor: +r.valor, pag: r.pagamento, cancelado: !!r.cancelado}));
  return json_({ok: true, recibos: recibos});
}
