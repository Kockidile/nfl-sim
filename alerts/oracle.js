/* alerts/oracle.js: BTC 15-minute phone alerts. Watches Coinbase BTC-USD and the open Kalshi KXBTC15M
   window every 15 seconds and pushes BUY / SELL alerts to your phone through ntfy (free app, no account).
   Rules live in alerts/rules.js. Every alert and its result goes to data/alerts/log.csv.
   Runs in GitHub Actions (.github/workflows/btc-alerts.yml). Needs the NTFY_TOPIC secret.
   Usage: node alerts/oracle.js          run for RUN_MINUTES (default 340)
          node alerts/oracle.js --test   send one test notification and exit */
const fs = require('fs'), path = require('path');
const E = require('../docs/btc-engine.js');
const R = require('./rules.js');

const env = process.env, cfg = R.config();
const TOPIC = (env.NTFY_TOPIC || '').trim(), SERVER = (env.NTFY_SERVER || 'https://ntfy.sh').replace(/\/$/, '');
const PAGE = env.ALERT_PAGE || 'https://kockidile.github.io/nfl-sim/btc.html';
const TZ = env.ALERT_TZ || 'Asia/Tokyo';
const QUIET = (env.ALERT_QUIET || '').trim();               // e.g. "1-8": no new BUY alerts 01:00-07:59 in ALERT_TZ
const RUN_MS = (+env.RUN_MINUTES || 340) * 60000, POLL = 15000;
const DIR = path.join(__dirname, '..', 'data', 'alerts'), LOG = path.join(DIR, 'log.csv'), STATE = path.join(DIR, 'state.json');
const CB = 'https://api.exchange.coinbase.com/products/BTC-USD', KA = 'https://api.elections.kalshi.com/trade-api/v2';
const L = { A: 'ABOVE', B: 'BELOW' }, cs = x => Math.round(x * 100) + '¢';
const usd = x => '$' + Math.round(x).toLocaleString('en-US');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const say = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);

/* ---------- push ---------- */
/* HTTP headers must be ASCII; ntfy decodes RFC 2047, which keeps emoji and ¢ intact */
const hdr = s => /^[\x20-\x7e]*$/.test(s) ? s : '=?UTF-8?B?' + Buffer.from(s).toString('base64') + '?=';
async function push(title, body, { prio = 4, tags = '' } = {}) {
  if (!TOPIC) { say('[no topic]', title, '|', body.replace(/\n/g, ' | ')); return }
  for (let i = 0; i < 3; i++) {
    try {
      const r = await fetch(`${SERVER}/${encodeURIComponent(TOPIC)}`, { method: 'POST', body,
        headers: { Title: hdr(title), Priority: String(prio), Tags: tags, Click: PAGE } });
      if (r.ok) { say('pushed:', title); return } say('push HTTP', r.status);
    } catch (e) { say('push failed:', e.message) }
    await sleep(2000);
  }
}

/* ---------- feeds ---------- */
async function getJSON(u) {
  const r = await fetch(u, { headers: { 'User-Agent': 'btc15-alerts', Accept: 'application/json' }, signal: AbortSignal.timeout(10000) });
  if (!r.ok) throw new Error(`HTTP ${r.status} ${u.split('?')[0]}`); return r.json();
}
const C = { by: {}, at: {} };
async function candles(now) {
  for (const tf of E.TF) {
    const every = tf.g === 60 ? 55000 : 240000;
    if (now - (C.at[tf.k] || 0) < every) continue;
    const d = await getJSON(`${CB}/candles?granularity=${tf.g}`);
    if (Array.isArray(d) && d.length) { C.by[tf.k] = d.map(x => ({ t: x[0] * 1000, l: +x[1], h: +x[2], o: +x[3], c: +x[4], v: +x[5] })).sort((a, b) => a.t - b.t); C.at[tf.k] = now }
  }
}
const kc = (m, f) => { const d = m[f + '_dollars']; if (d != null && d !== '') return +d; const v = m[f]; return v == null ? null : v / 100 };
const ok = x => x != null && x > 0 && x < 1 ? x : null;
async function kalshi(end) {
  const d = await getJSON(`${KA}/markets?series_ticker=KXBTC15M&status=open&limit=20`);
  const m = (d.markets || []).find(x => Math.abs(Date.parse(x.close_time) - end) < 60000);
  if (!m) return null;
  return { ticker: m.ticker, K: m.floor_strike != null ? +m.floor_strike : null, ya: ok(kc(m, 'yes_ask')), na: ok(kc(m, 'no_ask')), yb: ok(kc(m, 'yes_bid')), nb: ok(kc(m, 'no_bid')) };
}

/* ---------- state & log ---------- */
let S = { w: {} };
try { S = JSON.parse(fs.readFileSync(STATE, 'utf8')) } catch (e) {}
const save = () => { fs.mkdirSync(DIR, { recursive: true }); fs.writeFileSync(STATE, JSON.stringify(S)) };
const HEAD = 'window_utc,ticker,target,side,entry,model,edge,entry_left_s,exit,exit_px,exit_left_s,result,pl_c,engine';
function readLog() { try { return fs.readFileSync(LOG, 'utf8').trim().split('\n').slice(1).filter(Boolean).map(r => r.split(',')) } catch (e) { return [] } }
function record() {
  const rows = readLog(), n = rows.length; if (!n) return 'Live record: first alert';
  const p = rows.map(r => +r[12]), w = p.filter(x => x > 0).length, avg = p.reduce((a, x) => a + x, 0) / n;
  return `Live record: ${n} alert${n === 1 ? '' : 's'}, ${Math.round(w / n * 100)}% won, ${avg >= 0 ? '+' : '−'}${Math.abs(avg).toFixed(1)}¢ avg`;
}
let REPLAY = ''; try { const j = JSON.parse(fs.readFileSync(path.join(__dirname, 'replay.json'), 'utf8')); if (j.all && j.all.n) REPLAY = `Backtest: ${j.all.avg_c >= 0 ? '+' : '−'}${Math.abs(j.all.avg_c).toFixed(1)}¢ avg over ${j.all.n.toLocaleString('en-US')} alerts` } catch (e) {}

async function settle(now) {
  for (const [ws, W] of Object.entries(S.w)) {
    const end = +ws + 900000; if (now < end + 20000) continue;
    if (!W.buy) { if (now > end + 3600000) delete S.w[ws]; continue }
    let y = null;
    try { const m = (await getJSON(`${KA}/markets/${W.ticker}`)).market; if (m && (m.result === 'yes' || m.result === 'no')) y = m.result === 'yes' ? 1 : 0 } catch (e) {}
    if (y == null && now > end + 20 * 60000 && W.lastPx != null) y = W.lastPx > W.buy.K ? 1 : 0;   // fallback: Coinbase price
    if (y == null) continue;
    const pl = R.pl(W, y), x = W.exit;
    fs.mkdirSync(DIR, { recursive: true }); if (!fs.existsSync(LOG)) fs.writeFileSync(LOG, HEAD + '\n');
    fs.appendFileSync(LOG, [new Date(+ws).toISOString(), W.ticker, W.buy.K, W.buy.side === 'A' ? 'above' : 'below', W.buy.p, W.buy.fair.toFixed(3), W.buy.edge.toFixed(3), Math.round(W.buy.left),
      x ? x.type : 'settle', x && x.px != null ? x.px : '', x ? Math.round(x.left) : '', y ? 'above' : 'below', (pl * 100).toFixed(2), E.VERSION].join(',') + '\n');
    const won = pl > 0;
    await push(`${won ? '✅' : '❌'} ${won ? '+' : '−'}${Math.abs(pl * 100).toFixed(0)}¢/contract · ${y ? 'Above' : 'Below'} won`,
      `Window ${hm(+ws)}–${hm(end)}: alert was ${L[W.buy.side]} @ ${cs(W.buy.p)}${x && x.px != null ? `, sold ${cs(x.px)}` : ', held to settle'}.\n${record()}`, { prio: 2, tags: 'bar_chart' });
    delete S.w[ws]; save();
  }
}
const hm = t => new Date(t).toLocaleTimeString('en-US', { timeZone: TZ, hour: 'numeric', minute: '2-digit' });
function quietNow(now) {
  const m = QUIET.match(/^(\d{1,2})\s*-\s*(\d{1,2})$/); if (!m) return false;
  const h = +new Date(now).toLocaleString('en-US', { timeZone: TZ, hour: 'numeric', hourCycle: 'h23' }), a = +m[1], b = +m[2];
  return a <= b ? h >= a && h < b : h >= a || h < b;
}
const lean = by => { const B = E.bias(by, by['1m'].at(-1).c); return ['15m', '1h'].map(k => B.T[k] ? `${k} ${B.T[k].label}` : '').filter(Boolean).join(', ') };

/* ---------- one pass ---------- */
let fails = 0, downSent = 0;
async function tick() {
  const now = Date.now(), ws = Math.floor(now / 900000) * 900000, end = ws + 900000, left = (end - now) / 1000;
  await candles(now);
  const tk = await getJSON(`${CB}/ticker`), price = +tk.price;
  const by = C.by; if (!by['1m'] || !price) throw new Error('no candles yet');
  const sig = E.sigma(by['1m']), B = E.bias(by, price);
  const W = S.w[ws] || (S.w[ws] = {}); W.lastPx = price;
  for (const [k, w] of Object.entries(S.w)) if (+k !== ws && !w.buy) delete S.w[k];
  const q = await kalshi(end); if (q) { W.ticker = q.ticker }
  if (q && q.K != null) {
    const o = { now, left, price, sig, bias: B.bias, ...q };
    for (const e of R.step(W, o, cfg, quietNow(now))) await alert(e, o, by);
    if (W.buy) save();
  }
  await settle(now);
  fails = 0;
}
async function alert(e, o, by) {
  const d = o.price - o.K, mins = Math.max(0, Math.round(o.left / 60));
  const where = `BTC ${usd(o.price)} is ${d >= 0 ? '+' : '−'}$${Math.abs(Math.round(d))} vs target ${usd(o.K)} · ${mins}m left`;
  if (e.type === 'buy') {
    const up = e.side === 'A';
    await push(`${up ? '🟢' : '🔴'} BUY ${L[e.side]} ≤ ${cs(e.p)}`, [
      where,
      `Model ${Math.round(e.fair * 100)}% vs Kalshi ${cs(e.p)} → edge +${(e.edge * 100).toFixed(1)}¢ after fee`,
      `Sell limit ${cs(e.tp)} (${cfg.tp}×) · out by ${hm(Date.now() + (o.left - cfg.late) * 1000)}`,
      `Trend: ${lean(by) || 'n/a'}`,
      [record(), REPLAY].filter(Boolean).join(' · '),
    ].join('\n'), { prio: 5, tags: up ? 'chart_with_upwards_trend' : 'chart_with_downwards_trend' });
  } else {
    const b = e.buy, f = Math.round(e.f * 100), bid = e.bid != null ? cs(e.bid) : '?';
    const T = {
      tp: [`💰 SELL ${L[b.side]}: take profit ${cs(b.tp)}`, `Bid hit ${bid}. Your ${cs(b.tp)} sell limit should fill; if it isn't resting, sell now. Entry ${cs(b.p)}.`],
      flip: [`⚠️ SELL ${L[b.side]}: setup invalidated`, `Model now gives ${L[b.side]} only ${f}%. Sell at the bid (~${bid}). Entry ${cs(b.p)}.`],
      late: [`⏱ SELL ${L[b.side]}: time stop`, `${mins}m left and the model gives ${L[b.side]} ${f}%. Sell at the bid (~${bid}) instead of riding to settle. Entry ${cs(b.p)}.`],
      hold: [`⏱ HOLD ${L[b.side]} to settle`, `${mins}m left, model gives ${L[b.side]} ${f}% (bid ~${bid}). Holding to settlement is reasonable; sell if you'd rather lock it in. Entry ${cs(b.p)}.`],
    }[e.type];
    await push(T[0], `${T[1]}\n${where}`, { prio: e.type === 'hold' ? 3 : 5, tags: e.type === 'tp' ? 'moneybag' : e.type === 'flip' ? 'warning' : 'stopwatch' });
  }
}

/* ---------- main ---------- */
(async () => {
  if (process.argv.includes('--test')) {
    await push('🔔 BTC alerts connected', `Test from GitHub Actions. You'll get BUY and SELL alerts for Kalshi's 15-minute Bitcoin windows here.\nRules: edge ≥ ${Math.round(cfg.edge * 100)}¢, ${cfg.enterMax / 60}–${cfg.enterMin / 60} min left, take profit ${cfg.tp}×.${QUIET ? `\nQuiet hours ${QUIET} (${TZ}).` : ''}\n${REPLAY}`, { prio: 4, tags: 'bell' });
    if (!TOPIC) { console.error('NTFY_TOPIC secret is missing'); process.exit(1) } return;
  }
  if (!TOPIC) console.error('NTFY_TOPIC is not set: alerts will only print to the log.');
  const stop = Date.now() + RUN_MS; let quit = false;
  for (const s of ['SIGINT', 'SIGTERM']) process.on(s, () => { quit = true });
  say(`watching until ${new Date(stop).toISOString()} · edge ${cfg.edge} · tp ${cfg.tp} · quiet "${QUIET}"`);
  while (Date.now() < stop && !quit) {
    const t0 = Date.now();
    try { await tick() } catch (e) {
      fails++; say('tick failed:', e.message);
      if (fails === 20 && Date.now() - downSent > 3 * 3600000) { downSent = Date.now(); await push('⚠️ BTC alerts: data feed down', `Coinbase or Kalshi hasn't answered for ~5 minutes (${e.message}). Alerts resume on their own when it's back.`, { prio: 3, tags: 'warning' }) }
    }
    await sleep(Math.max(1000, POLL - (Date.now() - t0)));
  }
  save(); say('done');
})();
