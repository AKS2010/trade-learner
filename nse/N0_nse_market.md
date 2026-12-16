# NSE track, Module N0: How the NSE intraday market works

**Goal:** know the clock, the instruments, the costs and the options data (OI, PCR, max pain) well enough to plan a day. Rules on contract sizes and expiry days change often; **always confirm the current ones on nseindia.com and your broker's site** before relying on a number here.

## N0.1 The NSE clock (IST)

| Time | What happens | What it means for you |
|---|---|---|
| 06:30 onward | GIFT Nifty (NSE IX) trades | Pre-market cue for the open; also watch US futures and Asian markets |
| 09:00-09:08 | Pre-open order collection (cash) | Indicative opening price forms |
| 09:08-09:15 | Order matching and buffer | Opening price set for stocks |
| **09:15** | Continuous trading starts | The busiest 30 minutes: 54-60% of the day's range (repo) |
| 09:15-10:15 | Opening range and initial balance form | Where most ORB and gap setups are decided |
| 12:15-14:15 | Quietest stretch (repo: 0.09-0.10 ATR per 30 min) | Fewer, worse breakouts; spreads in options widen |
| ~15:10-15:20 | Brokers auto-square intraday (MIS) positions | Be flat before your broker does it at a bad price |
| 15:00-15:30 | The official close is the volume-weighted average of this window | "Close" on daily charts is not the 15:29 print |
| 15:30 | Market closes | |

**Expiry days** change the intraday rhythm: option sellers' hedging can pin the index near big strikes and produce sharp late moves. Under SEBI's October 2024 measures each exchange keeps a weekly expiry on one benchmark index only; on NSE that is Nifty (BankNifty options moved to monthly). The weekday has also changed over time. **Check the current expiry calendar.**

## N0.2 Instruments for intraday

| Instrument | How you go long / short | Cost per round trip (repo models) | Notes |
|---|---|---|---|
| Cash stock, intraday (MIS) | Buy/sell; shorting allowed intraday only | about **0.10%** (H077, E041) | Cheapest way to trade stocks in small size, but costs are large against tight stops |
| Stock futures | Long/short | lower than cash | Lot sizes are large (₹5 lakh+ notional) |
| Index futures (Nifty, BankNifty) | Long/short | about **0.03-0.08%** (H077 / E026) | The cheapest per R. One lot risks about ₹10,900 at a typical stop (E026), too big for a ₹1 lakh book |
| Index and stock options (buy) | Buy CE for long, PE for short | spread ~0.4% of premium (index), ~1% (stocks) (E007), plus charges | Limited loss, but time decay (theta) and IV changes. Repo: options roughly halve the cost drag vs cash for the course engine (E007) |
| Options (sell) | Needs large margin | | Unlimited risk; not for this course |

**Repo E007 lesson:** buying ATM options turned the course engine's −0.47R (cash) into about −0.21R per trade. Better, still negative. The instrument can reduce the cost; it can't create an edge.

## N0.3 Index structure: what moves Nifty and BankNifty

- **Nifty 50** is weighted by free-float market cap. A handful of stocks (the big private banks, Reliance, the large IT names, Infosys, ITC, L&T) move it. If HDFC Bank and ICICI Bank are both up 1.5%, Nifty rarely falls much.
- **BankNifty** is a dozen bank stocks, dominated by HDFC Bank and ICICI Bank. It moves about 1.2-1.5× Nifty.
- **Breadth:** how many stocks are up versus down. A Nifty rise carried by two heavyweights with weak breadth is fragile.
- **Global cues:** GIFT Nifty, US futures, the dollar-rupee rate, crude oil, and FII flows (published after the close by NSE).
- **India VIX:** the market's expected 30-day volatility from Nifty options. High VIX = wider ranges; widen stops and cut size.

## N0.4 Options data: OI, change in OI, build-up

**Open interest (OI)** is the number of contracts still open. It rises when a new buyer meets a new seller, and falls when both close.

| Price | OI | Name | Usual reading |
|---|---|---|---|
| Up | Up | **Long build-up** | New longs entering |
| Down | Up | **Short build-up** | New shorts entering |
| Up | Down | **Short covering** | Shorts exiting (rally may be short-lived) |
| Down | Down | **Long unwinding** | Longs exiting |

**Option chain readings:**

- **Call OI wall:** the strike with the most call OI, read as resistance ("writers defend it").
- **Put OI wall:** the most put OI, read as support.
- **PCR (put-call ratio):** total put OI ÷ total call OI. High PCR is read as "bullish" (puts are being written), low as bearish, extremes as contrarian.
- **Max pain:** the strike where option buyers in total lose the most at expiry. The claim is that the index "gravitates" there near expiry.
- **IV and skew:** implied volatility and how puts are priced against calls.

**What the evidence says (read this before using any of the above):**

- Academic: signed option flow predicts stock returns (Pan & Poteshman, 2006), but that used non-public data on who opened which trade. Pinning near strikes on expiry is real for optionable stocks (Ni, Pearson & Poteshman, 2005).
- **Repo E039 (H080)**, 501 sessions of NSE F&O data, 8.78 million option rows, 301,703 futures trades:
  - End-of-day positioning carries a **small, real** next-day signal (cross-sectional IC about 0.03, t 3.4 out of sample).
  - It is worth about 6 bp gross at the extremes against a 10 bp round trip, so **it cannot be traded at these costs**.
  - **No single feature** (PCR, max pain, OI walls, skew, IV, build-up) had a stable edge. Discovery leaders reversed in validation (e.g. PCR h5 −0.111R, t −3.4).
  - Max-pain pinning on NIFTY: +0.075R in discovery (t 0.7), −0.081R in validation.
  - Futures build-up continuation lost −0.11 to −0.14R in validation.
- The intraday OI horizon (12:25 snapshot) is still being collected; the end-of-day result is a strong prior against it.

**How professionals use OI:** as **context and risk**, not entries. A huge call wall 100 points above is a reason to take profit before it, or to avoid buying calls into it, not a reason to short. The intraday course you studied says the same: "OI sets the bias but never the entry, stop or target" (`IntradayCourse_Rules.md` §3).

## N0.5 F&O stock specifics

- **Ban period:** when a stock's F&O open interest exceeds 95% of its market-wide position limit, no new F&O positions are allowed. Prices can be jumpy; avoid.
- **Corporate actions, results days:** gaps and wide ranges. The repo found TECHM's 15m data needed fixing after a corporate action (E027): check your data too.
- **Stocks in play:** stocks with news, results or unusually high pre-open volume. ORB research (Zarattini & Aziz) works on these, not on random stocks. Repo H062 (in-play ORB) is the closest NSE test: gross positive, net −0.07R; in the shadow book.

## Common mistakes

1. Treating PCR or max pain as entry signals.
2. Trading options without checking the bid-ask spread (1% on stock options is 0.5R if your option stop is 2%).
3. Ignoring the broker's auto-square time.
4. Sizing an index futures trade for a ₹1 lakh book (one lot is far too much risk).
5. Trading a stock in the F&O ban or on its results day without knowing.

## Self-check quiz

1. Price falls and OI rises. What is it called?
2. What did the repo find for max-pain pinning on Nifty out of sample?
3. Why is the NSE daily close not simply the last trade?
4. Name two reasons index futures are the cheapest instrument per R, and one reason they may not suit a small account.
5. What happens to a stock in the F&O ban?

<details><summary>Answers</summary>

1. Short build-up.
2. −0.081R per trade in validation (after +0.075R, t 0.7, in discovery). No edge.
3. It is the volume-weighted average price of 15:00-15:30.
4. Low round-trip cost (about 0.03-0.08% in the repo's models) and a tight spread; one lot is large, so even a normal stop risks about ₹10,900, far above 1% of ₹1 lakh.
5. No new F&O positions can be opened until OI falls below the limit; existing positions can only be reduced.
</details>

## Practice drill (option chain, 20 minutes a day for 2 weeks)

1. At 09:00 IST, write the GIFT Nifty level, the previous close, India VIX, and the largest call and put OI strikes for the current Nifty expiry.
2. Write one sentence of *context* (not a trade): "Range likely between ___ and ___; VIX says wider/narrower than normal."
3. At 15:30, record where Nifty closed against your range and the OI walls.
4. After 10 days, count how often the close was inside the walls. Compare with how often it was inside yesterday's high-low range. (Most people find the plain range is as good as the OI walls, which matches E039.)
5. Log your daily context line in the decision journal as a `view` (see Module 7) so it is scored automatically.
