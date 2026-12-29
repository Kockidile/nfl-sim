# BTC lab data report

Coverage: 2025-12-04 to 2026-12-29, 391 days, 562,423 Coinbase minutes, 8,879 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.98, 95th pct $19.02, mean signed $2.03.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8879 windows; within $25 of the strike: 0.8897 of 1885.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8879, Brier 0.1897, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=330, avg mid 0.068, actual yes 0.042
    - mid 10-20c: n=832, avg mid 0.152, actual yes 0.148
    - mid 20-30c: n=1037, avg mid 0.251, actual yes 0.241
    - mid 30-40c: n=1149, avg mid 0.35, actual yes 0.321
    - mid 40-50c: n=1120, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1149, avg mid 0.55, actual yes 0.548
    - mid 60-70c: n=1137, avg mid 0.651, actual yes 0.647
    - mid 70-80c: n=1011, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=767, avg mid 0.847, actual yes 0.827
    - mid 90-100c: n=347, avg mid 0.932, actual yes 0.957
- 5m_left: n=8879, Brier 0.1281, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1834, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=878, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=717, avg mid 0.249, actual yes 0.22
    - mid 30-40c: n=579, avg mid 0.35, actual yes 0.351
    - mid 40-50c: n=536, avg mid 0.449, actual yes 0.457
    - mid 50-60c: n=531, avg mid 0.551, actual yes 0.548
    - mid 60-70c: n=558, avg mid 0.65, actual yes 0.588
    - mid 70-80c: n=653, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=828, avg mid 0.853, actual yes 0.836
    - mid 90-100c: n=1765, avg mid 0.96, actual yes 0.964
- 2m_left: n=8183, Brier 0.0759, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2880, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=463, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=339, avg mid 0.248, actual yes 0.28
    - mid 30-40c: n=268, avg mid 0.347, actual yes 0.31
    - mid 40-50c: n=284, avg mid 0.449, actual yes 0.426
    - mid 50-60c: n=243, avg mid 0.55, actual yes 0.486
    - mid 60-70c: n=275, avg mid 0.651, actual yes 0.665
    - mid 70-80c: n=311, avg mid 0.749, actual yes 0.733
    - mid 80-90c: n=449, avg mid 0.854, actual yes 0.837
    - mid 90-100c: n=2671, avg mid 0.978, actual yes 0.982
