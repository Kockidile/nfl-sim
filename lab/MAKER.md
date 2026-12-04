# Maker entry and exit test

5718 settled windows. Hold to settlement unless noted. Maker fee assumed 0.0175 x P x (1-P) (Kalshi's standard maker rate; lower if this series charges none).

## Enter with 12 minutes left

- Buy the favourite at the ask (taker): 5706 trades, avg -2.68c (range -3.9 to -1.5c) | 1st half -3.03c, 2nd half -2.33c
- Rest on the favourite at the bid, 3 min to fill: 4861 trades (85% filled), avg -3.43c (range -4.8 to -2.1c) | 1st half -3.74c, 2nd half -3.14c
-   same, optimistic fills (ask touches our price): 5180 trades (91% filled), avg -2.49c (range -3.8 to -1.2c) | 1st half -2.68c, 2nd half -2.31c
- Model edge >= 2c, taker at the ask: 2001 trades, avg -0.18c (range -2.1 to 1.8c) | 1st half -0.92c, 2nd half 0.59c
- Model edge >= 2c, rest at the bid: 3206 trades (87% filled), avg -2.21c (range -3.8 to -0.7c) | 1st half -1.94c, 2nd half -2.47c
- Model edge >= 2c, rest 1c above the bid: 2573 trades (92% filled), avg -1.76c (range -3.5 to -0.0c) | 1st half -2.03c, 2nd half -1.47c
- Model edge >= 4c, taker at the ask: 995 trades, avg -1.62c (range -4.3 to 1.1c) | 1st half -1.73c, 2nd half -1.49c
- Model edge >= 4c, rest at the bid: 1747 trades (86% filled), avg -1.08c (range -3.2 to 1.0c) | 1st half -1.78c, 2nd half -0.34c
- Model edge >= 4c, rest 1c above the bid: 1316 trades (92% filled), avg -1.36c (range -3.7 to 1.0c) | 1st half -0.96c, 2nd half -1.79c

Exits for "rest on the favourite at the bid":
-   trail: once the bid reaches 85c, sell if it falls 5c from its high: 4861 trades (85% filled), avg -3.26c (range -4.5 to -2.1c) | 1st half -3.59c, 2nd half -2.95c
-   trail: once the bid reaches 85c, sell if it falls 10c from its high: 4861 trades (85% filled), avg -3.10c (range -4.3 to -1.9c) | 1st half -3.37c, 2nd half -2.83c
-   trail: once the bid reaches 90c, sell if it falls 5c from its high: 4861 trades (85% filled), avg -3.42c (range -4.7 to -2.2c) | 1st half -3.52c, 2nd half -3.32c
-   trail: once the bid reaches 90c, sell if it falls 10c from its high: 4861 trades (85% filled), avg -3.32c (range -4.6 to -2.1c) | 1st half -3.32c, 2nd half -3.32c
-   trail: once the bid reaches 95c, sell if it falls 5c from its high: 4861 trades (85% filled), avg -3.28c (range -4.6 to -2.0c) | 1st half -3.61c, 2nd half -2.96c

## Enter with 10 minutes left

- Buy the favourite at the ask (taker): 5617 trades, avg -2.17c (range -3.3 to -1.0c) | 1st half -1.74c, 2nd half -2.61c
- Rest on the favourite at the bid, 3 min to fill: 4736 trades (84% filled), avg -3.42c (range -4.7 to -2.1c) | 1st half -3.20c, 2nd half -3.65c
-   same, optimistic fills (ask touches our price): 5029 trades (89% filled), avg -2.33c (range -3.6 to -1.1c) | 1st half -2.10c, 2nd half -2.55c
- Model edge >= 2c, taker at the ask: 2259 trades, avg -0.04c (range -1.8 to 1.7c) | 1st half -0.78c, 2nd half 0.73c
- Model edge >= 2c, rest at the bid: 3365 trades (87% filled), avg -1.36c (range -2.8 to 0.1c) | 1st half -1.65c, 2nd half -1.07c
- Model edge >= 2c, rest 1c above the bid: 2707 trades (92% filled), avg -1.78c (range -3.4 to -0.1c) | 1st half -2.47c, 2nd half -1.06c
- Model edge >= 4c, taker at the ask: 1202 trades, avg -1.04c (range -3.4 to 1.3c) | 1st half -0.59c, 2nd half -1.55c
- Model edge >= 4c, rest at the bid: 1960 trades (87% filled), avg -1.25c (range -3.2 to 0.7c) | 1st half -1.88c, 2nd half -0.56c
- Model edge >= 4c, rest 1c above the bid: 1493 trades (92% filled), avg -1.11c (range -3.3 to 1.1c) | 1st half -1.44c, 2nd half -0.73c

Exits for "rest on the favourite at the bid":
-   trail: once the bid reaches 85c, sell if it falls 5c from its high: 4736 trades (84% filled), avg -3.19c (range -4.4 to -2.0c) | 1st half -3.12c, 2nd half -3.25c
-   trail: once the bid reaches 85c, sell if it falls 10c from its high: 4736 trades (84% filled), avg -3.05c (range -4.2 to -1.9c) | 1st half -2.86c, 2nd half -3.23c
-   trail: once the bid reaches 90c, sell if it falls 5c from its high: 4736 trades (84% filled), avg -3.47c (range -4.7 to -2.2c) | 1st half -3.25c, 2nd half -3.69c
-   trail: once the bid reaches 90c, sell if it falls 10c from its high: 4736 trades (84% filled), avg -3.37c (range -4.6 to -2.1c) | 1st half -3.02c, 2nd half -3.72c
-   trail: once the bid reaches 95c, sell if it falls 5c from its high: 4736 trades (84% filled), avg -3.28c (range -4.6 to -2.0c) | 1st half -3.01c, 2nd half -3.53c

