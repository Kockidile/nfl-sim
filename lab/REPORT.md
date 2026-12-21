# BTC lab data report

Coverage: 2025-12-04 to 2026-12-21, 383 days, 550,219 Coinbase minutes, 8,074 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.15, 95th pct $19.41, mean signed $2.21.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9758 of 8074 windows; within $25 of the strike: 0.889 of 1703.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8074, Brier 0.1902, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=306, avg mid 0.069, actual yes 0.046
    - mid 10-20c: n=756, avg mid 0.152, actual yes 0.143
    - mid 20-30c: n=952, avg mid 0.25, actual yes 0.243
    - mid 30-40c: n=1034, avg mid 0.35, actual yes 0.328
    - mid 40-50c: n=1019, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1057, avg mid 0.55, actual yes 0.543
    - mid 60-70c: n=1017, avg mid 0.651, actual yes 0.632
    - mid 70-80c: n=925, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=696, avg mid 0.848, actual yes 0.828
    - mid 90-100c: n=312, avg mid 0.933, actual yes 0.962
- 5m_left: n=8074, Brier 0.1287, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1676, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=801, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=652, avg mid 0.248, actual yes 0.222
    - mid 30-40c: n=522, avg mid 0.35, actual yes 0.343
    - mid 40-50c: n=490, avg mid 0.449, actual yes 0.467
    - mid 50-60c: n=487, avg mid 0.551, actual yes 0.536
    - mid 60-70c: n=509, avg mid 0.65, actual yes 0.595
    - mid 70-80c: n=593, avg mid 0.752, actual yes 0.747
    - mid 80-90c: n=739, avg mid 0.853, actual yes 0.832
    - mid 90-100c: n=1605, avg mid 0.96, actual yes 0.963
- 2m_left: n=7434, Brier 0.0754, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2643, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=420, avg mid 0.146, actual yes 0.157
    - mid 20-30c: n=307, avg mid 0.249, actual yes 0.287
    - mid 30-40c: n=234, avg mid 0.347, actual yes 0.325
    - mid 40-50c: n=263, avg mid 0.449, actual yes 0.433
    - mid 50-60c: n=227, avg mid 0.549, actual yes 0.48
    - mid 60-70c: n=255, avg mid 0.651, actual yes 0.675
    - mid 70-80c: n=274, avg mid 0.748, actual yes 0.734
    - mid 80-90c: n=392, avg mid 0.854, actual yes 0.834
    - mid 90-100c: n=2419, avg mid 0.978, actual yes 0.982
