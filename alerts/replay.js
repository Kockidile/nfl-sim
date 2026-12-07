/* alerts/replay.js: replays every settled Kalshi window in data/ through the phone-alert rules,
   one decision a minute, and reports what following every alert would have made.
   Usage: node alerts/replay.js  -> alerts/REPLAY.md (env vars like ALERT_EDGE change the rules) */
process.env.BTC_LAB_EXPORT = '1';
const fs = require('fs'), path = require('path');
const { state, markets } = require('../lab/backtest.js');
const R = require('./rules.js');
const cfg = R.config();

function run(ms) {
  const out = [];
  for (const m of ms) {
    const W = {};
    for (let left = 840; left >= 60; left -= 60) {
      const s = state(m, left); if (!s || !s.q) continue;
      const o = { now: (m.C - left) * 1000, left, price: s.price, sig: s.sig, bias: s.bias, K: m.K, ya: s.q.a, na: r(1 - s.q.b), yb: s.q.b, nb: r(1 - s.q.a) };
      R.step(W, o, cfg);
      if (W.exit) break;
    }
    if (W.buy) out.push({ m, W, pl: R.pl(W, m.y) });
  }
  return out;
}
const r = x => Math.round(x * 1e4) / 1e4;
function sum(xs) {
  if (!xs.length) return 'no alerts';
  const n = xs.length, tot = xs.reduce((a, x) => a + x.pl, 0), w = xs.filter(x => x.pl > 0).length;
  const sd = Math.sqrt(xs.reduce((a, x) => a + (x.pl - tot / n) ** 2, 0) / Math.max(1, n - 1));
  const gw = xs.filter(x => x.pl > 0).reduce((a, x) => a + x.pl, 0), gl = -xs.filter(x => x.pl < 0).reduce((a, x) => a + x.pl, 0);
  return `${n} alerts, ${Math.round(w / n * 100)}% winners, avg ${(tot / n * 100).toFixed(2)}c per contract (95% range ${((tot / n - 1.96 * sd / Math.sqrt(n)) * 100).toFixed(1)} to ${((tot / n + 1.96 * sd / Math.sqrt(n)) * 100).toFixed(1)}c), profit factor ${gl ? (gw / gl).toFixed(2) : '-'}`;
}
const all = run(markets);
const days = markets.length ? (markets.at(-1).C - markets[0].C) / 86400 : 0;
const half = markets.length ? markets[Math.floor(markets.length / 2)].C : 0;
const by = t => all.filter(x => (x.W.exit ? x.W.exit.type : 'settle') === t);
const md = [
  `# Phone-alert replay`, ``,
  `Every settled window in data/ (${markets.length} windows, ${days.toFixed(0)} days), checked once a minute with the live bot's rules. Buy at the ask, sell at the bid when a SELL alert fires, Kalshi fee on every fill.`, ``,
  `Rules: edge >= ${Math.round(cfg.edge * 100)}c, entry ${cfg.enterMax / 60}-${cfg.enterMin / 60} min left, price ${Math.round(cfg.minPx * 100)}-${Math.round(cfg.maxPx * 100)}c, take profit ${cfg.tp}x, invalidated under ${Math.round(cfg.flip * 100)}% or ${Math.round(cfg.drop * 100)} points below entry, time check at ${cfg.late / 60} min (hold if ${Math.round(cfg.holdOk * 100)}%+), tilt ${cfg.tilt ? 'on' : 'off'}.`, ``,
  `- All: ${sum(all)}`,
  `- First half: ${sum(all.filter(x => x.m.C < half))}`,
  `- Second half: ${sum(all.filter(x => x.m.C >= half))}`,
  `- About ${(all.length / Math.max(days, 1)).toFixed(0)} BUY alerts a day`, ``,
  `By how the trade ended:`,
  ...['tp', 'flip', 'late', 'hold', 'settle'].map(t => `- ${({ tp: 'take profit hit', flip: 'invalidated', late: 'time check: sell', hold: 'time check: hold to settle', settle: 'no exit alert' })[t]}: ${sum(by(t))}`),
  ``];
fs.writeFileSync(path.join(__dirname, 'REPLAY.md'), md.join('\n'));
const st = xs => xs.length ? { n: xs.length, avg_c: +(xs.reduce((a, x) => a + x.pl, 0) / xs.length * 100).toFixed(2), win: +(xs.filter(x => x.pl > 0).length / xs.length).toFixed(3) } : { n: 0 };
fs.writeFileSync(path.join(__dirname, 'replay.json'), JSON.stringify({ at: new Date().toISOString(), rules: cfg, windows: markets.length, all: st(all), per_day: +(all.length / Math.max(days, 1)).toFixed(1) }, null, 1));
console.log(md.join('\n'));
