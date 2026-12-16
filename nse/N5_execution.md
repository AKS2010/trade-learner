# NSE track, Module N5: Execution. Orders, instruments, costs and the daily routine

**Goal:** turn a written setup into clean fills, with known costs, and a routine you follow every day.

## N5.1 Order types

| Order | What it does | When to use |
|---|---|---|
| Market | Fills now at the best available price | Exits, especially stops. Avoid for entries in thin options |
| Limit | Fills only at your price or better | Entries in options and stocks; pullback entries |
| Stop-loss limit (SL) | Becomes a limit order when the trigger is hit | Protective stops; risk of no fill in a fast move |
| Stop-loss market (SL-M) | Becomes a market order at the trigger | Best protection where allowed. Several brokers and segments restrict it for F&O: check yours |
| Bracket / cover order | Entry with an attached stop (and target) | Removes the "I'll place the stop in a minute" mistake. Availability varies by broker |

**Rule:** the stop order goes in **the same minute** as the entry fill. If your broker doesn't support attached stops, use an SL-limit with the limit price a few ticks beyond the trigger.

## N5.2 Choosing the instrument for a setup

| Situation | Best instrument | Why |
|---|---|---|
| Index setup, small book (₹1-5 lakh) | ATM index option, 2+ days to expiry | One futures lot risks about ₹10,900 at a normal stop (E026); options cap the loss at the premium you choose to risk |
| Index setup, larger book | Index futures | Lowest cost per R (about 0.03-0.08% round trip) |
| Stock setup, stop ≥ 0.5% | Cash MIS | Simple; cost ≈ 0.10% round trip ≈ 0.2R at a 0.5% stop |
| Stock setup, stop < 0.5% | **Skip**, or widen the stop and cut size | Costs above 0.2R per trade |

**Options details (repo E007):**

- Use ATM (delta about 0.5). Deeper or further OTM strikes were worse.
- Index options: 2+ days to expiry. Stock options: 7+ days (expiry-week physical settlement and wider spreads).
- Skip if the bid-ask spread is more than 3% of the premium.
- Manage the trade on the **underlying's** levels (entry, stop and target on the Nifty chart), and exit the option at its live bid.
- Theta and IV: a long option loses value with time and when IV falls (often right after an event). Intraday, this matters most on expiry day.

## N5.3 Knowing your real costs

Your contract note lists: brokerage, STT, exchange transaction charges, SEBI fee, GST, stamp duty, and (not on the note) **slippage** and the **spread**. Rates change with budgets and circulars, so read your own notes, don't rely on a table.

**Exercise:** take your last 20 contract notes (or paper trades with the app's cost model). Compute total charges ÷ turnover, add your average slippage, and write your **round-trip cost in %**. Divide by your typical stop % to get **cost in R**. The repo's models use about 0.10% for cash stocks and 0.03-0.08% for index futures; E007 measured option spreads at about 0.4% (index) and 1% (stocks) of the premium.

## N5.4 Slippage at the open

Spreads are widest in the first minutes. The repo kept "skip 09:15-09:30" as an **execution rule** (H065): no edge either way, but the constant-slippage model understates opening costs. Unless your setup *is* the open, start at 09:30.

## N5.5 The daily routine

**Before 09:15 (20-30 minutes)**

1. Check the economic and corporate calendar: RBI, Budget, US CPI/FOMC that night, results for your stocks, expiry day.
2. GIFT Nifty, India VIX, US futures, USD/INR.
3. Mark levels (drawn outside market hours only): PDH, PDL, PDC, prior week H/L, round numbers, 1h swing levels.
4. Write the plan: the one setup you'll trade, the bias (from the daily chart), the no-trade conditions that apply today, the max loss for the day (e.g. 2R).
5. Log a `view` in the decision journal (Module 7).

**During the session**

- Trade only your written setup, only in its window.
- Stop order in the same minute as the fill.
- After **2 losses** or **−2R**, stop for the day.
- No new entries after 13:30 (repo guidance), flat by 15:10.

**After 15:30 (15 minutes)**

- Journal every trigger (taken or skipped) with screenshots.
- Note rule breaks honestly.
- Run `python -m decisions sync` to capture paper trades into the decision journal.

## N5.6 Using the app's paper book

- The intraday paper engine trades the course engine automatically when `use_intraday` is on. Its results are what E014/E040 replayed. **For your practice, log your own discretionary trades separately**, so the two don't mix.
- The `e026` shadow book records H057 (trend day) and H062 (in-play ORB) signals with real costs. Compare your N1/N3 log against it weekly.
- Paper fills are kinder than real fills: no queue position, no partial fills. Add your measured slippage when you score.

## Common mistakes

1. Entering with a market order in a stock option with a 4% spread.
2. Using a 10-delta weekly option because it's "cheap": high gamma, high spread, low probability.
3. Placing the stop "after the trade settles".
4. Trading the first 5 minutes without a reason.
5. Counting paper P&L without the app's costs.

## Self-check quiz

1. Why is an SL-limit stop risky in a fast move?
2. What strike and expiry did the repo choose for index option trades, and why?
3. Your round-trip cost is 0.12% and your stop is 0.4%. Cost in R?
4. Name three items on the pre-market checklist.
5. After two losses in the morning, what does the routine say?

<details><summary>Answers</summary>

1. If price jumps through the limit, the order stays unfilled and you are still in a losing trade.
2. ATM (delta ≈ 0.5), 2+ days to expiry for indices: the best cost/edge balance in E007; very short expiries have extreme theta and spreads.
3. 0.12 ÷ 0.4 = 0.30R.
4. Any three: calendar, GIFT Nifty/VIX/US futures, levels, written plan with one setup, daily max loss, journal view.
5. Stop trading for the day.
</details>

## Practice drill (one week)

1. Every day, complete the pre-market checklist in writing, even if you trade nothing.
2. Paper-trade only your one setup in its window, with a stop placed within a minute of each fill.
3. At the end of the week compute: % of days the checklist was complete, % of trades with the stop placed in time, average slippage versus your planned entry. Target: 100%, 100%, and a measured slippage number you can use in your cost model.
