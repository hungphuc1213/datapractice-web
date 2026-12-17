# Outlier Orders With the IQR Rule

> Topic: **Business Case Studies: EDA, Cohort & RFM** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Bloomly**, a (fictional) online flower shop in Vietnam selling bouquets and a monthly subscription box. `customers` holds accounts, `orders` the purchases and `events` the website tracking. Finance asks which orders are unusual before closing the month.

This problem only uses the `orders` table.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order ID (unique) |
| `customer_id` | int | Customer (`customers.customer_id`) |
| `order_date` | datetime64 | Order date |
| `amount_usd` | float | Order amount (USD) |
| `is_subscription` | bool | `True` for a monthly flower subscription box |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- Q1, Q3 = 25th and 75th percentiles of `amount_usd` (pandas default interpolation); IQR = Q3 - Q1.
- An order is an outlier when `amount_usd < Q1 - 1.5*IQR` or `amount_usd > Q3 + 1.5*IQR`.
- Return outliers with `order_id`, `customer_id`, `amount_usd`, `side` (`'low'` or `'high'`), sorted by `amount_usd` from high to low.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | Order |
| 2 | `customer_id` | Customer |
| 3 | `amount_usd` | Amount |
| 4 | `side` | 'low' or 'high' |

**Sorting:** `amount_usd` descending. **Row order is checked.**

## Example output on the sample data (2/2 rows)

| order_id | customer_id | amount_usd | side |
|---|---|---|---|
| 1 | 500 | 480 | high |
| 3 | 501 | 125 | high |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
