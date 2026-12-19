# QuantEdge Pro BETA · Public Signal Ledger

Append-only record of every signal posted in the QuantEdge Pro BETA Telegram channel (https://t.me/QuantEdgeProBeta).
Signals are written here the moment they are posted and are never edited or removed.

| Metric | Value |
|---|---|
| Signals | 6 |
| Settled | 5 |
| Pending | 1 |
| Wins / Losses / Void | 1 / 4 / 0 |
| Win rate | 20.0% |
| ROI (flat 1u) | -68.0% |
| Net units | −3.40u |
| Max drawdown | 3.40u |

Updated 2026-12-19 13:58 UTC · 11 events · last hash `182da59eb3086f80240b7dafc0b08da7b875ee41414077dd6ea57439890513ce`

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
