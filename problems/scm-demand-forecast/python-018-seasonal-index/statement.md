# Splitting an Annual Plan by Season

> Topic: **Demand Forecasting** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. The annual plan for 2026 is one number per product. Trucks and drivers are booked per quarter. A seasonal index turns the year into four realistic quarters.

## Data

**`sales`**

| Column | Type | Description |
|---|---|---|
| `product` | str | Product |
| `year` | int | 2024 or 2025 |
| `quarter` | int | 1 to 4 |
| `units` | int | Pallets shipped; 2025 was much higher than 2024 |

**`plan_2026`**

| Column | Type | Description |
|---|---|---|
| `product` | str | Product |
| `annual_units` | int | Pallets planned for the year |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(sales, plan_2026):
    ...
```

## Requirements

- For each year, ratio = units of the quarter / average quarter of the **same product and year**. This removes the growth.
- `seasonal_index` = average of the two ratios, 3 decimals. 1.3 means 30% above a normal quarter.
- `plan_units` = `annual_units` / 4 × index (not rounded), 0 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product` | Product |
| 2 | `quarter` | Quarter |
| 3 | `seasonal_index` | Index |
| 4 | `plan_units` | Plan for 2026 |

**Sorting:** `product` A → Z, then `quarter`. **Row order is checked.**

## Example output on the sample data (8/8 rows)

| product | quarter | seasonal_index | plan_units |
|---|---|---|---|
| Ice cream | 1 | 0.497 | 435 |
| Ice cream | 2 | 1.288 | 1127 |
| Ice cream | 3 | 1.608 | 1407 |
| Ice cream | 4 | 0.608 | 532 |
| Soup | 1 | 1.472 | 1104 |
| Soup | 2 | 0.718 | 538 |
| Soup | 3 | 0.575 | 431 |
| Soup | 4 | 1.236 | 927 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
