# BTC lab

Testing ground for the Bitcoin page (`docs/btc.html`). Strategy math lives in `docs/btc-engine.js`, which the page and the backtester both load, so what's tested is what's traded.

| File | What it does |
| --- | --- |
| `collect.py` | Saves Coinbase BTC-USD 1-minute candles (with volume) and every settled Kalshi KXBTC15M window with its minute-by-minute bid/ask to `data/` (one CSV per UTC day). |
| `check.py` | Data quality: gaps, Coinbase vs Kalshi settlement, Kalshi's own calibration and spread. Writes `REPORT.md`. |
| `backtest.js` | Replays every settled window with the page's engine and real Kalshi quotes. Writes `BACKTEST.md`. |
| `features.py` + `walkforward.py` | Phase 3: computes momentum, structure, liquidity, volume and time features at every decision point, then tests week by week whether any of them beats Kalshi's own price on weeks they never saw. Writes `WALKFORWARD.md`. |
| `test_lookahead.js` | Fails if any decision changes when future candles/quotes are deleted. |

Scheduled by `.github/workflows/btc-data.yml`: data hourly, backtest daily at 00:xx UTC. Every change to `btc-engine.js` bumps `VERSION` and gets a row in the strategy record.
