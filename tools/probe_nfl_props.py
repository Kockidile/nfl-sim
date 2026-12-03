import requests
K="https://api.elections.kalshi.com/trade-api/v2"; s=requests.Session()
ser=s.get(f"{K}/series",params={"category":"Sports"},timeout=60).json().get("series") or []
for t in sorted(x["ticker"] for x in ser if x["ticker"].startswith("KXNFL")):
    ms=s.get(f"{K}/markets",params={"series_ticker":t,"status":"open","limit":1000},timeout=60).json().get("markets") or []
    for m in ms:
        if "KCLAR" in m.get("event_ticker","") or "LARKC" in m.get("event_ticker",""):
            print("MK",t,"|",m.get("ticker"),"|",m.get("title"),"|",m.get("yes_sub_title"),"|",m.get("yes_bid_dollars"),m.get("yes_ask_dollars"),"|",m.get("volume_fp"))
