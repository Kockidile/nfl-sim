# BTC lab data report

Coverage: 2025-12-04 to 2026-12-03, 365 days, 525,096 Coinbase minutes, 6,415 settled Kalshi markets.
Incomplete full days: 305.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.24, 95th pct $18.85, mean signed $3.06.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9737 of 6415 windows; within $25 of the strike: 0.8828 of 1416.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6415, Brier 0.1907, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=249, avg mid 0.07, actual yes 0.04
    - mid 10-20c: n=628, avg mid 0.151, actual yes 0.142
    - mid 20-30c: n=760, avg mid 0.251, actual yes 0.254
    - mid 30-40c: n=781, avg mid 0.35, actual yes 0.33
    - mid 40-50c: n=782, avg mid 0.451, actual yes 0.43
    - mid 50-60c: n=832, avg mid 0.549, actual yes 0.537
    - mid 60-70c: n=792, avg mid 0.651, actual yes 0.628
    - mid 70-80c: n=759, avg mid 0.752, actual yes 0.75
    - mid 80-90c: n=578, avg mid 0.848, actual yes 0.815
    - mid 90-100c: n=254, avg mid 0.933, actual yes 0.961
- 5m_left: n=6415, Brier 0.1291, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1346, avg mid 0.042, actual yes 0.043
    - mid 10-20c: n=620, avg mid 0.148, actual yes 0.169
    - mid 20-30c: n=510, avg mid 0.248, actual yes 0.225
    - mid 30-40c: n=415, avg mid 0.349, actual yes 0.33
    - mid 40-50c: n=404, avg mid 0.449, actual yes 0.468
    - mid 50-60c: n=386, avg mid 0.55, actual yes 0.534
    - mid 60-70c: n=395, avg mid 0.65, actual yes 0.587
    - mid 70-80c: n=452, avg mid 0.75, actual yes 0.743
    - mid 80-90c: n=590, avg mid 0.853, actual yes 0.829
    - mid 90-100c: n=1297, avg mid 0.959, actual yes 0.961
- 2m_left: n=5881, Brier 0.0768, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2084, avg mid 0.022, actual yes 0.026
    - mid 10-20c: n=335, avg mid 0.146, actual yes 0.146
    - mid 20-30c: n=246, avg mid 0.248, actual yes 0.305
    - mid 30-40c: n=186, avg mid 0.349, actual yes 0.328
    - mid 40-50c: n=205, avg mid 0.45, actual yes 0.449
    - mid 50-60c: n=184, avg mid 0.549, actual yes 0.478
    - mid 60-70c: n=207, avg mid 0.653, actual yes 0.671
    - mid 70-80c: n=213, avg mid 0.747, actual yes 0.723
    - mid 80-90c: n=306, avg mid 0.855, actual yes 0.833
    - mid 90-100c: n=1915, avg mid 0.978, actual yes 0.98
