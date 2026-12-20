# BTC lab data report

Coverage: 2025-12-04 to 2026-12-20, 382 days, 549,453 Coinbase minutes, 8,023 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.16, 95th pct $19.48, mean signed $2.24.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8023 windows; within $25 of the strike: 0.8893 of 1689.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8023, Brier 0.1903, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=303, avg mid 0.069, actual yes 0.046
    - mid 10-20c: n=751, avg mid 0.152, actual yes 0.144
    - mid 20-30c: n=949, avg mid 0.25, actual yes 0.243
    - mid 30-40c: n=1023, avg mid 0.35, actual yes 0.327
    - mid 40-50c: n=1010, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1051, avg mid 0.549, actual yes 0.54
    - mid 60-70c: n=1012, avg mid 0.651, actual yes 0.633
    - mid 70-80c: n=919, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=694, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=311, avg mid 0.933, actual yes 0.961
- 5m_left: n=8023, Brier 0.1285, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1668, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=797, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=643, avg mid 0.248, actual yes 0.219
    - mid 30-40c: n=520, avg mid 0.35, actual yes 0.344
    - mid 40-50c: n=485, avg mid 0.45, actual yes 0.47
    - mid 50-60c: n=485, avg mid 0.551, actual yes 0.534
    - mid 60-70c: n=506, avg mid 0.65, actual yes 0.597
    - mid 70-80c: n=587, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=737, avg mid 0.853, actual yes 0.832
    - mid 90-100c: n=1595, avg mid 0.96, actual yes 0.962
- 2m_left: n=7383, Brier 0.0755, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2628, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=416, avg mid 0.146, actual yes 0.156
    - mid 20-30c: n=303, avg mid 0.249, actual yes 0.287
    - mid 30-40c: n=231, avg mid 0.347, actual yes 0.329
    - mid 40-50c: n=260, avg mid 0.449, actual yes 0.435
    - mid 50-60c: n=225, avg mid 0.549, actual yes 0.48
    - mid 60-70c: n=254, avg mid 0.651, actual yes 0.673
    - mid 70-80c: n=272, avg mid 0.748, actual yes 0.732
    - mid 80-90c: n=391, avg mid 0.854, actual yes 0.834
    - mid 90-100c: n=2403, avg mid 0.978, actual yes 0.982
