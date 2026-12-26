# Research behind the path

This file records what the learning path in [README.md](README.md) is built on. It condenses three research passes run on 15 December 2026: one on roles and skills, and two on learning resources. Each claim carries its source link.

Read it with three cautions. Several sources are recruiters, course vendors or product issuers, and they are used for direction only. Crypto results depend heavily on the sample period. Items that could not be checked against a primary page are listed in section 6.

**Contents:** [1 What the roles ask for](#1-what-the-target-roles-ask-for) · [2 What to hand to an agent](#2-what-to-learn-by-hand-and-what-to-hand-to-an-agent) · [3 Evidence the modules teach](#3-evidence-the-modules-teach) · [4 Resources by module](#4-vetted-resources-by-module) · [5 Lab data](#5-data-and-libraries-for-the-labs) · [6 Unverified](#6-still-unverified) · [7 Dropped](#7-what-the-research-ruled-out)

## 1. What the target roles ask for

```mermaid
flowchart LR
  A["On-chain analyst<br/>data fluency, writing"] --> B["Research analyst<br/>digital-asset desk or crypto fund<br/>THIS PATH"]
  B -. "needs linear algebra and optimization" .-> C["Multi-asset quant research<br/>stretch"]
  B -. "needs a quantitative graduate degree" .-> D["HFT quant research<br/>out of scope"]
```

| Seat | What postings ask for | Source |
| --- | --- | --- |
| Research analyst, digital-asset desk | On-chain and market fluency, clear writing, some SQL and Python, statistics as an advantage | [Fidelity Digital Assets posting](https://www.career.com/job/fidelity-investments-careers/research-analyst-fidelity-digital-assets/6bfb56d4-653a-4d34-bf2b-e43e1c958548) |
| Quantitative crypto analyst, asset manager | Five or more years in investment research, time series modelling, optimization, machine learning | [Fidelity posting](https://careers.theadclub.org/companies/fidelity/jobs/46367945-quantitative-crypto-analyst) |
| Quantitative research, multi-asset wealth manager | Statistics, linear algebra and optimization applied to portfolio construction, factor models and risk analytics | [Wealthsimple posting](https://careers.inovia.vc/companies/wealthsimple/jobs/79876716-senior-analyst-quantitative-research), [Wealthsimple investment research](https://jobs.lever.co/wealthsimple/8258dc6b-e2f4-4f2b-a57c-351424220d6b) |
| Quant researcher, market maker | Signals on horizons of milliseconds to seconds, advanced Python, advanced quantitative training | [Citadel Securities posting](https://www.citadelsecurities.com/careers/details/crypto-quant-researcher/) |

Recruiter guides repeat one theme: the trait that separates candidates is honesty about what a model or dataset can support, on top of working Python and SQL ([Radley James](https://radleyjames.com/news-and-insights/industry-knowledge/what-crypto-firms-look-for-in-a-quant-researcher), [Selby Jennings](https://www.selbyjennings.com/en-ca/industry-insights/career-advice/the-skills-employers-want-in-todays-quant-researchers)).

**What this decided.** The path targets research seats and stops at an intermediate level. Class B was built around markets, strategy, portfolio and risk which is what the allocator-facing seats ask for.

## 2. What to learn by hand and what to hand to an agent

| Finding | Detail | Source |
| --- | --- | --- |
| Relying on AI lowered understanding | In a randomized trial of 52 mostly junior developers, the AI group scored 50% on comprehension against 67% for hand-coders. The widest gap was on debugging. People who used AI to ask for explanations scored 65% or higher | [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills) |
| AI-built trading research skips the basics | Of 75 LLM trading papers with a trading test, 51% deducted no costs, 9% reported a result adjusted for multiple trials, and the median test window was 12 months | [Zhang, arXiv 2611.18934](https://arxiv.org/pdf/2611.18934) |
| Practitioners now rank working with AI first | In a survey of 185 people, 49.2% ranked getting real work out of AI tools as the top hiring skill, and writing and reading code came last at 7.7%. The sample is small and self-selected | [QuantInsti](https://blog.quantinsti.com/how-ai-impact-quant-jobs/) |
| The dissent | Only someone who can read code can filter and correct what an AI writes | [Hilpisch](https://certificate.tpq.io/why_coding.pdf) |

**What this decided.** An agent writes the code and the learner owns the judgement. Every lab starts with a written prediction and ships known-answer tests, and Python is taught at reading level.

## 3. Evidence the modules teach

### Signals and testing (A4, B4, B6)

- **Most predictors fail out of sample.** A study of 141 Bitcoin return predictors found 67 with in-sample value, 29 with significant out-of-sample gains and 4 that beat a random walk across horizons ([Sanhueza et al.](https://www.researchgate.net/publication/396908181_A_Comprehensive_Look_at_Bitcoin_Return_Predictability)).
- **Cycle-timing rules rest on few trades.** NUPL and MVRV z-score rules beat buy-and-hold from 2013 to 2025, on roughly three trades per rule ([Grobys et al.](https://osuva.uwasa.fi/server/api/core/bitstreams/6575b90c-6140-44e7-a798-011a1793d134/content)).
- **Price leads on-chain adoption metrics.** All twenty Granger tests from price to five adoption metrics reject, and cross-correlations peak with price leading by 13 to 61 days. The same paper shows the best in-sample fit among the worst long-horizon forecasters ([Baquero and Menezes, arXiv 2605.21316](https://arxiv.org/abs/2605.21316)).
- **The hurdle rises with the number of tries.** A new factor should clear a t-statistic of about 3 once the hundreds of factors already tested are counted ([Harvey, Liu and Zhu](https://academic.oup.com/rfs/article/29/1/5/1843824)). A dissenting view holds that most published findings are real ([Chen](https://arxiv.org/pdf/2206.15365)).
- **Bitcoin returns are far from normal.** Daily log returns from 2018 to 2025 show skew of -1.13, kurtosis of 18.7 and a daily standard deviation of 3.43% ([arXiv 2608.26174](https://arxiv.org/pdf/2608.26174)).

### Strategies (B5, B11)

- **Carry pays for crash risk.** Crypto futures carry averaged about 10% a year, far above other asset classes, and high carry predicts price crashes and sell liquidations ([BIS Working Paper 1087](https://www.bis.org/publications/working-paper-1087-crypto-carry.htm)). The headline maximum differs between versions of the paper, so quote the version you read.
- **The carry premium compressed after 2024**, according to a survey of crypto as an asset class ([Borri et al., arXiv 2510.14435](https://arxiv.org/abs/2510.14435)).
- **Trend has a century of evidence in traditional assets** ([AQR](https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing)). AQR sells trend funds, so check it against its own later data.
- **Crypto momentum dies under leverage.** Once intraday swings are modelled, many momentum portfolios are liquidated. Time-series momentum holds up and cross-sectional momentum mostly does not ([Han, Kang and Ryu](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4675565)).

### Allocation (B7, B9)

```
BTC weight in a 60/40     share of portfolio risk
1%                        ██ 2%
2%                        █████ 5%
4%                        ██████████████ 14%
```

- **Size by risk.** The figures above are BlackRock's, from weekly returns between May 2012 and July 2024. An average Magnificent Seven stock carries about 4% ([BlackRock](https://www.blackrock.com/institutions/en-us/insights/thought-leadership/portfolio-design/sizing-bitcoin-in-portfolios)). BlackRock sponsors a Bitcoin ETF.
- **The sceptic's number.** Over five years to February 2026, Bitcoin had a 0.53 correlation and a 2.09 beta to the S&P 500. Treasuries had the same correlation with a beta of 0.19 ([AQR, 8 April 2026](https://www.aqr.com/Insights/Perspectives/A-Positive-Stock-Bond-Correlation-Is-a-Terrible-Reason-to-Add-More-Equity-Risk-to-Your-Portfolio)).
- **The issuer's case.** Fidelity Digital Assets argues that a zero allocation needs a reason. Its optimizer result depends on an assumed 25% Bitcoin return, which makes it a good lesson in input sensitivity ([Fidelity Digital Assets](https://www.fidelitydigitalassets.com/research-and-insights/getting-zero-evaluating-bitcoin-2026)).
- **The dissent.** Two ECB officials argue Bitcoin's fair value is zero ([ECB blog](https://www.ecb.europa.eu/press/blog/date/2024/html/ecb.blog20240222~0929f86e23.en.html)).
- **Correlation is a regime, not a constant.** The daily Bitcoin and S&P 500 correlation was 0.01 in 2017 to 2019 and 0.36 in 2020 to 2021 ([IMF blog](https://blogs.imf.org/2022/01/11/crypto-prices-move-more-in-sync-with-stocks-posing-new-risks/)).

### Risk episodes (B10)

| Episode | What failed | Source |
| --- | --- | --- |
| March 2020 | Order books and liquidation engines | [Multicoin Capital](https://multicoin.capital/2020/03/17/march-12-the-day-crypto-market-structure-broke/), a fund's own analysis |
| May 2021 | A venue: Binance stopped trade reporting for 40 minutes and its futures price gap ran seven times its normal size | [Baumgartner and Güttler](https://www.econstor.eu/bitstream/10419/266345/1/1822049504.pdf) |
| November 2022 | A counterparty: missing governance, accounting and custody controls at FTX | [First Interim Report of John J. Ray III](https://restructuring.ra.kroll.com/FTX/Home-DownloadPDF?id1=MTQ5MDc2OQ%3D%3D&id2=0) |
| Archegos, 2021 | Limits that measured the risk correctly and were breached almost every week | [Paul, Weiss review](https://www.paulweiss.com/insights/client-news/credit-suisse-publishes-independent-review-of-archegos-losses), [PRA final notice](https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/regulatory-action/final-notice-from-pra-to-credit-suisse.pdf) |
| October 10, 2025 | Auto-deleveraging closed about $2.1 billion of positions in 12 minutes on one venue | [Chitra, arXiv 2512.01112](https://arxiv.org/abs/2512.01112), whose author invests in the venue, and an independent rebuild in [arXiv 2603.15963](https://arxiv.org/pdf/2603.15963) |

**What this decided.** B10 includes a stress scenario with no price move at all: a venue freezes and the collateral held there is lost.

## 4. Vetted resources by module

Core picks only, with the part to use. "Checked" means the page was opened or confirmed in the second pass. "First pass" means it was chosen earlier and not re-opened.

### Class A · Statistics and time series

| Module | Use this | Status |
| --- | --- | --- |
| A1 to A4 | [Seeing Theory](https://seeing-theory.brown.edu/), chapters 1 to 4. [StatQuest](https://www.youtube.com/c/joshstarmer) for p-values and multiple testing | First pass |
| A5 Regression | StatQuest regression series. [Forecasting: Principles and Practice, the Pythonic Way](https://otexts.com/fpppy/), regression chapter | First pass |
| A6, A7 | Forecasting: Principles and Practice, the Pythonic Way, chapters 2, 5, 9 and 13. Baquero and Menezes for a real out-of-sample failure | Book first pass, paper checked |
| A8 Volatility modelling | The same book's advanced chapters. Sinclair, *Volatility Trading*, early chapters | First pass |
| A9 Regimes and structural breaks | [statsmodels Markov-switching notebook](https://www.statsmodels.org/stable/examples/notebooks/generated/markov_regression.html). [ruptures docs](https://centre-borelli.github.io/ruptures-docs/). [Two Sigma on regime modelling](https://www.twosigma.com/wp-content/uploads/2021/10/Machine-Learning-Approach-to-Regime-Modeling_.pdf) | First pass |
| A10 Correlation and diversification | Not researched yet | Open |
| A11 Lead-lag and cointegration | [statsmodels docs](https://www.statsmodels.org/stable/vector_ar.html) for Granger, cointegration and VAR. [Hudson and Thames cointegration introduction](https://hudsonthames.org/an-introduction-to-cointegration/) with the ArbitrageLab half-life page. Baquero and Menezes, section 7.2 | Checked |
| A12 Monte Carlo and volatility drag | Hilpisch, *Python for Finance*, Monte Carlo chapters. The code is old, so let an agent modernize it | First pass |

### Class B · Markets, strategy, portfolio and risk

| Module | Use this | Status |
| --- | --- | --- |
| B1 Asset classes and return drivers | [Damodaran's historical returns](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html) for the lab table. Ilmanen, *Investing Amid Low Expected Returns* (2022), chapter 4. Borri et al. for the Bitcoin row | Checked, except Damodaran |
| B2 Risk and performance metrics | Hilpisch, *Python for Finance*, risk chapters | First pass |
| B3, B4 Workflow and backtesting | Zhang's audit as the checklist. Bailey and López de Prado on the [Deflated Sharpe Ratio](https://www.researchgate.net/publication/286121118_The_Deflated_Sharpe_RatioCorrecting_for_Selection_Bias_BacktestOverfitting_and_Non-Normality) | First pass |
| B5 Strategy families | Carver, *Systematic Trading* (2015), chapters 1 to 4, the volatility-targeting chapter and the trading-rules appendix. BIS Working Paper 1087. AQR's century of trend | Carver and BIS checked |
| B6 On-chain signals | Sanhueza et al., Grobys et al., Baquero and Menezes | Checked in part |
| B7 Macro and cross-asset | AQR's beta table. The IMF blog. EDHEC's Coursera course on advanced portfolio construction with Python, factor module | AQR checked |
| B8 Sizing and portfolio construction | Carver's volatility-targeting chapter. Sinclair, *Volatility Trading*, sizing chapter | First pass |
| B9 Asset allocation and Bitcoin's role | BlackRock, Fidelity Digital Assets and AQR, read against each other. The ECB blog as the dissent | Checked |
| B10 Risk management in practice | Aaron Brown, *Financial Risk Management For Dummies*, chapters 10 to 12 and the stress-testing chapter. The Archegos review. The FTX, Binance and October 2025 case files | Checked |
| B11 Derivatives and market structure | BIS Working Paper 1087. Natenberg, *Option Volatility and Pricing*, volatility chapters only | First pass |

### Class C · AI engineering

| Module | Use this | Status |
| --- | --- | --- |
| C2 Directing coding agents | [Hugging Face Context Course](https://huggingface.co/context-course) | First pass |
| C4, C5, C8, C12 | Chip Huyen, *AI Engineering*: chapters 1, 2 and 5 for C4, chapters 3 and 4 for C5, chapter 6 for C8, chapters 9 and 10 for C12 | First pass |
| C6 Tool use and MCP | Hugging Face MCP Course. DeepLearning.AI short course on MCP | First pass |
| C9 Agents and workflows | Hugging Face Agents Course | First pass |
| C11 Machine learning literacy | *The StatQuest Illustrated Guide to Machine Learning* | First pass |
| C1, C3, C7, C10 | Not researched yet | Open |

Job-posting scans agree on the order of priority for AI engineering: model APIs, evals and agents first, then retrieval ([Dexity](https://dexity.com/intel/ai-agent-engineer-2026), a vendor scan of 390 postings).

## 5. Data and libraries for the labs

| Source | Used for | Cost and limits |
| --- | --- | --- |
| Damodaran historical returns | B1 asset class table | Free. Annual and US only, from 1928 |
| [AQR Data Library](https://www.aqr.com/Insights/Datasets/Century-of-Factor-Premia-Monthly) | B1 commodity and currency rows, B5 trend benchmark | Free download. Terms not read |
| Kenneth French Data Library | B7 equity factors | Free |
| FRED | Treasury yields and the dollar index for B7 and B9 | Free |
| [Coin Metrics community data](https://github.com/coinmetrics/data) | Bitcoin price and on-chain metrics for A11 and B6 | Free for non-commercial use, rate limited |
| [Farside Investors](https://farside.co.uk/btc/) | Spot ETF flows for B9 | Free web tables. Cross-check before publishing |
| statsmodels, ruptures | A7, A9, A11 | Free |
| vectorbt | Optional parameter sweeps in B5 | Free under Apache 2.0 with a Commons Clause. Start with plain pandas |

## 6. Still unverified

- Prices for the Ilmanen, Brown and Chan books.
- Current chapter numbers in Carver and in the forecasting textbook.
- MakerDAO's own March 2020 post-mortem. The page would not open and secondary figures disagree, so it is left out.
- Whether the EDHEC Coursera courses can still be audited free.
- Licence and maintenance status of ArbitrageLab and vectorbt.
- Resources for A10, C1, C3, C7 and C10, which no pass has covered.

## 7. What the research ruled out

| Dropped | Why |
| --- | --- |
| Stochastic calculus, Itô derivations, option pricing models | Needed for pricing and high-frequency seats, not for research seats |
| C++, Rust, algorithm drills, probability puzzle practice | Screened for by market makers, which are out of scope |
| Paid credentials such as the CQF | High cost, and they teach pricing mathematics the target seats do not ask for |
| The CFA Research Foundation "Cryptoassets" brief as a core reading | Written by an ETF issuer's CIO, with data ending in 2020. Replaced by Borri et al. |
| A reported June 2026 BlackRock adviser note | It repeats the December 2024 paper. Cite the BlackRock page |
| hmmlearn | Its maintainers describe it as in limited maintenance. statsmodels covers regime models |
