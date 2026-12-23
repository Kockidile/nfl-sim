# BTC lab data report

Coverage: 2025-12-04 to 2026-12-23, 385 days, 553,116 Coinbase minutes, 8,267 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.11, 95th pct $19.34, mean signed $2.16.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8267 windows; within $25 of the strike: 0.8897 of 1741.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8267, Brier 0.1899, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=311, avg mid 0.069, actual yes 0.045
    - mid 10-20c: n=775, avg mid 0.152, actual yes 0.143
    - mid 20-30c: n=967, avg mid 0.25, actual yes 0.241
    - mid 30-40c: n=1060, avg mid 0.35, actual yes 0.324
    - mid 40-50c: n=1052, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1081, avg mid 0.55, actual yes 0.545
    - mid 60-70c: n=1039, avg mid 0.651, actual yes 0.632
    - mid 70-80c: n=948, avg mid 0.751, actual yes 0.755
    - mid 80-90c: n=713, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=321, avg mid 0.933, actual yes 0.96
- 5m_left: n=8267, Brier 0.1287, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1717, avg mid 0.041, actual yes 0.042
    - mid 10-20c: n=818, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=667, avg mid 0.248, actual yes 0.22
    - mid 30-40c: n=539, avg mid 0.35, actual yes 0.343
    - mid 40-50c: n=497, avg mid 0.449, actual yes 0.465
    - mid 50-60c: n=496, avg mid 0.551, actual yes 0.54
    - mid 60-70c: n=523, avg mid 0.65, actual yes 0.591
    - mid 70-80c: n=609, avg mid 0.751, actual yes 0.745
    - mid 80-90c: n=758, avg mid 0.853, actual yes 0.834
    - mid 90-100c: n=1643, avg mid 0.96, actual yes 0.963
- 2m_left: n=7608, Brier 0.0755, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2702, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=431, avg mid 0.146, actual yes 0.16
    - mid 20-30c: n=313, avg mid 0.249, actual yes 0.284
    - mid 30-40c: n=242, avg mid 0.347, actual yes 0.318
    - mid 40-50c: n=269, avg mid 0.449, actual yes 0.431
    - mid 50-60c: n=231, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=261, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=283, avg mid 0.749, actual yes 0.728
    - mid 80-90c: n=404, avg mid 0.854, actual yes 0.837
    - mid 90-100c: n=2472, avg mid 0.978, actual yes 0.982
