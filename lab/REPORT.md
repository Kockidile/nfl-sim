# BTC lab data report

Coverage: 2025-12-04 to 2026-12-30, 392 days, 564,108 Coinbase minutes, 8,992 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.95, 95th pct $18.96, mean signed $2.0.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8992 windows; within $25 of the strike: 0.8901 of 1911.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8992, Brier 0.1898, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=337, avg mid 0.068, actual yes 0.045
    - mid 10-20c: n=841, avg mid 0.151, actual yes 0.149
    - mid 20-30c: n=1058, avg mid 0.251, actual yes 0.243
    - mid 30-40c: n=1162, avg mid 0.35, actual yes 0.324
    - mid 40-50c: n=1132, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1160, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1157, avg mid 0.651, actual yes 0.648
    - mid 70-80c: n=1018, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=772, avg mid 0.847, actual yes 0.826
    - mid 90-100c: n=355, avg mid 0.933, actual yes 0.958
- 5m_left: n=8992, Brier 0.1277, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1854, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=892, avg mid 0.147, actual yes 0.165
    - mid 20-30c: n=723, avg mid 0.249, actual yes 0.219
    - mid 30-40c: n=594, avg mid 0.35, actual yes 0.355
    - mid 40-50c: n=546, avg mid 0.449, actual yes 0.452
    - mid 50-60c: n=535, avg mid 0.551, actual yes 0.551
    - mid 60-70c: n=560, avg mid 0.65, actual yes 0.588
    - mid 70-80c: n=662, avg mid 0.751, actual yes 0.755
    - mid 80-90c: n=833, avg mid 0.853, actual yes 0.837
    - mid 90-100c: n=1793, avg mid 0.96, actual yes 0.965
- 2m_left: n=8287, Brier 0.0757, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2909, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=470, avg mid 0.146, actual yes 0.166
    - mid 20-30c: n=344, avg mid 0.248, actual yes 0.276
    - mid 30-40c: n=272, avg mid 0.347, actual yes 0.309
    - mid 40-50c: n=289, avg mid 0.449, actual yes 0.422
    - mid 50-60c: n=249, avg mid 0.549, actual yes 0.49
    - mid 60-70c: n=278, avg mid 0.651, actual yes 0.669
    - mid 70-80c: n=317, avg mid 0.748, actual yes 0.735
    - mid 80-90c: n=454, avg mid 0.854, actual yes 0.839
    - mid 90-100c: n=2705, avg mid 0.978, actual yes 0.982
