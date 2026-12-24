# BTC lab data report

Coverage: 2025-12-04 to 2026-12-24, 386 days, 555,816 Coinbase minutes, 8,439 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.09, 95th pct $19.29, mean signed $2.15.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8439 windows; within $25 of the strike: 0.889 of 1775.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8439, Brier 0.1901, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=318, avg mid 0.069, actual yes 0.044
    - mid 10-20c: n=795, avg mid 0.152, actual yes 0.145
    - mid 20-30c: n=983, avg mid 0.251, actual yes 0.245
    - mid 30-40c: n=1085, avg mid 0.35, actual yes 0.324
    - mid 40-50c: n=1069, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1098, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1065, avg mid 0.651, actual yes 0.64
    - mid 70-80c: n=974, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=725, avg mid 0.848, actual yes 0.826
    - mid 90-100c: n=327, avg mid 0.933, actual yes 0.96
- 5m_left: n=8439, Brier 0.1285, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1754, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=831, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=678, avg mid 0.248, actual yes 0.223
    - mid 30-40c: n=550, avg mid 0.35, actual yes 0.345
    - mid 40-50c: n=512, avg mid 0.449, actual yes 0.465
    - mid 50-60c: n=506, avg mid 0.551, actual yes 0.543
    - mid 60-70c: n=531, avg mid 0.65, actual yes 0.589
    - mid 70-80c: n=615, avg mid 0.752, actual yes 0.746
    - mid 80-90c: n=781, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1681, avg mid 0.96, actual yes 0.964
- 2m_left: n=7764, Brier 0.075, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2747, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=439, avg mid 0.147, actual yes 0.162
    - mid 20-30c: n=320, avg mid 0.249, actual yes 0.278
    - mid 30-40c: n=251, avg mid 0.348, actual yes 0.315
    - mid 40-50c: n=272, avg mid 0.449, actual yes 0.434
    - mid 50-60c: n=234, avg mid 0.549, actual yes 0.483
    - mid 60-70c: n=266, avg mid 0.651, actual yes 0.669
    - mid 70-80c: n=290, avg mid 0.749, actual yes 0.731
    - mid 80-90c: n=415, avg mid 0.854, actual yes 0.841
    - mid 90-100c: n=2530, avg mid 0.978, actual yes 0.983
