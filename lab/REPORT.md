# BTC lab data report

Coverage: 2025-12-04 to 2026-12-22, 384 days, 552,850 Coinbase minutes, 8,249 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.11, 95th pct $19.34, mean signed $2.18.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8249 windows; within $25 of the strike: 0.8896 of 1739.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8249, Brier 0.19, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=309, avg mid 0.069, actual yes 0.045
    - mid 10-20c: n=773, avg mid 0.152, actual yes 0.144
    - mid 20-30c: n=963, avg mid 0.25, actual yes 0.241
    - mid 30-40c: n=1058, avg mid 0.35, actual yes 0.324
    - mid 40-50c: n=1050, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1080, avg mid 0.549, actual yes 0.544
    - mid 60-70c: n=1037, avg mid 0.651, actual yes 0.634
    - mid 70-80c: n=947, avg mid 0.751, actual yes 0.755
    - mid 80-90c: n=713, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=319, avg mid 0.933, actual yes 0.959
- 5m_left: n=8249, Brier 0.1288, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1708, avg mid 0.041, actual yes 0.042
    - mid 10-20c: n=815, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=666, avg mid 0.248, actual yes 0.221
    - mid 30-40c: n=539, avg mid 0.35, actual yes 0.343
    - mid 40-50c: n=497, avg mid 0.449, actual yes 0.465
    - mid 50-60c: n=496, avg mid 0.551, actual yes 0.54
    - mid 60-70c: n=523, avg mid 0.65, actual yes 0.591
    - mid 70-80c: n=609, avg mid 0.751, actual yes 0.745
    - mid 80-90c: n=757, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1639, avg mid 0.96, actual yes 0.963
- 2m_left: n=7594, Brier 0.0755, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2692, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=430, avg mid 0.146, actual yes 0.16
    - mid 20-30c: n=312, avg mid 0.249, actual yes 0.285
    - mid 30-40c: n=242, avg mid 0.347, actual yes 0.318
    - mid 40-50c: n=269, avg mid 0.449, actual yes 0.431
    - mid 50-60c: n=231, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=260, avg mid 0.651, actual yes 0.673
    - mid 70-80c: n=283, avg mid 0.749, actual yes 0.728
    - mid 80-90c: n=404, avg mid 0.854, actual yes 0.837
    - mid 90-100c: n=2471, avg mid 0.978, actual yes 0.982
