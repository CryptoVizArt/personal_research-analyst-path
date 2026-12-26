# From on-chain analyst to Bitcoin and digital asset research analyst

A self-paced path to an **intermediate quantitative skillset**: 36 modules and 4 capstones in three classes that you take side by side, about 619 hours in all.

The plan is fixed. Lessons, labs and artifacts are added module by module. The first 10 lessons are built, and [the tracker](learners/maz/tracker.md) lists what exists.

**New here?** Read the first lesson on GitHub from [the lesson list](classes/README.md), or go to [Start from zero](#9-start-from-zero-fetch-or-rebuild) to make your own copy. To study with an AI assistant, see [section 10](#10-load-it-into-an-ai-conversation).

| File | What it is |
| --- | --- |
| `README.md` | The master plan and the design of this repo. You are reading it |
| [`RESEARCH.md`](RESEARCH.md) | The research the path is built on, with sources |
| [`map.html`](map.html) | The interactive map of the three tracks. Download it and open it in a browser |
| [`classes/`](classes/) | The lessons, one folder per module. [`classes/README.md`](classes/README.md) lists them in reading order, and each one can be read on GitHub |
| [`index.html`](index.html) | The same list as a page for your browser, once the repo is on your machine |
| [`CLAUDE.md`](CLAUDE.md) | The guide an AI assistant reads when you load this repo into a conversation |
| [`tracker.py`](tracker.py) | Writes your tracker file: what is built, what you have read, what you have learned |
| [`templates/`](templates/) | The blank HTML lesson page and a sample lesson with three cards, one per class |

**Contents:** [The path in one picture](#1-the-path-in-one-picture) · [How far it goes](#2-how-far-it-goes) · [How a module works](#3-how-a-module-works) · [Pace](#4-pace) · [Modules](#5-modules) · [Where the classes cross](#6-where-the-classes-cross) · [Capstones](#7-capstones) · [Repo design](#8-repo-design) · [Start from zero](#9-start-from-zero-fetch-or-rebuild) · [Load it into an AI conversation](#10-load-it-into-an-ai-conversation)

## 1. The path in one picture

```mermaid
flowchart TB
  S1["Stage 1 · Foundations<br/>A1 to A4 · B1 to B3 · C1 to C4<br/>126 h of modules"]
  K1(["Capstone 1 · Hardened market note<br/>15 h"])
  S2["Stage 2 · Evidence<br/>A5 to A7 · B4 to B6 · C5<br/>127 h of modules"]
  K2(["Capstone 2 · Pre-registered signal test: on-chain against trend<br/>30 h"])
  S3["Stage 3 · Portfolios<br/>A8 to A10 · B7 to B10 · C6 to C7<br/>137 h of modules"]
  K3(["Capstone 3 · Bitcoin's place in a portfolio<br/>25 h"])
  S4["Stage 4 · Breadth<br/>A11 to A12 · B11 to B12 · C8 to C12<br/>129 h of modules"]
  K4(["Capstone 4 · Research agent with evals<br/>30 h"])
  S1 --> K1 --> S2 --> K2 --> S3 --> K3 --> S4 --> K4
```

```mermaid
pie showData title Hours by part
  "Class A · Statistics and time series" : 160
  "Class B · Markets, strategy, portfolio and risk" : 181
  "Class C · AI engineering" : 178
  "Capstones" : 100
```

| Class | What it gives you | Modules | Hours |
| --- | --- | --- | --- |
| **A · Statistics and time series** | Telling signal from noise, then series that move through time. About half of this class is financial time series. It stops at Monte Carlo simulation. | 12 | 160 |
| **B · Markets, strategy, portfolio and risk** | How assets earn returns, how an edge is found and tested, how much to hold, and how to survive being wrong. Bitcoin is the worked example in most labs. | 12 | 181 |
| **C · AI engineering** | Directing, reading, verifying and shipping systems that an AI agent builds. Reading code, not writing it from a blank page. | 12 | 178 |
| **Capstones** | One published piece per stage that needs all three classes | 4 | 100 |

## 2. How far it goes

The target is a research seat at a digital-asset research group or a crypto fund. Quant researcher, high-frequency trading and option pricing roles are out of scope, and so is the mathematics they need.

| Level | Topics |
| --- | --- |
| **Working level.** You do these yourself | Inference and multiple testing, regression, time series on real data, risk numbers with intervals, honest backtests with costs, position sizing |
| **Reading level.** You can question these | The insides of ARIMA and GARCH, cointegration tests, mean-variance optimization, factor regression, machine learning |
| **Parked.** Added only if a role asks | Stochastic calculus, option pricing models, purged cross-validation, optimizer mathematics, C++ and low-latency work |

## 3. How a module works

```mermaid
flowchart LR
  A["Cards<br/>about 10 min each<br/>phone"] --> B["Lab<br/>you predict<br/>an agent codes<br/>you verify"]
  B --> C["Artifact<br/>interactive page<br/>you keep"]
  C --> D["Two checks"]
  D --> E["You mark it<br/>confirmed"]
```

Five rules hold everywhere:

1. **Predict first.** Every lab starts with your written prediction. An AI agent writes the code. You reconcile the two and read every line behind a number you would publish.
2. **Any class, any week.** Stages are a default order. Only the crossings in section 6 restrict it.
3. **Switch cleanly.** Switch at the end of a module when you can. If you stop mid-module, leave a three-line re-entry note: where you stopped, the prediction still open, the next step.
4. **You confirm.** A module counts as learned only when you say so, after two checks.
5. **Publish once per stage.** Each capstone is a piece you can show.

## 4. Pace

The month in which each stage finishes, counted from the start, at three average paces.

| Stage | Hours | At 3 h a week | At 6 h | At 10 h |
| --- | --- | --- | --- | --- |
| 1 Foundations | 141 | 11 | 5 | 3 |
| 2 Evidence | 157 | 23 | 11 | 7 |
| 3 Portfolios | 162 | 35 | 18 | 11 |
| 4 Breadth | 159 | 48 | 24 | 14 |

Example: at 6 hours a week you finish Stage 2 and its capstone in month 11. A steady 3 hours a week takes four years, so low weeks need high weeks to balance them.

## 5. Modules

### Stage 1 · Foundations

| Module | Strand | Hours | Needs first |
| --- | --- | --- | --- |
| **A1** Returns and fat tails | Foundations | 6 | none |
| **A2** Probability by simulation | Foundations | 8 | none |
| **A3** Distributions and the CLT | Foundations | 6 | none |
| **A4** Tests and multiple testing | Foundations | 20 | A1, A2, A3 |
| **B1** Asset classes and return drivers | Markets | 12 | none |
| **B2** Risk and performance metrics | Risk management | 20 | A4 |
| **B3** Research workflow | Strategy | 8 | none |
| **C1** Reading Python | Reading and directing | 15 | none |
| **C2** Directing coding agents | Reading and directing | 15 | C1 |
| **C3** Data plumbing | Data and models | 8 | C2 |
| **C4** LLMs and structured outputs | Data and models | 8 | C2 |
| **CP1** Hardened market note | Capstone | 15 | A1, A2, A3, A4, B2, C1, C2, C3, C4 |

### Stage 2 · Evidence

| Module | Strand | Hours | Needs first |
| --- | --- | --- | --- |
| **A5** Regression | Foundations | 20 | A4 |
| **A6** Random walks and stationarity | Time series | 20 | A5 |
| **A7** Autocorrelation and forecasting | Time series | 15 | A6 |
| **B4** Backtesting done properly | Strategy | 25 | A4, B3 |
| **B5** Strategy families | Strategy | 15 | B4, A7 |
| **B6** On-chain signals | Strategy | 12 | A5, A6, B4 |
| **C5** Evals and testing | Trust | 20 | C2, C4 |
| **CP2** Pre-registered signal test: on-chain against trend | Capstone | 30 | A4, A5, A6, A7, B3, B4, B5, B6, C2, C5 |

### Stage 3 · Portfolios

| Module | Strand | Hours | Needs first |
| --- | --- | --- | --- |
| **A8** Volatility modelling | Time series | 20 | A7 |
| **A9** Regimes and structural breaks | Time series | 12 | A8 |
| **A10** Correlation and diversification | Portfolio statistics | 8 | A4 |
| **B7** Macro and cross-asset | Markets | 15 | A5, A6 |
| **B8** Sizing and portfolio construction | Portfolio | 20 | B2, A10 |
| **B9** Asset allocation and Bitcoin's role | Portfolio | 15 | B1, B2 |
| **B10** Risk management in practice | Risk management | 15 | B2, A8 |
| **C6** Tool use and MCP | Tools and agents | 12 | C4 |
| **C7** Shipping to production | Production | 20 | C3 |
| **CP3** Bitcoin's place in a portfolio | Capstone | 25 | A8, A9, A10, B2, B7, B8, B9, B10, C7 |

### Stage 4 · Breadth

| Module | Strand | Hours | Needs first |
| --- | --- | --- | --- |
| **A11** Lead-lag and cointegration | Time series | 15 | A6, A7 |
| **A12** Monte Carlo and volatility drag | Portfolio statistics | 10 | A6 |
| **B11** Derivatives and market structure | Markets | 12 | B4, A8 |
| **B12** Hiring readiness | Career | 12 | CP2 |
| **C8** Retrieval | Data and models | 15 | C4 |
| **C9** Agents and workflows | Tools and agents | 25 | C5, C6 |
| **C10** Security and guardrails | Trust | 10 | C9 |
| **C11** Machine learning literacy | Data and models | 15 | A5, B4 |
| **C12** Cost and monitoring | Production | 15 | C7 |
| **CP4** Research agent with evals | Capstone | 30 | B4, C4, C5, C6, C9, C10 |

### What each module holds

Open a class to see what you own after each module, its lab, its artifact and the folder it will live in.

<details>
<summary><b>Class A · Statistics and time series</b> (160 h)</summary>

**A1 Returns and fat tails** · 6 h · `classes/A-statistics-and-time-series/A01-returns-and-fat-tails/`

- **You own:** Log versus simple returns, and why the average BTC day misleads.
- **Lab:** Plot BTC daily returns against a normal curve and count the days beyond 4 standard deviations.
- **Artifact:** Fat-tail explorer: a histogram you can stretch from daily to monthly returns.

**A2 Probability by simulation** · 8 h · `classes/A-statistics-and-time-series/A02-probability-by-simulation/`

- **You own:** Conditional probability and base rates.
- **Lab:** Simulate a leveraged long and estimate liquidation odds at 2x, 5x and 10x.
- **Artifact:** Liquidation odds simulator.

**A3 Distributions and the CLT** · 6 h · `classes/A-statistics-and-time-series/A03-distributions-and-the-clt/`

- **You own:** Why monthly returns look normal and daily returns do not.
- **Lab:** Fit a normal and a Student-t to daily returns, then compare predicted with actual 10% down days.
- **Artifact:** Central limit playground: watch averages of fat-tailed draws settle.

**A4 Tests and multiple testing** · 20 h · `classes/A-statistics-and-time-series/A04-tests-and-multiple-testing/`

- **You own:** What a p-value is, and why 100 random signals produce about 5 that look significant.
- **Lab:** Backtest 200 random signals, crown the best one, then show it is noise.
- **Artifact:** False discovery machine: choose how many signals to try and see the best fake Sharpe.

**A5 Regression** · 20 h · `classes/A-statistics-and-time-series/A05-regression/`

- **You own:** How overlapping returns inflate significance, and what overfitting looks like.
- **Lab:** Regress forward BTC returns on MVRV z-score at 1, 7 and 30 days, with and without overlap correction.
- **Artifact:** Overlap inflation demo.

**A6 Random walks and stationarity** · 20 h · `classes/A-statistics-and-time-series/A06-random-walks-and-stationarity/`

- **You own:** The random walk as the baseline model, square-root-of-time scaling, and spurious regression between trending series.
- **Lab:** Regress independent random walks on each other 1,000 times, then repeat with realized cap and price.
- **Artifact:** Spurious correlation generator.

**A7 Autocorrelation and forecasting** · 15 h · `classes/A-statistics-and-time-series/A07-autocorrelation-and-forecasting/`

- **You own:** What autocorrelation shows, ARIMA at reading level, and the rule that a forecast must beat a naive baseline out of sample.
- **Lab:** Forecast a BTC series with a naive rule and a fitted ARIMA, scored walk-forward.
- **Artifact:** Forecast scoreboard.

**A8 Volatility modelling** · 20 h · `classes/A-statistics-and-time-series/A08-volatility-modelling/`

- **You own:** Volatility clusters while returns do not. EWMA, realized volatility, and GARCH known by what it does.
- **Lab:** Score EWMA and GARCH one-day forecasts against realized volatility.
- **Artifact:** Volatility forecast scorecard.

**A9 Regimes and structural breaks** · 12 h · `classes/A-statistics-and-time-series/A09-regimes-and-structural-breaks/`

- **You own:** Regime models and change points. Regimes are labelled with hindsight, so real-time calls are weaker than the chart suggests.
- **Lab:** Fit a two-state regime model on returns and funding, then compare its real-time calls with its hindsight labels.
- **Artifact:** Regime timeline.

**A10 Correlation and diversification** · 8 h · `classes/A-statistics-and-time-series/A10-correlation-and-diversification/`

- **You own:** What correlation and covariance say about a portfolio, and why optimized weights are fragile.
- **Lab:** Rebuild a three-asset portfolio on resampled history and watch the best weights swing.
- **Artifact:** Diversification explorer.

**A11 Lead-lag and cointegration** · 15 h · `classes/A-statistics-and-time-series/A11-lead-lag-and-cointegration/`

- **You own:** Cross-correlation, Granger causality and what it does not prove, and cointegrated pairs and spreads.
- **Lab:** Test whether price leads on-chain activity or the reverse, then test a spot and futures pair for cointegration.
- **Artifact:** Lead-lag explorer.

**A12 Monte Carlo and volatility drag** · 10 h · `classes/A-statistics-and-time-series/A12-monte-carlo-and-volatility-drag/`

- **You own:** Simulating price paths, and why the median path lags the mean. This is where the class stops.
- **Lab:** Simulate 10,000 price paths at BTC-like volatility and compare the mean path with the median.
- **Artifact:** Volatility drag simulator with a leverage dial.

</details>

<details>
<summary><b>Class B · Markets, strategy, portfolio and risk</b> (181 h)</summary>

**B1 Asset classes and return drivers** · 12 h · `classes/B-markets-strategy-portfolio-risk/B01-asset-classes-and-return-drivers/`

- **You own:** What equities, bonds, commodities, currencies and digital assets each pay for. Rates and risk premia.
- **Lab:** Build one return-and-risk table across asset classes, with BTC as one row among them.
- **Artifact:** Asset class scoreboard.

**B2 Risk and performance metrics** · 20 h · `classes/B-markets-strategy-portfolio-risk/B02-risk-and-performance-metrics/`

- **You own:** Why Sharpe flatters fat-tailed returns, how to read a drawdown, and why CVaR beats VaR.
- **Lab:** Risk card for BTC, equities, bonds and a 60/40 portfolio, with bootstrapped intervals.
- **Artifact:** Risk card dashboard.

**B3 Research workflow** · 8 h · `classes/B-markets-strategy-portfolio-risk/B03-research-workflow/`

- **You own:** The hypothesis and the number of variants are written down before any test runs.
- **Lab:** Pre-register one research idea from your current work.
- **Artifact:** Research log template.

**B4 Backtesting done properly** · 25 h · `classes/B-markets-strategy-portfolio-risk/B04-backtesting-done-properly/`

- **You own:** Lookahead, point-in-time data, costs, out-of-sample testing, and discounting a result for the number of tries.
- **Lab:** Bug zoo: shift a signal one day forward and watch Sharpe jump, then add costs and watch it shrink.
- **Artifact:** Backtest bug zoo you can switch on bug by bug.

**B5 Strategy families** · 15 h · `classes/B-markets-strategy-portfolio-risk/B05-strategy-families/`

- **You own:** Trend, carry, value and mean reversion: what each one is paid for and when it fails.
- **Lab:** Run a trend rule and a carry rule on BTC and on one traditional asset, with costs.
- **Artifact:** Strategy family cards.

**B6 On-chain signals** · 12 h · `classes/B-markets-strategy-portfolio-risk/B06-on-chain-signals/`

- **You own:** On-chain valuation metrics as a slow value-style signal. Levels versus changes, revised series, and what the evidence says.
- **Lab:** Build MVRV, SOPR and exchange-flow signals three ways each and log every variant.
- **Artifact:** Signal evidence table.

**B7 Macro and cross-asset** · 15 h · `classes/B-markets-strategy-portfolio-risk/B07-macro-and-cross-asset/`

- **You own:** Rates, the dollar and liquidity. Beta and correlation regimes. Factor regression at reading level.
- **Lab:** Rolling BTC beta to the Nasdaq-100 and the dollar index, split by rate regime.
- **Artifact:** Rolling beta dashboard.

**B8 Sizing and portfolio construction** · 20 h · `classes/B-markets-strategy-portfolio-risk/B08-sizing-and-portfolio-construction/`

- **You own:** Volatility targeting, fractional Kelly and risk budgeting. Mean-variance as an idea, and why it is unstable.
- **Lab:** Compare buy-and-hold with a volatility-targeted sleeve, then build a risk-budgeted mix of stocks, bonds and BTC.
- **Artifact:** Sizing explorer.

**B9 Asset allocation and Bitcoin's role** · 15 h · `classes/B-markets-strategy-portfolio-risk/B09-asset-allocation-and-bitcoins-role/`

- **You own:** Strategic versus tactical allocation, rebalancing, and how an allocator sizes a BTC or ETF sleeve.
- **Lab:** Add a 1% to 5% BTC sleeve to a 60/40 portfolio with rebalancing rules.
- **Artifact:** Allocation rationale memo.

**B10 Risk management in practice** · 15 h · `classes/B-markets-strategy-portfolio-risk/B10-risk-management-in-practice/`

- **You own:** Drawdown limits, stress tests and scenarios, leverage and liquidation, liquidity and counterparty risk.
- **Lab:** Stress a portfolio through March 2020, May 2021 and November 2022, then set limits that would have held.
- **Artifact:** Stress test dashboard.

**B11 Derivatives and market structure** · 12 h · `classes/B-markets-strategy-portfolio-risk/B11-derivatives-and-market-structure/`

- **You own:** Futures basis and carry as paid risk. Implied versus realized volatility and skew as information. ETF flows. No pricing models.
- **Lab:** Backtest cash-and-carry with crash episodes, then chart implied against realized volatility.
- **Artifact:** Derivatives reading guide.

**B12 Hiring readiness** · 12 h · `classes/B-markets-strategy-portfolio-risk/B12-hiring-readiness/`

- **You own:** Presenting a study in five minutes and defending its validation.
- **Lab:** Two timed take-home cases.
- **Artifact:** Recorded five-minute presentation.

</details>

<details>
<summary><b>Class C · AI engineering</b> (178 h)</summary>

**C1 Reading Python** · 15 h · `classes/C-ai-engineering/C01-reading-python/`

- **You own:** Trace a function and predict its output. Spot date, index and shift errors. Reading, with a few hand-written drills.
- **Lab:** Annotate an agent-written script line by line and find three planted bugs.
- **Artifact:** Code-reading field guide.

**C2 Directing coding agents** · 15 h · `classes/C-ai-engineering/C02-directing-coding-agents/`

- **You own:** Spec-first prompts, small diffs, and a known-answer test for every numeric function.
- **Lab:** Have an agent write a returns-and-drawdown module after you write the expected numbers.
- **Artifact:** Agent spec template.

**C3 Data plumbing** · 8 h · `classes/C-ai-engineering/C03-data-plumbing/`

- **You own:** Repeatable pulls, and validation for missing days, duplicates and restated values. Reading SQL.
- **Lab:** Scheduled pull of on-chain, funding and volatility data into DuckDB with validation checks.
- **Artifact:** Data health page.

**C4 LLMs and structured outputs** · 8 h · `classes/C-ai-engineering/C04-llms-and-structured-outputs/`

- **You own:** Model outputs are probabilistic, so they need schemas and checks.
- **Lab:** Turn a metrics table into a validated market-note object.
- **Artifact:** Market-note schema.

**C5 Evals and testing** · 20 h · `classes/C-ai-engineering/C05-evals-and-testing/`

- **You own:** Golden datasets, judge-model biases and regression evals.
- **Lab:** Write 40 eval cases: numbers must match the database and claims must cite a tool output.
- **Artifact:** Eval scoreboard.

**C6 Tool use and MCP** · 12 h · `classes/C-ai-engineering/C06-tool-use-and-mcp/`

- **You own:** Which tools are read-only, and why.
- **Lab:** Build an MCP server that exposes your tested statistics functions as read-only tools.
- **Artifact:** Statistics MCP server.

**C7 Shipping to production** · 20 h · `classes/C-ai-engineering/C07-shipping-to-production/`

- **You own:** What containers, schedulers and CI each do. Secrets stay out of code and tests run before deploy.
- **Lab:** Put a capstone page on a schedule with CI.
- **Artifact:** Deployment runbook.

**C8 Retrieval** · 15 h · `classes/C-ai-engineering/C08-retrieval/`

- **You own:** Measure retrieval quality before trusting answers.
- **Lab:** Build a searchable index over your published notes with a 30-question test set.
- **Artifact:** Retrieval test set.

**C9 Agents and workflows** · 25 h · `classes/C-ai-engineering/C09-agents-and-workflows/`

- **You own:** When a fixed pipeline beats an agent, and how to bound loops and budgets.
- **Lab:** First version of the Capstone 4 research agent.
- **Artifact:** Agent loop diagram.

**C10 Security and guardrails** · 10 h · `classes/C-ai-engineering/C10-security-and-guardrails/`

- **You own:** Prompt injection and least-privilege tools.
- **Lab:** Hide an instruction in a document the agent reads and see whether it obeys.
- **Artifact:** Red-team report.

**C11 Machine learning literacy** · 15 h · `classes/C-ai-engineering/C11-machine-learning-literacy/`

- **You own:** Train, validation and test splits, and why a flexible model finds patterns in noise. Enough to question a machine-learning claim.
- **Lab:** Have an agent fit a gradient-boosted model to forward returns and compare it with a plain regression, in and out of sample.
- **Artifact:** Model comparison card.

**C12 Cost and monitoring** · 15 h · `classes/C-ai-engineering/C12-cost-and-monitoring/`

- **You own:** Token budgets, data-freshness checks and drift alerts.
- **Lab:** Add monitoring to the Capstone 4 agent.
- **Artifact:** Monitoring dashboard.

</details>

## 6. Where the classes cross

Only these links restrict order across classes. Everything else can be taken in any week.

```mermaid
flowchart LR
  subgraph CA["Class A · Statistics and time series"]
    A4["A4 Tests and<br/>multiple testing"]
    A5["A5 Regression"]
    A6["A6 Random walks<br/>and stationarity"]
    A7["A7 Autocorrelation<br/>and forecasting"]
    A8["A8 Volatility<br/>modelling"]
    A10["A10 Correlation and<br/>diversification"]
  end
  subgraph CB["Class B · Markets, strategy, portfolio and risk"]
    B2["B2 Risk metrics"]
    B4["B4 Backtesting"]
    B5["B5 Strategy families"]
    B6["B6 On-chain signals"]
    B7["B7 Macro and<br/>cross-asset"]
    B8["B8 Sizing and<br/>portfolio construction"]
    B10["B10 Risk management"]
    B11["B11 Derivatives"]
  end
  subgraph CC["Class C · AI engineering"]
    C1["C1 Reading Python"]
    C2["C2 Directing<br/>coding agents"]
    C11["C11 Machine learning<br/>literacy"]
  end
  A4 --> B2
  A4 --> B4
  A5 --> B6
  A6 --> B6
  A5 --> B7
  A6 --> B7
  A7 --> B5
  A8 --> B10
  A8 --> B11
  A10 --> B8
  A5 --> C11
  B4 --> C11
  C1 --> C2
  C2 -. "every lab" .-> CA
  C2 -. "every lab" .-> CB
```

| Learn this first | It unlocks | Why |
| --- | --- | --- |
| C1 Reading Python, C2 Directing coding agents | Every lab in Classes A and B | An agent writes each lab and you check the code |
| A4 Tests and multiple testing | B2 Risk metrics, B4 Backtesting | Confidence intervals and trial counting come before any risk number or backtest |
| A5 Regression, A6 Random walks and stationarity | B6 On-chain signals, B7 Macro and cross-asset | They stop overlap-inflated and spurious relationships from passing as signals |
| A7 Autocorrelation and forecasting | B5 Strategy families | Trend and mean-reversion rules are bets on autocorrelation |
| A8 Volatility modelling | B10 Risk management, B11 Derivatives | Stress tests and implied volatility are read against how volatility behaves |
| A10 Correlation and diversification | B8 Sizing and portfolio construction | A portfolio weight is only as good as the correlation estimate behind it |
| A5 Regression, B4 Backtesting | C11 Machine learning literacy | A flexible model is judged against a simple baseline and an honest out-of-sample test |

## 7. Capstones

| Capstone | What gets built | Needs | Hours | Folder |
| --- | --- | --- | --- | --- |
| **CP1** Hardened market note | A market-note pipeline you already run, or a small one you build for this, gains bootstrapped intervals, known-answer tests and a step that checks every number in the AI-written note against the data. | A1, A2, A3, A4, B2, C1, C2, C3, C4 | 15 | `capstones/CP1-hardened-market-note/` |
| **CP2** Pre-registered signal test: on-chain against trend | Hypotheses are written before testing. An on-chain valuation signal is tested against trend and carry baselines, with overlap-corrected statistics, walk-forward testing and costs. The study reports how many variants were tried and publishes negative results too. | A4, A5, A6, A7, B3, B4, B5, B6, C2, C5 | 30 | `capstones/CP2-signal-test/` |
| **CP3** Bitcoin's place in a portfolio | How large a BTC sleeve belongs in a 60/40 portfolio under volatility targeting and a simple risk budget, with correlation regimes, rebalancing, stress tests and risk limits. Shipped as a scheduled page. | A8, A9, A10, B2, B7, B8, B9, B10, C7 | 25 | `capstones/CP3-bitcoin-in-a-portfolio/` |
| **CP4** Research agent with evals | An agent takes a research question, pulls data through MCP tools, runs a pre-registered test and drafts a note with every number traced to a tool output. An eval suite and red-team tests score it. | B4, C4, C5, C6, C9, C10 | 30 | `capstones/CP4-research-agent/` |

## 8. Repo design

The repo keeps the shared path apart from each learner's own work, so a new person starts at zero.

```mermaid
flowchart TB
  R["README.md<br/>master plan, the one source"]
  subgraph SH["Shared path · the same for everyone"]
    K["classes/<br/>cards, labs, artifacts"]
    CP["capstones/<br/>briefs"]
    T["toolkit/<br/>tested functions"]
  end
  subgraph ME["Your own work"]
    L["learners/you/<br/>tracker, journal, lab runs"]
  end
  R --> SH
  R --> ME
  K -. "you predict and run" .-> L
```

### Folders

Folders are created when their first file arrives. This is where each thing will go.

```
research-analyst-path/
├─ README.md                 master plan and repo design
├─ RESEARCH.md               the research behind the path
├─ map.html                  interactive map
├─ index.html                the lessons that are built, in reading order
├─ tracker.py                writes learners/<you>/tracker.md
├─ make_markdown.py          writes a markdown copy of every lesson, and classes/README.md
├─ CLAUDE.md, AGENTS.md      the guide an AI assistant reads when the repo is loaded
├─ templates/                lesson.html, sample-lesson.html and the script behind its charts
├─ classes/
│  ├─ A-statistics-and-time-series/
│  │  └─ A04-tests-and-multiple-testing/
│  │     ├─ README.md        the lessons in order, with links to their web pages
│  │     ├─ lessons/         01-short-name.html, one page per lesson, 5 or 6 cards
│  │     │  │                01-short-name.md, the same lesson for reading on GitHub
│  │     │  └─ figures/      the data script, and each chart as an .svg file
│  │     ├─ lab/
│  │     │  ├─ spec.md       the task, the data, the known answers
│  │     │  ├─ agent-brief.md   what you hand to your coding agent
│  │     │  ├─ tests/        known-answer tests the code must pass
│  │     │  └─ reference/    a worked run, opened after your own
│  │     ├─ artifact/        index.html, the interactive page
│  │     ├─ checks.md        how the module gets confirmed
│  │     └─ resources.md     what we learnt from: links and the part used
│  ├─ B-markets-strategy-portfolio-risk/
│  └─ C-ai-engineering/
├─ capstones/
│  └─ CP2-signal-test/       brief and shared starter material
├─ toolkit/                  small tested functions that labs reuse
├─ data/
│  └─ sample/                small free files. Other data is downloaded by scripts, never committed
└─ learners/
   └─ <you>/
      ├─ tracker.md          what is built, what you have read, what you have learned
      ├─ journal/            one dated note per session
      ├─ labs/A4/            your prediction, your run, your results
      └─ capstones/CP2/      your capstone work
```

### What goes where

| You made | It goes in | Example |
| --- | --- | --- |
| A short explanation of one idea | a card inside the module's lesson page | card `A4-03` in `lessons/01-why-a-result-can-be-luck.html` |
| A chart for a card | inline SVG in the lesson page. Its script, if it was drawn from data, goes in `lessons/figures/` | `03-best-of-200.py` |
| A lab anyone can repeat | the module's `lab/` | `spec.md`, `agent-brief.md`, `tests/` |
| Your own prediction and results | `learners/<you>/labs/<module>/` | `prediction.md`, `results.md` |
| An interactive page | the module's `artifact/` | `index.html` |
| A function used by a second lab | `toolkit/` | `drawdown()` with its test |
| A source we learnt from | the module's `resources.md`, and `RESEARCH.md` if it shaped the plan | link, chapter used, why |
| What clicked or went wrong in a session | `learners/<you>/journal/` | `2026-12-27-A4.md` |
| A change to the path itself | this README | a new module row, with the reason in the commit message |

### What a card looks like

A card is one idea in about 10 minutes, readable on a phone. Five or six cards make a lesson, and each lesson is one HTML page whose cards you swipe through.

| Rule | What it means |
| --- | --- |
| Names on top | Every card prints its class, module, lesson and concept |
| Picture first | The card opens with a chart that carries the idea |
| The point | One short paragraph that states the claim, with no warm-up |
| How it works | The mechanism, with a formula in words or a small table where it helps |
| Worked example | Real market data, worked step by step: a price series, an indicator or another financial time series, with its source |
| Common mistake | The trap the card protects against |
| At most one question | A single predict-first prompt. No lists of questions at the end |
| One line to keep | The card ends with a sentence worth remembering |

The blank page is [`templates/lesson.html`](templates/lesson.html) and a finished example is [`templates/sample-lesson.html`](templates/sample-lesson.html). GitHub shows HTML as source code. [Step 3 of section 9](#step-3--open-the-pages) lists the ways to open a page on a computer or a phone.

This is the outline of one sample card:

```
CLASS B · MARKETS, STRATEGY, PORTFOLIO AND RISK
B9 · Asset allocation and Bitcoin's role
Lesson 1 · Sizing a Bitcoin sleeve              Concept: risk contribution

A small Bitcoin sleeve takes a large share of the risk

1% in Bitcoin    ██ 2% of risk
2% in Bitcoin    █████ 5% of risk
4% in Bitcoin    ██████████████ 14% of risk

THE POINT        Size the sleeve by the risk it adds, not by the money it takes.
HOW IT WORKS     risk share = weight × covariance(asset, portfolio) ÷ variance(portfolio)
WORKED EXAMPLE   Bitcoin's 66% volatility (daily returns, 2018 to 2025) with a 10%
                 portfolio and a 0.4 correlation gives 2.9%, 6.3% and 14.1%,
                 close to BlackRock's measured 2%, 5% and 14%.
COMMON MISTAKE   Calling 2% small.
KEEP THIS        Ask what share of the risk, never what share of the money.
```

### Rules

1. **Shared and personal never mix.** Nothing under `classes/`, `capstones/` or `toolkit/` names a learner or holds a learner's results.
2. **One plan.** This README is the master plan. A change to a module is made here first.
3. **Ids are permanent.** A module keeps its id for life, and a retired id is never reused.
4. **Links, not copies.** Books, papers and courses are linked with the part used. Their text is not copied in.
5. **No licensed or employer data.** Only small free sample files are committed. Everything else is downloaded by a script.
6. **Every chart can be redrawn.** A chart drawn from data is committed with the script that produced it.
7. **A session ends in a commit.** Lesson pages, lab files, the artifact and the journal note go in together, with the module id first: `A4: add lesson 1`. Refresh your tracker before you commit.

## 9. Start from zero: fetch or rebuild

Anyone can follow this path from a fresh copy. The plan, the research, the map and the templates are always here. Lessons, labs and artifacts arrive module by module, so you take each module by one of two routes.

```mermaid
flowchart TB
  S["Your own copy of the repo<br/>progress at zero"] --> Q{"Is the module's folder<br/>under classes/ yet?"}
  Q -- yes --> F["Route A · Fetch<br/>pull it and open the pages"]
  Q -- no --> B["Route B · Rebuild<br/>make it from the plan and the templates"]
  F --> W["Your predictions and runs<br/>learners/you/"]
  B --> W
  W --> T["Two checks passed<br/>tick the module"]
```

| | Route A · Fetch | Route B · Rebuild |
| --- | --- | --- |
| Use it when | the module's folder is in the repo | the module is not written yet, or you want your own version |
| Lesson pages | `classes/<class>/<module>/lessons/*.html` | copy `templates/lesson.html` and write the cards |
| Lab | `lab/spec.md`, `lab/agent-brief.md`, `lab/tests/` | write them from the module's lab line in [section 5](#what-each-module-holds) |
| Artifact | `artifact/index.html` | build it from the module's artifact line in section 5 |
| Data | downloaded by the script that sits next to each chart or lab | the same scripts, or a source listed in [`RESEARCH.md`](RESEARCH.md#5-data-and-libraries-for-the-labs) |
| Your record | never fetched. Your tracker starts at zero | the same |

### Step 1 · Get your own copy

Fork the repo on GitHub and clone your fork. Add the original as `upstream` so you can fetch new modules later.

```bash
git clone https://github.com/<you>/personal_research-analyst-path.git
cd personal_research-analyst-path
git remote add upstream https://github.com/CryptoVizArt/personal_research-analyst-path.git
```

### Step 2 · Start your record at zero

```bash
python tracker.py <yourname>
```

This writes `learners/<yourname>/tracker.md`, with every module and every lesson that is built, and nothing marked as read or learned.

| The tracker shows | Where it comes from | How it changes |
| --- | --- | --- |
| **Built** | the repo: lesson pages, labs and artifacts that exist | run the command again after you fetch or build something |
| **Read** | you | `python tracker.py <yourname> read C1-L1` when you finish a lesson |
| **Learned** | you, after two checks | `python tracker.py <yourname> learned A1 "explain it back, known answer"` |

Leave other folders under `learners/` alone. They hold someone else's record. To start over, delete your tracker file and run the command again. The "I have read this card" ticks on the lesson pages are kept by the browser on each device, so they are a convenience and the tracker file is the record.

### Step 3 · Open the pages

Every lesson exists twice: as an HTML card deck to swipe through, and as a markdown page with the same cards and charts. GitHub shows HTML as source code, so pick the row that fits.

| Where you read | How |
| --- | --- |
| On github.com, phone or computer | Open [`classes/README.md`](classes/README.md) and follow "Read here". No setup |
| Computer | Open the file from your clone in a browser, for example `templates/sample-lesson.html` |
| Phone on the same Wi-Fi | Run `python -m http.server 8000` in the repo folder, then open `http://<your computer's address>:8000/` on the phone |
| Phone anywhere | Turn on GitHub Pages for your fork (Settings, Pages, deploy from branch `main`). The pages are then at `https://<you>.github.io/personal_research-analyst-path/`. On GitHub's free plan this needs a public repo |

Open `map.html` first to see the three tracks and where they cross. Then open `index.html`, which lists the lessons that are built in the order to read them. C1 and C2 come before any lab.

### The first 10 days

One lesson a day, five cards a lesson. The classes take turns, starting with **C1 Reading Python** and **A1 Returns and fat tails** as the plan says.

| Day | Module | Lesson |
| --- | --- | --- |
| 1 | C1 Reading Python | [Read a script line by line](classes/C-ai-engineering/C01-reading-python/lessons/01-read-a-script-line-by-line.md) |
| 2 | A1 Returns and fat tails | [From prices to returns](classes/A-statistics-and-time-series/A01-returns-and-fat-tails/lessons/01-from-prices-to-returns.md) |
| 3 | B1 Asset classes and return drivers | [What each asset pays you for](classes/B-markets-strategy-portfolio-risk/B01-asset-classes-and-return-drivers/lessons/01-what-each-asset-pays-you-for.md) |
| 4 | C1 Reading Python | [Reading tables in pandas](classes/C-ai-engineering/C01-reading-python/lessons/02-reading-tables-in-pandas.md) |
| 5 | A1 Returns and fat tails | [Fat tails](classes/A-statistics-and-time-series/A01-returns-and-fat-tails/lessons/02-fat-tails.md) |
| 6 | B1 Asset classes and return drivers | [Rates and risk premia](classes/B-markets-strategy-portfolio-risk/B01-asset-classes-and-return-drivers/lessons/02-rates-and-risk-premia.md) |
| 7 | C1 Reading Python | [Functions, loops and branches](classes/C-ai-engineering/C01-reading-python/lessons/03-functions-loops-and-branches.md) |
| 8 | A2 Probability by simulation | [Probability as counting](classes/A-statistics-and-time-series/A02-probability-by-simulation/lessons/01-probability-as-counting.md) |
| 9 | B1 Asset classes and return drivers | [One table for all assets](classes/B-markets-strategy-portfolio-risk/B01-asset-classes-and-return-drivers/lessons/03-one-table-for-all-assets.md) |
| 10 | C1 Reading Python | [Dates, joins and the classic bugs](classes/C-ai-engineering/C01-reading-python/lessons/04-dates-joins-and-the-classic-bugs.md) |

### Step 4 · Take each module by route A or route B

**Route A · Fetch a module that is written**

```bash
git fetch upstream
git merge upstream/main
```

Shared material and your own work sit in different folders, so the merge leaves your progress alone.

1. Open the module's `README.md` and read its lessons in order.
2. Read `lab/spec.md`, then write your prediction in `learners/<you>/labs/<module>/prediction.md` before any code runs.
3. Hand `lab/agent-brief.md` to your coding agent and run `lab/tests/`.
4. Open `lab/reference/` only after your own run.
5. Open `artifact/index.html`.

**Route B · Rebuild a module that is not written**

1. Read the module's entry in section 5: what you own, the lab and the artifact. Its sources are in [`RESEARCH.md`](RESEARCH.md#4-vetted-resources-by-module).
2. Copy `templates/lesson.html` to `classes/<class>/<module>/lessons/01-short-name.html`.
3. Give your coding agent a brief like the one below, and check its numbers before it writes the cards.
4. Add `lab/spec.md` with at least one known answer, `lab/agent-brief.md` and a test that checks the known answer.
5. If you want others to fetch your module, send the shared files back as a pull request. Leave `learners/` out of it.

```text
Build lesson 1 of module A4 "Tests and multiple testing" in this repo.
First read README.md sections 5 and 8, templates/README.md and templates/sample-lesson.html.
Copy templates/lesson.html to
classes/A-statistics-and-time-series/A04-tests-and-multiple-testing/lessons/01-<short-name>.html
and write 5 or 6 cards that follow the card rules.
Every worked example uses real market data. Compute it with a script saved in lessons/figures/
that downloads its own data. Do not commit data files.
Show me the numbers and where they come from before you write the cards.
```

A rebuilt module will not match another person's version word for word. The module ids, the plan and the card rules are what stay the same.

### Step 5 · Get the data

No data file is stored in the repo. Each chart and lab comes with a script that downloads what it needs and prints the numbers the cards quote. Downloaded files are ignored by git.

```bash
pip install numpy pandas scipy
python templates/figures/sample-cards-data.py
```

This script downloads Bitcoin daily prices from [Coin Metrics community data](https://github.com/coinmetrics/data), which is free for non-commercial use and needs no key. It should print the numbers on the sample cards:

```text
annualised volatility: 0.6604
weight 1%: risk share 0.029
weight 2%: risk share 0.063
weight 4%: risk share 0.141
days: 2921 | passed: [11, 29, 55, 63, 88, 96] | best t: 2.74 p: 0.0061 | Sharpe of best: 0.82
1000 repeats: mean passes 5.08 | 5th, 50th, 95th percentile [2.0, 5.0, 9.0]
max drawdown: -0.5308 | peak 2021-04-13 63446 | trough 2021-07-20 29767
lowest / highest - 1: -0.9266 | low 2020-03-12 4959 | high 2021-11-08 67542
```

If your output matches, your setup works. The two random-signal lines can differ on another NumPy version. The price lines should match exactly.

### How a module gets confirmed

Pass any two of these, then mark the module as learned in your tracker.

- **Explain it back.** Five plain sentences to a colleague, with one Bitcoin example.
- **Predict, then simulate.** Your guess was written down before the code ran.
- **Break it.** You put in a known bug and the output changed the way you expected.
- **Known answer.** The code reproduced a number already known to be right.
- **Read it.** You read an agent-written function and said what it returns before running it.

## 10. Load it into an AI conversation

An assistant can pick the repo up from its link. [`CLAUDE.md`](CLAUDE.md) tells it what the path is, which files to open and how to take you through a lesson card by card. The markdown lessons are light enough to load whole: about a third of the size of the HTML pages.

| Where | How to load it |
| --- | --- |
| Claude, in a chat | Choose "Add from GitHub" from the + menu, paste the repo link, then send your message. Steps are in [Anthropic's guide](https://support.claude.com/en/articles/10167454-use-the-github-integration) |
| Claude, in a project | Add the repo to the project's knowledge from GitHub |
| Another assistant that can browse | Paste the repo link together with the prompt below |
| A coding agent in a terminal | Clone the repo and start the agent inside it. It finds `CLAUDE.md` or `AGENTS.md` on its own |

The repo has to be visible to whoever loads it: public, or private with that person added as a collaborator.

A prompt to start with:

```text
Load this repo: https://github.com/CryptoVizArt/personal_research-analyst-path
Read CLAUDE.md first, then README.md and classes/README.md.
My name for the tracker is <name>. Take me through the next lesson I have not read, one card at a time.
Ask the "Predict first" question, wait for my answer, then walk me through the card.
```

## Status and licence

Plan dated 26 December 2026. The plan, the research and the map are complete and fixed.

Built so far: 10 lessons with 50 cards, covering C1 lessons 1 to 4, A1 lessons 1 and 2, B1 lessons 1 to 3 and A2 lesson 1. No lab or artifact is built yet. [`learners/maz/tracker.md`](learners/maz/tracker.md) has the current list.

No licence has been chosen yet. Until a licence file is added, ask before reusing the material.
