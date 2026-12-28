# BTC lab data report

Coverage: 2025-12-04 to 2026-12-28, 390 days, 560,874 Coinbase minutes, 8,776 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.0, 95th pct $19.08, mean signed $2.05.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9761 of 8776 windows; within $25 of the strike: 0.8904 of 1862.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8776, Brier 0.1899, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=328, avg mid 0.069, actual yes 0.043
    - mid 10-20c: n=820, avg mid 0.152, actual yes 0.149
    - mid 20-30c: n=1024, avg mid 0.251, actual yes 0.243
    - mid 30-40c: n=1133, avg mid 0.35, actual yes 0.321
    - mid 40-50c: n=1105, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1140, avg mid 0.55, actual yes 0.546
    - mid 60-70c: n=1125, avg mid 0.651, actual yes 0.647
    - mid 70-80c: n=1000, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=758, avg mid 0.847, actual yes 0.826
    - mid 90-100c: n=343, avg mid 0.933, actual yes 0.956
- 5m_left: n=8776, Brier 0.1282, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1813, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=868, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=707, avg mid 0.249, actual yes 0.222
    - mid 30-40c: n=571, avg mid 0.35, actual yes 0.349
    - mid 40-50c: n=528, avg mid 0.449, actual yes 0.458
    - mid 50-60c: n=527, avg mid 0.551, actual yes 0.548
    - mid 60-70c: n=549, avg mid 0.65, actual yes 0.587
    - mid 70-80c: n=643, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=821, avg mid 0.853, actual yes 0.834
    - mid 90-100c: n=1749, avg mid 0.96, actual yes 0.964
- 2m_left: n=8087, Brier 0.0758, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2850, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=458, avg mid 0.146, actual yes 0.166
    - mid 20-30c: n=333, avg mid 0.249, actual yes 0.279
    - mid 30-40c: n=264, avg mid 0.347, actual yes 0.311
    - mid 40-50c: n=282, avg mid 0.449, actual yes 0.429
    - mid 50-60c: n=238, avg mid 0.549, actual yes 0.487
    - mid 60-70c: n=273, avg mid 0.651, actual yes 0.663
    - mid 70-80c: n=305, avg mid 0.749, actual yes 0.731
    - mid 80-90c: n=443, avg mid 0.854, actual yes 0.837
    - mid 90-100c: n=2641, avg mid 0.978, actual yes 0.982
