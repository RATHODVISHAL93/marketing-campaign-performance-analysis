# Marketing Channel Performance Analysis

Analysis of ad spend across YouTube, Facebook, and Newspaper for 200 markets to identify which channel drives the most sales — and which delivers the best return per rupee spent.

## Goal

Marketing budgets are often allocated based on channel size or habit, not actual return on spend. This project analyzes historical spend and sales data to answer: **which channel should get more budget?**

## Dataset

- 200 rows, 4 columns: `youtube`, `facebook`, `newspaper` (ad spend in $1000s), `sales` (in $1000 units)
- No missing values, no duplicates
- Source: public advertising/marketing dataset

## Tools

Python · Pandas · NumPy · Matplotlib · Seaborn · Jupyter Notebook

## Method

1. Loaded and cleaned the dataset (checked for nulls/duplicates)
2. Calculated average and total spend per channel
3. Built a correlation matrix between each channel's spend and sales
4. Fit a simple linear regression per channel to estimate **marginal sales lift per $1000 of additional spend** — a more accurate efficiency measure than raw correlation
5. Visualized spend distribution, correlation, and lift per channel

## Key Findings

| Channel   | Correlation with Sales | Sales Lift per $1000 Spend |
|-----------|------------------------|------------------------------|
| YouTube   | 0.78 (highest)          | 0.048                        |
| Facebook  | 0.58                     | **0.203 (highest)**          |
| Newspaper | 0.23 (lowest)            | 0.055                        |

- **YouTube** gets the largest budget and has the strongest overall correlation with sales — but its *marginal* efficiency is low.
- **Facebook** delivers roughly **4x more sales lift per rupee** than YouTube, despite receiving the smallest budget share.
- **Newspaper** shows the weakest, least consistent relationship with sales.

## Recommendation

Reallocate a portion of budget from Newspaper (and potentially YouTube) toward Facebook, and validate with a controlled A/B budget-shift test before a full reallocation.

## Files

- `Marketing_Campaign_Performance_Analysis.ipynb` — full analysis notebook (run end-to-end, outputs included)
- `marketing.csv` — dataset
- `charts/` — exported chart images
- `analysis.py` — standalone script version of the analysis

## How to run

```bash
pip install pandas numpy matplotlib seaborn jupyter
jupyter notebook Marketing_Campaign_Performance_Analysis.ipynb
```
