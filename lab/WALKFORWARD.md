# Walk-forward test: can anything beat Kalshi's price?

30,768 decision points (12, 10, 8 and 5 minutes left) from 12 weeks. Each week is predicted by a model fit only on the weeks before it (first 2 weeks are training only).

## Prediction error on unseen weeks (log loss, lower is better)

- Kalshi mid as-is: 0.5167
- Kalshi mid, recalibrated: 0.5168 (+0.0001 vs mid; better in 5 of 10 weeks)
- + page model (distance/volatility): 0.5171 (+0.0004 vs mid; better in 4 of 10 weeks)
- + BTC momentum: 0.5168 (+0.0001 vs mid; better in 4 of 10 weeks)
- + Kalshi quote momentum: 0.5168 (+0.0001 vs mid; better in 5 of 10 weeks)
- + structure and liquidity (VWAP, prior day, sweeps, FVGs): 0.5171 (+0.0004 vs mid; better in 5 of 10 weeks)
- + volatility, volume, time of day: 0.5173 (+0.0005 vs mid; better in 5 of 10 weeks)
- + everything: 0.5184 (+0.0017 vs mid; better in 5 of 10 weeks)

## Trading the predictions on unseen weeks (hold to settle, buy at the ask, Kalshi fee paid)

- Kalshi mid, recalibrated, edge >= 2c: 277 trades, avg +0.61c per contract (95% range -3.4 to +4.6c)
- Kalshi mid, recalibrated, edge >= 4c: no trades
- + page model (distance/volatility), edge >= 2c: 791 trades, avg -1.95c per contract (95% range -4.8 to +0.9c)
- + page model (distance/volatility), edge >= 4c: 98 trades, avg -9.92c per contract (95% range -19.4 to -0.4c)
- + BTC momentum, edge >= 2c: 2199 trades, avg +1.57c per contract (95% range -0.3 to +3.4c)
- + BTC momentum, edge >= 4c: 237 trades, avg -1.52c per contract (95% range -7.4 to +4.4c)
- + Kalshi quote momentum, edge >= 2c: 279 trades, avg -0.82c per contract (95% range -4.9 to +3.3c)
- + Kalshi quote momentum, edge >= 4c: no trades
- + structure and liquidity (VWAP, prior day, sweeps, FVGs), edge >= 2c: 2202 trades, avg +0.24c per contract (95% range -1.6 to +2.1c)
- + structure and liquidity (VWAP, prior day, sweeps, FVGs), edge >= 4c: 266 trades, avg +1.82c per contract (95% range -3.7 to +7.3c)
- + volatility, volume, time of day, edge >= 2c: 3030 trades, avg -1.39c per contract (95% range -3.0 to +0.2c)
- + volatility, volume, time of day, edge >= 4c: 836 trades, avg -2.07c per contract (95% range -5.3 to +1.1c)
- + everything, edge >= 2c: 5859 trades, avg -0.35c per contract (95% range -1.5 to +0.8c)
- + everything, edge >= 4c: 2154 trades, avg -0.39c per contract (95% range -2.4 to +1.6c)

## Single features vs Kalshi's error (y - mid), all decision points

t-stat above about 3 is worth a second look; with ~22 features, one or two near 2 are expected by chance.

- model_gap: t = +1.69
- z: t = +1.32
- ret1: t = +1.45
- ret3: t = +1.99
- ret5: t = +1.90
- ret15: t = -1.55
- ret60: t = +0.72
- slope: t = +1.93
- dm1: t = +1.14
- dm3: t = +0.60
- vwap: t = +2.75
- pdh: t = +0.09
- pdl: t = +2.85
- sweep: t = -1.97
- fvg: t = -1.02
- volr: t = -0.27
- volu: t = +0.05
- hs: t = +2.75
- hc: t = -0.74
- us_open: t = -2.09
- weekend: t = +6.42
- spread: t = -1.61
