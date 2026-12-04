# BTC lab data report

Coverage: 2026-10-05 to 2026-12-04, 61 days, 86,841 Coinbase minutes, 5,718 settled Kalshi markets.
Incomplete full days: 9.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.37, 95th pct $19.68, mean signed $3.19.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9738 of 5717 windows; within $25 of the strike: 0.8798 of 1223.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=5718, Brier 0.1921, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=229, avg mid 0.069, actual yes 0.039
    - mid 10-20c: n=562, avg mid 0.151, actual yes 0.141
    - mid 20-30c: n=689, avg mid 0.25, actual yes 0.254
    - mid 30-40c: n=711, avg mid 0.35, actual yes 0.333
    - mid 40-50c: n=694, avg mid 0.451, actual yes 0.432
    - mid 50-60c: n=747, avg mid 0.549, actual yes 0.53
    - mid 60-70c: n=704, avg mid 0.65, actual yes 0.629
    - mid 70-80c: n=666, avg mid 0.752, actual yes 0.742
    - mid 80-90c: n=497, avg mid 0.849, actual yes 0.805
    - mid 90-100c: n=219, avg mid 0.933, actual yes 0.963
- 5m_left: n=5718, Brier 0.1293, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1209, avg mid 0.042, actual yes 0.041
    - mid 10-20c: n=576, avg mid 0.148, actual yes 0.174
    - mid 20-30c: n=456, avg mid 0.247, actual yes 0.228
    - mid 30-40c: n=373, avg mid 0.349, actual yes 0.335
    - mid 40-50c: n=366, avg mid 0.449, actual yes 0.462
    - mid 50-60c: n=344, avg mid 0.55, actual yes 0.529
    - mid 60-70c: n=356, avg mid 0.65, actual yes 0.584
    - mid 70-80c: n=391, avg mid 0.75, actual yes 0.749
    - mid 80-90c: n=521, avg mid 0.853, actual yes 0.823
    - mid 90-100c: n=1126, avg mid 0.96, actual yes 0.964
- 2m_left: n=5229, Brier 0.0764, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=1883, avg mid 0.022, actual yes 0.025
    - mid 10-20c: n=302, avg mid 0.146, actual yes 0.142
    - mid 20-30c: n=216, avg mid 0.247, actual yes 0.301
    - mid 30-40c: n=167, avg mid 0.348, actual yes 0.317
    - mid 40-50c: n=186, avg mid 0.45, actual yes 0.468
    - mid 50-60c: n=173, avg mid 0.55, actual yes 0.462
    - mid 60-70c: n=187, avg mid 0.652, actual yes 0.69
    - mid 70-80c: n=185, avg mid 0.747, actual yes 0.724
    - mid 80-90c: n=268, avg mid 0.854, actual yes 0.847
    - mid 90-100c: n=1662, avg mid 0.978, actual yes 0.98
