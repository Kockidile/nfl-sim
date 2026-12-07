# BTC phone alerts

Pushes BUY and SELL alerts for Kalshi's 15-minute Bitcoin windows to your phone, using the same model as `docs/btc.html`.

| File | What it does |
| --- | --- |
| `rules.js` | When to alert. BUY: model value minus Kalshi ask minus fee is at least 4¢, with 12–5 minutes left. SELL: bid reaches 1.3× entry (take profit), the model gives your side under 45% or 12 points less than at entry (invalidated), or 2 minutes left (time stop, or hold if the model gives your side 65%+). |
| `oracle.js` | Live loop, run by `.github/workflows/btc-alerts.yml`. Checks Coinbase and Kalshi every 15 seconds, pushes through [ntfy](https://ntfy.sh), sends a result after each window, and logs every alert to `data/alerts/log.csv`. |
| `replay.js` | Runs the same rules over every settled window in `data/`. Writes `REPLAY.md` and `replay.json` (rerun daily by `btc-data.yml`). |

## Setup (phone)

1. Install **ntfy** (App Store / Play Store) and subscribe to a private topic name.
2. On GitHub: Settings → Secrets and variables → Actions → New repository secret. Name `NTFY_TOPIC`, value = that topic name.
3. Actions → BTC alerts → Run workflow → tick "Just send a test notification".
4. Run it again without the box ticked to start (after that it keeps itself going).

Optional repository **variables** (same page, Variables tab): `ALERT_EDGE` (cents, default 4), `ALERT_TP` (default 1.3; 99 = hold to settle), `ALERT_QUIET` (e.g. `1-8` = no new BUY alerts 1am–8am), `ALERT_TZ` (default `Asia/Tokyo`), `ALERTS_OFF` = `1` to pause.
