# BTC lab data report

Coverage: 2025-12-04 to 2026-12-20, 382 days, 549,756 Coinbase minutes, 8,043 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.16, 95th pct $19.41, mean signed $2.23.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8043 windows; within $25 of the strike: 0.889 of 1693.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8043, Brier 0.1903, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=305, avg mid 0.069, actual yes 0.046
    - mid 10-20c: n=752, avg mid 0.152, actual yes 0.144
    - mid 20-30c: n=950, avg mid 0.25, actual yes 0.243
    - mid 30-40c: n=1027, avg mid 0.35, actual yes 0.327
    - mid 40-50c: n=1013, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1053, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=1015, avg mid 0.651, actual yes 0.633
    - mid 70-80c: n=922, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=694, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=312, avg mid 0.933, actual yes 0.962
- 5m_left: n=8043, Brier 0.1286, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1671, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=798, avg mid 0.147, actual yes 0.165
    - mid 20-30c: n=647, avg mid 0.248, actual yes 0.219
    - mid 30-40c: n=520, avg mid 0.35, actual yes 0.344
    - mid 40-50c: n=486, avg mid 0.45, actual yes 0.469
    - mid 50-60c: n=485, avg mid 0.551, actual yes 0.534
    - mid 60-70c: n=508, avg mid 0.65, actual yes 0.596
    - mid 70-80c: n=591, avg mid 0.752, actual yes 0.748
    - mid 80-90c: n=739, avg mid 0.853, actual yes 0.832
    - mid 90-100c: n=1598, avg mid 0.96, actual yes 0.962
- 2m_left: n=7403, Brier 0.0754, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2632, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=418, avg mid 0.146, actual yes 0.156
    - mid 20-30c: n=305, avg mid 0.249, actual yes 0.285
    - mid 30-40c: n=232, avg mid 0.347, actual yes 0.328
    - mid 40-50c: n=261, avg mid 0.449, actual yes 0.433
    - mid 50-60c: n=226, avg mid 0.549, actual yes 0.478
    - mid 60-70c: n=255, avg mid 0.651, actual yes 0.675
    - mid 70-80c: n=273, avg mid 0.748, actual yes 0.733
    - mid 80-90c: n=391, avg mid 0.854, actual yes 0.834
    - mid 90-100c: n=2410, avg mid 0.978, actual yes 0.982
