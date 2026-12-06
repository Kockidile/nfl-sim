import requests
K="https://api.elections.kalshi.com/trade-api/v2"; s=requests.Session()
for t in ["KXNFLPASSYDS","KXNFLRECYDS","KXNFLRSHYDS","KXNFLTOTAL","KXNFLGAME","KXNFLSPREAD","KXNFLRECS","KXNFLANYTD"]:
    cur=None; n=0
    for _ in range(30):
        p={"series_ticker":t,"status":"open","limit":1000}
        if cur: p["cursor"]=cur
        j=s.get(f"{K}/markets",params=p,timeout=60).json()
        for m in j.get("markets") or []:
            if "26DEC06" in m.get("event_ticker",""):
                n+=1; print("MK",t,"|",m.get("event_ticker"),"|",m.get("title"),"|",m.get("yes_sub_title"),"|",m.get("yes_bid_dollars"),m.get("yes_ask_dollars"),"|",m.get("volume_fp"))
        cur=j.get("cursor")
        if not cur or not j.get("markets"): break
    print("SER",t,n)
