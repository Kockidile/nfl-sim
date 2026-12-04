/* Test of ideas #1 and #2: rest a limit order at the bid (maker) instead of buying the ask, and hold
   to settlement instead of 1.3x take-profit / -25% stop. Real Kalshi quotes, no look-ahead.
   Fill rule: a resting Yes bid at P fills only if the Yes ask later trades THROUGH it (ask low < P),
   strict, since our place in the queue is unknown ("touch" = ask low <= P is shown as optimistic). */
process.env.BTC_LAB_EXPORT = '1';
const fs = require('fs'), path = require('path');
const E = require('../docs/btc-engine.js');
const { state, markets, quote } = require('./backtest.js');
const MAKER = .0175, TAKER = .07, fee = (k, p) => p > 0 && p < 1 ? k * p * (1 - p) : 0;
function run(cfg) {
  const tr = [];
  for (const m of markets) {
    const s = state(m, cfg.L); if (!s || !s.q) continue;
    const p = s.p0, q = s.q;                                    /* model without the EMA tilt */
    const yesBid = q.b + cfg.improve, noBid = 1 - q.a + cfg.improve;
    let yes, px;
    if (cfg.signal === 'favourite') { yes = (q.a + q.b) / 2 >= .5; px = cfg.taker ? (yes ? q.a : 1 - q.b) : (yes ? yesBid : noBid) }
    else { const ya = cfg.taker ? q.a : yesBid, na = cfg.taker ? 1 - q.b : noBid, k = cfg.taker ? TAKER : MAKER;
      const ey = p - ya - fee(k, ya), en = (1 - p) - na - fee(k, na); if (Math.max(ey, en) < cfg.th) continue; yes = ey >= en; px = yes ? ya : na }
    if (px <= .02 || px >= .95) continue;
    let filled = cfg.taker, t = s.t;
    if (!cfg.taker) for (t = s.t + 60; t <= s.t + cfg.wait * 60 && t < m.C; t += 60) { const x = quote(m, t); if (!x) continue;
      const through = yes ? x.al < px - 1e-9 || (cfg.touch && x.al <= px + 1e-9) : (1 - x.bh) < px - 1e-9 || (cfg.touch && 1 - x.bh <= px + 1e-9);
      if (through) { filled = true; break } }
    if (!filled) { tr.push({ unfilled: true }); continue }
    let exit = yes ? m.y : 1 - m.y, exitFee = 0, peak = 0;
    if (cfg.trail) for (let u = t + 60; u < m.C; u += 60) { const x = quote(m, u); if (!x) continue; const bid = yes ? x.b : 1 - x.a; peak = Math.max(peak, bid);
      if (peak >= cfg.trail.arm && bid <= peak - cfg.trail.give) { exit = bid; exitFee = fee(TAKER, bid); break } }
    tr.push({ pl: exit - px - fee(cfg.taker ? TAKER : MAKER, px) - exitFee, C: m.C });
  }
  const f = tr.filter(t => !t.unfilled), n = f.length, pl = f.map(t => t.pl), avg = n ? pl.reduce((a, b) => a + b, 0) / n : 0;
  const sd = n > 1 ? Math.sqrt(pl.reduce((a, b) => a + (b - avg) ** 2, 0) / (n - 1)) : 0, ci = n > 1 ? 1.96 * sd / Math.sqrt(n) : 0;
  const half = markets[Math.floor(markets.length / 2)].C, h = x => { const y = f.filter(x).map(t => t.pl); return y.length ? 100 * y.reduce((a, b) => a + b, 0) / y.length : NaN };
  return { n, fill: tr.length ? n / tr.length : 0, avg: 100 * avg, ci: 100 * ci, a: h(t => t.C < half), b: h(t => t.C >= half) };
}
const fmt = (name, r) => `- ${name}: ${r.n} trades${r.fill < 1 ? ` (${Math.round(r.fill * 100)}% filled)` : ''}, avg ${r.avg >= 0 ? '+' : ''}${r.avg.toFixed(2)}c (range ${(r.avg - r.ci).toFixed(1)} to ${(r.avg + r.ci).toFixed(1)}c) | 1st half ${r.a.toFixed(2)}c, 2nd half ${r.b.toFixed(2)}c`;
const out = ['# Maker entry and exit test', '', `${markets.length} settled windows. Hold to settlement unless noted. Maker fee assumed 0.0175 x P x (1-P) (Kalshi's standard maker rate; lower if this series charges none).`, ''];
for (const L of [720, 600]) {
  out.push(`## Enter with ${L / 60} minutes left`, '');
  out.push(fmt('Buy the favourite at the ask (taker)', run({ L, signal: 'favourite', taker: true })));
  out.push(fmt('Rest on the favourite at the bid, 3 min to fill', run({ L, signal: 'favourite', taker: false, improve: 0, wait: 3 })));
  out.push(fmt('  same, optimistic fills (ask touches our price)', run({ L, signal: 'favourite', taker: false, improve: 0, wait: 3, touch: true })));
  for (const th of [.02, .04]) {
    out.push(fmt(`Model edge >= ${th * 100}c, taker at the ask`, run({ L, signal: 'model', th, taker: true })));
    out.push(fmt(`Model edge >= ${th * 100}c, rest at the bid`, run({ L, signal: 'model', th, taker: false, improve: 0, wait: 3 })));
    out.push(fmt(`Model edge >= ${th * 100}c, rest 1c above the bid`, run({ L, signal: 'model', th, taker: false, improve: .01, wait: 3 })));
  }
  out.push('', 'Exits for "rest on the favourite at the bid":');
  for (const [arm, give] of [[.85, .05], [.85, .1], [.9, .05], [.9, .1], [.95, .05]])
    out.push(fmt(`  trail: once the bid reaches ${arm * 100}c, sell if it falls ${give * 100}c from its high`, run({ L, signal: 'favourite', taker: false, improve: 0, wait: 3, trail: { arm, give } })));
  out.push('');
}
fs.writeFileSync(path.join(__dirname, 'MAKER.md'), out.join('\n') + '\n'); console.log(out.join('\n'));
