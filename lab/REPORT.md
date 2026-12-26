# BTC lab data report

Coverage: 2025-12-04 to 2026-12-26, 388 days, 557,361 Coinbase minutes, 8,542 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.08, 95th pct $19.27, mean signed $2.13.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8542 windows; within $25 of the strike: 0.8885 of 1794.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8542, Brier 0.1899, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=320, avg mid 0.069, actual yes 0.044
    - mid 10-20c: n=802, avg mid 0.152, actual yes 0.147
    - mid 20-30c: n=993, avg mid 0.251, actual yes 0.245
    - mid 30-40c: n=1099, avg mid 0.35, actual yes 0.322
    - mid 40-50c: n=1080, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1109, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1085, avg mid 0.651, actual yes 0.642
    - mid 70-80c: n=985, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=735, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=334, avg mid 0.933, actual yes 0.961
- 5m_left: n=8542, Brier 0.1286, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1770, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=842, avg mid 0.147, actual yes 0.169
    - mid 20-30c: n=686, avg mid 0.249, actual yes 0.224
    - mid 30-40c: n=554, avg mid 0.35, actual yes 0.347
    - mid 40-50c: n=519, avg mid 0.449, actual yes 0.461
    - mid 50-60c: n=514, avg mid 0.552, actual yes 0.547
    - mid 60-70c: n=538, avg mid 0.65, actual yes 0.589
    - mid 70-80c: n=621, avg mid 0.751, actual yes 0.747
    - mid 80-90c: n=793, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1705, avg mid 0.96, actual yes 0.964
- 2m_left: n=7863, Brier 0.0753, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2777, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=445, avg mid 0.147, actual yes 0.164
    - mid 20-30c: n=321, avg mid 0.249, actual yes 0.28
    - mid 30-40c: n=256, avg mid 0.347, actual yes 0.309
    - mid 40-50c: n=275, avg mid 0.449, actual yes 0.44
    - mid 50-60c: n=235, avg mid 0.549, actual yes 0.481
    - mid 60-70c: n=271, avg mid 0.651, actual yes 0.668
    - mid 70-80c: n=293, avg mid 0.749, actual yes 0.73
    - mid 80-90c: n=422, avg mid 0.854, actual yes 0.841
    - mid 90-100c: n=2568, avg mid 0.978, actual yes 0.982
