# Module 2: Chart reading. Structure, levels, candles and sessions

**Goal:** look at any intraday chart and describe, in plain words, what the market is doing: trend or range, where the important levels are, what the last candles say, and what time of day it is.

## 2.1 Timeframes: one to decide, one to act

Professionals use a **top-down** stack. Pick one stack and keep it.

| Job | NSE (index, F&O stocks) | Gold (XAUUSD) |
|---|---|---|
| Context: trend and big levels | Daily (last 3 months) | Daily and H4 |
| Levels and the day's plan | 1 hour / 15 min | H1 |
| Entry timing | 15 min or 5 min | M15 or M5 |

The intraday course you studied (`IntradayCourse_Rules.md`) uses exactly this: levels drawn on 1h, entries on a closed 15m candle, 5m only for fine timing.

## 2.2 Market structure: highs and lows

Mark the **swing highs** and **swing lows** (turning points). Then compare each with the previous one of the same kind:

- **Uptrend:** higher highs (HH) and higher lows (HL).
- **Downtrend:** lower highs (LH) and lower lows (LL).
- **Range:** neither pattern holds; highs and lows overlap.
- **Break of structure (BOS):** price closes beyond the last swing in the trend's direction (trend continues).
- **Change of character (CHoCH) / market structure shift (MSS):** the first close beyond a swing *against* the trend (the trend may be ending). ICT and SMC use these names; classical traders say "first lower low".

![NIFTY 15m swing structure, 1-11 Dec 2026](../charts/nifty_structure_15m_dec2026.svg)

*How to read it:* swings are found by a simple 0.45% zigzag, and each label compares the swing with the previous one. 1-4 Dec: lower highs and lower lows (down structure). 4 Dec: a higher low after the last LL, then a higher high on 7-8 Dec (a change of character to up). 8-11 Dec: lower highs and lower lows again. 11 Dec: a sharp reversal from the low, with a higher low and a break above the last lower high. Zoom out and the whole fortnight is **a range of about 700 points** (roughly 25,450-26,150). That is normal: intraday structure flips often, and the higher timeframe decides the bias.

**Rule of thumb:** trade in the direction of the higher-timeframe structure, and use the lower timeframe only to time the entry.

## 2.3 Levels: where orders are likely to sit

A level is a price where many traders have a reason to act. The most widely watched ones, in rough order of how many people watch them:

1. **Previous day high, low and close (PDH, PDL, PDC).**
2. **Today's open** and the **opening range** (first 15 or 30 minutes), and the **initial balance** (first hour).
3. **Round numbers:** Nifty 26,000, BankNifty 60,000, gold $3,700. Osler's research shows stop and take-profit orders cluster at round numbers. **[evidence B]**
4. **Prior week high/low** and multi-day swing highs/lows.
5. **VWAP** (Module 3).
6. **Session ranges** for gold: the Asia high/low before London (Module G0).

**Support/resistance and supply/demand zones** are two names for the same idea: an area where price turned before and may react again. A *zone* is drawn around the turning area (body to wick), not a single line. The repo's honest result (E037): on 91,583 NSE first touches of 16 level types, price bounced before breaking **47-52% of the time, against 50% for random**. Levels tell you *where to pay attention and where to put stops*. They do not, by themselves, tell you which way price will go. **[evidence: no edge]**

### Breakout, retest, failure

```
Breakout + retest (continuation)       Failed breakout (trap / "upthrust")
            /\    /‾‾‾                        /\
 ----------/--\--/------ level       --------/--\---------- level
          /    \/  retest holds             /    \
         /                                 /      \___ back inside = failed
```

A breakout needs a **close** beyond the level on your entry timeframe (the course says a closed 15m candle). A wick through and close back inside is a **failure**, and failures often run fast the other way, because the breakout buyers' stops sit just below.

## 2.4 Two real days on Nifty

![NIFTY 5m, 20 Nov 2026: opening range breakout that became a trend day](../charts/nifty_trend_day_2026-11-20.svg)

**20 Nov 2026, trend day.** Nifty opened, set a 15-minute opening range, and the first 5m close above it came within the first hour. It then broke the previous day's high (PDH) and the initial-balance high and kept going, with shallow pullbacks that held the 8 EMA. It closed near the high: +432 points, a range of 464. On a trend day the best trade is usually the first clean one in the trend's direction, held, not many small ones.

![NIFTY 5m, 23 Nov 2026: gap up above yesterday's high that failed](../charts/nifty_gap_fade_2026-11-23.svg)

**23 Nov 2026, failed gap.** The next session gapped up *above* the previous high. Buyers who chased the gap were trapped when price fell back below PDH; the gap filled and the day closed down 563 points from the open (range 649). The purple band is the CPR from 20 Nov; price sliced through it without reacting, which is typical: CPR did not help (repo E024).

**Lesson from the pair:** the same opening (strong, above key levels) can become a trend day or a trap. The difference shows up in the **first hour**: does price hold above the level on closes, or fall back inside? You decide *after* the evidence, not before.

## 2.5 Candles: what one bar tells you

A candle shows open, high, low and close for its period.

| Candle | What it says | Evidence |
|---|---|---|
| Big body, small wicks | One side in control for that period | Description only |
| Long lower wick (hammer / pin bar) at a level | Sellers pushed, buyers took it back | Patterns alone: no edge (Marshall et al. 2006; repo E037) |
| Engulfing | The new bar's body covers the old one: a shift in control | Same |
| Inside bar / NR7 (narrowest of 7) | Compression; a bigger move often follows (direction unknown) | NR7 breakout on gold: −0.47R (repo) |
| Doji | Balance, indecision | Description only |

Use candles **only at a level you planned in advance, in the direction of the higher-timeframe trend, on your entry timeframe's close.** A hammer in the middle of nowhere means nothing. **[folklore as a standalone signal]**

## 2.6 Time of day

The same pattern behaves differently at 09:20 and 13:00.

**NSE (IST):** 09:15-09:45 is the busiest (repo: the first 30 minutes cover 54-60% of the day's range); 12:15-14:15 is the quietest; the last hour picks up again. The repo found **no time window with an edge**, but gives execution guidance: enter by 11:30, avoid new entries after 13:30, use wide stops (≥ 0.5 ATR).

**Gold:** see Module G0 for the session clock. In short: Asia is quieter, London opens the day, and US data at 08:30 New York time produces the biggest bars.

## Common mistakes

1. Drawing levels during the session and moving them to fit the trade.
2. Treating every wick through a line as a breakout (wait for the close).
3. Reading a 5m chart without checking the daily trend.
4. Calling a candle pattern a signal without a level and context.
5. Taking the same setup at 09:16 and 13:30 as if they were equal.

## Self-check quiz

1. Define HH, HL, LH, LL, and say which pair defines an uptrend.
2. What is the difference between a break of structure and a change of character?
3. Price spikes through PDH, and the 15m candle closes back below it. What is this called, and where are trapped traders' stops likely to be?
4. Why does the repo's E037 result *not* mean levels are useless?
5. Name three levels you would mark before the NSE open.

<details><summary>Answers</summary>

1. Higher high, higher low, lower high, lower low. HH + HL = uptrend.
2. BOS: price breaks a swing in the direction of the trend (continuation). CHoCH/MSS: the first break against the trend (possible reversal).
3. A failed breakout (Wyckoff "upthrust", ICT "liquidity sweep" or "stop hunt"). Breakout buyers' stops sit just below the level and below the breakout candle's low.
4. E037 shows levels don't predict *direction* better than chance. They still tell you where volatility and orders concentrate, where to place stops (beyond them, not on them) and where targets may stall.
5. Any three of: PDH, PDL, PDC, prior week high/low, round numbers, today's expected opening range, recent swing high/low on 1h.
</details>

## Practice drill (TradingView replay, 45 minutes)

1. Open NIFTY 5m on TradingView. Use **Bar Replay** and start at 09:15 on any day from the last three months. Before pressing play, mark PDH, PDL, PDC, the nearest round number and the daily trend (up/down/range).
2. Play forward to 10:15. Write one line: "trend day up / trend day down / range / failed breakout so far".
3. Play to the close. Was your 10:15 read right?
4. Repeat for 20 days. Keep a tally. Most people find their 10:15 read is right about half the time; the skill is learning which *features* (close vs wick at the level, pullback depth, VWAP side) made the difference.
5. Gold version: same drill on XAUUSD M15, starting at the London open, marking the Asia high and low.
