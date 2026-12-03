import requests
K="https://api.elections.kalshi.com/trade-api/v2"; s=requests.Session()
ser=s.get(f"{K}/series",params={"category":"Sports"},timeout=60).json().get("series") or []
for t in sorted(x["ticker"] for x in ser if x["ticker"].startswith("KXNFL")):
    cur=None
    while True:
        p={"series_ticker":t,"status":"open","limit":1000}
        if cur: p["cursor"]=cur
        j=s.get(f"{K}/markets",params=p,timeout=60).json()
        for m in j.get("markets") or []:
            e=m.get("event_ticker","")
            if ("KCLAR" in e or "LARKC" in e) and ("pass" in (m.get("title") or "").lower() or "PASS" in t):
                print("MK",t,"|",m.get("title"),"|",m.get("yes_bid_dollars"),m.get("yes_ask_dollars"))
        cur=j.get("cursor")
        if not cur or not j.get("markets"): break
