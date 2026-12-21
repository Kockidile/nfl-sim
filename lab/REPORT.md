# BTC lab data report

Coverage: 2025-12-04 to 2026-12-21, 383 days, 551,230 Coinbase minutes, 8,141 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.14, 95th pct $19.37, mean signed $2.2.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9758 of 8141 windows; within $25 of the strike: 0.8887 of 1716.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8141, Brier 0.1902, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=306, avg mid 0.069, actual yes 0.046
    - mid 10-20c: n=762, avg mid 0.152, actual yes 0.143
    - mid 20-30c: n=956, avg mid 0.25, actual yes 0.242
    - mid 30-40c: n=1048, avg mid 0.35, actual yes 0.325
    - mid 40-50c: n=1031, avg mid 0.451, actual yes 0.432
    - mid 50-60c: n=1064, avg mid 0.55, actual yes 0.543
    - mid 60-70c: n=1023, avg mid 0.651, actual yes 0.631
    - mid 70-80c: n=932, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=704, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=315, avg mid 0.933, actual yes 0.959
- 5m_left: n=8141, Brier 0.129, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1688, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=808, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=658, avg mid 0.248, actual yes 0.22
    - mid 30-40c: n=528, avg mid 0.35, actual yes 0.341
    - mid 40-50c: n=492, avg mid 0.449, actual yes 0.47
    - mid 50-60c: n=493, avg mid 0.551, actual yes 0.54
    - mid 60-70c: n=515, avg mid 0.65, actual yes 0.59
    - mid 70-80c: n=600, avg mid 0.752, actual yes 0.745
    - mid 80-90c: n=745, avg mid 0.853, actual yes 0.832
    - mid 90-100c: n=1614, avg mid 0.96, actual yes 0.962
- 2m_left: n=7496, Brier 0.0756, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2667, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=426, avg mid 0.146, actual yes 0.16
    - mid 20-30c: n=309, avg mid 0.249, actual yes 0.285
    - mid 30-40c: n=237, avg mid 0.347, actual yes 0.321
    - mid 40-50c: n=266, avg mid 0.449, actual yes 0.432
    - mid 50-60c: n=228, avg mid 0.549, actual yes 0.482
    - mid 60-70c: n=256, avg mid 0.651, actual yes 0.672
    - mid 70-80c: n=278, avg mid 0.748, actual yes 0.734
    - mid 80-90c: n=395, avg mid 0.854, actual yes 0.833
    - mid 90-100c: n=2434, avg mid 0.978, actual yes 0.982
