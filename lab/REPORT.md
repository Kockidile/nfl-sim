# BTC lab data report

Coverage: 2025-12-04 to 2026-12-25, 387 days, 556,228 Coinbase minutes, 8,466 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.08, 95th pct $19.27, mean signed $2.15.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8466 windows; within $25 of the strike: 0.8893 of 1779.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8466, Brier 0.1899, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=318, avg mid 0.069, actual yes 0.044
    - mid 10-20c: n=796, avg mid 0.152, actual yes 0.144
    - mid 20-30c: n=985, avg mid 0.251, actual yes 0.245
    - mid 30-40c: n=1088, avg mid 0.35, actual yes 0.323
    - mid 40-50c: n=1072, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1101, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1070, avg mid 0.651, actual yes 0.642
    - mid 70-80c: n=977, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=730, avg mid 0.848, actual yes 0.826
    - mid 90-100c: n=329, avg mid 0.933, actual yes 0.96
- 5m_left: n=8466, Brier 0.1285, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1758, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=834, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=680, avg mid 0.249, actual yes 0.224
    - mid 30-40c: n=553, avg mid 0.35, actual yes 0.347
    - mid 40-50c: n=513, avg mid 0.449, actual yes 0.466
    - mid 50-60c: n=506, avg mid 0.551, actual yes 0.543
    - mid 60-70c: n=532, avg mid 0.65, actual yes 0.588
    - mid 70-80c: n=615, avg mid 0.752, actual yes 0.746
    - mid 80-90c: n=785, avg mid 0.853, actual yes 0.834
    - mid 90-100c: n=1690, avg mid 0.96, actual yes 0.963
- 2m_left: n=7790, Brier 0.0749, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2755, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=441, avg mid 0.147, actual yes 0.161
    - mid 20-30c: n=320, avg mid 0.249, actual yes 0.278
    - mid 30-40c: n=251, avg mid 0.348, actual yes 0.315
    - mid 40-50c: n=272, avg mid 0.449, actual yes 0.434
    - mid 50-60c: n=234, avg mid 0.549, actual yes 0.483
    - mid 60-70c: n=267, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=291, avg mid 0.749, actual yes 0.729
    - mid 80-90c: n=417, avg mid 0.854, actual yes 0.839
    - mid 90-100c: n=2542, avg mid 0.978, actual yes 0.983
