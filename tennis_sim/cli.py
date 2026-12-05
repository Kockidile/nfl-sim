"""python -m tennis_sim export | backtest | slate"""
from __future__ import annotations

import argparse
import difflib
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from . import data, model, ratings

SERIES_TOUR = data.MATCH_SERIES
LEVEL_NAME = {"KXATPMATCH": "ATP", "KXWTAMATCH": "WTA", "KXATPCHALLENGERMATCH": "ATP Challenger", "KXCHALLENGERMATCH": "Challenger",
              "KXWTACHALLENGERMATCH": "WTA 125", "KXITFMATCH": "ITF Men", "KXITFWMATCH": "ITF Women", "KXUNITEDCUPMATCH": "United Cup",
              "KXDAVISCUPMATCH": "Davis Cup", "KXLAVERCUPMATCH": "Laver Cup", "KXTENNISEXHIBITION": "Exhibition", "KXEXHIBITIONMEN": "Exhibition",
              "KXEXHIBITIONWOMEN": "Exhibition", "KXSIXKINGSSLAMMATCH": "Six Kings Slam",
              "KXATPCHALLENGERSETWINNER": "ATP Challenger", "KXWTACHALLENGERSETWINNER": "WTA 125", "KXATPSETWINNER": "ATP",
              "KXWTASETWINNER": "WTA", "KXDAVISCUPSETWINNER": "Davis Cup", "KXATPCHALLENGERDOUBLES": "ATP Challenger doubles",
              "KXATPDOUBLES": "ATP doubles", "KXWTADOUBLES": "WTA doubles", "KXITFDOUBLES": "ITF Men doubles", "KXITFWDOUBLES": "ITF Women doubles"}
DOUBLES_SHRINK = 0.7   # doubles is much more random than singles, and singles ratings only partly carry over


def _lookup(R: ratings.Ratings, name: str, tour: str):
    key = data.norm(name)
    p = R.find(key, tour)
    if p:
        return p
    pool = [k for (t, k) in R.p if tour in ("?", t)]
    parts = key.split()
    if parts:  # same surname + first initial
        cands = [k for k in pool if k.split() and k.split()[-1] == parts[-1] and k[0] == key[0]]
        if len(cands) == 1:
            return R.find(cands[0], tour)
    hit = difflib.get_close_matches(key, pool, n=1, cutoff=0.88)
    return R.find(hit[0], tour) if hit else None


def _context(verbose=True):
    matches, smap, end = data.load_all(verbose)
    R = ratings.build(matches)
    return matches, smap, end, R


def analyze(R, smap, ev, series, now):
    p = data.parse_match_event(ev)
    if not p:
        return None
    tour = SERIES_TOUR.get(series, "?")
    a_name, b_name = p["players"]
    A, B = _lookup(R, a_name, tour), _lookup(R, b_name, tour)
    surface = data.surface_from_name(p["tourney"] or p["title"], smap) or "Hard"
    slam = any(s in (p["tourney"] or "").lower() for s in ("australian open", "roland", "french open", "wimbledon", "us open"))
    best_of = 5 if tour == "M" and slam and "qualif" not in (p["tourney"] or "").lower() else 3
    pa_mkt, pb_mkt = data.price(p["markets"][a_name]), data.price(p["markets"][b_name])
    mkt = None
    if pa_mkt["mid"] and pb_mkt["mid"]:
        mkt = pa_mkt["mid"] / (pa_mkt["mid"] + pb_mkt["mid"])
    item = {"event": p["event"], "series": series, "level": LEVEL_NAME.get(series, series), "title": p["title"],
            "tourney": p["tourney"], "surface": surface, "best_of": best_of,
            "start": p["start"].isoformat() + "Z" if p["start"] else None,
            "players": [a_name, b_name], "market": {"p_a": mkt, "a": pa_mkt, "b": pb_mkt}}
    if not A or not B:
        item["missing"] = [n for n, x in ((a_name, A), (b_name, B)) if not x]
        return item
    if tour == "?":
        tour = A.tour
    asof = pd.Timestamp(now.replace(tzinfo=None))
    pa_prof, pb_prof = ratings.profile(A, asof, surface), ratings.profile(B, asof, surface)
    elo_p = ratings.predict(A.rating(surface), B.rating(surface))
    sa, sb = model.base_serve_probs(A.serve, B.serve, tour)
    ca, cb = model.calibrate(sa, sb, elo_p, best_of)
    sim = model.simulate(ca, cb, best_of, n=12000)
    g = sim.pop("games")
    med = sim["games_median"]
    lines = {f"{x + .5:g}": float((g > x + .5).mean()) for x in range(int(med) - 4, int(med) + 4)}
    n_min = min(A.n, B.n)
    stale = max(999 if pa_prof["days_rest"] is None else pa_prof["days_rest"],
                999 if pb_prof["days_rest"] is None else pb_prof["days_rest"])
    conf = "high" if n_min >= 40 and stale <= 45 else "medium" if n_min >= 15 and stale <= 120 else "low"
    notes = []
    for nm, pr in ((a_name, pa_prof), (b_name, pb_prof)):
        if pr["played_7d"] >= 4:
            notes.append(f"{nm} has played {pr['played_7d']} matches in the last 7 days (fatigue risk)")
        if pr["days_rest"] is not None and pr["days_rest"] > 60:
            notes.append(f"{nm}: no result in our data for {pr['days_rest']} days (injury layoff or data gap)")
        if not pr["serve"]:
            notes.append(f"{nm}: no serve stats in the last year; set/score shape uses tour averages")
    h2h = [x for x in A.results if data.norm(x[2]) == B.key]
    item.update({
        "tour": tour, "a": pa_prof, "b": pb_prof, "confidence": conf, "notes": notes,
        "h2h": f"{sum(x[1] for x in h2h)}-{sum(not x[1] for x in h2h)}" if h2h else "0-0",
        "model": {"p_a": sim["a_win"], "elo_p": elo_p, "set1_a": sim["set1_a"],
                  "set_scores": dict(list(sim["set_scores"].items())[:6]), "straight_sets": sim["straight_sets"],
                  "games_median": med, "games_mean": round(sim["games_mean"], 1), "games_over": lines,
                  "hold_a": round(sim["hold_a"], 3), "hold_b": round(sim["hold_b"], 3),
                  "spw_a": round(ca, 3), "spw_b": round(cb, 3)},
    })
    # Kalshi's ITF times are estimates and rescheduled matches keep old dates, so only call a
    # match live when its listed start is within the last 4 hours.
    nn = now.replace(tzinfo=None)
    started = p["start"] is not None and nn - timedelta(hours=4) <= p["start"] <= nn
    if started:
        item["live"] = True
        notes.insert(0, "Match has started: Kalshi's price reflects play so far, so there's no pre-match edge")
    elif mkt is not None:
        item["edge_a"] = sim["a_win"] - mkt
        vol = pa_mkt["volume"] + pb_mkt["volume"]
        if abs(item["edge_a"]) >= 0.20 and vol >= 10000:
            notes.insert(0, "Big gap vs a heavily traded market: traders may know something the model doesn't (injury, withdrawal, form). Treat with caution.")
    return item


def _two_markets(ev):
    mk = [m for m in ev.get("markets") or [] if m.get("market_type", "binary") == "binary"]
    if len(mk) != 2:
        return None
    names = [m.get("yes_sub_title") for m in mk]
    if not all(names):
        return None
    start = data._event_time(ev)
    return names, mk, start


def _started(start, now):
    nn = now.replace(tzinfo=None)
    return start is not None and nn - timedelta(hours=4) <= start <= nn


def analyze_set(ev, series, singles, now):
    """Set-winner market, priced from the singles simulation of the same match."""
    t = _two_markets(ev)
    if not t:
        return None
    names, mk, start = t
    sn = (ev.get("event_ticker") or "").rsplit("-", 1)[-1]
    if sn != "1":   # set 2+ markets are thin and depend on how set 1 went; price set 1 only
        return None
    parent = singles.get(frozenset(data.norm(n) for n in names))
    if not parent or "model" not in parent:
        return None
    flip = data.norm(names[0]) != data.norm(parent["players"][0])
    p_first = parent["model"]["set1_a"]
    p_a = 1 - p_first if flip else p_first
    pa, pb = data.price(mk[0]), data.price(mk[1])
    mkt = pa["mid"] / (pa["mid"] + pb["mid"]) if pa["mid"] and pb["mid"] else None
    pr = (parent["b"], parent["a"]) if flip else (parent["a"], parent["b"])
    return {"kind": "set", "set": int(sn), "event": ev.get("event_ticker"), "parent": parent["event"], "series": series,
            "level": LEVEL_NAME.get(series, series), "tourney": parent.get("tourney"), "surface": parent.get("surface"),
            "start": start.isoformat() + "Z" if start else parent.get("start"), "players": names,
            "market": {"p_a": mkt, "a": pa, "b": pb}, "model": {"p_a": p_a}, "confidence": parent.get("confidence"),
            "a": {k: pr[0].get(k) for k in ("matches", "played_7d", "last10", "rank")},
            "b": {k: pr[1].get(k) for k in ("matches", "played_7d", "last10", "rank")},
            "live": _started(start, now) or bool(parent.get("live"))}


def analyze_doubles(R, smap, ev, series, now):
    """Doubles: team strength = average of the two players' singles ratings, with the edge shrunk."""
    t = _two_markets(ev)
    if not t:
        return None
    names, mk, start = t
    teams = [[x.strip() for x in n.split("/")] for n in names]
    if any(len(tm) != 2 for tm in teams):
        return None
    tour = data.DOUBLES_SERIES.get(series, "?")
    r = data.RULE_RE.search(mk[0].get("rules_primary", ""))
    tourney = r.group(4) if r else ""
    surface = data.surface_from_name(tourney or ev.get("title", ""), smap) or "Hard"
    P = [[_lookup(R, n, tour) for n in tm] for tm in teams]
    pa, pb = data.price(mk[0]), data.price(mk[1])
    mkt = pa["mid"] / (pa["mid"] + pb["mid"]) if pa["mid"] and pb["mid"] else None
    item = {"kind": "doubles", "event": ev.get("event_ticker"), "series": series, "level": LEVEL_NAME.get(series, series),
            "tourney": tourney, "surface": surface, "start": start.isoformat() + "Z" if start else None,
            "players": names, "market": {"p_a": mkt, "a": pa, "b": pb}, "live": _started(start, now)}
    if not all(all(tm) for tm in P):
        return item
    ra = sum(x.rating(surface) for x in P[0]) / 2
    rb = sum(x.rating(surface) for x in P[1]) / 2
    raw = ratings.predict(ra, rb)
    lo = np.log(raw / (1 - raw)) * DOUBLES_SHRINK
    n_min = min(x.n for tm in P for x in tm)
    item.update({"model": {"p_a": float(1 / (1 + np.exp(-lo)))}, "confidence": "low",   # singles ratings are a rough guide for doubles: only shown under "Everything"
                
                 "a": {"matches": min(x.n for x in P[0]), "played_7d": 0}, "b": {"matches": min(x.n for x in P[1]), "played_7d": 0}})
    return item


def cmd_export(args):
    now = datetime.now(timezone.utc)
    matches, smap, end, R = _context(not args.quiet)
    out = {"sport": "tennis", "generated": now.isoformat(timespec="seconds"), "archive_end": str(end),
           "n_matches": int(len(matches)), "sources": matches.source.value_counts().to_dict(), "matches": []}
    for series in SERIES_TOUR:
        for ev in data.kalshi_events(series, "open", max_pages=5, ttl=900):
            try:
                it = analyze(R, smap, ev, series, now)
            except Exception as e:  # keep going if one match fails
                it = {"event": ev.get("event_ticker"), "title": ev.get("title"), "error": str(e)}
            if it:
                out["matches"].append(it)
    out["matches"].sort(key=lambda m: m.get("start") or "9999")
    singles = {frozenset(data.norm(n) for n in m["players"]): m for m in out["matches"] if m.get("players")}
    out["extras"] = []
    for series in data.SET_SERIES:
        for ev in data.kalshi_events(series, "open", max_pages=5, ttl=900):
            try:
                it = analyze_set(ev, series, singles, now)
            except Exception:
                it = None
            if it:
                out["extras"].append(it)
    for series in data.DOUBLES_SERIES:
        for ev in data.kalshi_events(series, "open", max_pages=5, ttl=900):
            try:
                it = analyze_doubles(R, smap, ev, series, now)
            except Exception:
                it = None
            if it:
                out["extras"].append(it)
    out["extras"].sort(key=lambda m: m.get("start") or "9999")
    out["backtest"] = backtest_summary(R)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(out, default=lambda o: None if o is None else float(o) if isinstance(o, (np.floating, np.integer)) else str(o), separators=(",", ":")))
    ok = sum(1 for m in out["matches"] if "model" in m)
    print(f"Wrote {args.out}: {len(out['matches'])} Kalshi matches ({ok} modelled), {len(out['extras'])} set/doubles markets")


def backtest_summary(R, since="2025-01-01", min_n=10) -> dict:
    log = pd.DataFrame(R.log, columns=["date", "tour", "source", "level", "w", "l", "p", "wn", "ln"])
    log = log[(log.date >= since) & (log.wn >= min_n) & (log.ln >= min_n)]
    if log.empty:
        return {}
    lo = np.log(log.p / (1 - log.p)) * ratings.ELO_SCALE
    p = (1 / (1 + np.exp(-lo))).clip(.01, .99)
    res = {"matches": int(len(log)), "accuracy": float((p > .5).mean()), "brier": float(((1 - p) ** 2).mean()),
           "log_loss": float(-np.log(p).mean())}
    # calibration: favourite's predicted vs actual win rate
    fav = np.maximum(p, 1 - p); fav_won = p > .5
    bins = pd.cut(fav, [.5, .6, .7, .8, .9, 1.0], include_lowest=True)
    cal = pd.DataFrame({"bin": bins, "pred": fav, "won": fav_won}).groupby("bin", observed=True).agg(n=("won", "size"), pred=("pred", "mean"), actual=("won", "mean"))
    res["calibration"] = [{"bin": str(i), "n": int(r.n), "pred": round(r.pred, 3), "actual": round(r.actual, 3)} for i, r in cal.iterrows()]
    res["by_level"] = {}
    lv = log.level.astype(str).str[:1].map({"G": "Grand Slam", "M": "Masters", "A": "Tour", "F": "Tour Finals", "C": "Challenger", "S": "ITF", "1": "ITF", "2": "ITF", "D": "Davis Cup"}).fillna("Other")
    for name, g in pd.DataFrame({"lv": lv, "p": p}).groupby("lv"):
        res["by_level"][name] = {"n": int(len(g)), "acc": round(float((g.p > .5).mean()), 3)}
    return res


def cmd_backtest(args):
    matches, smap, end, R = _context(not args.quiet)
    print(json.dumps(backtest_summary(R, args.since), indent=1))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="tennis_sim")
    ap.add_argument("-q", "--quiet", action="store_true")
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("export"); e.add_argument("--out", default="docs/tennis.json"); e.set_defaults(fn=cmd_export)
    b = sub.add_parser("backtest"); b.add_argument("--since", default="2025-01-01"); b.set_defaults(fn=cmd_backtest)
    args = ap.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()
