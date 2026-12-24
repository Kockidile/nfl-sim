# BTC lab data report

Coverage: 2025-12-04 to 2026-12-24, 386 days, 555,535 Coinbase minutes, 8,420 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.09, 95th pct $19.31, mean signed $2.15.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8420 windows; within $25 of the strike: 0.8888 of 1771.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8420, Brier 0.1901, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=318, avg mid 0.069, actual yes 0.044
    - mid 10-20c: n=794, avg mid 0.152, actual yes 0.145
    - mid 20-30c: n=979, avg mid 0.251, actual yes 0.245
    - mid 30-40c: n=1081, avg mid 0.35, actual yes 0.323
    - mid 40-50c: n=1068, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1094, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1063, avg mid 0.651, actual yes 0.64
    - mid 70-80c: n=973, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=724, avg mid 0.848, actual yes 0.826
    - mid 90-100c: n=326, avg mid 0.933, actual yes 0.96
- 5m_left: n=8420, Brier 0.1286, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1749, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=830, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=677, avg mid 0.248, actual yes 0.223
    - mid 30-40c: n=549, avg mid 0.35, actual yes 0.344
    - mid 40-50c: n=511, avg mid 0.449, actual yes 0.464
    - mid 50-60c: n=506, avg mid 0.551, actual yes 0.543
    - mid 60-70c: n=530, avg mid 0.65, actual yes 0.589
    - mid 70-80c: n=612, avg mid 0.751, actual yes 0.747
    - mid 80-90c: n=780, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1676, avg mid 0.96, actual yes 0.964
- 2m_left: n=7747, Brier 0.0751, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2741, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=438, avg mid 0.147, actual yes 0.162
    - mid 20-30c: n=320, avg mid 0.249, actual yes 0.278
    - mid 30-40c: n=251, avg mid 0.348, actual yes 0.315
    - mid 40-50c: n=272, avg mid 0.449, actual yes 0.434
    - mid 50-60c: n=234, avg mid 0.549, actual yes 0.483
    - mid 60-70c: n=266, avg mid 0.651, actual yes 0.669
    - mid 70-80c: n=287, avg mid 0.749, actual yes 0.728
    - mid 80-90c: n=415, avg mid 0.854, actual yes 0.841
    - mid 90-100c: n=2523, avg mid 0.978, actual yes 0.983
