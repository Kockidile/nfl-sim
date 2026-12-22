# BTC lab data report

Coverage: 2025-12-04 to 2026-12-22, 384 days, 552,538 Coinbase minutes, 8,228 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.12, 95th pct $19.34, mean signed $2.18.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8228 windows; within $25 of the strike: 0.8893 of 1734.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8228, Brier 0.1898, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=309, avg mid 0.069, actual yes 0.045
    - mid 10-20c: n=771, avg mid 0.152, actual yes 0.143
    - mid 20-30c: n=960, avg mid 0.25, actual yes 0.241
    - mid 30-40c: n=1058, avg mid 0.35, actual yes 0.324
    - mid 40-50c: n=1044, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1079, avg mid 0.55, actual yes 0.545
    - mid 60-70c: n=1033, avg mid 0.651, actual yes 0.632
    - mid 70-80c: n=944, avg mid 0.751, actual yes 0.755
    - mid 80-90c: n=711, avg mid 0.848, actual yes 0.828
    - mid 90-100c: n=319, avg mid 0.933, actual yes 0.959
- 5m_left: n=8228, Brier 0.1288, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1704, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=815, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=666, avg mid 0.248, actual yes 0.221
    - mid 30-40c: n=535, avg mid 0.35, actual yes 0.344
    - mid 40-50c: n=497, avg mid 0.449, actual yes 0.465
    - mid 50-60c: n=496, avg mid 0.551, actual yes 0.54
    - mid 60-70c: n=523, avg mid 0.65, actual yes 0.591
    - mid 70-80c: n=606, avg mid 0.752, actual yes 0.746
    - mid 80-90c: n=754, avg mid 0.853, actual yes 0.834
    - mid 90-100c: n=1632, avg mid 0.96, actual yes 0.963
- 2m_left: n=7576, Brier 0.0756, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2690, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=429, avg mid 0.146, actual yes 0.161
    - mid 20-30c: n=311, avg mid 0.249, actual yes 0.286
    - mid 30-40c: n=242, avg mid 0.347, actual yes 0.318
    - mid 40-50c: n=268, avg mid 0.449, actual yes 0.433
    - mid 50-60c: n=230, avg mid 0.549, actual yes 0.483
    - mid 60-70c: n=260, avg mid 0.651, actual yes 0.673
    - mid 70-80c: n=283, avg mid 0.749, actual yes 0.728
    - mid 80-90c: n=401, avg mid 0.854, actual yes 0.835
    - mid 90-100c: n=2462, avg mid 0.978, actual yes 0.982
