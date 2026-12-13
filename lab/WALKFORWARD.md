# Walk-forward test: can anything beat Kalshi's price?

29,224 decision points (12, 10, 8 and 5 minutes left) from 12 weeks. Each week is predicted by a model fit only on the weeks before it (first 2 weeks are training only).

## Prediction error on unseen weeks (log loss, lower is better)

- Kalshi mid as-is: 0.5176
- Kalshi mid, recalibrated: 0.5178 (+0.0002 vs mid; better in 4 of 10 weeks)
- + page model (distance/volatility): 0.5181 (+0.0005 vs mid; better in 3 of 10 weeks)
- + BTC momentum: 0.5176 (+0.0000 vs mid; better in 4 of 10 weeks)
- + Kalshi quote momentum: 0.5178 (+0.0002 vs mid; better in 4 of 10 weeks)
- + structure and liquidity (VWAP, prior day, sweeps, FVGs): 0.5181 (+0.0005 vs mid; better in 4 of 10 weeks)
- + volatility, volume, time of day: 0.5184 (+0.0008 vs mid; better in 5 of 10 weeks)
- + everything: 0.5195 (+0.0019 vs mid; better in 5 of 10 weeks)

## Trading the predictions on unseen weeks (hold to settle, buy at the ask, Kalshi fee paid)

- Kalshi mid, recalibrated, edge >= 2c: 277 trades, avg +0.61c per contract (95% range -3.4 to +4.6c)
- Kalshi mid, recalibrated, edge >= 4c: no trades
- + page model (distance/volatility), edge >= 2c: 787 trades, avg -2.01c per contract (95% range -4.9 to +0.8c)
- + page model (distance/volatility), edge >= 4c: 98 trades, avg -9.92c per contract (95% range -19.4 to -0.4c)
- + BTC momentum, edge >= 2c: 2137 trades, avg +1.54c per contract (95% range -0.3 to +3.4c)
- + BTC momentum, edge >= 4c: 234 trades, avg -1.86c per contract (95% range -7.8 to +4.1c)
- + Kalshi quote momentum, edge >= 2c: 279 trades, avg -0.82c per contract (95% range -4.9 to +3.3c)
- + Kalshi quote momentum, edge >= 4c: no trades
- + structure and liquidity (VWAP, prior day, sweeps, FVGs), edge >= 2c: 2162 trades, avg +0.26c per contract (95% range -1.6 to +2.1c)
- + structure and liquidity (VWAP, prior day, sweeps, FVGs), edge >= 4c: 265 trades, avg +1.60c per contract (95% range -3.9 to +7.1c)
- + volatility, volume, time of day, edge >= 2c: 3004 trades, avg -1.47c per contract (95% range -3.1 to +0.1c)
- + volatility, volume, time of day, edge >= 4c: 836 trades, avg -2.07c per contract (95% range -5.3 to +1.1c)
- + everything, edge >= 2c: 5669 trades, avg -0.33c per contract (95% range -1.5 to +0.8c)
- + everything, edge >= 4c: 2119 trades, avg -0.35c per contract (95% range -2.4 to +1.6c)

## Single features vs Kalshi's error (y - mid), all decision points

t-stat above about 3 is worth a second look; with ~22 features, one or two near 2 are expected by chance.

- model_gap: t = +1.46
- z: t = +1.09
- ret1: t = +1.68
- ret3: t = +1.98
- ret5: t = +1.61
- ret15: t = -2.26
- ret60: t = +0.14
- slope: t = +1.45
- dm1: t = +1.21
- dm3: t = +0.62
- vwap: t = +2.43
- pdh: t = -0.06
- pdl: t = +1.96
- sweep: t = -1.95
- fvg: t = -1.52
- volr: t = -0.83
- volu: t = -0.01
- hs: t = +2.81
- hc: t = -1.03
- us_open: t = -1.37
- weekend: t = +5.62
- spread: t = -1.58
