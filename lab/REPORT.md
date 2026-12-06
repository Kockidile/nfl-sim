# BTC lab data report

Coverage: 2025-12-04 to 2026-12-06, 368 days, 529,303 Coinbase minutes, 6,695 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.3, 95th pct $19.87, mean signed $3.04.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9748 of 6695 windows; within $25 of the strike: 0.8843 of 1435.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6695, Brier 0.1903, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=262, avg mid 0.069, actual yes 0.046
    - mid 10-20c: n=656, avg mid 0.152, actual yes 0.142
    - mid 20-30c: n=798, avg mid 0.251, actual yes 0.253
    - mid 30-40c: n=830, avg mid 0.35, actual yes 0.331
    - mid 40-50c: n=811, avg mid 0.451, actual yes 0.423
    - mid 50-60c: n=864, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=820, avg mid 0.651, actual yes 0.626
    - mid 70-80c: n=791, avg mid 0.752, actual yes 0.75
    - mid 80-90c: n=601, avg mid 0.848, actual yes 0.82
    - mid 90-100c: n=262, avg mid 0.933, actual yes 0.962
- 5m_left: n=6695, Brier 0.1283, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1421, avg mid 0.042, actual yes 0.043
    - mid 10-20c: n=655, avg mid 0.148, actual yes 0.173
    - mid 20-30c: n=543, avg mid 0.247, actual yes 0.225
    - mid 30-40c: n=424, avg mid 0.349, actual yes 0.335
    - mid 40-50c: n=417, avg mid 0.45, actual yes 0.465
    - mid 50-60c: n=397, avg mid 0.55, actual yes 0.534
    - mid 60-70c: n=407, avg mid 0.65, actual yes 0.592
    - mid 70-80c: n=470, avg mid 0.75, actual yes 0.745
    - mid 80-90c: n=611, avg mid 0.853, actual yes 0.833
    - mid 90-100c: n=1350, avg mid 0.96, actual yes 0.962
- 2m_left: n=6153, Brier 0.0755, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2209, avg mid 0.022, actual yes 0.026
    - mid 10-20c: n=344, avg mid 0.147, actual yes 0.142
    - mid 20-30c: n=248, avg mid 0.248, actual yes 0.306
    - mid 30-40c: n=192, avg mid 0.348, actual yes 0.333
    - mid 40-50c: n=214, avg mid 0.45, actual yes 0.449
    - mid 50-60c: n=190, avg mid 0.549, actual yes 0.479
    - mid 60-70c: n=213, avg mid 0.653, actual yes 0.676
    - mid 70-80c: n=217, avg mid 0.748, actual yes 0.724
    - mid 80-90c: n=318, avg mid 0.854, actual yes 0.833
    - mid 90-100c: n=2008, avg mid 0.978, actual yes 0.981
