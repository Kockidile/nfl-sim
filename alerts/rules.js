/* alerts/rules.js: when the phone-alert bot says BUY and SELL. Pure functions, no network, so the
   live bot (alerts/oracle.js) and the replay test (alerts/replay.js) run exactly the same rules.
   Fair value comes from docs/btc-engine.js, the same model the page uses. */
const E = require('../docs/btc-engine.js');
const r2 = x => Math.round(x * 100) / 100;
const num = (v, d) => (v == null || v === '' || isNaN(+v)) ? d : +v;

function config(env = process.env) {
  return {
    edge: num(env.ALERT_EDGE, 4) / 100,        // BUY when model value minus ask minus fee is at least this (cents)
    tp: num(env.ALERT_TP, 1.3),                // take-profit = entry x this (Blake's 1.3x)
    enterMax: num(env.ALERT_ENTER_MAX, 12) * 60, // only alert entries with 12 ...
    enterMin: num(env.ALERT_ENTER_MIN, 5) * 60,  // ... to 5 minutes left
    minPx: num(env.ALERT_MIN_PX, 10) / 100,    // skip entries cheaper than 10c ...
    maxPx: num(env.ALERT_MAX_PX, 75) / 100,    // ... or dearer than 75c (1.3x can't fit above ~75c)
    flip: num(env.ALERT_FLIP, 45) / 100,       // SELL (invalidated) when the model gives your side under 45% ...
    drop: num(env.ALERT_DROP, 12) / 100,       // ... or 12 points under its chance at entry, whichever is lower
    late: num(env.ALERT_LATE, 2) * 60,         // time check with 2 minutes left
    holdOk: num(env.ALERT_HOLD_OK, 65) / 100,  // at the time check, hold to settle only if the model gives your side 65%+
    tilt: env.ALERT_TILT !== '0',              // trend tilt on, like the page
  };
}

/* o = {now(ms), left(sec), price, sig, bias, K, ya, na, yb, nb}  (Kalshi prices in dollars, null if missing)
   W = this window's alert state {buy, exit}. Returns a list of events and mutates W. */
function step(W, o, cfg, quiet = false) {
  const ev = [];
  if (!o.sig || !o.price || o.K == null) return ev;
  const pU = E.pUp(o.price, o.K, o.sig, o.left, o.bias, cfg.tilt);
  if (!W.buy) {
    if (quiet || o.left > cfg.enterMax || o.left < cfg.enterMin) return ev;
    const opt = [];
    if (o.ya != null) opt.push({ side: 'A', p: o.ya, fair: pU, edge: pU - o.ya - E.feeX(o.ya) });
    if (o.na != null) opt.push({ side: 'B', p: o.na, fair: 1 - pU, edge: (1 - pU) - o.na - E.feeX(o.na) });
    const b = opt.filter(x => x.p >= cfg.minPx && x.p <= cfg.maxPx && x.edge >= cfg.edge).sort((x, y) => y.edge - x.edge)[0];
    if (!b) return ev;
    b.p = r2(b.p);
    W.buy = { ...b, t: o.now, left: o.left, price: o.price, K: o.K, bias: o.bias, tp: Math.min(.97, r2(b.p * cfg.tp)) };
    ev.push({ type: 'buy', ...W.buy });
    return ev;
  }
  if (W.exit) return ev;
  const b = W.buy, bid = b.side === 'A' ? o.yb : o.nb, f = b.side === 'A' ? pU : 1 - pU;
  if (bid != null && bid >= b.tp) W.exit = { type: 'tp', px: b.tp, f, bid };
  else if (f < Math.min(cfg.flip, b.fair - cfg.drop) && bid != null) W.exit = { type: 'flip', px: bid, f, bid };
  else if (o.left <= cfg.late) W.exit = f >= cfg.holdOk ? { type: 'hold', px: null, f, bid } : { type: 'late', px: bid ?? 0, f, bid };
  if (W.exit) { W.exit.t = o.now; W.exit.left = o.left; W.exit.price = o.price; ev.push({ type: 'exit', ...W.exit, buy: b }) }
  return ev;
}

/* P/L per contract (dollars) if you followed the alerts: buy at the ask, sell at the bid on a SELL alert,
   otherwise held to settlement. y = 1 if Above won. Kalshi taker fee on every fill. */
function pl(W, y) {
  const b = W.buy; if (!b) return null;
  const x = W.exit && W.exit.px != null ? W.exit.px : ((b.side === 'A') === (y === 1) ? 1 : 0);
  const sold = W.exit && W.exit.px != null;
  return x - b.p - E.feeX(b.p) - (sold ? E.feeX(x) : 0);
}

module.exports = { config, step, pl, r2 };
