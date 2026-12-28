# Heartbeat / live runner (runs on operator infra, key from ~/.predicted/credentials, never committed)
# Every 15 min: read account+positions; daily loss >0.2% equity -> flatten & stop for UTC day.
# Perps: funding-differential pair (long most-negative funding, short most-positive among BTC/ETH/SOL),
#   $1500/leg max, re-check hourly, exit if spread <8% ann or pair PnL <-$250.
# Predictions: diversified near-certain NO basket resolving by Dec 31, $200/contract max, limit <=0.98,
#   hold to resolution, exit if mark drops >8c. All race orders tagged mf1.<commit8>.<n>.
# See strategy.md. Paper only; no real money.
