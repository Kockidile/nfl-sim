# BTC lab data report

Coverage: 2025-12-04 to 2026-12-06, 368 days, 528,722 Coinbase minutes, 6,657 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.3, 95th pct $19.86, mean signed $3.06.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9746 of 6657 windows; within $25 of the strike: 0.884 of 1431.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6657, Brier 0.1901, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=260, avg mid 0.069, actual yes 0.042
    - mid 10-20c: n=654, avg mid 0.152, actual yes 0.142
    - mid 20-30c: n=795, avg mid 0.25, actual yes 0.252
    - mid 30-40c: n=824, avg mid 0.35, actual yes 0.329
    - mid 40-50c: n=809, avg mid 0.451, actual yes 0.423
    - mid 50-60c: n=859, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=815, avg mid 0.651, actual yes 0.626
    - mid 70-80c: n=787, avg mid 0.752, actual yes 0.75
    - mid 80-90c: n=594, avg mid 0.848, actual yes 0.82
    - mid 90-100c: n=260, avg mid 0.933, actual yes 0.962
- 5m_left: n=6657, Brier 0.1281, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1418, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=648, avg mid 0.148, actual yes 0.171
    - mid 20-30c: n=537, avg mid 0.247, actual yes 0.223
    - mid 30-40c: n=423, avg mid 0.349, actual yes 0.336
    - mid 40-50c: n=416, avg mid 0.45, actual yes 0.464
    - mid 50-60c: n=396, avg mid 0.55, actual yes 0.533
    - mid 60-70c: n=404, avg mid 0.65, actual yes 0.592
    - mid 70-80c: n=466, avg mid 0.75, actual yes 0.742
    - mid 80-90c: n=609, avg mid 0.853, actual yes 0.833
    - mid 90-100c: n=1340, avg mid 0.96, actual yes 0.963
- 2m_left: n=6116, Brier 0.0754, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2198, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=342, avg mid 0.147, actual yes 0.143
    - mid 20-30c: n=248, avg mid 0.248, actual yes 0.306
    - mid 30-40c: n=192, avg mid 0.348, actual yes 0.333
    - mid 40-50c: n=209, avg mid 0.45, actual yes 0.44
    - mid 50-60c: n=189, avg mid 0.549, actual yes 0.481
    - mid 60-70c: n=212, avg mid 0.653, actual yes 0.675
    - mid 70-80c: n=217, avg mid 0.748, actual yes 0.724
    - mid 80-90c: n=315, avg mid 0.854, actual yes 0.832
    - mid 90-100c: n=1994, avg mid 0.978, actual yes 0.981
