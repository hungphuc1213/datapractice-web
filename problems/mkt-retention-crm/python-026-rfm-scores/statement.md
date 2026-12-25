# RFM Scores from 1 to 5

> Topic: **Retention and CRM** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. The CRM tool expects a three-digit code per customer. 555 is the best customer of the shop, 111 is almost lost.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | int | Customer |
| `order_date` | datetime64 | Order date, up to 2026-06-30 |
| `amount` | int | Order value (VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- `recency_days` = days from the last order to 2026-06-30.
- For each value: rank the customers ascending, ties in the order of `customer_id` (`method="first"`). Score = rank / number of customers × 5, rounded up.
- Frequency and monetary: high value = 5. Recency is **reversed**: few days = 5 (6 − score).
- `rfm` = the three digits as text.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | Customer |
| 2 | `recency_days` | Days since the last order |
| 3 | `frequency` | Orders |
| 4 | `monetary` | Total amount |
| 5 | `rfm` | Three digits |

**Sorting:** `customer_id`. **Row order is checked.**

## Example output on the sample data (10/28 rows)

| customer_id | recency_days | frequency | monetary | rfm |
|---|---|---|---|---|
| 1 | 62 | 5 | 2090000 | 344 |
| 2 | 84 | 5 | 2130000 | 244 |
| 3 | 45 | 3 | 1780000 | 423 |
| 4 | 61 | 2 | 1270000 | 322 |
| 5 | 112 | 6 | 3660000 | 245 |
| 6 | 5 | 4 | 2560000 | 534 |
| 7 | 5 | 9 | 3890000 | 555 |
| 8 | 0 | 6 | 2550000 | 544 |
| 9 | 49 | 6 | 3850000 | 445 |
| 10 | 55 | 9 | 3270000 | 355 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
