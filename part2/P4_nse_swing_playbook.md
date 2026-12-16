# Part 2, Module P4: NSE swing playbook (hold days to weeks)

**Goal:** six hand-traded swing setups for NSE stocks, each written as rules you can follow, with what to look for on the chart that a scanner can't judge, and the desk's evidence.

**Why swing first:** for a part-time trader on NSE, swing is where the evidence is stronger. Costs are about 0.15% per side against stops of 5-8%, so cost is only about 0.04-0.06R per trade (compare intraday's 0.45R). The desk's v6 Leader Pullback beat random entries in 11 of 12 years, and the Market Lens breakout passed its out-of-sample gates. Both are still paper-only, and both had a weak 2026 (low breadth).

## Common rules for every setup

| Rule | Value |
|---|---|
| Universe | Liquid NSE stocks: median turnover ≥ ₹10-20 cr/day, price ≥ ₹50, not in F&O ban, no results in the next 3 sessions (unless the setup *is* the results gap) |
| Market filter | Regime word *press* or *select* (Module P1). In *wait*, paper only |
| Risk per trade | 0.25% of the book (0.5% only for A+ after 100 logged trades) |
| Max open positions | 6-8; max 2 per sector |
| Stop | Placed at entry, at a chart level; never more than 8% (or 3 ATR) below entry; never moved down |
| Early exit | Breakout closes back inside the base within 3 days, or the stock is flat after 10 sessions while the market rises |
| Profit-taking | Sell 1/3 at +2R or after 3-5 strong days; raise the stop to breakeven + costs; trail the rest with the 10- or 20-day average (close below = exit) |
| Entry timing | On the daily close (15:15-15:25 provisional) or the next day's opening-range high. The desk found buying at the signal close beat the next open by +0.06 to +0.09R (E021/E024), because strong closes tend to gap up |

---

## S1. Leader pullback (the v6 idea, done by hand)

| Field | Rule |
|---|---|
| What to look for | An RS leader (top 20% RS rank, sector in the top 4) in a Stage 2 trend that pulls back **calmly** to its 10, 20 or 50-day average: smaller candles, volume below average, no big red days |
| The judgement | Is it a *pause* (orderly, low volume) or *distribution* (wide red bars on high volume)? Only buy pauses |
| Trigger | The first day that closes above the prior day's high after touching the average; or an inside day at the average, then a break of its high |
| Stop | Below the pullback low, max 8% / 3 ATR (the v6 engine uses max(close − 3 ATR, close − 8%)) |
| Target / exit | 1/3 at +2R; trail the rest under the 20-day; v6 exits the rest on a close below the prior 30-day low |
| No-trade | Pullback below the 50-day on heavy volume; third or later pullback after a long run; sector rolling over |
| Desk evidence | v6 Leader Pullback: Nifty 500 avg R by year from −0.22 to +2.74; beats random entries in 11 of 12 years (+0.43R edge). 2026: −0.28R, PF 0.53 (weak market). Coded 20-EMA pullback from the PDF guides (ema20_pb): **rejected**, OOS PF 1.01 (E043) |
| Honest read | The idea has the longest record on the desk. The hand-traded part that may add value is refusing "pullbacks" that are really distribution |

**Practise:** for 30 evenings, open the desk's v6 signals (Signals → swing). For each, decide "pause or distribution?" from the chart and write it down. Compare your yes/no with the shadow book's results after 20 sessions.

---

## S2. Tight-base breakout (VCP / Market Lens)

| Field | Rule |
|---|---|
| What to look for | Stage 2 (50 > 150 > 200 rising), Nifty above its 200-day, a base of 2-10 weeks that contracts left to right, volume drying up, pivot = top of the last contraction |
| The judgement | Base quality (P2.2), overhead supply, catalyst, sector |
| Trigger | A close above the pivot on ≥ 1.5-2× volume, closing in the top 25% of the day. Conservative (the desk's champion): wait for a **second close above the breakout candle's high**, buy the next open |
| Stop | Breakout candle's low (champion), or the last contraction's low; max 8% |
| Target / exit | Champion: 3R or 60 sessions. Discretionary: 1/3 at 2R, trail with the 10/20-day |
| No-trade | Base deeper than 25-30% (too loose); 4th+ base; breakout candle over 8% (chasing); results within 3 days |
| Desk evidence | **Market Lens champion `mlens_bo` 91d838df2d: OOS 1,720 trades, PF 1.47, +0.22R**, stable in 62% of years, Monte Carlo 95% drawdown −20% (E043). Pinned to the paper book. The as-written guide version: −0.05R. The raw scan without confirmation: untested |
| Base rate | In the P2 scan, 53% of raw tight-base breakouts broke the breakout-day low within 10 days. The confirmation close, market filter and grading are what matter |

**Charts:** DIVISLAB (worked) and INFY (failed) in Module P2.4.

**Practise:** every weekend, take the Market Lens scanner list and grade each name with the P2 scorecard. Paper-trade only A and A+. After 30 trades compare with the champion's paper trades (Trades → books).

---

## S3. Episodic pivot (results / news gap)

| Field | Rule |
|---|---|
| What to look for | A gap up of ≥ 5-10% on results or major news, volume ≥ 3-4× average **in the first 30-60 minutes**, out of a base or a long sideways period (not after a long run). Earnings growth that is accelerating |
| The judgement | Is the news a real change (earnings surprise, big order, new business) or a one-off? Is the stock under-owned (long base, low interest) so new buyers will keep coming? |
| Trigger | Buy above the opening-range high (first 15-60 minutes) on the gap day, or the close if it closes in the top third |
| Stop | The gap day's low (or the opening-range low if tighter and ≥ 1 ATR away) |
| Exit | 1/3 after 3-5 days or +2R; trail the rest with the 10/20-day. Exit fully if it closes below the pre-gap close (the gap failed) |
| No-trade | Gap that closes below its open on heavy volume; gap into a big prior high; market in *wait*; gap > 20% on small caps (very wide stop) |
| Evidence | **A:** post-earnings announcement drift (Bernard & Thomas, 1989-90): positive surprises keep drifting for weeks. Practitioner form: Kristjan Kullamägi's "episodic pivot" (second-hand summaries: [Sykes](https://timothysykes.com/blog/qullamaggie/), [Chartmill](https://chartmill.com/documentation/stock-screener/technical-analysis-trading-strategies/494-Mastering-the-Qullamaggie-Episodic-Pivot-Setup-A-Flexible-Stock-Screening-Approach)). **Desk: not tested as a strategy.** P2 base rate: 34 gaps, 32% ran +10% in 30 days without breaking the gap-day low; 41% broke it within 10 days |

![POWERINDIA daily: results gap that held and ran](../charts/nse_ep_powerindia_feb2026.svg)

**POWERINDIA, 6 Feb 2026:** gap from ₹19,199 to ₹20,900 (+8.9%) on 4.4× volume, closed strong at ₹21,871. It never traded below the gap day's close in the next 30 sessions and reached ₹26,325 (+20%).

![POWERINDIA daily: the next results gap, which failed](../charts/nse_ep_powerindia_aug2026.svg)

**Same stock, 10 Aug 2026:** gap from ₹32,600 to ₹35,000 (+7.4%) on 6× volume, closed ₹36,050. This time it came after a long run (late stage, not out of a base), stalled at ₹36,590, and fell to ₹29,645, below the pre-gap close. The rule "exit if it closes below the pre-gap close" cut the loss to about 10%; a stop at the gap-day low (₹34,225) cut it to about 5%.

**Lesson:** the same stock, the same kind of news, a similar gap. The difference was **where in its trend** the gap happened: out of a base (Feb) vs after a long run (Aug).

**Practise:** keep a results calendar (NSE corporate announcements). For every gap ≥ 5% on ≥ 3× volume in liquid names, log the setup, your grade, and the 30-day outcome. You need about 50 before you know anything.

---

## S4. Weekly breakout and retest (the S/R course swing method)

| Field | Rule |
|---|---|
| What to look for | A major horizontal level on the **weekly** chart (tested 2+ times over months) |
| Trigger | Breakout M1: a weekly close above the level, and the next week also closes above, buy that close. Retest M2: after the breakout, a pullback to the level that holds on a weekly close, buy |
| Stop | Weekly close back below the level (the course's "close-based" stop) or a fixed % under it |
| Target | Next weekly resistance or the measured move |
| Desk evidence | Runs in the main swing paper book; no swing backtest figures yet. The intraday version (same ideas on 15m) was rejected. A bug where an unfinished week was treated as closed was fixed 15 Dec 2026: **only judge a weekly close on Friday after 15:30** |
| Honest read | Unproven on the desk. Weekly levels are watched by many, so it is a reasonable framework |

---

## S5. Sector rotation leader

| Field | Rule |
|---|---|
| What to look for | A sector moving from "lagging" to "improving/leading" (on a relative-rotation view: sector RS rising and its momentum rising), and the **first or strongest stock** in it to break out |
| How on the desk | Markets → sectors over 4-6 weeks; Smart Money board's leading sector; Overview's "Top RS-rank gainers" |
| Trigger / stop / exit | Use S1 or S2 rules on the chosen stock |
| Evidence | **B:** industry momentum (Moskowitz & Grinblatt, 1999). RRG sectors were not codable on the desk (no point-in-time sector map, E043) |
| Honest read | Good for choosing *where* to look; the entry still needs S1/S2 |

---

## S6. Undercut and rally (failed breakdown, Wyckoff spring)

| Field | Rule |
|---|---|
| What to look for | A stock in a long-term uptrend (above a rising 200-day) dips under an obvious low (prior swing low, base low), triggering stops, then **closes back above it within 1-3 days** on rising volume |
| Trigger | The close back above the undercut low, or the next day's break of that day's high |
| Stop | Below the undercut low |
| Exit | Prior swing high, then trail |
| No-trade | The stock is below a falling 200-day (that's a downtrend, not a shakeout); the undercut is on bad news |
| Evidence | **C** practitioner (Wyckoff; "undercut & rally"). The intraday version (sweep reversal) was rejected (E008, E037); daily untested |

---

## Swing short selling (a note)

NSE cash doesn't allow overnight shorts; swing shorts need stock futures or puts. The mirror of S2 (breakdown from a topping base below a falling 50/200) works the same way but faster and more violently. The desk did not test swing shorts (E043). Paper only.

## Common mistakes

1. Buying extended stocks far above the 10/20-day average ("chasing").
2. Averaging down on a swing loser.
3. Holding through results without meaning to.
4. Taking 10 positions in one sector because "the sector is hot".
5. Selling all of a winner at +1R and holding all of a loser to the stop.

## Self-check quiz

1. Why is swing cheaper than intraday in R terms on NSE?
2. What separates a "pause" from "distribution" on a pullback?
3. What are the champion breakout's entry, stop and exit?
4. What was different between POWERINDIA's February and August gaps?
5. When can you judge a weekly close?

<details><summary>Answers</summary>

1. Costs of ~0.3% round trip against 5-8% stops are about 0.04-0.06R; intraday stops of ~0.22% make the same kind of cost ~0.45R.
2. A pause has smaller candles and below-average volume; distribution has wide red bars on above-average volume.
3. Entry at the next open after a close above the breakout candle's high (tight 15-day box ≤ 18%, ≥ 60% body, volume ≥ 2×, Nifty > 200-day, 20 > 50 > 200); stop at the breakout candle's low (max 8%); exit at 3R or 60 sessions.
4. February came out of a base (early); August came after a long run (late stage), stalled and fell below the pre-gap close.
5. Only after the Friday close (15:30); an unfinished week's bar is not a close.
</details>

## Practice drill (8 weeks, paper book)

1. Choose **S1 or S2** as your main setup and **S3** as your second.
2. Every evening run the P1 routine. Grade candidates with the P2 scorecard.
3. Paper-trade A and A+ setups only, at 0.25% risk, with the common rules above.
4. Log each in the journal sheet and as a decision-journal `view` (horizon 10-20 days).
5. At 8 weeks: trades, expectancy after 0.15%/side costs, average win/loss, max drawdown, adherence, and A+ vs A results.
