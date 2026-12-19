# BTC lab data report

Coverage: 2025-12-04 to 2026-12-19, 381 days, 548,318 Coinbase minutes, 7,947 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.17, 95th pct $19.55, mean signed $2.3.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9757 of 7947 windows; within $25 of the strike: 0.8877 of 1665.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7947, Brier 0.1904, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=298, avg mid 0.069, actual yes 0.047
    - mid 10-20c: n=747, avg mid 0.152, actual yes 0.145
    - mid 20-30c: n=944, avg mid 0.25, actual yes 0.243
    - mid 30-40c: n=1015, avg mid 0.35, actual yes 0.328
    - mid 40-50c: n=997, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1034, avg mid 0.549, actual yes 0.54
    - mid 60-70c: n=1001, avg mid 0.651, actual yes 0.631
    - mid 70-80c: n=917, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=683, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=311, avg mid 0.933, actual yes 0.961
- 5m_left: n=7947, Brier 0.1287, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1654, avg mid 0.041, actual yes 0.042
    - mid 10-20c: n=788, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=638, avg mid 0.248, actual yes 0.219
    - mid 30-40c: n=515, avg mid 0.35, actual yes 0.344
    - mid 40-50c: n=480, avg mid 0.45, actual yes 0.469
    - mid 50-60c: n=482, avg mid 0.551, actual yes 0.533
    - mid 60-70c: n=499, avg mid 0.65, actual yes 0.593
    - mid 70-80c: n=579, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=731, avg mid 0.854, actual yes 0.832
    - mid 90-100c: n=1581, avg mid 0.96, actual yes 0.962
- 2m_left: n=7308, Brier 0.0756, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2603, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=412, avg mid 0.146, actual yes 0.153
    - mid 20-30c: n=300, avg mid 0.249, actual yes 0.29
    - mid 30-40c: n=231, avg mid 0.347, actual yes 0.329
    - mid 40-50c: n=258, avg mid 0.449, actual yes 0.438
    - mid 50-60c: n=223, avg mid 0.549, actual yes 0.475
    - mid 60-70c: n=251, avg mid 0.651, actual yes 0.677
    - mid 70-80c: n=269, avg mid 0.748, actual yes 0.729
    - mid 80-90c: n=382, avg mid 0.854, actual yes 0.832
    - mid 90-100c: n=2379, avg mid 0.978, actual yes 0.982
