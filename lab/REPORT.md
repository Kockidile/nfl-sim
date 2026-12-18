# BTC lab data report

Coverage: 2025-12-04 to 2026-12-18, 380 days, 546,541 Coinbase minutes, 7,829 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.2, 95th pct $19.4, mean signed $2.5.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9761 of 7829 windows; within $25 of the strike: 0.8877 of 1639.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7829, Brier 0.1901, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=297, avg mid 0.069, actual yes 0.047
    - mid 10-20c: n=735, avg mid 0.152, actual yes 0.14
    - mid 20-30c: n=934, avg mid 0.25, actual yes 0.244
    - mid 30-40c: n=992, avg mid 0.349, actual yes 0.328
    - mid 40-50c: n=982, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1015, avg mid 0.55, actual yes 0.54
    - mid 60-70c: n=988, avg mid 0.651, actual yes 0.633
    - mid 70-80c: n=903, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=676, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=307, avg mid 0.933, actual yes 0.964
- 5m_left: n=7829, Brier 0.1285, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1630, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=776, avg mid 0.147, actual yes 0.168
    - mid 20-30c: n=629, avg mid 0.248, actual yes 0.219
    - mid 30-40c: n=506, avg mid 0.35, actual yes 0.342
    - mid 40-50c: n=476, avg mid 0.45, actual yes 0.468
    - mid 50-60c: n=470, avg mid 0.551, actual yes 0.528
    - mid 60-70c: n=492, avg mid 0.65, actual yes 0.596
    - mid 70-80c: n=571, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=720, avg mid 0.853, actual yes 0.832
    - mid 90-100c: n=1559, avg mid 0.96, actual yes 0.962
- 2m_left: n=7195, Brier 0.0755, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2566, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=402, avg mid 0.146, actual yes 0.154
    - mid 20-30c: n=294, avg mid 0.249, actual yes 0.286
    - mid 30-40c: n=227, avg mid 0.348, actual yes 0.335
    - mid 40-50c: n=252, avg mid 0.45, actual yes 0.425
    - mid 50-60c: n=222, avg mid 0.549, actual yes 0.473
    - mid 60-70c: n=250, avg mid 0.651, actual yes 0.676
    - mid 70-80c: n=265, avg mid 0.749, actual yes 0.725
    - mid 80-90c: n=374, avg mid 0.854, actual yes 0.837
    - mid 90-100c: n=2343, avg mid 0.978, actual yes 0.982
