# BTC lab data report

Coverage: 2025-12-04 to 2026-12-27, 389 days, 559,081 Coinbase minutes, 8,657 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.02, 95th pct $19.12, mean signed $2.08.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9761 of 8657 windows; within $25 of the strike: 0.8903 of 1832.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8657, Brier 0.19, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=322, avg mid 0.069, actual yes 0.043
    - mid 10-20c: n=808, avg mid 0.152, actual yes 0.147
    - mid 20-30c: n=1008, avg mid 0.251, actual yes 0.244
    - mid 30-40c: n=1114, avg mid 0.35, actual yes 0.321
    - mid 40-50c: n=1094, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1129, avg mid 0.55, actual yes 0.546
    - mid 60-70c: n=1103, avg mid 0.651, actual yes 0.643
    - mid 70-80c: n=994, avg mid 0.751, actual yes 0.754
    - mid 80-90c: n=747, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=338, avg mid 0.933, actual yes 0.959
- 5m_left: n=8657, Brier 0.1285, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1788, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=854, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=697, avg mid 0.249, actual yes 0.224
    - mid 30-40c: n=562, avg mid 0.35, actual yes 0.345
    - mid 40-50c: n=527, avg mid 0.449, actual yes 0.459
    - mid 50-60c: n=522, avg mid 0.551, actual yes 0.546
    - mid 60-70c: n=546, avg mid 0.65, actual yes 0.59
    - mid 70-80c: n=628, avg mid 0.751, actual yes 0.748
    - mid 80-90c: n=808, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1725, avg mid 0.96, actual yes 0.963
- 2m_left: n=7974, Brier 0.0755, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2808, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=451, avg mid 0.147, actual yes 0.164
    - mid 20-30c: n=329, avg mid 0.249, actual yes 0.277
    - mid 30-40c: n=260, avg mid 0.347, actual yes 0.315
    - mid 40-50c: n=280, avg mid 0.449, actual yes 0.432
    - mid 50-60c: n=237, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=272, avg mid 0.651, actual yes 0.665
    - mid 70-80c: n=298, avg mid 0.749, actual yes 0.728
    - mid 80-90c: n=433, avg mid 0.854, actual yes 0.838
    - mid 90-100c: n=2606, avg mid 0.978, actual yes 0.982
