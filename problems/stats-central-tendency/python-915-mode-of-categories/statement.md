# Most Common Payment Method and Typical Rating by Region

> Topic: **Central Tendency** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **PayLink** (fictional). For each region the product team asks: which payment method do most customers use, and what rating does a typical customer give? A mean makes no sense for a payment method, and a 1-5 scale is better summarised by the median.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order |
| `region` | str | Region |
| `payment` | str | Payment method |
| `rating` | int | Rating 1-5 |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- One row per `region`.
- `top_payment` = mode of `payment`; if several methods tie, take the **alphabetically first**.
- `top_share_pct` = share of the region's orders paid with `top_payment`, in %, **1 decimal**.
- `median_rating` = median of `rating` (a float, e.g. 4.0 or 4.5).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `region` | Region |
| 2 | `top_payment` | Mode of payment |
| 3 | `top_share_pct` | Share of the mode (%) |
| 4 | `median_rating` | Median rating |

**Sorting:** `region` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| region | top_payment | top_share_pct | median_rating |
|---|---|---|---|
| Central | Card | 37.5 | 4 |
| North | COD | 37.5 | 4 |
| South | Card | 37.5 | 4.5 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
