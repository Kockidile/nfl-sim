# Walk-forward test: can anything beat Kalshi's price?

25,660 decision points (12, 10, 8 and 5 minutes left) from 10 weeks. Each week is predicted by a model fit only on the weeks before it (first 2 weeks are training only).

## Prediction error on unseen weeks (log loss, lower is better)

- Kalshi mid as-is: 0.5176
- Kalshi mid, recalibrated: 0.5177 (+0.0001 vs mid; better in 4 of 8 weeks)
- + page model (distance/volatility): 0.5181 (+0.0005 vs mid; better in 3 of 8 weeks)
- + BTC momentum: 0.5175 (-0.0000 vs mid; better in 4 of 8 weeks)
- + Kalshi quote momentum: 0.5177 (+0.0001 vs mid; better in 4 of 8 weeks)
- + structure and liquidity (VWAP, prior day, sweeps, FVGs): 0.5180 (+0.0005 vs mid; better in 4 of 8 weeks)
- + volatility, volume, time of day: 0.5188 (+0.0012 vs mid; better in 3 of 8 weeks)
- + everything: 0.5199 (+0.0024 vs mid; better in 3 of 8 weeks)

## Trading the predictions on unseen weeks (hold to settle, buy at the ask, Kalshi fee paid)

- Kalshi mid, recalibrated, edge >= 2c: 277 trades, avg +0.61c per contract (95% range -3.4 to +4.6c)
- Kalshi mid, recalibrated, edge >= 4c: no trades
- + page model (distance/volatility), edge >= 2c: 784 trades, avg -2.05c per contract (95% range -4.9 to +0.8c)
- + page model (distance/volatility), edge >= 4c: 98 trades, avg -9.92c per contract (95% range -19.4 to -0.4c)
- + BTC momentum, edge >= 2c: 1912 trades, avg +1.72c per contract (95% range -0.2 to +3.7c)
- + BTC momentum, edge >= 4c: 211 trades, avg -1.57c per contract (95% range -7.8 to +4.6c)
- + Kalshi quote momentum, edge >= 2c: 279 trades, avg -0.82c per contract (95% range -4.9 to +3.3c)
- + Kalshi quote momentum, edge >= 4c: no trades
- + structure and liquidity (VWAP, prior day, sweeps, FVGs), edge >= 2c: 2059 trades, avg +0.51c per contract (95% range -1.4 to +2.4c)
- + structure and liquidity (VWAP, prior day, sweeps, FVGs), edge >= 4c: 263 trades, avg +1.66c per contract (95% range -3.8 to +7.2c)
- + volatility, volume, time of day, edge >= 2c: 2911 trades, avg -1.62c per contract (95% range -3.3 to +0.0c)
- + volatility, volume, time of day, edge >= 4c: 836 trades, avg -2.07c per contract (95% range -5.3 to +1.1c)
- + everything, edge >= 2c: 5058 trades, avg -0.57c per contract (95% range -1.8 to +0.7c)
- + everything, edge >= 4c: 1965 trades, avg -1.09c per contract (95% range -3.2 to +1.0c)

## Single features vs Kalshi's error (y - mid), all decision points

t-stat above about 3 is worth a second look; with ~22 features, one or two near 2 are expected by chance.

- model_gap: t = +0.93
- z: t = +0.58
- ret1: t = +1.20
- ret3: t = +1.67
- ret5: t = +0.97
- ret15: t = -2.09
- ret60: t = +0.24
- slope: t = +2.11
- dm1: t = +0.72
- dm3: t = +0.57
- vwap: t = +2.26
- pdh: t = -0.95
- pdl: t = +1.05
- sweep: t = -2.74
- fvg: t = -0.98
- volr: t = -1.52
- volu: t = -0.68
- hs: t = +2.02
- hc: t = -0.73
- us_open: t = -2.06
- weekend: t = +3.79
- spread: t = -1.69
