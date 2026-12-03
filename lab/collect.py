"""Bitcoin + Kalshi 15-minute history collector (Phase 1 of the BTC system).

Writes one CSV per UTC day so hourly updates only touch today's files:
  data/btc/1m/YYYY-MM-DD.csv       Coinbase BTC-USD 1-minute candles: t,o,h,l,c,v   (t = candle open, unix s)
  data/kalshi/markets/YYYY-MM-DD.csv  settled KXBTC15M markets closing that day:
        ticker,open_ts,close_ts,strike,settle,result,volume
  data/kalshi/quotes/YYYY-MM-DD.csv   1-minute quotes for those markets:
        ticker,t,bid_o,bid_h,bid_l,bid_c,ask_o,ask_h,ask_l,ask_c,last_c,vol   (t = minute END, unix s; prices in dollars)

Usage: python lab/collect.py --days 60      (backfill; skips finished days already on disk)
       python lab/collect.py                (default: refresh yesterday and today)
"""
import argparse, csv, json, os, sys, time, datetime as dt, urllib.request, urllib.error

ROOT = os.path.join(os.path.dirname(__file__), "..", "data")
CB = "https://api.exchange.coinbase.com/products/BTC-USD/candles"
K = "https://api.elections.kalshi.com/trade-api/v2"
UTC = dt.timezone.utc


def get(url, tries=6):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "btc-lab-collector"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and i < tries - 1:
                time.sleep(2 ** i); continue
            raise
        except (urllib.error.URLError, TimeoutError):
            if i < tries - 1:
                time.sleep(2 ** i); continue
            raise


def iso(ts):
    return dt.datetime.fromtimestamp(ts, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def day_bounds(d):
    s = int(dt.datetime(d.year, d.month, d.day, tzinfo=UTC).timestamp())
    return s, s + 86400


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    os.replace(tmp, path)


def rows_in(path):
    if not os.path.exists(path):
        return 0
    with open(path) as f:
        return max(0, sum(1 for _ in f) - 1)


def coinbase_day(d, now):
    path = os.path.join(ROOT, "btc", "1m", f"{d}.csv")
    s, e = day_bounds(d)
    if e <= now - 3600 and rows_in(path) >= 1430:
        return "skip"
    got = {}
    t = s
    while t < min(e, now):
        u = min(t + 300 * 60, e)
        data = get(f"{CB}?granularity=60&start={iso(t)}&end={iso(u - 60)}")
        for x in data:
            if s <= x[0] < e:
                got[int(x[0])] = [int(x[0])] + [x[3], x[2], x[1], x[4], x[5]]  # t,o,h,l,c,v
        t = u
        time.sleep(0.15)
    rows = [got[k] for k in sorted(got) if k + 60 <= now]  # closed candles only
    write_csv(path, ["t", "o", "h", "l", "c", "v"], rows)
    return len(rows)


def kalshi_day(d, now):
    mpath = os.path.join(ROOT, "kalshi", "markets", f"{d}.csv")
    qpath = os.path.join(ROOT, "kalshi", "quotes", f"{d}.csv")
    s, e = day_bounds(d)
    if e <= now - 3600 and rows_in(mpath) >= 96 and rows_in(qpath) >= 96 * 14:
        return "skip"
    markets, cursor = [], ""
    while True:
        url = f"{K}/markets?series_ticker=KXBTC15M&status=settled&limit=1000&min_close_ts={s}&max_close_ts={e - 1}"
        if cursor:
            url += f"&cursor={cursor}"
        r = get(url); markets += r.get("markets", []); cursor = r.get("cursor") or ""
        if not cursor or not r.get("markets"):
            break
    mrows, qrows = [], []
    for m in sorted(markets, key=lambda m: m["close_time"]):
        ot = int(dt.datetime.fromisoformat(m["open_time"].replace("Z", "+00:00")).timestamp())
        ct = int(dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")).timestamp())
        settle = m.get("expiration_value") or ""
        mrows.append([m["ticker"], ot, ct, m.get("floor_strike", ""), settle, m.get("result", ""), m.get("volume_fp", m.get("volume", ""))])
        c = get(f"{K}/series/KXBTC15M/markets/{m['ticker']}/candlesticks?start_ts={ot}&end_ts={ct}&period_interval=1")
        for k in c.get("candlesticks", []):
            b, a, p = k.get("yes_bid", {}), k.get("yes_ask", {}), k.get("price", {})
            f = lambda o, n: o.get(n + "_dollars", "")
            qrows.append([m["ticker"], k["end_period_ts"], f(b, "open"), f(b, "high"), f(b, "low"), f(b, "close"),
                          f(a, "open"), f(a, "high"), f(a, "low"), f(a, "close"), f(p, "close"), k.get("volume_fp", "")])
        time.sleep(0.07)
    write_csv(mpath, ["ticker", "open_ts", "close_ts", "strike", "settle", "result", "volume"], mrows)
    write_csv(qpath, ["ticker", "t", "bid_o", "bid_h", "bid_l", "bid_c", "ask_o", "ask_h", "ask_l", "ask_c", "last_c", "vol"], qrows)
    return len(mrows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=2)
    ap.add_argument("--budget-min", type=float, default=300, help="stop starting new days after this many minutes")
    a = ap.parse_args()
    now = int(time.time()); t0 = time.time()
    today = dt.datetime.now(UTC).date()
    days = [today - dt.timedelta(days=i) for i in range(a.days)]  # newest first: recent data lands first
    for d in days:
        if (time.time() - t0) / 60 > a.budget_min:
            print("time budget reached; stopping", flush=True); break
        try:
            cb = coinbase_day(d, now)
        except Exception as ex:
            cb = f"error {ex}"
        try:
            ks = kalshi_day(d, now)
        except Exception as ex:
            ks = f"error {ex}"
        print(f"{d}: coinbase {cb}, kalshi {ks}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
