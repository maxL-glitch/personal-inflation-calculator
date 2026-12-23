Personal Inflation Calculator

A Python tool that calculates your personal inflation rate — how much prices are rising for the things you actually buy — and compares it to the official headline inflation figure.

The idea

Official inflation (CPI) is a weighted average built on how a typical household spends. But everyone spends differently, so your real inflation depends on your own spending mix. This tool pulls category-level inflation data from the Federal Reserve and re-weights it by your personal spending to compute a rate that reflects you.

How it works
Pulls CPI data for 9 categories (headline + 8 major spending groups) live from the FRED API (Federal Reserve Economic Data)
Computes each category's year-over-year inflation rate
Applies your spending weights (what % of your budget goes to each category)
Calculates your personal inflation rate as a weighted average
Compares it to the official headline and visualizes the result
Example result

Using one student's spending (40% education, 20% housing, 17% recreation, 10% food, 7% apparel, 6% other, 0% transportation, 0% medical):

Your personal inflation rate: 3.18%
Official headline inflation:  3.73%
Difference: -0.55%

Inflation by category

The finding

This student's personal inflation runs below the headline, because they spend heavily on education (one of the lowest-inflation categories) and nothing on transportation (the highest-inflation category). Someone who drives a lot and pays no tuition would see the opposite. The headline number reflects average spending, not any one person's — which is exactly the point.

Data source

All data comes from FRED (fred.stlouisfed.org), the Federal Reserve's public economic database, pulled live via the pandas-datareader library. CPI index series used:

Series	Category
CPIAUCSL	All items (headline)
CPIFABSL	Food and beverages
CPIHOSSL	Housing
CPIAPPSL	Apparel
CPITRNSL	Transportation
CPIMEDSL	Medical care
CPIRECSL	Recreation
CPIEDUSL	Education and communication
CPIOGSSL	Other goods and services
Setup

Requires Python 3.9+ and two packages:

pip install pandas-datareader matplotlib
Usage
python inflation.py

Edit the weights dictionary in the code to match your own spending breakdown (percentages summing to 100), then run. It prints your personal vs. headline inflation and saves the chart as inflation_chart.png.

Notes & limitations
Inflation rates are year-over-year, computed from monthly CPI index levels.
Weights are approximate spending shares, so the personal rate is an estimate.
Economic data is released with a lag (the latest month is usually ~2 weeks behind), and occasional months can be missing — e.g., a 2025 government shutdown left a gap, so the year-over-year rate for that month comes back blank.
Possible extensions
Track personal vs. headline inflation over time, not just the latest month
Show which categories contribute most to the personal-vs-headline gap
Let the user enter their weights interactively instead of editing the code