# NSE track, Module N4: Setups, written as rules, with the repo's test results

**Goal:** have every setup written so precisely that two people would take the same trades. Then practise them on paper, knowing in advance what the repo's honest tests found.

> **Read first.** No NSE intraday setup in this module has passed the repo's out-of-sample tests after costs. The repo's broad research program (E026, 175 variants) found **0 strategies** with positive in-sample net results; the independent level-reaction study (E037) found none either. This module teaches the setups because (a) they are what the market's participants trade, so you need to recognise them, and (b) your discretionary reading *might* add something a coded rule misses. The only way to find out is a large, honest paper sample. **The practice step is the point.**

## How each setup is written

| Field | Meaning |
|---|---|
| Market / timeframe / window | Where and when the setup is allowed |
| Context | What must be true before you even look for the entry |
| Entry | The exact trigger, on a **closed** bar |
| Stop | Where you are wrong. Never moved further away |
| Target | Where you take profit |
| Invalidation | What cancels the idea before entry |
| No-trade conditions | Days and situations when you skip it |
| Sizing | How many shares / lots |
| Repo status | What the desk's tests found |
| Practise on paper | How to log it |

**Sizing rule used everywhere (Module 6):** risk per trade = **0.25% of the book while learning** (₹250 on ₹1 lakh), at most 0.5% later. Quantity = risk ₹ ÷ (entry − stop in ₹ per share). For options: quantity in lots such that (option entry − option stop) × lot size × lots ≤ risk ₹; if one lot is too big, **skip**.

**Stop-width rule used everywhere:** on cash stocks, a stop narrower than about **0.5% of price** means costs above 0.2R per trade (Module 1). Either widen the stop (and cut size), or skip.

---

## Setup N1: 15-minute opening range breakout with 8 EMA (from the Trademoves PDF)

| Field | Rule |
|---|---|
| Market | Nifty / BankNifty (futures or ATM options), F&O stocks "in play" (news, results, pre-open volume ≥ 2× normal) |
| Timeframe | Opening range from the 15m chart; entry on 5m |
| Window | Range 09:15-09:30. Entries 09:30-11:00 only |
| Context | Daily trend agrees with the breakout direction (price above / below the 20-day average). Gap, if any, is under 1% (index) |
| Entry (long) | First **5m close above the OR high**, with the close above the 8 EMA and above VWAP. Enter at the next bar's open. Short is the mirror |
| Stop | The other side of the opening range, or the OR midpoint if the range is wide. Must be ≥ 0.5% of price on stocks |
| Target | 2R; or trail the 8 EMA on 5m closes; or square off by 15:10 |
| Invalidation | Price closes back inside the opening range before entry; or the breakout bar is longer than 1.5× ATR(14, 5m) (chasing) |
| No-trade | OR wider than 1.2× the 14-day average first-15-minute range; expiry day after 13:00; RBI policy and Union Budget days until the event is out; F&O ban stocks; more than 2 losses already today |
| Sizing | 0.25% risk; skip if one option lot exceeds it |
| Repo status | **Partly tested.** E023 (noise-ORB, owner parameters): NSE stocks rejected (−6.8% per option trade, PF 0.46); Nifty and BankNifty on **watch** (n = 270, t 0.35). E026/H062 stocks-in-play ORB: gross positive everywhere but **−0.07R net**, in the `e026` shadow book. H065: waiting until 09:30 improved 13 of 32 variants, none became positive. The 8 EMA filter itself was not separately tested |
| Honest read | The best-documented intraday idea in the literature (Zarattini & Aziz 2023), and the closest to break-even on NSE. Still not proven here |

**Chart:** see the 20 Nov 2026 Nifty trend day in Module 2. The first 5m close above the 15-minute OR came early; the trend held the 8 EMA all day.

**Practise on paper:** for 40 sessions, at 09:30 mark the OR on Nifty and two in-play stocks. Log every valid trigger (taken or not) in a sheet: time, entry, stop, 2R target, exit, R before costs, R after costs (0.03% index futures, 0.10% stocks). Compare your list with the `e026` shadow book entries for H062 in the app (filter "E026 research").

---

## Setup N2: Gap and failure at yesterday's high or low (gap fade)

| Field | Rule |
|---|---|
| Market | Nifty, BankNifty, liquid F&O stocks |
| Timeframe | 5m and 15m |
| Window | 09:15-10:30 |
| Context | Gap open beyond PDH (gap up) or PDL (gap down) by at least 0.3%. No major overnight news that justifies the gap (results, policy) |
| Entry (fade a gap up) | A **15m close back below PDH** after the open. Enter short (or buy PE) on the next 5m open |
| Stop | Above the day's high so far, plus 0.1 ATR |
| Target | T1 = previous close (gap fill); T2 = PDL or 2R, whichever is first |
| Invalidation | Price makes a new high after your signal bar but before entry; or a 15m close back above PDH |
| No-trade | Gap caused by scheduled news (results, RBI); gap larger than 1.5× ATR(14, daily) (runaway gaps); first 15 minutes (wait for the close) |
| Sizing | 0.25% risk |
| Repo status | **Tested as a pattern, rejected.** E037 chart patterns (gap go / gap fade among 28,220 events): gross −0.04 to +0.11R, **net all negative** |
| Honest read | Memorable on days like 23 Nov 2026, invisible in the averages |

**Chart:** the 23 Nov 2026 Nifty chart in Module 2: gap above PDH, back below it within the first hour, gap filled, closed −563 points from the open.

**Practise on paper:** keep a list of every gap ≥ 0.3% beyond PDH/PDL on Nifty for 3 months. For each, record whether the rule triggered and the result. You will probably find about as many "gap and go" days as "gap and fade" days, which is exactly what makes it hard.

---

## Setup N3: Trend-day pullback to VWAP or the 20 EMA (index)

| Field | Rule |
|---|---|
| Market | Nifty, BankNifty |
| Timeframe | 5m entries, 15m context |
| Window | Decide at 10:15; entries 10:15-13:30 |
| Context ("trend day" test at 10:15) | Price has moved ≥ 0.5 × ATR(14, daily) from the open, stays on one side of VWAP, and the first hour closed in its top (or bottom) 25% |
| Entry (long) | Pullback that touches VWAP or the 20 EMA (5m), then a 5m close back up in the trend direction. Enter next open |
| Stop | Below the pullback low, at least 0.3 × ATR(14, 5m) away |
| Target | The day's high so far plus 0.5R, or 2R; square off 15:10 |
| Invalidation | A 15m close on the wrong side of VWAP before entry |
| No-trade | Pullback deeper than 50% of the move from the open (trend may be over); after 13:30; on expiry day afternoon |
| Sizing | 0.25% risk |
| Repo status | **Near miss, watching.** E026 H057 "trend day on indices" (decided at 10:15): gross about **+0.1R in every period**, n = 132 total; net after index costs close to zero. It is in the `e026` shadow book |
| Honest read | The most promising NSE intraday idea in the repo, with far too few trades to judge |

**Practise on paper:** at 10:15 each day, write "trend day: yes/no, direction". Count how often you are right versus the close. Then log the pullback entries that follow. Compare with the H057 entries in the shadow book after 50 days.

---

## Setup N4: Breakout and retest of a 1-hour level (the intraday course's "Retest")

| Field | Rule |
|---|---|
| Market | Nifty, BankNifty options (course instrument); F&O stocks |
| Timeframe | Levels on 1h (drawn before 09:15); confirm on 15m; time on 5m |
| Window | 09:30-13:30 |
| Context | Trend filter: only buy in an uptrend (higher highs and lows on 1h), only sell in a downtrend |
| Entry | A closed 15m candle beyond the level (breakout), then a pullback that holds the level, then a 15m close back in the breakout direction ("confirm"). Enter next open |
| Stop | Beyond the retest low (long). Must be ≥ 0.5% on stocks |
| Target | Next 1h level (T1), R:R at least 2 |
| Invalidation | A 15m close back through the level |
| No-trade | R:R to the next level below 2; level drawn during the session; level less than 0.3% from the entry (no room) |
| Sizing | 0.25% risk |
| Repo status | **Tested, rejected.** The course engine (Bounce / Retest / Retest T2), 11,000+ trades: gross about 0R, **net about −0.45R per trade on cash stocks because the median stop is 0.22% of price** (E013, E014, E026, E041). Retest + confirm was the least bad cell (−0.28R, PF 0.62, n = 637), not chosen in advance. Exits can't fix it (E014, E040) |
| Honest read | The method is a reasonable way to *read* charts. Its numbers show the stop is too tight for NSE costs |

**Practise on paper:** run this setup only with stops ≥ 0.5% (stocks) or on index options with the option stop set by the underlying's level. Log 100 trades. The question you are answering: does a wider stop at the same levels turn gross ≈ 0R into something positive? (The repo has not tested that version; it would be a new pre-registered hypothesis.)

---

## Setup N5: Liquidity sweep reversal at PDH / PDL (ICT / Wyckoff spring and upthrust)

| Field | Rule |
|---|---|
| Market | Nifty, BankNifty |
| Timeframe | 15m level, 5m trigger |
| Window | 09:30-11:30 (ICT "NY AM" equivalent for India is the opening hour) |
| Context | Price runs below PDL (or an obvious equal-lows level) |
| Entry | A 5m close back above PDL, then a 5m close above the last lower high (MSS). Enter at the edge of the fair value gap in that up-move, or at the next open |
| Stop | Below the sweep low |
| Target | Opposite liquidity: the day's high or PDH; at least 2R |
| Invalidation | A new low below the sweep low before entry |
| No-trade | The sweep happens on news; sweep bar longer than 2 × ATR (it may be a real breakdown); after 11:30 |
| Sizing | 0.25% risk |
| Repo status | **Tested, rejected.** E008 ICT 2022 model on NSE indices as taught: 311 trades, **PF 0.69, −0.30R**; best variant −0.16R. Stocks −0.44R. E037: failed-breakout reactions at levels, no edge |
| Honest read | Looks perfect on hand-picked charts; loses on all of them together |

**Practise on paper:** don't trade it; *audit* it. For 30 days, screenshot every PDL/PDH sweep on Nifty and write the outcome. Most people discover that for every clean reversal there is a sweep that simply kept going.

---

## Setup N6: 9 EMA with Fibonacci pivots (from the Trademoves PDF)

| Field | Rule |
|---|---|
| Market | Nifty, BankNifty |
| Timeframe | 5m |
| Window | 09:30-14:00 |
| Entry | Price crosses and closes above the 9 EMA near a Fibonacci pivot support (S1 = P − 0.382 × range); target the next pivot |
| Stop | Below the pivot level |
| Repo status | **Tested via its parts, rejected.** Pivots / CPR: all variants negative on 55 instruments, in both halves, indices included (E024). Fibonacci levels: no better than non-Fibonacci controls (E032). Intraday MA families: all net negative (E026) |
| Honest read | Each ingredient has been tested and failed. Skip as a trading setup; use pivots only as "levels others watch" |

---

## Setup N7: Long build-up / short build-up in stock futures (from the Trademoves PDF)

| Field | Rule |
|---|---|
| Market | F&O stocks |
| Timeframe | End of day signal, next-day intraday trade |
| Entry | Stock closed up with OI up ≥ 5% (long build-up); buy the next day above the first 15m high |
| Repo status | **Tested, rejected.** E039: futures build-up continuation for stocks lost **−0.11 to −0.14R in validation** (t −3.3 to −2.2). Positioning holds a small, real signal (IC 0.03), but smaller than costs |
| Honest read | Use the build-up table as context; not a setup |

---

## Setup N8: Intraday short selling

Shorting is the mirror of every setup above (short in cash MIS, short futures, or buy PE). Differences:

- Falls are faster and gappier than rises; use the same R, accept more slippage.
- The broker must have shares to lend only for delivery shorts; intraday MIS shorts are squared off the same day.
- Repo E040 noticed **shorts did a little better than longs** gross (+0.01 / +0.13R vs −0.03 / −0.14R) on the engine, but that was **post hoc** (found after looking). It is a hypothesis for a pre-registered forward test, not a rule.

---

## Summary table

| Setup | Repo status | Use it for |
|---|---|---|
| N1 ORB + 8 EMA | Stocks rejected; index watch; in-play ORB −0.07R net | Main paper candidate (index, in-play stocks) |
| N2 Gap fade | Rejected (E037) | Recognition; paper log |
| N3 Trend-day pullback | Near miss (H057, +0.1R gross, n = 132) | Main paper candidate (index) |
| N4 Breakout-retest | Rejected at 0.22% stops (E041) | Paper only with wide stops (new hypothesis) |
| N5 Sweep reversal | Rejected (E008, E037) | Audit, don't trade |
| N6 9 EMA + Fib pivots | Rejected (E024, E032) | Skip |
| N7 OI build-up | Rejected (E039) | Context only |
| N8 Shorts | Hypothesis (E040 post hoc) | Pre-registered forward test |

## Common mistakes

1. Changing the rule after a loss ("I should have waited for the 15m close"). Change rules only at the weekly review, and count it as a new variant.
2. Logging only the trades you took. Log every valid trigger, so you can see what you skipped.
3. Taking N4 with a 0.2% stop because "the level is right there".
4. Trading N5 because the last three examples on social media were perfect.
5. Running five setups at once. Pick **one** (N1 or N3) for the first 100 trades.

## Self-check quiz

1. Write the full N1 rule from memory: window, entry, stop, target, two no-trade conditions.
2. What did E008 find for the ICT model on NSE indices?
3. Why does N4 lose on cash stocks even though its gross edge is about zero, not negative?
4. Which two NSE setups are the best paper candidates, and why?
5. You see a gap up of 1.8 × daily ATR on results news. Which setup applies?

<details><summary>Answers</summary>

1. Window 09:15-09:30 range, entries 09:30-11:00; first 5m close beyond the OR with close beyond 8 EMA and VWAP, enter next open; stop at the other side of the OR (≥ 0.5% on stocks); target 2R or trail 8 EMA, flat by 15:10. No-trade: OR > 1.2× its 14-day average, RBI/Budget days, expiry afternoon, F&O ban, two losses already.
2. 311 trades, PF 0.69, −0.30R per trade as taught; best of 13 variants −0.16R.
3. Its median stop is 0.22% of price, so 0.10% round-trip costs are about 0.45R per trade.
4. N1 on index / in-play stocks (closest to break-even, literature support) and N3 (H057 near miss, gross +0.1R). Both still unproven.
5. None. It is a news gap larger than 1.5× ATR: no-trade for N2; N1 would need the OR filter, which a gap that large usually breaks.
</details>

## Practice drill: the 100-trigger log

1. Choose N1 or N3. Write its rules on one page and pin it next to your screen.
2. For the next 100 valid triggers (taken or not), log: date, time, instrument, direction, entry, stop, target, exit, exit reason, gross R, cost R, net R, "rule followed? yes/no", screenshot link.
3. Use the app's paper book for the trades you take, and the decision journal for your pre-market `view`.
4. Do not change a rule during the 100. At the end, compute expectancy after costs, win rate, average win/loss, max drawdown in R and rule adherence (Module 7). Compare with the repo's numbers above.
