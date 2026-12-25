# How Many Units Do We Have to Start?

> Topic: **Cost, BOM and Yield** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. The customer wants good units, and every step loses a few. Use last month's yield to plan the start quantity.

## Data

**`steps`**

| Column | Type | Description |
|---|---|---|
| `product` | str | Product |
| `step_no` | int | Order of the step |
| `step` | str | Step |
| `started` | int | Units started last month |
| `good` | int | Good units last month |

**`orders`**

| Column | Type | Description |
|---|---|---|
| `product` | str | Product |
| `units_needed` | int | Good units needed |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(steps, orders):
    ...
```

## Requirements

- Yield of a step = good / started. `total_yield_pct` = **product** of the step yields × 100, 2 decimals.
- `units_to_start` = units needed / total yield (unrounded), rounded **up**.
- `expected_scrap` = units to start − units needed. `weakest_step` = step with the lowest yield.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product` | Product |
| 2 | `units_needed` | Good units needed |
| 3 | `total_yield_pct` | Yield over all steps |
| 4 | `units_to_start` | Units to start |
| 5 | `expected_scrap` | Expected scrap |
| 6 | `weakest_step` | Weakest step |

**Sorting:** `product` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| product | units_needed | total_yield_pct | units_to_start | expected_scrap | weakest_step |
|---|---|---|---|---|---|
| Basket | 620 | 86.3 | 719 | 99 | Weld |
| Fork | 400 | 78.57 | 510 | 110 | Weld |
| Frame | 820 | 79.97 | 1026 | 206 | Paint |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
