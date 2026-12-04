# BTC lab data report

Coverage: 2025-12-04 to 2026-12-04, 366 days, 527,001 Coinbase minutes, 6,542 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.29, 95th pct $19.48, mean signed $3.1.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9742 of 6542 windows; within $25 of the strike: 0.8834 of 1424.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6542, Brier 0.1902, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=254, avg mid 0.07, actual yes 0.039
    - mid 10-20c: n=641, avg mid 0.151, actual yes 0.14
    - mid 20-30c: n=779, avg mid 0.251, actual yes 0.252
    - mid 30-40c: n=806, avg mid 0.35, actual yes 0.328
    - mid 40-50c: n=800, avg mid 0.451, actual yes 0.424
    - mid 50-60c: n=844, avg mid 0.549, actual yes 0.537
    - mid 60-70c: n=805, avg mid 0.651, actual yes 0.625
    - mid 70-80c: n=768, avg mid 0.752, actual yes 0.749
    - mid 80-90c: n=587, avg mid 0.848, actual yes 0.818
    - mid 90-100c: n=258, avg mid 0.933, actual yes 0.961
- 5m_left: n=6542, Brier 0.1283, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1384, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=639, avg mid 0.148, actual yes 0.167
    - mid 20-30c: n=522, avg mid 0.247, actual yes 0.22
    - mid 30-40c: n=419, avg mid 0.349, actual yes 0.332
    - mid 40-50c: n=413, avg mid 0.45, actual yes 0.465
    - mid 50-60c: n=390, avg mid 0.55, actual yes 0.533
    - mid 60-70c: n=401, avg mid 0.65, actual yes 0.591
    - mid 70-80c: n=461, avg mid 0.75, actual yes 0.74
    - mid 80-90c: n=602, avg mid 0.853, actual yes 0.831
    - mid 90-100c: n=1311, avg mid 0.96, actual yes 0.962
- 2m_left: n=6006, Brier 0.0759, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2149, avg mid 0.022, actual yes 0.025
    - mid 10-20c: n=339, avg mid 0.147, actual yes 0.145
    - mid 20-30c: n=247, avg mid 0.248, actual yes 0.304
    - mid 30-40c: n=188, avg mid 0.349, actual yes 0.324
    - mid 40-50c: n=209, avg mid 0.45, actual yes 0.44
    - mid 50-60c: n=186, avg mid 0.549, actual yes 0.473
    - mid 60-70c: n=211, avg mid 0.653, actual yes 0.673
    - mid 70-80c: n=216, avg mid 0.747, actual yes 0.722
    - mid 80-90c: n=310, avg mid 0.854, actual yes 0.832
    - mid 90-100c: n=1951, avg mid 0.978, actual yes 0.981
