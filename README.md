# QuantEdge Pro BETA · Public Signal Ledger

Append-only record of every signal posted in the QuantEdge Pro BETA Telegram channel (https://t.me/QuantEdgeProBeta).
Signals are written here the moment they are posted and are never edited or removed.

| Metric | Value |
|---|---|
| Signals | 3 |
| Settled | 3 |
| Pending | 0 |
| Wins / Losses / Void | 1 / 2 / 0 |
| Win rate | 33.3% |
| ROI (flat 1u) | -46.7% |
| Net units | −1.40u |
| Max drawdown | 2.00u |

Updated 2026-12-18 10:30 UTC · 6 events · last hash `03e5bb8bbcd2e279cb2c53a2f86f75410ad7e7eef630054e6d938da83956a2b6`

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
