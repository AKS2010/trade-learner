# Gold track, Module G4: Setups, written as rules, with the repo's test results

**Goal:** know the gold intraday setups that are worth practising, the ones that are popular but failed, and the exact rules for each.

> **Read first.** The gold desk has tested 37+ intraday candidates (`GOLD_INTRADAY_RESEARCH.md`, RESEARCH_LOG E001-E010 and the MT5 regime study). **One** passed the gates, only just and on about 10 weeks of proxy data (`orb_m5`). A few are near misses. **The robust gold systems in the repo are D1 and H4 trend systems**, which held up on 11-12 years of the owner's MT5 bars. Intraday gold stays research. All times below are **UTC**; add 5:30 for IST, add 2 (winter) or 3 (summer) for the repo's MT5 server time.

## Sizing and stop rules for every gold setup

- **Risk 0.25% of the book per trade while learning** (the repo's money math for the two-strategy book also uses 0.25%).
- **Lots = risk in $ ÷ (stop distance in $ × 100)** for a standard 100-oz contract. On a $10,000 demo with 0.25% risk ($25) and a $5 stop: 25 ÷ (5 × 100) = 0.05 lots. Check your broker's contract size.
- **Stops are ATR-based** (gold's typical move changes a lot between regimes). The minimum stop must be several times the spread: the repo's engine refuses stops smaller than 4× the cost.
- **Never hold a new entry through 12:25-12:40 or 13:55-14:05 UTC** (summer; one hour later in winter) on CPI, NFP and FOMC days.

---

## Setup G1: London / New York opening range breakout (M5) — the repo's only passing intraday system

| Field | Rule (as coded in `forex/scalping.py::orb_orders`) |
|---|---|
| Market | XAUUSD |
| Timeframe | M5 |
| Window | London: range 07:00-07:15 UTC (London 08:00 in winter is 08:00 UTC; the code uses 07:00 UTC all year). New York: range 09:30-09:45 New York time. Entries up to 90 minutes after the range |
| Context | The 15-minute range must be between 0.5× and 4× ATR(14, M5): not a dead open, not a news spike |
| Entry | First M5 **close** beyond the range high (long) or low (short); fill at the next bar's open |
| Stop | The other side of the range |
| Target | 1.5 × the range height from entry |
| Time exit | 180 minutes after the session start |
| Invalidation | No close beyond the range within 90 minutes: no trade that session |
| No-trade | US data inside the window (most NY-session NFP/CPI days: 08:30 data comes *before* the 09:30 range but leaves it distorted, check the range filter); range outside 0.5-4 ATR; spread more than 2× normal |
| Sizing | 0.25% risk |
| Repo status | **Champion, borderline.** OOS 73 trades, PF 1.47, **+0.102R** (gate 0.10R), 62% of windows profitable, Monte Carlo loss 8.6%. **All profit came from shorts in a falling stretch** (shorts +0.15R, longs −0.26R); about breakeven with wide costs. The desk's advice: paper only, re-judge on MT5 history |
| Honest read | The best intraday gold result in the repo, and it might be a regime artefact. On 11 years of MT5 M5 bars "every M5/M15 variant [was] rejected" |

**Practise on paper:** the app already paper-trades `orb_m5` automatically. Your drill: for 40 sessions, mark the London and NY ranges by hand in TradingView replay and log each trigger. Then compare your list with the app's orb_m5 paper trades. Do they match? Where you would have skipped, was skipping right?

---

## Setup G2: Trend dip (H1 RSI(2) pullback inside the daily trend) — near miss

| Field | Rule (as coded in `forex/intraday.py::trend_dip_orders`) |
|---|---|
| Market | XAUUSD |
| Timeframe | D1 for trend, H1 for entry |
| Window | Signals 07:00-19:00 UTC; flat by 21:00 UTC |
| Context | Daily trend up (long only) or down (short only) |
| Entry | H1 RSI(2) below 10 in an uptrend (above 90 in a downtrend), on the bar close; fill at the next open |
| Stop | 2 × ATR(H1) from entry |
| Target / exit | The first H1 close back above the 5-period EMA (long) — usually within a few hours — or 21:00 UTC |
| Invalidation | Daily trend flips before entry |
| No-trade | US data in the next hour; Friday after 18:00 UTC |
| Sizing | 0.25% risk |
| Repo status | **Near miss.** OOS 175 trades, **66% winners, PF 1.28, +0.08R** (gate 0.10R), 80% of windows profitable, robustness 100%. Not a bull-market artefact: shorts +0.14R, longs +0.03R. Waiting for MT5 multi-year validation |
| Honest read | A documented effect (short-term reversal inside a trend) on a timeframe where costs are small. The second-best gold intraday lead |

**Practise on paper:** log every H1 RSI(2) < 10 (uptrend) or > 90 (downtrend) signal for 8 weeks with its outcome. Then compare: if you had *skipped* the signals you "didn't like", would results have been better or worse? (This tests whether your discretion adds anything.)

---

## Setup G3: Overnight long (time-based) — near miss, from the literature

| Field | Rule |
|---|---|
| Market | XAUUSD |
| Entry | Buy at 23:00 UTC (start of the gold day) |
| Exit | Sell at 13:00 UTC (before the COMEX day session) |
| Stop | Wide ATR stop for disasters only |
| Repo status | **Near miss.** OOS 312 trades, 55% winners, PF 1.18, +0.07R, 80% of windows profitable. Daily R correlation with trend_dip is only 0.08, so together they diversify: the two-strategy book had 57% positive days, +0.11R/day, Sharpe 1.84 OOS, about **+6-7% a year at 0.25% risk**: small, steady, unproven |
| Literature | Blose & Gondhalekar (COMEX 1985-2012): overnight up, US day down, weakening over time |
| Honest read | A real effect that is shrinking; may vanish in falling markets. The desk wants 2013-2015 and 2021-2022 checked before any use |

**Practise:** nothing to "practise" in execution; follow it in the app's paper results and watch whether it holds in the 2026 down-trend.

---

## Setup G4: Asia range sweep at the London open (ICT "Judas swing") — rejected

| Field | Rule |
|---|---|
| Window | London open 07:00-10:00 UTC |
| Context | Asia range (23:00-07:00 UTC) is marked |
| Entry | London runs one side of the Asia range, closes back inside on M5, then breaks the last M5 swing the other way (MSS). Enter at the FVG of that move |
| Stop | Beyond the sweep extreme |
| Target | The opposite side of the Asia range, then the previous day's high/low |
| Repo status | **Rejected.** E009 on 84,653 real MT5 M5 bars (15 months, median spread $0.42): ICT London + NY AM as taught: 360 trades, **PF 0.83, −0.13R**. Asia-only variant PF 1.06; PDH/PDL-only PF 1.09 on 18 trades. The older `asia_sweep_*` strategies are labelled "not the ICT model" |
| Honest read | The 4 Dec 2026 chart (Module G0) looks like a textbook example. The average of 360 examples lost money |

**Practise on paper:** audit, don't trade. Screenshot 30 London sessions where Asia's high or low was taken. Mark continuation vs reversal. Compare with the repo's 12-year figure (about 30% / 30%).

---

## Setup G5: Previous day high/low breakout — rejected

| Repo finding | Detail |
|---|---|
| First M5 close beyond PDH/PDL, ±0.5 daily ATR the same day | Continuation about 30% vs failure about 30% **in every year** 2016-2026; only 2025 had an edge (39% vs 30%) |
| Williams volatility breakout (open ± 0.6 × prior range) | PF 0.95, 0% of windows profitable |
| Crabel NR7 breakout | −0.47R |
| Owner's Trendline/PDH/PDL EA | Reproduces the owner's MT5 report 2022-26 (+23.8R) but **−36R in 2016-21** |

Daily-range breakouts fail on gold. **Skip.**

---

## Setup G6: Trading the US data release — rejected after costs (but the move is real)

| Field | Rule |
|---|---|
| A: momentum | Enter 5 minutes after the 08:30 NY bar if its body ≥ k × ATR |
| B: OCO straddle | Buy-stop and sell-stop ±0.5 ATR around price before the release; stop 1 ATR, target 3 ATR |
| Repo status (8 Dec 2026, MT5 M5 2016-2026) | A: **0 of 75 configurations positive even in training**; test PF 0.54. B: **gross +0.26R (train) / +0.31R (test), positive 11 of 11 years**: a real follow-through effect. With realistic news spread and slippage: PF 0.27. Breaks even only near $0.45/oz all-in, which is unrealistic at a release. NFP-only: 57 trades, too few |
| Status | A real-tick test (`mt5/XAU_NewsStraddle.mq5`) is waiting to be run on the demo; the verdict stays rejected until then |
| Honest read | The textbook example of an effect that exists but that costs eat. Whipsaw (both sides hit) was 29% of test trades |

**Practise:** on the demo only, log the real spread and slippage for a few NFP releases (`mt5/NEWS_STRADDLE_TEST.md`). That is data the desk needs.

---

## Setup G7: CRT (candle range theory) and other reel ideas — rejected

| Idea | Repo result |
|---|---|
| CRT H1 (sweep of the previous 4h candle + FVG) | Proxy champion (65 trades, +0.23R), then **failed on 11 years of MT5 H1: 539 trades, PF 1.05, +0.03R** |
| CRT M5 (faithful to the reel) | PF 0.53, −0.22R |
| EMT (exhaustion mean theory) | M5 +0.22R but only 25% of windows profitable; M15 −0.17R |
| 15-minute break-retest with 1:1 target | M15 PF 0.84, H1 PF 0.77 |
| RSI(2) trend on M5 | 6,885 trades, PF 0.58, negative every year |

**Lesson:** a result on 2 years of trending proxy data is a hypothesis, not an edge. CRT's fall from "champion" to PF 1.05 on real history is the clearest example in the repo.

---

## Where the robust gold edge actually is (for context)

| System | Timeframe | MT5 2015-2026 (fixed parameters, costs) |
|---|---|---|
| tsmom120 (time-series momentum) | D1 | 51-79 trades, PF 2.81-3.39, +0.29 to +0.41R, 83% positive years |
| H4 trend variants (e.g. 9c278348cf) | H4 | 283-364 trades, PF 1.36-1.41, +0.21R, positive 7-8 of 11 years |
| H1 trend (8f7850e22e) | H1 | 512 trades, PF 1.24, +0.14R, 8 of 11 years |

These are swing systems that hold for days. If your goal is to make money from gold rather than to day trade it, the evidence points here.

## Summary table

| Setup | Status | Use |
|---|---|---|
| G1 London/NY ORB M5 | Borderline pass (73 trades, shorts only) | Paper candidate #1 |
| G2 Trend dip H1 | Near miss (+0.08R, 175 trades) | Paper candidate #2 |
| G3 Overnight long | Near miss (+0.07R) | Watch in the app |
| G4 Asia sweep / Judas | Rejected (PF 0.83) | Audit only |
| G5 PDH/PDL breakout | Rejected | Skip |
| G6 News trading | Gross real, net rejected | Collect real-tick data |
| G7 CRT and reel ideas | Rejected on real history | Skip |

## Common mistakes

1. Trusting a gold result from 2024-2026 only (one regime: a strong bull, then a crash).
2. Setting stops in fixed dollars when ATR has doubled.
3. Trading NY ORB on CPI day without noticing the range is a news spike.
4. Calling the 4 Dec 2026 chart "proof" of the Judas swing.
5. Sizing in lots without converting the stop into dollars per lot.

## Self-check quiz

1. Write the G1 rule: range times, range filter, entry, stop, target, time exit.
2. Why is the desk cautious about G1 even though it passed?
3. What makes G2 different from the rejected `rsi2_trend_m5`?
4. What did the news straddle make before and after costs?
5. What happened to `crt_h1` on 11 years of MT5 data?

<details><summary>Answers</summary>

1. 15-minute range from 07:00 UTC (London) and 09:30 NY (New York); range 0.5-4× ATR(14, M5); first M5 close beyond, fill next open, within 90 minutes; stop at the other side; target 1.5× range; exit after 180 minutes.
2. Only 73 OOS trades over about 10 weeks; +0.102R vs a 0.10R gate; all profit from shorts in a falling stretch; about breakeven with wide costs; not confirmed on MT5 history.
3. G2 uses the D1 trend and H1 bars, with a quick exit at the 5 EMA; costs are small relative to H1 moves. rsi2_trend_m5 trades M5 where costs are a much bigger share of each move.
4. Gross +0.26R train / +0.31R test; after realistic news costs PF 0.27.
5. PF 1.05, +0.03R on 539 trades: rejected.
</details>

## Practice drill: the 8-week gold log

1. Choose G1 or G2 (not both, at first).
2. Every session in its window, record every valid trigger in TradingView replay or live on the MT5 demo **without placing orders** for the first two weeks.
3. From week 3, paper-trade the triggers on the demo with 0.25% risk, the stop placed with the order, and the news blackout respected.
4. At 8 weeks compute: trades, expectancy after the spread you actually saw, win rate, max drawdown in R, rule adherence. Compare with the repo's numbers above.
