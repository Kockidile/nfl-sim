# Maker entry and exit test

7306 settled windows. Hold to settlement unless noted. Maker fee assumed 0.0175 x P x (1-P) (Kalshi's standard maker rate; lower if this series charges none).

## Enter with 12 minutes left

- Buy the favourite at the ask (taker): 7294 trades, avg -2.05c (range -3.1 to -1.0c) | 1st half -1.97c, 2nd half -2.13c
- Rest on the favourite at the bid, 3 min to fill: 6207 trades (85% filled), avg -2.84c (range -4.0 to -1.7c) | 1st half -2.97c, 2nd half -2.71c
-   same, optimistic fills (ask touches our price): 6624 trades (91% filled), avg -1.83c (range -2.9 to -0.7c) | 1st half -1.95c, 2nd half -1.71c
- Model edge >= 2c, taker at the ask: 2524 trades, avg -0.83c (range -2.5 to 0.9c) | 1st half -1.74c, 2nd half 0.15c
- Model edge >= 2c, rest at the bid: 4044 trades (87% filled), avg -2.27c (range -3.6 to -0.9c) | 1st half -2.37c, 2nd half -2.18c
- Model edge >= 2c, rest 1c above the bid: 3248 trades (92% filled), avg -1.91c (range -3.5 to -0.4c) | 1st half -2.73c, 2nd half -1.07c
- Model edge >= 4c, taker at the ask: 1270 trades, avg -2.24c (range -4.6 to 0.1c) | 1st half -2.90c, 2nd half -1.46c
- Model edge >= 4c, rest at the bid: 2203 trades (86% filled), avg -1.91c (range -3.8 to -0.1c) | 1st half -3.18c, 2nd half -0.58c
- Model edge >= 4c, rest 1c above the bid: 1668 trades (92% filled), avg -2.18c (range -4.3 to -0.1c) | 1st half -2.70c, 2nd half -1.61c

Exits for "rest on the favourite at the bid":
-   trail: once the bid reaches 85c, sell if it falls 5c from its high: 6207 trades (85% filled), avg -2.79c (range -3.9 to -1.7c) | 1st half -2.91c, 2nd half -2.68c
-   trail: once the bid reaches 85c, sell if it falls 10c from its high: 6207 trades (85% filled), avg -2.67c (range -3.7 to -1.6c) | 1st half -2.86c, 2nd half -2.49c
-   trail: once the bid reaches 90c, sell if it falls 5c from its high: 6207 trades (85% filled), avg -2.81c (range -3.9 to -1.7c) | 1st half -2.74c, 2nd half -2.88c
-   trail: once the bid reaches 90c, sell if it falls 10c from its high: 6207 trades (85% filled), avg -2.75c (range -3.9 to -1.6c) | 1st half -2.63c, 2nd half -2.86c
-   trail: once the bid reaches 95c, sell if it falls 5c from its high: 6207 trades (85% filled), avg -2.67c (range -3.8 to -1.5c) | 1st half -2.72c, 2nd half -2.61c

## Enter with 10 minutes left

- Buy the favourite at the ask (taker): 7185 trades, avg -1.51c (range -2.5 to -0.5c) | 1st half -1.23c, 2nd half -1.78c
- Rest on the favourite at the bid, 3 min to fill: 6062 trades (84% filled), avg -2.76c (range -3.9 to -1.6c) | 1st half -2.84c, 2nd half -2.68c
-   same, optimistic fills (ask touches our price): 6428 trades (89% filled), avg -1.67c (range -2.8 to -0.6c) | 1st half -1.68c, 2nd half -1.66c
- Model edge >= 2c, taker at the ask: 2867 trades, avg -0.32c (range -1.9 to 1.2c) | 1st half -1.58c, 2nd half 1.09c
- Model edge >= 2c, rest at the bid: 4288 trades (87% filled), avg -1.31c (range -2.6 to -0.0c) | 1st half -1.93c, 2nd half -0.68c
- Model edge >= 2c, rest 1c above the bid: 3425 trades (92% filled), avg -1.88c (range -3.3 to -0.4c) | 1st half -2.83c, 2nd half -0.87c
- Model edge >= 4c, taker at the ask: 1528 trades, avg -1.13c (range -3.2 to 0.9c) | 1st half -1.33c, 2nd half -0.89c
- Model edge >= 4c, rest at the bid: 2463 trades (87% filled), avg -1.50c (range -3.2 to 0.2c) | 1st half -2.58c, 2nd half -0.26c
- Model edge >= 4c, rest 1c above the bid: 1879 trades (92% filled), avg -1.37c (range -3.3 to 0.6c) | 1st half -2.45c, 2nd half -0.06c

Exits for "rest on the favourite at the bid":
-   trail: once the bid reaches 85c, sell if it falls 5c from its high: 6062 trades (84% filled), avg -2.59c (range -3.6 to -1.5c) | 1st half -2.81c, 2nd half -2.36c
-   trail: once the bid reaches 85c, sell if it falls 10c from its high: 6062 trades (84% filled), avg -2.48c (range -3.5 to -1.4c) | 1st half -2.68c, 2nd half -2.29c
-   trail: once the bid reaches 90c, sell if it falls 5c from its high: 6062 trades (84% filled), avg -2.71c (range -3.8 to -1.6c) | 1st half -2.72c, 2nd half -2.71c
-   trail: once the bid reaches 90c, sell if it falls 10c from its high: 6062 trades (84% filled), avg -2.67c (range -3.8 to -1.6c) | 1st half -2.63c, 2nd half -2.72c
-   trail: once the bid reaches 95c, sell if it falls 5c from its high: 6062 trades (84% filled), avg -2.57c (range -3.7 to -1.4c) | 1st half -2.55c, 2nd half -2.59c

