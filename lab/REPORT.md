# BTC lab data report

Coverage: 2025-12-04 to 2026-12-11, 373 days, 535,702 Coinbase minutes, 7,114 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.26, 95th pct $19.8, mean signed $2.88.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9751 of 7114 windows; within $25 of the strike: 0.884 of 1500.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7114, Brier 0.1912, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=272, avg mid 0.07, actual yes 0.051
    - mid 10-20c: n=678, avg mid 0.152, actual yes 0.142
    - mid 20-30c: n=850, avg mid 0.25, actual yes 0.252
    - mid 30-40c: n=898, avg mid 0.349, actual yes 0.333
    - mid 40-50c: n=876, avg mid 0.451, actual yes 0.424
    - mid 50-60c: n=926, avg mid 0.549, actual yes 0.542
    - mid 60-70c: n=880, avg mid 0.651, actual yes 0.624
    - mid 70-80c: n=829, avg mid 0.751, actual yes 0.748
    - mid 80-90c: n=629, avg mid 0.848, actual yes 0.824
    - mid 90-100c: n=276, avg mid 0.933, actual yes 0.96
- 5m_left: n=7114, Brier 0.1298, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1492, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=705, avg mid 0.147, actual yes 0.176
    - mid 20-30c: n=574, avg mid 0.248, actual yes 0.225
    - mid 30-40c: n=447, avg mid 0.349, actual yes 0.333
    - mid 40-50c: n=449, avg mid 0.45, actual yes 0.472
    - mid 50-60c: n=425, avg mid 0.551, actual yes 0.534
    - mid 60-70c: n=440, avg mid 0.65, actual yes 0.595
    - mid 70-80c: n=511, avg mid 0.751, actual yes 0.742
    - mid 80-90c: n=652, avg mid 0.853, actual yes 0.827
    - mid 90-100c: n=1419, avg mid 0.96, actual yes 0.961
- 2m_left: n=6540, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2347, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=364, avg mid 0.146, actual yes 0.151
    - mid 20-30c: n=264, avg mid 0.248, actual yes 0.295
    - mid 30-40c: n=206, avg mid 0.348, actual yes 0.325
    - mid 40-50c: n=227, avg mid 0.45, actual yes 0.436
    - mid 50-60c: n=201, avg mid 0.55, actual yes 0.483
    - mid 60-70c: n=225, avg mid 0.652, actual yes 0.676
    - mid 70-80c: n=238, avg mid 0.748, actual yes 0.731
    - mid 80-90c: n=337, avg mid 0.854, actual yes 0.84
    - mid 90-100c: n=2131, avg mid 0.978, actual yes 0.981
