# QuantEdge Pro BETA: Whitepaper

*Version 0.1 · December 2026 · Public BETA*

## 1. What QuantEdge Pro is

QuantEdge Pro is a live (in-play) football signal service. A statistical model watches matches while they are
played and, when it finds a price it considers too high for the real chance of another goal, it posts a signal.

During the BETA the service is **free**. Its purpose is to test the signals in public, with a full record, and to
learn from the people who use them.

## 2. What we publish

- **One market only: Over goals, live, in the second half.** For example "Over 2.5" at 1–1 in the 67th minute
  means: at least one more goal by the end of normal time.
- **Only the strongest picks.** The model sees many matches; only a small share of its picks pass our bar and reach
  the channel. Expect a few signals on a busy day and none on a quiet one.
- **Nothing else.** No other markets, no "tips of the day", no paid upgrades during the BETA.

## 3. How to read a signal

```
🟦 OVER · LIVE
🇩🇪 Bundesliga
Team A – Team B
⏱ 67' · 1–1 · 19:42 UTC

Pick: Over 2.5 goals
Min odds: 1.85
Value at 1.85 or higher. Below that, skip.

PB00042
```

- **Minute, score and UTC time** show the exact moment of the signal.
- **Min odds** is the lowest price at which the pick still has value. If your bookmaker offers this price or
  higher, the pick is playable. If the price is lower, **skip it**: a good pick at a bad price is a bad bet.
- **PB00042** is the permanent ID of the signal in the public record.
- Live prices move fast. Signals reach the channel a few seconds after the model finds them, but the price can still
  change before you act. Always check the score and the price yourself.

## 4. The public record

Every signal is written to an **append-only ledger** the moment it is posted:

- A signal is **never deleted or edited**. Only its result is added later (WIN, LOSS, VOID or EXPIRED).
- Each entry carries a **hash** that includes the hash of the entry before it. If anyone changed an old entry, every
  hash after it would break. Anyone can check this with the `verify_chain.py` script in the public repository.
- The full history is public: https://quantedge-beta.github.io/QuantEdgePro-beta-ledger/
- The pinned message in the channel shows the live totals and is updated automatically.

### Result rules

| Status | Meaning | Units |
|---|---|---|
| WIN | Total goals at the end of normal time (stoppage time included) are above the line | + (odds − 1) |
| LOSS | Total goals stay at or below the line | −1 |
| VOID | The match was abandoned or cancelled, or the signal could not be posted live in time | 0 |
| EXPIRED | No reliable result within 24 hours | 0 |

Extra time and penalties do not count.

**No signal is hidden.** If a signal could not reach the channel within 3 minutes (for example a network outage),
it is not posted late, because the price and score would have changed. It is still written to the record as VOID,
so the total count stays complete.

## 5. How we measure performance

- **Flat stakes (the main, fully verifiable number):** every signal counts as 1 unit at its minimum odds. Win rate,
  ROI, net units and maximum drawdown in the channel and the public record use this rule.
- **Monthly bank:** every calendar month starts with a fresh bank of **1,000 units**. Each signal uses a stake set
  by our staking rule, a percentage of the current bank. Weekly reports show the bank month-to-date; the monthly
  report shows the final balance. The next month starts again at 1,000.
- Results are always calculated at the **minimum odds** we posted. If you got a better price, your own result is
  better than ours.

## 6. Reports

- **Weekly report:** every Monday (Monday–Sunday of the previous week).
- **Monthly report:** on the 1st of each month.
- No daily hype posts, no screenshots of single wins.

## 7. Your feedback (the point of the BETA)

The bot @QuantEdge_Pro_beta_bot collects feedback:

- **Under every signal:** "Feedback" lets you rate timing, whether you found the price, and clarity, in a few taps.
- **/feedback:** a short general survey: what works, what is missing, what would make the service worth paying for.
- **/stats:** the live track record. **/updates:** opt in for launch news. **/stop:** opt out at any time.

Privacy: we never store your Telegram name or username. Your ID is replaced by an anonymous code. If you opt in for
updates we keep only what is needed to message you, and we delete it when you send /stop.

## 8. Risk and responsible play

- **18+ only.** Check that betting is legal where you live.
- **No result is guaranteed.** Past results do not guarantee future results. Losing streaks happen, even with
  value bets.
- Stake only money you can afford to lose. Set a budget before you start and never chase losses.
- QuantEdge Pro gives information, not financial advice. You decide whether and how much to bet.
- If gambling stops being fun, take a break and seek help from a local support service.

## 9. Roadmap

1. **BETA (now):** free signals, public record, feedback.
2. **Review:** after enough signals we publish an honest review of the results: what worked and what did not.
3. **Launch:** only if the record justifies it. BETA users who opted in will hear first.

## 10. FAQ

**Why only Over goals?** One market, done properly and tracked in public, is better than many markets nobody can
check.

**Why do you post "min odds" and not "the odds"?** Live prices differ between bookmakers and change every few
seconds. The minimum tells you exactly when a pick still has value.

**Can I see every past signal?** Yes. Everything is in the public record, including losses and voids.

**How do I know you did not edit the record?** Download `events.jsonl` and run `verify_chain.py`. If one past entry
had been changed, the check fails.

---

*QuantEdge Pro BETA · 18+ · Bet responsibly · Past results do not guarantee future results.*
