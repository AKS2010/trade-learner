# Intraday trading course: NSE and Gold

A self-study course from absolute basics to a professional-grade *process* in intraday trading, with two tracks: **NSE** (Nifty / BankNifty and F&O stocks) and **Gold** (XAUUSD). Built for this desk: it cites the repo's own research (`swing_screener/RESEARCH_LOG.md`, `swing_screener/GOLD_INTRADAY_RESEARCH.md`) wherever a method has been tested, and uses the app's paper books and decision journal for practice.

**Read it online:** https://aks2010.github.io/trade-learner/

**Note on references:** file names such as `swing_screener/RESEARCH_LOG.md` or `GOLD_INTRADAY_RESEARCH.md` and experiment ids (E041, H077, ...) point to the private trading-desk repository this course was written for. They are not included here.

**Teaching only.** No live buy/sell calls. All charts are from past bars in the repo's data. All practice is on paper or on the MT5 demo.

## Read in this order

1. [Start here: what this course can and cannot do](00_start_here.md)
2. [Evidence map: proven vs folklore](evidence_map.md)
3. Core modules
   - [Module 1: Concepts](core/01_concepts.md)
   - [Module 2: Chart reading](core/02_chart_reading.md)
   - [Module 3: Technicals](core/03_technicals.md)
4. Pick a track
   - **NSE:** [N0 Market](nse/N0_nse_market.md) → [N4 Setups](nse/N4_setups.md) → [N5 Execution](nse/N5_execution.md)
   - **Gold:** [G0 Market](gold/G0_gold_market.md) → [G4 Setups](gold/G4_setups.md) → [G5 Execution](gold/G5_execution.md)
5. Core modules (both tracks)
   - [Module 6: Risk](core/06_risk.md)
   - [Module 7: Review and psychology](core/07_review.md)
   - [Module 8: The 6-12 month practice plan](core/08_practice_plan.md)
6. **Part 2: Finding trades by hand (swing and intraday, NSE and gold)**
   - [P1: Using this trading desk to find trades](part2/P1_desk_workflow.md)
   - [P2: Reading a chart like an experienced trader](part2/P2_reading_like_a_pro.md)
   - [P3: Chart pattern atlas](part2/P3_pattern_atlas.md)
   - [P4: NSE swing playbook](part2/P4_nse_swing_playbook.md)
   - [P5: NSE intraday stock selection](part2/P5_nse_intraday_selection.md)
   - [P6: Gold swing and intraday](part2/P6_gold_swing_and_intraday.md)
7. [Glossary](glossary.md)

## Every module has

- A plain-language explanation
- Annotated chart examples (real NSE and gold dates, in `charts/`) or ASCII diagrams
- Common mistakes
- A self-check quiz with answers
- A practice drill for TradingView replay, the app's paper books, or the MT5 demo

Every setup is written with: market, timeframe, session window, entry, stop, target, invalidation, no-trade conditions, sizing, repo test status, and a "how to practise on paper" step.

## The short version of what the evidence says

- Most retail day traders lose (SEBI: >70% in NSE cash intraday, 93% in F&O; fewer than 1% are reliably profitable in Taiwan's full-population study).
- In this repo, **no NSE intraday setup has survived out-of-sample testing after costs**; the main reason is cost per R at tight stops (about −0.45R per trade for the course engine).
- **Gold intraday:** one borderline pass (London/NY ORB on M5, 73 trades) and a few near misses. The robust gold edges are **D1/H4 trend systems**.
- What separates the profitable few: costs understood, one specialised setup, small fixed risk, a written process, honest review.

## Files

```
learning/
  README.md              this index
  00_start_here.md       honesty, what separates profitable traders
  evidence_map.md        grades for every method, with sources
  glossary.md
  core/                  modules 1, 2, 3, 6, 7, 8 (shared)
  nse/                   N0 market, N4 setups, N5 execution
  gold/                  G0 market, G4 setups, G5 execution
  part2/                 P1-P6: finding trades by hand with the desk (swing + intraday)
  charts/                SVG charts drawn from the repo's bars
  site/                  the HTML course site (built from these files)
```

The HTML version (`site/index.html`) is generated from these Markdown files by `site/build_site.py`; edit the Markdown, then rebuild.
