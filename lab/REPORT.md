# BTC lab data report

Coverage: 2025-12-04 to 2026-12-23, 385 days, 553,587 Coinbase minutes, 8,298 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.09, 95th pct $19.34, mean signed $2.15.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8298 windows; within $25 of the strike: 0.8893 of 1743.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8298, Brier 0.1898, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=312, avg mid 0.069, actual yes 0.045
    - mid 10-20c: n=778, avg mid 0.152, actual yes 0.143
    - mid 20-30c: n=969, avg mid 0.25, actual yes 0.241
    - mid 30-40c: n=1063, avg mid 0.35, actual yes 0.324
    - mid 40-50c: n=1056, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1083, avg mid 0.55, actual yes 0.545
    - mid 60-70c: n=1044, avg mid 0.651, actual yes 0.634
    - mid 70-80c: n=955, avg mid 0.751, actual yes 0.755
    - mid 80-90c: n=715, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=323, avg mid 0.933, actual yes 0.96
- 5m_left: n=8298, Brier 0.1285, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1724, avg mid 0.041, actual yes 0.042
    - mid 10-20c: n=821, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=667, avg mid 0.248, actual yes 0.22
    - mid 30-40c: n=540, avg mid 0.35, actual yes 0.343
    - mid 40-50c: n=499, avg mid 0.449, actual yes 0.465
    - mid 50-60c: n=499, avg mid 0.551, actual yes 0.543
    - mid 60-70c: n=524, avg mid 0.65, actual yes 0.59
    - mid 70-80c: n=611, avg mid 0.751, actual yes 0.746
    - mid 80-90c: n=764, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1649, avg mid 0.96, actual yes 0.963
- 2m_left: n=7636, Brier 0.0753, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2712, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=432, avg mid 0.147, actual yes 0.16
    - mid 20-30c: n=313, avg mid 0.249, actual yes 0.284
    - mid 30-40c: n=243, avg mid 0.347, actual yes 0.317
    - mid 40-50c: n=269, avg mid 0.449, actual yes 0.431
    - mid 50-60c: n=231, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=262, avg mid 0.651, actual yes 0.672
    - mid 70-80c: n=284, avg mid 0.749, actual yes 0.729
    - mid 80-90c: n=405, avg mid 0.854, actual yes 0.837
    - mid 90-100c: n=2485, avg mid 0.978, actual yes 0.982
