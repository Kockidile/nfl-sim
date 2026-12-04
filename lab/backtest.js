/* BTC lab backtester. Replays settled Kalshi 15-minute windows with the page's own engine.
   No look-ahead: at decision time t it sees only 1m candles that closed by t and the Kalshi
   quote for the minute ending at t. Fees: Kalshi taker fee (exact, per contract) on every fill.
   Usage: node lab/backtest.js  -> lab/backtest.json + lab/BACKTEST.md */
(function main(){
const fs = require('fs'), path = require('path');
const E = require('../docs/btc-engine.js');
const D = process.env.BTC_LAB_DATA || path.join(__dirname, '..', 'data');
const csv = f => { const [h, ...rows] = fs.readFileSync(f, 'utf8').trim().split('\n'); const k = h.split(','); return rows.filter(Boolean).map(r => { const v = r.split(','); const o = {}; k.forEach((x, i) => o[x] = v[i]); return o }) };
const files = d => fs.existsSync(d) ? fs.readdirSync(d).filter(f => f.endsWith('.csv')).sort().map(f => path.join(d, f)) : [];

/* ---------- load ---------- */
const c1 = []; for (const f of files(path.join(D, 'btc', '1m'))) for (const r of csv(f)) c1.push({ t: +r.t * 1000, o: +r.o, h: +r.h, l: +r.l, c: +r.c, v: +r.v });
c1.sort((a, b) => a.t - b.t);
const idxAt = new Map(c1.map((x, i) => [x.t, i]));
const mk = []; for (const f of files(path.join(D, 'kalshi', 'markets'))) mk.push(...csv(f));
const Q = new Map(); for (const f of files(path.join(D, 'kalshi', 'quotes'))) for (const r of csv(f)) { if (!Q.has(r.ticker)) Q.set(r.ticker, new Map()); Q.get(r.ticker).set(+r.t, r) }
const markets = mk.filter(m => m.result === 'yes' || m.result === 'no').map(m => ({ ticker: m.ticker, O: +m.open_ts, C: +m.close_ts, K: +m.strike, y: m.result === 'yes' ? 1 : 0 })).sort((a, b) => a.C - b.C);
console.log(`loaded ${c1.length} candles, ${markets.length} settled markets`);

/* higher timeframes: closed buckets precomputed, current bucket built from 1m (like a live chart) */
const AGG = {}; for (const tf of E.TF) if (tf.g > 60) AGG[tf.k] = E.aggregate(c1, tf.g);
const aggIdx = {}; for (const k in AGG) aggIdx[k] = new Map(AGG[k].map((x, i) => [x.t, i]));
function viewAt(tSec) { /* candles visible at time tSec: 1m closed by t, last 300 of each TF */
  const end = idxAt.get(tSec * 1000 - 60000); if (end == null) return null;
  const by = { '1m': c1.slice(Math.max(0, end - 299), end + 1) };
  for (const tf of E.TF) {
    if (tf.g === 60) continue; const ms = tf.g * 1000, b = Math.floor(tSec * 1000 / ms) * ms, bi = aggIdx[tf.k].get(b - ms);
    if (bi == null) continue; const closed = AGG[tf.k].slice(Math.max(0, bi - 298), bi + 1);
    const part = c1.slice(idxAt.get(b) ?? end + 1, end + 1); const cur = part.length ? E.aggregate(part, tf.g)[0] : null;
    by[tf.k] = cur ? closed.concat([cur]) : closed;
  }
  return by;
}
const quote = (m, tSec) => { const q = Q.get(m.ticker)?.get(tSec); if (!q || q.bid_c === '' || q.ask_c === '') return null; const b = +q.bid_c, a = +q.ask_c, bh = +q.bid_h, al = +q.ask_l; return (a > 0 && a <= 1 && b >= 0 && b < a) ? { b, a, bh: isNaN(bh) ? b : bh, al: isNaN(al) ? a : al } : null };
function state(m, left) { const t = m.C - left, by = viewAt(t); if (!by) return null; const price = by['1m'].at(-1).c, sig = E.sigma(by['1m']); if (!sig) return null;
  const B = E.bias(by, price); return { t, by, price, sig, bias: B.bias, pT: E.pUp(price, m.K, sig, left, B.bias, true), p0: E.pUp(price, m.K, sig, left, B.bias, false), q: quote(m, t) } }

if (process.env.BTC_LAB_EXPORT) { module.exports = { state, markets, quote }; return }
/* ---------- 1. calibration: model with tilt, without tilt, Kalshi mid ---------- */
const CHECK = [600, 300, 120], cal = {};
const rows = [];
for (const m of markets) for (const L of CHECK) { const s = state(m, L); if (!s || !s.q) continue; rows.push({ m, L, s, mid: (s.q.a + s.q.b) / 2 }) }
const brier = (xs, f) => xs.reduce((a, r) => a + (f(r) - r.m.y) ** 2, 0) / xs.length;
const logl = (xs, f) => -xs.reduce((a, r) => { const p = Math.min(.99, Math.max(.01, f(r))); return a + (r.m.y ? Math.log(p) : Math.log(1 - p)) }, 0) / xs.length;
for (const L of CHECK) { const xs = rows.filter(r => r.L === L); if (!xs.length) continue;
  const buckets = []; for (let lo = 0; lo < 1; lo += .1) { const b = xs.filter(r => r.s.pT >= lo && r.s.pT < lo + .1); if (b.length >= 20) buckets.push({ range: `${Math.round(lo * 100)}-${Math.round(lo * 100 + 10)}%`, n: b.length, model: +(b.reduce((a, r) => a + r.s.pT, 0) / b.length).toFixed(3), actual: +(b.reduce((a, r) => a + r.m.y, 0) / b.length).toFixed(3), kalshi_mid: +(b.reduce((a, r) => a + r.mid, 0) / b.length).toFixed(3) }) }
  cal[`${L / 60}m`] = { n: xs.length, brier: { model: +brier(xs, r => r.s.pT).toFixed(4), model_no_tilt: +brier(xs, r => r.s.p0).toFixed(4), kalshi_mid: +brier(xs, r => r.mid).toFixed(4), coin_flip: .25 },
    logloss: { model: +logl(xs, r => r.s.pT).toFixed(4), model_no_tilt: +logl(xs, r => r.s.p0).toFixed(4), kalshi_mid: +logl(xs, r => r.mid).toFixed(4) }, buckets } }

/* ---------- 2. hold-to-settle: buy the side whose edge after fee clears the threshold ---------- */
function holdTrade(r, th, tilt) { const p = tilt ? r.s.pT : r.s.p0, ya = r.s.q.a, na = 1 - r.s.q.b;
  const ey = p - ya - E.feeX(ya), en = (1 - p) - na - E.feeX(na);
  if (Math.max(ey, en) < th) return null; const yes = ey >= en, px = yes ? ya : na, win = yes ? r.m.y === 1 : r.m.y === 0;
  return { pl: (win ? 1 - px : -px) - E.feeX(px), win, px, edge: Math.max(ey, en) } }
/* ---------- 3. scalp: enter early at the ask, resting sell at TP, stop on the bid, time stop ---------- */
function invPhi(p) { let lo = -8, hi = 8; for (let i = 0; i < 60; i++) { const mid = (lo + hi) / 2; E.Phi(mid) < p ? lo = mid : hi = mid } return (lo + hi) / 2 }
function opposingZoneBlocks(m, s, yes, tp, L) { /* the page's zone check: an opposing zone between price and the take-profit trigger */
  const zs = []; for (const tf of E.TF) zs.push(...E.findZones(s.by[tf.k], tf.k));
  const q = yes ? tp + .01 : 1 - (tp + .01); if (q <= 0 || q >= 1) return false;
  const trig = m.K + s.sig * Math.sqrt(Math.max(L / 60, .05)) * (invPhi(q) - E.tiltOf(s.bias));
  const lo = Math.min(s.price, trig), hi = Math.max(s.price, trig);
  return zs.some(z => z.type === (yes ? 'S' : 'D') && z.hi > lo && z.lo < hi && !(s.price >= z.lo && s.price <= z.hi) && (z.tf !== '1m' || !z.touch)) }
function scalp(m, L, cfg) { const s = state(m, L); if (!s || !s.q) return null; const p = cfg.tilt ? s.pT : s.p0;
  const ya = s.q.a, na = 1 - s.q.b, ey = p - ya - E.feeX(ya), en = (1 - p) - na - E.feeX(na); if (Math.max(ey, en) < cfg.th) return null;
  const yes = ey >= en, px = yes ? ya : na; if (px < .05 || px > .9) return null;
  const tp = Math.min(.97, Math.round(px * cfg.tpx * 100) / 100), sl = Math.max(.01, Math.round(px * (1 - cfg.sl) * 100) / 100);
  if (cfg.zones && opposingZoneBlocks(m, s, yes, tp, L)) return { skipped: true };
  let exit = null, how = null;
  for (let t = s.t + 60; t <= m.C - cfg.out * 60; t += 60) { const q = quote(m, t); if (!q) continue;
    const bid = yes ? q.b : 1 - q.a, bidHi = yes ? q.bh : 1 - q.a; /* for No, the bid is 1 - yes ask */
    if ((cfg.fillOnTouch ? bidHi : bid) >= tp) { exit = tp; how = 'tp'; break }
    if (bid <= sl) { exit = bid; how = 'sl'; break }
    if (t === m.C - cfg.out * 60) { exit = bid; how = 'time' } }
  if (exit == null) { exit = (yes ? m.y : 1 - m.y); how = 'settle' }
  return { pl: exit - px - E.feeX(px) - E.feeX(exit), win: exit > px, how, px } }
function stats(tr) { const n = tr.length; if (!n) return { n: 0 }; const pl = tr.map(t => t.pl), w = tr.filter(t => t.pl > 0), l = tr.filter(t => t.pl <= 0);
  let eq = 0, pk = 0, dd = 0, cw = 0, cl = 0, mw = 0, ml = 0; for (const t of tr) { eq += t.pl; pk = Math.max(pk, eq); dd = Math.max(dd, pk - eq); if (t.pl > 0) { cw++; cl = 0 } else { cl++; cw = 0 } mw = Math.max(mw, cw); ml = Math.max(ml, cl) }
  const gw = w.reduce((a, t) => a + t.pl, 0), gl = -l.reduce((a, t) => a + t.pl, 0);
  return { n, win_rate: +(w.length / n).toFixed(3), avg_pl_c: +(100 * eq / n).toFixed(2), total_usd_per_contract: +eq.toFixed(2), avg_win_c: w.length ? +(100 * gw / w.length).toFixed(1) : 0, avg_loss_c: l.length ? +(100 * gl / l.length).toFixed(1) : 0, profit_factor: gl ? +(gw / gl).toFixed(2) : null, max_drawdown_usd: +dd.toFixed(2), max_win_streak: mw, max_loss_streak: ml } }
const half = markets.length ? markets[Math.floor(markets.length / 2)].C : 0;
const split = (fn) => { const all = [], a = [], b = []; for (const x of fn()) { all.push(x.t); (x.C < half ? a : b).push(x.t) } return { all: stats(all), first_half: stats(a), second_half: stats(b) } };
const hold = {};
for (const L of CHECK) for (const th of [.02, .04, .06]) for (const tilt of [true, false]) {
  hold[`${L / 60}m left, edge>=${th * 100}c, ${tilt ? 'with' : 'no'} tilt`] = split(function* () { for (const r of rows) if (r.L === L) { const t = holdTrade(r, th, tilt); if (t) yield { t, C: r.m.C } } }) }
const scal = {};
for (const L of [720, 600, 480]) for (const tilt of [true, false]) for (const zones of [false, true]) {
  const cfg = { th: .04, tpx: 1.3, sl: .25, out: 3, tilt, zones, fillOnTouch: false }; let skipped = 0;
  scal[`enter ${L / 60}m left, ${tilt ? 'with' : 'no'} tilt, zone filter ${zones ? 'on' : 'off'}`] = Object.assign(split(function* () { for (const m of markets) { const t = scalp(m, L, cfg); if (!t) continue; if (t.skipped) { skipped++; continue } yield { t, C: m.C } } }), { skipped_by_zones: zones ? skipped : undefined }) }
/* market baseline: does simply buying the favourite at the ask make money? */
const fav = {}; for (const L of CHECK) fav[`${L / 60}m left`] = split(function* () { for (const r of rows) if (r.L === L) { const yes = r.mid >= .5, px = yes ? r.s.q.a : 1 - r.s.q.b, win = yes ? r.m.y === 1 : r.m.y === 0; yield { t: { pl: (win ? 1 - px : -px) - E.feeX(px) }, C: r.m.C } } });

const out = { engine: E.VERSION, generated: new Date().toISOString(), data: { markets: markets.length, from: markets[0] && new Date(markets[0].C * 1000).toISOString(), to: markets.at(-1) && new Date(markets.at(-1).C * 1000).toISOString(), split_at: new Date(half * 1000).toISOString() }, calibration: cal, hold, scalp: scal, buy_favourite_baseline: fav };
fs.writeFileSync(path.join(__dirname, 'backtest.json'), JSON.stringify(out, null, 1));
const md = [`# Backtest (engine ${E.VERSION})`, '', `${out.data.markets} settled windows, ${out.data.from} to ${out.data.to}. Second half starts ${out.data.split_at}.`, '', '## Calibration (Brier: lower is better; 0.25 = coin flip)'];
for (const [k, v] of Object.entries(cal)) md.push(`- ${k} left (n=${v.n}): model ${v.brier.model}, model without tilt ${v.brier.model_no_tilt}, Kalshi mid ${v.brier.kalshi_mid}`);
const line = (k, v) => !v.all.n ? `- ${k}: no trades` : `- ${k}: n=${v.all.n}, win ${v.all.win_rate}, avg ${v.all.avg_pl_c}c/contract, PF ${v.all.profit_factor}, max DD $${v.all.max_drawdown_usd} | 1st half avg ${v.first_half.avg_pl_c ?? '-'}c (n=${v.first_half.n}), 2nd half avg ${v.second_half.avg_pl_c ?? '-'}c (n=${v.second_half.n})`;
md.push('', '## Hold to settlement'); for (const [k, v] of Object.entries(hold)) md.push(line(k, v));
md.push('', '## Scalp (edge>=4c, TP 1.3x, stop -25%, out with 3m left, fills at bid close)'); for (const [k, v] of Object.entries(scal)) md.push(line(k, v) + (v.skipped_by_zones != null ? ` | skipped by zones ${v.skipped_by_zones}` : ''));
md.push('', '## Baseline: buy the market favourite at the ask'); for (const [k, v] of Object.entries(fav)) md.push(line(k, v));
fs.writeFileSync(path.join(__dirname, 'BACKTEST.md'), md.join('\n') + '\n'); console.log(md.join('\n'));
})();
