# BTC lab data report

Coverage: 2025-12-04 to 2026-12-05, 367 days, 527,312 Coinbase minutes, 6,563 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.29, 95th pct $19.56, mean signed $3.09.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9742 of 6563 windows; within $25 of the strike: 0.8834 of 1424.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6563, Brier 0.1903, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=254, avg mid 0.07, actual yes 0.039
    - mid 10-20c: n=644, avg mid 0.151, actual yes 0.141
    - mid 20-30c: n=780, avg mid 0.251, actual yes 0.251
    - mid 30-40c: n=810, avg mid 0.35, actual yes 0.327
    - mid 40-50c: n=801, avg mid 0.451, actual yes 0.424
    - mid 50-60c: n=847, avg mid 0.549, actual yes 0.537
    - mid 60-70c: n=808, avg mid 0.651, actual yes 0.625
    - mid 70-80c: n=772, avg mid 0.752, actual yes 0.747
    - mid 80-90c: n=589, avg mid 0.848, actual yes 0.818
    - mid 90-100c: n=258, avg mid 0.933, actual yes 0.961
- 5m_left: n=6563, Brier 0.1282, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1391, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=641, avg mid 0.148, actual yes 0.168
    - mid 20-30c: n=524, avg mid 0.247, actual yes 0.219
    - mid 30-40c: n=420, avg mid 0.349, actual yes 0.331
    - mid 40-50c: n=413, avg mid 0.45, actual yes 0.465
    - mid 50-60c: n=390, avg mid 0.55, actual yes 0.533
    - mid 60-70c: n=401, avg mid 0.65, actual yes 0.591
    - mid 70-80c: n=462, avg mid 0.75, actual yes 0.74
    - mid 80-90c: n=604, avg mid 0.853, actual yes 0.831
    - mid 90-100c: n=1317, avg mid 0.96, actual yes 0.962
- 2m_left: n=6025, Brier 0.0758, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2159, avg mid 0.022, actual yes 0.025
    - mid 10-20c: n=339, avg mid 0.147, actual yes 0.145
    - mid 20-30c: n=247, avg mid 0.248, actual yes 0.304
    - mid 30-40c: n=188, avg mid 0.349, actual yes 0.324
    - mid 40-50c: n=209, avg mid 0.45, actual yes 0.44
    - mid 50-60c: n=188, avg mid 0.549, actual yes 0.479
    - mid 60-70c: n=212, avg mid 0.653, actual yes 0.675
    - mid 70-80c: n=216, avg mid 0.747, actual yes 0.722
    - mid 80-90c: n=310, avg mid 0.854, actual yes 0.832
    - mid 90-100c: n=1957, avg mid 0.978, actual yes 0.981
