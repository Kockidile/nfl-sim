# BTC lab data report

Coverage: 2025-12-04 to 2027-01-02, 395 days, 567,438 Coinbase minutes, 9,206 settled Kalshi markets.
Incomplete full days: 310.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.94, 95th pct $18.92, mean signed $2.02.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9757 of 9206 windows; within $25 of the strike: 0.8884 of 1953.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=9206, Brier 0.1895, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=344, avg mid 0.068, actual yes 0.044
    - mid 10-20c: n=852, avg mid 0.152, actual yes 0.148
    - mid 20-30c: n=1083, avg mid 0.251, actual yes 0.242
    - mid 30-40c: n=1197, avg mid 0.35, actual yes 0.324
    - mid 40-50c: n=1167, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1178, avg mid 0.55, actual yes 0.544
    - mid 60-70c: n=1183, avg mid 0.651, actual yes 0.648
    - mid 70-80c: n=1042, avg mid 0.751, actual yes 0.754
    - mid 80-90c: n=795, avg mid 0.847, actual yes 0.826
    - mid 90-100c: n=365, avg mid 0.933, actual yes 0.959
- 5m_left: n=9206, Brier 0.1271, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1906, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=910, avg mid 0.147, actual yes 0.165
    - mid 20-30c: n=732, avg mid 0.249, actual yes 0.219
    - mid 30-40c: n=615, avg mid 0.35, actual yes 0.348
    - mid 40-50c: n=552, avg mid 0.449, actual yes 0.455
    - mid 50-60c: n=548, avg mid 0.551, actual yes 0.553
    - mid 60-70c: n=578, avg mid 0.65, actual yes 0.59
    - mid 70-80c: n=671, avg mid 0.751, actual yes 0.759
    - mid 80-90c: n=854, avg mid 0.853, actual yes 0.837
    - mid 90-100c: n=1840, avg mid 0.96, actual yes 0.965
- 2m_left: n=8479, Brier 0.0753, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2985, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=480, avg mid 0.146, actual yes 0.169
    - mid 20-30c: n=351, avg mid 0.248, actual yes 0.276
    - mid 30-40c: n=277, avg mid 0.348, actual yes 0.303
    - mid 40-50c: n=296, avg mid 0.448, actual yes 0.419
    - mid 50-60c: n=252, avg mid 0.55, actual yes 0.488
    - mid 60-70c: n=279, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=324, avg mid 0.748, actual yes 0.741
    - mid 80-90c: n=463, avg mid 0.854, actual yes 0.84
    - mid 90-100c: n=2772, avg mid 0.978, actual yes 0.983
