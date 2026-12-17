# BTC lab data report

Coverage: 2025-12-04 to 2026-12-17, 379 days, 544,378 Coinbase minutes, 7,692 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.21, 95th pct $19.54, mean signed $2.54.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 7692 windows; within $25 of the strike: 0.8874 of 1617.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7692, Brier 0.1904, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=292, avg mid 0.069, actual yes 0.048
    - mid 10-20c: n=723, avg mid 0.152, actual yes 0.141
    - mid 20-30c: n=919, avg mid 0.25, actual yes 0.246
    - mid 30-40c: n=976, avg mid 0.349, actual yes 0.329
    - mid 40-50c: n=964, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=997, avg mid 0.549, actual yes 0.542
    - mid 60-70c: n=969, avg mid 0.651, actual yes 0.634
    - mid 70-80c: n=889, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=667, avg mid 0.848, actual yes 0.826
    - mid 90-100c: n=296, avg mid 0.933, actual yes 0.963
- 5m_left: n=7692, Brier 0.129, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1602, avg mid 0.042, actual yes 0.041
    - mid 10-20c: n=765, avg mid 0.147, actual yes 0.17
    - mid 20-30c: n=617, avg mid 0.248, actual yes 0.222
    - mid 30-40c: n=497, avg mid 0.35, actual yes 0.34
    - mid 40-50c: n=469, avg mid 0.45, actual yes 0.471
    - mid 50-60c: n=459, avg mid 0.551, actual yes 0.534
    - mid 60-70c: n=480, avg mid 0.65, actual yes 0.594
    - mid 70-80c: n=561, avg mid 0.751, actual yes 0.749
    - mid 80-90c: n=715, avg mid 0.853, actual yes 0.831
    - mid 90-100c: n=1527, avg mid 0.96, actual yes 0.961
- 2m_left: n=7077, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2526, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=396, avg mid 0.146, actual yes 0.157
    - mid 20-30c: n=284, avg mid 0.248, actual yes 0.285
    - mid 30-40c: n=223, avg mid 0.347, actual yes 0.332
    - mid 40-50c: n=245, avg mid 0.449, actual yes 0.429
    - mid 50-60c: n=218, avg mid 0.549, actual yes 0.472
    - mid 60-70c: n=247, avg mid 0.652, actual yes 0.68
    - mid 70-80c: n=260, avg mid 0.749, actual yes 0.731
    - mid 80-90c: n=368, avg mid 0.853, actual yes 0.84
    - mid 90-100c: n=2310, avg mid 0.978, actual yes 0.981
