# BTC lab data report

Coverage: 2025-12-04 to 2026-12-22, 384 days, 552,071 Coinbase minutes, 8,197 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.13, 95th pct $19.37, mean signed $2.19.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8197 windows; within $25 of the strike: 0.8895 of 1728.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8197, Brier 0.19, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=308, avg mid 0.069, actual yes 0.045
    - mid 10-20c: n=769, avg mid 0.152, actual yes 0.142
    - mid 20-30c: n=959, avg mid 0.25, actual yes 0.241
    - mid 30-40c: n=1051, avg mid 0.35, actual yes 0.325
    - mid 40-50c: n=1041, avg mid 0.451, actual yes 0.432
    - mid 50-60c: n=1073, avg mid 0.55, actual yes 0.544
    - mid 60-70c: n=1029, avg mid 0.651, actual yes 0.631
    - mid 70-80c: n=940, avg mid 0.751, actual yes 0.754
    - mid 80-90c: n=710, avg mid 0.848, actual yes 0.828
    - mid 90-100c: n=317, avg mid 0.933, actual yes 0.959
- 5m_left: n=8197, Brier 0.1288, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1698, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=811, avg mid 0.147, actual yes 0.165
    - mid 20-30c: n=665, avg mid 0.248, actual yes 0.221
    - mid 30-40c: n=532, avg mid 0.35, actual yes 0.342
    - mid 40-50c: n=496, avg mid 0.449, actual yes 0.466
    - mid 50-60c: n=493, avg mid 0.551, actual yes 0.54
    - mid 60-70c: n=519, avg mid 0.65, actual yes 0.592
    - mid 70-80c: n=606, avg mid 0.752, actual yes 0.746
    - mid 80-90c: n=750, avg mid 0.853, actual yes 0.833
    - mid 90-100c: n=1627, avg mid 0.96, actual yes 0.963
- 2m_left: n=7547, Brier 0.0756, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2683, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=427, avg mid 0.146, actual yes 0.159
    - mid 20-30c: n=311, avg mid 0.249, actual yes 0.286
    - mid 30-40c: n=238, avg mid 0.347, actual yes 0.319
    - mid 40-50c: n=268, avg mid 0.449, actual yes 0.433
    - mid 50-60c: n=229, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=259, avg mid 0.651, actual yes 0.672
    - mid 70-80c: n=281, avg mid 0.748, actual yes 0.726
    - mid 80-90c: n=398, avg mid 0.854, actual yes 0.834
    - mid 90-100c: n=2453, avg mid 0.978, actual yes 0.982
