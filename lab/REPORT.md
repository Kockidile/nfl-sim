# BTC lab data report

Coverage: 2025-12-04 to 2026-12-19, 381 days, 547,686 Coinbase minutes, 7,905 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.18, 95th pct $19.41, mean signed $2.48.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9762 of 7905 windows; within $25 of the strike: 0.8881 of 1654.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7905, Brier 0.1902, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=297, avg mid 0.069, actual yes 0.047
    - mid 10-20c: n=744, avg mid 0.152, actual yes 0.144
    - mid 20-30c: n=941, avg mid 0.25, actual yes 0.243
    - mid 30-40c: n=1004, avg mid 0.349, actual yes 0.326
    - mid 40-50c: n=993, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1027, avg mid 0.549, actual yes 0.54
    - mid 60-70c: n=993, avg mid 0.651, actual yes 0.632
    - mid 70-80c: n=915, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=681, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=310, avg mid 0.933, actual yes 0.961
- 5m_left: n=7905, Brier 0.1287, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1645, avg mid 0.041, actual yes 0.042
    - mid 10-20c: n=783, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=637, avg mid 0.248, actual yes 0.22
    - mid 30-40c: n=510, avg mid 0.35, actual yes 0.343
    - mid 40-50c: n=479, avg mid 0.45, actual yes 0.468
    - mid 50-60c: n=477, avg mid 0.551, actual yes 0.532
    - mid 60-70c: n=496, avg mid 0.65, actual yes 0.593
    - mid 70-80c: n=577, avg mid 0.751, actual yes 0.749
    - mid 80-90c: n=728, avg mid 0.854, actual yes 0.832
    - mid 90-100c: n=1573, avg mid 0.96, actual yes 0.962
- 2m_left: n=7266, Brier 0.0756, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2588, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=409, avg mid 0.146, actual yes 0.154
    - mid 20-30c: n=299, avg mid 0.249, actual yes 0.291
    - mid 30-40c: n=231, avg mid 0.347, actual yes 0.329
    - mid 40-50c: n=254, avg mid 0.449, actual yes 0.429
    - mid 50-60c: n=223, avg mid 0.549, actual yes 0.475
    - mid 60-70c: n=250, avg mid 0.651, actual yes 0.676
    - mid 70-80c: n=267, avg mid 0.748, actual yes 0.727
    - mid 80-90c: n=379, avg mid 0.853, actual yes 0.836
    - mid 90-100c: n=2366, avg mid 0.978, actual yes 0.981
