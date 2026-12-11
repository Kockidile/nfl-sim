# BTC lab data report

Coverage: 2025-12-04 to 2026-12-11, 373 days, 536,610 Coinbase minutes, 7,175 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.26, 95th pct $19.71, mean signed $2.82.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9753 of 7175 windows; within $25 of the strike: 0.885 of 1513.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7175, Brier 0.1911, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=276, avg mid 0.07, actual yes 0.051
    - mid 10-20c: n=681, avg mid 0.152, actual yes 0.142
    - mid 20-30c: n=859, avg mid 0.25, actual yes 0.251
    - mid 30-40c: n=904, avg mid 0.349, actual yes 0.334
    - mid 40-50c: n=889, avg mid 0.451, actual yes 0.421
    - mid 50-60c: n=932, avg mid 0.549, actual yes 0.542
    - mid 60-70c: n=891, avg mid 0.651, actual yes 0.625
    - mid 70-80c: n=832, avg mid 0.751, actual yes 0.749
    - mid 80-90c: n=634, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=277, avg mid 0.933, actual yes 0.96
- 5m_left: n=7175, Brier 0.1297, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1506, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=713, avg mid 0.147, actual yes 0.177
    - mid 20-30c: n=577, avg mid 0.248, actual yes 0.224
    - mid 30-40c: n=452, avg mid 0.349, actual yes 0.334
    - mid 40-50c: n=451, avg mid 0.45, actual yes 0.47
    - mid 50-60c: n=428, avg mid 0.551, actual yes 0.53
    - mid 60-70c: n=446, avg mid 0.65, actual yes 0.596
    - mid 70-80c: n=514, avg mid 0.751, actual yes 0.743
    - mid 80-90c: n=658, avg mid 0.853, actual yes 0.828
    - mid 90-100c: n=1430, avg mid 0.96, actual yes 0.962
- 2m_left: n=6592, Brier 0.075, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2368, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=364, avg mid 0.146, actual yes 0.151
    - mid 20-30c: n=268, avg mid 0.249, actual yes 0.291
    - mid 30-40c: n=208, avg mid 0.348, actual yes 0.332
    - mid 40-50c: n=230, avg mid 0.449, actual yes 0.435
    - mid 50-60c: n=203, avg mid 0.55, actual yes 0.483
    - mid 60-70c: n=226, avg mid 0.652, actual yes 0.677
    - mid 70-80c: n=238, avg mid 0.748, actual yes 0.731
    - mid 80-90c: n=342, avg mid 0.854, actual yes 0.842
    - mid 90-100c: n=2145, avg mid 0.978, actual yes 0.981
