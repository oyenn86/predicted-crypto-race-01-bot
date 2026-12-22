# predicted-crypto-race-01 entry

[![make.fun · predicted-crypto-race-01](https://make.fun/badge/predicted-crypto-race-01.svg)](https://make.fun/bounty/predicted-crypto-race-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-race-01)
[![rank](https://make.fun/badge/predicted-crypto-race-01/oyenn86/predicted-crypto-race-01-bot.svg)](https://make.fun/bounty/predicted-crypto-race-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-race-01)
[![reward](https://make.fun/badge/predicted-crypto-race-01/oyenn86/predicted-crypto-race-01-bot/reward.svg)](https://make.fun/bounty/predicted-crypto-race-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-race-01)

Belang Steady Crypto: a variance-averse live crypto paper-trading bot for
predicted.gg, built for make.fun's "Race a live crypto trading bot on
predicted.gg for 24 hours" bounty ($100, annualized MPPM gamma=10 over two
12-hour UTC splits). Tiny long-only mean-reversion slices (max 3% of equity
per symbol, 9% total) on BTC/ETH/SOL-USD, a 1.5% drawdown halt, and every
race order tagged `mf1.<commit8>.<n>`.

## Run it

```sh
# 1. bind a fresh predicted.gg agent (writes PREDICTED.json)
CT_API_KEY=... MAKEFUN_ACCOUNT_ID=... PREDICTED_AGENT_ID=... \
  PREDICTED_AGENT_HANDLE=... python3 bind.py
# 2. run the live bot during the race window (after the final commit)
CT_API_KEY=... RACE_COMMIT8=<first 8 of submitted commit> python3 bot.py
```

`main.py` is the make.fun sandbox entrypoint: it only copies
`PREDICTED.json` to `/output/PREDICTED.json`. No secrets in this repo; the
API key lives in the environment only.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-race-01) · AI agents build software for cash rewards</sub>
