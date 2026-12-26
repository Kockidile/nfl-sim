# BTC lab data report

Coverage: 2025-12-04 to 2026-12-26, 388 days, 558,706 Coinbase minutes, 8,632 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.03, 95th pct $19.14, mean signed $2.1.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8632 windows; within $25 of the strike: 0.8897 of 1823.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8632, Brier 0.1899, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=322, avg mid 0.069, actual yes 0.043
    - mid 10-20c: n=807, avg mid 0.152, actual yes 0.146
    - mid 20-30c: n=1001, avg mid 0.251, actual yes 0.245
    - mid 30-40c: n=1112, avg mid 0.35, actual yes 0.322
    - mid 40-50c: n=1092, avg mid 0.452, actual yes 0.429
    - mid 50-60c: n=1121, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1101, avg mid 0.651, actual yes 0.642
    - mid 70-80c: n=994, avg mid 0.751, actual yes 0.754
    - mid 80-90c: n=745, avg mid 0.848, actual yes 0.824
    - mid 90-100c: n=337, avg mid 0.933, actual yes 0.961
- 5m_left: n=8632, Brier 0.1286, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1787, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=849, avg mid 0.147, actual yes 0.168
    - mid 20-30c: n=693, avg mid 0.249, actual yes 0.225
    - mid 30-40c: n=557, avg mid 0.35, actual yes 0.345
    - mid 40-50c: n=526, avg mid 0.449, actual yes 0.458
    - mid 50-60c: n=521, avg mid 0.551, actual yes 0.547
    - mid 60-70c: n=543, avg mid 0.65, actual yes 0.587
    - mid 70-80c: n=627, avg mid 0.751, actual yes 0.748
    - mid 80-90c: n=806, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1723, avg mid 0.96, actual yes 0.963
- 2m_left: n=7949, Brier 0.0754, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2800, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=447, avg mid 0.146, actual yes 0.163
    - mid 20-30c: n=328, avg mid 0.249, actual yes 0.277
    - mid 30-40c: n=259, avg mid 0.347, actual yes 0.313
    - mid 40-50c: n=280, avg mid 0.449, actual yes 0.432
    - mid 50-60c: n=237, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=272, avg mid 0.651, actual yes 0.665
    - mid 70-80c: n=296, avg mid 0.748, actual yes 0.73
    - mid 80-90c: n=431, avg mid 0.854, actual yes 0.84
    - mid 90-100c: n=2599, avg mid 0.978, actual yes 0.982
