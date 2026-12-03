"""Data-quality check + first look at the collected history. Writes lab/REPORT.md and lab/report.json."""
import csv, glob, json, os, statistics as st
from collections import defaultdict

D = os.path.join(os.path.dirname(__file__), "..", "data")
OUT = os.path.dirname(__file__)


def load(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def pct(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * len(xs)))] if xs else None


def main():
    cb = {}
    cov = []
    for p in sorted(glob.glob(os.path.join(D, "btc", "1m", "*.csv"))):
        day = os.path.basename(p)[:-4]
        rows = load(p)
        for r in rows:
            cb[int(r["t"])] = r
        mk = os.path.join(D, "kalshi", "markets", day + ".csv")
        qk = os.path.join(D, "kalshi", "quotes", day + ".csv")
        nm = len(load(mk)) if os.path.exists(mk) else 0
        nq = len(load(qk)) if os.path.exists(qk) else 0
        cov.append({"day": day, "coinbase_1m": len(rows), "kalshi_markets": nm, "kalshi_quote_rows": nq})
    markets = []
    for p in sorted(glob.glob(os.path.join(D, "kalshi", "markets", "*.csv"))):
        markets += load(p)
    quotes = defaultdict(dict)
    for p in sorted(glob.glob(os.path.join(D, "kalshi", "quotes", "*.csv"))):
        for r in load(p):
            quotes[r["ticker"]][int(r["t"])] = r
    markets.sort(key=lambda m: int(m["close_ts"]))

    def proxy(ts_end):  # Coinbase stand-in for BRTI's 60-second average ending at ts_end
        c = cb.get(ts_end - 60)
        if not c:
            return None
        return (float(c["o"]) + float(c["h"]) + float(c["l"]) + float(c["c"])) / 4

    diffs, chain_bad, agree, n_cmp, close_calls, close_agree = [], 0, 0, 0, 0, 0
    prev = None
    for m in markets:
        if not m["settle"] or m["result"] not in ("yes", "no"):
            continue
        s, k = float(m["settle"]), float(m["strike"])
        if prev and abs(float(prev["settle"]) - k) > 0.011 and int(prev["close_ts"]) == int(m["open_ts"]):
            chain_bad += 1
        prev = m
        pc = proxy(int(m["close_ts"]))
        if pc is None:
            continue
        diffs.append(s - pc)
        n_cmp += 1
        cb_yes = pc >= k
        ok = cb_yes == (m["result"] == "yes")
        agree += ok
        if abs(s - k) < 25:
            close_calls += 1; close_agree += ok
    ad = [abs(x) for x in diffs]

    # How well does Kalshi's own mid price predict the result? (bucketed calibration + Brier)
    cal = {}
    spreads = {}
    for left in (600, 300, 120):
        pts, sp = [], []
        for m in markets:
            if m["result"] not in ("yes", "no"):
                continue
            q = quotes.get(m["ticker"], {}).get(int(m["close_ts"]) - left)
            if not q or not q["bid_c"] or not q["ask_c"]:
                continue
            b, a = float(q["bid_c"]), float(q["ask_c"])
            if not (0 < b < a < 1):
                continue
            pts.append(((a + b) / 2, 1 if m["result"] == "yes" else 0)); sp.append(a - b)
        buckets = []
        for lo in [i / 10 for i in range(10)]:
            xs = [(p, y) for p, y in pts if lo <= p < lo + 0.1]
            if xs:
                buckets.append({"mid": f"{int(lo*100)}-{int(lo*100)+10}c", "n": len(xs),
                                "avg_mid": round(st.mean(p for p, _ in xs), 3), "yes_rate": round(st.mean(y for _, y in xs), 3)})
        brier = st.mean((p - y) ** 2 for p, y in pts) if pts else None
        cal[f"{left//60}m_left"] = {"n": len(pts), "brier": round(brier, 4) if brier else None, "buckets": buckets}
        spreads[f"{left//60}m_left"] = {"median_c": round(100 * st.median(sp), 1) if sp else None, "p90_c": round(100 * pct(sp, .9), 1) if sp else None}

    rep = {
        "coverage": {"days": len(cov), "coinbase_minutes": sum(c["coinbase_1m"] for c in cov), "kalshi_markets": len(markets),
                     "first_day": cov[0]["day"] if cov else None, "last_day": cov[-1]["day"] if cov else None,
                     "short_days": [c for c in cov[1:-1] if c["coinbase_1m"] < 1430 or c["kalshi_markets"] < 96]},
        "settlement_vs_coinbase": {"n": n_cmp, "median_abs_usd": round(st.median(ad), 2) if ad else None, "p95_abs_usd": round(pct(ad, .95), 2) if ad else None,
                                   "mean_signed_usd": round(st.mean(diffs), 2) if diffs else None,
                                   "result_agreement": round(agree / n_cmp, 4) if n_cmp else None,
                                   "close_calls_within_25usd": close_calls, "close_call_agreement": round(close_agree / close_calls, 4) if close_calls else None,
                                   "strike_chain_breaks": chain_bad},
        "kalshi_mid_calibration": cal, "kalshi_spread": spreads,
    }
    json.dump(rep, open(os.path.join(OUT, "report.json"), "w"), indent=1)
    c, s = rep["coverage"], rep["settlement_vs_coinbase"]
    md = [f"# BTC lab data report", "", f"Coverage: {c['first_day']} to {c['last_day']}, {c['days']} days, {c['coinbase_minutes']:,} Coinbase minutes, {c['kalshi_markets']:,} settled Kalshi markets.",
          f"Incomplete full days: {len(c['short_days'])}.", "",
          f"Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap ${s['median_abs_usd']}, 95th pct ${s['p95_abs_usd']}, mean signed ${s['mean_signed_usd']}.",
          f"Coinbase proxy gives the same Yes/No as Kalshi in {s['result_agreement']} of {s['n']} windows; within $25 of the strike: {s['close_call_agreement']} of {s['close_calls_within_25usd']}.",
          f"Strike chain breaks (strike != previous settlement): {s['strike_chain_breaks']}.", "", "Kalshi mid-price calibration:"]
    for k, v in cal.items():
        md.append(f"- {k}: n={v['n']}, Brier {v['brier']}, spread median {spreads[k]['median_c']}c (p90 {spreads[k]['p90_c']}c)")
        for b in v["buckets"]:
            md.append(f"    - mid {b['mid']}: n={b['n']}, avg mid {b['avg_mid']}, actual yes {b['yes_rate']}")
    open(os.path.join(OUT, "REPORT.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
