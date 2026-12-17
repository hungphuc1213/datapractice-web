# Descriptive Statistics of Order Value

> Topic: **Business Case Studies: EDA, Cohort & RFM** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Bloomly**, a (fictional) online flower shop in Vietnam selling bouquets and a monthly subscription box. `customers` holds accounts, `orders` the purchases and `events` the website tracking. Before any deep dive, the analyst profiles the order amounts.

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

- Statistics of `amount_usd`: `count`, `mean`, `std`, `min`, `p25`, `median`, `p75`, `max` (sample standard deviation, the pandas default).
- Return **one row per statistic** with columns `stat`, `value` (value rounded to **2 decimals**), in the order above.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `stat` | Statistic name |
| 2 | `value` | Value, 2 decimals |

**Sorting:** In the order listed above. **Row order is checked.**

## Example output on the sample data (8/8 rows)

| stat | value |
|---|---|
| count | 33 |
| mean | 60.14 |
| std | 79.32 |
| min | 18.33 |
| p25 | 29 |
| median | 39.97 |
| p75 | 65.93 |
| max | 480 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
