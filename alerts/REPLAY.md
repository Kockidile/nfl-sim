# Phone-alert replay

Every settled window in data/ (6751 windows, 71 days), checked once a minute with the live bot's rules. Buy at the ask, sell at the bid when a SELL alert fires, Kalshi fee on every fill.

Rules: edge >= 4c, entry 12-5 min left, price 10-75c, take profit 1.3x, invalidated under 45% or 12 points below entry, time check at 2 min (hold if 65%+), tilt on.

- All: 4718 alerts, 50% winners, avg -6.66c per contract (95% range -7.2 to -6.1c), profit factor 0.45
- First half: 2438 alerts, 49% winners, avg -7.18c per contract (95% range -8.0 to -6.4c), profit factor 0.43
- Second half: 2280 alerts, 52% winners, avg -6.11c per contract (95% range -6.9 to -5.3c), profit factor 0.47
- About 66 BUY alerts a day

By how the trade ended:
- take profit hit: 2300 alerts, 100% winners, avg 10.54c per contract (95% range 10.3 to 10.8c), profit factor -
- invalidated: 2218 alerts, 0% winners, avg -24.27c per contract (95% range -24.7 to -23.8c), profit factor 0.00
- time check: sell: 125 alerts, 12% winners, avg -15.59c per contract (95% range -18.0 to -13.2c), profit factor 0.03
- time check: hold to settle: 75 alerts, 71% winners, avg 1.54c per contract (95% range -8.4 to 11.5c), profit factor 1.08
- no exit alert: no alerts
