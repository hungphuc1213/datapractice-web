# Frequency Table of Price Bands

> Topic: **Distributions** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

The merchandising team at **HomeNest** (fictional) wants the frequency table behind a price histogram: how many products fall into each 100-thousand-VND band.

## Data

**`products`**

| Column | Type | Description |
|---|---|---|
| `product_id` | int | Product ID |
| `price` | float | Price (thousand VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(products):
    ...
```

## Requirements

- Bands: `0-99`, `100-199`, `200-299`, `300-399`, `400-499`, `500+`. A band includes its lower edge and excludes its upper edge, so a price of exactly 100 is in `100-199`.
- Return **all six bands in this order**, with 0 for an empty band.
- `share_pct` = products in the band / all products × 100, rounded to **2 decimals**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `price_band` | Band label |
| 2 | `products` | Number of products |
| 3 | `share_pct` | Share of all products in %, 2 decimals |

**Sorting:** bands from the cheapest to `500+`. **Row order is checked.**

## Example output on the sample data (6/6 rows)

| price_band | products | share_pct |
|---|---|---|
| 0-99 | 7 | 25 |
| 100-199 | 11 | 39.29 |
| 200-299 | 7 | 25 |
| 300-399 | 3 | 10.71 |
| 400-499 | 0 | 0 |
| 500+ | 0 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
