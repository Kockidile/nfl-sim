# BTC lab data report

Coverage: 2026-10-05 to 2026-12-03, 60 days, 85,639 Coinbase minutes, 5,638 settled Kalshi markets.
Incomplete full days: 8.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.31, 95th pct $19.27, mean signed $3.23.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9734 of 5637 windows; within $25 of the strike: 0.8792 of 1217.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=5638, Brier 0.1923, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=225, avg mid 0.069, actual yes 0.04
    - mid 10-20c: n=556, avg mid 0.151, actual yes 0.14
    - mid 20-30c: n=679, avg mid 0.25, actual yes 0.256
    - mid 30-40c: n=695, avg mid 0.35, actual yes 0.335
    - mid 40-50c: n=683, avg mid 0.451, actual yes 0.435
    - mid 50-60c: n=740, avg mid 0.549, actual yes 0.53
    - mid 60-70c: n=695, avg mid 0.65, actual yes 0.633
    - mid 70-80c: n=659, avg mid 0.752, actual yes 0.741
    - mid 80-90c: n=491, avg mid 0.849, actual yes 0.802
    - mid 90-100c: n=215, avg mid 0.933, actual yes 0.967
- 5m_left: n=5638, Brier 0.1296, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1187, avg mid 0.042, actual yes 0.04
    - mid 10-20c: n=563, avg mid 0.148, actual yes 0.176
    - mid 20-30c: n=449, avg mid 0.247, actual yes 0.229
    - mid 30-40c: n=369, avg mid 0.349, actual yes 0.333
    - mid 40-50c: n=362, avg mid 0.449, actual yes 0.461
    - mid 50-60c: n=340, avg mid 0.55, actual yes 0.529
    - mid 60-70c: n=352, avg mid 0.65, actual yes 0.582
    - mid 70-80c: n=388, avg mid 0.75, actual yes 0.753
    - mid 80-90c: n=515, avg mid 0.853, actual yes 0.821
    - mid 90-100c: n=1113, avg mid 0.959, actual yes 0.964
- 2m_left: n=5151, Brier 0.0767, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=1844, avg mid 0.022, actual yes 0.025
    - mid 10-20c: n=301, avg mid 0.146, actual yes 0.143
    - mid 20-30c: n=214, avg mid 0.248, actual yes 0.299
    - mid 30-40c: n=165, avg mid 0.348, actual yes 0.321
    - mid 40-50c: n=183, avg mid 0.45, actual yes 0.475
    - mid 50-60c: n=170, avg mid 0.549, actual yes 0.465
    - mid 60-70c: n=184, avg mid 0.652, actual yes 0.685
    - mid 70-80c: n=184, avg mid 0.747, actual yes 0.723
    - mid 80-90c: n=265, avg mid 0.854, actual yes 0.849
    - mid 90-100c: n=1641, avg mid 0.978, actual yes 0.98
