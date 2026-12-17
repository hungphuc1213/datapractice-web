# Correlation Between Customer Metrics

> Topic: **Business Case Studies: EDA, Cohort & RFM** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Bloomly**, a (fictional) online flower shop in Vietnam selling bouquets and a monthly subscription box. `customers` holds accounts, `orders` the purchases and `events` the website tracking. Do customers who order more often also spend more per order?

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

- Per customer with orders: `orders` = number of orders, `avg_amount` = mean amount, `total_spend` = sum.
- Pearson correlation matrix of these three columns (`DataFrame.corr()`), rounded to **3 decimals**.
- Return the matrix with a first column `metric` (row names) followed by `orders`, `avg_amount`, `total_spend`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `metric` | Row metric |
| 2 | `orders / avg_amount / total_spend` | Correlation with that metric |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (3/3 rows)

| metric | orders | avg_amount | total_spend |
|---|---|---|---|
| orders | 1 | -0.139 | 0.446 |
| avg_amount | -0.139 | 1 | 0.801 |
| total_spend | 0.446 | 0.801 | 1 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
