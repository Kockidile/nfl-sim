/* Look-ahead test: the backtester's view at decision time must not change when every candle
   and quote after that time is deleted. Run: node lab/test_lookahead.js (exits 1 on failure). */
const fs = require('fs'), path = require('path'), os = require('os');
const SRC = process.env.BTC_LAB_DATA || path.join(__dirname, '..', 'data');
process.env.BTC_LAB_EXPORT = '1';
const load = dir => { process.env.BTC_LAB_DATA = dir; const id = require.resolve('./backtest.js'); delete require.cache[id];
  require('./backtest.js'); const x = require.cache[id].exports; delete require.cache[id];
  module.children = module.children.filter(c => c.id !== id); /* drop the reference so each reload can be freed */ return x };
const full = load(SRC);
const picks = full.markets.filter((_, i) => i % Math.max(1, Math.floor(full.markets.length / 25)) === 0).slice(0, 25);
let bad = 0, checked = 0;
for (const m of picks) for (const L of [600, 300, 120]) {
  const a = full.state(m, L); if (!a) continue; const cut = a.t;
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'cut-'));
  for (const sub of ['btc/1m', 'kalshi/markets', 'kalshi/quotes']) { const d = path.join(SRC, sub); if (!fs.existsSync(d)) continue; fs.mkdirSync(path.join(tmp, sub), { recursive: true });
    for (const f of fs.readdirSync(d)) { const day = Date.parse(f.slice(0, 10) + 'T00:00:00Z') / 1000; if (day < cut - 20 * 86400 || day > cut + 86400) continue; /* 20 days covers every view (1h: 300 candles = 12.5 days) */ const [h, ...rows] = fs.readFileSync(path.join(d, f), 'utf8').trim().split('\n'); const k = h.split(',');
      const keep = rows.filter(r => { const v = r.split(','); if (sub === 'btc/1m') return +v[0] + 60 <= cut; if (sub === 'kalshi/quotes') return +v[k.indexOf('t')] <= cut; return true });
      fs.writeFileSync(path.join(tmp, sub, f), [h, ...keep].join('\n') + '\n') } }
  const b = load(tmp).state(m, L); checked++;
  const same = b && a.price === b.price && a.sig === b.sig && a.bias === b.bias && a.pT === b.pT && JSON.stringify(a.q) === JSON.stringify(b.q);
  if (!same) { bad++; console.log('LOOK-AHEAD', m.ticker, L, a && { p: a.price, b: a.bias, pT: a.pT }, b && { p: b.price, b: b.bias, pT: b.pT }) }
  fs.rmSync(tmp, { recursive: true, force: true }) }
console.log(`look-ahead test: ${checked} decision points checked, ${bad} differ`); process.exit(bad || !checked ? 1 : 0);
