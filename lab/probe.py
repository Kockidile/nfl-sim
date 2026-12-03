"""One-off probe: what Bitcoin/Kalshi history can a GitHub runner fetch?"""
import json, time, urllib.request, urllib.error
OUT = {}
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "btc-lab-probe"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:300]
    except Exception as e:
        return None, str(e)[:300]
now = int(time.time())
CB = "https://api.exchange.coinbase.com/products/BTC-USD/candles"
for g in (60, 300, 900, 3600, 21600, 86400):
    st, d = get(f"{CB}?granularity={g}")
    OUT[f"coinbase_{g}"] = {"status": st, "n": len(d) if isinstance(d, list) else None, "first": d[-1] if isinstance(d, list) and d else d, "last": d[0] if isinstance(d, list) and d else None}
# paging back: 300 x 1m candles from 30 days ago
s = now - 30 * 86400
st, d = get(f"{CB}?granularity=60&start={time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(s))}&end={time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(s + 300*60))}")
OUT["coinbase_1m_30d_ago"] = {"status": st, "n": len(d) if isinstance(d, list) else None, "sample": d[:2] if isinstance(d, list) else d}
s = now - 365 * 86400
st, d = get(f"{CB}?granularity=60&start={time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(s))}&end={time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(s + 300*60))}")
OUT["coinbase_1m_1y_ago"] = {"status": st, "n": len(d) if isinstance(d, list) else None}
K = "https://api.elections.kalshi.com/trade-api/v2"
st, d = get(f"{K}/markets?series_ticker=KXBTC15M&status=settled&limit=5")
OUT["kalshi_settled"] = {"status": st, "body": d if not isinstance(d, dict) else {"keys": list(d.keys()), "cursor": d.get("cursor"), "markets": d.get("markets", [])[:2]}}
st, d = get(f"{K}/markets?series_ticker=KXBTC15M&status=open&limit=2")
OUT["kalshi_open"] = {"status": st, "body": d if not isinstance(d, dict) else d.get("markets", [])[:1]}
mk = (OUT["kalshi_settled"].get("body") or {}).get("markets") if isinstance(OUT["kalshi_settled"].get("body"), dict) else None
if mk:
    t = mk[0]["ticker"]; ct = int(time.mktime(time.strptime(mk[0]["close_time"][:19], "%Y-%m-%dT%H:%M:%S"))) - time.timezone
    for path in (f"{K}/series/KXBTC15M/markets/{t}/candlesticks?start_ts={ct-1200}&end_ts={ct+60}&period_interval=1",
                 f"{K}/markets/trades?ticker={t}&limit=5"):
        st, d = get(path); OUT[path.split('/')[-1].split('?')[0]] = {"status": st, "body": d if not isinstance(d, dict) else {k: (v[:3] if isinstance(v, list) else v) for k, v in d.items()}}
    # how far back do settled markets go?
    st, d = get(f"{K}/markets?series_ticker=KXBTC15M&status=settled&limit=1000")
    if isinstance(d, dict):
        ms = d.get("markets", []); OUT["kalshi_page1"] = {"n": len(ms), "oldest": ms[-1]["close_time"] if ms else None, "newest": ms[0]["close_time"] if ms else None, "cursor": bool(d.get("cursor"))}
st, d = get(f"{K}/series/KXBTC15M")
OUT["kalshi_series"] = {"status": st, "body": d}
for name, url in [("binance_fut_funding", "https://fapi.binance.com/fapi/v1/fundingRate?symbol=BTCUSDT&limit=2"),
                  ("binance_fut_oi", "https://fapi.binance.com/fapi/v1/openInterest?symbol=BTCUSDT"),
                  ("bybit_oi", "https://api.bybit.com/v5/market/open-interest?category=linear&symbol=BTCUSDT&intervalTime=5min&limit=2"),
                  ("okx_funding", "https://www.okx.com/api/v5/public/funding-rate?instId=BTC-USDT-SWAP")]:
    st, d = get(url); OUT[name] = {"status": st, "body": str(d)[:300]}
json.dump(OUT, open("lab/probe.json", "w"), indent=1, default=str)
print(json.dumps(OUT, default=str)[:3000])
