# Phone-alert replay

Every settled window in data/ (7692 windows, 81 days), checked once a minute with the live bot's rules. Buy at the ask, sell at the bid when a SELL alert fires, Kalshi fee on every fill.

Rules: edge >= 4c, entry 12-5 min left, price 10-75c, take profit 1.3x, invalidated under 45% or 12 points below entry, time check at 2 min (hold if 65%+), tilt on.

- All: 5356 alerts, 50% winners, avg -6.68c per contract (95% range -7.2 to -6.1c), profit factor 0.45
- First half: 2760 alerts, 50% winners, avg -6.71c per contract (95% range -7.5 to -5.9c), profit factor 0.45
- Second half: 2596 alerts, 50% winners, avg -6.66c per contract (95% range -7.4 to -5.9c), profit factor 0.45
- About 66 BUY alerts a day

By how the trade ended:
- take profit hit: 2600 alerts, 100% winners, avg 10.70c per contract (95% range 10.5 to 10.9c), profit factor -
- invalidated: 2523 alerts, 0% winners, avg -24.45c per contract (95% range -24.9 to -24.0c), profit factor 0.00
- time check: sell: 144 alerts, 10% winners, avg -15.76c per contract (95% range -17.9 to -13.6c), profit factor 0.03
- time check: hold to settle: 89 alerts, 73% winners, avg 3.63c per contract (95% range -5.3 to 12.5c), profit factor 1.20
- no exit alert: no alerts
