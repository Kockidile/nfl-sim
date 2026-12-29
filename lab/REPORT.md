# BTC lab data report

Coverage: 2025-12-04 to 2026-12-29, 391 days, 562,881 Coinbase minutes, 8,910 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.97, 95th pct $19.01, mean signed $2.03.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8910 windows; within $25 of the strike: 0.8897 of 1895.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8910, Brier 0.1898, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=330, avg mid 0.068, actual yes 0.042
    - mid 10-20c: n=833, avg mid 0.152, actual yes 0.149
    - mid 20-30c: n=1040, avg mid 0.251, actual yes 0.24
    - mid 30-40c: n=1154, avg mid 0.35, actual yes 0.322
    - mid 40-50c: n=1125, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1152, avg mid 0.55, actual yes 0.548
    - mid 60-70c: n=1143, avg mid 0.651, actual yes 0.647
    - mid 70-80c: n=1015, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=769, avg mid 0.847, actual yes 0.826
    - mid 90-100c: n=349, avg mid 0.932, actual yes 0.957
- 5m_left: n=8910, Brier 0.128, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1838, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=879, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=720, avg mid 0.249, actual yes 0.219
    - mid 30-40c: n=582, avg mid 0.35, actual yes 0.352
    - mid 40-50c: n=541, avg mid 0.449, actual yes 0.455
    - mid 50-60c: n=532, avg mid 0.551, actual yes 0.549
    - mid 60-70c: n=559, avg mid 0.65, actual yes 0.587
    - mid 70-80c: n=656, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=829, avg mid 0.853, actual yes 0.836
    - mid 90-100c: n=1774, avg mid 0.96, actual yes 0.964
- 2m_left: n=8212, Brier 0.0758, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2886, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=464, avg mid 0.146, actual yes 0.166
    - mid 20-30c: n=340, avg mid 0.248, actual yes 0.279
    - mid 30-40c: n=268, avg mid 0.347, actual yes 0.31
    - mid 40-50c: n=287, avg mid 0.449, actual yes 0.422
    - mid 50-60c: n=246, avg mid 0.549, actual yes 0.488
    - mid 60-70c: n=275, avg mid 0.651, actual yes 0.665
    - mid 70-80c: n=312, avg mid 0.748, actual yes 0.734
    - mid 80-90c: n=453, avg mid 0.854, actual yes 0.839
    - mid 90-100c: n=2681, avg mid 0.978, actual yes 0.982
