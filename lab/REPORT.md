# BTC lab data report

Coverage: 2025-12-04 to 2026-12-21, 383 days, 550,634 Coinbase minutes, 8,102 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.15, 95th pct $19.39, mean signed $2.21.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9758 of 8101 windows; within $25 of the strike: 0.8887 of 1707.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8102, Brier 0.1901, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=306, avg mid 0.069, actual yes 0.046
    - mid 10-20c: n=760, avg mid 0.152, actual yes 0.142
    - mid 20-30c: n=953, avg mid 0.25, actual yes 0.242
    - mid 30-40c: n=1039, avg mid 0.35, actual yes 0.326
    - mid 40-50c: n=1024, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1060, avg mid 0.55, actual yes 0.542
    - mid 60-70c: n=1019, avg mid 0.651, actual yes 0.631
    - mid 70-80c: n=928, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=700, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=313, avg mid 0.933, actual yes 0.962
- 5m_left: n=8102, Brier 0.1288, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1684, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=802, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=656, avg mid 0.248, actual yes 0.221
    - mid 30-40c: n=525, avg mid 0.35, actual yes 0.343
    - mid 40-50c: n=490, avg mid 0.449, actual yes 0.467
    - mid 50-60c: n=488, avg mid 0.551, actual yes 0.535
    - mid 60-70c: n=512, avg mid 0.65, actual yes 0.592
    - mid 70-80c: n=594, avg mid 0.752, actual yes 0.746
    - mid 80-90c: n=741, avg mid 0.853, actual yes 0.833
    - mid 90-100c: n=1610, avg mid 0.96, actual yes 0.963
- 2m_left: n=7458, Brier 0.0755, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2653, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=423, avg mid 0.146, actual yes 0.158
    - mid 20-30c: n=308, avg mid 0.249, actual yes 0.286
    - mid 30-40c: n=235, avg mid 0.347, actual yes 0.323
    - mid 40-50c: n=263, avg mid 0.449, actual yes 0.433
    - mid 50-60c: n=227, avg mid 0.549, actual yes 0.48
    - mid 60-70c: n=256, avg mid 0.651, actual yes 0.672
    - mid 70-80c: n=276, avg mid 0.748, actual yes 0.732
    - mid 80-90c: n=393, avg mid 0.854, actual yes 0.832
    - mid 90-100c: n=2424, avg mid 0.978, actual yes 0.982
