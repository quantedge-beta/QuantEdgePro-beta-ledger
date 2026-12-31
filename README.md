# QuantEdge Pro BETA · Public Signal Ledger

Append-only record of every signal posted in the QuantEdge Pro BETA Telegram channel (https://t.me/QuantEdgeProBeta).
Signals are written here the moment they are posted and are never edited or removed.

| Metric | Value |
|---|---|
| Signals | 27 |
| Settled | 27 |
| Pending | 0 |
| Wins / Losses / Void | 12 / 15 / 0 |
| Win rate | 44.4% |
| ROI (flat 1u) | -32.0% |
| Net units | −8.65u |
| Max drawdown | 8.65u |

Updated 2026-12-31 07:33 UTC · 54 events · last hash `0258cfb140dff1e20d78728f29a563bde99ad571dc9efbd3bf13a644423f4274`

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
