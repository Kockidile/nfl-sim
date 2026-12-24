# BTC lab data report

Coverage: 2025-12-04 to 2026-12-24, 386 days, 554,605 Coinbase minutes, 8,366 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.09, 95th pct $19.29, mean signed $2.16.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8366 windows; within $25 of the strike: 0.8893 of 1761.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8366, Brier 0.1899, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=314, avg mid 0.069, actual yes 0.045
    - mid 10-20c: n=785, avg mid 0.152, actual yes 0.144
    - mid 20-30c: n=974, avg mid 0.25, actual yes 0.241
    - mid 30-40c: n=1073, avg mid 0.35, actual yes 0.322
    - mid 40-50c: n=1063, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1089, avg mid 0.55, actual yes 0.545
    - mid 60-70c: n=1057, avg mid 0.651, actual yes 0.638
    - mid 70-80c: n=965, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=722, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=324, avg mid 0.933, actual yes 0.96
- 5m_left: n=8366, Brier 0.1284, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1738, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=825, avg mid 0.147, actual yes 0.165
    - mid 20-30c: n=673, avg mid 0.248, actual yes 0.221
    - mid 30-40c: n=547, avg mid 0.35, actual yes 0.342
    - mid 40-50c: n=504, avg mid 0.449, actual yes 0.464
    - mid 50-60c: n=504, avg mid 0.551, actual yes 0.546
    - mid 60-70c: n=527, avg mid 0.65, actual yes 0.59
    - mid 70-80c: n=611, avg mid 0.751, actual yes 0.746
    - mid 80-90c: n=775, avg mid 0.853, actual yes 0.834
    - mid 90-100c: n=1662, avg mid 0.96, actual yes 0.963
- 2m_left: n=7702, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2730, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=438, avg mid 0.147, actual yes 0.162
    - mid 20-30c: n=319, avg mid 0.249, actual yes 0.279
    - mid 30-40c: n=248, avg mid 0.348, actual yes 0.315
    - mid 40-50c: n=271, avg mid 0.449, actual yes 0.435
    - mid 50-60c: n=231, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=264, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=286, avg mid 0.749, actual yes 0.731
    - mid 80-90c: n=410, avg mid 0.854, actual yes 0.839
    - mid 90-100c: n=2505, avg mid 0.978, actual yes 0.982
