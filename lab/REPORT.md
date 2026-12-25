# BTC lab data report

Coverage: 2025-12-04 to 2026-12-25, 387 days, 557,076 Coinbase minutes, 8,523 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.08, 95th pct $19.27, mean signed $2.14.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9758 of 8523 windows; within $25 of the strike: 0.8882 of 1789.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8523, Brier 0.1898, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=320, avg mid 0.069, actual yes 0.044
    - mid 10-20c: n=800, avg mid 0.152, actual yes 0.145
    - mid 20-30c: n=992, avg mid 0.251, actual yes 0.245
    - mid 30-40c: n=1095, avg mid 0.35, actual yes 0.322
    - mid 40-50c: n=1078, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1109, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1080, avg mid 0.651, actual yes 0.643
    - mid 70-80c: n=982, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=734, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=333, avg mid 0.933, actual yes 0.961
- 5m_left: n=8523, Brier 0.1287, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1767, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=840, avg mid 0.147, actual yes 0.169
    - mid 20-30c: n=685, avg mid 0.249, actual yes 0.225
    - mid 30-40c: n=554, avg mid 0.35, actual yes 0.347
    - mid 40-50c: n=518, avg mid 0.449, actual yes 0.461
    - mid 50-60c: n=512, avg mid 0.552, actual yes 0.545
    - mid 60-70c: n=536, avg mid 0.65, actual yes 0.59
    - mid 70-80c: n=619, avg mid 0.752, actual yes 0.746
    - mid 80-90c: n=792, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1700, avg mid 0.96, actual yes 0.964
- 2m_left: n=7844, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2772, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=445, avg mid 0.147, actual yes 0.164
    - mid 20-30c: n=321, avg mid 0.249, actual yes 0.28
    - mid 30-40c: n=254, avg mid 0.347, actual yes 0.311
    - mid 40-50c: n=274, avg mid 0.449, actual yes 0.438
    - mid 50-60c: n=234, avg mid 0.549, actual yes 0.483
    - mid 60-70c: n=271, avg mid 0.651, actual yes 0.668
    - mid 70-80c: n=291, avg mid 0.749, actual yes 0.729
    - mid 80-90c: n=422, avg mid 0.854, actual yes 0.841
    - mid 90-100c: n=2560, avg mid 0.978, actual yes 0.982
