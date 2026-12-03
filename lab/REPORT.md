# BTC lab data report

Coverage: 2025-12-04 to 2026-12-03, 365 days, 524,850 Coinbase minutes, 6,403 settled Kalshi markets.
Incomplete full days: 305.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.22, 95th pct $18.71, mean signed $3.07.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9734 of 6403 windows; within $25 of the strike: 0.8823 of 1419.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6403, Brier 0.1907, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=248, avg mid 0.07, actual yes 0.04
    - mid 10-20c: n=627, avg mid 0.151, actual yes 0.14
    - mid 20-30c: n=758, avg mid 0.251, actual yes 0.255
    - mid 30-40c: n=781, avg mid 0.35, actual yes 0.33
    - mid 40-50c: n=778, avg mid 0.451, actual yes 0.429
    - mid 50-60c: n=830, avg mid 0.549, actual yes 0.537
    - mid 60-70c: n=793, avg mid 0.651, actual yes 0.627
    - mid 70-80c: n=760, avg mid 0.752, actual yes 0.749
    - mid 80-90c: n=577, avg mid 0.848, actual yes 0.815
    - mid 90-100c: n=251, avg mid 0.933, actual yes 0.964
- 5m_left: n=6403, Brier 0.1289, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1341, avg mid 0.042, actual yes 0.043
    - mid 10-20c: n=619, avg mid 0.148, actual yes 0.17
    - mid 20-30c: n=509, avg mid 0.248, actual yes 0.224
    - mid 30-40c: n=414, avg mid 0.349, actual yes 0.329
    - mid 40-50c: n=403, avg mid 0.449, actual yes 0.467
    - mid 50-60c: n=387, avg mid 0.55, actual yes 0.532
    - mid 60-70c: n=396, avg mid 0.65, actual yes 0.588
    - mid 70-80c: n=452, avg mid 0.75, actual yes 0.743
    - mid 80-90c: n=590, avg mid 0.853, actual yes 0.829
    - mid 90-100c: n=1292, avg mid 0.959, actual yes 0.962
- 2m_left: n=5870, Brier 0.0766, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2077, avg mid 0.022, actual yes 0.026
    - mid 10-20c: n=335, avg mid 0.146, actual yes 0.146
    - mid 20-30c: n=246, avg mid 0.248, actual yes 0.301
    - mid 30-40c: n=186, avg mid 0.349, actual yes 0.328
    - mid 40-50c: n=206, avg mid 0.45, actual yes 0.447
    - mid 50-60c: n=183, avg mid 0.549, actual yes 0.475
    - mid 60-70c: n=208, avg mid 0.653, actual yes 0.673
    - mid 70-80c: n=213, avg mid 0.747, actual yes 0.723
    - mid 80-90c: n=304, avg mid 0.855, actual yes 0.836
    - mid 90-100c: n=1912, avg mid 0.978, actual yes 0.98
