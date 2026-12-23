# BTC lab data report

Coverage: 2025-12-04 to 2026-12-23, 385 days, 554,351 Coinbase minutes, 8,350 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.09, 95th pct $19.33, mean signed $2.16.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8349 windows; within $25 of the strike: 0.889 of 1757.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8350, Brier 0.1898, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=314, avg mid 0.069, actual yes 0.045
    - mid 10-20c: n=785, avg mid 0.152, actual yes 0.144
    - mid 20-30c: n=972, avg mid 0.25, actual yes 0.241
    - mid 30-40c: n=1070, avg mid 0.35, actual yes 0.323
    - mid 40-50c: n=1061, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1086, avg mid 0.55, actual yes 0.545
    - mid 60-70c: n=1056, avg mid 0.651, actual yes 0.637
    - mid 70-80c: n=964, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=718, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=324, avg mid 0.933, actual yes 0.96
- 5m_left: n=8350, Brier 0.1285, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1736, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=823, avg mid 0.147, actual yes 0.165
    - mid 20-30c: n=672, avg mid 0.248, actual yes 0.222
    - mid 30-40c: n=543, avg mid 0.35, actual yes 0.344
    - mid 40-50c: n=502, avg mid 0.449, actual yes 0.466
    - mid 50-60c: n=503, avg mid 0.551, actual yes 0.545
    - mid 60-70c: n=527, avg mid 0.65, actual yes 0.59
    - mid 70-80c: n=611, avg mid 0.751, actual yes 0.746
    - mid 80-90c: n=774, avg mid 0.853, actual yes 0.833
    - mid 90-100c: n=1659, avg mid 0.96, actual yes 0.963
- 2m_left: n=7686, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2724, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=436, avg mid 0.147, actual yes 0.161
    - mid 20-30c: n=316, avg mid 0.249, actual yes 0.282
    - mid 30-40c: n=247, avg mid 0.348, actual yes 0.316
    - mid 40-50c: n=271, avg mid 0.449, actual yes 0.435
    - mid 50-60c: n=231, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=264, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=286, avg mid 0.749, actual yes 0.731
    - mid 80-90c: n=410, avg mid 0.854, actual yes 0.839
    - mid 90-100c: n=2501, avg mid 0.978, actual yes 0.982
