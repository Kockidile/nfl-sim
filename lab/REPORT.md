# BTC lab data report

Coverage: 2025-12-04 to 2026-12-22, 384 days, 551,617 Coinbase minutes, 8,167 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.13, 95th pct $19.34, mean signed $2.19.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8167 windows; within $25 of the strike: 0.8893 of 1725.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8167, Brier 0.1902, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=307, avg mid 0.069, actual yes 0.046
    - mid 10-20c: n=765, avg mid 0.152, actual yes 0.142
    - mid 20-30c: n=957, avg mid 0.25, actual yes 0.241
    - mid 30-40c: n=1049, avg mid 0.35, actual yes 0.325
    - mid 40-50c: n=1034, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1070, avg mid 0.55, actual yes 0.543
    - mid 60-70c: n=1028, avg mid 0.651, actual yes 0.63
    - mid 70-80c: n=936, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=705, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=316, avg mid 0.933, actual yes 0.959
- 5m_left: n=8167, Brier 0.129, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1690, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=811, avg mid 0.147, actual yes 0.165
    - mid 20-30c: n=661, avg mid 0.248, actual yes 0.219
    - mid 30-40c: n=529, avg mid 0.35, actual yes 0.342
    - mid 40-50c: n=496, avg mid 0.449, actual yes 0.466
    - mid 50-60c: n=493, avg mid 0.551, actual yes 0.54
    - mid 60-70c: n=518, avg mid 0.65, actual yes 0.591
    - mid 70-80c: n=603, avg mid 0.752, actual yes 0.745
    - mid 80-90c: n=747, avg mid 0.853, actual yes 0.833
    - mid 90-100c: n=1619, avg mid 0.96, actual yes 0.962
- 2m_left: n=7522, Brier 0.0757, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2674, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=427, avg mid 0.146, actual yes 0.159
    - mid 20-30c: n=309, avg mid 0.249, actual yes 0.285
    - mid 30-40c: n=238, avg mid 0.347, actual yes 0.319
    - mid 40-50c: n=268, avg mid 0.449, actual yes 0.433
    - mid 50-60c: n=229, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=258, avg mid 0.651, actual yes 0.671
    - mid 70-80c: n=281, avg mid 0.748, actual yes 0.726
    - mid 80-90c: n=395, avg mid 0.854, actual yes 0.833
    - mid 90-100c: n=2443, avg mid 0.978, actual yes 0.982
