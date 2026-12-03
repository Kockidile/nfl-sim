# Walk-forward test: can anything beat Kalshi's price?

25,612 decision points (12, 10, 8 and 5 minutes left) from 10 weeks. Each week is predicted by a model fit only on the weeks before it (first 2 weeks are training only).

## Prediction error on unseen weeks (log loss, lower is better)

- Kalshi mid as-is: 0.5176
- Kalshi mid, recalibrated: 0.5177 (+0.0001 vs mid; better in 4 of 8 weeks)
- + page model (distance/volatility): 0.5182 (+0.0006 vs mid; better in 3 of 8 weeks)
- + BTC momentum: 0.5176 (+0.0000 vs mid; better in 5 of 8 weeks)
- + Kalshi quote momentum: 0.5177 (+0.0001 vs mid; better in 4 of 8 weeks)
- + structure and liquidity (VWAP, prior day, sweeps, FVGs): 0.5181 (+0.0005 vs mid; better in 4 of 8 weeks)
- + volatility, volume, time of day: 0.5188 (+0.0012 vs mid; better in 3 of 8 weeks)
- + everything: 0.5201 (+0.0025 vs mid; better in 3 of 8 weeks)

## Trading the predictions on unseen weeks (hold to settle, buy at the ask, Kalshi fee paid)

- Kalshi mid, recalibrated, edge >= 2c: 320 trades, avg +0.19c per contract (95% range -3.7 to +4.1c)
- Kalshi mid, recalibrated, edge >= 4c: no trades
- + page model (distance/volatility), edge >= 2c: 893 trades, avg -1.23c per contract (95% range -3.9 to +1.4c)
- + page model (distance/volatility), edge >= 4c: 119 trades, avg -8.93c per contract (95% range -17.6 to -0.3c)
- + BTC momentum, edge >= 2c: 1945 trades, avg +1.45c per contract (95% range -0.5 to +3.4c)
- + BTC momentum, edge >= 4c: 210 trades, avg -2.66c per contract (95% range -8.8 to +3.4c)
- + Kalshi quote momentum, edge >= 2c: 339 trades, avg -0.26c per contract (95% range -4.0 to +3.5c)
- + Kalshi quote momentum, edge >= 4c: no trades
- + structure and liquidity (VWAP, prior day, sweeps, FVGs), edge >= 2c: 2061 trades, avg +0.42c per contract (95% range -1.5 to +2.3c)
- + structure and liquidity (VWAP, prior day, sweeps, FVGs), edge >= 4c: 279 trades, avg +1.93c per contract (95% range -3.4 to +7.2c)
- + volatility, volume, time of day, edge >= 2c: 2954 trades, avg -1.53c per contract (95% range -3.2 to +0.1c)
- + volatility, volume, time of day, edge >= 4c: 841 trades, avg -1.70c per contract (95% range -4.9 to +1.5c)
- + everything, edge >= 2c: 5042 trades, avg -0.71c per contract (95% range -1.9 to +0.5c)
- + everything, edge >= 4c: 1973 trades, avg -1.42c per contract (95% range -3.5 to +0.6c)

## Single features vs Kalshi's error (y - mid), all decision points

t-stat above about 3 is worth a second look; with ~22 features, one or two near 2 are expected by chance.

- model_gap: t = +0.86
- z: t = +0.65
- ret1: t = +1.22
- ret3: t = +1.69
- ret5: t = +1.01
- ret15: t = -2.01
- ret60: t = +0.24
- slope: t = +2.09
- dm1: t = +0.73
- dm3: t = +0.60
- vwap: t = +2.27
- pdh: t = -0.90
- pdl: t = +1.14
- sweep: t = -2.71
- fvg: t = -0.92
- volr: t = -1.60
- volu: t = -0.60
- hs: t = +2.09
- hc: t = -0.75
- us_open: t = -2.22
- weekend: t = +3.75
- spread: t = -1.79
