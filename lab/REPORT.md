# BTC lab data report

Coverage: 2025-12-04 to 2026-12-09, 371 days, 532,966 Coinbase minutes, 6,940 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.29, 95th pct $19.9, mean signed $2.98.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9749 of 6940 windows; within $25 of the strike: 0.8835 of 1468.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6940, Brier 0.1908, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=267, avg mid 0.07, actual yes 0.049
    - mid 10-20c: n=672, avg mid 0.152, actual yes 0.14
    - mid 20-30c: n=833, avg mid 0.251, actual yes 0.255
    - mid 30-40c: n=865, avg mid 0.35, actual yes 0.332
    - mid 40-50c: n=849, avg mid 0.451, actual yes 0.425
    - mid 50-60c: n=904, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=853, avg mid 0.651, actual yes 0.625
    - mid 70-80c: n=807, avg mid 0.752, actual yes 0.75
    - mid 80-90c: n=618, avg mid 0.848, actual yes 0.822
    - mid 90-100c: n=272, avg mid 0.933, actual yes 0.96
- 5m_left: n=6940, Brier 0.129, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1467, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=687, avg mid 0.147, actual yes 0.179
    - mid 20-30c: n=558, avg mid 0.248, actual yes 0.226
    - mid 30-40c: n=440, avg mid 0.349, actual yes 0.332
    - mid 40-50c: n=437, avg mid 0.45, actual yes 0.471
    - mid 50-60c: n=412, avg mid 0.55, actual yes 0.532
    - mid 60-70c: n=425, avg mid 0.65, actual yes 0.595
    - mid 70-80c: n=494, avg mid 0.751, actual yes 0.743
    - mid 80-90c: n=632, avg mid 0.853, actual yes 0.831
    - mid 90-100c: n=1388, avg mid 0.96, actual yes 0.963
- 2m_left: n=6380, Brier 0.075, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2294, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=356, avg mid 0.146, actual yes 0.152
    - mid 20-30c: n=260, avg mid 0.248, actual yes 0.296
    - mid 30-40c: n=196, avg mid 0.348, actual yes 0.332
    - mid 40-50c: n=221, avg mid 0.449, actual yes 0.443
    - mid 50-60c: n=195, avg mid 0.55, actual yes 0.482
    - mid 60-70c: n=220, avg mid 0.652, actual yes 0.677
    - mid 70-80c: n=223, avg mid 0.748, actual yes 0.722
    - mid 80-90c: n=333, avg mid 0.854, actual yes 0.838
    - mid 90-100c: n=2082, avg mid 0.978, actual yes 0.981
