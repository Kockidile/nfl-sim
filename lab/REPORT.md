# BTC lab data report

Coverage: 2025-12-04 to 2026-12-07, 369 days, 530,863 Coinbase minutes, 6,799 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.3, 95th pct $19.94, mean signed $3.03.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9748 of 6799 windows; within $25 of the strike: 0.8835 of 1442.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6799, Brier 0.1902, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=264, avg mid 0.07, actual yes 0.045
    - mid 10-20c: n=668, avg mid 0.152, actual yes 0.139
    - mid 20-30c: n=814, avg mid 0.251, actual yes 0.256
    - mid 30-40c: n=844, avg mid 0.35, actual yes 0.332
    - mid 40-50c: n=821, avg mid 0.451, actual yes 0.424
    - mid 50-60c: n=879, avg mid 0.549, actual yes 0.54
    - mid 60-70c: n=829, avg mid 0.651, actual yes 0.627
    - mid 70-80c: n=802, avg mid 0.752, actual yes 0.749
    - mid 80-90c: n=613, avg mid 0.848, actual yes 0.822
    - mid 90-100c: n=265, avg mid 0.933, actual yes 0.962
- 5m_left: n=6799, Brier 0.1284, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1443, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=666, avg mid 0.148, actual yes 0.174
    - mid 20-30c: n=549, avg mid 0.247, actual yes 0.224
    - mid 30-40c: n=430, avg mid 0.349, actual yes 0.34
    - mid 40-50c: n=425, avg mid 0.45, actual yes 0.466
    - mid 50-60c: n=404, avg mid 0.551, actual yes 0.535
    - mid 60-70c: n=415, avg mid 0.65, actual yes 0.593
    - mid 70-80c: n=480, avg mid 0.75, actual yes 0.746
    - mid 80-90c: n=624, avg mid 0.853, actual yes 0.833
    - mid 90-100c: n=1363, avg mid 0.96, actual yes 0.963
- 2m_left: n=6251, Brier 0.0749, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2249, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=345, avg mid 0.147, actual yes 0.142
    - mid 20-30c: n=251, avg mid 0.248, actual yes 0.303
    - mid 30-40c: n=195, avg mid 0.348, actual yes 0.333
    - mid 40-50c: n=218, avg mid 0.45, actual yes 0.445
    - mid 50-60c: n=190, avg mid 0.549, actual yes 0.479
    - mid 60-70c: n=215, avg mid 0.653, actual yes 0.679
    - mid 70-80c: n=218, avg mid 0.748, actual yes 0.725
    - mid 80-90c: n=324, avg mid 0.854, actual yes 0.833
    - mid 90-100c: n=2046, avg mid 0.978, actual yes 0.981
