# BTC lab data report

Coverage: 2025-12-04 to 2026-12-08, 370 days, 531,671 Coinbase minutes, 6,853 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.3, 95th pct $19.9, mean signed $3.02.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9748 of 6853 windows; within $25 of the strike: 0.8828 of 1450.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6853, Brier 0.1904, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=264, avg mid 0.07, actual yes 0.045
    - mid 10-20c: n=669, avg mid 0.152, actual yes 0.139
    - mid 20-30c: n=822, avg mid 0.25, actual yes 0.255
    - mid 30-40c: n=852, avg mid 0.35, actual yes 0.333
    - mid 40-50c: n=832, avg mid 0.451, actual yes 0.425
    - mid 50-60c: n=890, avg mid 0.549, actual yes 0.54
    - mid 60-70c: n=837, avg mid 0.651, actual yes 0.627
    - mid 70-80c: n=805, avg mid 0.752, actual yes 0.75
    - mid 80-90c: n=614, avg mid 0.848, actual yes 0.822
    - mid 90-100c: n=268, avg mid 0.933, actual yes 0.959
- 5m_left: n=6853, Brier 0.1289, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1452, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=676, avg mid 0.147, actual yes 0.179
    - mid 20-30c: n=551, avg mid 0.248, actual yes 0.225
    - mid 30-40c: n=431, avg mid 0.349, actual yes 0.339
    - mid 40-50c: n=429, avg mid 0.45, actual yes 0.469
    - mid 50-60c: n=406, avg mid 0.551, actual yes 0.532
    - mid 60-70c: n=423, avg mid 0.65, actual yes 0.593
    - mid 70-80c: n=484, avg mid 0.75, actual yes 0.746
    - mid 80-90c: n=627, avg mid 0.853, actual yes 0.831
    - mid 90-100c: n=1374, avg mid 0.96, actual yes 0.963
- 2m_left: n=6299, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2263, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=349, avg mid 0.147, actual yes 0.149
    - mid 20-30c: n=254, avg mid 0.248, actual yes 0.303
    - mid 30-40c: n=195, avg mid 0.348, actual yes 0.333
    - mid 40-50c: n=219, avg mid 0.449, actual yes 0.443
    - mid 50-60c: n=193, avg mid 0.55, actual yes 0.482
    - mid 60-70c: n=215, avg mid 0.653, actual yes 0.679
    - mid 70-80c: n=221, avg mid 0.748, actual yes 0.719
    - mid 80-90c: n=329, avg mid 0.854, actual yes 0.836
    - mid 90-100c: n=2061, avg mid 0.978, actual yes 0.981
