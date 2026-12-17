# BTC lab data report

Coverage: 2025-12-04 to 2026-12-17, 379 days, 545,229 Coinbase minutes, 7,741 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.2, 95th pct $19.49, mean signed $2.54.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 7741 windows; within $25 of the strike: 0.8875 of 1626.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7741, Brier 0.1902, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=294, avg mid 0.069, actual yes 0.048
    - mid 10-20c: n=729, avg mid 0.152, actual yes 0.141
    - mid 20-30c: n=924, avg mid 0.25, actual yes 0.246
    - mid 30-40c: n=984, avg mid 0.349, actual yes 0.328
    - mid 40-50c: n=971, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1002, avg mid 0.549, actual yes 0.542
    - mid 60-70c: n=973, avg mid 0.651, actual yes 0.634
    - mid 70-80c: n=895, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=671, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=298, avg mid 0.933, actual yes 0.963
- 5m_left: n=7741, Brier 0.1287, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1611, avg mid 0.042, actual yes 0.041
    - mid 10-20c: n=770, avg mid 0.147, actual yes 0.169
    - mid 20-30c: n=619, avg mid 0.248, actual yes 0.221
    - mid 30-40c: n=500, avg mid 0.35, actual yes 0.34
    - mid 40-50c: n=470, avg mid 0.45, actual yes 0.47
    - mid 50-60c: n=466, avg mid 0.551, actual yes 0.53
    - mid 60-70c: n=485, avg mid 0.65, actual yes 0.596
    - mid 70-80c: n=562, avg mid 0.751, actual yes 0.749
    - mid 80-90c: n=717, avg mid 0.854, actual yes 0.831
    - mid 90-100c: n=1541, avg mid 0.96, actual yes 0.962
- 2m_left: n=7117, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2535, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=401, avg mid 0.146, actual yes 0.155
    - mid 20-30c: n=289, avg mid 0.248, actual yes 0.284
    - mid 30-40c: n=224, avg mid 0.347, actual yes 0.33
    - mid 40-50c: n=246, avg mid 0.449, actual yes 0.427
    - mid 50-60c: n=222, avg mid 0.549, actual yes 0.473
    - mid 60-70c: n=247, avg mid 0.652, actual yes 0.68
    - mid 70-80c: n=261, avg mid 0.749, actual yes 0.732
    - mid 80-90c: n=370, avg mid 0.854, actual yes 0.838
    - mid 90-100c: n=2322, avg mid 0.978, actual yes 0.981
