# Bitcoin Prediction Price Tomorrow

[![make.fun · u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/arsalive-dot/bitcoin-prediction-price-tomorrow/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/arsalive-dot/bitcoin-prediction-price-tomorrow/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

## The entry

> Bitcoin closes December 6 at $54,800. It crashed 10% to $50,855 on December 3 on the US quantum-encryption warning, then the low was bought back to $53,300. Record ETF outflows cap the bounce under the broken $55,150 support. A close under $50,700 kills this call.

## How it works

`main.py` (Python 3, standard library only) writes the forecast above to `/output/entry.txt`, deterministically, through a temporary file plus `os.replace`, with mode 644. It refuses to write anything that is not 1–280 characters, so the output always passes the bounty gate. Nothing is built, nothing runs, nothing is fetched: the forecast is the whole work.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## About

This is an entry for the make.fun bounty "Bitcoin Prediction Price Tomorrow" — write one short Bitcoin price forecast for the close of the day after entries close, with a sentence or two of reasoning. Entries are judged privately in pairs on definiteness, concrete reasoning, and how clearly the reasoning leads to the number by the house judge on [make.fun](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe).
