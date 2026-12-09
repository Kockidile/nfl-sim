# BTC lab data report

Coverage: 2025-12-04 to 2026-12-09, 371 days, 533,820 Coinbase minutes, 6,997 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.27, 95th pct $19.9, mean signed $2.94.
Coinbase proxy gives the same Yes/No as Kalshi in 0.975 of 6997 windows; within $25 of the strike: 0.8835 of 1476.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6997, Brier 0.1911, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=267, avg mid 0.07, actual yes 0.049
    - mid 10-20c: n=672, avg mid 0.152, actual yes 0.14
    - mid 20-30c: n=836, avg mid 0.251, actual yes 0.255
    - mid 30-40c: n=882, avg mid 0.349, actual yes 0.332
    - mid 40-50c: n=856, avg mid 0.451, actual yes 0.429
    - mid 50-60c: n=909, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=864, avg mid 0.651, actual yes 0.627
    - mid 70-80c: n=816, avg mid 0.752, actual yes 0.748
    - mid 80-90c: n=620, avg mid 0.848, actual yes 0.823
    - mid 90-100c: n=275, avg mid 0.933, actual yes 0.96
- 5m_left: n=6997, Brier 0.1294, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1472, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=690, avg mid 0.147, actual yes 0.178
    - mid 20-30c: n=563, avg mid 0.248, actual yes 0.227
    - mid 30-40c: n=443, avg mid 0.349, actual yes 0.33
    - mid 40-50c: n=441, avg mid 0.45, actual yes 0.474
    - mid 50-60c: n=417, avg mid 0.551, actual yes 0.535
    - mid 60-70c: n=433, avg mid 0.65, actual yes 0.598
    - mid 70-80c: n=499, avg mid 0.751, actual yes 0.741
    - mid 80-90c: n=638, avg mid 0.853, actual yes 0.829
    - mid 90-100c: n=1401, avg mid 0.96, actual yes 0.963
- 2m_left: n=6430, Brier 0.0749, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2307, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=357, avg mid 0.146, actual yes 0.151
    - mid 20-30c: n=263, avg mid 0.249, actual yes 0.297
    - mid 30-40c: n=200, avg mid 0.349, actual yes 0.33
    - mid 40-50c: n=223, avg mid 0.449, actual yes 0.444
    - mid 50-60c: n=196, avg mid 0.55, actual yes 0.485
    - mid 60-70c: n=222, avg mid 0.652, actual yes 0.676
    - mid 70-80c: n=229, avg mid 0.748, actual yes 0.729
    - mid 80-90c: n=334, avg mid 0.854, actual yes 0.838
    - mid 90-100c: n=2099, avg mid 0.978, actual yes 0.981
