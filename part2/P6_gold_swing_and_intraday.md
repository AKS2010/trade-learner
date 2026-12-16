# Part 2, Module P6: Gold, finding swing and intraday trades by hand

**Goal:** a discretionary routine for XAUUSD: build a bias from the daily chart and the macro drivers, then pick swing or intraday entries that agree with it.

**What the desk's evidence says, in one line:** gold's robust edge is **trend following on D1 and H4** (tsmom120 D1 PF 2.8-3.4; H4 trend PF 1.36-1.41 over 11 years). Intraday gold is research (one borderline pass, a few near misses). So the hand-trading approach below is built **top-down from the daily trend**.

## P6.1 The daily bias: four questions

| Question | How to read it | Where |
|---|---|---|
| 1. Trend | Price vs a rising/falling 50-day EMA and 200-day SMA; higher highs and lows on D1 | Chart page / TradingView |
| 2. Macro tailwind or headwind | US real yields (10-yr TIPS) and the dollar (DXY) over the last 2-4 weeks: falling = tailwind | TradingView: `TVC:DXY`, `FRED:DFII10` |
| 3. Positioning | CFTC Commitments of Traders, managed money net long: extreme long = crowded; extreme short = fuel for a squeeze | CFTC weekly report (Fridays) |
| 4. Event calendar | NFP, CPI, FOMC this week? | Economic calendar |

**Bias word:** *long only*, *short only* or *flat*. Trade only in the bias direction. If trend and macro disagree, the trend wins for timing, but cut size.

**Evidence:** trend following on daily futures: **A** (time-series momentum, Moskowitz, Ooi & Pedersen, 2012; desk tsmom120). Real yields and the dollar: **B**, and the link with real yields has weakened since 2022 while central banks bought heavily (Module G0). COT as a contrarian signal: **C**: no peer-reviewed support found; vendor studies only (e.g. [Bullion Trading's COT study](https://bulliontradingllc.com/blog/gold-cot-report-hedge-fund-positioning/)), useful only at extremes.

## P6.2 A real gold trend: 2025 to 2026

![XAUUSD daily, Jun 2025 - Dec 2026](../charts/gold_d1_trend_2025_2026.svg)

**What happened (MT5 daily bars):**

- From about $3,380 (June 2025) gold trended to a peak of **$5,598 on 29 Jan 2026**. Along the way, price came back to the 20-day EMA while staying above the 50-day EMA on 62 days: each was a potential **trend pullback** entry.
- After the peak, the **first daily close below the 50-day EMA came on 18 Mar 2026** ($4,818). By December gold was near $3,733, about −33% from the peak.
- The desk's D1/H4 trend systems were positive in 2026 too (gains from the January run-up), and their weak year was choppy 2022.

**Lesson:** a pro doesn't call the top. They buy pullbacks while the trend structure holds (closes above the 50-day, higher lows), and step aside when the daily trend breaks. The exit signal (first close below the 50-day) came about 14% below the peak; that is the normal cost of following a trend.

## P6.3 Gold swing setups (hold days to weeks)

### GS1. Trend pullback to the 20/50 EMA (D1 or H4)

| Field | Rule |
|---|---|
| Context | Bias *long only*: D1 above a rising 50 EMA, higher highs and lows |
| What to look for | A pullback of 3-6 days on shrinking ranges into the 20 EMA (shallow) or 50 EMA (deep); RSI(14) dips toward 40-50 but not below 30 |
| Trigger | A daily close back above the prior day's high; or on H4, a break of the last lower high (structure turns up) |
| Stop | Below the pullback low, at least 1-1.5 × daily ATR |
| Exit | 1/3 at the prior high or 2R; trail the rest under the 20 EMA (daily close below = exit) |
| No-trade | Pullback on expanding ranges and a close below the 50 EMA; CPI/NFP/FOMC within 24 hours of entry (enter after) |
| Desk evidence | Lab `fx_pullback` champions: D1 2f2b0c3a35 (69 trades, PF 1.35, +0.21R) and H4 919b2957a2 (443 trades, PF 1.30, +0.20R, positive 8 of 11 years) on MT5 bars |

### GS2. Breakout from a multi-week range

| Field | Rule |
|---|---|
| What to look for | 3-8 weeks of sideways trade after a trend leg; daily ranges contracting; range well-defined by 2+ tests of each side |
| Trigger | A daily close beyond the range on a range-expansion day; better: the first pullback that holds the broken edge |
| Stop | Back inside the range (mid-range or the opposite side for a wider stop) |
| Exit | Range height projected (measured move); trail |
| Desk evidence | Donchian 55/20 D1: PF 3.27 but only 27 trades; H1 breakout champions positive 5-7 of 11 years. Daily-range breakouts *intraday* failed (Module G4) |

### GS3. Macro-divergence entry (discretionary)

When gold **refuses to fall** while the dollar and real yields rise for several days, buyers are absorbing (relative strength against its usual drivers). Take GS1/GS2 entries only; don't trade the divergence itself. **Evidence: C.**

## P6.4 Gold intraday, in the direction of the daily bias

### GI1. London continuation

| Field | Rule |
|---|---|
| Context | Daily bias long; Asia range marked |
| What to look for | London (from 07:00-08:00 UTC) breaks the Asia high and the first M15 pullback holds above it |
| Trigger | M5/M15 close back up after the pullback |
| Stop | Below the pullback low, ≥ 4 × spread and ≥ 0.5 × M15 ATR |
| Exit | 2R or the previous day's high; flat before US data blackout |
| Desk evidence | Related coded ideas: `orb_m5` borderline pass (73 trades); ICT London model failed (PF 0.83). Hand-version untested |

### GI2. The second move after US data

| Field | Rule |
|---|---|
| Context | NFP / CPI day. **Never trade the first 5-15 minutes** (spreads 25 → 150+ points; $65 bar on 4 Dec 2026) |
| What to look for | After the spike, price builds a 15-30 minute range. If the spike was *with* the daily bias and the range holds above the spike's midpoint, the move often continues |
| Trigger | Break of the post-news range in the spike direction, after the spread is back to normal |
| Stop | Other side of the post-news range |
| Desk evidence | News straddle: gross follow-through real (+0.26/+0.31R, 11 of 11 years), net negative at news costs. Waiting 15-30 minutes avoids the worst costs; the hand version is untested |

### GI3. Round-number reaction

$25, $50 and $100 levels ($3,700, $3,750) collect orders (Osler's round-number evidence, **B**). Don't trade the level blindly; use it as the trigger area for GI1/GS1 entries, and put stops **beyond** it, not on it.

## P6.5 What to watch alongside gold

| Market | Why |
|---|---|
| DXY / EURUSD | The dollar leg of most gold moves |
| US 10-yr TIPS yield | Real-yield driver |
| Silver (XAGUSD) | Confirms risk appetite in metals; gold/silver ratio rising = defensive |
| Gold miners (GDX) | Often lead gold at turning points (practitioner view) |
| US equity futures | Risk-off days can lift gold |
| COMEX GC volume | Real volume (MT5 has tick volume only) |

## P6.6 The weekly gold routine (Sunday, 30 minutes)

1. D1 and H4 chart: trend, structure, key levels (prior week H/L, round numbers).
2. DXY and real yields: 4-week direction.
3. COT (managed money net): extreme or not.
4. Calendar: NFP, CPI, FOMC, Fed speakers, in IST and MT5 server time.
5. Bias word for the week. Write the two setups you'll accept (e.g. GS1 on D1, GI1 in London) and the days you won't trade.
6. Log a decision-journal `view` on XAUUSD with a 5-day horizon.

## Common mistakes

1. Picking tops in a strong trend because "it's gone up too much".
2. Trading intraday against the daily trend.
3. Entering in the first minutes after US data.
4. Treating COT or real yields as timing signals.
5. Using fixed-dollar stops when daily ATR has doubled.

## Self-check quiz

1. What four questions set the gold bias?
2. When did the 2026 gold trend break on the daily chart by the 50-EMA rule, and how far below the peak?
3. Write the GS1 rule: context, trigger, stop, exit.
4. Why wait 15-30 minutes after NFP?
5. What is the evidence grade for COT positioning, and how should you use it?

<details><summary>Answers</summary>

1. Trend (D1 structure and averages), macro (real yields and dollar), positioning (COT), event calendar.
2. The first daily close below the 50-day EMA was on 18 Mar 2026 at $4,818, about 14% below the $5,598 peak.
3. Context: D1 above a rising 50 EMA with higher highs and lows. Trigger: after a calm 3-6 day pullback to the 20/50 EMA, a daily close above the prior day's high (or an H4 structure break up). Stop: below the pullback low, ≥ 1-1.5 daily ATR. Exit: 1/3 at the prior high or 2R; trail under the 20 EMA.
4. Spreads and slippage are extreme in the first minutes; the desk's tests show the gross follow-through is eaten by news costs. Waiting lets spreads normalise and shows which way the market accepted the news.
5. C: no peer-reviewed support. Use only extremes as a warning about crowding, never as an entry.
</details>

## Practice drill (8 weeks, MT5 demo)

1. Each Sunday, complete the weekly routine and write the bias word.
2. Paper/demo-trade **GS1 only** for the first 4 weeks (at most 1-2 trades a week), then add **GI1** in the bias direction.
3. Log each trade with the bias at entry, spread at entry/exit, and R after costs.
4. At 8 weeks compare: trades with the bias vs (if any) against it; swing vs intraday R per trade. Most traders find swing gold with the trend is where their R comes from, as the desk's data suggests.
