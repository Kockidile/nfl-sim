# BTC lab data report

Coverage: 2025-12-04 to 2027-01-02, 395 days, 567,831 Coinbase minutes, 9,232 settled Kalshi markets.
Incomplete full days: 310.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.94, 95th pct $18.86, mean signed $2.02.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9757 of 9232 windows; within $25 of the strike: 0.8888 of 1961.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=9232, Brier 0.1896, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=345, avg mid 0.068, actual yes 0.043
    - mid 10-20c: n=857, avg mid 0.152, actual yes 0.148
    - mid 20-30c: n=1085, avg mid 0.251, actual yes 0.242
    - mid 30-40c: n=1202, avg mid 0.35, actual yes 0.325
    - mid 40-50c: n=1171, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1181, avg mid 0.55, actual yes 0.544
    - mid 60-70c: n=1185, avg mid 0.651, actual yes 0.648
    - mid 70-80c: n=1045, avg mid 0.751, actual yes 0.755
    - mid 80-90c: n=796, avg mid 0.847, actual yes 0.827
    - mid 90-100c: n=365, avg mid 0.933, actual yes 0.959
- 5m_left: n=9232, Brier 0.1272, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1910, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=915, avg mid 0.147, actual yes 0.164
    - mid 20-30c: n=732, avg mid 0.249, actual yes 0.219
    - mid 30-40c: n=618, avg mid 0.35, actual yes 0.35
    - mid 40-50c: n=554, avg mid 0.449, actual yes 0.457
    - mid 50-60c: n=550, avg mid 0.551, actual yes 0.555
    - mid 60-70c: n=578, avg mid 0.65, actual yes 0.59
    - mid 70-80c: n=673, avg mid 0.751, actual yes 0.759
    - mid 80-90c: n=858, avg mid 0.853, actual yes 0.837
    - mid 90-100c: n=1844, avg mid 0.96, actual yes 0.964
- 2m_left: n=8504, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2990, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=482, avg mid 0.146, actual yes 0.168
    - mid 20-30c: n=351, avg mid 0.248, actual yes 0.276
    - mid 30-40c: n=279, avg mid 0.348, actual yes 0.301
    - mid 40-50c: n=296, avg mid 0.448, actual yes 0.419
    - mid 50-60c: n=253, avg mid 0.55, actual yes 0.49
    - mid 60-70c: n=279, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=325, avg mid 0.748, actual yes 0.738
    - mid 80-90c: n=466, avg mid 0.854, actual yes 0.839
    - mid 90-100c: n=2783, avg mid 0.978, actual yes 0.983
