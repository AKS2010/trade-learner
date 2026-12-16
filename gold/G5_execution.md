# Gold track, Module G5: Execution. Spreads, news, MT5 and the daily routine

**Goal:** turn a gold setup into clean demo trades: correct lot size, known spread cost, stops that survive the session clock, and a routine.

## G5.1 What a gold trade costs

| Cost | Typical (repo's measurements and models) | Notes |
|---|---|---|
| Spread | Median about **$0.42/oz** (owner's MT5 data, 2025-26); MT5 points ≈ 20-25 in normal hours | Rises at the daily rollover, Monday open, and around news (25 → 154 points at the 4 Dec 2026 NFP bar) |
| Slippage | Repo model $0.10 per fill normally; $0.20-0.80 + $0.30 stop slip on news | Stop orders slip more than limits |
| Commission | Repo model $7 per lot round trip | Depends on account type |
| Swap | Charged on positions held through the rollover | Intraday trades avoid it if flat before rollover |

**Cost in R** = total cost per oz ÷ stop distance per oz. With $0.60 all-in and a $3 stop: 0.20R. With a $10 stop: 0.06R. Gold's daily ATR in 2026 was about 2.7% of price (~$100), so M5 noise alone is several dollars: **a $2 stop is noise plus costs.**

## G5.2 MT5 order types

| Order | Use |
|---|---|
| Market (Buy/Sell) | Entries on a confirmed signal; all emergency exits |
| Buy/Sell Limit | Pullback entries (e.g. into a level) |
| Buy/Sell Stop | Breakout entries (ORB); fills at market once triggered, so slips in fast moves |
| Stop Loss / Take Profit fields | **Always set the stop on the order itself.** MT5 holds it server-side, so it works if your PC disconnects |
| Pending order expiry | Use "Today" or a time, so an ORB order doesn't fill hours later |

**Check before every trade:** the symbol's contract size (usually 100 oz per lot), minimum lot (often 0.01), stop level (minimum distance from price), and the current spread in Market Watch.

## G5.3 Lot size, step by step

1. Risk in $ = book × risk % (e.g. $10,000 × 0.25% = $25).
2. Stop distance in $ per oz = |entry − stop| (e.g. $6).
3. Risk per 1.00 lot = stop distance × 100 oz = $600.
4. Lots = 25 ÷ 600 = 0.0417 → **round down** to 0.04.
5. Add cost: 0.04 lots × 100 oz × $0.60 = $2.40 per round trip, about 0.1R.

## G5.4 News handling

- Keep an economic calendar open (US: NFP, CPI, FOMC, PCE, claims, ISM, retail sales, GDP; Fed chair speeches).
- **Blackout** new entries 12:25-12:40 and 13:55-14:05 UTC in summer (13:25-13:40 and 14:55-15:05 in winter) on CPI/NFP/FOMC days, and 18:55-19:40 UTC around FOMC statements (winter; one hour earlier in summer).
- If you hold a position into news, size it so a gap of **3× your stop** is acceptable, or close it.
- After the release, wait for the spread to return to normal (watch Market Watch) before entering.

## G5.5 The daily routine (for a London or NY session trader in India)

**Before your session (20 minutes)**

1. Calendar check: which US releases today, in IST and server time.
2. Mark: previous day high/low/close, Asia high/low, round numbers ($50 and $100 levels), D1 trend, H1 ATR.
3. Write the plan: one setup, the window, today's no-trade conditions, max loss for the day (2R).
4. Log a `view` in the decision journal if you have a directional opinion (Module 7).

**In the session**

- Only your setup, only in its window, stop on the order, lot size from the formula.
- After 2 losses or −2R: done for the day.
- Flat before the blackout if your setup doesn't allow news.

**After the session (15 minutes)**

- Journal every trigger with screenshots, actual spread at entry and exit, and slippage.
- Run `python -m decisions sync` after demo/paper trades so they are captured.

## G5.6 Paper and demo in this repo

- The app paper-trades `orb_m5` and other approved gold variants automatically; MT5 **demo execution needs `auto_execute`, which is off**. Leave it off.
- Your manual practice should go on the **MT5 demo** account, logged in your own journal sheet, so you can compare it with the app's automatic paper trades on the same days.
- The repo's MT5 export (`data/forex/mt5_import`) has real spreads per bar: you can check what spread you would have paid at any past entry.

## Common mistakes

1. Lot size by feel ("0.10 is small").
2. Placing a stop inside the normal spread widening at rollover.
3. Breakout stop orders left on through a data release.
4. Forgetting MT5 server time is not IST.
5. Comparing demo results with backtests without adding the real spread you saw.

## Self-check quiz

1. Book $5,000, risk 0.25%, stop $4. How many lots?
2. Why should the stop be on the order, not "mental"?
3. Your all-in cost is $0.60/oz and your stop is $2.50. Cost in R? Is that acceptable?
4. Which windows are blacked out on an NFP day in winter (UTC)?
5. Why is `auto_execute` off, and should you turn it on for practice?

<details><summary>Answers</summary>

1. $12.50 ÷ ($4 × 100) = 0.031 → 0.03 lots.
2. MT5 holds it server-side; it works if you disconnect, freeze, or hesitate.
3. 0.24R. Too high for an intraday setup; widen the stop (and cut size) or skip.
4. 13:25-13:40 and 14:55-15:05 UTC.
5. It is off by the desk's decision so nothing trades the demo automatically. No: practise manually on the demo and keep the app's paper book separate.
</details>

## Practice drill (one week on the MT5 demo)

1. Before every session write the lot-size calculation for a typical stop.
2. Place 5-10 demo trades of your one setup, each with the stop and target on the order.
3. Record the spread at entry and exit and the slippage on each fill.
4. At the end of the week, compute your average all-in cost per oz and your average cost in R. Use that number, not the textbook one, in all later scoring.
