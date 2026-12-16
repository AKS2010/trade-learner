# Gold track, Module G0: How the gold market works intraday

**Goal:** know gold's 24-hour session clock in your own time zone, which US data and macro drivers move it, and what that means for when to trade and when to stand aside.

## G0.1 What you are trading

- **XAUUSD (spot gold)** on MT5 is a CFD quoted by your broker, priced off the global over-the-counter market (London is its centre). There is **no central exchange and no true volume**: MT5 "volume" is tick count.
- **COMEX gold futures (GC, and micro MGC)** trade on CME in New York. They have real volume and order flow. Spot and futures move together; futures sit a little higher (carry).
- **MCX gold** (India) is priced from international gold plus USD/INR and import duty. This course's gold track is about XAUUSD.

**Gold is 24 hours, 5 days**, with a short daily break around 17:00-18:00 New York time (your MT5 server's midnight, roughly). Spreads widen at that break and on Monday's open.

## G0.2 The session clock

| Session | UTC (winter) | IST (winter) | Server time (repo's MT5, UTC+2 winter) | Character |
|---|---|---|---|---|
| Asia (Tokyo, Shanghai, Singapore) | 23:00-07:00 | 04:30-12:30 | 01:00-09:00 | Quieter, but growing: 32-34% of the day's range in 2025-26 (repo). Shanghai Gold Exchange opens 01:00 UTC |
| **London open** | 08:00 | 13:30 | 10:00 | Volume arrives; often breaks or tests the Asia range |
| LBMA Gold Price auctions | 10:30 and 15:00 London | 16:00 and 20:30 | 12:30 and 17:00 | Benchmark fixes. Repo: `fix_drift` PF 0.97, no effect now |
| **US data releases** | **13:30** | **19:00** | **15:30** | The biggest bars of the week. Repo: volatility peaks 12-15 UTC, about 40 bp/hour |
| COMEX day session | 13:20-18:30 | 18:50-00:00 | 15:20-20:30 | US participation, overlaps London until about 16:00 UTC |
| FOMC statement (8 per year) | 19:00 | 00:30 (next day) | 21:00 | Second big spike at the press conference 30 minutes later |
| Daily close / rollover | 22:00 | 03:30 | 00:00 | Wide spreads; don't hold tight stops through it |

**Summer (daylight saving):** London and New York each move one hour earlier in UTC (US data at 12:30 UTC = 18:00 IST; London open 07:00 UTC = 12:30 IST). The US and UK switch on different dates, so for 2-3 weeks in March and about one week in October-November the gap between them is an hour shorter. **Always check the economic calendar's time, not memory.**

**Repo time-of-day facts (gold):**

- Every single hour's average return has |t| < 2.1 and many flip sign between halves: **hour-of-day trading is noise**.
- Overnight (23:00-13:00 UTC) rose +10.4 bp/day; the US day (13:00-21:00) fell −7.7 bp/day (t 1.54 and −1.35). This matches the literature (Blose & Gondhalekar). It is the most promising intraday *effect*, still not proven as a trade.

## G0.3 A real day: the US jobs report, 4 Dec 2026

![XAUUSD 15m, 4 Dec 2026, session clock](../charts/gold_nfp_sessions_2026-12-04.svg)

**What happened (facts from the MT5 bars, server time):**

- Asia sold off hard: from about $3,750 to a low of $3,642.
- London (10:00-15:30 server) pushed a little below the Asia low (to $3,631, an $11 "sweep") and drifted.
- At 15:30 server (08:30 New York) the jobs report came out. The broker's recorded spread on that bar jumped from 25 to **154 points**, and the next bar opened **$65 higher**. No stop between $3,638 and $3,703 could have filled at its price.
- New York kept buying and closed at the day's high, $3,795.

**Lessons:**

1. In hindsight this looks like a perfect ICT "Judas swing": London sweeps the Asia low, then the real move goes the other way. **The repo tested exactly that model on 15 months of the owner's MT5 data: PF 0.83, −0.13R** (E009). You see the winners on charts; the average loses.
2. The direction of a data surprise can't be read from the chart before the release.
3. **Stops are not guarantees on news.** A gap of $65 through your stop means a loss many times your planned R. The fix is to be flat, or to have the position sized so the gap doesn't matter.

## G0.4 A real week: what London does with the Asia range

![XAUUSD H1, 23-27 Nov 2026: Asia ranges and London](../charts/gold_asia_range_h1_nov2026.svg)

In this week London took the Asia high on 23 and 27 Nov, the Asia low on 24 and 25 Nov, and stayed inside on 26 Nov. Afterwards: on the 24th price kept falling (continuation), on the 25th it reversed up (a "sweep"), on the 27th it fell back below the Asia high (failure). **Mixed, as the repo's 12-year study found:** first breaks of the previous day's high or low continue about 30% of the time and fail about 30% of the time, every year; only 2025 showed an edge (39% vs 30%).

## G0.5 What moves gold: the macro drivers

| Driver | Usual direction | How it shows up intraday | Evidence |
|---|---|---|---|
| **US real yields** (10-year TIPS yield) | Higher real yields → lower gold (gold pays no interest) | Moves on CPI, PCE, jobs data, Fed speakers | Long-run link documented (Erb & Harvey, 2013, *Financial Analysts Journal*, "The Golden Dilemma"). Widely reported to have weakened since 2022 while central banks bought heavily. Treat it as regime-dependent |
| **US dollar (DXY)** | Stronger dollar → lower gold, usually | Gold and DXY often move opposite in the same minute after US data | Common pattern; breaks down in crises when both rise |
| **Fed policy expectations** | Rate-cut hopes → higher gold | FOMC statement, press conference, minutes | Elder, Miao & Ramchander (2012) on metal futures reactions |
| **Inflation surprises** | Ambiguous: higher inflation (good for gold) vs higher rates (bad) | CPI day spikes, often both ways | Direction not reliable |
| **Risk-off / geopolitics** | Higher gold (haven) | Weekend gaps, sudden spikes | Episodic |
| **Central bank buying, ETF flows** | Slow, large | Sets the trend over months; invisible intraday | World Gold Council, *Gold Demand Trends* (quarterly) |
| **India and China physical demand** | Seasonal (Diwali, weddings, Chinese New Year) | Local premiums, not intraday | WGC |

**The US calendar to know** (all New York time):

| Release | When | Typical effect |
|---|---|---|
| **Non-farm payrolls (NFP)** | First Friday, 08:30 | Largest regular spike |
| **CPI** | About mid-month, 08:30 | Large spike |
| **FOMC statement / press conference** | 8 times a year, 14:00 / 14:30 | Two spikes; can reverse |
| PCE inflation | End of month, 08:30 | Medium |
| Weekly jobless claims | Thursday 08:30 | Small-medium |
| ISM manufacturing / services | 10:00, first business days | Medium |
| Retail sales, PPI, GDP | 08:30 | Medium |
| Fed chair testimony, speeches | Varies | Can be large |

**Rule from the repo (GOLD_INTRADAY_RESEARCH §5):** keep new entries out of **12:25-12:40 and 13:55-14:05 UTC** (summer times; shift one hour in winter) on CPI, NFP and FOMC days. That is where gold's largest bars come from.

## G0.6 Gold's current regime (from the repo, as of Dec 2026)

- 2025: +62%, the strongest trend efficiency in the data. 2026: −14% so far and −35% from the January peak (about $5,414), with the highest volatility (29% a year; daily ATR 2.7% of price).
- Cost per 5-minute range fell from about 1.0 (2017-19) to 0.11 (2026), because spreads stayed in dollars while price and volatility rose. **Intraday gold became cheaper to trade, which is why intraday systems improved in 2025-26.** The repo warns this is "necessary but not sufficient": pre-2025 low-cost days still lost −0.09R.
- **The robust gold edges in the repo are daily and 4-hour trend systems** (tsmom120 on D1: PF 2.81-3.39; H4 trend PF 1.36-1.41 across 11 years). Intraday is still research.

## Common mistakes

1. Treating MT5 tick volume as real volume.
2. Holding a tight stop through NFP or CPI and expecting it to fill at its price.
3. Using memorised session times through a daylight-saving change.
4. Believing "real yields up = gold down" is a law. It is a tendency that has broken for long stretches.
5. Trading every hour of the 24. Pick one session.

## Self-check quiz

1. What time is US 08:30 data in IST during the Indian winter (US standard time)? And during US daylight time?
2. What happened to the broker spread at the 4 Dec 2026 NFP release, and why does it matter for stops?
3. Name the two blackout windows the repo recommends on CPI/NFP/FOMC days.
4. Which gold intraday effect has both literature and repo support, and how strong is it?
5. Why did intraday gold strategies do better in 2025-26?

<details><summary>Answers</summary>

1. 19:00 IST in winter; 18:00 IST in summer.
2. It went from 25 to 154 points and the next bar opened $65 higher. Stops inside that gap fill far worse than planned.
3. 12:25-12:40 and 13:55-14:05 UTC (summer; one hour later in winter).
4. Overnight up / US day down: +10.4 bp vs −7.7 bp per day, t 1.54 / −1.35. Promising, not significant.
5. Costs relative to bar size fell sharply (cost / M5 ATR about 0.11 in 2026), and the market trended or crashed strongly. Neither is guaranteed to last.
</details>

## Practice drill (two weeks)

1. Make a one-page clock: Asia, London open, US data, COMEX, FOMC, rollover, in **IST and in your MT5 server time**, for both winter and summer.
2. Each Sunday, list the week's US releases (NFP, CPI, FOMC, PCE, claims, ISM) with times in IST and server time.
3. Each day, record: Asia high/low, London's first break (high, low, none), and where New York closed relative to the Asia range. After 10 days, tally continuation vs failure.
4. On one release day, watch the MT5 spread live (Market Watch, "Spread" column) from 2 minutes before to 5 minutes after the release, and write down the peak.
