# Maker entry and exit test

7114 settled windows. Hold to settlement unless noted. Maker fee assumed 0.0175 x P x (1-P) (Kalshi's standard maker rate; lower if this series charges none).

## Enter with 12 minutes left

- Buy the favourite at the ask (taker): 7102 trades, avg -2.12c (range -3.2 to -1.1c) | 1st half -2.01c, 2nd half -2.23c
- Rest on the favourite at the bid, 3 min to fill: 6041 trades (85% filled), avg -2.90c (range -4.1 to -1.7c) | 1st half -3.06c, 2nd half -2.75c
-   same, optimistic fills (ask touches our price): 6444 trades (91% filled), avg -1.91c (range -3.1 to -0.8c) | 1st half -1.99c, 2nd half -1.84c
- Model edge >= 2c, taker at the ask: 2465 trades, avg -0.86c (range -2.6 to 0.9c) | 1st half -1.94c, 2nd half 0.32c
- Model edge >= 2c, rest at the bid: 3935 trades (87% filled), avg -2.18c (range -3.6 to -0.8c) | 1st half -2.25c, 2nd half -2.11c
- Model edge >= 2c, rest 1c above the bid: 3164 trades (92% filled), avg -1.98c (range -3.5 to -0.4c) | 1st half -2.74c, 2nd half -1.18c
- Model edge >= 4c, taker at the ask: 1241 trades, avg -2.39c (range -4.8 to 0.0c) | 1st half -3.04c, 2nd half -1.58c
- Model edge >= 4c, rest at the bid: 2149 trades (85% filled), avg -1.90c (range -3.8 to -0.0c) | 1st half -3.43c, 2nd half -0.24c
- Model edge >= 4c, rest 1c above the bid: 1629 trades (92% filled), avg -2.32c (range -4.5 to -0.2c) | 1st half -2.84c, 2nd half -1.73c

Exits for "rest on the favourite at the bid":
-   trail: once the bid reaches 85c, sell if it falls 5c from its high: 6041 trades (85% filled), avg -2.81c (range -3.9 to -1.7c) | 1st half -3.04c, 2nd half -2.59c
-   trail: once the bid reaches 85c, sell if it falls 10c from its high: 6041 trades (85% filled), avg -2.70c (range -3.8 to -1.6c) | 1st half -3.01c, 2nd half -2.40c
-   trail: once the bid reaches 90c, sell if it falls 5c from its high: 6041 trades (85% filled), avg -2.86c (range -4.0 to -1.7c) | 1st half -2.87c, 2nd half -2.85c
-   trail: once the bid reaches 90c, sell if it falls 10c from its high: 6041 trades (85% filled), avg -2.80c (range -3.9 to -1.7c) | 1st half -2.78c, 2nd half -2.82c
-   trail: once the bid reaches 95c, sell if it falls 5c from its high: 6041 trades (85% filled), avg -2.72c (range -3.9 to -1.6c) | 1st half -2.80c, 2nd half -2.64c

## Enter with 10 minutes left

- Buy the favourite at the ask (taker): 6994 trades, avg -1.74c (range -2.8 to -0.7c) | 1st half -1.13c, 2nd half -2.35c
- Rest on the favourite at the bid, 3 min to fill: 5890 trades (84% filled), avg -3.04c (range -4.2 to -1.9c) | 1st half -2.79c, 2nd half -3.28c
-   same, optimistic fills (ask touches our price): 6251 trades (89% filled), avg -1.92c (range -3.0 to -0.8c) | 1st half -1.60c, 2nd half -2.24c
- Model edge >= 2c, taker at the ask: 2812 trades, avg -0.41c (range -2.0 to 1.2c) | 1st half -1.59c, 2nd half 0.91c
- Model edge >= 2c, rest at the bid: 4180 trades (87% filled), avg -1.42c (range -2.7 to -0.1c) | 1st half -1.81c, 2nd half -1.01c
- Model edge >= 2c, rest 1c above the bid: 3355 trades (92% filled), avg -1.90c (range -3.4 to -0.4c) | 1st half -2.73c, 2nd half -1.01c
- Model edge >= 4c, taker at the ask: 1505 trades, avg -1.21c (range -3.3 to 0.9c) | 1st half -1.33c, 2nd half -1.06c
- Model edge >= 4c, rest at the bid: 2415 trades (87% filled), avg -1.58c (range -3.3 to 0.1c) | 1st half -2.50c, 2nd half -0.52c
- Model edge >= 4c, rest 1c above the bid: 1846 trades (92% filled), avg -1.47c (range -3.4 to 0.5c) | 1st half -2.46c, 2nd half -0.27c

Exits for "rest on the favourite at the bid":
-   trail: once the bid reaches 85c, sell if it falls 5c from its high: 5890 trades (84% filled), avg -2.80c (range -3.9 to -1.7c) | 1st half -2.75c, 2nd half -2.84c
-   trail: once the bid reaches 85c, sell if it falls 10c from its high: 5890 trades (84% filled), avg -2.70c (range -3.8 to -1.6c) | 1st half -2.63c, 2nd half -2.77c
-   trail: once the bid reaches 90c, sell if it falls 5c from its high: 5890 trades (84% filled), avg -2.97c (range -4.1 to -1.9c) | 1st half -2.67c, 2nd half -3.26c
-   trail: once the bid reaches 90c, sell if it falls 10c from its high: 5890 trades (84% filled), avg -2.93c (range -4.0 to -1.8c) | 1st half -2.59c, 2nd half -3.26c
-   trail: once the bid reaches 95c, sell if it falls 5c from its high: 5890 trades (84% filled), avg -2.82c (range -4.0 to -1.7c) | 1st half -2.46c, 2nd half -3.16c

