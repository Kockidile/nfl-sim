# BTC lab data report

Coverage: 2025-12-04 to 2026-12-17, 379 days, 544,764 Coinbase minutes, 7,718 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.2, 95th pct $19.51, mean signed $2.54.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 7718 windows; within $25 of the strike: 0.8878 of 1622.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7718, Brier 0.1903, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=293, avg mid 0.069, actual yes 0.048
    - mid 10-20c: n=727, avg mid 0.152, actual yes 0.142
    - mid 20-30c: n=922, avg mid 0.25, actual yes 0.246
    - mid 30-40c: n=980, avg mid 0.349, actual yes 0.328
    - mid 40-50c: n=968, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=998, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=971, avg mid 0.651, actual yes 0.633
    - mid 70-80c: n=893, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=669, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=297, avg mid 0.933, actual yes 0.963
- 5m_left: n=7718, Brier 0.1288, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1607, avg mid 0.042, actual yes 0.041
    - mid 10-20c: n=768, avg mid 0.147, actual yes 0.169
    - mid 20-30c: n=619, avg mid 0.248, actual yes 0.221
    - mid 30-40c: n=499, avg mid 0.35, actual yes 0.341
    - mid 40-50c: n=469, avg mid 0.45, actual yes 0.471
    - mid 50-60c: n=461, avg mid 0.551, actual yes 0.531
    - mid 60-70c: n=483, avg mid 0.65, actual yes 0.594
    - mid 70-80c: n=561, avg mid 0.751, actual yes 0.749
    - mid 80-90c: n=716, avg mid 0.854, actual yes 0.831
    - mid 90-100c: n=1535, avg mid 0.96, actual yes 0.962
- 2m_left: n=7098, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2532, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=398, avg mid 0.146, actual yes 0.156
    - mid 20-30c: n=286, avg mid 0.248, actual yes 0.283
    - mid 30-40c: n=224, avg mid 0.347, actual yes 0.33
    - mid 40-50c: n=245, avg mid 0.449, actual yes 0.429
    - mid 50-60c: n=220, avg mid 0.549, actual yes 0.473
    - mid 60-70c: n=247, avg mid 0.652, actual yes 0.68
    - mid 70-80c: n=261, avg mid 0.749, actual yes 0.732
    - mid 80-90c: n=369, avg mid 0.854, actual yes 0.837
    - mid 90-100c: n=2316, avg mid 0.978, actual yes 0.981
