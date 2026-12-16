# Start here: what this course can and cannot do

**Read this page first.** It sets the rules for the whole course.

## 1. The honest promise

This course teaches you to *read* intraday markets the way a professional does, to *test* ideas before you risk money, and to *run a process* that keeps losses small while you learn. It cannot promise that you will become a "top 1%" trader. No course can, and anyone who promises it is selling something.

What the evidence says about people who day trade:

| Study | Market and years | What it found |
|---|---|---|
| SEBI, July 2024 | NSE cash intraday, FY23, about 7 million traders | **More than 70% lost money.** Loss-makers paid trading costs on top that equalled 57% of their trading losses. Among people with more than 500 trades a year, 80% lost. ([Business Standard](https://www.business-standard.com/markets/news/over-70-intra-day-traders-incur-losses-during-fy23-reveals-sebi-study-124072401110_1.html)) |
| SEBI, Sept 2024 | NSE equity F&O, FY22-FY24 | **93% of over 1 crore individual traders lost money**, about ₹2 lakh each on average over three years, including costs. ([SEBI press release](https://www.sebi.gov.in/media-and-notifications/press-releases/sep-2024/updated-sebi-study-reveals-93-of-individual-traders-incurred-losses-in-equity-fando-between-fy22-and-fy24-aggregate-losses-exceed-1-8-lakh-crores-over-three-years_86906.html)) |
| Barber, Lee, Liu, Odean (J. Financial Markets, 2014) | Taiwan, 1992-2006, every day trader | **Fewer than 1%** earned reliably positive returns after fees, year after year. ([paper](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf)) |
| Chague, De-Losso, Giovannetti (2019) | Brazil mini-index futures, 2013-2015 | Of people who day traded for more than 300 days, **97% lost money**. Only 1.1% earned more than the minimum wage. ([SSRN](https://ssrn.com/abstract=3423101)) |

Your own repo agrees. Every NSE intraday study in `swing_screener/RESEARCH_LOG.md` (E013, E014, E026, E037, E039, E040, E041) finds **about zero edge before costs, and a loss after costs**. The gold intraday desk (`GOLD_INTRADAY_RESEARCH.md`) has one borderline pass (`orb_m5`) and a few near misses. The robust gold systems in the repo are **daily and 4-hour trend systems, not intraday ones**.

So the realistic goal is not "become top 1%". It is:

1. **Do not lose money while learning.** Paper trade until your numbers say otherwise.
2. **Find out, with evidence, whether *you* have an edge** in one narrow setup on one market.
3. If you do, size it so a bad month cannot hurt you. If you don't, you will know cheaply, and you can put the skill into swing trading, where the repo's evidence is stronger.

## 2. What separates the small group that does make money

The studies above, and practitioner books by people who train prop traders, point to the same few things. None of them is a secret indicator.

| Trait | What it looks like in practice | Where it is taught |
|---|---|---|
| **Costs understood** | They know their cost per trade in R (risk units). They never take a setup whose stop is so tight that costs eat half the reward. | Module 6, and the NSE execution module |
| **Specialisation** | One or two markets, one or two setups, one session window. They know their instrument's daily rhythm by heart. | Track modules 4 and 5 |
| **Risk first** | Fixed small risk per trade (0.25-1%), a daily loss limit, and a hard stop. They survive long enough for skill to matter. | Module 6 |
| **A written process** | Each setup has entry, stop, target, invalidation, no-trade rules and sizing *in writing* before the day starts. | Track module 4 |
| **Honest review** | Every trade is journalled. They measure expectancy after costs, rule adherence and drawdown, and they change one thing at a time. | Module 7 |
| **Patience and selectivity** | Most days they take 0-2 trades. Frequent trading is a known loser: SEBI found 80% of people with more than 500 trades a year lost money. | Modules 5 and 7 |

## 3. How the course is built

There are two tracks: **NSE** (Nifty/BankNifty index and F&O stocks) and **Gold** (XAUUSD). Both share a core.

| # | Module | File | Track |
|---|---|---|---|
| 0 | Start here (this page) | `00_start_here.md` | both |
| E | Evidence map: what is proven, what is folklore | `evidence_map.md` | both |
| 1 | Concepts: what moves price, who is on the other side | `core/01_concepts.md` | both |
| 2 | Chart reading: structure, levels, candles, sessions | `core/02_chart_reading.md` | both |
| 3 | Technicals: VWAP, profile, order flow, MAs, momentum, pivots, ICT, Wyckoff, Elliott | `core/03_technicals.md` | both |
| N0 | The NSE market: hours, F&O, OI, PCR, max pain, expiry | `nse/N0_nse_market.md` | NSE |
| N4 | NSE setups, with the repo's test results | `nse/N4_setups.md` | NSE |
| N5 | NSE execution: orders, options vs futures, costs | `nse/N5_execution.md` | NSE |
| G0 | The gold market: session clock, US data, dollar, real yields | `gold/G0_gold_market.md` | Gold |
| G4 | Gold setups, with the repo's test results | `gold/G4_setups.md` | Gold |
| G5 | Gold execution: spreads, news, MT5 | `gold/G5_execution.md` | Gold |
| 6 | Risk: sizing, expectancy, drawdown, daily limits | `core/06_risk.md` | both |
| 7 | Review: journal, metrics, psychology | `core/07_review.md` | both |
| 8 | The 6-12 month practice plan with milestones | `core/08_practice_plan.md` | both |
| P1 | Using this trading desk to find trades by hand | `part2/P1_desk_workflow.md` | both |
| P2 | Reading a chart like an experienced trader (quality, context, scorecard) | `part2/P2_reading_like_a_pro.md` | both |
| P3 | Chart pattern atlas | `part2/P3_pattern_atlas.md` | both |
| P4 | NSE swing playbook | `part2/P4_nse_swing_playbook.md` | NSE |
| P5 | NSE intraday stock selection | `part2/P5_nse_intraday_selection.md` | NSE |
| P6 | Gold swing and intraday | `part2/P6_gold_swing_and_intraday.md` | Gold |
| G | Glossary | `glossary.md` | both |

**Suggested order:** 0 → E → 1 → 2 → 3 → pick a track (N0/N4/N5 or G0/G4/G5) → 6 → 7 → 8 → Part 2 (P1 → P2 → P3, then P4/P5 for NSE or P6 for gold). Do the quiz and the drill at the end of each module before moving on.

## 4. Ground rules for every module

- **Facts and assumptions are kept apart.** A claim with published or repo evidence is marked **[evidence]**. A claim that traders repeat but nobody has shown to work after costs is marked **[folklore]**. Something that is true but only useful for managing risk is marked **[risk tool]**.
- **Every chart is a teaching example** drawn from real bars in the repo. None of it is a buy or sell call.
- **Paper first.** All drills use TradingView's replay mode, TradingView paper trading, or the app's paper books. No module asks you to place a real order.
- **Costs are always included.** A setup that only works at zero cost does not work.
