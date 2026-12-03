"""Phase 3 research: does anything predict a 15-minute window's result better than Kalshi's own price?

For every settled window and decision time (12, 10, 8, 5 minutes left) it computes features using only
data available at that moment, then asks one question per feature: does it explain the part of the
result Kalshi's mid price gets wrong (result - mid)? Writes lab/features.csv.gz for the walk-forward test.
"""
import csv, glob, gzip, math, os
import numpy as np

D = os.path.join(os.path.dirname(__file__), "..", "data")
LEFTS = (720, 600, 480, 300)


def load():
    c = {}
    for p in sorted(glob.glob(os.path.join(D, "btc", "1m", "*.csv"))):
        for r in csv.DictReader(open(p)):
            c[int(r["t"])] = (float(r["o"]), float(r["h"]), float(r["l"]), float(r["c"]), float(r["v"]))
    T = np.array(sorted(c))
    A = np.array([c[t] for t in T])
    mk = []
    for p in sorted(glob.glob(os.path.join(D, "kalshi", "markets", "*.csv"))):
        mk += [r for r in csv.DictReader(open(p)) if r["result"] in ("yes", "no")]
    Q = {}
    for p in sorted(glob.glob(os.path.join(D, "kalshi", "quotes", "*.csv"))):
        for r in csv.DictReader(open(p)):
            if r["bid_c"] and r["ask_c"]:
                Q[(r["ticker"], int(r["t"]))] = (float(r["bid_c"]), float(r["ask_c"]))
    return T, A, sorted(mk, key=lambda m: int(m["close_ts"])), Q


def main():
    T, A, mk, Q = load()
    idx = {int(t): i for i, t in enumerate(T)}
    O, H, L, C, V = A[:, 0], A[:, 1], A[:, 2], A[:, 3], A[:, 4]
    rows = []
    for m in mk:
        close, K, y = int(m["close_ts"]), float(m["strike"]), 1 if m["result"] == "yes" else 0
        for left in LEFTS:
            t = close - left
            i = idx.get(t - 60)                      # last 1m candle closed at t
            q = Q.get((m["ticker"], t))
            if i is None or i < 1500 or not q:
                continue
            b, a = q
            if not (0 < b < a < 1):
                continue
            mid = (a + b) / 2
            px = C[i]
            d = np.diff(C[i - 60:i + 1]); sig = d.std(ddof=1)
            if not sig > 0:
                continue
            sdl = sig * math.sqrt(left / 60)
            z = (px - K) / sdl
            pz = 0.5 * (1 + math.erf(z / math.sqrt(2)))
            ret = lambda n: (C[i] - C[i - n]) / (sig * math.sqrt(n))
            sig15 = np.diff(C[i - 15:i + 1]).std(ddof=1)
            vol5, vol60 = V[i - 4:i + 1].mean(), V[i - 59:i + 1].mean()
            # Kalshi quote momentum: mid change over the last 1 and 3 minutes
            q1, q3 = Q.get((m["ticker"], t - 60)), Q.get((m["ticker"], t - 180))
            dm1 = mid - (q1[0] + q1[1]) / 2 if q1 else 0.0
            dm3 = mid - (q3[0] + q3[1]) / 2 if q3 else 0.0
            # day VWAP (UTC day) and prior-day high/low
            day0 = (t // 86400) * 86400
            j0 = idx.get(day0, None)
            if j0 is not None and j0 <= i:
                tp = (H[j0:i + 1] + L[j0:i + 1] + C[j0:i + 1]) / 3; vv = V[j0:i + 1]
                vwap = (tp * vv).sum() / vv.sum() if vv.sum() > 0 else px
            else:
                vwap = px
            pj = idx.get(day0 - 86400)
            pdh = H[pj:pj + 1440].max() if pj is not None else px
            pdl = L[pj:pj + 1440].min() if pj is not None else px
            # liquidity sweep in the last 15 minutes of the prior 60-minute range, closed back inside
            rh, rl = H[i - 75:i - 15].max(), L[i - 75:i - 15].min()
            hi15, lo15 = H[i - 14:i + 1].max(), L[i - 14:i + 1].min()
            sweep_up = 1 if hi15 > rh and px < rh else 0       # took buy-side liquidity, back below: bearish
            sweep_dn = 1 if lo15 < rl and px > rl else 0       # took sell-side liquidity, back above: bullish
            # 1m fair value gaps formed in the last 30 minutes and not yet filled
            fvg = 0
            for k in range(i - 30, i - 1):
                if L[k + 2] > H[k] and L[k + 3:i + 1].min(initial=1e18) > H[k]:
                    fvg += 1          # bullish gap below price, unfilled
                if H[k + 2] < L[k] and H[k + 3:i + 1].max(initial=-1e18) < L[k]:
                    fvg -= 1          # bearish gap above price, unfilled
            # 5m trend: EMA20 slope over 15 minutes, in sigma units
            c5 = C[i - 299:i + 1:5]
            e = c5[0]
            es = []
            for x in c5:
                e = x * (2 / 21) + e * (1 - 2 / 21); es.append(e)
            slope = (es[-1] - es[-4]) / (sig * math.sqrt(15))
            hr = (t // 3600) % 24
            rows.append(dict(
                ticker=m["ticker"], close=close, left=left, y=y, bid=b, ask=a, mid=mid, spread=a - b,
                z=z, pz=pz, model_gap=pz - mid,
                ret1=ret(1), ret3=ret(3), ret5=ret(5), ret15=ret(15), ret60=ret(60),
                volr=sig15 / sig if sig > 0 else 1, volu=vol5 / vol60 if vol60 > 0 else 1,
                dm1=dm1, dm3=dm3, vwap=(px - vwap) / sdl, pdh=(px - pdh) / sdl, pdl=(px - pdl) / sdl,
                sweep=sweep_dn - sweep_up, fvg=fvg, slope=slope,
                hs=math.sin(2 * math.pi * hr / 24), hc=math.cos(2 * math.pi * hr / 24),
                us_open=1 if 13 <= hr <= 16 else 0, weekend=1 if ((t // 86400) + 4) % 7 in (0, 6) else 0,
            ))
    keys = list(rows[0])
    with gzip.open(os.path.join(os.path.dirname(__file__), "features.csv.gz"), "wt", newline="") as f:
        w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(rows)
    print(f"{len(rows)} decision points from {len(mk)} windows")


if __name__ == "__main__":
    main()
