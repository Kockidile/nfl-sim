# BTC lab data report

Coverage: 2025-12-04 to 2026-12-20, 382 days, 549,037 Coinbase minutes, 7,995 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.17, 95th pct $19.51, mean signed $2.25.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 7995 windows; within $25 of the strike: 0.8888 of 1681.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7995, Brier 0.1903, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=301, avg mid 0.069, actual yes 0.047
    - mid 10-20c: n=750, avg mid 0.152, actual yes 0.144
    - mid 20-30c: n=946, avg mid 0.25, actual yes 0.242
    - mid 30-40c: n=1019, avg mid 0.35, actual yes 0.328
    - mid 40-50c: n=1005, avg mid 0.452, actual yes 0.434
    - mid 50-60c: n=1045, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=1007, avg mid 0.651, actual yes 0.632
    - mid 70-80c: n=919, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=692, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=311, avg mid 0.933, actual yes 0.961
- 5m_left: n=7995, Brier 0.1287, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1662, avg mid 0.041, actual yes 0.042
    - mid 10-20c: n=793, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=641, avg mid 0.248, actual yes 0.218
    - mid 30-40c: n=519, avg mid 0.35, actual yes 0.345
    - mid 40-50c: n=484, avg mid 0.45, actual yes 0.471
    - mid 50-60c: n=485, avg mid 0.551, actual yes 0.534
    - mid 60-70c: n=501, avg mid 0.65, actual yes 0.593
    - mid 70-80c: n=585, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=735, avg mid 0.854, actual yes 0.831
    - mid 90-100c: n=1590, avg mid 0.96, actual yes 0.962
- 2m_left: n=7355, Brier 0.0757, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2617, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=415, avg mid 0.146, actual yes 0.157
    - mid 20-30c: n=302, avg mid 0.249, actual yes 0.288
    - mid 30-40c: n=231, avg mid 0.347, actual yes 0.329
    - mid 40-50c: n=259, avg mid 0.449, actual yes 0.436
    - mid 50-60c: n=225, avg mid 0.549, actual yes 0.48
    - mid 60-70c: n=253, avg mid 0.651, actual yes 0.672
    - mid 70-80c: n=272, avg mid 0.748, actual yes 0.732
    - mid 80-90c: n=388, avg mid 0.854, actual yes 0.832
    - mid 90-100c: n=2393, avg mid 0.978, actual yes 0.982
