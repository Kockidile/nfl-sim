# BTC lab data report

Coverage: 2025-12-04 to 2026-12-27, 389 days, 559,537 Coinbase minutes, 8,687 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.02, 95th pct $19.08, mean signed $2.08.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9761 of 8687 windows; within $25 of the strike: 0.8904 of 1843.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8687, Brier 0.1901, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=323, avg mid 0.069, actual yes 0.043
    - mid 10-20c: n=812, avg mid 0.152, actual yes 0.149
    - mid 20-30c: n=1011, avg mid 0.251, actual yes 0.244
    - mid 30-40c: n=1120, avg mid 0.35, actual yes 0.321
    - mid 40-50c: n=1096, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1134, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1107, avg mid 0.651, actual yes 0.644
    - mid 70-80c: n=995, avg mid 0.751, actual yes 0.754
    - mid 80-90c: n=750, avg mid 0.848, actual yes 0.824
    - mid 90-100c: n=339, avg mid 0.933, actual yes 0.959
- 5m_left: n=8687, Brier 0.1287, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1792, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=857, avg mid 0.147, actual yes 0.168
    - mid 20-30c: n=698, avg mid 0.249, actual yes 0.223
    - mid 30-40c: n=567, avg mid 0.35, actual yes 0.349
    - mid 40-50c: n=527, avg mid 0.449, actual yes 0.459
    - mid 50-60c: n=524, avg mid 0.551, actual yes 0.546
    - mid 60-70c: n=547, avg mid 0.65, actual yes 0.589
    - mid 70-80c: n=631, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=813, avg mid 0.853, actual yes 0.834
    - mid 90-100c: n=1731, avg mid 0.96, actual yes 0.964
- 2m_left: n=8004, Brier 0.0759, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2819, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=452, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=330, avg mid 0.249, actual yes 0.276
    - mid 30-40c: n=260, avg mid 0.347, actual yes 0.315
    - mid 40-50c: n=281, avg mid 0.449, actual yes 0.431
    - mid 50-60c: n=237, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=273, avg mid 0.651, actual yes 0.663
    - mid 70-80c: n=302, avg mid 0.749, actual yes 0.728
    - mid 80-90c: n=434, avg mid 0.854, actual yes 0.839
    - mid 90-100c: n=2616, avg mid 0.978, actual yes 0.982
