# BTC lab data report

Coverage: 2025-12-04 to 2026-12-12, 374 days, 537,617 Coinbase minutes, 7,242 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.22, 95th pct $19.68, mean signed $2.78.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9754 of 7242 windows; within $25 of the strike: 0.8855 of 1528.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7242, Brier 0.191, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=276, avg mid 0.07, actual yes 0.051
    - mid 10-20c: n=684, avg mid 0.152, actual yes 0.142
    - mid 20-30c: n=868, avg mid 0.25, actual yes 0.25
    - mid 30-40c: n=916, avg mid 0.349, actual yes 0.332
    - mid 40-50c: n=898, avg mid 0.451, actual yes 0.421
    - mid 50-60c: n=943, avg mid 0.549, actual yes 0.544
    - mid 60-70c: n=900, avg mid 0.651, actual yes 0.628
    - mid 70-80c: n=838, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=642, avg mid 0.848, actual yes 0.824
    - mid 90-100c: n=277, avg mid 0.933, actual yes 0.96
- 5m_left: n=7242, Brier 0.1294, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1514, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=717, avg mid 0.147, actual yes 0.176
    - mid 20-30c: n=590, avg mid 0.248, actual yes 0.222
    - mid 30-40c: n=462, avg mid 0.35, actual yes 0.338
    - mid 40-50c: n=452, avg mid 0.45, actual yes 0.469
    - mid 50-60c: n=433, avg mid 0.551, actual yes 0.531
    - mid 60-70c: n=448, avg mid 0.65, actual yes 0.598
    - mid 70-80c: n=516, avg mid 0.751, actual yes 0.744
    - mid 80-90c: n=665, avg mid 0.853, actual yes 0.829
    - mid 90-100c: n=1445, avg mid 0.96, actual yes 0.962
- 2m_left: n=6656, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2384, avg mid 0.022, actual yes 0.025
    - mid 10-20c: n=372, avg mid 0.146, actual yes 0.156
    - mid 20-30c: n=271, avg mid 0.248, actual yes 0.292
    - mid 30-40c: n=210, avg mid 0.348, actual yes 0.329
    - mid 40-50c: n=231, avg mid 0.45, actual yes 0.433
    - mid 50-60c: n=207, avg mid 0.55, actual yes 0.478
    - mid 60-70c: n=227, avg mid 0.652, actual yes 0.678
    - mid 70-80c: n=240, avg mid 0.748, actual yes 0.729
    - mid 80-90c: n=346, avg mid 0.854, actual yes 0.844
    - mid 90-100c: n=2168, avg mid 0.978, actual yes 0.981
