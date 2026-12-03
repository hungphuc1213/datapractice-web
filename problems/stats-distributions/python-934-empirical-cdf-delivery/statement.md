# Empirical CDF: Share of Deliveries Within 30, 45 and 60 Minutes

> Topic: **Distributions** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShipNow** (fictional). Marketing wants to promise “delivered within X minutes”. The empirical CDF answers it directly: what share of deliveries take at most X minutes?

## Data

**`deliveries`**

| Column | Type | Description |
|---|---|---|
| `delivery_id` | int | Delivery |
| `city` | str | City |
| `minutes` | int | Delivery time (minutes) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(deliveries):
    ...
```

## Requirements

- One row per `city`.
- `within_30_pct`, `within_45_pct`, `within_60_pct` = share of deliveries with `minutes` **≤** 30, 45, 60, in %.
- **1 decimal**. A delivery of exactly 45 minutes counts as within 45.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | City |
| 2 | `within_30_pct` | % ≤ 30 min |
| 3 | `within_45_pct` | % ≤ 45 min |
| 4 | `within_60_pct` | % ≤ 60 min |

**Sorting:** `city` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| city | within_30_pct | within_45_pct | within_60_pct |
|---|---|---|---|
| Da Nang | 23.3 | 66.7 | 90 |
| HCMC | 43.3 | 86.7 | 100 |
| Hanoi | 36.7 | 83.3 | 93.3 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
