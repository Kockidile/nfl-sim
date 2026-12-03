# Walk-forward test: can anything beat Kalshi's price?

22,148 decision points (12, 10, 8 and 5 minutes left) from 9 weeks. Each week is predicted by a model fit only on the weeks before it (first 2 weeks are training only).

## Prediction error on unseen weeks (log loss, lower is better)

- Kalshi mid as-is: 0.5209
- Kalshi mid, recalibrated: 0.5209 (+0.0000 vs mid; better in 5 of 7 weeks)
- + page model (distance/volatility): 0.5207 (-0.0002 vs mid; better in 5 of 7 weeks)
- + BTC momentum: 0.5209 (-0.0001 vs mid; better in 4 of 7 weeks)
- + Kalshi quote momentum: 0.5210 (+0.0001 vs mid; better in 5 of 7 weeks)
- + structure and liquidity (VWAP, prior day, sweeps, FVGs): 0.5213 (+0.0004 vs mid; better in 4 of 7 weeks)
- + volatility, volume, time of day: 0.5217 (+0.0007 vs mid; better in 2 of 7 weeks)
- + everything: 0.5217 (+0.0008 vs mid; better in 2 of 7 weeks)

## Trading the predictions on unseen weeks (hold to settle, buy at the ask, Kalshi fee paid)

- Kalshi mid, recalibrated, edge >= 2c: 27 trades, avg -5.15c per contract (95% range -12.5 to +2.2c)
- Kalshi mid, recalibrated, edge >= 4c: no trades
- + page model (distance/volatility), edge >= 2c: 277 trades, avg -0.13c per contract (95% range -3.5 to +3.3c)
- + page model (distance/volatility), edge >= 4c: 12 trades, avg +11.69c per contract (95% range +9.7 to +13.6c)
- + BTC momentum, edge >= 2c: 1370 trades, avg +1.99c per contract (95% range -0.4 to +4.4c)
- + BTC momentum, edge >= 4c: 142 trades, avg -0.23c per contract (95% range -8.2 to +7.7c)
- + Kalshi quote momentum, edge >= 2c: 89 trades, avg -6.34c per contract (95% range -14.4 to +1.7c)
- + Kalshi quote momentum, edge >= 4c: no trades
- + structure and liquidity (VWAP, prior day, sweeps, FVGs), edge >= 2c: 1685 trades, avg +1.80c per contract (95% range -0.3 to +3.9c)
- + structure and liquidity (VWAP, prior day, sweeps, FVGs), edge >= 4c: 173 trades, avg +6.78c per contract (95% range +0.1 to +13.5c)
- + volatility, volume, time of day, edge >= 2c: 1663 trades, avg -1.86c per contract (95% range -4.0 to +0.3c)
- + volatility, volume, time of day, edge >= 4c: 214 trades, avg -6.90c per contract (95% range -13.1 to -0.8c)
- + everything, edge >= 2c: 3552 trades, avg -0.15c per contract (95% range -1.6 to +1.3c)
- + everything, edge >= 4c: 959 trades, avg +0.04c per contract (95% range -3.0 to +3.0c)

## Single features vs Kalshi's error (y - mid), all decision points

t-stat above about 3 is worth a second look; with ~22 features, one or two near 2 are expected by chance.

- model_gap: t = +2.01
- z: t = +0.38
- ret1: t = +0.79
- ret3: t = +1.36
- ret5: t = +0.69
- ret15: t = -2.56
- ret60: t = -0.15
- slope: t = +1.66
- dm1: t = +0.06
- dm3: t = +0.32
- vwap: t = +2.72
- pdh: t = +0.33
- pdl: t = +2.20
- sweep: t = -1.88
- fvg: t = -1.14
- volr: t = -1.51
- volu: t = +0.52
- hs: t = +1.71
- hc: t = -0.66
- us_open: t = -1.03
- weekend: t = +3.01
- spread: t = -1.95
