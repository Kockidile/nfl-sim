# BTC lab data report

Coverage: 2025-12-04 to 2026-12-10, 372 days, 534,658 Coinbase minutes, 7,052 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.27, 95th pct $19.89, mean signed $2.91.
Coinbase proxy gives the same Yes/No as Kalshi in 0.975 of 7052 windows; within $25 of the strike: 0.8837 of 1487.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7052, Brier 0.1912, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=271, avg mid 0.07, actual yes 0.052
    - mid 10-20c: n=674, avg mid 0.151, actual yes 0.139
    - mid 20-30c: n=840, avg mid 0.25, actual yes 0.255
    - mid 30-40c: n=890, avg mid 0.349, actual yes 0.333
    - mid 40-50c: n=867, avg mid 0.451, actual yes 0.423
    - mid 50-60c: n=914, avg mid 0.549, actual yes 0.543
    - mid 60-70c: n=874, avg mid 0.651, actual yes 0.626
    - mid 70-80c: n=823, avg mid 0.752, actual yes 0.747
    - mid 80-90c: n=624, avg mid 0.848, actual yes 0.822
    - mid 90-100c: n=275, avg mid 0.933, actual yes 0.96
- 5m_left: n=7052, Brier 0.1296, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1483, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=698, avg mid 0.147, actual yes 0.178
    - mid 20-30c: n=567, avg mid 0.248, actual yes 0.228
    - mid 30-40c: n=444, avg mid 0.349, actual yes 0.331
    - mid 40-50c: n=444, avg mid 0.45, actual yes 0.475
    - mid 50-60c: n=422, avg mid 0.551, actual yes 0.531
    - mid 60-70c: n=438, avg mid 0.65, actual yes 0.596
    - mid 70-80c: n=502, avg mid 0.751, actual yes 0.741
    - mid 80-90c: n=643, avg mid 0.853, actual yes 0.827
    - mid 90-100c: n=1411, avg mid 0.96, actual yes 0.962
- 2m_left: n=6481, Brier 0.075, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2325, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=360, avg mid 0.146, actual yes 0.15
    - mid 20-30c: n=263, avg mid 0.249, actual yes 0.297
    - mid 30-40c: n=204, avg mid 0.348, actual yes 0.324
    - mid 40-50c: n=225, avg mid 0.449, actual yes 0.44
    - mid 50-60c: n=198, avg mid 0.55, actual yes 0.48
    - mid 60-70c: n=225, avg mid 0.652, actual yes 0.676
    - mid 70-80c: n=233, avg mid 0.748, actual yes 0.734
    - mid 80-90c: n=336, avg mid 0.854, actual yes 0.839
    - mid 90-100c: n=2112, avg mid 0.978, actual yes 0.981
