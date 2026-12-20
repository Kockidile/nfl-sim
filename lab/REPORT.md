# BTC lab data report

Coverage: 2025-12-04 to 2026-12-20, 382 days, 548,710 Coinbase minutes, 7,973 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.18, 95th pct $19.54, mean signed $2.27.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9758 of 7973 windows; within $25 of the strike: 0.8882 of 1672.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7973, Brier 0.1904, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=300, avg mid 0.069, actual yes 0.047
    - mid 10-20c: n=747, avg mid 0.152, actual yes 0.145
    - mid 20-30c: n=945, avg mid 0.25, actual yes 0.242
    - mid 30-40c: n=1018, avg mid 0.35, actual yes 0.327
    - mid 40-50c: n=1000, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1042, avg mid 0.55, actual yes 0.54
    - mid 60-70c: n=1004, avg mid 0.651, actual yes 0.631
    - mid 70-80c: n=918, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=688, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=311, avg mid 0.933, actual yes 0.961
- 5m_left: n=7973, Brier 0.1287, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1657, avg mid 0.041, actual yes 0.042
    - mid 10-20c: n=789, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=641, avg mid 0.248, actual yes 0.218
    - mid 30-40c: n=518, avg mid 0.35, actual yes 0.344
    - mid 40-50c: n=482, avg mid 0.45, actual yes 0.471
    - mid 50-60c: n=483, avg mid 0.551, actual yes 0.532
    - mid 60-70c: n=499, avg mid 0.65, actual yes 0.593
    - mid 70-80c: n=583, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=734, avg mid 0.854, actual yes 0.831
    - mid 90-100c: n=1587, avg mid 0.96, actual yes 0.962
- 2m_left: n=7334, Brier 0.0756, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2610, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=414, avg mid 0.146, actual yes 0.155
    - mid 20-30c: n=302, avg mid 0.249, actual yes 0.288
    - mid 30-40c: n=231, avg mid 0.347, actual yes 0.329
    - mid 40-50c: n=258, avg mid 0.449, actual yes 0.438
    - mid 50-60c: n=224, avg mid 0.549, actual yes 0.478
    - mid 60-70c: n=253, avg mid 0.651, actual yes 0.672
    - mid 70-80c: n=272, avg mid 0.748, actual yes 0.732
    - mid 80-90c: n=383, avg mid 0.854, actual yes 0.833
    - mid 90-100c: n=2387, avg mid 0.978, actual yes 0.982
