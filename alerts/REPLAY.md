# Phone-alert replay

Every settled window in data/ (7306 windows, 77 days), checked once a minute with the live bot's rules. Buy at the ask, sell at the bid when a SELL alert fires, Kalshi fee on every fill.

Rules: edge >= 4c, entry 12-5 min left, price 10-75c, take profit 1.3x, invalidated under 45% or 12 points below entry, time check at 2 min (hold if 65%+), tilt on.

- All: 5098 alerts, 50% winners, avg -6.63c per contract (95% range -7.2 to -6.1c), profit factor 0.46
- First half: 2628 alerts, 49% winners, avg -6.90c per contract (95% range -7.7 to -6.1c), profit factor 0.45
- Second half: 2470 alerts, 51% winners, avg -6.34c per contract (95% range -7.1 to -5.6c), profit factor 0.47
- About 66 BUY alerts a day

By how the trade ended:
- take profit hit: 2488 alerts, 100% winners, avg 10.67c per contract (95% range 10.5 to 10.9c), profit factor -
- invalidated: 2387 alerts, 0% winners, avg -24.42c per contract (95% range -24.8 to -24.0c), profit factor 0.00
- time check: sell: 139 alerts, 11% winners, avg -15.94c per contract (95% range -18.2 to -13.7c), profit factor 0.03
- time check: hold to settle: 84 alerts, 71% winners, avg 2.03c per contract (95% range -7.3 to 11.4c), profit factor 1.11
- no exit alert: no alerts
