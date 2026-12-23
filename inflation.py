"""
Personal Inflation Calculator

This project pulls category-level CPI data from FRED and computes year-over-year inflation per
category. It then applies personal spending weights to calculate a personalized
inflation rate, compared against the official headline figure.

Usage:  py inflation.py
"""
import pandas_datareader.data as web
import datetime
import matplotlib.pyplot as plt 

start = datetime.datetime(2000, 1, 1)
end = datetime.datetime(2026, 12, 1)

# A list of the different CPI indicators that we want, such as: main CPI + 8 major spending categories

series = [
    "CPIAUCSL",     # All items (headline cpi)
    "CPIFABSL",     # Food & Beverages
    "CPIHOSSL",     # Housing
    "CPIAPPSL",     # Apparel (Clothes)
    "CPITRNSL",     # Transportation
    "CPIMEDSL",     # Medical Care
    "CPIRECSL",     # Recreation
    "CPIEDUSL",     # Education & Communication
    "CPIOGSSL",     # Other goods & services
]

data = web.DataReader(series, "fred", start, end)

# This creates a new data table that converts the index levels to the year-over-year inflation rates as percentage change
inflation = data.pct_change(12) * 100

weights = {
    "CPIFABSL": 10,    # Food & Beverages
    "CPIHOSSL": 20,    # Housing
    "CPIAPPSL": 7,     # Apparel (Clothes)
    "CPITRNSL": 0,     # Transportation
    "CPIMEDSL": 0,     # Medical Care
    "CPIRECSL": 17,     # Recreation
    "CPIEDUSL": 40,     # Education & Communication
    "CPIOGSSL": 6,     # Other goods & services
}

latest = inflation.dropna().iloc[-1]

total = 0
for cat, w in weights.items():
    rate = latest[cat]
    total = total + rate * w
personal = total / 100

headline = latest["CPIAUCSL"]

print(f"Your personal inflation rate: {personal:.2f}%")
print(f"Official headline inflation: {headline:.2f}%")
print(f"Difference: {personal - headline:+.2f}%")


# GRAPH PORTION

# Readable names for the code of each category
labels = {
    "CPIFABSL": "Food",
    "CPIHOSSL": "Housing",
    "CPIAPPSL": "Apparel",
    "CPITRNSL": "Transportation",
    "CPIMEDSL": "Medical",
    "CPIRECSL": "Recreation",
    "CPIEDUSL": "Education",
    "CPIOGSSL": "Other",
}

# Builds two lists: the category names and their latest inflation rates
names = []
rates = []
for cat in weights:
    names.append(labels[cat])
    rates.append(latest[cat])

# Make Chart
plt.figure(figsize=(10, 6))
plt.bar(names, rates, color="steelblue")
plt.axhline(personal, color="green", linestyle="--", label=f"My personal rate: {personal:.2f}%")
plt.axhline(headline, color="red", linestyle="--", label=f"Headline rate: {headline:.2f}%")
plt.ylabel("Year-over-year inflation (%)")
plt.title("Inflation by Spending Category vs. My Personal Rate")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("inflation_chart.png", dpi=120)
print("Chart saved as inflation_chart.png")