/* btc-engine.js: the Bitcoin page's pure math, shared by the live page (window.BTCE) and the
   backtester (require('./docs/btc-engine.js')). Anything that decides a trade lives here, so the
   lab tests exactly what the page runs. Bump VERSION and add a row to the strategy record
   whenever a rule or parameter here changes. */
(function (root) {
  const VERSION = 'v0.3';
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  /* Kalshi taker fee per contract, rounded up to the cent (page convention) and exact (simulations) */
  const fee = p => Math.ceil(.07 * p * (1 - p) * 100) / 100;
  const feeX = p => p > 0 && p < 1 ? .07 * p * (1 - p) : 0;
  function ema(a, n) { const k = 2 / (n + 1); let e = a.slice(0, n).reduce((s, x) => s + x, 0) / n; for (let i = n; i < a.length; i++) e = a[i] * k + e * (1 - k); return e }
  function Phi(x) { const t = 1 / (1 + .2316419 * Math.abs(x)); const d = .3989423 * Math.exp(-x * x / 2); const p = d * t * (.3193815 + t * (-.3565638 + t * (1.781478 + t * (-1.821256 + t * 1.330274)))); return x > 0 ? 1 - p : p }
  /* candles: [{t(ms),o,h,l,c,v}] oldest first. TF weights for the trend bias. */
  const TF = [{ k: '1m', g: 60, w: .5 }, { k: '5m', g: 300, w: 1 }, { k: '15m', g: 900, w: 1.5 }, { k: '1h', g: 3600, w: 2 }];
  function trend(c, last) {
    const cl = c.map(x => x.c); if (last != null) cl[cl.length - 1] = last;
    const e9 = ema(cl, 9), e20 = ema(cl, 20), e50 = ema(cl, 50), px = cl[cl.length - 1];
    const r = c.slice(-14), atr = r.reduce((s, x) => s + x.h - x.l, 0) / r.length;
    const spread = Math.max(e9, e20, e50) - Math.min(e9, e20, e50);
    let sc = (px > e20 ? .5 : -.5) + (e9 > e20 ? .25 : -.25) + (e20 > e50 ? .25 : -.25);
    const br = spread < .3 * atr; if (br) sc *= .25;
    return { e9, e20, e50, px, sc, label: br ? 'Braided' : sc >= .5 ? 'Bullish' : sc <= -.5 ? 'Bearish' : 'Mixed' };
  }
  /* weighted trend bias across timeframes; byTf = {'1m':candles,...}; price = live price */
  function bias(byTf, price) { let b = 0, ws = 0; const T = {}; for (const t of TF) { const c = byTf[t.k]; if (c && c.length >= 60) { T[t.k] = trend(c, price); b += T[t.k].sc * t.w; ws += t.w } } return { bias: ws ? b / ws : 0, T, has: ws > 0 } }
  /* 1-minute volatility in dollars: st.dev. of the last 60 one-minute close changes */
  function sigma(c1m) { if (!c1m || c1m.length < 20) return null; const r = c1m.slice(-61).map(x => x.c); const d = []; for (let i = 1; i < r.length; i++) d.push(r[i] - r[i - 1]); const m = d.reduce((s, x) => s + x, 0) / d.length; return Math.sqrt(d.reduce((s, x) => s + (x - m) ** 2, 0) / (d.length - 1)) }
  /* chance the window settles at or above the target. tilt = trend bias x 0.2, capped at +/-0.2 (untested guess) */
  const tiltOf = b => clamp(b * .2, -.2, .2);
  function pUp(price, tgt, sig, leftSec, b, useTilt = true) { const sd = sig * Math.sqrt(Math.max(leftSec / 60, .05)); return clamp(Phi((price - tgt) / sd + (useTilt ? tiltOf(b) : 0)), .01, .99) }
  /* roll 1m candles up to a higher timeframe (sec); the last bucket may be partial, like a live chart */
  function aggregate(c1m, sec) { const out = []; let cur = null; const ms = sec * 1000; for (const x of c1m) { const b = Math.floor(x.t / ms) * ms; if (!cur || cur.t !== b) { cur = { t: b, o: x.o, h: x.h, l: x.l, c: x.c, v: x.v || 0 }; out.push(cur) } else { cur.h = Math.max(cur.h, x.h); cur.l = Math.min(cur.l, x.l); cur.c = x.c; cur.v += x.v || 0 } } return out }
  /* supply/demand zones: last candle before a displacement leg (>=1.6x ATR of bodies, >=0.8x ATR beyond the base) */
  const ZTF = { '1m': 1, '5m': 1.6, '15m': 2.4, '1h': 3.5 };
  function findZones(c, tf) {
    const out = [], n = c ? c.length : 0; if (n < 40) return out;
    const rng = c.map(x => x.h - x.l), atrAt = i => { let s = 0, k = 0; for (let j = Math.max(0, i - 20); j < i; j++) { s += rng[j]; k++ } return k ? s / k : rng[i] };
    for (let i = 20; i <= n - 3; i++) {
      const b = c[i], a = atrAt(i); if (!a || b.h - b.l > 1.3 * a) continue;
      for (const dir of [1, -1]) {
        let body = 0, ok = false, k;
        for (k = 1; k <= 3 && i + k <= n - 2; k++) { const x = c[i + k]; if ((x.c - x.o) * dir <= 0) break; body += Math.abs(x.c - x.o); const mv = dir > 0 ? x.c - b.h : b.l - x.c; if (body >= 1.6 * a && mv >= .8 * a) { ok = true; break } }
        if (!ok) continue; const e = i + k;
        let lo, hi; if (dir > 0) { lo = Math.min(b.l, c[i + 1].l); hi = Math.max(b.o, b.c); if (hi - lo < .25 * a) hi = b.h } else { hi = Math.max(b.h, c[i + 1].h); lo = Math.min(b.o, b.c); if (hi - lo < .25 * a) lo = b.l }
        let touch = 0, inside = false, broken = false;
        for (let j = e + 1; j < n; j++) { const x = c[j], closed = j < n - 1; if (closed && (dir > 0 ? x.c < lo : x.c > hi)) { broken = true; break } const hit = dir > 0 ? x.l <= hi : x.h >= lo; if (hit && !inside) touch++; inside = hit }
        if (broken || touch > 2) continue;
        out.push({ tf, type: dir > 0 ? 'D' : 'S', lo, hi, str: body / a, touch, t: b.t, w: ZTF[tf] });
      }
    }
    out.sort((x, y) => y.str - x.str); const keep = []; for (const z of out) if (!keep.some(q => q.type === z.type && q.lo <= z.hi && z.lo <= q.hi)) keep.push(z); return keep;
  }
  const api = { VERSION, clamp, fee, feeX, ema, Phi, TF, trend, bias, sigma, tiltOf, pUp, aggregate, ZTF, findZones };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.BTCE = api;
})(typeof window !== 'undefined' ? window : globalThis);
