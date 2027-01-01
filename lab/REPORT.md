# BTC lab data report

Coverage: 2025-12-04 to 2027-01-01, 394 days, 566,092 Coinbase minutes, 9,116 settled Kalshi markets.
Incomplete full days: 310.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.95, 95th pct $18.97, mean signed $2.01.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 9116 windows; within $25 of the strike: 0.8892 of 1931.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=9116, Brier 0.1896, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=341, avg mid 0.068, actual yes 0.044
    - mid 10-20c: n=847, avg mid 0.152, actual yes 0.148
    - mid 20-30c: n=1072, avg mid 0.251, actual yes 0.243
    - mid 30-40c: n=1183, avg mid 0.35, actual yes 0.323
    - mid 40-50c: n=1156, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1170, avg mid 0.55, actual yes 0.546
    - mid 60-70c: n=1171, avg mid 0.651, actual yes 0.648
    - mid 70-80c: n=1030, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=784, avg mid 0.847, actual yes 0.827
    - mid 90-100c: n=362, avg mid 0.933, actual yes 0.959
- 5m_left: n=9116, Brier 0.1274, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1881, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=903, avg mid 0.147, actual yes 0.165
    - mid 20-30c: n=730, avg mid 0.249, actual yes 0.218
    - mid 30-40c: n=606, avg mid 0.35, actual yes 0.353
    - mid 40-50c: n=550, avg mid 0.449, actual yes 0.455
    - mid 50-60c: n=542, avg mid 0.551, actual yes 0.554
    - mid 60-70c: n=569, avg mid 0.65, actual yes 0.587
    - mid 70-80c: n=668, avg mid 0.751, actual yes 0.757
    - mid 80-90c: n=845, avg mid 0.853, actual yes 0.838
    - mid 90-100c: n=1822, avg mid 0.96, actual yes 0.964
- 2m_left: n=8395, Brier 0.0755, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2948, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=476, avg mid 0.146, actual yes 0.168
    - mid 20-30c: n=351, avg mid 0.248, actual yes 0.276
    - mid 30-40c: n=276, avg mid 0.348, actual yes 0.304
    - mid 40-50c: n=292, avg mid 0.449, actual yes 0.421
    - mid 50-60c: n=251, avg mid 0.549, actual yes 0.49
    - mid 60-70c: n=279, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=320, avg mid 0.748, actual yes 0.738
    - mid 80-90c: n=460, avg mid 0.854, actual yes 0.841
    - mid 90-100c: n=2742, avg mid 0.978, actual yes 0.982
