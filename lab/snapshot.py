"""Live snapshot of the open Kalshi 15-minute BTC window plus recent Coinbase candles."""
import json, time, urllib.request
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "btc-snap"}), timeout=20) as r:
        return json.loads(r.read().decode())
K = "https://api.elections.kalshi.com/trade-api/v2"
out = {"fetched_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
ms = get(f"{K}/markets?series_ticker=KXBTC15M&status=open&limit=5").get("markets", [])
out["markets"] = [{k: m.get(k) for k in ("ticker", "open_time", "close_time", "floor_strike", "yes_bid_dollars", "yes_ask_dollars", "no_bid_dollars", "no_ask_dollars", "last_price_dollars", "volume_fp", "open_interest_fp")} for m in ms]
if ms:
    t = sorted(ms, key=lambda m: m["close_time"])[0]["ticker"]
    try: out["orderbook"] = get(f"{K}/markets/{t}/orderbook?depth=8")
    except Exception as e: out["orderbook"] = str(e)
    try: out["trades"] = get(f"{K}/markets/trades?ticker={t}&limit=40").get("trades", [])
    except Exception as e: out["trades"] = str(e)
out["ticker"] = get("https://api.exchange.coinbase.com/products/BTC-USD/ticker")
out["c1m"] = get("https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=60")[:240]
out["c15m"] = get("https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=900")[:100]
out["c1h"] = get("https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=3600")[:120]
json.dump(out, open("lab/snapshot.json", "w"))
print(json.dumps(out["markets"], indent=1), out["ticker"])
