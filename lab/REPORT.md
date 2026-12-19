# BTC lab data report

Coverage: 2025-12-04 to 2026-12-19, 381 days, 547,282 Coinbase minutes, 7,878 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.19, 95th pct $19.41, mean signed $2.49.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9761 of 7878 windows; within $25 of the strike: 0.8877 of 1647.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7878, Brier 0.1902, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=297, avg mid 0.069, actual yes 0.047
    - mid 10-20c: n=741, avg mid 0.152, actual yes 0.144
    - mid 20-30c: n=940, avg mid 0.25, actual yes 0.244
    - mid 30-40c: n=999, avg mid 0.349, actual yes 0.326
    - mid 40-50c: n=989, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1022, avg mid 0.55, actual yes 0.541
    - mid 60-70c: n=991, avg mid 0.651, actual yes 0.633
    - mid 70-80c: n=909, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=680, avg mid 0.848, actual yes 0.826
    - mid 90-100c: n=310, avg mid 0.933, actual yes 0.961
- 5m_left: n=7878, Brier 0.1286, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1642, avg mid 0.041, actual yes 0.042
    - mid 10-20c: n=781, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=636, avg mid 0.248, actual yes 0.22
    - mid 30-40c: n=507, avg mid 0.35, actual yes 0.343
    - mid 40-50c: n=477, avg mid 0.45, actual yes 0.468
    - mid 50-60c: n=474, avg mid 0.551, actual yes 0.53
    - mid 60-70c: n=493, avg mid 0.65, actual yes 0.594
    - mid 70-80c: n=574, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=725, avg mid 0.853, actual yes 0.833
    - mid 90-100c: n=1569, avg mid 0.96, actual yes 0.962
- 2m_left: n=7239, Brier 0.0756, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2583, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=405, avg mid 0.146, actual yes 0.156
    - mid 20-30c: n=297, avg mid 0.249, actual yes 0.29
    - mid 30-40c: n=229, avg mid 0.347, actual yes 0.332
    - mid 40-50c: n=254, avg mid 0.449, actual yes 0.429
    - mid 50-60c: n=223, avg mid 0.549, actual yes 0.475
    - mid 60-70c: n=250, avg mid 0.651, actual yes 0.676
    - mid 70-80c: n=266, avg mid 0.748, actual yes 0.726
    - mid 80-90c: n=376, avg mid 0.854, actual yes 0.838
    - mid 90-100c: n=2356, avg mid 0.978, actual yes 0.982
