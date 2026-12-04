"""Phase 3 walk-forward test. For each week, fit on all earlier weeks, predict the next one.
A feature set earns its place only if it beats Kalshi's own mid on weeks it never saw, in
prediction error AND in fee-paid trading results. Writes lab/WALKFORWARD.md."""
import csv, gzip, math, os
import numpy as np
from sklearn.linear_model import LogisticRegression

HERE = os.path.dirname(__file__)
rows = list(csv.DictReader(gzip.open(os.path.join(HERE, "features.csv.gz"), "rt")))
f = lambda k: np.array([float(r[k]) for r in rows])
y, mid, bid, ask, left, close = f("y"), f("mid"), f("bid"), f("ask"), f("left"), f("close")
week = ((close - close.min()) // (7 * 86400)).astype(int)
lm = np.log(np.clip(mid, .01, .99) / (1 - np.clip(mid, .01, .99)))
feeX = lambda p: .07 * p * (1 - p)
SETS = {
    "Kalshi mid, recalibrated": [],
    "+ page model (distance/volatility)": ["model_gap", "z"],
    "+ BTC momentum": ["ret1", "ret3", "ret5", "ret15", "ret60", "slope"],
    "+ Kalshi quote momentum": ["dm1", "dm3"],
    "+ structure and liquidity (VWAP, prior day, sweeps, FVGs)": ["vwap", "pdh", "pdl", "sweep", "fvg"],
    "+ volatility, volume, time of day": ["volr", "volu", "hs", "hc", "us_open", "weekend", "spread"],
    "+ everything": ["model_gap", "z", "ret1", "ret3", "ret5", "ret15", "ret60", "slope", "dm1", "dm3", "vwap", "pdh", "pdl", "sweep", "fvg", "volr", "volu", "hs", "hc", "us_open", "weekend", "spread"],
}
def X(cols):
    base = [lm] + [ (left == L).astype(float) * lm for L in (720, 600, 480) ]
    xs = base + [np.clip(f(c), -6, 6) for c in cols]
    return np.column_stack(xs)
def ll(p, yy):
    p = np.clip(p, .01, .99); return -np.mean(yy * np.log(p) + (1 - yy) * np.log(1 - p))
out = ["# Walk-forward test: can anything beat Kalshi's price?", "",
       f"{len(rows):,} decision points (12, 10, 8 and 5 minutes left) from {int(week.max())+1} weeks. Each week is predicted by a model fit only on the weeks before it (first 2 weeks are training only).", ""]
weeks = sorted(set(week)); test = week >= 2
res = {}
for name, cols in SETS.items():
    Xa = X(cols); P = np.full(len(y), np.nan)
    for w in weeks[2:]:
        tr, te = week < w, week == w
        mu, sd = Xa[tr].mean(0), Xa[tr].std(0) + 1e-9
        mdl = LogisticRegression(C=.05, max_iter=2000).fit((Xa[tr] - mu) / sd, y[tr])
        P[te] = mdl.predict_proba((Xa[te] - mu) / sd)[:, 1]
    res[name] = P
base_ll = ll(mid[test], y[test])
out += ["## Prediction error on unseen weeks (log loss, lower is better)", "", f"- Kalshi mid as-is: {base_ll:.4f}"]
for name, P in res.items():
    d = ll(P[test], y[test]) - base_ll
    # weekly consistency: in how many test weeks did it beat the mid?
    wins = sum(ll(P[week == w], y[week == w]) < ll(mid[week == w], y[week == w]) for w in weeks[2:])
    out.append(f"- {name}: {ll(P[test], y[test]):.4f} ({'+' if d>=0 else ''}{d:.4f} vs mid; better in {wins} of {len(weeks)-2} weeks)")
out += ["", "## Trading the predictions on unseen weeks (hold to settle, buy at the ask, Kalshi fee paid)", ""]
for name, P in res.items():
    for th in (.02, .04):
        pl = []
        for i in np.where(test)[0]:
            ya, na = ask[i], 1 - bid[i]
            ey, en = P[i] - ya - feeX(ya), (1 - P[i]) - na - feeX(na)
            if max(ey, en) < th: continue
            yes = ey >= en; px = ya if yes else na; win = (y[i] == 1) if yes else (y[i] == 0)
            pl.append((1 - px if win else -px) - feeX(px))
        if pl:
            pl = np.array(pl); ci = 1.96 * pl.std(ddof=1) / math.sqrt(len(pl)) if len(pl) > 1 else float('nan')
            out.append(f"- {name}, edge >= {int(th*100)}c: {len(pl)} trades, avg {100*pl.mean():+.2f}c per contract (95% range {100*(pl.mean()-ci):+.1f} to {100*(pl.mean()+ci):+.1f}c)")
        else:
            out.append(f"- {name}, edge >= {int(th*100)}c: no trades")
# single-feature view: correlation with what the mid gets wrong
out += ["", "## Single features vs Kalshi's error (y - mid), all decision points", "", "t-stat above about 3 is worth a second look; with ~22 features, one or two near 2 are expected by chance.", ""]
r = y - mid
for c in SETS["+ everything"]:
    x = np.clip(f(c), -6, 6); x = (x - x.mean()) / (x.std() + 1e-12)
    b = (x * r).mean(); se = r.std() / math.sqrt(len(r))
    out.append(f"- {c}: t = {b/se:+.2f}")
open(os.path.join(HERE, "WALKFORWARD.md"), "w").write("\n".join(out) + "\n"); print("\n".join(out))
