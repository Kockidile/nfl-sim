# BTC lab data report

Coverage: 2025-12-04 to 2026-12-25, 387 days, 556,731 Coinbase minutes, 8,500 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.08, 95th pct $19.29, mean signed $2.15.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9761 of 8500 windows; within $25 of the strike: 0.8895 of 1782.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8500, Brier 0.1899, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=320, avg mid 0.069, actual yes 0.044
    - mid 10-20c: n=799, avg mid 0.152, actual yes 0.145
    - mid 20-30c: n=989, avg mid 0.251, actual yes 0.246
    - mid 30-40c: n=1091, avg mid 0.35, actual yes 0.323
    - mid 40-50c: n=1076, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1105, avg mid 0.55, actual yes 0.548
    - mid 60-70c: n=1077, avg mid 0.651, actual yes 0.643
    - mid 70-80c: n=979, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=733, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=331, avg mid 0.933, actual yes 0.961
- 5m_left: n=8500, Brier 0.1285, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1764, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=838, avg mid 0.147, actual yes 0.168
    - mid 20-30c: n=684, avg mid 0.249, actual yes 0.225
    - mid 30-40c: n=554, avg mid 0.35, actual yes 0.347
    - mid 40-50c: n=514, avg mid 0.449, actual yes 0.465
    - mid 50-60c: n=508, avg mid 0.552, actual yes 0.545
    - mid 60-70c: n=535, avg mid 0.65, actual yes 0.589
    - mid 70-80c: n=617, avg mid 0.752, actual yes 0.747
    - mid 80-90c: n=790, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1696, avg mid 0.96, actual yes 0.963
- 2m_left: n=7821, Brier 0.0749, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2763, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=443, avg mid 0.147, actual yes 0.163
    - mid 20-30c: n=321, avg mid 0.249, actual yes 0.28
    - mid 30-40c: n=253, avg mid 0.348, actual yes 0.312
    - mid 40-50c: n=273, avg mid 0.449, actual yes 0.436
    - mid 50-60c: n=234, avg mid 0.549, actual yes 0.483
    - mid 60-70c: n=267, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=291, avg mid 0.749, actual yes 0.729
    - mid 80-90c: n=422, avg mid 0.854, actual yes 0.841
    - mid 90-100c: n=2554, avg mid 0.978, actual yes 0.983
