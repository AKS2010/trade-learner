# Evidence map: what is proven, what is folklore

This page grades every method in the course. Use it whenever a video, course or PDF tells you something "works".

**How to read the grades**

- **A: published and replicated.** Peer-reviewed work, found in more than one market or period. Still not automatically profitable after costs.
- **B: some evidence.** One or two studies, or an effect that is real but too small to trade at retail costs.
- **C: practitioner method.** Widely taught, plausible, useful for organising what you see, but no independent test shows a profit after costs.
- **D: folklore or tested and failed.** No support, or tested (often in this repo) and lost money.
- **Risk tool:** not a source of profit; it helps you avoid bad trades or size them.

"Repo" means this desk's own research log (`swing_screener/RESEARCH_LOG.md`) or gold report (`swing_screener/GOLD_INTRADAY_RESEARCH.md`). Every repo test was out-of-sample and included costs.

## 1. Facts about markets (use these with confidence)

| Fact | Grade | Source |
|---|---|---|
| Intraday volatility follows a U-shape on stock markets (busy open, quiet lunch, busy close) and a session pattern on FX and gold. | **A** | Andersen & Bollerslev (1997), *J. Empirical Finance*, "Intraday periodicity and volatility persistence". Repo: NSE first 30 minutes hold 54-60% of the day's range; gold volatility peaks 12-15 UTC. |
| Most retail day traders lose; costs are a large share of the loss. | **A** | SEBI 2024 (two studies), Barber et al. (2014), Chague et al. (2019). See `00_start_here.md`. |
| Stock returns tend to come overnight (close to open), not during the day. | **A** | Lou, Polk & Skouras (2019), *J. Financial Economics*, "A tug of war". Repo E020: NSE top 200 night +19 bp a day vs day −12.5 bp, but not tradable after cash delivery costs. |
| Gold has risen overnight and fallen during US hours, on average. | **B** | Blose & Gondhalekar, COMEX 1985-2012 ([Springer](https://link.springer.com/10.1007/s12197-017-9403-0)). Repo: `overnight_long` near miss, +0.07R. |
| Intraday momentum: the first part of the day helps predict the last half hour. | **B** | Gao, Han, Li & Zhou (2018), *JFE* (S&P 500); Baltussen et al. (2021), *JFE*, 60+ futures ([EUR](https://repub.eur.nl/pub/131621)). Repo: not found on gold (`late_momentum` +0.00R). |
| Scheduled US data (NFP, CPI, FOMC) causes gold's biggest intraday moves. | **A** (as volatility) | Elder, Miao & Ramchander (2012), *J. Banking & Finance*, metal futures and US news. Repo: the 4 Dec 2026 NFP bar moved gold $65 in five minutes. **Direction is not predictable from the chart.** |
| Stop and take-profit orders cluster at round numbers, so price often stalls or runs there. | **B** | Osler (2003), *J. of Finance*, "Currency orders and exchange rate dynamics"; Osler (2000), FRBNY *Economic Policy Review*, "Support for resistance". |
| Stocks with listed options tend to close near a big strike on expiry day ("pinning"). | **B** | Ni, Pearson & Poteshman (2005), *JFE*. Repo E039: NIFTY max-pain pinning +0.075R in discovery, −0.081R in validation. Not tradable. |
| Signed options flow (who opened which trades) predicts stock returns. | **B** | Pan & Poteshman (2006), *Rev. Financial Studies*. It used non-public signed data. Repo E039: public end-of-day OI data holds a small real signal (IC about 0.03), worth about 6 bp gross against 10 bp costs. |
| Order-flow imbalance explains price changes over seconds. | **A** (contemporaneous) | Cont, Kukanov & Stoikov (2014), *J. Financial Econometrics*. It explains the move as it happens; turning it into a forecast needs speed and data a retail trader rarely has. |

## 2. Methods

| Method | Grade | What the evidence says | Repo result |
|---|---|---|---|
| Technical trading rules in general | **B → D after costs** | Early studies found moving-average rules worked (Brock, Lakonishok & LeBaron, 1992, *J. of Finance*). Later work that corrects for trying many rules finds the profits mostly vanish (Sullivan, Timmermann & White, 1999; Bajgrowicz & Scaillet, 2012, *JFE*). Survey: Park & Irwin (2007), *J. Economic Surveys*. | Daily/H4 trend systems on gold pass (tsmom120, H4 trend). NSE swing lab edge comes from 3 boom years (E025). |
| Opening range breakout (ORB) | **B** | Zarattini & Aziz (2023, [SSRN](https://papers.ssrn.com/abstract=4416622)): 5-min ORB on "stocks in play" and QQQ, profitable in their sample. Independent replications on indices report the gross edge but about zero net. | NSE stocks: reject (E023). Nifty: watch. H062 stocks-in-play ORB: gross positive, net −0.07R. Gold `orb_m5`: borderline pass on 73 trades. |
| Support and resistance (horizontal levels) | **C** | Osler's studies show levels from *firms' published lists* had some value in FX; round numbers matter. No study shows that a retail trader drawing their own lines profits after costs. | E037 (H077): first touch of 16 level types on 91,583 NSE events, bounce vs break 47-52% (random is 50%). No edge. |
| Supply and demand zones | **C/D** | The same idea as S/R with a wider zone. No independent test found. | Not tested separately; covered by E037. |
| Candlestick patterns | **D** | Marshall, Young & Rose (2006), *J. Banking & Finance*: no value on the Dow 1992-2002. Lo, Mamaysky & Wang (2000), *J. of Finance*: some patterns carry a little information, but that is not a profit. | E037 chart patterns (flag, double top/bottom, gap go/fade, NR7 ORB): all net negative. |
| VWAP | **Risk tool** | VWAP was built as an execution benchmark (Berkowitz, Logue & Noser, 1988, *J. of Finance*). Institutions trade around it, so it is a fair "value" line. Its use as a signal is practitioner lore. | E037 tested VWAP touches for stocks: no edge. |
| Volume profile and Market Profile (POC, value area, initial balance) | **C** | Created by Steidlmayer at the CBOT; taught by Dalton (*Mind Over Markets*). Good for describing where the day traded. Little independent testing. | Not tested directly. Initial balance ideas overlap with ORB tests. |
| Order flow (footprint, delta, CVD, absorption) | **C** (for retail) | The academic link (Cont et al.) is real but works over seconds. Footprint reading is a skill used by futures scalpers; there are no published retail track records. NSE cash and spot gold give you no true exchange order flow; Nifty futures and COMEX GC do. | Not testable with the repo's bar data. |
| Relative volume | **C** | Practitioner. | E041 (H082): does not rescue the NSE intraday engine; best filter uplift +0.077R fell to +0.027R in validation. |
| Moving averages (8/9/20 EMA, golden cross) | **B daily, D intraday** | Trend following on daily data has the strongest evidence of any technical idea (time-series momentum: Moskowitz, Ooi & Pedersen, 2012, *JFE*). Intraday MA crossovers have no comparable support. | Gold D1/H4 trend passes. NSE intraday MA-based families: all net negative (E026). |
| RSI and other oscillators | **C** | Short-term reversal (buy a dip inside an uptrend) is a documented effect on daily data. Intraday use is folklore. | Gold `trend_dip` (H1 RSI(2) in a D1 trend): near miss, +0.08R, 66% wins. `rsi2_trend_m5`: PF 0.58, negative every year. |
| Floor pivots and CPR | **D** | Old pit-trader levels. No independent test of profit. | E024 (H044): NSE breakout PF 0.86, pullback 0.76, fade 0.78, all negative. Gold: no edge. |
| Fibonacci retracements | **D** | Retracement depths follow a smooth distribution with no special levels (arXiv 1605.03559). | E032 (H069): Fibonacci variants no better than non-Fibonacci controls. |
| Elliott Wave | **D** | No independent test supports forecasting skill; counts are subjective. | Gold Elliott structures: "too rare" to test, none validated. |
| Wyckoff (accumulation, spring, upthrust) | **C** | Useful vocabulary for a failed breakdown ("spring") or failed breakout ("upthrust"). No independent test. | The nearest tested idea, failed-breakout reversal at a level, showed no edge (E037). |
| ICT / Smart Money Concepts (liquidity sweep, FVG, order block, killzones) | **D** | No peer-reviewed support. Many terms rename older ideas (stop run, gap, last opposite candle, session times). Killzones are real volatility windows, which is an **A** fact; the edge claim is not. | E008: 117 variants, 0 passed. NSE index −0.30R; stocks −0.44R. E009: gold London + NY AM PF 0.83. |
| CRT (candle range theory) | **D** | Promotional reels only. | E010/E011: proxy champion `crt_h1` failed on 11 years of MT5 H1 (PF 1.05). NSE: reject. |
| Options OI, PCR, max pain, long build-up | **B as information, D as a trade** | See Pan & Poteshman, Ni et al. above. | E039 (H080): no feature (PCR, max pain, walls, skew, IV, buildup) has a stable edge; buildup continuation lost −0.11 to −0.14R in validation. |
| Price momentum / relative strength (3-12 months) | **A** (daily/monthly) | Jegadeesh & Titman (1993), *J. of Finance*; industry momentum, Moskowitz & Grinblatt (1999). | E037: NSE 12-1 momentum top 20 +1.4%/yr over equal weight (weak recently). v6 Leader Pullback beats random entries 11 of 12 years. |
| Post-earnings announcement drift (the root of "episodic pivots") | **A** | Bernard & Thomas (1989, 1990). | Not tested as a strategy on the desk. Rough P2 base rate: 34 results-type gaps, 32% ran +10% in 30 days. |
| Unusually high volume predicts higher returns next month | **B** | Gervais, Kaniel & Mingelgrin (2001), *J. of Finance*, "The high-volume return premium". | Volume filters intraday: no edge after costs (E041, E042). |
| Head-and-shoulders patterns | **B** as information, **C** as a strategy | Savin, Weller & Zvingelis (2007), *J. of Financial Econometrics*: predicted 5-7%/yr excess returns, weak stand-alone. | Not tested. |
| VCP, CAN SLIM, cup with handle, Stage analysis | **C** | Practitioner (Minervini, O'Neil, Weinstein). | Coded cousin `mlens_bo` (tight-box breakout with confirmation): **passed**, OOS +0.22R, PF 1.47 (E043). As-written guide version −0.05R. |
| CFTC COT positioning for gold | **C** | No peer-reviewed support found; vendor studies only. | Not tested. |
| Sector rotation | **B (daily/weekly)** | Industry momentum (Moskowitz & Grinblatt, 1999, *J. of Finance*). This is a swing idea, not intraday. | Swing lab only. |
| News straddle on gold | **B gross, D net** | Real follow-through after US data. | Repo 8 Dec 2026: gross +0.26R train / +0.31R test, positive 11/11 years; with realistic news spread and slippage PF 0.27. Waiting for a real-tick test. |

## 3. Psychology and process

| Claim | Grade | Source |
|---|---|---|
| People sell winners too early and hold losers too long (disposition effect). | **A** | Shefrin & Statman (1985), *J. of Finance*; Odean (1998), *J. of Finance*. |
| Trading more, especially when overconfident, lowers returns. | **A** | Barber & Odean (2000), *J. of Finance*, "Trading is hazardous to your wealth"; (2001), *QJE*, on overconfidence. |
| Losing day traders keep trading at nearly the same rate as winners; most do not learn. | **A** | Barber, Lee, Liu & Odean, companion paper; Chague et al. (2019). |
| Journalling and deliberate review improve trading. | **C** | Strong in other skills (Ericsson et al., 1993, on deliberate practice). For trading, it is practitioner advice (Steenbarger and others). It is still the best tool you have. |
| A fixed small risk per trade and a daily loss limit prevent ruin. | **Risk tool, mathematically true** | Kelly (1956); any risk-of-ruin calculation. See Module 6. |

## 4. The one-line summary

**Almost nothing that is taught as an intraday "edge" has survived an honest test after costs.** What does hold up is (1) market rhythm facts that tell you *when* to be careful, (2) trend following on daily and 4-hour charts, and (3) risk management. Treat everything else as a hypothesis for your paper book.
