# QuantEdge Pro BETA · Public Signal Ledger

Append-only record of every signal posted in the QuantEdge Pro BETA Telegram channel (https://t.me/QuantEdgeProBeta).
Signals are written here the moment they are posted and are never edited or removed.

| Metric | Value |
|---|---|
| Signals | 7 |
| Settled | 7 |
| Pending | 0 |
| Wins / Losses / Void | 3 / 4 / 0 |
| Win rate | 42.9% |
| ROI (flat 1u) | -34.0% |
| Net units | −2.38u |
| Max drawdown | 3.40u |

Updated 2026-12-19 15:41 UTC · 14 events · last hash `0cd9e52ecc2e6ec4faa168b6ee2f8d1a4d6da4c91a5f98f111e013d70426e49c`

## Files

- `ledger.csv`: one row per signal (status PENDING / WIN / LOSS / VOID / EXPIRED, P&L in units)
- `events.jsonl`: every event with its hash; each hash includes the previous one
- `verify_chain.py`: recompute the chain yourself (`python verify_chain.py events.jsonl`)

## Rules

- Stake: 1 unit per signal, settled at the odds shown in the post (the minimum odds).
- WIN = (odds − 1) units, LOSS = −1 unit, VOID / EXPIRED = 0.
- VOID: match abandoned or cancelled, or the signal could not be posted live in time. EXPIRED: no official result within 24 hours.
- Monthly bank: each calendar month starts at 1,000 units (weekly and monthly reports in the channel).

_18+ · Bet responsibly · Past results do not guarantee future results._
