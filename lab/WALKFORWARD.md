# Walk-forward test: can anything beat Kalshi's price?

28,456 decision points (12, 10, 8 and 5 minutes left) from 11 weeks. Each week is predicted by a model fit only on the weeks before it (first 2 weeks are training only).

## Prediction error on unseen weeks (log loss, lower is better)

- Kalshi mid as-is: 0.5189
- Kalshi mid, recalibrated: 0.5190 (+0.0001 vs mid; better in 4 of 9 weeks)
- + page model (distance/volatility): 0.5194 (+0.0004 vs mid; better in 3 of 9 weeks)
- + BTC momentum: 0.5189 (-0.0001 vs mid; better in 4 of 9 weeks)
- + Kalshi quote momentum: 0.5191 (+0.0001 vs mid; better in 4 of 9 weeks)
- + structure and liquidity (VWAP, prior day, sweeps, FVGs): 0.5193 (+0.0004 vs mid; better in 4 of 9 weeks)
- + volatility, volume, time of day: 0.5198 (+0.0009 vs mid; better in 4 of 9 weeks)
- + everything: 0.5209 (+0.0020 vs mid; better in 4 of 9 weeks)

## Trading the predictions on unseen weeks (hold to settle, buy at the ask, Kalshi fee paid)

- Kalshi mid, recalibrated, edge >= 2c: 277 trades, avg +0.61c per contract (95% range -3.4 to +4.6c)
- Kalshi mid, recalibrated, edge >= 4c: no trades
- + page model (distance/volatility), edge >= 2c: 785 trades, avg -2.04c per contract (95% range -4.9 to +0.8c)
- + page model (distance/volatility), edge >= 4c: 98 trades, avg -9.92c per contract (95% range -19.4 to -0.4c)
- + BTC momentum, edge >= 2c: 2094 trades, avg +1.59c per contract (95% range -0.3 to +3.5c)
- + BTC momentum, edge >= 4c: 230 trades, avg -2.19c per contract (95% range -8.2 to +3.8c)
- + Kalshi quote momentum, edge >= 2c: 279 trades, avg -0.82c per contract (95% range -4.9 to +3.3c)
- + Kalshi quote momentum, edge >= 4c: no trades
- + structure and liquidity (VWAP, prior day, sweeps, FVGs), edge >= 2c: 2140 trades, avg +0.54c per contract (95% range -1.3 to +2.4c)
- + structure and liquidity (VWAP, prior day, sweeps, FVGs), edge >= 4c: 265 trades, avg +1.60c per contract (95% range -3.9 to +7.1c)
- + volatility, volume, time of day, edge >= 2c: 2996 trades, avg -1.53c per contract (95% range -3.1 to +0.1c)
- + volatility, volume, time of day, edge >= 4c: 836 trades, avg -2.07c per contract (95% range -5.3 to +1.1c)
- + everything, edge >= 2c: 5572 trades, avg -0.25c per contract (95% range -1.4 to +0.9c)
- + everything, edge >= 4c: 2098 trades, avg -0.46c per contract (95% range -2.5 to +1.6c)

## Single features vs Kalshi's error (y - mid), all decision points

t-stat above about 3 is worth a second look; with ~22 features, one or two near 2 are expected by chance.

- model_gap: t = +1.29
- z: t = +0.63
- ret1: t = +1.43
- ret3: t = +1.68
- ret5: t = +1.20
- ret15: t = -2.34
- ret60: t = +0.40
- slope: t = +1.99
- dm1: t = +0.84
- dm3: t = +0.26
- vwap: t = +2.50
- pdh: t = -0.85
- pdl: t = +1.84
- sweep: t = -2.13
- fvg: t = -1.28
- volr: t = -0.72
- volu: t = +0.04
- hs: t = +2.69
- hc: t = -1.31
- us_open: t = -1.39
- weekend: t = +5.00
- spread: t = -1.72
