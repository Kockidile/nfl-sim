# BTC lab data report

Coverage: 2025-12-04 to 2026-12-18, 380 days, 546,849 Coinbase minutes, 7,849 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.19, 95th pct $19.41, mean signed $2.49.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9762 of 7849 windows; within $25 of the strike: 0.8878 of 1640.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7849, Brier 0.1901, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=297, avg mid 0.069, actual yes 0.047
    - mid 10-20c: n=737, avg mid 0.152, actual yes 0.141
    - mid 20-30c: n=936, avg mid 0.25, actual yes 0.244
    - mid 30-40c: n=995, avg mid 0.349, actual yes 0.327
    - mid 40-50c: n=984, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1018, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=989, avg mid 0.651, actual yes 0.632
    - mid 70-80c: n=905, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=679, avg mid 0.848, actual yes 0.826
    - mid 90-100c: n=309, avg mid 0.933, actual yes 0.961
- 5m_left: n=7849, Brier 0.1284, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1635, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=779, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=630, avg mid 0.248, actual yes 0.219
    - mid 30-40c: n=506, avg mid 0.35, actual yes 0.342
    - mid 40-50c: n=477, avg mid 0.45, actual yes 0.468
    - mid 50-60c: n=472, avg mid 0.551, actual yes 0.528
    - mid 60-70c: n=492, avg mid 0.65, actual yes 0.596
    - mid 70-80c: n=571, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=722, avg mid 0.853, actual yes 0.832
    - mid 90-100c: n=1565, avg mid 0.96, actual yes 0.962
- 2m_left: n=7212, Brier 0.0753, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2574, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=403, avg mid 0.146, actual yes 0.154
    - mid 20-30c: n=294, avg mid 0.249, actual yes 0.286
    - mid 30-40c: n=228, avg mid 0.348, actual yes 0.333
    - mid 40-50c: n=252, avg mid 0.45, actual yes 0.425
    - mid 50-60c: n=223, avg mid 0.549, actual yes 0.475
    - mid 60-70c: n=250, avg mid 0.651, actual yes 0.676
    - mid 70-80c: n=265, avg mid 0.749, actual yes 0.725
    - mid 80-90c: n=374, avg mid 0.854, actual yes 0.837
    - mid 90-100c: n=2349, avg mid 0.978, actual yes 0.982
