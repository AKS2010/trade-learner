# Module 7: Review. Journal, metrics, psychology

**Goal:** a review loop that turns trades into evidence, and habits that keep emotions from rewriting the rules.

## 7.1 Why review matters

Barber, Lee, Liu and Odean found that losing day traders keep trading at almost the same rate as winners: most people **don't learn from results**. Chague et al. found no evidence of learning either. The difference between experience and improvement is a review process that forces you to look at numbers, not feelings.

## 7.2 What to log (every trigger, taken or not)

| Field | Example |
|---|---|
| Date, time, instrument, setup | 2027-01-12, 09:42, NIFTY fut, N1 ORB long |
| Context | Daily up; gap +0.2%; VIX 13; no events |
| Planned entry / stop / target | 26,105 / 26,040 / 26,235 |
| Taken? If not, why | Taken |
| Actual fill, exit, exit reason | 26,108 / 26,232 / target |
| Gross R, cost R, net R | +1.91 / 0.07 / +1.84 |
| MFE / MAE (best / worst R reached) | +2.1 / −0.3 |
| Rule followed? Which broken? | Yes |
| Emotion before / after (1-5) | Calm 2 / Calm 2 |
| Screenshot | link |
| One lesson | "Waited for the close; would have chased otherwise" |

**Log skipped triggers too.** If your skipped trades do better than your taken ones, your discretion is costing you money.

## 7.3 The decision journal in this repo

`swing_screener/decisions/` keeps a scored record of views and verdicts, settled automatically. Use it for your daily bias and for judging setups.

```
# a daily directional view (scored after the horizon against the real move)
python -m decisions log --kind view --side bullish --symbol NIFTY --horizon 1 --source manual --rationale "Daily up, gap inside value, VIX low" --confidence 0.55

# a verdict on a setup after a batch of paper trades
python -m decisions log --kind verdict --side watch --strategy N1_ORB_index --source manual --rationale "100 triggers, +0.04R net, adherence 96%"

# capture paper/demo trades and settle everything due
python -m decisions sync

# scorecard
python -m decisions show --recent 20
```

- Views are judged right or wrong over the horizon (a "neutral" view is right if the move is under 1%). Verdicts need at least 5 paper trades to be scored.
- After 50 views you will know whether your morning read is better than a coin. Many people find it isn't; that is valuable to know.

## 7.4 The review cycle

| When | Time | What |
|---|---|---|
| Daily, after the close | 15 min | Log all triggers; mark rule breaks; one lesson. Run `decisions sync` |
| Weekly (weekend) | 60 min | Compute the week's metrics; look at the 3 worst and 3 best trades; check rule adherence; decide **at most one** change, written as a new rule version |
| Monthly | 2 hours | Full metrics on all trades so far; compare with the repo's numbers for the setup; compare taken vs skipped; check the milestone table (Module 8) |
| Every 100 trades | half a day | Decide: continue, change one rule (new variant, restart the count), or drop the setup |

**One change at a time, counted as a new variant.** Changing three things after a bad week is how people overfit their own trading.

## 7.5 Metrics dashboard

Track these in your sheet or the app's journal export:

1. Trades and triggers (and % taken)
2. Expectancy after costs (R), with its standard error
3. Win rate and payoff ratio
4. Profit factor
5. Max drawdown (R) and current drawdown
6. Rule adherence %
7. Average cost in R
8. Taken-vs-skipped expectancy difference
9. Expectancy by time of day and by day type

## 7.6 Psychology: the known traps, and the fixes

| Trap | Evidence | What it looks like | Fix |
|---|---|---|---|
| **Disposition effect** | Shefrin & Statman (1985); Odean (1998) | Taking +0.5R profits quickly, letting −1R become −2R | Orders placed with the entry; exits only by rule |
| **Overconfidence** | Barber & Odean (2000, 2001) | Trading more after wins; bigger size | Fixed size; daily trade cap |
| **Loss aversion / revenge** | Kahneman & Tversky (1979) | Doubling up to "win it back" | Daily −2R stop, enforced |
| **Recency** | | Changing rules after 3 losses | Changes only at the weekly review |
| **Outcome bias** | | Judging a good trade by a bad result | Grade trades by rule adherence, not P&L |
| **Confirmation bias** | | Seeing only charts where the setup worked | Log every trigger; audit drills (N5, G4) |
| **FOMO / boredom** | | Trading the quiet midday | Session window written in the plan |

**A practical routine:** before each session, rate your state 1-5 (sleep, stress). At 4-5 (bad), trade at half size or paper only. Many professional desks use exactly this kind of check.

## 7.7 When to stop a setup

Stop (or drop to audit-only) when, after 100+ trades:

- expectancy after costs is below 0 with t < −1 (a likely loser), or
- adherence is above 95% and expectancy is still below +0.05R (the setup, not you, is the problem), or
- results depend on one month or one stock.

The repo's research uses the same logic: pre-register, test, accept the answer. Apply it to yourself.

## Common mistakes

1. Journalling only winners, or only when it's going well.
2. Reviewing P&L instead of rule adherence.
3. Changing several rules at once.
4. Not logging skipped trades.
5. Treating 20 trades as a verdict.

## Self-check quiz

1. Why log skipped triggers?
2. What does the decision journal do with a "neutral" view?
3. You had 3 big losses this week. What can you change, and when?
4. Name the disposition effect and its fix.
5. After 100 trades, adherence 97% and expectancy −0.02R. What does that tell you?

<details><summary>Answers</summary>

1. To measure whether your discretion helps; if skipped trades outperform taken ones, your filter is costing money.
2. It is judged right if the price moves less than 1% over the horizon.
3. At most one rule, at the weekly review, recorded as a new variant with a fresh count.
4. Selling winners too early and holding losers too long (Shefrin & Statman; Odean). Fix: stop and target orders with the entry; exits only by rule.
5. You traded the setup as written, and the setup has no edge. Drop it or redesign it as a new hypothesis.
</details>

## Practice drill (start today)

1. Create your journal sheet (Module 6 drill) with the fields in 7.2.
2. Log a decision-journal `view` every trading day for the next 20 days, even with no trade.
3. Every weekend, write a one-page review: metrics, 3 best and 3 worst trades, adherence, one change (or "no change").
