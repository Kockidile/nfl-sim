# BTC lab data report

Coverage: 2025-12-04 to 2026-12-23, 385 days, 554,036 Coinbase minutes, 8,328 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.09, 95th pct $19.34, mean signed $2.15.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 8328 windows; within $25 of the strike: 0.8885 of 1749.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8328, Brier 0.1898, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=314, avg mid 0.069, actual yes 0.045
    - mid 10-20c: n=781, avg mid 0.152, actual yes 0.143
    - mid 20-30c: n=970, avg mid 0.25, actual yes 0.241
    - mid 30-40c: n=1069, avg mid 0.35, actual yes 0.324
    - mid 40-50c: n=1059, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1084, avg mid 0.55, actual yes 0.544
    - mid 60-70c: n=1051, avg mid 0.651, actual yes 0.637
    - mid 70-80c: n=960, avg mid 0.751, actual yes 0.754
    - mid 80-90c: n=717, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=323, avg mid 0.933, actual yes 0.96
- 5m_left: n=8328, Brier 0.1285, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1730, avg mid 0.041, actual yes 0.042
    - mid 10-20c: n=823, avg mid 0.147, actual yes 0.165
    - mid 20-30c: n=670, avg mid 0.248, actual yes 0.222
    - mid 30-40c: n=540, avg mid 0.35, actual yes 0.343
    - mid 40-50c: n=500, avg mid 0.449, actual yes 0.466
    - mid 50-60c: n=502, avg mid 0.551, actual yes 0.544
    - mid 60-70c: n=526, avg mid 0.65, actual yes 0.589
    - mid 70-80c: n=611, avg mid 0.751, actual yes 0.746
    - mid 80-90c: n=771, avg mid 0.853, actual yes 0.834
    - mid 90-100c: n=1655, avg mid 0.96, actual yes 0.963
- 2m_left: n=7665, Brier 0.0753, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2718, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=436, avg mid 0.147, actual yes 0.161
    - mid 20-30c: n=314, avg mid 0.249, actual yes 0.283
    - mid 30-40c: n=245, avg mid 0.347, actual yes 0.318
    - mid 40-50c: n=271, avg mid 0.449, actual yes 0.435
    - mid 50-60c: n=231, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=263, avg mid 0.651, actual yes 0.669
    - mid 70-80c: n=285, avg mid 0.749, actual yes 0.73
    - mid 80-90c: n=406, avg mid 0.854, actual yes 0.837
    - mid 90-100c: n=2496, avg mid 0.978, actual yes 0.982
