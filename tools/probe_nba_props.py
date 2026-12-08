import requests
K="https://api.elections.kalshi.com/trade-api/v2"; s=requests.Session()
for t in ["KXNBAPTS","KXNBAREB","KXNBAAST","KXNBA3PT","KXNBAPRA"]:
    cur=None
    while True:
        p={"series_ticker":t,"status":"open","limit":1000}
        if cur: p["cursor"]=cur
        j=s.get(f"{K}/markets",params=p,timeout=60).json()
        for m in j.get("markets") or []:
            if "26DEC07" in m.get("event_ticker",""):
                print("MK",t,"|",m.get("event_ticker"),"|",m.get("title"),"|",m.get("yes_bid_dollars"),m.get("yes_ask_dollars"))
        cur=j.get("cursor")
        if not cur or not j.get("markets"): break
