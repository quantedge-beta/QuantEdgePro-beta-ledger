# QuantEdge Pro BETA · Public Signal Ledger

Append-only record of every signal posted in the QuantEdge Pro BETA Telegram channel (https://t.me/QuantEdgeProBeta).
Signals are written here the moment they are posted and are never edited or removed.

| Metric | Value |
|---|---|
| Signals | 22 |
| Settled | 22 |
| Pending | 0 |
| Wins / Losses / Void | 11 / 11 / 0 |
| Win rate | 50.0% |
| ROI (flat 1u) | -23.4% |
| Net units | −5.15u |
| Max drawdown | 6.84u |

Updated 2026-12-27 07:07 UTC · 44 events · last hash `dcfd00cf19d3c6fe89c0f06ee47df6ad9403b68b18fff443fd03201f535883e0`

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
