# BTC lab data report

Coverage: 2025-12-04 to 2026-12-26, 388 days, 558,179 Coinbase minutes, 8,596 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.05, 95th pct $19.21, mean signed $2.12.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8596 windows; within $25 of the strike: 0.8889 of 1809.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8596, Brier 0.1899, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=321, avg mid 0.069, actual yes 0.044
    - mid 10-20c: n=805, avg mid 0.152, actual yes 0.147
    - mid 20-30c: n=997, avg mid 0.251, actual yes 0.245
    - mid 30-40c: n=1107, avg mid 0.35, actual yes 0.322
    - mid 40-50c: n=1087, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1116, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1096, avg mid 0.651, actual yes 0.641
    - mid 70-80c: n=991, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=741, avg mid 0.848, actual yes 0.826
    - mid 90-100c: n=335, avg mid 0.933, actual yes 0.961
- 5m_left: n=8596, Brier 0.1286, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1781, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=846, avg mid 0.147, actual yes 0.169
    - mid 20-30c: n=692, avg mid 0.249, actual yes 0.225
    - mid 30-40c: n=555, avg mid 0.35, actual yes 0.346
    - mid 40-50c: n=522, avg mid 0.449, actual yes 0.46
    - mid 50-60c: n=516, avg mid 0.552, actual yes 0.545
    - mid 60-70c: n=542, avg mid 0.65, actual yes 0.589
    - mid 70-80c: n=626, avg mid 0.751, actual yes 0.748
    - mid 80-90c: n=801, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1715, avg mid 0.96, actual yes 0.964
- 2m_left: n=7914, Brier 0.0753, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2792, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=446, avg mid 0.146, actual yes 0.164
    - mid 20-30c: n=325, avg mid 0.249, actual yes 0.28
    - mid 30-40c: n=259, avg mid 0.347, actual yes 0.313
    - mid 40-50c: n=279, avg mid 0.449, actual yes 0.434
    - mid 50-60c: n=237, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=271, avg mid 0.651, actual yes 0.668
    - mid 70-80c: n=295, avg mid 0.749, actual yes 0.732
    - mid 80-90c: n=427, avg mid 0.854, actual yes 0.841
    - mid 90-100c: n=2583, avg mid 0.978, actual yes 0.983
