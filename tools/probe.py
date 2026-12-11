import requests
K="https://api.elections.kalshi.com/trade-api/v2"; s=requests.Session()
for t in ["KXNBAPTS","KXNBAREB","KXNBAAST","KXNBA3PT","KXNBAPRA","KXNFLPASSYDS","KXNFLRECYDS","KXNFLRSHYDS","KXNFLTOTAL","KXNFLGAME"]:
    cur=None
    while True:
        p={"series_ticker":t,"status":"open","limit":1000}
        if cur: p["cursor"]=cur
        j=s.get(f"{K}/markets",params=p,timeout=60).json()
        for m in j.get("markets") or []:
            e=m.get("event_ticker","")
            if "26DEC10" in e:
                print("MK",t,"|",e,"|",m.get("title"),"|",m.get("yes_sub_title"),"|",m.get("yes_bid_dollars"),m.get("yes_ask_dollars"),"|",m.get("volume_fp"))
        cur=j.get("cursor")
        if not cur or not j.get("markets"): break
