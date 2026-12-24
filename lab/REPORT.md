# BTC lab data report

Coverage: 2025-12-04 to 2026-12-24, 386 days, 555,102 Coinbase minutes, 8,391 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.09, 95th pct $19.28, mean signed $2.16.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9758 of 8391 windows; within $25 of the strike: 0.8885 of 1767.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8391, Brier 0.19, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=315, avg mid 0.069, actual yes 0.044
    - mid 10-20c: n=789, avg mid 0.152, actual yes 0.144
    - mid 20-30c: n=976, avg mid 0.251, actual yes 0.243
    - mid 30-40c: n=1076, avg mid 0.35, actual yes 0.322
    - mid 40-50c: n=1066, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1092, avg mid 0.55, actual yes 0.546
    - mid 60-70c: n=1061, avg mid 0.651, actual yes 0.639
    - mid 70-80c: n=970, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=722, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=324, avg mid 0.933, actual yes 0.96
- 5m_left: n=8391, Brier 0.1286, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1741, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=828, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=676, avg mid 0.248, actual yes 0.222
    - mid 30-40c: n=549, avg mid 0.35, actual yes 0.344
    - mid 40-50c: n=506, avg mid 0.449, actual yes 0.464
    - mid 50-60c: n=505, avg mid 0.551, actual yes 0.545
    - mid 60-70c: n=529, avg mid 0.65, actual yes 0.59
    - mid 70-80c: n=611, avg mid 0.751, actual yes 0.746
    - mid 80-90c: n=776, avg mid 0.853, actual yes 0.834
    - mid 90-100c: n=1670, avg mid 0.96, actual yes 0.963
- 2m_left: n=7725, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2736, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=438, avg mid 0.147, actual yes 0.162
    - mid 20-30c: n=320, avg mid 0.249, actual yes 0.278
    - mid 30-40c: n=249, avg mid 0.348, actual yes 0.317
    - mid 40-50c: n=271, avg mid 0.449, actual yes 0.435
    - mid 50-60c: n=232, avg mid 0.549, actual yes 0.487
    - mid 60-70c: n=266, avg mid 0.651, actual yes 0.669
    - mid 70-80c: n=287, avg mid 0.749, actual yes 0.728
    - mid 80-90c: n=413, avg mid 0.854, actual yes 0.84
    - mid 90-100c: n=2513, avg mid 0.978, actual yes 0.982
