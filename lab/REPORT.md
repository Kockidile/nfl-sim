# BTC lab data report

Coverage: 2025-12-04 to 2026-12-13, 375 days, 539,377 Coinbase minutes, 7,359 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.21, 95th pct $19.65, mean signed $2.68.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9755 of 7359 windows; within $25 of the strike: 0.887 of 1566.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7359, Brier 0.1906, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=280, avg mid 0.069, actual yes 0.05
    - mid 10-20c: n=689, avg mid 0.152, actual yes 0.142
    - mid 20-30c: n=878, avg mid 0.25, actual yes 0.247
    - mid 30-40c: n=930, avg mid 0.349, actual yes 0.331
    - mid 40-50c: n=921, avg mid 0.451, actual yes 0.427
    - mid 50-60c: n=963, avg mid 0.549, actual yes 0.544
    - mid 60-70c: n=920, avg mid 0.651, actual yes 0.634
    - mid 70-80c: n=852, avg mid 0.751, actual yes 0.754
    - mid 80-90c: n=647, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=279, avg mid 0.933, actual yes 0.961
- 5m_left: n=7359, Brier 0.129, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1534, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=729, avg mid 0.147, actual yes 0.176
    - mid 20-30c: n=597, avg mid 0.248, actual yes 0.223
    - mid 30-40c: n=474, avg mid 0.35, actual yes 0.338
    - mid 40-50c: n=457, avg mid 0.45, actual yes 0.473
    - mid 50-60c: n=439, avg mid 0.551, actual yes 0.538
    - mid 60-70c: n=454, avg mid 0.65, actual yes 0.599
    - mid 70-80c: n=531, avg mid 0.751, actual yes 0.748
    - mid 80-90c: n=680, avg mid 0.853, actual yes 0.832
    - mid 90-100c: n=1464, avg mid 0.96, actual yes 0.962
- 2m_left: n=6772, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2417, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=378, avg mid 0.146, actual yes 0.156
    - mid 20-30c: n=271, avg mid 0.248, actual yes 0.292
    - mid 30-40c: n=213, avg mid 0.347, actual yes 0.338
    - mid 40-50c: n=238, avg mid 0.45, actual yes 0.433
    - mid 50-60c: n=212, avg mid 0.55, actual yes 0.481
    - mid 60-70c: n=231, avg mid 0.652, actual yes 0.68
    - mid 70-80c: n=247, avg mid 0.748, actual yes 0.729
    - mid 80-90c: n=353, avg mid 0.853, actual yes 0.844
    - mid 90-100c: n=2212, avg mid 0.978, actual yes 0.981
