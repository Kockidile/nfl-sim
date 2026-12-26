# BTC lab data report

Coverage: 2025-12-04 to 2026-12-26, 388 days, 557,727 Coinbase minutes, 8,566 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.07, 95th pct $19.27, mean signed $2.13.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8566 windows; within $25 of the strike: 0.8889 of 1800.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8566, Brier 0.1899, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=321, avg mid 0.069, actual yes 0.044
    - mid 10-20c: n=802, avg mid 0.152, actual yes 0.147
    - mid 20-30c: n=994, avg mid 0.251, actual yes 0.244
    - mid 30-40c: n=1102, avg mid 0.35, actual yes 0.323
    - mid 40-50c: n=1086, avg mid 0.452, actual yes 0.429
    - mid 50-60c: n=1113, avg mid 0.55, actual yes 0.548
    - mid 60-70c: n=1087, avg mid 0.651, actual yes 0.641
    - mid 70-80c: n=987, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=740, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=334, avg mid 0.933, actual yes 0.961
- 5m_left: n=8566, Brier 0.1286, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1775, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=844, avg mid 0.147, actual yes 0.168
    - mid 20-30c: n=690, avg mid 0.249, actual yes 0.226
    - mid 30-40c: n=555, avg mid 0.35, actual yes 0.346
    - mid 40-50c: n=519, avg mid 0.449, actual yes 0.461
    - mid 50-60c: n=515, avg mid 0.552, actual yes 0.546
    - mid 60-70c: n=539, avg mid 0.65, actual yes 0.59
    - mid 70-80c: n=624, avg mid 0.751, actual yes 0.747
    - mid 80-90c: n=797, avg mid 0.853, actual yes 0.836
    - mid 90-100c: n=1708, avg mid 0.96, actual yes 0.964
- 2m_left: n=7885, Brier 0.0753, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2784, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=446, avg mid 0.146, actual yes 0.164
    - mid 20-30c: n=322, avg mid 0.249, actual yes 0.283
    - mid 30-40c: n=258, avg mid 0.347, actual yes 0.31
    - mid 40-50c: n=275, avg mid 0.449, actual yes 0.44
    - mid 50-60c: n=236, avg mid 0.549, actual yes 0.483
    - mid 60-70c: n=271, avg mid 0.651, actual yes 0.668
    - mid 70-80c: n=293, avg mid 0.749, actual yes 0.73
    - mid 80-90c: n=425, avg mid 0.854, actual yes 0.84
    - mid 90-100c: n=2575, avg mid 0.978, actual yes 0.983
