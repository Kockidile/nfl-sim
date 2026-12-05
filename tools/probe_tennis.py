import requests,json
K="https://api.elections.kalshi.com/trade-api/v2"; s=requests.Session()
for t in ["KXATPCHALLENGERDOUBLES","KXATPCHALLENGERSETWINNER","KXITFMATCH","KXITFWMATCH"]:
    for st in ["open","unopened","active",None]:
        p={"series_ticker":t,"limit":200,"with_nested_markets":"true"}
        if st: p["status"]=st
        j=s.get(f"{K}/events",params=p,timeout=60).json(); ev=j.get("events") or []
        print("CNT",t,st,len(ev), sorted(set((m.get('status')) for e in ev for m in e.get('markets') or [])))
    p={"series_ticker":t,"status":"open","limit":1,"with_nested_markets":"true"}
    ev=(s.get(f"{K}/events",params=p,timeout=60).json().get("events") or [])
    if ev:
        e=ev[0]
        for m in e.get("markets",[]): 
            for k in list(m):
                if k not in ("ticker","title","yes_sub_title","no_sub_title","rules_primary","yes_bid_dollars","yes_ask_dollars","volume_fp","occurrence_datetime","market_type","status"): m.pop(k)
        print("EV",json.dumps(e)[:2500])
