# BTC lab data report

Coverage: 2025-12-04 to 2026-12-05, 367 days, 527,910 Coinbase minutes, 6,603 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.3, 95th pct $19.71, mean signed $3.1.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9744 of 6603 windows; within $25 of the strike: 0.8836 of 1426.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6603, Brier 0.1904, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=258, avg mid 0.07, actual yes 0.043
    - mid 10-20c: n=649, avg mid 0.151, actual yes 0.142
    - mid 20-30c: n=786, avg mid 0.251, actual yes 0.253
    - mid 30-40c: n=816, avg mid 0.35, actual yes 0.327
    - mid 40-50c: n=804, avg mid 0.451, actual yes 0.423
    - mid 50-60c: n=851, avg mid 0.549, actual yes 0.539
    - mid 60-70c: n=811, avg mid 0.651, actual yes 0.624
    - mid 70-80c: n=778, avg mid 0.752, actual yes 0.748
    - mid 80-90c: n=591, avg mid 0.848, actual yes 0.819
    - mid 90-100c: n=259, avg mid 0.933, actual yes 0.961
- 5m_left: n=6603, Brier 0.1282, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1404, avg mid 0.042, actual yes 0.043
    - mid 10-20c: n=643, avg mid 0.148, actual yes 0.168
    - mid 20-30c: n=532, avg mid 0.247, actual yes 0.224
    - mid 30-40c: n=422, avg mid 0.349, actual yes 0.334
    - mid 40-50c: n=413, avg mid 0.45, actual yes 0.465
    - mid 50-60c: n=392, avg mid 0.55, actual yes 0.531
    - mid 60-70c: n=402, avg mid 0.65, actual yes 0.592
    - mid 70-80c: n=463, avg mid 0.75, actual yes 0.741
    - mid 80-90c: n=604, avg mid 0.853, actual yes 0.831
    - mid 90-100c: n=1328, avg mid 0.96, actual yes 0.962
- 2m_left: n=6064, Brier 0.0756, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2178, avg mid 0.022, actual yes 0.025
    - mid 10-20c: n=340, avg mid 0.147, actual yes 0.144
    - mid 20-30c: n=248, avg mid 0.248, actual yes 0.306
    - mid 30-40c: n=190, avg mid 0.348, actual yes 0.326
    - mid 40-50c: n=209, avg mid 0.45, actual yes 0.44
    - mid 50-60c: n=189, avg mid 0.549, actual yes 0.481
    - mid 60-70c: n=212, avg mid 0.653, actual yes 0.675
    - mid 70-80c: n=216, avg mid 0.747, actual yes 0.722
    - mid 80-90c: n=312, avg mid 0.855, actual yes 0.833
    - mid 90-100c: n=1970, avg mid 0.978, actual yes 0.981
