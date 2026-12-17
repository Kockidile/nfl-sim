# BTC lab data report

Coverage: 2025-12-04 to 2026-12-17, 379 days, 545,508 Coinbase minutes, 7,760 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.2, 95th pct $19.49, mean signed $2.54.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 7760 windows; within $25 of the strike: 0.8876 of 1628.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7760, Brier 0.1902, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=294, avg mid 0.069, actual yes 0.048
    - mid 10-20c: n=731, avg mid 0.152, actual yes 0.141
    - mid 20-30c: n=925, avg mid 0.25, actual yes 0.245
    - mid 30-40c: n=985, avg mid 0.349, actual yes 0.329
    - mid 40-50c: n=976, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1004, avg mid 0.549, actual yes 0.543
    - mid 60-70c: n=977, avg mid 0.651, actual yes 0.634
    - mid 70-80c: n=897, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=672, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=299, avg mid 0.933, actual yes 0.963
- 5m_left: n=7760, Brier 0.1286, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1614, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=772, avg mid 0.147, actual yes 0.168
    - mid 20-30c: n=619, avg mid 0.248, actual yes 0.221
    - mid 30-40c: n=501, avg mid 0.35, actual yes 0.339
    - mid 40-50c: n=471, avg mid 0.45, actual yes 0.471
    - mid 50-60c: n=467, avg mid 0.551, actual yes 0.529
    - mid 60-70c: n=488, avg mid 0.65, actual yes 0.598
    - mid 70-80c: n=566, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=717, avg mid 0.854, actual yes 0.831
    - mid 90-100c: n=1545, avg mid 0.96, actual yes 0.962
- 2m_left: n=7134, Brier 0.0751, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2539, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=402, avg mid 0.146, actual yes 0.154
    - mid 20-30c: n=290, avg mid 0.248, actual yes 0.283
    - mid 30-40c: n=225, avg mid 0.348, actual yes 0.333
    - mid 40-50c: n=246, avg mid 0.449, actual yes 0.427
    - mid 50-60c: n=222, avg mid 0.549, actual yes 0.473
    - mid 60-70c: n=248, avg mid 0.651, actual yes 0.681
    - mid 70-80c: n=261, avg mid 0.749, actual yes 0.732
    - mid 80-90c: n=371, avg mid 0.854, actual yes 0.838
    - mid 90-100c: n=2330, avg mid 0.978, actual yes 0.982
