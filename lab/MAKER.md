# Maker entry and exit test

7692 settled windows. Hold to settlement unless noted. Maker fee assumed 0.0175 x P x (1-P) (Kalshi's standard maker rate; lower if this series charges none).

## Enter with 12 minutes left

- Buy the favourite at the ask (taker): 7677 trades, avg -1.81c (range -2.8 to -0.8c) | 1st half -1.80c, 2nd half -1.81c
- Rest on the favourite at the bid, 3 min to fill: 6546 trades (85% filled), avg -2.56c (range -3.7 to -1.4c) | 1st half -2.82c, 2nd half -2.31c
-   same, optimistic fills (ask touches our price): 6987 trades (91% filled), avg -1.55c (range -2.6 to -0.5c) | 1st half -1.77c, 2nd half -1.33c
- Model edge >= 2c, taker at the ask: 2620 trades, avg -0.46c (range -2.1 to 1.2c) | 1st half -1.37c, 2nd half 0.54c
- Model edge >= 2c, rest at the bid: 4217 trades (87% filled), avg -2.02c (range -3.4 to -0.7c) | 1st half -2.12c, 2nd half -1.91c
- Model edge >= 2c, rest 1c above the bid: 3388 trades (92% filled), avg -1.54c (range -3.0 to -0.0c) | 1st half -2.38c, 2nd half -0.66c
- Model edge >= 4c, taker at the ask: 1304 trades, avg -2.12c (range -4.5 to 0.2c) | 1st half -2.22c, 2nd half -1.99c
- Model edge >= 4c, rest at the bid: 2289 trades (86% filled), avg -1.59c (range -3.4 to 0.2c) | 1st half -2.82c, 2nd half -0.27c
- Model edge >= 4c, rest 1c above the bid: 1723 trades (92% filled), avg -1.88c (range -4.0 to 0.2c) | 1st half -2.03c, 2nd half -1.73c

Exits for "rest on the favourite at the bid":
-   trail: once the bid reaches 85c, sell if it falls 5c from its high: 6546 trades (85% filled), avg -2.53c (range -3.6 to -1.5c) | 1st half -2.82c, 2nd half -2.25c
-   trail: once the bid reaches 85c, sell if it falls 10c from its high: 6546 trades (85% filled), avg -2.37c (range -3.4 to -1.3c) | 1st half -2.76c, 2nd half -2.00c
-   trail: once the bid reaches 90c, sell if it falls 5c from its high: 6546 trades (85% filled), avg -2.54c (range -3.6 to -1.5c) | 1st half -2.74c, 2nd half -2.36c
-   trail: once the bid reaches 90c, sell if it falls 10c from its high: 6546 trades (85% filled), avg -2.45c (range -3.5 to -1.4c) | 1st half -2.63c, 2nd half -2.28c
-   trail: once the bid reaches 95c, sell if it falls 5c from its high: 6546 trades (85% filled), avg -2.39c (range -3.5 to -1.3c) | 1st half -2.62c, 2nd half -2.17c

## Enter with 10 minutes left

- Buy the favourite at the ask (taker): 7561 trades, avg -1.50c (range -2.5 to -0.5c) | 1st half -1.13c, 2nd half -1.87c
- Rest on the favourite at the bid, 3 min to fill: 6387 trades (84% filled), avg -2.75c (range -3.9 to -1.6c) | 1st half -2.67c, 2nd half -2.83c
-   same, optimistic fills (ask touches our price): 6774 trades (89% filled), avg -1.64c (range -2.7 to -0.6c) | 1st half -1.52c, 2nd half -1.75c
- Model edge >= 2c, taker at the ask: 2985 trades, avg -0.32c (range -1.8 to 1.2c) | 1st half -1.05c, 2nd half 0.50c
- Model edge >= 2c, rest at the bid: 4490 trades (88% filled), avg -1.29c (range -2.6 to -0.0c) | 1st half -1.84c, 2nd half -0.71c
- Model edge >= 2c, rest 1c above the bid: 3570 trades (92% filled), avg -1.84c (range -3.3 to -0.4c) | 1st half -2.42c, 2nd half -1.21c
- Model edge >= 4c, taker at the ask: 1582 trades, avg -0.95c (range -3.0 to 1.1c) | 1st half -0.94c, 2nd half -0.95c
- Model edge >= 4c, rest at the bid: 2560 trades (87% filled), avg -1.55c (range -3.2 to 0.1c) | 1st half -2.09c, 2nd half -0.93c
- Model edge >= 4c, rest 1c above the bid: 1947 trades (92% filled), avg -1.45c (range -3.4 to 0.5c) | 1st half -1.85c, 2nd half -0.96c

Exits for "rest on the favourite at the bid":
-   trail: once the bid reaches 85c, sell if it falls 5c from its high: 6387 trades (84% filled), avg -2.59c (range -3.6 to -1.6c) | 1st half -2.70c, 2nd half -2.49c
-   trail: once the bid reaches 85c, sell if it falls 10c from its high: 6387 trades (84% filled), avg -2.45c (range -3.5 to -1.4c) | 1st half -2.56c, 2nd half -2.35c
-   trail: once the bid reaches 90c, sell if it falls 5c from its high: 6387 trades (84% filled), avg -2.70c (range -3.7 to -1.6c) | 1st half -2.64c, 2nd half -2.75c
-   trail: once the bid reaches 90c, sell if it falls 10c from its high: 6387 trades (84% filled), avg -2.62c (range -3.7 to -1.6c) | 1st half -2.55c, 2nd half -2.70c
-   trail: once the bid reaches 95c, sell if it falls 5c from its high: 6387 trades (84% filled), avg -2.56c (range -3.7 to -1.5c) | 1st half -2.43c, 2nd half -2.68c

