# Module 3: Technicals. The tools, what each one measures, and how much to trust it

**Goal:** know what each popular intraday tool actually measures, how professionals use it, and its evidence grade (see `evidence_map.md`). You will not need all of them. By the end, pick **two or three** that fit your setup and ignore the rest.

## 3.1 Volume and relative volume

**Volume** is how much traded in a bar. **Relative volume (RVOL)** compares it with the same time of day on previous days (09:15 volume is always high; that alone means nothing).

- High RVOL on a breakout = more participants agree. Low RVOL breakouts fail more often (practitioner view).
- **Repo E041 (H082):** RVOL did not rescue the NSE intraday engine. The best filter improved results by +0.077R in discovery and only +0.027R in validation, while costs were 0.45R. **[C: context only]**
- NSE index volume in the repo data is zero until June 2026; index "volume" on TradingView is usually futures volume. Gold "volume" on MT5 is **tick volume** (number of price changes), not contracts. Real gold volume exists only for COMEX futures (GC).

## 3.2 VWAP (volume-weighted average price)

**VWAP = Σ(price × volume) ÷ Σ(volume)**, reset each session. It is the average price everyone paid today.

- Institutions are judged against VWAP, so big orders are worked around it. Price above VWAP = buyers today are in profit on average; below = sellers are.
- **Anchored VWAP:** the same calculation started from a chosen bar (an earnings gap, a swing low).
- **VWAP bands:** standard deviations around VWAP; ±2σ is "stretched".

![RELIANCE 5m, 11 Dec 2026: VWAP and a simple volume profile](../charts/reliance_vwap_profile_2026-12-11.svg)

*How to read it:* on 11 Dec 2026 Reliance made its low in the first bar, then chopped back and forth across VWAP from 10:00 to about 12:30 (only 25-58% of 5m closes above it in those hours). From 13:00 every close was above VWAP and the high came at 14:20. The profile on the right shows where most volume traded: the **POC** (point of control, the busiest price) and the **value area** (VAH-VAL, where 70% traded). The midday chop around VWAP is "balance"; the afternoon hold above it is "imbalance". The useful skill is noticing the change, not predicting it.

**Uses:** trend filter (only longs above VWAP on a trend day), a pullback area, a fair-price reference for your fills. **Grade: risk tool / C.** Repo E037 tested VWAP touches on stocks: no directional edge.

## 3.3 Volume profile and Market Profile

| Term | Meaning |
|---|---|
| **Volume profile** | Volume traded at each price over a period, drawn sideways. |
| **Market Profile (TPO)** | Time spent at each price, in 30-minute letters (Steidlmayer, CBOT, 1980s). |
| **POC** | The price with the most volume (or time). |
| **Value area (VA)** | The range holding about 70% of volume. Edges: VAH and VAL. |
| **HVN / LVN** | High / low volume nodes. Price tends to slow at HVNs and move fast through LVNs. |
| **Initial balance (IB)** | The range of the first hour. |
| **Day types** | Normal, normal variation, trend, double distribution, neutral. Based on how far price extends beyond the IB. |

**Classic profile ideas** (Dalton, *Mind Over Markets*):

- **Open inside yesterday's value area** → expect rotation inside it (balance).
- **Open outside value and fail to get back in** → expect a trend away (imbalance).
- **The "80% rule":** if price opens outside yesterday's VA, gets back in, and holds two 30-minute periods, it tends to cross to the other side of the VA. **This is lore; no independent test found. [C/D]**

**Grade C.** Profiles are excellent for describing the day and choosing stop and target areas. On spot gold the profile uses tick volume (an approximation); on NSE use futures volume for the index.

## 3.4 Order flow: delta, CVD, footprint, absorption

These read the trades themselves, split by whether the buyer or seller was the aggressor (hit the market).

| Tool | What it shows |
|---|---|
| **Delta** | Aggressive buy volume − aggressive sell volume, per bar. |
| **Cumulative volume delta (CVD)** | Delta added up through the day. |
| **Footprint chart** | Each bar split by price level, with bid-side and ask-side volume. |
| **Absorption** | Heavy aggressive selling, but price does not fall: a large passive buyer is absorbing it. |
| **Exhaustion** | Aggression fades at the extreme of a move. |
| **Divergence** | Price makes a new high but CVD does not. |
| **DOM / order book** | Resting limit orders by price. Big orders can be pulled (spoofing), so treat it with care. |

**Evidence:** order-flow imbalance explains price changes over seconds (Cont, Kukanov & Stoikov, 2014). That is real, but it describes the move *as it happens*. To profit you need to read it faster than market makers, which is hard. **Grade C for retail.**

**Data you need:** true order flow needs exchange trades with aggressor flags. Available for **Nifty/BankNifty futures** (via a data vendor or broker feed with tick data) and **COMEX gold futures (GC/MGC)**. **Spot XAUUSD on MT5 has no central order flow**; any "delta" there is guessed from tick direction. The repo cannot test order flow with its bar data.

## 3.5 Opening range and initial balance

- **Opening range (OR):** the high and low of the first N minutes (5, 15 or 30). NSE: from 09:15. Gold: from the London open or the New York open.
- **Initial balance (IB):** the first hour. Profile traders use IB extensions (1.5×, 2× IB) as targets.
- **Why it matters:** the open is when overnight news is priced; the range sets the day's first battle line. Repo: NSE's first 30 minutes cover 54-60% of the day's range.

**Evidence: B.** Zarattini & Aziz (2023) found a profitable 5-minute ORB on QQQ and "stocks in play". Repo: NSE stocks rejected (E023), Nifty on watch, stocks-in-play ORB (H062) gross positive but −0.07R net; gold `orb_m5` borderline pass on only 73 trades. Setups are in the track modules.

## 3.6 Moving averages and momentum tools

| Tool | What it does | Typical intraday use | Grade |
|---|---|---|---|
| EMA 8/9/20 | Smoothed price; faster reaction than SMA | Trend filter and pullback line; "price holding the 8 EMA" = strong trend | C intraday |
| 50/200 SMA, golden cross | Daily trend | Context only on intraday | B on daily (trend following) |
| RSI(14), RSI(2) | Speed of recent moves, 0-100 | Overbought/oversold; RSI(2) dips in a trend | C; gold `trend_dip` near miss |
| MACD | Difference of two EMAs | Momentum shifts, divergence | D intraday |
| Bollinger / Keltner bands | Volatility bands | Squeeze, then expansion; stretch from the mean | C; gold `keltner_bo_m5` near miss |
| ATR | Average true range: typical bar size | **Stop and target sizing**: the most useful indicator here | Risk tool |
| Supertrend | ATR-based trailing line | Trend and trailing stop | D/C |

**The honest summary:** indicators are mostly transformations of price. They help you be consistent. The only one every professional uses is **ATR**, because it sizes stops to the market's current noise.

## 3.7 Pivots and CPR

**Floor pivots** from the previous day's high (H), low (L) and close (C):

- P = (H + L + C) / 3; R1 = 2P − L; S1 = 2P − H.
- **CPR:** BC = (H + L) / 2; TC = 2P − BC. A **narrow CPR** is said to predict a trending day; wide = range.
- **Fibonacci pivots:** P ± 0.382, 0.618, 1.0 × (H − L).

**Repo E024 (H044):** on 55 NSE instruments, narrow-CPR breakouts lost (PF 0.86), CPR pullbacks lost (PF 0.76), wide-CPR fades lost (PF 0.78), in both halves and for indices too. Gold: no edge. On the 23 Nov 2026 chart (Module 2) Nifty sliced through the CPR without reacting. **Grade D.** If you use pivots, use them only as "places many people are watching".

## 3.8 Fibonacci

Retracement levels 38.2, 50, 61.8, 78.6%; extensions 127.2, 161.8%. Repo E032: retracement depths have no special clustering at Fibonacci ratios (arXiv 1605.03559), and Fibonacci variants did no better than non-Fibonacci controls. The documented effect behind "buy the 61.8%" is the generic one: **buying a pullback inside a trend.** **Grade D.**

## 3.9 ICT / Smart Money Concepts

ICT (Inner Circle Trader) and SMC give new names to older ideas:

| ICT/SMC term | Plain meaning | Older name |
|---|---|---|
| Liquidity (buy-side / sell-side) | Clusters of stops above highs / below lows | Stop pools |
| Liquidity sweep / stop hunt / Judas swing | Price runs a high or low, then reverses | Failed breakout, Wyckoff spring/upthrust, "turtle soup" |
| Fair value gap (FVG) | A three-candle gap: candle 1's high below candle 3's low (bullish) | Gap / imbalance |
| Order block | The last opposite candle before a strong move | Origin of the move / demand zone |
| MSS / CHoCH | First break of structure against the trend | First lower low / higher high |
| Displacement | A strong, large-bodied move | Momentum bar |
| Killzones | London open, New York open windows | Session opens (a real volatility fact) |
| OTE | 62-79% retracement entry | Fibonacci pullback |
| Premium / discount | Above / below the 50% of a range | Upper / lower half |

```
Bullish FVG (three candles)               Sweep + MSS + FVG entry (the ICT model)
          |                                 old low  ____________
      ____|  candle 3 low                   sweep:      \/  <- stops below old low taken
 gap ↕     (FVG = between c1 high & c3 low)            /\/\  <- MSS: close above last lower high
      ‾‾‾‾|  candle 1 high                            FVG in that up-leg -> limit buy at its edge
          |                                           stop below the sweep low, target the opposite high
```

**Evidence:** no peer-reviewed support. The repo coded the 2022 Mentorship model from all 39 transcripts (E008): **117 variants, 0 passed**. NSE indices −0.30R, stocks −0.44R (the FVG stop is about 0.22% of price, so costs are about 0.5R). On 15 months of the owner's real MT5 gold data (E009): London + NY AM PF 0.83, −0.13R. **Grade D.** The vocabulary is still useful for *describing* a failed breakout, and killzones are a real fact about *when* volatility arrives.

## 3.10 Wyckoff

Richard Wyckoff (1900s) described how large operators build positions:

- **Accumulation:** selling climax → automatic rally → secondary test → **spring** (a dip below the range that snaps back) → sign of strength → markup.
- **Distribution:** the mirror image, with an **upthrust** (a poke above the range that fails).
- **Effort vs result:** big volume with little price movement = absorption.

Wyckoff is a way of reading ranges on any timeframe. Intraday, the spring and upthrust are the same as the failed breakout. **Grade C.** The repo's nearest test (failed breakouts at levels, E037) found no edge on bar data alone.

## 3.11 Elliott Wave basics

Elliott (1930s): trends move in **5 waves** (1-2-3-4-5), corrections in **3** (A-B-C). Rules: wave 2 never goes below the start of wave 1; wave 3 is never the shortest; wave 4 does not overlap wave 1 (in an impulse). Counts are subjective and are often re-labelled after the fact. **Grade D** for forecasting. Repo: Elliott structures on gold were "too rare" to test, and none validated. Worth knowing only so you understand what others say.

## 3.12 Putting it together: pick a small toolkit

| If your setup is... | Use | Skip |
|---|---|---|
| Opening range breakout | OR high/low, VWAP side, ATR for stop, RVOL | Fibonacci, Elliott, CPR |
| Trend pullback | Higher-timeframe trend, EMA 20 or VWAP, ATR | Oscillator divergences |
| Failed breakout / sweep | PDH/PDL, session ranges, close-back rule, ATR | Order blocks, OTE |
| Gold around US data | Economic calendar, ATR, spread monitor | Everything else for 15 minutes |

## Common mistakes

1. Stacking five indicators that all measure the same thing (price).
2. Using spot gold tick volume as if it were real volume.
3. Believing a new name (FVG, order block) makes an old idea work.
4. Placing a stop exactly at a pivot or round number, where everyone else's stop is.
5. Ignoring ATR: a 20-point Nifty stop on a 400-point day is noise.

## Self-check quiz

1. Write the VWAP formula and say why institutions care about it.
2. What is a POC, and what is the value area?
3. Why can't you read true order flow on spot XAUUSD?
4. Translate into plain words: "Sell-side liquidity was swept, then an MSS printed with displacement, and price returned to the FVG."
5. What did the repo find for narrow-CPR breakouts on NSE?
6. Which single indicator would you keep if you could keep only one, and why?

<details><summary>Answers</summary>

1. VWAP = Σ(price × volume) / Σ(volume) from the session start. Institutions are judged on fills versus VWAP, so they work orders around it.
2. POC: the price with the most volume. Value area: the price range holding about 70% of the volume.
3. Spot gold is traded over the counter across many dealers. There is no central exchange tape with aggressor flags; MT5 volume is tick count. Use COMEX GC futures data for real order flow.
4. Price dipped below a recent low (taking the stops there), then rallied strongly and closed above the last lower high, then pulled back into the gap left by the strong up-move.
5. PF 0.86, about −0.05% per trade after costs, negative in both halves (E024). Rejected.
6. ATR, because it adapts stops, targets and position size to how much the market is actually moving.
</details>

## Practice drill (TradingView, 60 minutes)

1. Load NIFTY1! (futures) 5m. Add VWAP (session), a volume profile (Session Volume Profile / Visible Range), EMA 8 and ATR(14).
2. Pick 10 days from the last two months. For each day write: open inside/outside yesterday's value area; first-hour range (IB) in points; did the day extend beyond IB, which way; was price mostly above or below VWAP after 10:15.
3. Classify each day: trend, normal, or range. Compare with the close.
4. Gold version: XAUUSD M15, mark the Asia range and the London-open range; note which was broken first and whether price closed the US session beyond it.
5. Write two lines on which tool actually helped you describe the day. Drop the rest from your chart.
