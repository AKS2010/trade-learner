# Part 2, Module P1: Using this trading desk to find trades by hand

**Goal:** a repeatable routine that takes you from "the whole market" to "two or three charts worth a decision", using the app's screens, in about 30 minutes for swing and 20 minutes before an intraday session.

**How an experienced discretionary trader thinks about this:** most of the edge in hand-picked trades comes from **what you refuse to look at**. The desk already ranks thousands of stocks. Your job is to filter by things a screen can't judge: whether the market is a place to be long at all, whether a stock's chart looks *constructive*, whether there is a reason for the move, and whether the risk is small relative to what the stock can do. Part 2 teaches those judgements. Part 1's rule still holds: everything here is practised on paper first.

## P1.1 The funnel

```
  MARKET    Is this a market to press, to be selective in, or to sit out?      (Markets → India / Gold)
     |
  SECTORS   Where is money going? Which groups lead, which lag?                (Markets → sectors, Smart Money board)
     |
  STOCKS    Which names lead their group? Strongest RS, best charts.          (Watchlist, Scanner, Signals)
     |
  SETUP     Is there a setup with a defined entry, stop and target today?    (Chart, Stock lookup checklist)
     |
  TRIGGER   Exactly what must happen for me to enter? Where am I wrong?       (Chart drawings, alerts, order ticket)
     |
  SIZE      Risk 0.25% of the book; skip if the stop is too wide or too tight (Toolkit → Position size)
     |
  REVIEW    Log it before and after                                           (Decision journal, Trades)
```

## P1.2 Step by step, with the desk's screens

### Step 1. Market regime (Markets → India; Markets → Gold)

What to read on **Markets → India**:

| Panel | What you look for | How to act |
|---|---|---|
| Nifty and 200-day SMA | Nifty above a rising 200-day = long-friendly. Below a falling one = defensive | Below: cut swing size in half or trade only the strongest setups |
| Breadth: % of stocks above the 200-day SMA | Above 60% = broad rally; 40-60% = picky; below 40% = most breakouts fail | **Repo E025:** the lab's swing systems made almost all their money when breadth was ≥ 60% (2020, 2021, 2023). In 2026 breadth averaged 47.5% and the same systems lost slightly |
| Leaders and buy signals per day | Rising counts = new leadership forming | Falling counts while Nifty rises = narrow market, be careful |
| Sectors table | Which groups have the most leaders | Shop in the top 3-4 groups |
| Top RS-rank gainers | Stocks whose relative strength is improving fastest | Early candidates for next month's leaders |

**Rule of thumb:** write one word each morning: **press**, **select** or **wait**. *Press* = breadth > 60% and Nifty above a rising 200-day: take every A-grade setup. *Select* = mixed: only A+ setups, smaller size. *Wait* = breadth < 40% or Nifty under a falling 200-day: paper only, study.

For gold, **Markets → Gold** shows the trend state and signals; **Research → Gold periods & sessions** shows how each session and period has behaved. Your gold "regime word" comes from the D1 chart (Module P6).

### Step 2. Sectors and money flow

- **Markets → sectors:** rank by number of leaders and by RS.
- **Markets → Smart Money board** (intraday): every F&O stock ranked by **displacement** = today's move ÷ its normal daily move (ATR 14). It shows how many stocks are up or down more than half a normal day, the **leading and lagging sector by displacement**, and structure events (BOS/CHoCH, order blocks, FVGs) on 15-minute bars.
- What to look for: **groups moving together.** One stock up 4% is noise; six capital-goods names all up 1.5× ATR is a theme. Professional money moves in groups, because funds buy sectors.

### Step 3. Candidates (Watchlist, Scanner, Signals)

| Screen | Use it for | Evidence badge |
|---|---|---|
| **Markets → Watchlist** | Leaders, emerging names, buy signals across the scanned universe | v6 Leader Pullback logic beats random entries in 11 of 12 years (+0.43R edge), weak in 2024-26 |
| **Markets → Scanner** | Preset scans on ~liquid Nifty 500 names, each with its exact rule and what the desk's tests found | Green = passed lab gates, red = failed, amber = weak, grey = untested |
| **Signals** | Today's setups from every strategy, with sizing | Each strategy's status is in the research pages |

The scanner presets and their evidence (from `swing/scanner.py`):

| Preset | Rule (short) | Desk evidence |
|---|---|---|
| Market Lens breakout (lab champion) | Tight 15-day box breakout, ≥ 60% body, volume ≥ 2×, confirmation close above the breakout high, Nifty > 200 DMA | **Passed:** OOS 1,720 trades, PF 1.47, +0.22R (H084/E043). Paper only |
| 20-day breakout on volume | Close above 20-day high, volume ≥ 2×, up > 1% | Untested raw scan |
| Stage 2 uptrend (Minervini template) | 50 > 150 > 200 DMA, close above all, within 25% of the 52-week high, RS ≥ 70th percentile | Untested stand-alone; similar to the Leader Pullback universe |
| Momentum leaders | 6-month return top 10%, 3-month > 0, above 50 DMA | Weak: 12-1 momentum +1.4%/yr over equal weight (E037) |
| Fresh 52-week high | Within 1% of the 52-week high, up > 1%, volume ≥ 1.2× | **Failed:** −5.6%/yr vs equal weight (E037) |
| Golden cross with volume | 50 EMA crossed 200 EMA, volume ≥ 1.5× | **Failed:** PF 1.05, −0.03R (E043) |
| Oversold bounce | RSI < 35 then a green close with volume | **Failed** (mean-reversion families) |
| Supertrend up + ADX > 25, RSI recovery, bullish divergence | as named | Untested |
| Volume explosion | Volume ≥ 3×, up > 2%, close in top quarter | Weak (H082/H083) |

**How a professional uses a scanner:** as a *net*, not a *signal*. Run 2-3 scans that match your setup (for breakouts: Market Lens + Stage 2 + 20-day breakout), merge the names, then apply the chart judgements in Module P2. Expect to discard 80-90% of what the scan returns.

### Step 4. The chart decision (Chart, Stock lookup)

- **Chart** page: drawings, indicators, structure, manual paper trading. Draw the base, the pivot (trigger) level and the stop **before** you decide.
- **Markets → Stock lookup:** daily chart with EMA20/SMA50/SMA200, the **Leader Pullback rule checklist**, and the stock's past v6 and S/R-course trades. The past trades on that one stock tell you how it behaves after signals: some stocks trend cleanly, others whip around every level.
- Grade the setup with the scorecard in Module P2 (A+, A, B, skip).

### Step 5. Plan, size, journal (Toolkit, Trades, Decision journal)

The **Toolkit** has research commands that fit exactly here:

| Command | When |
|---|---|
| Pre-market checklist (10 minutes) | Every morning |
| Technical analysis | A second opinion on a chart you already graded |
| Sector check | Is the stock's group leading? |
| Trading plan | Write entry, stop, target, invalidation |
| Position size | Size from your risk % and stop |
| Risk check: how it fails | List how the trade goes wrong before you take it |
| News impact, Earnings review, Fundamentals scorecard | For catalyst-driven setups (Module P4) |
| Trade journal, Mistake review, Psychology check | After the trade |

Then: place the paper trade from the **Chart** page or **Trades → Order ticket & journal**, and log a `view` in the **Decision journal** (Research → Decision journal, or `python -m decisions log ...`).

## P1.3 The two routines

**Swing (evening, after the 15:30 close and the data refresh, 30 minutes)**

1. Markets → India: regime word (press / select / wait).
2. Sectors: top 3-4 groups.
3. Watchlist + 2-3 scanner presets → 10-20 names.
4. Chart each name for 1 minute; keep 3-5 A or A+ setups.
5. For each: trigger level, stop, target, size, alert set. Log a `view`.
6. Next day: enter only if the trigger happens (Module P4 explains the triggers).

**Intraday (08:45-09:15, 20 minutes)**

1. Calendar (RBI, results, US data the night before), GIFT Nifty, VIX.
2. Yesterday's Smart Money board: which sector led, which stocks closed at their highs on displacement.
3. Gappers and news names (Module P5). Shortlist 3-5 "stocks in play" plus Nifty/BankNifty.
4. Mark levels on each. Write which setup you'll accept on which name.
5. From 09:15: watch the Smart Money board refresh: does your shortlist lead its sector, and does the sector lead the market?

## Common mistakes

1. Starting from the scanner instead of the market. A great chart in a falling market usually fails.
2. Treating a scan hit as a buy signal (the scanner itself labels several presets "Failed our tests").
3. Looking at 100 charts and taking the 20th "because it looked fine". Fatigue lowers standards.
4. Ignoring the stock's history in Stock lookup (how it behaved after past signals).
5. Skipping the plan and position-size steps because the chart "looks obvious".

## Self-check quiz

1. Breadth is 38% and Nifty is below a falling 200-day SMA. What is your regime word and what does it mean for swing trades?
2. What does "displacement" mean on the Smart Money board, and why is it better than % change?
3. Which scanner preset passed the lab's gates, and what were its numbers?
4. What does the Fresh 52-week high preset's red badge tell you?
5. Put the funnel steps in order.

<details><summary>Answers</summary>

1. *Wait.* Paper only or very selective; most breakouts fail when breadth is low (repo E025: the systems' money came from breadth ≥ 60% years).
2. Today's move divided by the stock's normal daily move (ATR 14). A 3% move is huge for a quiet stock and nothing for a volatile one; displacement puts them on one scale.
3. Market Lens breakout (lab champion mlens_bo 91d838df2d): OOS 1,720 trades, PF 1.47, +0.22R after costs.
4. Buying the stocks nearest their 52-week high lost 5.6% a year against equal weight in the desk's test (E037). A new high alone is not a reason to buy on NSE.
5. Market → sectors → stocks → setup → trigger → size → review.
</details>

## Practice drill (two weeks, evenings)

1. Each evening do the swing routine and write: regime word, top 3 sectors, 3-5 graded setups with trigger, stop, target.
2. Do **not** trade them yet. After 10 sessions, check what happened to each: triggered or not, and the result in R if it had been taken.
3. Count: how many A+ setups triggered and worked, how many B setups did. This is your first evidence on whether your grading adds anything.
