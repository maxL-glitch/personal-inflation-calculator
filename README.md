# Personal Inflation Calculator

A Python tool that works out your own inflation rate based on what you actually spend money on, and compares it to the official number everyone hears about on the news.

## The idea

The official inflation number (CPI) is a weighted average based on how a typical household spends. The problem is that nobody spends like the average household. If most of your money goes to rent and tuition, your real inflation looks nothing like someone who spends most of theirs on gas and groceries.

This tool grabs inflation data broken out by category, then reweights it using your own spending breakdown, so you get a number that actually reflects your life instead of the national average.

## How it works

1. Pulls CPI data for 9 categories (the headline number plus 8 major spending groups) straight from FRED, which is the Federal Reserve's economic database
2. Calculates the year-over-year inflation rate for each category
3. Applies your spending weights, meaning the percent of your budget that goes to each category
4. Averages those together into your personal inflation rate
5. Compares it to the headline number and draws a chart

## Example result

I ran it on my own spending as a student (40% education, 20% housing, 17% recreation, 10% food, 7% apparel, 6% other, nothing on transportation or medical).

```
Your personal inflation rate: 3.18%
Official headline inflation:  3.73%
Difference: -0.55%
```

![Inflation by category](inflation_chart.png)

## What I found

My personal rate came out lower than the headline. That's because a huge chunk of my spending is education, which has been one of the slowest-rising categories, and I spend basically nothing on transportation, which has been one of the fastest. Someone who drives a long commute and already finished paying for school would get the opposite result. The headline number is built on average spending, so it won't match any one specific person, which is the whole reason I built this.

## Data source

Everything comes from FRED (fred.stlouisfed.org), the Federal Reserve's public economic database. The code pulls it live using the `pandas-datareader` library. Here are the CPI series it uses.

| Series | Category |
|--------|----------|
| `CPIAUCSL` | All items (headline) |
| `CPIFABSL` | Food and beverages |
| `CPIHOSSL` | Housing |
| `CPIAPPSL` | Apparel |
| `CPITRNSL` | Transportation |
| `CPIMEDSL` | Medical care |
| `CPIRECSL` | Recreation |
| `CPIEDUSL` | Education and communication |
| `CPIOGSSL` | Other goods and services |

## Setup

You need Python 3.9 or newer and two packages.

```
pip install pandas-datareader matplotlib
```

## Usage

```
python inflation.py
```

Open up the `weights` dictionary in the code and change the numbers to match your own spending (they should add up to 100), then run it. It prints your personal rate next to the headline rate and saves the chart as `inflation_chart.png`.

## Notes and limitations

- The inflation rates are year-over-year, calculated from monthly CPI index levels.
- The weights are rough estimates of how someone spends, so the personal rate is an approximation, not an exact figure.
- Economic data comes out on a delay. The newest month is usually about two weeks behind, and every so often a month goes missing. The 2025 government shutdown left a gap, so the rate for that month comes back blank.

## Ideas for later

- Track the personal rate against the headline over time instead of just the most recent month
- Break down which categories are driving the gap between my rate and the headline
- Let someone type in their weights when they run it instead of editing the code
