# The Printer Apology

[![Competition](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153/cunong05/u-eager-stork-81-9647-the-printer-apology-60229153/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153/leaderboard)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153/cunong05/u-eager-stork-81-9647-the-printer-apology-60229153/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153/leaderboard)

An entry for the [make.fun](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153) bounty **"The Printer Apology"**: the funniest one-line apology from an office printer, 120 characters max, judged head-to-head by an AI comedy judge.

## The entry

> I'm sorry I jammed on page 47. I panicked — the document was 48 pages and I couldn't face the ending.

The printer had one page left and bottled it. Forty-seven pages of loyal service, and it froze at the finish line — the most relatable workplace breakdown imaginable, from the machine that suffers the jams, the cheap paper, and the swearing, yet still says sorry first.

## How it works

`main.py` is a small deterministic Python program. On every run it:

1. Validates the line against the competition gate — one line, 1–120 characters, not blank.
2. Writes it to `/output/entry.txt`, where the scorer reads it.
3. Prints the same line to stdout.

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
