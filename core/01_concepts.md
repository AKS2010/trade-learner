# Module 1: Concepts. What moves price, and who is on the other side

**Goal:** understand why prices move during the day, who you are trading against, and why costs decide almost everything for an intraday trader.

## 1.1 A price is the last trade between two people who disagree

Every trade has a buyer and a seller. Price moves up when buyers are willing to pay more to get filled than sellers demand, and down when sellers are in more of a hurry. "More buyers than sellers" is wrong: the number of shares bought always equals the number sold. What differs is **urgency**.

- A **limit order** waits at a price. It *provides* liquidity. Limit orders form the **order book**.
- A **market order** takes the best price available now. It *takes* liquidity. Market orders move price.
- The gap between the best bid (highest buyer) and best ask (lowest seller) is the **spread**. You pay it every time you use a market order.

```
Order book (simplified, Nifty future)     Someone buys 600 at market. Fills, best price first:
  ASK 26,010.0   300                        200 @ 26,009.0
  ASK 26,009.5   250                        250 @ 26,009.5
  ASK 26,009.0   200   <- best ask          150 @ 26,010.0
  ---------------------                     New best ask = 26,010.0 (150 left there).
  BID 26,008.5   400   <- best bid          Price "moved up" because one buyer was in a hurry,
  BID 26,008.0   350                        not because there were more buyers.
```

## 1.2 Who is on the other side of your intraday trade

| Participant | What they do intraday | What it means for you |
|---|---|---|
| Market makers and HFT firms | Quote both sides, earn the spread, hedge in milliseconds. | They are faster than you on any signal that lasts seconds. Don't compete on speed. |
| Institutions (funds, banks) | Buy or sell big blocks slowly, often against VWAP, over hours or days. | Their flow creates the intraday trends you want to ride. You can't see it directly; you infer it from how price behaves around VWAP and levels. |
| Option sellers and hedgers (NSE) | Delta-hedge large option positions; their hedging can pin or push the index near big strikes. | Explains why expiry days behave differently. |
| Central banks, ETFs, jewellers (gold) | Slow, large, mostly not intraday. | They set gold's trend over months, not its 5-minute moves. |
| Retail traders | Chase breakouts, place stops at obvious places, trade too often. | The obvious stop below yesterday's low is a *pool of orders* someone can trade against. |

**Key idea:** intraday trading is close to a **zero-sum game before costs, and negative-sum after costs.** Every rupee you make comes from someone who is wrong about the next hour, and the broker, exchange and government take a slice of every trade either way.

## 1.3 Trend, range, and the "auction"

Markets spend their time in two states:

- **Trending (imbalance):** price moves away from value in one direction because one side is in a hurry. Pullbacks are shallow.
- **Ranging (balance):** price rotates around a fair value. Moves away from it tend to come back.

Market Profile traders call this the **auction**: price moves to find a level where trade happens on both sides, then rests there until new information arrives. It is a useful way to *describe* a day. It is not, by itself, a signal (see the evidence map).

```
Trend day                          Range (balance) day
        ___/‾‾                      ‾\    /‾\    /‾
     __/                              \__/   \__/
  __/      shallow pullbacks          rotations around a middle
_/         open near one end,         open and close near the middle
           close near the other
```

The 20 Nov 2026 Nifty chart in Module 2 is a trend day; 23 Nov 2026 is a failed gap that reversed.

## 1.4 Why costs decide intraday results

This is the most important idea in the course. Write it down.

**Cost in R = round-trip cost in % ÷ stop distance in %.**

R is your risk on one trade (entry to stop). If your round-trip cost is 0.10% of price and your stop is 0.22% away, every trade starts at **−0.45R**. That is exactly what the repo found for the NSE intraday course engine (E041): about zero edge before costs, and **−0.45R per trade after costs, because its median stop was 0.22% of price**.

| Stop distance (% of price) | Cost 0.10% round trip, in R | Cost 0.03% (index futures), in R |
|---|---|---|
| 0.15% | 0.67R | 0.20R |
| 0.22% | 0.45R | 0.14R |
| 0.50% | 0.20R | 0.06R |
| 1.00% | 0.10R | 0.03R |

Repo E040 measured the same thing on 11,512 trades: costs were **0.84R at stops ≤ 0.15%**, 0.50R at 0.15-0.25%, 0.34R at 0.25-0.4%, and **0.13R above 0.6%**.

**Consequence:** tight-stop scalping on NSE cash stocks needs a win rate and reward that almost no one achieves. Wider stops, fewer trades, and cheaper instruments (index futures) are the only ways to make cost per R small.

Gold is different in degree: the dollar spread stayed about flat while the price quadrupled, so cost per 5-minute move fell from about 1.0 (2017-19) to 0.11 (2026) (repo, MT5 regime study). Gold intraday became *possible* recently; it is not proven *profitable*.

## 1.5 Expectancy: the only number that matters

**Expectancy (in R) = win rate × average win (R) − loss rate × average loss (R) − cost (R).**

Example: 40% winners at +2R, 60% losers at −1R, cost 0.1R → 0.4×2 − 0.6×1 − 0.1 = **+0.1R per trade**. Over 200 trades at ₹1,000 risk that is +₹20,000. Change the cost to 0.45R and it becomes −0.25R per trade: −₹50,000.

Win rate alone tells you nothing. A 70% win rate with small wins and big losses can lose; a 30% win rate with 3R winners can win.

## 1.6 Edge, luck and sample size

With 30 trades you cannot tell skill from luck. The standard error of your average R is roughly **(spread of trade results) ÷ √(number of trades)**. For a typical intraday system with results spread about 1.2R, 30 trades give an error of ±0.22R. You need **100-200 trades** before an expectancy of +0.1R means anything. That is why the practice plan (Module 8) counts trades, not weeks.

## Common mistakes

1. Thinking "more buyers than sellers" moves price. Urgency moves price.
2. Judging a setup by its win rate instead of expectancy after costs.
3. Using tight stops "to keep risk small" without noticing that costs grow as the stop shrinks.
4. Believing 20 winning trades in a row prove an edge.
5. Forgetting that the other side of your trade is often faster and better informed.

## Self-check quiz

1. Your stop is 0.25% away and round-trip cost is 0.10%. What is your cost in R?
2. A system wins 35% of the time. Average win +2.2R, average loss −1R, cost 0.15R. What is its expectancy?
3. Why does a market order to buy push price up, if the number of shares bought equals the number sold?
4. Name two kinds of participant you will never beat on speed.
5. You have 40 paper trades averaging +0.15R. Is that evidence of an edge?

<details><summary>Answers</summary>

1. 0.10 ÷ 0.25 = **0.40R** per trade.
2. 0.35×2.2 − 0.65×1 − 0.15 = 0.77 − 0.65 − 0.15 = **−0.03R**. Slightly losing.
3. The buyer accepts the sellers' asking prices, working up the order book, so the last traded price rises. The buyer's urgency moves price.
4. Market makers and HFT firms (also any algorithm co-located at the exchange).
5. No. With 40 trades the error is about ±0.19R (1.2 ÷ √40), so +0.15R is well within luck. Keep going to 100+ trades.
</details>

## Practice drill (30 minutes)

1. Open the app's paper book history (or `swing_screener/data/intraday_trades.parquet` if you prefer a notebook) and pick 20 recent intraday trades.
2. For each, write: stop distance in % of price, round-trip cost in %, cost in R.
3. Work out the average cost in R. Compare it with the trade's gross R.
4. Write one sentence: "At my current stop widths, costs take ___ R per trade, so my setup must earn more than ___ R gross just to break even."
