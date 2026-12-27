# Day 3 · B1 · What each asset pays you for

Class B · Markets, strategy, portfolio and risk · B1 · Asset classes and return drivers · Lesson 1 · What each asset pays you for · 5 cards

[Open as a card deck](01-what-each-asset-pays-you-for.html) · [All lessons](../../../README.md)

This page is written by `make_markdown.py` from the HTML lesson of the same name.

---

## B1-01 · A return has three sources: income, growth and repricing

Concept: sources of return · Card 1 · 10 min

> **Predict first.** US stocks returned 10.4% a year from 1926 to 2025. How much of that came from investors paying a higher multiple of earnings?

![US stocks 1926 to 2025: yearly return split into dividends, earnings growth and change in valuation](figures/B1-01.svg)

*US stocks, 1926 to 2025. The three sources compound to the total return in grey.*

### The point

Every return is some mix of three things: cash the asset pays you, growth in that cash, and a change in the price the market puts on it. Income and growth come from the asset. Repricing comes from other investors, and it can reverse.

### How it works

```text
return ≈ income + growth of the cash flow + change in valuation
```

| Asset | Income and its growth | Repricing |
| --- | --- | --- |
| Stocks | dividends, growing with earnings | price ÷ earnings |
| Bonds | fixed coupons | yield moves |
| Gold and other spot commodities | none | all of it |
| Currencies | interest rate gap | exchange rate |
| Bitcoin | none | all of it |

The rest of this lesson takes stocks, bonds, gold and Bitcoin in turn.

### Worked example

For US stocks over the 100 years to December 2025, the three sources are measured from Shiller's data.

| Source | Per year |
| --- | ---: |
| Dividends | 3.7% |
| Growth in earnings per share | 5.4% |
| Price ÷ earnings from 10 to 29 | 1.1% |
| Total return | 10.4% |
| Inflation | 2.9% |
| Total return after inflation | 7.3% |

The multiple nearly tripled and still added only 1.1% a year, because it was spread over a century. Over a single decade the same repricing would dominate.

> **Common mistake.** Projecting a past return forward without asking which source produced it. A return that came from repricing needs the valuation to rise again to repeat.

**Keep this:** For any return, ask which of the three sources paid it.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages). Further reading: Ilmanen, *Investing Amid Low Expected Returns* (2022), chapter 4.</sub>

---

## B1-02 · Stocks pay you for owning profits

Concept: equity returns · Card 2 · 9 min

> **Predict first.** After inflation, \$1 in US stocks at the end of 1925 grew 1,140× by the end of 2025 with dividends reinvested. How far did the price alone get?

![One dollar in US stocks from the end of 1925 to the end of 2025 after inflation: with dividends reinvested and price alone](figures/B1-02.svg)

*Growth of \$1 in US stocks after inflation, end of 1925 to end of 2025.*

### The point

A share is a claim on a company's profits. Part comes back as dividends and the rest is reinvested to grow future profits. Over a century the dividends did most of the work: the price index grew 30× after inflation and the total return 1,140×.

### How it works

The dividend yield is the yearly dividend divided by the price. Reinvesting it buys more shares, and those shares pay dividends too.

| Dividend yield |   |
| --- | ---: |
| End of 1925 | 4.8% |
| Average since | 3.6% |
| End of 2025 | 1.1% |

The yield is low today partly because companies now return cash through share buybacks, which this dividend series does not count.

### Worked example

The same data shows what the return is a payment for.

| Measure | Value |
| --- | ---: |
| Return per year after inflation | 7.3% |
| Worst fall after inflation | −76.8% |
| Low point of that fall | June 1932 |

An owner of stocks earned 7.3% a year above inflation and at one point stood three quarters below an earlier high. Card 7 of the next lesson calls that payment a risk premium.

> **Common mistake.** Reading an index level, such as the S&amp;P 500 at 7,000, as the return on stocks. The level leaves the dividends out, and so does any chart that compares it with Bitcoin.

**Keep this:** Use total return for stocks. The index level leaves the dividends out.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages).</sub>

---

## B1-03 · A bond's starting yield is most of its future return

Concept: bond returns · Card 3 · 9 min

> **Predict first.** In September 1981 the 10-year Treasury yielded 15.3%. What did a 10-year bond return per year over the next decade?

![Starting 10-year Treasury yield against the yearly return of a 10-year bond over the following decade, for each January from 1926 to 2015](figures/B1-03.svg)

*Across: the 10-year Treasury yield at the start. Up: the yearly bond return over the next 10 years. One dot per January, 1926 to 2015.*

### The point

A bond pays fixed coupons and returns your money at the end. Hold bonds for about as long as they run and your return lands close to the yield you started with, even if rates move in between. Across 1,080 starting months the two had a correlation of 0.96.

### How it works

Each dot follows an investor who keeps a 10-year bond by swapping into a new one every month. When rates rise the bond's price falls, and the coupons are then reinvested at the higher rate. Over a horizon close to the bond's life the two effects roughly cancel. The average gap between starting yield and the next decade's return was 0.8 percentage points.

### Worked example

Three starting points.

| Start | Yield then | Return per year after |
| --- | ---: | --- |
| September 1981 | 15.3% | 15.4% over 10 years |
| December 2015 | 2.2% | 1.0% over 10 years |
| July 2020 | 0.6% | −2.7% to December 2025 |

July 2020 was the lowest yield in the data, and the five years after it lost money as rates rose. At the end of 2025 the yield was 4.1%. That is the simplest good forecast of what 10-year Treasuries return per year from here.

> **Common mistake.** Forecasting bond returns from past bond returns. The high returns of the 1980s came from yields falling out of the teens, which cannot happen from 4%.

**Keep this:** For a bond, expect the yield you buy at.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages), long interest rate. Bond returns are approximated from the yield with Shiller's formula.</sub>

---

## B1-04 · Gold pays nothing, so its return is all price

Concept: commodity returns · Card 4 · 9 min

> **Predict first.** Gold averaged \$675 in January 1980, its peak month. In which year did it next reach that level after inflation?

![Gold price after inflation in December 2025 dollars, from 1971 to 2025](figures/B1-04.svg)

*Gold in December 2025 dollars, 1971 to 2025. The dashed line marks the January 1980 peak.*

### The point

Gold has no coupon and no earnings. Its whole return is the change in what the next buyer pays. That price can drift for decades, and an asset with no cash flow gives you nothing to wait on while it does.

### How it works

Since the US ended the dollar's link to gold in August 1971, the price went from \$43 to \$4,309 in December 2025.

| Gold, 1971 to 2025 | Per year |
| --- | ---: |
| Return in dollars | 8.8% |
| Return after inflation | 4.8% |

The average is respectable. The path shows how hard it was to earn.

### Worked example

| Date | Price | What happened |
| --- | --- | --- |
| January 1980 | \$675 | the peak |
| July 1999 | \$256 | −62.1% in dollars |
| February 2025 | above the peak | after inflation, for the first time |

After inflation, gold lost 83% of its value from the 1980 peak to its low and needed 45 years to get back.

> **Common mistake.** Calling gold an inflation hedge for a holding period of 10 or 20 years. Over half a century it beat inflation comfortably, and a buyer in January 1980 trailed inflation for 45 years.

**Keep this:** With no cash flow, the return is whatever the next buyer pays.

<sub>Sources: [monthly gold prices](https://github.com/datasets/gold-prices), deflated with the consumer price index in [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages).</sub>

---

## B1-05 · Bitcoin's return is repricing, less new supply

Concept: digital asset returns · Card 5 · 10 min

> **Predict first.** Bitcoin's market value grew 7.5× from the end of 2017 to the end of 2025. Did its price grow more or less than that?

![End of 2017 to end of 2025: Bitcoin market value, supply and price, next to S&P 500 earnings, valuation and price](figures/B1-05.svg)

*Growth from the end of 2017 to the end of 2025. Grey bars are the parts, coloured bars are the price they produce.*

### The point

Bitcoin pays no coupon, dividend or earnings. Its return is the change in what the market will pay for the network, divided among a growing number of coins. In the table on card 1 it sits with gold.

### How it works

```text
price = market value ÷ number of coins
```

Market value grew 7.48× while the supply grew from 16.77 million to 19.97 million coins, a factor of 1.19. So the price grew 7.48 ÷ 1.19 = 6.29×, from \$13,921 to \$87,517.

### Worked example

Set the same eight years of the S&amp;P 500 next to it.

|   | Bitcoin | S&amp;P 500 |
| --- | ---: | ---: |
| Price | 6.29× | 2.57× |
| From growth in cash flow | none | 2.15× earnings |
| From repricing | 7.48× value | 1.20× multiple |
| From new supply | ÷ 1.19 | not counted |

About 81% of the stock index's price gain traces to earnings growth. For Bitcoin that share is zero by construction. Its return was larger, and all of it came from the source that can reverse.

> **Common mistake.** Borrowing equity language such as "cheap" or "expensive" without a cash flow behind it. On-chain ratios such as MVRV compare price with what holders paid, which module B6 tests as a signal. They do not measure income.

**Keep this:** With no cash flow, the return is a change in valuation, less new supply.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0), market value and supply. [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages).</sub>

---

Next: [Day 4 · C1 · Reading tables in pandas](../../../C-ai-engineering/C01-reading-python/lessons/02-reading-tables-in-pandas.md)
