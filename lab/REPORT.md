# BTC lab data report

Coverage: 2025-12-04 to 2026-12-14, 376 days, 541,375 Coinbase minutes, 7,492 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.2, 95th pct $19.55, mean signed $2.6.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9754 of 7492 windows; within $25 of the strike: 0.8862 of 1591.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7492, Brier 0.1906, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=284, avg mid 0.069, actual yes 0.049
    - mid 10-20c: n=700, avg mid 0.152, actual yes 0.141
    - mid 20-30c: n=897, avg mid 0.25, actual yes 0.246
    - mid 30-40c: n=947, avg mid 0.349, actual yes 0.331
    - mid 40-50c: n=941, avg mid 0.451, actual yes 0.427
    - mid 50-60c: n=979, avg mid 0.549, actual yes 0.542
    - mid 60-70c: n=938, avg mid 0.651, actual yes 0.633
    - mid 70-80c: n=864, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=655, avg mid 0.848, actual yes 0.826
    - mid 90-100c: n=287, avg mid 0.932, actual yes 0.962
- 5m_left: n=7492, Brier 0.1291, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1560, avg mid 0.042, actual yes 0.041
    - mid 10-20c: n=741, avg mid 0.147, actual yes 0.174
    - mid 20-30c: n=604, avg mid 0.248, actual yes 0.222
    - mid 30-40c: n=484, avg mid 0.35, actual yes 0.337
    - mid 40-50c: n=462, avg mid 0.45, actual yes 0.47
    - mid 50-60c: n=447, avg mid 0.551, actual yes 0.537
    - mid 60-70c: n=464, avg mid 0.65, actual yes 0.593
    - mid 70-80c: n=545, avg mid 0.751, actual yes 0.749
    - mid 80-90c: n=698, avg mid 0.853, actual yes 0.83
    - mid 90-100c: n=1487, avg mid 0.96, actual yes 0.962
- 2m_left: n=6898, Brier 0.0751, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2464, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=384, avg mid 0.146, actual yes 0.156
    - mid 20-30c: n=277, avg mid 0.248, actual yes 0.289
    - mid 30-40c: n=218, avg mid 0.347, actual yes 0.335
    - mid 40-50c: n=240, avg mid 0.449, actual yes 0.433
    - mid 50-60c: n=214, avg mid 0.55, actual yes 0.477
    - mid 60-70c: n=236, avg mid 0.652, actual yes 0.678
    - mid 70-80c: n=251, avg mid 0.749, actual yes 0.725
    - mid 80-90c: n=361, avg mid 0.853, actual yes 0.839
    - mid 90-100c: n=2253, avg mid 0.978, actual yes 0.981
