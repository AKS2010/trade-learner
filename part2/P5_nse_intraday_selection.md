# Part 2, Module P5: NSE intraday, choosing the right stock and reading the open

**Goal:** pick the few stocks worth watching on a given day, and read the first hour well enough to know which of the N4 setups (if any) fits. Selection matters more intraday than swing, because most stocks on most days are just noise plus costs.

**Read the honest part first.** The desk has never found a coded NSE intraday edge after costs (Module N4). The closest leads are the in-play opening-range breakout (H062, gross positive, −0.07R net) and the index trend day (H057, gross +0.1R, n = 132). The selection skills below are the hand-traded part that code can't fully capture. Whether they give *you* an edge is what your paper log will show.

## P5.1 What makes a stock "in play"

A stock is in play when something new brings in more traders than usual. The ORB research that worked (Zarattini & Aziz) traded **only** such stocks.

| Sign | Where to see it | Threshold that pros use |
|---|---|---|
| News or results | NSE announcements, Toolkit → News impact | Fresh, material, overnight |
| Gap | Pre-open (09:00-09:08) indicative price | ≥ 1.5-2% for large caps, ≥ 3% for mid caps |
| Pre-open and first-5-minute volume | Broker depth, Smart Money board | ≥ 2-3× the stock's normal for that time (relative volume) |
| Displacement | Smart Money board | Move ≥ 0.5-1 × ATR in the first 15-30 minutes |
| Sector theme | Smart Money board's sector bars | 3+ stocks in the same group moving together |
| Clean daily chart | Stock lookup | Gap out of a base or through a daily level, not into resistance |

**Avoid:** stocks moving only because the whole market moves (they add nothing over trading Nifty), illiquid names with spreads over 0.05%, F&O-ban stocks.

## P5.2 Reading the first hour: five opening types

Market Profile traders (Dalton) classify the open by how price behaves in the first 30-60 minutes. These are descriptions, not signals, but they tell you which setup fits.

| Open type | What you see | What it suggests | Setup that fits |
|---|---|---|---|
| **Open-drive** | Opens and moves hard one way, never revisits the open | Strong conviction; possible trend day | First pullback / ORB with the drive (N1, N3) |
| **Open-test-drive** | Tests one side briefly (often a level), then drives the other way | Test found no business; strong move after | Entry after the test fails |
| **Open-rejection-reverse** | Moves one way, gets rejected at a level, reverses through the open | Earlier move was wrong-footed | Gap fade (N2) |
| **Open-auction (inside range)** | Rotates around the open, inside yesterday's range | Balance day likely | No breakout trades; range edges only or nothing |
| **Gap and go / gap and fail** | Gaps beyond yesterday's range; holds (go) or falls back inside (fail) | Breakaway vs trap | N1 if it holds, N2 if it fails |

The 20 Nov 2026 Nifty chart (Module 2) is an open-drive trend day; 23 Nov 2026 is a gap that failed.

## P5.3 The first pullback (the bread-and-butter intraday entry)

```
price
  |          /\  B
  |         /  \    /‾‾ C (break of B's high = entry)
  |   A    /    \  /
  |  drive/      \/  pullback holds VWAP / 8-20 EMA / OR high, on LOWER volume
  | _____/            stop below the pullback low
  |  OR
```

- **Look for:** an in-play stock drives in the first 15-30 minutes (A to B), pulls back on lighter volume to VWAP, the 8-20 EMA (5m) or the opening-range high, and holds.
- **Entry:** break of the pullback's last 5m high (C), or a 5m close back in the trend direction.
- **Stop:** below the pullback low. **Check cost in R**: on a stock, if this stop is under ~0.5% of price, skip or size to index options (Module N5).
- **Exit:** 1/2 at the high of the day / 2R, rest on a 5m close below the 20 EMA or VWAP; flat by 15:10.
- **No-trade:** pullback retraces more than 60% of the drive; pullback on heavier volume than the drive; after 11:30.

## P5.4 Relative strength intraday

On a day Nifty is down 0.8% by 10:30, the stocks that are **green** and holding above VWAP are where buyers are. On a strong up day, the stocks that **can't** rise are where sellers are. The Smart Money board's displacement list sorts this for you.

- **Long candidates:** green on a red market day, above VWAP, sector also green.
- **Short candidates (MIS or PE):** red on a green market day, below VWAP, sector also red.
- Index heavyweights tell you about Nifty: if HDFC Bank and ICICI Bank are both strong, BankNifty dips usually get bought.

## P5.5 VWAP behaviour

| Behaviour | Reading |
|---|---|
| Price stays above VWAP after 10:15, pullbacks hold it | Buyers in control; buy pullbacks only |
| Price crosses VWAP back and forth | Balance; no trend trades |
| Price reclaims VWAP after a morning sell-off and holds two 15m closes | Sellers exhausted; possible reversal (lower quality) |
| Price far above VWAP (> 2 standard deviations) | Stretched; don't chase, wait for a pullback |

## P5.6 Day-type judgement at 10:15

At 10:15 write one line: **trend day up / trend day down / range / unclear**. Use: open type, VWAP side, IB (first hour) size versus average, and breadth (Smart Money board's count of stocks up or down more than half a day). The desk's H057 rule (index trend day decided at 10:15) had gross +0.1R per trade on 132 trades; your written call is the hand-version of the same idea.

## P5.7 The no-trade list (more important than the trade list)

- Inside-range open on a quiet market (open-auction, low VIX).
- 12:00-14:00, unless a trend day is clearly running.
- Expiry-day afternoon, RBI/Budget until the news is out.
- After 2 losses or −2R.
- Any trade where cost in R is above 0.2 (Module 1 calculator).

## Common mistakes

1. Watching 30 stocks; you can only read 3-5 well.
2. Trading a stock that moves only because Nifty moves.
3. Buying the drive itself instead of the first pullback.
4. Calling every day a trend day at 09:30.
5. Tight stops on cash stocks that turn costs into the main loss.

## Self-check quiz

1. Name four signs that a stock is in play.
2. Describe an open-rejection-reverse and the setup that fits it.
3. Where are entry and stop on a first pullback?
4. Nifty is −0.8% at 10:30 and stock X is +1.2% above VWAP with its sector green. What does it tell you?
5. Give three items on the no-trade list.

<details><summary>Answers</summary>

1. Any four: fresh news/results, a gap ≥ 1.5-3%, relative volume ≥ 2-3×, displacement ≥ 0.5-1 ATR early, a sector theme, a clean daily chart.
2. Price moves one way, is rejected at a level and reverses through the open. A gap fade / failed breakout (N2).
3. Entry on the break of the pullback's last 5m high (or a 5m close back with the trend); stop below the pullback low.
4. Strong relative strength: buyers are present despite the market. It is a long candidate for a pullback entry, not a short.
5. Any three: quiet inside-range open, 12:00-14:00 without a trend day, expiry afternoon, RBI/Budget before the news, after 2 losses, cost in R above 0.2.
</details>

## Practice drill (20 sessions)

1. 08:45-09:15: build a shortlist of 3-5 in-play stocks plus Nifty, with the reason for each.
2. 09:15-10:15: write the open type for each and your 10:15 day-type call.
3. Paper-trade only first pullbacks in your shortlist, only with cost in R ≤ 0.2.
4. Weekly: compare your shortlist's moves with the Smart Money board's top displacement names. How many of the day's big movers did you have at 09:15? That hit rate is your selection skill, measured.
