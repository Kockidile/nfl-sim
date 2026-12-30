# BTC lab data report

Coverage: 2025-12-04 to 2026-12-30, 392 days, 563,614 Coinbase minutes, 8,959 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.96, 95th pct $18.97, mean signed $2.01.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8959 windows; within $25 of the strike: 0.8898 of 1906.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8959, Brier 0.1897, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=335, avg mid 0.068, actual yes 0.042
    - mid 10-20c: n=840, avg mid 0.151, actual yes 0.149
    - mid 20-30c: n=1049, avg mid 0.251, actual yes 0.242
    - mid 30-40c: n=1156, avg mid 0.35, actual yes 0.324
    - mid 40-50c: n=1128, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1158, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1152, avg mid 0.651, actual yes 0.648
    - mid 70-80c: n=1017, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=771, avg mid 0.847, actual yes 0.826
    - mid 90-100c: n=353, avg mid 0.933, actual yes 0.958
- 5m_left: n=8959, Brier 0.1277, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1849, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=885, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=722, avg mid 0.249, actual yes 0.219
    - mid 30-40c: n=589, avg mid 0.35, actual yes 0.355
    - mid 40-50c: n=541, avg mid 0.449, actual yes 0.455
    - mid 50-60c: n=535, avg mid 0.551, actual yes 0.551
    - mid 60-70c: n=560, avg mid 0.65, actual yes 0.588
    - mid 70-80c: n=661, avg mid 0.751, actual yes 0.755
    - mid 80-90c: n=831, avg mid 0.853, actual yes 0.836
    - mid 90-100c: n=1786, avg mid 0.96, actual yes 0.965
- 2m_left: n=8257, Brier 0.0757, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2899, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=467, avg mid 0.146, actual yes 0.165
    - mid 20-30c: n=341, avg mid 0.248, actual yes 0.279
    - mid 30-40c: n=271, avg mid 0.347, actual yes 0.31
    - mid 40-50c: n=289, avg mid 0.449, actual yes 0.422
    - mid 50-60c: n=248, avg mid 0.549, actual yes 0.492
    - mid 60-70c: n=276, avg mid 0.651, actual yes 0.667
    - mid 70-80c: n=315, avg mid 0.748, actual yes 0.737
    - mid 80-90c: n=454, avg mid 0.854, actual yes 0.839
    - mid 90-100c: n=2697, avg mid 0.978, actual yes 0.982
