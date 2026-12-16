# Part 2, Module P2: Reading a chart like an experienced trader

**Goal:** learn the judgements that separate a tradable setup from one that only matches a rule. These are the things code struggles with: *quality*, *context* and *character*. You will finish with a scorecard you fill in for every candidate.

**A warning first, from the desk's own data.** Every chart in a course or a video is picked after the fact. To show you what the *average* textbook setup looks like, here is a count on the repo's daily bars:

| Pattern (liquid NSE stocks, ≥ ₹50 cr/day, Jun 2025 – Dec 2026) | Events | Ran +15% within 20 days without breaking the breakout-day low | Broke the breakout-day low within 10 days |
|---|---|---|---|
| Stage 2 trend (50 > 150 > 200 SMA) + 15-day base ≤ 10% deep + breakout close on ≥ 2× volume | 465 | **8%** | **53%** |
| Results-type gap ≥ 6% on ≥ 4× volume, closing at or above the open, above the 200 SMA | 34 | **32%** (+10% in 30 days) | **41%** |

(Facts from a quick scan on `prices.parquet`; events overlap and the universe is today's listed stocks, so treat them as rough base rates, not a backtest.)

So more than half of "perfect" breakouts went back below the breakout day's low within two weeks, in a period when breadth was weak. **That is normal.** The professional answer isn't a better pattern; it is: (1) trade only when the market and the sector help, (2) cut the failures fast and small, (3) let the few that work run, and (4) grade setups so you take more of the best ones. The desk's tested version of this idea (the Market Lens breakout, which adds a confirmation close and a market filter) made **+0.22R per trade out of sample** with a profit factor of 1.47, which means it was still wrong more often than right.

## P2.1 Relative strength: how the stock behaves when the market doesn't help

**What it is:** a stock's performance against the index (Nifty 500 for stocks; for gold, against the dollar and against silver/miners).

**What the screen shows:** RS rank and RS change (Watchlist, Overview). **What only you can judge:**

- **Behaviour on bad days.** On a day Nifty falls 1.5%, does your stock fall 3% (weak), 1% (normal) or close green (strong)? Leaders hold up during corrections and are the first to make new highs when the market turns.
- **The RS line's shape.** Plot stock ÷ Nifty on TradingView (`DIVISLAB/NIFTY`). An RS line making a new high *before* price does is a classic early sign.
- **Sector agreement.** Is the stock strong with its group, or alone?

**Evidence: A.** Momentum (past winners keep winning for 3-12 months) is one of the best-documented effects in finance (Jegadeesh & Titman, 1993, *J. of Finance*; industry momentum, Moskowitz & Grinblatt, 1999). On NSE the desk found it present but weak recently: the top 20 by 12-1 momentum beat equal weight by only +1.4%/yr (E037). The v6 Leader Pullback engine, built on RS leaders, beat random entries in 11 of 12 years.

## P2.2 Base quality: constructive or sloppy

A **base** is a sideways rest after an advance. A breakout from a good base works more often than one from a poor base (practitioner experience: O'Neil, Minervini, Weinstein; not formally tested here).

| Constructive (look for) | Sloppy (avoid) |
|---|---|
| Swings get **smaller from left to right** (e.g. 18% → 9% → 4%): a volatility contraction | Swings stay wide or grow |
| **Volume dries up** in the last part of the base (sellers are exhausted) | Heavy volume on down days inside the base |
| Closes cluster near the top of the base; **tight closes** day after day | Closes scattered; long wicks both ways |
| A **shakeout**: a quick dip under the base low that recovers in 1-3 days (Wyckoff "spring") | A break of the base low that keeps going |
| Base forms **above** a rising 50-day average | Base sits below or around a flat or falling 50-day |
| First or second base after a new uptrend starts | Fourth or fifth base after a long run (late stage; more failures) |
| Little **overhead supply** (no big prior highs just above where old buyers want out) | A prior high 3-5% above the pivot, where trapped holders sell |

**Volatility contraction pattern (VCP), in ASCII:**

```
            ___        first pullback 18%
   ___/‾‾‾\/   \   /\        second 9%
  /             \_/  \ /\ /‾‾   third 4%  <- pivot = top of the last contraction
                      V  V      volume: |||| ||| || |  (drying up)
                                 breakout on volume 2-3x average -> entry
```

**Evidence: C.** VCP and CAN SLIM are practitioner methods (Minervini, *Trade Like a Stock Market Wizard*; O'Neil, *How to Make Money in Stocks*). There is a documented "high-volume return premium" (stocks with unusually high volume tend to rise over the next month: Gervais, Kaniel & Mingelgrin, 2001, *J. of Finance*), which supports the volume-on-breakout part. The desk's coded "tight box" version is the Market Lens champion (+0.22R OOS).

## P2.3 The character of the breakout day

Ask these on the day it breaks:

1. **Where did it close?** Top 25% of the day's range = buyers kept control to the bell. A breakout that closes in the middle or bottom of its range is suspect.
2. **Volume:** at least 1.5-2× the 20-day average. Low-volume breakouts fail more often (practitioner view; consistent with the volume premium).
3. **Did it gap and hold?** A gap above the pivot that holds the first hour is strong.
4. **Follow-through:** a good breakout usually *works right away*. If day 2-3 closes back inside the base, the odds have changed. Many professionals exit at that point rather than at the full stop.
5. **Size of the move:** a breakout day of 2-3× ATR is very extended; buying its close puts the stop far away. Wait for a pullback or use the next day's opening range (P4).

## P2.4 Two real breakouts, same rules, opposite results

![DIVISLAB daily: Stage 2 trend, tight base, breakout on 3.2x volume](../charts/nse_base_breakout_divislab_2026.svg)

**DIVISLAB, 14 Jul 2026.** The 50 SMA had turned up above the 150 and 200 after a spring base. A 15-day, 7%-deep base, then a breakout close at ₹7,188 on 3.2× volume, closing near the high. It never closed back in the base. Two weeks later a second volume thrust (29 Jul) and a gap on 3 Aug took it to ₹8,585, about +19%.

![INFY daily: a textbook breakout that failed](../charts/nse_base_breakout_fail_infy_2026.svg)

**INFY, 16 Jan 2026.** Also a Stage 2 trend, a tight base and a breakout on 2.9× volume (a gap to ₹1,664, close ₹1,690). Day 4 traded down to ₹1,631, below the breakout-day low of ₹1,653. A week later it was below ₹1,620, and by 6 Feb ₹1,507.

**What a pro would have noticed in the moment** (not hindsight): the INFY breakout came from a gap on results day in a large, slow stock in a sector (IT) that was not leading; the next three days closed lower each day (no follow-through); and on day 4 it was back inside the old base. The pro's rule is not "predict which one works"; it is **"exit the one that stops working, early, for a small loss"**. With a stop at the breakout-day low, the INFY loss was about 2% of price; DIVISLAB made about 19%.

## P2.5 Context and catalyst

- **Market:** the regime word from P1 (press / select / wait).
- **Sector:** is the group among the top 3-4? Are other names in it breaking out too?
- **Catalyst:** results, order wins, a policy change, a sector re-rating. A story explains *why* big money is buying; without one, breakouts are often just noise. Use the Toolkit's **News impact** and **Earnings review**.
- **Calendar:** results due in the next few days? Many swing traders don't hold a new position into results.

**Post-earnings announcement drift is evidence A:** stocks that surprise positively keep drifting up for weeks (Bernard & Thomas, 1989-1990). That is the academic root of the "episodic pivot" setup in P4.

## P2.6 Multi-timeframe alignment

| Timeframe | Question | Example |
|---|---|---|
| Weekly | Is the stock in a Stage 2 uptrend (above a rising 30-week MA)? | Weinstein's stage analysis |
| Daily | Is there a setup (base, pullback, gap)? | The base and pivot |
| 60m / 15m | Where exactly is the trigger, and what is the smallest sensible stop? | Opening-range high on breakout day; intraday higher low on a pullback |

Most losing hand-picked trades break one of these: a daily breakout against a falling weekly trend, or an intraday entry against the daily trend.

## P2.7 Anticipation vs confirmation

- **Anticipate:** buy inside the base before the breakout (e.g. at a tight "cheat" area, Minervini's term). Smaller stop, more failures.
- **Confirm:** buy the breakout or the close above the breakout candle's high. Larger stop, fewer failures. The desk's Market Lens champion **waits for a confirmation close** above the breakout candle's high, and the confirmation is part of why it passed while the raw 20-day breakout scan is untested and the as-written guide version lost (−0.05R).
- Beginners should confirm. Anticipation is a skill for after 100+ logged trades.

## P2.8 The setup scorecard

Score every candidate before you plan a trade. Write the score in your journal, so you can later check whether A+ trades really do better.

| Factor | 2 points | 1 point | 0 points |
|---|---|---|---|
| Market regime | Press | Select | Wait |
| Sector | Top 3 group, several names acting well | Middle | Lagging group |
| Relative strength | RS line at new high; held up on down days | RS rank > 70 | Weak RS |
| Trend (weekly/daily) | Stage 2, 50 > 150 > 200 rising | Above 50 and 200 | Below the 200 |
| Base / pattern quality | Contracting, volume dry-up, tight closes | Acceptable | Wide, loose, late-stage |
| Catalyst | Fresh, strong (results, order, policy) | Some story | None, or results due within days |
| Risk | Stop ≤ 1 ATR (swing: ≤ 6-8%) and ≥ 2.5R to the next resistance | Stop OK, room 2R | Stop too wide or no room |

**12-14 = A+**, take full planned risk. **9-11 = A**, take at reduced risk. **7-8 = B**, paper only / watch. **≤ 6 = skip.**

## Common mistakes

1. Falling in love with one pretty chart and ignoring the market.
2. Calling every sideways drift a "base".
3. Buying a breakout that closed at the bottom of its day.
4. Holding a breakout that has closed back inside the base "because the stop isn't hit".
5. Scoring a setup *after* the trade (so it always looks A+).

## Self-check quiz

1. Out of 465 textbook breakouts in the scan, what share broke the breakout-day low within 10 days? What does that mean for stops?
2. List four signs of a constructive base.
3. A breakout closes in the bottom third of its range on 1.2× volume. What do you do?
4. What is post-earnings announcement drift, and how strong is the evidence?
5. Why does the desk's champion wait for a confirmation close?

<details><summary>Answers</summary>

1. 53%. Losses are frequent even with good-looking setups; keep them small and exit early when a breakout fails, so the few big winners pay for them.
2. Any four: contracting swings, volume drying up, tight closes near the top, a shakeout that recovers, base above a rising 50-day, early-stage base, little overhead supply.
3. Skip it or wait: weak close and weak volume are both warning signs.
4. Stocks with positive earnings surprises keep outperforming for weeks after the announcement (Bernard & Thomas). Evidence grade A, across many markets and decades.
5. Waiting for a close above the breakout candle's high filters out many one-day false breakouts; the confirmed version passed the lab's gates while the unconfirmed guide version lost.
</details>

## Practice drill (TradingView, 3 weeks)

1. Each weekend, take the Market Lens and Stage 2 scanner lists from the desk. Pick 10 names.
2. For each, fill in the scorecard (P2.8) **from the chart as of Friday**, before looking at what happens next.
3. Four weeks later, record each one's result (triggered? R if taken with a breakout-day-low stop and a close-back-in-base exit).
4. After 40 scored names, compare average R for A+, A and B. If A+ is not clearly better, your scoring needs work; if it is, you have the beginnings of a real discretionary edge.
