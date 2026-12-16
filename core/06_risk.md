# Module 6: Risk. Sizing, expectancy, drawdown and limits

**Goal:** size every trade so that being wrong is cheap, know the numbers that describe a strategy, and set limits that stop one bad day from becoming a bad month.

## 6.1 R: measure everything in risk units

**1R = the money you lose if the stop is hit** (entry − stop) × quantity. Record every result in R, not rupees or dollars. It lets you compare a Nifty option trade with a gold trade and a ₹1 lakh book with a ₹10 lakh book.

## 6.2 Position sizing: fixed fractional

**Quantity = (book × risk %) ÷ (stop distance per unit).**

| Book | Risk % | Risk ₹/$ | Stop distance | Quantity |
|---|---|---|---|---|
| ₹1,00,000 | 0.25% | ₹250 | ₹6 per share (0.6% of a ₹1,000 stock) | 41 shares |
| ₹1,00,000 | 0.25% | ₹250 | Nifty ATM option, stop ₹25 of premium × one lot (e.g. 65-75 units; check NSE's current lot size) ≈ ₹1,600-1,900 | under 1 lot → **skip** |
| $10,000 | 0.25% | $25 | Gold $6 | 0.04 lots |

**While learning: 0.25% per trade. Never above 1%.** At 0.25%, ten losses in a row (which will happen) cost 2.5%. At 2%, they cost 18%, and you would need +22% to get back.

**Kelly criterion** (Kelly, 1956): the growth-maximising bet is roughly expectancy ÷ variance of results. For a +0.1R system with results spread 1.2R, full Kelly is about 7% risk per trade. Professionals use a **quarter to a half of Kelly at most**, because the expectancy estimate is uncertain. With an *unproven* edge, the right Kelly fraction is close to zero. That is the maths behind 0.25%.

## 6.3 Expectancy and its friends

| Metric | Formula | Good sign |
|---|---|---|
| Expectancy (R) | average net R per trade | > +0.10R after costs, over 100+ trades |
| Win rate | winners ÷ trades | Only meaningful together with average win/loss |
| Payoff ratio | average win ÷ average loss | With win rate, gives expectancy |
| Profit factor (PF) | gross wins ÷ gross losses | > 1.2 after costs (the repo's gate) |
| Max drawdown (R) | worst peak-to-trough of cumulative R | Smaller than you can stand; expect the future one to be 1.5-2× the backtest's |
| Standard error | spread of R ÷ √trades | Expectancy should be > 2× this before you trust it |
| Rule adherence | trades that followed every rule ÷ all trades | ≥ 95% |

**Break-even win rate** for a payoff ratio b and cost c (both in R): **(1 + c) ÷ (1 + b)**. At 2R targets and 0.1R cost: 1.1 ÷ 3 = 37%. At 2R and 0.45R cost: 48%.

## 6.4 Losing streaks are normal

With a 40% win rate, **a streak of 8 or more losses somewhere in 200 trades is more likely than not**. Expect it. Plan for it. A streak is not evidence the setup broke; a negative expectancy over 100+ trades is.

| Win rate | Typical longest losing streak in 200 trades |
|---|---|
| 60% | 5-6 |
| 50% | 6-8 |
| 40% | 8-10 |
| 30% | 11-13 |

## 6.5 Limits: the circuit breakers

| Limit | Suggested level while learning | Why |
|---|---|---|
| Per trade | 0.25% | Survive streaks |
| Per day | −2R or 2 losing trades, then stop | Most blow-ups start as one bad day plus "revenge" trades |
| Per week | −5R, then trade only paper until the weekly review | Breaks a slide early |
| Per month / drawdown | −10R or −5% of book from peak: stop, review, reduce size by half when restarting | Protects against a broken setup or a broken trader |
| Open positions | 1 at a time at first | Intraday positions in the same market are one bet |
| Correlation | Nifty, BankNifty and bank stocks are one bet; gold and silver mostly one bet | Don't double risk by accident |

The app's paper book already has budgets (e.g. the intraday budget % used in the daily review). Use them.

## 6.6 Gap and event risk

- **NSE:** intraday positions are closed by the day's end, so overnight gaps don't apply. But event spikes (RBI, results, global shocks) can jump through stops intraday.
- **Gold:** US data can gap through a stop by many times its distance (4 Dec 2026: $65 in one bar). Rule: no new entries in the blackout windows; if holding, size for a 3× stop gap.

## 6.7 Risk of ruin, in one sentence

If your expectancy is negative, risk of ruin is 100% eventually, whatever your size. If it is positive but uncertain, smaller size buys you time to find out. **Size is how you pay for learning.**

## Common mistakes

1. Sizing by "lots I'm comfortable with" instead of the formula.
2. Raising size after a winning week.
3. Moving the stop further away to avoid being stopped out.
4. Counting five correlated bank-stock trades as five separate bets.
5. Ignoring the daily limit "just this once".

## Self-check quiz

1. Book ₹2,00,000, risk 0.25%, stop ₹8 per share. Quantity?
2. A setup has 2R targets and 0.3R costs. Break-even win rate?
3. Your 60-trade expectancy is +0.12R with spread 1.1R. Is it significant?
4. Why do professionals use only part of the Kelly fraction?
5. You have lost 2R by 10:30. What now?

<details><summary>Answers</summary>

1. ₹500 ÷ ₹8 = 62 shares.
2. (1 + 0.3) ÷ (1 + 2) = 43%.
3. Standard error = 1.1 ÷ √60 = 0.14R. +0.12R is less than one standard error: not significant. Keep going.
4. The edge estimate is uncertain; over-betting a smaller-than-thought edge leads to large drawdowns or ruin, while under-betting only grows slower.
5. Stop trading for the day. Journal, review, come back tomorrow.
</details>

## Practice drill (spreadsheet, 45 minutes)

1. Build a sheet with columns: date, setup, entry, stop, quantity, exit, gross R, cost R, net R, cumulative R, peak, drawdown, rule followed.
2. Add formulas for expectancy, win rate, payoff ratio, PF, max drawdown, standard error, adherence %.
3. Fill it with 50 random results (e.g. 40% at +2R, 60% at −1R, minus 0.1R cost) using `RAND()`. Recalculate 10 times and note how much expectancy and max drawdown change **with the same true edge**. That variation is what luck looks like.
4. Use this sheet (or the app's journal export) for every module from now on.
