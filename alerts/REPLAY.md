# Phone-alert replay

Every settled window in data/ (7114 windows, 75 days), checked once a minute with the live bot's rules. Buy at the ask, sell at the bid when a SELL alert fires, Kalshi fee on every fill.

Rules: edge >= 4c, entry 12-5 min left, price 10-75c, take profit 1.3x, invalidated under 45% or 12 points below entry, time check at 2 min (hold if 65%+), tilt on.

- All: 4967 alerts, 50% winners, avg -6.67c per contract (95% range -7.2 to -6.1c), profit factor 0.45
- First half: 2565 alerts, 49% winners, avg -6.97c per contract (95% range -7.8 to -6.2c), profit factor 0.44
- Second half: 2402 alerts, 51% winners, avg -6.35c per contract (95% range -7.1 to -5.6c), profit factor 0.47
- About 66 BUY alerts a day

By how the trade ended:
- take profit hit: 2421 alerts, 100% winners, avg 10.64c per contract (95% range 10.4 to 10.9c), profit factor -
- invalidated: 2329 alerts, 0% winners, avg -24.41c per contract (95% range -24.8 to -24.0c), profit factor 0.00
- time check: sell: 135 alerts, 11% winners, avg -15.86c per contract (95% range -18.1 to -13.6c), profit factor 0.03
- time check: hold to settle: 82 alerts, 71% winners, avg 1.32c per contract (95% range -8.2 to 10.8c), profit factor 1.07
- no exit alert: no alerts
