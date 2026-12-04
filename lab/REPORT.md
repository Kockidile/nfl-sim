# BTC lab data report

Coverage: 2025-12-04 to 2026-12-04, 366 days, 526,568 Coinbase minutes, 6,513 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.27, 95th pct $19.28, mean signed $3.06.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9741 of 6513 windows; within $25 of the strike: 0.8833 of 1423.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6513, Brier 0.1904, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=252, avg mid 0.069, actual yes 0.04
    - mid 10-20c: n=637, avg mid 0.151, actual yes 0.141
    - mid 20-30c: n=774, avg mid 0.25, actual yes 0.252
    - mid 30-40c: n=802, avg mid 0.35, actual yes 0.329
    - mid 40-50c: n=796, avg mid 0.451, actual yes 0.425
    - mid 50-60c: n=842, avg mid 0.549, actual yes 0.538
    - mid 60-70c: n=803, avg mid 0.651, actual yes 0.625
    - mid 70-80c: n=766, avg mid 0.752, actual yes 0.749
    - mid 80-90c: n=584, avg mid 0.848, actual yes 0.817
    - mid 90-100c: n=257, avg mid 0.933, actual yes 0.961
- 5m_left: n=6513, Brier 0.1288, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1370, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=635, avg mid 0.148, actual yes 0.169
    - mid 20-30c: n=519, avg mid 0.248, actual yes 0.222
    - mid 30-40c: n=419, avg mid 0.349, actual yes 0.332
    - mid 40-50c: n=413, avg mid 0.45, actual yes 0.465
    - mid 50-60c: n=390, avg mid 0.55, actual yes 0.533
    - mid 60-70c: n=400, avg mid 0.65, actual yes 0.59
    - mid 70-80c: n=459, avg mid 0.75, actual yes 0.739
    - mid 80-90c: n=600, avg mid 0.853, actual yes 0.83
    - mid 90-100c: n=1308, avg mid 0.96, actual yes 0.962
- 2m_left: n=5978, Brier 0.0762, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2131, avg mid 0.022, actual yes 0.025
    - mid 10-20c: n=339, avg mid 0.147, actual yes 0.145
    - mid 20-30c: n=247, avg mid 0.248, actual yes 0.304
    - mid 30-40c: n=188, avg mid 0.349, actual yes 0.324
    - mid 40-50c: n=208, avg mid 0.45, actual yes 0.442
    - mid 50-60c: n=186, avg mid 0.549, actual yes 0.473
    - mid 60-70c: n=210, avg mid 0.653, actual yes 0.676
    - mid 70-80c: n=216, avg mid 0.747, actual yes 0.722
    - mid 80-90c: n=309, avg mid 0.854, actual yes 0.832
    - mid 90-100c: n=1944, avg mid 0.978, actual yes 0.98
