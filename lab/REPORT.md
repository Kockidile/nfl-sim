# BTC lab data report

Coverage: 2025-12-04 to 2026-12-20, 382 days, 549,994 Coinbase minutes, 8,059 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.15, 95th pct $19.41, mean signed $2.22.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9758 of 8059 windows; within $25 of the strike: 0.8888 of 1699.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8059, Brier 0.1903, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=305, avg mid 0.069, actual yes 0.046
    - mid 10-20c: n=753, avg mid 0.152, actual yes 0.143
    - mid 20-30c: n=952, avg mid 0.25, actual yes 0.243
    - mid 30-40c: n=1030, avg mid 0.35, actual yes 0.327
    - mid 40-50c: n=1017, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1053, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=1017, avg mid 0.651, actual yes 0.632
    - mid 70-80c: n=925, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=695, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=312, avg mid 0.933, actual yes 0.962
- 5m_left: n=8059, Brier 0.1288, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1673, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=799, avg mid 0.147, actual yes 0.165
    - mid 20-30c: n=650, avg mid 0.248, actual yes 0.223
    - mid 30-40c: n=521, avg mid 0.35, actual yes 0.344
    - mid 40-50c: n=489, avg mid 0.449, actual yes 0.466
    - mid 50-60c: n=485, avg mid 0.551, actual yes 0.534
    - mid 60-70c: n=509, avg mid 0.65, actual yes 0.595
    - mid 70-80c: n=593, avg mid 0.752, actual yes 0.747
    - mid 80-90c: n=739, avg mid 0.853, actual yes 0.832
    - mid 90-100c: n=1601, avg mid 0.96, actual yes 0.963
- 2m_left: n=7419, Brier 0.0754, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2637, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=419, avg mid 0.146, actual yes 0.158
    - mid 20-30c: n=306, avg mid 0.249, actual yes 0.284
    - mid 30-40c: n=234, avg mid 0.347, actual yes 0.325
    - mid 40-50c: n=262, avg mid 0.449, actual yes 0.431
    - mid 50-60c: n=227, avg mid 0.549, actual yes 0.48
    - mid 60-70c: n=255, avg mid 0.651, actual yes 0.675
    - mid 70-80c: n=274, avg mid 0.748, actual yes 0.734
    - mid 80-90c: n=391, avg mid 0.854, actual yes 0.834
    - mid 90-100c: n=2414, avg mid 0.978, actual yes 0.982
