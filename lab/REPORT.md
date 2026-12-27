# BTC lab data report

Coverage: 2025-12-04 to 2026-12-27, 389 days, 560,098 Coinbase minutes, 8,724 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.01, 95th pct $19.08, mean signed $2.05.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8724 windows; within $25 of the strike: 0.8902 of 1849.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8724, Brier 0.19, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=325, avg mid 0.069, actual yes 0.043
    - mid 10-20c: n=815, avg mid 0.152, actual yes 0.148
    - mid 20-30c: n=1015, avg mid 0.251, actual yes 0.243
    - mid 30-40c: n=1124, avg mid 0.35, actual yes 0.321
    - mid 40-50c: n=1101, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1135, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1119, avg mid 0.651, actual yes 0.646
    - mid 70-80c: n=998, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=753, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=339, avg mid 0.933, actual yes 0.959
- 5m_left: n=8724, Brier 0.1284, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1803, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=861, avg mid 0.147, actual yes 0.168
    - mid 20-30c: n=699, avg mid 0.249, actual yes 0.223
    - mid 30-40c: n=568, avg mid 0.35, actual yes 0.349
    - mid 40-50c: n=528, avg mid 0.449, actual yes 0.458
    - mid 50-60c: n=525, avg mid 0.551, actual yes 0.547
    - mid 60-70c: n=548, avg mid 0.65, actual yes 0.588
    - mid 70-80c: n=639, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=815, avg mid 0.853, actual yes 0.834
    - mid 90-100c: n=1738, avg mid 0.96, actual yes 0.964
- 2m_left: n=8039, Brier 0.0759, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2833, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=452, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=333, avg mid 0.249, actual yes 0.279
    - mid 30-40c: n=260, avg mid 0.347, actual yes 0.315
    - mid 40-50c: n=281, avg mid 0.449, actual yes 0.431
    - mid 50-60c: n=237, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=273, avg mid 0.651, actual yes 0.663
    - mid 70-80c: n=304, avg mid 0.749, actual yes 0.73
    - mid 80-90c: n=437, avg mid 0.854, actual yes 0.835
    - mid 90-100c: n=2629, avg mid 0.978, actual yes 0.982
