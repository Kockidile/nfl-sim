import requests
K="https://api.elections.kalshi.com/trade-api/v2"; s=requests.Session()
ser=[]; cur=None
for _ in range(20):
    p={"limit":1000}
    if cur: p["cursor"]=cur
    j=s.get(f"{K}/series",params=p,timeout=60).json(); ser+=j.get("series") or []; cur=j.get("cursor")
    if not cur: break
print("TOTALSER",len(ser))
ten=[x for x in ser if "tennis" in ((x.get("category") or "")+(x.get("title") or "")+" ".join(x.get("tags") or [])).lower() or any(k in x["ticker"] for k in ("ATP","WTA","ITF","TENNIS","CHALLENGER","DAVIS","UNITEDCUP"))]
for x in sorted(ten,key=lambda x:x["ticker"]):
    j=s.get(f"{K}/events",params={"series_ticker":x["ticker"],"status":"open","limit":200},timeout=60).json()
    ev=j.get("events") or []
    print("SER",x["ticker"],"|",x.get("title"),"|",len(ev),"|",ev[0].get("title") if ev else "")
