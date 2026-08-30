"""
Marketing Channel Performance Analysis
Dataset: 200 markets with ad spend (in $1000s) across YouTube, Facebook,
and Newspaper, and resulting Sales (in $1000 units).
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

# -----------------------------
# 1. Load & clean
# -----------------------------
df = pd.read_csv("marketing.csv")
df.columns = [c.strip().lower() for c in df.columns]

print("Shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())
print("\nDescribe:\n", df.describe().round(2))

df = df.drop_duplicates()

# -----------------------------
# 2. Key metrics
# -----------------------------
channels = ["youtube", "facebook", "newspaper"]

total_spend = df[channels].sum()
avg_spend = df[channels].mean()

# "ROI proxy": sales generated per $1000 spent on that channel,
# using each channel's correlation-weighted contribution as a simple proxy
corr_with_sales = df[channels + ["sales"]].corr()["sales"].drop("sales")

# Simple efficiency metric: avg sales per unit spend (ratio), channel-wise
efficiency = {}
for ch in channels:
    efficiency[ch] = (df["sales"] / df[ch].replace(0, np.nan)).mean()
efficiency = pd.Series(efficiency)

print("\nTotal spend by channel ($1000s):\n", total_spend.round(1))
print("\nCorrelation with Sales:\n", corr_with_sales.round(3))
print("\nAvg Sales generated per $1000 spent (efficiency proxy):\n", efficiency.round(3))

# -----------------------------
# 3. Simple linear regression per channel (slope = $ sales per $ spend)
# -----------------------------
from numpy.polynomial import polynomial as P

slopes = {}
for ch in channels:
    slope, intercept = np.polyfit(df[ch], df["sales"], 1)
    slopes[ch] = slope
slopes = pd.Series(slopes)
print("\nRegression slope (sales lift per $1000 extra spend):\n", slopes.round(4))

# -----------------------------
# 4. Charts
# -----------------------------

# Chart 1: correlation heatmap
plt.figure(figsize=(6, 5))
sns.heatmap(df[channels + ["sales"]].corr(), annot=True, cmap="Blues", fmt=".2f")
plt.title("Correlation Between Ad Spend Channels and Sales")
plt.tight_layout()
plt.savefig("charts/01_correlation_heatmap.png", dpi=150)
plt.close()

# Chart 2: average spend by channel
plt.figure(figsize=(6, 4))
avg_spend.sort_values(ascending=False).plot(kind="bar", color=["#4C72B0", "#55A868", "#C44E52"])
plt.title("Average Ad Spend by Channel")
plt.ylabel("Avg Spend ($1000s)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/02_avg_spend_by_channel.png", dpi=150)
plt.close()

# Chart 3: regression slope (impact) by channel
plt.figure(figsize=(6, 4))
slopes.sort_values(ascending=False).plot(kind="bar", color=["#4C72B0", "#55A868", "#C44E52"])
plt.title("Sales Lift per $1000 Additional Spend, by Channel")
plt.ylabel("Sales Lift ($1000s)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/03_sales_lift_by_channel.png", dpi=150)
plt.close()

# Chart 4-6: scatter + trendline per channel
for ch in channels:
    plt.figure(figsize=(5.5, 4.5))
    sns.regplot(x=ch, y="sales", data=df, scatter_kws={"alpha": 0.5}, line_kws={"color": "red"})
    plt.title(f"{ch.title()} Spend vs Sales")
    plt.xlabel(f"{ch.title()} Spend ($1000s)")
    plt.ylabel("Sales ($1000s)")
    plt.tight_layout()
    plt.savefig(f"charts/0{channels.index(ch)+4}_{ch}_vs_sales.png", dpi=150)
    plt.close()

print("\nAll charts saved to charts/")
