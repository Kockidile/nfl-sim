# BTC lab data report

Coverage: 2025-12-04 to 2026-12-06, 368 days, 529,797 Coinbase minutes, 6,728 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.3, 95th pct $19.86, mean signed $3.04.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9747 of 6728 windows; within $25 of the strike: 0.8839 of 1439.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6728, Brier 0.1904, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=264, avg mid 0.07, actual yes 0.045
    - mid 10-20c: n=659, avg mid 0.152, actual yes 0.141
    - mid 20-30c: n=806, avg mid 0.251, actual yes 0.254
    - mid 30-40c: n=834, avg mid 0.35, actual yes 0.332
    - mid 40-50c: n=812, avg mid 0.451, actual yes 0.424
    - mid 50-60c: n=868, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=822, avg mid 0.651, actual yes 0.625
    - mid 70-80c: n=795, avg mid 0.752, actual yes 0.748
    - mid 80-90c: n=605, avg mid 0.848, actual yes 0.82
    - mid 90-100c: n=263, avg mid 0.933, actual yes 0.962
- 5m_left: n=6728, Brier 0.1281, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1431, avg mid 0.042, actual yes 0.043
    - mid 10-20c: n=657, avg mid 0.148, actual yes 0.172
    - mid 20-30c: n=546, avg mid 0.247, actual yes 0.225
    - mid 30-40c: n=424, avg mid 0.349, actual yes 0.335
    - mid 40-50c: n=418, avg mid 0.45, actual yes 0.464
    - mid 50-60c: n=399, avg mid 0.55, actual yes 0.536
    - mid 60-70c: n=408, avg mid 0.65, actual yes 0.593
    - mid 70-80c: n=473, avg mid 0.75, actual yes 0.744
    - mid 80-90c: n=619, avg mid 0.853, actual yes 0.834
    - mid 90-100c: n=1353, avg mid 0.96, actual yes 0.962
- 2m_left: n=6183, Brier 0.0753, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2221, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=344, avg mid 0.147, actual yes 0.142
    - mid 20-30c: n=249, avg mid 0.248, actual yes 0.305
    - mid 30-40c: n=194, avg mid 0.348, actual yes 0.335
    - mid 40-50c: n=216, avg mid 0.45, actual yes 0.444
    - mid 50-60c: n=190, avg mid 0.549, actual yes 0.479
    - mid 60-70c: n=214, avg mid 0.653, actual yes 0.678
    - mid 70-80c: n=217, avg mid 0.748, actual yes 0.724
    - mid 80-90c: n=321, avg mid 0.854, actual yes 0.835
    - mid 90-100c: n=2017, avg mid 0.978, actual yes 0.981
