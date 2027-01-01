# BTC lab data report

Coverage: 2025-12-04 to 2027-01-01, 394 days, 566,607 Coinbase minutes, 9,150 settled Kalshi markets.
Incomplete full days: 310.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.95, 95th pct $18.96, mean signed $2.02.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9755 of 9150 windows; within $25 of the strike: 0.8879 of 1945.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=9150, Brier 0.1896, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=341, avg mid 0.068, actual yes 0.044
    - mid 10-20c: n=849, avg mid 0.152, actual yes 0.148
    - mid 20-30c: n=1075, avg mid 0.251, actual yes 0.243
    - mid 30-40c: n=1187, avg mid 0.35, actual yes 0.324
    - mid 40-50c: n=1160, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1175, avg mid 0.55, actual yes 0.546
    - mid 60-70c: n=1178, avg mid 0.651, actual yes 0.649
    - mid 70-80c: n=1031, avg mid 0.751, actual yes 0.754
    - mid 80-90c: n=791, avg mid 0.847, actual yes 0.827
    - mid 90-100c: n=363, avg mid 0.933, actual yes 0.959
- 5m_left: n=9150, Brier 0.1274, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1887, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=906, avg mid 0.147, actual yes 0.164
    - mid 20-30c: n=731, avg mid 0.249, actual yes 0.219
    - mid 30-40c: n=608, avg mid 0.35, actual yes 0.352
    - mid 40-50c: n=551, avg mid 0.449, actual yes 0.454
    - mid 50-60c: n=543, avg mid 0.551, actual yes 0.554
    - mid 60-70c: n=576, avg mid 0.65, actual yes 0.59
    - mid 70-80c: n=670, avg mid 0.751, actual yes 0.758
    - mid 80-90c: n=849, avg mid 0.853, actual yes 0.837
    - mid 90-100c: n=1829, avg mid 0.96, actual yes 0.964
- 2m_left: n=8429, Brier 0.0756, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2957, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=478, avg mid 0.146, actual yes 0.169
    - mid 20-30c: n=351, avg mid 0.248, actual yes 0.276
    - mid 30-40c: n=277, avg mid 0.348, actual yes 0.303
    - mid 40-50c: n=294, avg mid 0.448, actual yes 0.418
    - mid 50-60c: n=251, avg mid 0.549, actual yes 0.49
    - mid 60-70c: n=279, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=324, avg mid 0.748, actual yes 0.741
    - mid 80-90c: n=463, avg mid 0.854, actual yes 0.84
    - mid 90-100c: n=2755, avg mid 0.978, actual yes 0.983
